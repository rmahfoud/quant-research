---
title: "Quantitative Risk Management"
subtitle: "Concepts, Techniques and Tools (Revised Edition)"
author: "Alexander J. McNeil, Rüdiger Frey and Paul Embrechts"
publisher: "Princeton University Press"
year: "2015"
isbn: "9780691166278"
asin: "0691166277"
slug: "quantitative_risk_management"
description: "McNeil, Frey and Embrechts on the statistics of financial risk: risk measures, GARCH, extreme value theory, copulas, credit portfolios and capital."
copyright: "© 2015 by Princeton University Press"
---

# Quantitative Risk Management

### Concepts, Techniques and Tools (Revised Edition) — Alexander J. McNeil, Rüdiger Frey and Paul Embrechts (Princeton University Press, 2015)

A textbook and reference on the statistics of financial risk, for students, risk professionals and researchers. It brings together methods from finance, statistics and actuarial science to model large losses and the tendency of losses to occur together. It applies them to market, credit and operational risk, and to the capital that banks and insurers must hold.

---

## Abstract

McNeil, Frey and Embrechts argue that quantitative risk management must model extreme outcomes and the dependence between them. Models built on the normal distribution and on correlation alone understate the chance of large joint losses. They treat risk as the distribution of the loss on a portfolio. Value-at-risk is a quantile of that distribution, ignores the size of losses beyond it and can penalize diversification. Expected shortfall averages the losses beyond value-at-risk and always recognizes diversification, but is harder to backtest.

The methods follow from the behaviour of financial data. Daily returns have clustered volatility, tails heavier than the normal distribution, and extremes that occur together across assets. The book models these features with GARCH processes, extreme value theory, normal mixtures and copulas. Correlation describes dependence fully only for a limited family of distributions. In one example, five stocks have pairwise correlation 0.5. A t copula with four degrees of freedom makes a day when all five fall below their 1% quantiles more than seven times as frequent as under a Gaussian copula with the same correlation. When only the individual loss distributions are known, the value-at-risk of the total can exceed the sum of the individual figures.

In a backtest on one portfolio over 2005 to 2012, historical simulation that rescales each risk factor by a volatility forecast outperformed plain historical simulation, the most popular method among banks. In loan portfolios, default correlations below 1% make extreme losses much larger than under independence, and the choice of copula changes high quantiles of the default count severalfold. The Basel capital formula is the large-portfolio limit of a one-factor Gauss model. A Gauss copula with one correlation parameter cannot match all credit index tranche prices at once. Collateral equal to market value does not remove counterparty risk when one default raises the credit spreads of other firms. The authors hold that quantitative methods were not the main cause of the 2007 to 2009 crisis and remain part of the solution when users apply them correctly. They recommend complementing risk measures based on the loss distribution with hypothetical scenarios.
