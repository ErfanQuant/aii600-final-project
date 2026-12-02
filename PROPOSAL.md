# Proposal

## Hypothesis

Bayesian shrinkage of market-factor coefficients reduces out-of-sample mean squared prediction error relative to ordinary least squares (OLS) when forecasting next-month US sector ETF excess returns.

The forecast quantity is the monthly excess return of each of nine sector ETFs over the one-month Treasury bill rate, measured in percentage points, evaluated from January 2013 through December 2025 (156 months). Prediction accuracy and investment outcomes are evaluated separately.

## Data

The study uses monthly observations from January 1999 through December 2025 for the nine original US Sector SPDR ETFs (XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY), the VIX index, and the Fama–French market, SMB, HML, and risk-free factors.

ETF adjusted prices and VIX observations are downloaded from Yahoo Finance; factor data come from Kenneth French's Data Library. Monthly returns are computed from month-end adjusted closes. VIX is lagged one month and the factors two months to reduce the risk of using information unavailable at forecast time.

The observation unit is an ETF-month, with approximately 324 monthly observations per sector before alignment and missing-value filtering. Models use rolling 60-month training windows. January 2004–December 2012 is the development period; January 2013–December 2025 is the evaluation period.

Adjusted returns approximate investment outcomes but do not fully capture taxes, execution prices, or other real-world costs. The repository provides source links, reproducible download instructions, and SHA-256 checksums rather than redistributing the original datasets.

## Decision affected by the model

A hypothetical investor starts with $100,000 and rebalances monthly across nine sector ETFs and cash. Model forecasts determine which sectors are overweighted, how much capital remains in cash, and how much the investor trades.

Historical Mean, OLS, and Bayesian forecasts enter the same long-only mean–variance portfolio allocation rule:

$$
\max_{\mathbf{w}}\;
\hat{\boldsymbol{\mu}}^\top\mathbf{w}
-\frac{\gamma}{2}\mathbf{w}^\top\hat{\Sigma}\mathbf{w}
-c\|\mathbf{w}-\mathbf{w}_{\mathrm{prev}}\|_1
$$

Subject to:

$$
0\leq w_j\leq 0.25,\qquad \sum_j w_j\leq 1
$$

Here, $\hat{\boldsymbol{\mu}}$ represents predicted sector excess returns, $\hat{\Sigma}$ is the estimated covariance matrix from the previous 60 months, $\gamma=10$ is the risk-aversion coefficient, and $c=0.1\%$ is the transaction cost per dollar traded. Unallocated capital is held in cash earning the risk-free rate.

The investor considers acting aggressively on an inaccurate positive forecast more costly than missing potential upside, because unnecessary trades and realized losses reduce investment wealth.

Investment decisions are evaluated using realized portfolio growth, maximum drawdown, turnover, and certainty-equivalent returns, with equal-weight and cash portfolios as benchmarks.
