# C3 | PJM monthly financial transmission rights

## Historical C3 ×4 simulation

| Auction year | Net profit | Sharpe | Drawdown within year |
|---|---:|---:|---:|
| 2022 | $1,716,350 | 2.214 | −$20,063 |
| 2023 | $1,676,301 | 1.463 | −$66,202 |
| 2024 | $421,560 | 1.814 | −$105,943 |
| 2025 | $1,108,073 | 1.803 | −$101,822 |
| 2026 through November | $2,079,981 | 3.041 | −$5,441 |

Net profit is $7,002,265 in total and $1,424,189 annualized. Sharpe is 1.880. Setting the best auction to zero leaves $1,189,120 per year. Through 2025 alone the result is $1,230,571 per year at Sharpe 1.626. Model selection used this history, including 2026. These figures are hypothetical.

## Orders and execution

C3 uses prior directional purchases, historical price and payout scenarios, and hourly congestion relationships. It limits concentration by endpoint and monitored facility. Unclassified nodes remain separate. Historical correlations can miss common future losses. C3 ×4 multiplies final base MW by four before clearing. Its exposure limits scale too.

Crossing orders share endpoint volume. A second cap uses directional purchase totals. After the historical fill adjustment the model retains 90% of incremental modeled awards above the unscaled prior-purchase benchmark. Individual awards are uncertain.

Lower-quartile execution earns $1,228,575 annually at Sharpe 1.933. Reducing profitable unmatched median fills by 10% gives $1,268,839 at 1.792. Requiring an exact public purchase gives $602,503 at 1.997. Prices stay fixed at published levels. All scenarios exclude price impact, financing and overhead and deduct auction and holder fees.

## Capital and decision history

The primary model peaks at $4.114M of funding. Auction drawdown reaches $105,943 and delivery-month drawdown reaches $183,539. Four days in December 2022 lost $248,992. A larger book can experience greater losses and require more collateral.

January 2027 is a separate C3 ×5 paper decision built from archived eligibility, auction files and congestion data. The candidate pool was regenerated. Exact equivalence with the historical candidate builder is unverified. The optional aggregate Data Miner override was unavailable in the upstream historical gate replay, which used F3 history. Pre-bid information was reconstructed after the original cutoff. The replacement commitment predates the auction close. Prior positions were excluded. February 2027 and later auctions revert to C3 ×4.
