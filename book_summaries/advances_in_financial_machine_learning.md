---
title: "Advances in Financial Machine Learning"
author: "Marcos López de Prado"
publisher: "John Wiley & Sons"
year: "2018"
isbn: "9781119482086"
asin: "1119482089"
slug: "advances_in_financial_machine_learning"
description: "López de Prado's methods for financial machine learning: data bars, labeling, sample weights, purged cross-validation, backtest statistics and HRP."
copyright: "Copyright © 2018 by John Wiley & Sons, Inc."
---

# Advances in Financial Machine Learning

### Marcos López de Prado (John Wiley & Sons, 2018)

A practitioner's manual for applying machine learning to investment strategies. It covers each stage of the work, from turning raw market data into samples to sizing bets and judging a backtest, and argues that methods borrowed unchanged from other fields fail on financial data. Most methods come with Python code.

---

## Abstract

López de Prado argues that machine learning fails in finance mainly because researchers apply methods built for independent, plentiful and stationary data to financial series that are none of these, and because firms organize quantitative research as isolated individual efforts. He proposes a production-chain organization and a remedy for each stage of the work.

The first part prepares data. Sampling bars by traded volume, dollar value or order-flow imbalance gives series closer to independent and normal than time bars. The triple-barrier method labels each observation by whichever comes first among a profit target, a stop-loss and a time limit, and meta-labeling trains a second model to decide whether to act on a primary model's signal and how much to bet. Because labels overlap in time, the book weights samples by their uniqueness and draws them with a sequential bootstrap. Fractional differentiation makes a price series stationary while keeping most of its memory. The second part adapts modelling: bagging over boosting for noisy data, cross-validation that purges and embargoes overlapping observations, and feature-importance methods that guard against substitution effects.

The third part addresses backtest overfitting, which the author considers the most important problem in the field. He describes walk-forward testing as a single historical path that is easy to overfit, and proposes combinatorial purged cross-validation, which generates many test paths. To correct for the number of trials, he uses the probability of backtest overfitting, the deflated Sharpe ratio, and synthetic data for calibrating trading rules. The book separates strategy risk, the chance that precision falls below what a target Sharpe ratio requires, from portfolio risk. It introduces hierarchical risk parity, which allocates by clustering assets into a tree and needs no matrix inversion; in the book's simulations it had lower out-of-sample variance than minimum-variance and inverse-variance portfolios. Later chapters propose structural-break, entropy and market-microstructure features, and describe multiprocessing, combinatorial search and high-performance computing.
