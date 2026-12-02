# Decisions

This file is the history of the project. Append an entry when a choice changes the work: the quantity, the data, the split, the model, the loss, or the action. Leave old entries in place. A later entry can reverse an earlier one. If a result depends on a random draw, record the seed under Why. The split entry records the cutoff date, or the seed and the fraction. The pull request that merges the code names this entry.

## 2026-03-02: Question and forecast quantity

- Decision. Forecast each of nine sector ETFs' next-month excess return over the one-month Treasury bill rate, in percentage points per month, and test whether Bayesian shrinkage of the predictor coefficients lowers out-of-sample mean squared error relative to OLS.
- Why. The investor's allocation rule needs an expected excess return for each sector. Monthly sector returns are mostly noise, so a method that guards against overfitting a 60-month window is the natural candidate.
- Alternative. Forecasting only the direction of each sector (up or down). A direction forecast cannot feed a mean–variance rule, which needs a size as well as a sign.
- Revisit. If the decision changed to a yes/no choice, such as holding a sector or not, a direction forecast would fit better.

## 2026-02-02: Data

- Decision. Yahoo Finance adjusted closes for XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY and VIX, plus the Fama–French three-factor monthly file, January 1999 to December 2025. VIX is lagged one month and MKT, SMB and HML two months, so each forecast uses only information that was published by the forecast date. The files are downloaded by `get_data.py`, not republished.
- Why. These are free, reproducible sources covering the full life of the nine original sector funds. French publishes each month's factors after the month ends, so a one-month lag could use numbers that were not yet available.
- Alternative. CRSP or Bloomberg total returns, which are cleaner but not freely available or republishable. A one-month factor lag, rejected for the reason above.
- Revisit. Access to licensed data with execution prices, or evidence that a one-month factor lag matches the actual publication dates.
- 
## 2026-04-02: Loss and action

- Decision. Each month, choose long-only sector weights w that maximize w′μ − (γ/2) w′Σw − c‖w − w_prev‖₁, with risk aversion γ = 10, trading cost c = 0.1% of the amount traded, at most 25% in any sector, and the rest in Treasury bills. μ is the model's forecast and Σ is the Ledoit–Wolf covariance of the previous 60 months. The realized loss is the negative certainty-equivalent return, CER = mean(r) − (γ/2) var(r), where r is the portfolio's monthly excess return after costs.
- Why. The CER scores outcomes with the same risk aversion the rule uses, so an overconfident forecast that leads to losses is penalized more than a missed gain.
- Alternative. Maximizing final wealth alone, rejected because it ignores the investor's dislike of losses. Maximizing the Sharpe ratio, rejected because it does not price trading costs.
- Revisit. A different investor profile, such as lower risk aversion or higher trading costs. The notebook reports how the action changes under both.

## 2026-04-02: Split

- Decision. Time split with cutoff date 2013-01-01. Forecasts for January 2004 to December 2012 (108 months) form the development period, used only to choose the prior standard deviation. Forecasts for January 2013 to December 2025 (156 months) form the test period. Every forecast is fitted on the 60 months before the month it predicts.
- Why. The decision is about future months, so the held-out data must be later in time. A rolling 60-month window lets the coefficients change as markets change.
- Alternative. A random split of months, rejected because it would fit on months after the ones it predicts. An expanding window, rejected because relations from 1999 may no longer hold in 2025.
- Revisit. If the error kept falling as the window grew, a longer or expanding window would be worth testing.

## 2026-04-02: Model

- Decision. Normal linear regression of each sector's excess return on the four standardized predictors, with a flat prior on the intercept and a Normal(0, τ²) prior on each slope. The noise variance σ² is plugged in from the OLS fit. τ is chosen from the grid 0.000625, 0.00125, 0.0025, 0.005, 0.01, 0.02, 0.04 by the lowest development-period mean squared error. The baseline is the 60-month historical mean; OLS on the same predictors is the second comparison.
- Why. Shrinking the slopes toward zero trades a little bias for much less variance, which should help when the true effects are small and the window holds 60 noisy months.
- Alternative. Cross-validated ridge regression, which gives the same point forecasts but no predictive distribution. A full Normal–Inverse-Gamma model with unknown σ², set aside to keep the update in closed form.
- Revisit. If the selected τ sits at an edge of the grid, extend the grid. If the prediction intervals under-cover, treat σ² as unknown.

## 2026-12-02: Changes from the first version of the notebook

- Decision. Two changes. The prior grid is extended below 0.0025, and the Bayesian 90% interval now uses a Student-t critical value with n − p degrees of freedom, like OLS, instead of the normal value 1.645.
- Why. In the first version, the selected τ was 0.0025, the smallest value on the grid, so the best value may lie beyond it. Using the normal critical value for one model and t for the others made the coverage comparison unequal.
- Alternative. Keeping the original grid and intervals, which would leave both problems in place.
- Revisit. If the new selected τ again sits at the edge of the grid, extend it further.




## 2026-12-02: Bayesian predictive distribution back to normal; strict data check

- Decision. Two changes. First, the Bayesian 90% interval, the probability of a positive return, and the PIT check use the normal distribution again, with variance σ̂² + x′Σₙx; this reverses the Student-t part of the entry "Changes from the first version of the notebook". Second, the notebook stops with an error when a data file's SHA-256 differs from `data/README.md`, unless `STRICT_HASH` is set to False in the Setup cell.
- Why. The model treats σ² as known once estimated, and with σ² known the predictive distribution is exactly normal. A Student-t applies only when σ² is treated as unknown, which this model does not do. A mismatched data file should not pass silently, but Yahoo re-adjusts prices after dividends, so a fresh download can legitimately differ; the switch lets a reader rerun on such a copy knowingly.
- Alternative. Keeping the Student-t interval, rejected because it does not follow from the model's own assumptions. Only warning on a hash mismatch, rejected because a warning is easy to miss.
- Revisit. If σ² is made unknown with a Normal–Inverse-Gamma prior, the Student-t predictive distribution becomes the correct one.


## 2026-12-02: Clarification of data availability and predictive uncertainty

- Decision. Keep the one-month VIX lag and two-month Fama–French factor lag, but describe them as conservative measures to reduce look-ahead risk rather than proof of exact historical publication timing. Keep the Normal Bayesian predictive approximation conditional on the OLS plug-in estimate of the noise variance.
- Why. The lag choices do not independently verify each historical release date. The Normal predictive calculation follows the fitted plug-in variance model, but it does not propagate uncertainty in the estimation of that variance.
- Alternative. Reconstruct historical factor publication dates and fit a full Bayesian model for unknown noise variance. Neither is necessary for the current course comparison, but both could improve calibration.
- Revisit. If release-date evidence shows the lag is insufficient, change the alignment and rerun the analysis; if interval calibration is unreliable, model noise-variance uncertainty explicitly.
