# PJM FTR investor and partner materials

Prepared **December 11, 2026**. Historical simulation: **January 2022-November 2026**, 59 originating-auction vintages, using the published median endpoint-participation series.

- [CurrentIQ PJM FTR investor brief (PDF)](currentiq-pjm-ftr-investor-brief.pdf) - three pages covering performance, risk and funding, and the proposed partnership.
- [PJM FTR investor overview (Markdown)](pjm-ftr-investor-overview.md) - detailed methodology, execution assumptions, risk cases, funding, and source links.
- [Performance chart](assets/pjm-ftr-performance.png) - cumulative modeled trading P&L and drawdown by originating auction.

The risk cases are **Winter Storm Elliott, December 23-26, 2022**, and **October-November 2025 originating auctions**. The documents distinguish the $303,426 maximum auction-vintage drawdown from the larger $443,984 December 2022 delivery-day drawdown. These are hypothetical research results, with modeled awards and costs; the documents do not present executed-trading performance.

## Source snapshot

The [dated source snapshot](source-snapshot.zip) contains the exact ledger and risk inputs used in this edition. The links in the overview point to the current record.

## Rebuild the PDF and chart

From the repository root, with Python, `matplotlib`, `reportlab`, and DejaVu Sans fonts installed:

```bash
python scripts/investor_materials.py
```

The builder verifies the checksums of the archived sources. The Markdown overview is maintained editorially. Review the PDF page renders and both documents' figures when preparing a new edition.

The existing source checks remain:

```bash
python scripts/verify.py
python scripts/verify_risk.py
```
