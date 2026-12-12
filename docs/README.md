# Depth 50 MW | Investor materials

[Three-page brief](currentiq-pjm-ftr-investor-brief.pdf) · [Detailed overview](pjm-ftr-investor-overview.md) · [Performance chart](assets/pjm-ftr-performance.png)

Prepared December 11, 2026. The materials cover hypothetical PJM monthly FTR results for January 2022–November 2026. Depth 50 MW replaces the earlier portfolio for the entire period. No forward returns are included.

## Source snapshot

[source-snapshot.zip](source-snapshot.zip) contains the aggregate core tables, risk tables and methodology used in this edition. The [builder](../scripts/investor_materials.py) pins each file by its Git blob digest. The tables reproduce the published P&L, monthly Sharpe, drawdown, peak funding and stress windows. Alternative execution estimates come from private simulations summarized in the risk note.

Run `python scripts/investor_materials.py` from the repository root with Matplotlib and ReportLab installed. The builder checks the input digests and key calculations, then renders the chart and PDF. The archive contains no individual orders or raw market data.
