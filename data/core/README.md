# Auction record

[Monthly results](monthly.csv) use median execution by originating auction. Both deliveries stay with the auction that produced the order. Net equals funded congestion settlement plus signed acquisition cash flow less auction and holder fees. Negative purchase prices produce positive cash flow. Impact and financing are zero.

[Summary](summary.csv) annualizes the mean of all monthly net amounts, including idle months, by 12. Sharpe divides the mean by sample standard deviation and multiplies by the square root of 12. Drawdown measures cumulative losses from the prior high including a zero starting balance. Funding is the maximum daily modeled requirement.

The first 59 rows are C3 ×4 simulations through November 2026. Subsequent paper rows require a signed decision and reconciled settlement. The January 2027 auction uses C3 ×5 for both deliveries. Later auctions use C3 ×4. [Schedule](../../proof/schedule.json)
