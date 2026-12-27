---
title: "Testing and Tuning Market Trading Systems"
subtitle: "Algorithms in C++"
author: "Timothy Masters"
publisher: "Apress"
year: "2018"
isbn: "9781484241721"
asin: "148424172X"
slug: "testing_and_tuning_market_trading_systems"
description: "Masters' methods for testing trading systems: walkforward design, bias estimates, bounds on returns and drawdown, and permutation tests."
copyright: "© Timothy Masters 2018"
---

# Testing and Tuning Market Trading Systems

### Algorithms in C++ — Timothy Masters (Apress, 2018)

Timothy Masters gives developers of automated trading systems the statistical tools to tell real performance from luck and overfitting. With algorithms and C++ code, he covers indicator checks, regularized models, walkforward and cross-validation designs, confidence bounds on returns and drawdowns, and permutation tests. The book offers testing methods and leaves the trading ideas to the reader.

---

## Abstract

Masters argues that the main danger in developing an automated trading system is an optimistic performance estimate, and that every estimate needs a test that measures its bias and its uncertainty. The book gives procedures and source code for each stage of development.

Before optimization, the developer checks indicators for slow drift in their mean and variance and for low information content, measured by relative entropy, and repairs them with monotonic transformations such as tail compression. For optimization, the book presents an elastic net linear regression with its penalty chosen by cross-validation, and a differential evolution optimizer with hill climbing. After optimization, the optimizer's initial population gives a rough estimate of training bias, its final population shows how parameters trade off, and sensitivity curves show whether the optimum is broad. Performance estimates should come from walkforward testing. With targets that look several bars ahead, the training set must omit the most recent cases and tests should use single bars spaced apart, because in the book's random-walk simulations a worthless system looks significant in 92 to 100 percent of trials when the training set omits nothing, and in 31 percent when it omits the cases but does not space the tests. Positions open at a fold boundary need explicit treatment, and choosing among systems needs a further level of walkforward. Masters prefers walkforward to cross-validation, which leaks information in nonstationary markets.

For analysis, the book prefers bar returns to completed-trade returns, recommends lower confidence bounds on the mean over hypothesis tests, uses the bias-corrected and accelerated bootstrap, and bootstraps the log of the profit factor. Bounds on future returns and on drawdown must account for the randomness of the out-of-sample record itself; a double bootstrap does this for drawdown, where the simple method can understate the risk of rare losses more than tenfold. Permutation tests detect overfitting in the training process, test a whole development procedure, correct for selection among many systems, and split total return into skill, trend and training bias.
