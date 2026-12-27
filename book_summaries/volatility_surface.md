---
title: "The Volatility Surface"
subtitle: "A Practitioner's Guide"
author: "Jim Gatheral"
publisher: "John Wiley & Sons"
year: "2006"
isbn: "9780471792512"
asin: "0471792519"
slug: "volatility_surface"
description: "Gatheral's guide to modeling the implied volatility surface: local and stochastic volatility, jumps, default risk, exotic options and variance swaps."
copyright: "© 2006 by Jim Gatheral"
---

# The Volatility Surface

### A Practitioner's Guide — Jim Gatheral (John Wiley & Sons, 2006)

Jim Gatheral, a practitioner who taught this material at New York University, explains why options on the same asset trade at different implied volatilities and what that implies for pricing. The book suits traders, quantitative analysts and students who know option theory and stochastic calculus. It prices the same products under competing models and reports how real structured bonds performed.

---

## Abstract

Jim Gatheral argues that fitting the prices of European options is not enough to value other derivatives. Models that agree on every European option can still imply different future behavior of volatility. The book rests on two results. Local variance is the expected instantaneous variance, given that the stock price ends at the strike. Implied variance is approximately the average of local variance along the most probable path from today's price to the strike. Together they give the approximate shape of the volatility surface that a model generates.

The book applies these results to the Heston model and to S&P 500 options from September 2005. Stochastic volatility fits long expirations acceptably and produces a skew that is much too flat for short ones. Adding jumps in the stock price reproduces the main features of the surface, while a model that also has jumps in volatility has more parameters and is harder to fit. All models with stochastic volatility and jumps generate surfaces of similar shape, so one day's prices reveal little about the dynamics. For single stocks, default risk explains much of the skew when credit spreads are high.

The later chapters compare a local volatility model and a stochastic volatility model that agree on European options. Local volatility predicts future skews that are too flat, so it misprices products that depend on them. For one capped and floored bond, with illustrative parameters, the expected annual coupon is 2.55 percent under local volatility and 3.53 percent under stochastic volatility. For another structure the author's intuition failed, and he recommends varying the modeling assumptions as well as the parameters. Variance swaps depend much less on the model. If prices move continuously, a portfolio of European options and a position in the stock replicate them. Jumps of realistic size change the value little. Volatility swaps and options on variance need more assumptions, although Gatheral argues that European option prices constrain their values tightly in practice.
