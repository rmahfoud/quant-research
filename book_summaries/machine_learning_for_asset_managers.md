---
title: "Machine Learning for Asset Managers"
author: "Marcos M. López de Prado"
publisher: "Cambridge University Press"
year: "2020"
isbn: "9781108792899"
asin: "1108792898"
slug: "machine_learning_for_asset_managers"
description: "López de Prado's guide to machine learning for investment research: denoising, clustering, feature importance, portfolio construction, false discoveries."
copyright: "© True Positive Technologies, LP 2020"
---

# Machine Learning for Asset Managers

### Marcos M. López de Prado (Cambridge University Press, 2020)

A short, technical book for asset managers and finance academics, with Python snippets for most methods. It shows how machine learning can help build financial theories, and it tests its methods on simulated data where the right answer is known. It covers covariance cleaning, grouping of related assets, portfolio construction and the risk of mistaking luck for skill, and it offers no trading strategies.

---

## Abstract

López de Prado argues that a successful investment strategy implements a theory, and that machine learning serves asset managers best as a means of discovering such theories. He regards a strategy without a theory as likely to be false. A backtest can expose a false strategy but cannot prove a true one. Machine learning can identify which variables matter before the researcher assumes how they are related.

The book develops a sequence of methods. It uses random matrix theory to separate noise from signal in a covariance matrix. It adds distances from information theory that capture nonlinear dependence, and it presents a clustering algorithm that selects the number of clusters. It compares ways to label financial outcomes, including one based on the most significant price trend. It then measures the importance of groups of related features, because p-values and single-feature measures become unreliable when features are correlated. For portfolios, it optimizes within clusters first and across clusters second. In the book's simulations, cleaning the covariance matrix cut the error in minimum variance weights by about 60 percent, against 30 percent for a standard shrinkage method. In a separate simulation, clustered optimization cut the error in minimum variance weights by 47 percent relative to standard optimization.

The last part addresses false discoveries. If one strategy in 100 is true, about 86 percent of the strategies that pass a conventional 5 percent test, with 80 percent power, are false. The expected best Sharpe ratio among many strategies with no skill rises with the number of trials. The book recommends recording all trials and clustering them to estimate how many were effectively independent. It then corrects the Sharpe ratio or its significance level for that number and for non-Normal returns. The performance evidence for the methods comes from simulations, not from live or historical investment results.
