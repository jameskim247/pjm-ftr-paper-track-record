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
    'data/core/monthly.csv': '45785e4f1b1f02bdcd4d817bb564dc0f7efef1c6',
    'data/core/README.md': '42fcfccbdbb33ea4e64e1b4a17db814af4299132',
    'data/core/summary.csv': '76525221f0781df085427e92e5397adc0f990344',
    'data/risk/funding.csv': '90aea6b06bf681f3720512a1b1c10d72b0aef988',
    'data/risk/README.md': '23472479406ec5f270650d78e66ad82f75c663a2',
    'data/risk/stress.csv': '4d859f33ca6ecdbce3605bad6f9811eec9674cf2',
    'data/risk/stress.md': '6f8e08acbace20c2d4527e0831fcd5c2c1fcb432',
    'data/risk/stress_daily.csv': '525f50340bbeae66955bfd8e374c1c4f11af0ffc',
    'data/risk/stress_details.csv': 'c289af87d214e589458f1c0fdc72b6cdd3ce0b6e',
    'data/risk/stress_monthly.csv': '5fdcd95eeb4d81a1ff105b102aa90237bfcac078',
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
    ax.set_title('Cumulative modeled trading P&L by originating auction', loc='left', fontsize=11, fontweight='bold', pad=8)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: '$0' if x == 0 else f'${x/1e6:.0f}m'))
    ax.set_yticks([0, 4e6, 8e6, 12e6, 16e6])
    ax.set_ylim(-150000, 16700000)
    ax.annotate(f'${equity[-1]/1e6:.2f}m', (dates[-1], equity[-1]), xytext=(-2, 8), textcoords='offset points',
                ha='right', color=TEAL, fontsize=10, fontweight='bold')
    dd.plot(dates, draw, color=RED, linewidth=1.1)
    dd.fill_between(dates, draw, 0, color=RED, alpha=.08)
    dd.set_title('Drawdown in the same monthly auction series', loc='left', fontsize=9, color=RED, pad=4)
    dd.yaxis.set_major_formatter(FuncFormatter(lambda x, _: '$0' if x == 0 else f'-${abs(x)/1000:.0f}k'))
    dd.set_yticks([0, -100000, -200000]); dd.set_ylim(-230000, 15000)
    dd.annotate('May 2024   −$167,489', (date(2024, 5, 31), -167489), xytext=(6, -4),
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
        self.c.setTitle('Depth 50 MW | CurrentIQ PJM FTR Investor Brief')
        self.c.setAuthor('CurrentIQ LLC')
        self.c.setCreator('CurrentIQ Research')
        self.c.setSubject(f'Historical simulation Jan 2022-Nov 2026 | prepared {PREPARED_DATE} | median participation and directional purchases')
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
                line.append(Paragraph(escape(str(cell)), style))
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
    b = Brief(DOCS / 'currentiq-pjm-ftr-investor-brief.pdf', 'Nov 2026')
    b.new_page('Historical simulation')
    b.text('Depth 50 MW', 48, 675, 28, True)
    b.text('PJM monthly financial transmission rights   /   Standard research execution', 48, 649, 11, color=TEAL)
    b.paragraph('The simulation earned money in 48 of 59 auctions. Its most important assumption is how many bids would have cleared at each endpoint. Actual awards remain unverified.', 48, 627)
    b.box(48, 580, 516, 61)
    a = m['summary']
    for x, label, v in [(60,'Annualized P&L',money(a['modeled_annualized_net_trading_pnl_usd'])),
                        (200,'Sharpe',number(m['sharpe'],3)),(290,'Max drawdown',money(a['max_pnl_drawdown'])),
                        (425,'Peak funding',money(a['peak_modeled_funding']))]:
        b.text(label, x, 561, 8.6, color=MUTED)
        b.text(v, x, 537, 14, True)
    b.c.drawImage(str(chart), 42, 314, width=526, height=192, preserveAspectRatio=True)
    rows = [['Auction period', 'Months', 'Modeled net P&L', 'Sharpe']]
    for year, entries in m['years'].items():
        pnl = [float(r['pnl']) for r in entries]
        rows.append([year if len(entries)==12 else 'Jan–Nov '+year, len(entries), money(total(entries,'pnl')),
                     number(statistics.mean(pnl)/statistics.stdev(pnl)*math.sqrt(12),3)])
    rows.append(['Full period',59,money(a['total_pnl']),number(m['sharpe'],3)])
    b.table(rows,[157,86,159,114],300,right=(1,2,3),padding=4.5)
    b.paragraph('The annualized Sharpe uses the mean and sample standard deviation of monthly dollar P&amp;L. Each observation includes all deliveries from that auction. November 2022 was idle. The 2026 row covers eleven auctions.',48,136,size=9,leading=13)
    b.paragraph('Hypothetical performance. Strategy development used this historical period, including 2026. No forward or live trading results are included.',48,90,size=9,leading=12,bold=True)
    b.sources('Source   /   CurrentIQ historical simulation, data/core/monthly.csv and data/core/summary.csv.')
    b.new_page('Execution and capacity')
    b.text('What the fill model changes',48,677,23,True)
    b.paragraph('The replay holds orders fixed and changes only the modeled quantity awarded. Higher fills can increase both profit and losses. In this replay, the directional limit reduced exposure to a large January 2026 loss.',48,650)
    b.section('Same bids, different modeled awards',582)
    b.table([['Execution assumption','Annual P&L','Sharpe','Drawdown','Funding'],
             ['Standard directional limit','$2,947,771','2.423','−$167,489','$5,634,407'],
             ['Largest buyer limit','$2,149,745','2.322','−$172,818','$4,775,704'],
             ['Endpoint participation only','$3,333,361','1.765','−$1,722,575','$8,629,106']],
             [166,90,62,100,98],566,size=8.5,right=(1,2,3,4))
    b.paragraph('The largest buyer case caps each endpoint at one buyer’s largest observed purchase in that role. The endpoint-only case removes the directional limit. Both are hypothetical sensitivities.',48,453,size=9,leading=13,color=MUTED)
    b.section('How Depth 50 MW works',393)
    for top, label, body in [
        (376,'Before bidding','The strategy uses earlier available results to select annual settings. It limits exposure to 50 MW per non-hub endpoint and time class.'),
        (315,'At clearing','Eligible orders share modeled endpoint capacity. Median participation is about 51.5% for prompt delivery and 24.3% for second-month delivery. A historical estimate applies to the third month.'),
        (244,'Directional limit','The standard also caps awards at total purchases using the same node in the same role. The tighter endpoint binds. These quantities become known after the auction, so the limit cannot guarantee downside protection.'),
        (166,'Trading costs','Net P&amp;L includes signed auction prices, payout-adjusted congestion and variable bid and holder fees. The model assumes zero price impact and financing and deducts no additional size charge.')]:
        b.text(label,48,top-10,9.4,True,TEAL)
        b.paragraph(body,155,top,width=409,size=9.5,leading=13)
    b.paragraph('Paths without an identical public purchase generated 58.8% of modeled profit. Available volume at the modeled prices remains uncertain.',48,96,size=9,leading=12,bold=True)
    b.sources('Source   /   CurrentIQ execution scenarios on 11,442 historical orders. See data/risk/stress.md.')
    b.new_page('Risk and evaluation')
    b.text('Where losses and funding peak',48,677,23,True)
    b.paragraph('Monthly auction drawdown, daily delivery losses and peak funding measure different risks. An auction can include more than one delivery month, and several auctions can tie up cash on the same day.',48,648)
    event = m['cases']['elliott']
    pnl_key = 'modeled_net_trading_pnl_usd'
    b.table([['Risk measure','Modeled result','Interpretation'],
             ['Auction drawdown','−$167,489','April and May 2024 reduced cumulative profit from the March high. The series recovered in August.'],
             ['Winter Storm Elliott',money(event[pnl_key]),'December 23–26, 2022 delivery P&L across 96 hours. December delivery totaled '+money(event['december_delivery_net_trading_pnl_usd'])+'. Daily drawdown hit $404,310.'],
             ['Oct–Nov 2025',money(m['cases']['oct_nov_2025'][pnl_key]),'Both auctions were positive under Depth. This comparison retains a stress period from the earlier portfolio.'],
             ['Funding peak',money(a['peak_modeled_funding']),'January 20, 2026. The simulation includes bid credit, losses during delivery, adverse repricing and depleted equity.']],
             [126,107,283],587,size=9.1,right=(1,),padding=7)
    b.section('Dependence on large months',345)
    b.paragraph('January 2023 contributed '+number(m['top_one_share'],1)+'% of total P&amp;L. Replacing its result with zero leaves '+money(m['ex_one_annual'])+' per year. Zeroing the three strongest auctions leaves '+money(m['ex_three_annual'])+' per year. Both tests retain all 59 months and hold subsequent orders fixed.',48,328)
    b.section('What a partner should validate',252)
    b.paragraph('Compare actual clearing quantities and prices with the model, especially on paths without a matching purchase. Check collateral on overlapping positions and stress larger awards before allocating capital. Twenty-four modeled fills used settlement proxies and contributed a combined loss of $75,992.',48,234)
    b.box(48,155,516,75)
    b.text('Execution and capital partnerships',61,133,11,True)
    b.text('James Kim, PhD   /   CurrentIQ LLC',61,112,9.5)
    b.text('james@currentiq.app    •    currentiq.app',61,95,9.5,True,TEAL)
    b.c.linkURL('mailto:james@currentiq.app',(60,90,170,108),relative=0)
    b.c.linkURL('https://currentiq.app',(184,90,270,108),relative=0)
    b.sources('Source   /   Historical funding and stress tables in the December 11, 2026 snapshot. Actual losses may be larger.')
    b.c.save()


def main():
    DOCS.mkdir(exist_ok=True)
    assets = DOCS / 'assets'
    assets.mkdir(exist_ok=True)
    metrics = load_metrics()
    chart = assets / 'pjm-ftr-performance.png'
    draw_chart(metrics, chart)
    build_pdf(metrics, chart)
    print(f"Built 3-page brief from {SOURCE_SNAPSHOT.name}; {len(metrics['rows'])} originating auctions, "
          f"modeled P&L {money(metrics['summary']['total_pnl'])}, monthly P&L Sharpe {metrics['sharpe']:.6f}.")


if __name__ == '__main__':
    main()
