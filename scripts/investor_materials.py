"""Rebuild the dated CurrentIQ PJM FTR investor brief and its chart.

Run from the repository root: python scripts/investor_materials.py
Requires matplotlib and reportlab. The dated source archive and its checksums
keep the brief reproducible as the live ledger advances.
"""

from __future__ import annotations

import csv
import hashlib
import io
import math
import statistics
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from xml.sax.saxutils import escape
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
SOURCE_SNAPSHOT = DOCS / 'source-snapshot.zip'
PREPARED_DATE = '2026-12-11'
SOURCE_FILES = {
    'data/core/monthly.csv': 'bfda741f7bddaad6d68f4abf74ebfd022232b276',
    'data/core/summary.csv': '7ab4dec2b6141003520909f0ccda9bdec771b984',
    'data/core/README.md': '47b78371d8a04df971c428829d03576cb800d918',
    'data/risk/stress.csv': '938c385cd085ccc228e97f132b086077ce22256d',
    'data/risk/stress_daily.csv': 'b48d697f3ca264932eb4f0e661ce0a9b383a9acd',
    'data/risk/stress_monthly.csv': '4f06533a5c0c9626cc10f145bd4d95adec3e7a1a',
    'data/risk/funding.csv': '0e28ce12cf39c257de13afb60c7f58d723009076',
    'data/risk/stress.md': '0921e052fe60839ebe21b840bb00611d97d71176',
}
NAVY, TEAL, MUTED = '#173548', '#008994', '#59738A'
PALE, GRID, RED = '#EDF4F7', '#CCDDE6', '#C84F56'


def number(value, places=0):
    q = Decimal(1).scaleb(-places)
    return f'{Decimal(str(value)).quantize(q, rounding=ROUND_HALF_UP):,.{places}f}'


def money(value, places=0):
    v = Decimal(str(value))
    return ('-$' if v < 0 else '$') + number(abs(v), places)


def source_text(path):
    expected = SOURCE_FILES[path]
    with ZipFile(SOURCE_SNAPSHOT) as archive:
        raw = archive.read(path)
    digest = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
    if digest != expected:
        raise ValueError(f'Pinned source hash mismatch: {path}')
    return raw.decode('utf-8')


def read_csv(path):
    return list(csv.DictReader(io.StringIO(source_text(path))))


def total(rows, key):
    return sum((Decimal(row[key]) for row in rows), Decimal(0))


def load_metrics():
    for path in SOURCE_FILES:
        source_text(path)
    rows = read_csv('data/core/monthly.csv')
    summary = read_csv('data/core/summary.csv')[0]
    import calendar
    for r in rows:
        y,mo = map(int, r['auction_month'].split('-'))
        r.update(pnl=r['modeled_net_trading_pnl_usd'], period_start=r['auction_month'],
                 period_end=date(y,mo,calendar.monthrange(y,mo)[1]).isoformat())
    summary.update(total_pnl=summary['modeled_total_net_trading_pnl_usd'],
                   max_pnl_drawdown=summary['max_auction_pnl_drawdown_usd'],
                   annualized_pnl_mean_to_stdev=summary['annualized_pnl_sharpe'],
                   peak_modeled_funding=summary['peak_modeled_funding_usd'])
    values = [Decimal(r['pnl']) for r in rows]
    cumulative, peak, drawdown = Decimal(0), Decimal(0), Decimal(0)
    series = []
    for row, value in zip(rows, values):
        cumulative += value
        peak = max(peak, cumulative)
        drawdown = min(drawdown, cumulative - peak)
        series.append((date.fromisoformat(row['period_end']), float(cumulative), float(cumulative - peak)))
    sharpe = statistics.mean(float(x) for x in values) / statistics.stdev(float(x) for x in values) * math.sqrt(12)
    assert len(rows) == int(summary['auction_count']) == 59
    assert abs(sum(values) - Decimal(summary['total_pnl'])) < Decimal('0.30')
    assert abs(drawdown - Decimal(summary['max_pnl_drawdown'])) < Decimal('0.02')
    assert abs(sharpe - float(summary['annualized_pnl_mean_to_stdev'])) < 0.000001
    years = {year: [r for r in rows if r['period_start'].startswith(year)] for year in sorted({r['period_start'][:4] for r in rows})}
    cases = {r['case_id']: r for r in read_csv('data/risk/stress.csv')}
    daily = read_csv('data/risk/stress_daily.csv')
    for r in daily:
        r.update(net=r['modeled_net_trading_pnl_usd'],pnl_drawdown=r['drawdown_from_prior_peak_usd'])
        net = Decimal(r['congestion_settlement_usd']) + Decimal(r['auction_acquisition_pnl_usd']) - Decimal(r['auction_fees_usd'])
        assert abs(net - Decimal(r['net'])) < Decimal('0.00001')
    event = [r for r in daily if '2022-12-23' <= r['delivery_date_ept'] <= '2022-12-26']
    assert abs(total(event,'net') - Decimal(cases['elliott']['modeled_net_trading_pnl_usd'])) < Decimal('0.00001')
    funding = read_csv('data/risk/funding.csv')
    peak_funding = max(funding, key=lambda r: Decimal(r['requirement']))
    assert Decimal(peak_funding['requirement']).quantize(Decimal('0.01')) == Decimal(summary['peak_modeled_funding'])
    best = sorted(values, reverse=True)
    return dict(rows=rows, summary=summary, series=series, years=years, cases=cases,
                daily=daily, peak_funding=peak_funding, sharpe=sharpe,
                positive=sum(x > 0 for x in values), negative=sum(x < 0 for x in values), zero=sum(x == 0 for x in values),
                top_one_share=float(best[0] / sum(values) * 100), top_three_share=float(sum(best[:3]) / sum(values) * 100),
                ex_one_annual=(sum(values) - best[0]) / 59 * 12,
                ex_three_annual=(sum(values) - sum(best[:3])) / 59 * 12,
                december_dd=min(Decimal(r['pnl_drawdown']) for r in daily))


def draw_chart(m, output):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'text.color': NAVY,
                         'axes.labelcolor': MUTED, 'xtick.color': MUTED, 'ytick.color': MUTED})
    dates = [date(2021, 12, 31)] + [r[0] for r in m['series']]
    equity = [0] + [r[1] for r in m['series']]
    draw = [0] + [r[2] for r in m['series']]
    fig, (ax, dd) = plt.subplots(2, 1, figsize=(11.5, 4.2), sharex=True,
                                 gridspec_kw={'height_ratios': [2.1, 1], 'hspace': .29})
    ax.plot(dates, equity, color=TEAL, linewidth=1.8, marker='o', markersize=2)
    ax.set_title('Cumulative modeled trading P&L by auction vintage', loc='left', fontsize=11, fontweight='bold', pad=8)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: '$0' if x == 0 else f'${x/1e6:.0f}m'))
    ax.set_yticks([0, 2e6, 4e6, 6e6, 8e6])
    ax.set_ylim(-150000, 9200000)
    ax.annotate('$8.41m', (dates[-1], equity[-1]), xytext=(-2, 8), textcoords='offset points',
                ha='right', color=TEAL, fontsize=10, fontweight='bold')
    dd.plot(dates, draw, color=RED, linewidth=1.1)
    dd.fill_between(dates, draw, 0, color=RED, alpha=.08)
    dd.set_title('Drawdown in the same monthly auction series', loc='left', fontsize=9, color=RED, pad=4)
    dd.yaxis.set_major_formatter(FuncFormatter(lambda x, _: '$0' if x == 0 else f'-${abs(x)/1000:.0f}k'))
    dd.set_yticks([0, -200000, -400000]); dd.set_ylim(-420000, 15000)
    dd.annotate('Maximum: $303,426', (date(2025, 11, 30), -303426), xytext=(-90, -18),
                textcoords='offset points', fontsize=8, color=RED,
                bbox=dict(facecolor='white', edgecolor='none', pad=1))
    dd.set_xticks([date(y, 1, 1) for y in range(2022, 2027)] + [date(2026, 11, 30)])
    dd.set_xticklabels(['Jan 2022', 'Jan 2023', 'Jan 2024', 'Jan 2025', 'Jan 2026', 'Nov 2026'])
    dd.get_xticklabels()[-1].set_ha('right')
    for axis in (ax, dd):
        axis.grid(axis='y', color=GRID, linewidth=.6); axis.set_axisbelow(True)
        axis.spines[['top', 'left', 'right']].set_visible(False)
        axis.spines['bottom'].set_color(GRID)
        axis.tick_params(axis='both', length=0, pad=5, labelsize=8)
        axis.set_xlim(date(2021, 12, 31), date(2027, 1, 15))
    fig.subplots_adjust(left=.085, right=.99, top=.89, bottom=.13)
    fig.savefig(output, dpi=200, facecolor='white'); plt.close(fig)


class Brief:
    def __init__(self, path, end):
        from matplotlib import font_manager
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.pdfgen.canvas import Canvas
        for key, weight in [('D', 'normal'), ('DB', 'bold')]:
            pathfont = font_manager.findfont(font_manager.FontProperties(family='DejaVu Sans', weight=weight))
            pdfmetrics.registerFont(TTFont(key, pathfont))
        pdfmetrics.registerFontFamily('D', normal='D', bold='DB', italic='D', boldItalic='DB')
        self.c = Canvas(str(path), pagesize=(612, 792), invariant=1, pageCompression=1)
        self.c.setTitle('PJM FTR Trading | CurrentIQ Investor Brief')
        self.c.setAuthor('CurrentIQ LLC')
        self.c.setCreator('CurrentIQ Research')
        self.c.setSubject(f'Historical simulation Jan 2022-Nov 2026; prepared {PREPARED_DATE}; median endpoint participation')
        self.end = end
        self.page = 0

    def text(self, text, x, y, size=10, bold=False, color=NAVY, align='left'):
        from reportlab.lib.colors import HexColor
        self.c.setFillColor(HexColor(color))
        self.c.setFont('DB' if bold else 'D', size)
        {'left': self.c.drawString, 'right': self.c.drawRightString, 'center': self.c.drawCentredString}[align](x, y, text)

    def paragraph(self, text, x, top, width=516, size=10, leading=14, color=NAVY, bold=False):
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.platypus import Paragraph
        from reportlab.lib.colors import HexColor
        p = Paragraph(text, ParagraphStyle('body', fontName='DB' if bold else 'D', fontSize=size,
                       leading=leading, textColor=HexColor(color), spaceAfter=0))
        _, height = p.wrap(width, 1000)
        p.drawOn(self.c, x, top - height)
        return top - height

    def box(self, x, top, w, h, fill=PALE, radius=4):
        from reportlab.lib.colors import HexColor
        self.c.setFillColor(HexColor(fill))
        self.c.roundRect(x, top - h, w, h, radius, fill=1, stroke=0)

    def section(self, text, top):
        self.text(text, 48, top, 12.2, True)
        return top - 11

    def table(self, rows, widths, top, size=9.0, right=(), row_heights=None, padding=6):
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.platypus import Table, TableStyle, Paragraph
        from reportlab.lib.colors import HexColor
        body = []
        for i, row in enumerate(rows):
            line = []
            for j, cell in enumerate(row):
                style = ParagraphStyle('cell', fontName='DB' if i == 0 else 'D', fontSize=size,
                                       leading=size + 3, textColor=HexColor(NAVY), alignment=2 if j in right else 0)
                line.append(Paragraph(str(cell), style))
            body.append(line)
        t = Table(body, colWidths=widths, rowHeights=row_heights, hAlign='LEFT')
        t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), HexColor(PALE)),
                              ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                              ('LEFTPADDING', (0, 0), (-1, -1), 8),
                              ('RIGHTPADDING', (0, 0), (-1, -1), 8),
                              ('TOPPADDING', (0, 0), (-1, -1), padding),
                              ('BOTTOMPADDING', (0, 0), (-1, -1), padding),
                              ('LINEBELOW', (0, 0), (-1, -1), .45, HexColor(GRID))]))
        _, height = t.wrap(516, 720)
        t.drawOn(self.c, 48, top - height)
        return top - height

    def new_page(self, label):
        from reportlab.lib.colors import HexColor
        if self.page:
            self.c.showPage()
        self.page += 1
        self.c.setStrokeColor(HexColor(NAVY))
        self.c.setLineWidth(4)
        self.c.line(48, 754, 564, 754)
        self.text('CurrentIQ', 48, 731, 13.2, True)
        self.text('PJM FTR / ' + label.upper(), 564, 732, 8.2, color=MUTED, align='right')
        self.c.setStrokeColor(HexColor(GRID))
        self.c.setLineWidth(.5)
        self.c.line(48, 719, 564, 719)
        self.c.line(48, 41, 564, 41)
        self.text('Prepared 11 Dec 2026  |  Jan 2022-Nov 2026 simulation  |  Hypothetical research', 48, 29, 7.1, color=MUTED)
        self.text(f'{self.page} / 3', 564, 29, 7.1, color=MUTED, align='right')

    def sources(self, html):
        self.paragraph(html, 48, 57, size=7.5, leading=10, color=MUTED)


def build_pdf(m, chart):
    from reportlab.lib.utils import ImageReader
    base = 'https://github.com/jameskim247/pjm-ftr-paper-track-record/blob/main/'
    overview = base + 'docs/pjm-ftr-investor-overview.md'
    link = lambda label, url: f'<link href="{escape(url, {chr(34): "&quot;"})}" color="{TEAL}">{label}</link>'
    s, e, peak = m['summary'], m['cases']['elliott'], m['peak_funding']
    b = Brief(DOCS / 'currentiq-pjm-ftr-investor-brief.pdf', m['rows'][-1]['period_end'])

    b.new_page('Partnership overview')
    b.text('MONTHLY FINANCIAL TRANSMISSION RIGHTS', 48, 696, 9, True, TEAL)
    b.text('PJM FTR Trading', 48, 662, 28, True)
    b.text('A capital and execution partnership', 48, 640, 14.1, color=TEAL)
    b.paragraph("CurrentIQ seeks a partner to evaluate a systematic monthly PJM FTR portfolio. "
                "Proprietary research and auction portfolios would be combined with the partner's "
                'market access, execution, collateral and risk mandate.', 48, 622, size=10.2, leading=13.5)
    cards = [('$8.41m', 'Modeled trading P&amp;L<br/>59 auction vintages'),
             ('$1.71m', 'Annualized mean<br/>modeled trading P&amp;L'),
             ('$303k', 'Maximum auction-<br/>vintage drawdown'),
             (number(m['sharpe'], 3), 'Annualized monthly<br/>dollar-P&amp;L Sharpe')]
    for x, (value, label) in zip((48, 180, 312, 444), cards):
        b.box(x, 570, 120, 67)
        b.text(value, x + 10, 536, 22, True)
        b.paragraph(label, x + 10, 526, width=100, size=7.5, leading=10, color=MUTED)
    b.box(48, 492, 516, 47)
    b.paragraph('<b>Evidence basis:</b> Jan 2022-Nov 2026 historical simulation; median endpoint participation. '
                'Trading P&amp;L deducts variable auction fees at published clearing prices, before financing and '
                'the additional size penalty. Actual execution remains to be established.',
                60, 484, width=492, size=8.3, leading=10.8)
    b.c.drawImage(ImageReader(str(chart)), 48, 250, width=516, height=188.5, mask='auto')
    b.section('Results by originating-auction year', 235)
    table = [['Auction year', 'Vintages', 'Modeled trading P&amp;L']]
    for year, rows in m['years'].items():
        table.append([year if year != '2026' else '2026 through November', str(len(rows)),
                      '<b>' + money(total(rows, 'pnl')) + '</b>'])
    bottom = b.table(table, [238, 83, 195], 224, size=8.7, right=(1, 2), padding=4.7)
    bottom = b.paragraph('35 positive, 6 losing and 18 no-order auction vintages. No live trading results are presented. '
                '<b>December 2022 delivery-day drawdown reached $443,984</b>; see page 2 for its separate time basis.',
                48, bottom - 8, size=8.1, leading=10.6, color=MUTED)
    assert bottom >= 67, f'Page 1 body enters footer: {bottom}'
    b.sources('Sources: ' + link('monthly ledger', base + 'data/core/monthly.csv') + ' / '
              + link('summary and accounting', base + 'data/core/README.md') + ' / '
              + link('full overview', overview))

    b.new_page('Risk, execution and funding')
    b.text('HELD POSITIONS, LOSSES AND FUNDING', 48, 696, 9, True, TEAL)
    b.text('Two risks a partner can inspect', 48, 666, 24, True)
    b.paragraph('An FTR obligation earns or pays the day-ahead congestion-price difference between its sink and '
                'source. Auction acquisition credits can be exceeded by adverse delivery congestion. Both cases '
                'below use the same frozen historical book and modeled fills.', 48, 646, size=9.6, leading=13)
    b.section('Completed historical risk cases', 594)
    losses = [
        ['Case and measurement', 'Modeled result and recovery'],
        ['<b>Winter Storm Elliott</b><br/>23-26 Dec 2022<br/>Eastern delivery dates',
         '<b>-$356,122 over four days;</b> daily-close event drawdown was $356,122. '
         '24 Dec was worst at <b>-$139,633</b>. The full December book ended at -$176,421; '
         'daily drawdown reached <b>$443,984 on 28 Dec</b> from the 22 Dec peak, without recovery by month-end.'],
        ['<b>October-November 2025</b><br/>Originating auctions',
         '<b>-$303,426 across two auction vintages.</b> October lost $8,060; November lost $295,366. '
         'The cumulative auction series regained its September 2025 peak in the January 2026 vintage.']
    ]
    bottom = b.table(losses, [155, 361], 581, size=8.8, padding=6)
    bottom = b.paragraph('Delivery-day P&amp;L allocates acquisition cost and modeled deductions across class hours. '
                'Auction P&amp;L assigns both delivery months to the originating auction. Neither series is an account cash balance.',
                48, bottom - 8, size=8.2, leading=10.8, color=MUTED)
    top = bottom - 13
    b.box(48, top, 516, 55)
    b.paragraph('<b>Elliott reconciliation:</b> -$516,884 congestion settlement + $160,845 auction acquisition '
                'credits - $83 in auction fees ≈ <b>-$356,122</b>.<br/>'
                'All 96 event hours were covered for the modeled positions; 37,986 filled MWh. '
                'Price coverage does not establish actual awards.',
                59, top - 7, width=494, size=8.5, leading=11.2)
    y = top - 76
    b.section('Peak modeled funding: $5.65m on 20 January 2026', y)
    funding_rows = [['Component at the modeled peak', 'USD'],
                    ['Reserved credit', money(peak['reserved'])],
                    ['Delivery-loss stress', money(peak['loss'])],
                    ['Modeled equity shortfall', money(peak['equity_shortfall'])],
                    ['Mark-to-auction component', money(peak['mta'])],
                    ['<b>Total modeled funding</b>', '<b>' + money(peak['requirement']) + '</b>']]
    bottom = b.table(funding_rows, [366, 150], y - 13, size=8.6, right=(1,), padding=4)
    bottom = b.paragraph('This was the only modeled day above the <b>$5.5m pre-bid envelope</b>, by <b>$146,180</b>. '
                'Funding uses a separate ledger including financing and the size penalty. Its modeled calendar extends '
                'through 20 Dec 2026; partner-specific credit, timing and liquidity need reconciliation.',
                48, bottom - 8, size=8.2, leading=10.8, color=MUTED)
    bottom = b.paragraph('<b>Execution basis:</b> 50 MW non-hub endpoint cap. The model applies median participation '
                'of 51.5% for prompt and 24.3% for second-month delivery to published endpoint award volume; '
                'the tighter endpoint limits fills. These are not the fill rates of our submitted orders.',
                48, bottom - 10, size=8.4, leading=11.1)
    assert bottom >= 67, f'Page 2 body enters footer: {bottom}'
    b.sources('Sources: ' + link('risk and reconciliations', base + 'data/risk/stress.md') + ' / '
              + link('funding series', base + 'data/risk/funding.csv') + ' / '
              + link('PJM FTR mechanics', 'https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf'))

    b.new_page('Partnership and next steps')
    b.text('A SCOPED COMMERCIAL ENGAGEMENT', 48, 696, 9, True, TEAL)
    b.text('A path to a partner decision', 48, 665, 25, True)
    steps = [
        ('01', 'Technical review',
         'Review the frozen auction portfolios, historical input timing and modeled fills. Reconcile '
         'Elliott delivery exposure, the 2025 loss and the funding peak. Agree on the portfolio and initial size.'),
        ('02', 'Paid execution and capital assessment',
         'Map one portfolio to a qualified PJM participant arrangement. Deliver bid-format and settlement reviews, '
         'endpoint concentration, funding and cost analysis, and a proposed forward mandate.'),
        ('03', 'Frozen, independently witnessed evaluation',
         'Fix strategy, eligible products, sizing, cutoff, costs and loss limits before measurement. '
         'Preserve pre-close decisions and reconcile awards through delivery. The first planned paper auction is January 2027.')
    ]
    top = 618
    for num, title, body in steps:
        b.text(num, 48, top - 4, 23, True, TEAL)
        b.text(title, 87, top, 13, True)
        end = b.paragraph(body, 87, top - 12, width=477, size=10, leading=14)
        top = end - 27
    roles = [['CurrentIQ would provide', 'Partner would provide'],
             ['Proprietary research and model maintenance; monthly auction portfolios; agreed bid files; '
              'exposure diagnostics and reconciliation support.',
              'Qualified PJM market access and execution; collateral and funding; settlement access; '
              'portfolio risk approval and oversight.']]
    bottom = b.table(roles, [258, 258], top + 3, size=9.4, padding=6)
    bottom = b.paragraph('CurrentIQ retains its existing models and software; partner use rights and commercial terms '
                         'would be agreed. A capital allocation follows the assessment and satisfactory forward evidence.',
                         48, bottom - 12, size=9.5, leading=13)
    top = bottom - 16
    b.box(48, top, 516, 54, NAVY)
    b.text('Discuss a scoped execution assessment', 61, top - 20, 12.6, True, '#FFFFFF')
    b.paragraph('James Kim, PhD / Founder and CEO, CurrentIQ LLC<br/>'
                '<link href="mailto:james@currentiq.app" color="#FFFFFF">james@currentiq.app</link> / '
                '<link href="https://currentiq.app" color="#FFFFFF">currentiq.app</link>',
                61, top - 29, width=490, size=8.7, leading=11, color='#FFFFFF')
    bottom = b.paragraph('PhD, applied economics, Purdue; research at Lawrence Berkeley National Laboratory; '
                'virtual and FTR trading experience at Tenaska Power Services. Team information supplied by CurrentIQ.',
                48, top - 64, size=8.1, leading=10.8, color=MUTED)
    bottom = b.paragraph('<b>Sharpe:</b> 1.770 for all 59 Jan 2022-Nov 2026 auction vintages, including 18 zeros. '
                'Mean monthly dollar P&amp;L / sample standard deviation x sqrt(12), with a zero benchmark. '
                'The snapshot contains no signed prospective commitments. Historical simulations do not establish future performance.',
                48, bottom - 14, size=8.1, leading=10.8, color=MUTED)
    assert bottom >= 67, f'Page 3 body enters footer: {bottom}'
    b.sources('Sources: ' + link('prospective schedule', base + 'STATUS.md') + ' / '
              + link('proof process', base + 'proof/README.md') + ' / '
              + link('full methodology and team sources', overview))
    b.c.save()


def main():
    DOCS.mkdir(exist_ok=True)
    assets = DOCS / 'assets'
    assets.mkdir(exist_ok=True)
    metrics = load_metrics()
    chart = assets / 'pjm-ftr-performance.png'
    draw_chart(metrics, chart)
    build_pdf(metrics, chart)
    print(f"Built 3-page brief from {SOURCE_SNAPSHOT.name}; {len(metrics['rows'])} auction vintages, "
          f"modeled P&L {money(metrics['summary']['total_pnl'])}, monthly P&L Sharpe {metrics['sharpe']:.6f}.")


if __name__ == '__main__':
    main()

