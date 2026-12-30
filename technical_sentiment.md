---
pagetitle: "Technical Sentiment"
description: "What technical sentiment is, how to measure it from prices, options, breadth and positioning, which indicators practitioners use, and where they fail."
keywords: ["technical sentiment", "investor sentiment", "put/call ratio", "market breadth", "VIX", "commitments of traders", "contrarian indicators"]
author: "Robert Mahfoud"
lang: en
---

# Technical Sentiment

### What market-generated sentiment indicators measure, how to quantify them, and when they add information to price

---

```{=html}
<aside class="abstract">
```

# Abstract {#abstract}

```{=latex}
\begin{chapterabstract}
```

Most technical sentiment indicators largely restate recent returns and volatility, and the part that remains has added little to forecasts of the US stock market. Technical sentiment means inferring optimism or fear from data that trading generates: how many stocks are rising, which options trade, what volatility costs, and who holds futures. Trailing returns and realised volatility explain between about 40% and 75% of the variation in breadth, put/call and VIX-based indicators. Several of them agreeing after a sell-off is therefore close to one observation.

Sentiment affects future returns through changes in demand. Rising optimism pushes prices up, and fading optimism lets them fall back. The same bullish reading can precede either phase, which is why practitioners use sentiment both to confirm trends and to oppose them. Fear and greed also behave differently. Forced sellers in a panic pay buyers for immediate execution, while optimism can last for years without a reversal.

In tests on US data since 1990, fear readings in breadth, volatility and option volume preceded above-average returns over the next month, with above-average risk. Greed readings did not precede losses. These results rest on few separate episodes, between 5 and 38 per indicator. In breadth, the only indicator with data before 1990, the pattern was absent in earlier decades. The strongest predictor, the ratio of one-month to three-month implied volatility, lost most of its effect after controls for past returns and volatility.

The common errors follow from these facts. Analysts count the same price move several times, start from past market lows instead of from all extreme readings, apply fixed thresholds to series whose normal level drifts, and count days instead of episodes. The chapter recommends removing the price component first and comparing every indicator with a price-only benchmark. Sentiment is best supported as an input to position size, then as a condition on other strategies, and least as a signal of market direction.

```{=latex}
\end{chapterabstract}
```

```{=html}
</aside>
```

---

**What this is.** This chapter explains technical sentiment: the attempt to infer how optimistic or fearful investors are from the data that markets themselves produce. It defines the term, explains why sentiment could move prices, and shows how to turn raw data into a usable measure. It then reviews the indicators that practitioners use, and it tests eight of them. It ends with the ways these indicators mislead and a procedure for using them.

**Who it is for.** The reader is technically strong and wants to build or evaluate a sentiment input for a trading strategy. The text assumes basic statistics (regression, correlation, standard errors). It assumes no knowledge of options, futures reports or technical analysis beyond their names.

**How to read it.** §1 and §2 are conceptual, and later sections use their decomposition repeatedly. §3 gives the measurement procedure with code. §4 is a reference: each indicator has the same fields in the same order, so a reader can go directly to one entry. §5 reports the evidence, including tests run for this chapter. §6 lists the pitfalls. §7 turns the results into a procedure. §8 collects the main ideas. The body states ideas and evidence and cites a source only where a number or a result depends on it. §9 records who established what and where the studies disagree, and a reader can skip it. [Appendix A](#concepts) explains the statistical and market terms that the text uses without a full definition. A reader with little time should read §2.4, §2.5, §5.3 and §6.

**Relationship to the other notes.** [Classifying Market Regimes](regime_classification.html) treats breadth and sentiment as candidate inputs to a regime classifier. [Implied Volatility](implied_volatility.html) derives the VIX and the variance risk premium. [Dealer Hedging and Gamma Exposure](dealer_hedging.html) covers what option volume does to the underlying asset. [Futures Mechanics and Carry](futures_mechanics.html) covers the contracts behind the positioning reports. [Trend-Following in Financial Markets](trend_following.html) covers the rules that many speculators in those reports follow.

**Epistemic tags.** A tag marks a claim whose status changes how to use it.

- **[Fact]** — Independent datasets or implementations have replicated the claim, and those who have examined it broadly agree.
- **[Contested]** — Studies document the claim, but researchers disagree about its size, robustness or cause.
- **[Hypothesis]** — A proposed mechanism that no test has decisively confirmed.
- **[Practice]** — A practitioner convention. The evidence may be private or absent.

Untagged sentences are definitions, derivations or arithmetic, or they report a cited study. **[Computed]** marks results calculated for this chapter from public data. The scripts are in [`figures/ts_*.py`](https://github.com/rmahfoud/quant-research/tree/master/figures){target="_blank"}, and they print most of the numbers quoted here.

---

**Notation.** $S_t$ is the price of the market index at the close of day $t$. $r_t = \ln(S_t/S_{t-1})$ is the daily log return, and $r_{t,h} = \ln(S_{t+h}/S_t)$ is the return over the next $h$ trading days. $x_t$ is the raw reading of an indicator, such as a put/call ratio. $s_t$ is the same indicator oriented so that a high value means optimism. $z_t$ is $s_t$ standardised to mean zero and unit standard deviation. $q_t$ is its percentile rank within its own history. $\mathbf{c}_t$ is the vector of price-path controls: trailing returns over several windows and realised volatility. $a$ and $\mathbf{b}$ are the intercept and slopes of a regression on those controls. $m_t$ is the slow component of an indicator that comes from market structure. $u_t$ is the residual, the part that neither $\mathbf{c}_t$ nor $m_t$ explains. $\hat u_t$ is the residual that the regression of §3.4 estimates, which also contains $m_t$. A hat marks an estimate throughout. $D_t$ is net sentiment-driven demand, $\lambda$ is the price impact of one unit of that demand, and $\phi$ is the persistence of demand per period. $V_t$ is the value of the asset without that demand. $\sigma$ is a standard deviation. $N$ is a number of observations, and $N_e$ is a number of independent episodes.

---

## Table of contents

- [Abstract](#abstract)

1. [Definition and scope](#definition)
2. [How sentiment could move prices](#intuition)
3. [How to quantify sentiment](#quantify)
4. [The indicators](#indicators)
5. [Evidence](#evidence)
6. [Pitfalls](#pitfalls)
7. [A procedure for using sentiment](#procedure)
8. [Synthesis](#synthesis)
9. [Literature](#literature)
10. [References](#references)

Appendix A. [Concepts and prerequisites](#concepts)

---

# 1. Definition and scope {#definition}

## 1.1 Definition

**Technical sentiment** is an estimate of investors' aggregate optimism or fear, inferred from data that trading generates: prices, volume, the number of rising and falling stocks, option prices and volumes, and reported positions.

Two parts of the definition need separate treatment. The first is *sentiment*. Investor sentiment is a belief about future cash flows and investment risks that the facts at hand do not justify. The definition compares beliefs with facts. If earnings prospects improve and investors become optimistic, that optimism reflects information, and prices should respond to it. Sentiment in the strict sense is the optimism that such information does not explain.

The second part is *technical*. It refers to the data source. Technical data come from the market itself, in contrast with surveys, news text, or company accounts.

The two parts conflict. An indicator computed from market data rises when prices rise, whether good news or excess optimism caused the rise. It therefore measures sentiment in the loose sense (how investors are behaving) and not in the strict sense (how far that behaviour departs from the facts). Several of the errors in §6 come from treating a loose measure as a strict one.

## 1.2 Two uses of the term

**[Practice]** The term has no standard definition, and two uses are common.

- **Market-derived sentiment.** Put/call ratios, volatility indices, breadth and futures positioning, read as evidence of investors' collective optimism or fear. This chapter uses the term in this sense.
- **Technical rating.** Some charting platforms and brokers use "technical sentiment" for a summary of technical indicators on one instrument: "7 of 10 indicators are bullish". TradingView, for example, scores each of 15 moving-average signals and 11 oscillators as −1, 0 or +1, averages within each group, and averages the two groups. It labels a value above 0.5 "Strong Buy" ([TradingView, 2026](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/){target="_blank"}).

Every input to a technical rating is a function of the instrument's own price and volume. The rating therefore summarises recent trend and recent overextension, and it adds no separate evidence about investors (§4.9).

## 1.3 Neighbouring concepts

| Concept | Data source | Relation to technical sentiment |
|---|---|---|
| Survey sentiment | Answers to a questionnaire | Measures what investors say. Often used alongside market data (§4.8). |
| News and text sentiment | Articles, posts, transcripts | Measures the tone of words. [Tetlock (2007)](https://doi.org/10.1111/j.1540-6261.2007.01232.x){target="_blank"} is an early example. Not covered here. |
| Technical analysis | The instrument's own price and volume | Overlaps. Breadth and volume indicators belong to both. |
| Momentum | Past returns | The main variable that sentiment indicators restate (§2.5). |
| Risk appetite | Prices of risky against safe assets | Overlaps. A high price of risk may be rational (§4.4). |
| Positioning | Reported holdings | A direct measure of what one group of investors holds (§4.6). |

## 1.4 Four kinds of evidence about investors

Every indicator in this chapter observes one of four things. The distinction predicts how each one fails.

1. **What investors pay.** Option prices show the cost of insurance. The VIX and the SKEW index belong here. The failure is that a high price of insurance can be a fair price for high risk.
2. **What investors trade.** Volume measures, put/call ratios, breadth and fund flows belong here. The failure is that every trade has a buyer and a seller, so volume alone does not reveal who is optimistic.
3. **What investors hold.** Futures positioning, short interest and margin debt belong here. The failure is that a reported position may be one side of a hedge.
4. **What investors say.** Surveys belong here. The failure is that answers may differ from actions, and respondents tend to describe the recent past.

> ### §1 Key takeaways
>
> 1. Technical sentiment infers optimism or fear from data that trading generates.
> 2. Sentiment in the strict sense is the part of beliefs that the facts do not justify. A raw indicator measures all behaviour, including the justified part.
> 3. A platform's "technical sentiment" rating may be only an average of trend and oscillator signals on one price series. Check which definition a source uses.
> 4. Each indicator observes what investors pay, trade, hold or say. Each of these has its own characteristic error.

---

```{=latex}
\newpage
```

# 2. How sentiment could move prices {#intuition}

## 2.1 The mechanism: demand, price pressure and reversal

Sentiment matters for returns only if two conditions hold together. Investors must trade on beliefs that depart from the facts, and other investors must be unwilling to absorb those trades at an unchanged price.

In the standard noise-trader model of the second condition, some traders hold mistaken beliefs that change unpredictably. A better-informed investor who trades against them bears a risk: the mistaken belief may become more extreme before it corrects. The informed investor therefore takes a limited position, and the mispricing persists. Outside capital also leaves informed investors after losses, so their capacity is smallest when prices are furthest from value.

A one-line model captures the consequence. Let the log price equal log value plus the pressure of sentiment-driven demand:

$$
\ln S_t = \ln V_t + \lambda D_t .
$$

$D_t$ is net demand from investors who act on sentiment, positive when they are optimistic. $\lambda$ is large when few investors are willing to take the other side. The return over the next $h$ periods has a part due to changes in value and a part due to changes in demand:

$$
r_{t,h} = \ln\frac{V_{t+h}}{V_t} + \lambda\,(D_{t+h} - D_t).
$$

By the second term, future returns depend on the future change in sentiment-driven demand. The current level matters only through what it implies about that change. A high level of optimism predicts low returns only if optimism is about to fall.

## 2.2 Why the same reading has two opposite interpretations

Practitioners use sentiment in two contradictory ways. The *confirmation* reading treats broad optimism as support for a rising market. The *contrarian* reading treats extreme optimism as a warning. The model shows when each holds.

**Demand that is fading.** Suppose demand is expected to retain a fraction $\phi$ of its value each period, with $0<\phi<1$. The expected change over $h$ periods is $-(1-\phi^h)D_t$, so

$$
\mathbb{E}[r_{t,h}] = \mathbb{E}\!\left[\ln\frac{V_{t+h}}{V_t}\right] - \lambda\,(1-\phi^h)\,D_t .
$$

Optimism predicts below-average returns. The contrarian reading is correct.

**Demand that is building.** Investors tend to extrapolate past returns, so a rise in price raises demand, which raises price again. Models of extrapolative demand generate bubbles from this behaviour. While demand is growing, $\mathbb{E}[D_{t+h}-D_t]>0$, and optimism predicts above-average returns. The confirmation reading is correct.

```mermaid
flowchart LR
    A["Prices rise"] --> B["Investors who extrapolate<br/>expect further gains"]
    B --> C["Their demand builds:<br/>indicators show optimism"]
    C --> A
    C --> D["Demand stops growing"]
    D --> E["Price pressure reverses"]
    E --> F["Prices fall towards value"]
    style C fill:#0B6E75,color:#fff
    style E fill:#A8452B,color:#fff
```

A level indicator shows the same reading in both phases. The reading alone cannot separate them. The horizon helps, because building lasts for weeks or months and reversal follows later. Two results in §4 are consistent with this ordering. Fund flows rise together with prices, and most of that co-movement reverses within four months (§4.7). Survey sentiment relates negatively to returns over several years (§4.8). The timing varies too much to give a fixed rule.

**The size of the effect.** Suppose optimism has raised prices by 4% ($\lambda D_t = 0.04$) and demand keeps 80% of its value each month ($\phi = 0.8$). The expected drag is $0.04\times0.2 = 0.8\%$ over the next month and $0.04\times(1-0.8^{12}) = 3.7\%$ over the next year. The standard deviation of the monthly market return is about 4.5%. The one-month effect is therefore $0.8/4.5 = 0.18$ standard deviations. The $t$-statistic of an average over $N$ independent months is about $0.18\sqrt{N}$, so an expected $t$-statistic of 2 takes $(2\times4.5/0.8)^2 \approx 127$ months, all of them with optimism this high. A mispricing of 4% is economically large, but monthly returns need more than 10 years of such months to detect it.

## 2.3 The "no buyers left" argument

**[Practice]** The usual explanation of contrarian signals is that when nearly everyone is bullish, nobody remains to buy. In terms of a poll, the argument assumes that if 80–90% of traders are bullish, they have already taken their positions (Murphy, 1999, Chapter 10).

The argument omits the seller. Every purchase is also a sale, and someone holds every existing share at all times, so aggregate buying cannot run out. Prices also change without any trade when holders revise what they would accept.

A correct version uses composition. If optimistic investors with little spare capital hold most of the asset, two facts follow. Further good news raises their demand little, because they have no cash or borrowing capacity left. Bad news produces large sales, because their losses trigger margin calls or risk limits. The distribution of returns then becomes asymmetric to the downside. This version makes a testable claim about who holds the asset and how they finance it. Poll percentages measure neither.

## 2.4 Asymmetry between fear and greed

**[Fact]** Extreme fear and extreme greed behave differently. Extreme fear arrives fast, coincides with high volatility, and often ends within weeks. Extreme optimism builds slowly, coincides with low volatility, and can last for years.

Forced trading explains much of the difference. Falling prices trigger margin calls, risk-limit breaches and fund redemptions. These sellers need immediate execution, and the investors who supply it demand a discount. The discount later becomes a return to the buyers. The returns to supplying liquidity in this way are predictable with the VIX, and they rose sharply in the turmoil of 2007–2009 ([Nagel, 2012](https://www.nber.org/papers/w17653){target="_blank"}).

No equivalent mechanism applies to optimism. Rising prices do not compel anyone to buy, except short sellers with losses. An extreme-greed reading therefore gives no indication of when a reversal will occur.

Two consequences follow for practice.

- Buying after extreme fear has a plausible economic source: payment for supplying liquidity when capital is scarce. That payment is compensation for risk, and it is not evidence that the sellers were irrational.
- Selling after extreme optimism has a weaker basis. §5.4 finds that average returns after extreme-greed readings were positive for most indicators.

## 2.5 Most indicators restate the price path

An indicator $s_t$ is the sum of three parts, and the rest of the chapter uses this decomposition:

$$
s_t \;=\; \underbrace{a + \mathbf{b}^{\top}\mathbf{c}_t}_{\text{recent returns and volatility}}
\;+\; \underbrace{m_t}_{\text{market structure}}
\;+\; \underbrace{u_t}_{\text{residual}} .
\tag{2.1}
$$

The first part is a restatement of what the market has just done. The second part is slow change in products, participants and definitions, such as the growth of retail option trading. Only the third part can contain information about sentiment that the price chart does not already show.

**[Computed]** The figure shows the size of the first part for eight indicators. The measure is the $R^2$ of a regression on five controls: trailing market returns over 5, 21, 63 and 252 days, and the log of 21-day realised volatility.

```{=html}
<style>
/* Figures for this document. Prefix "mdd-", shared with the other notes and
   distinct from the reading widget's "rdw-". Narrow viewports reclaim the
   body's side padding so the figure gets the full width. */
.mdd-fig {
  display: block; width: 100%; height: auto;
  max-width: 680px; margin: 1.6rem auto;
  /* the reading widget adds a light plate (padding) in dark mode */
  box-sizing: border-box;
}
@media (max-width: 760px) {
  .mdd-fig { width: calc(100% + 64px); max-width: none; margin-left: -32px; margin-right: -32px; }
}
@media (max-width: 600px) { /* pandoc's own stylesheet drops body padding to 12px here */
  .mdd-fig { width: calc(100% + 24px); margin-left: -12px; margin-right: -12px; }
}
</style>

<img class="mdd-fig" src="quant-research/figures/ts_price_share.svg"
     alt="Stacked bars: share of each indicator's variance explained by trailing returns and realised volatility. VIX 75%, breadth 63%, equity put/call 52%, VIX/VIX3M 50%, advancing industries 42%, asset-manager positions 16%, SKEW 9%, leveraged-fund positions 7%.">
```

```{=latex}
\begin{center}
\includegraphics[width=0.85\linewidth]{quant-research/figures/ts_price_share.pdf}
\end{center}
```

*Figure 2.1. Share of each indicator's daily variance that the market's own recent path explains. Samples run to December 2025 and start in 1990 (VIX, SKEW, breadth, advancers), 2006 (positions, put/call) or 2009 (VIX/VIX3M). The put/call file ends in October 2019.*

The indicators fall into two groups. Breadth, put/call ratios and volatility indices share between 42% and 75% of their variance with the price path. Positioning and SKEW share less than 20%. A low share does not make an indicator useful, because the remainder may be noise. A high share does mean that the indicator needs a price-only benchmark before anyone credits it with predictive power.

## 2.6 Why these indicators look better on a chart than in a test

On a chart, a fear reading appears near many of the major market lows. This holds even when the indicator has no predictive value, because the indicator and the definition of a low both depend on past returns.

**[Computed]** The figure shows a simulated market in which daily returns are independent, so nothing can predict them. The indicator is half trailing 21-day return and half noise, which gives an $R^2$ of 0.50 on the trailing return, close to the put/call ratio's. "Extreme fear" is the lowest 10% of readings. A "trough" is the lowest close within 63 days on either side, so it can be identified only 63 days later.

```{=html}
<img class="mdd-fig" src="quant-research/figures/ts_hindsight.svg"
     alt="Top: a simulated price series with independent returns and troughs marked in hindsight. Bottom: a simulated sentiment indicator, half trailing return and half noise, with extreme fear shaded near many troughs and also elsewhere.">
```

```{=latex}
\begin{center}
\includegraphics[width=0.9\linewidth]{quant-research/figures/ts_hindsight.pdf}
\end{center}
```

*Figure 2.2. A sentiment indicator on a market with unpredictable returns. The window shows 2,000 of 500,000 simulated days.*

Over the full simulation, the results separate two probabilities that a chart merges:

- The probability of an extreme-fear reading within five days of a trough is 68%.
- The probability of a trough within five days of an extreme-fear reading is 14%. The probability for an arbitrary day is 5%.
- The average return over the 21 days after extreme fear is 0.65%, the same as for all days.

A trough follows a fall by definition, and past returns make up half of the indicator, so the two coincide. A chart displays the first probability. A trader needs the second probability or, better, the average return.

> ### §2 Key takeaways
>
> 1. Sentiment affects future returns through the future change in sentiment-driven demand. A high level predicts low returns only if demand is about to fade.
> 2. Confirmation and contrarian readings describe two phases of the same process. One reading of a level indicator cannot tell them apart.
> 3. Extreme fear has a plausible payoff, because forced sellers pay for immediate execution. Extreme optimism has no comparable mechanism and no typical duration.
> 4. The market's recent returns and volatility explain 42–75% of the variance of breadth, put/call and volatility indicators.
> 5. An indicator with no predictive value can still show extreme readings at most market troughs, because troughs follow falls.

---

```{=latex}
\newpage
```

# 3. How to quantify sentiment {#quantify}

Quantifying sentiment takes six steps: align, orient, smooth, normalise, remove what is already known, and combine. The choices in the first and fifth steps affect the result most.

## 3.1 Align each reading to the time it was available

Record two timestamps for every observation: the period it describes and the moment of publication. Use only the second in a test. The delays differ by source.

| Data | Describes | Available |
|---|---|---|
| Price, VIX, breadth | Close of day $t$ | Shortly after the close of day $t$ |
| Cboe put/call volume | Day $t$ | Evening of day $t$ |
| AAII survey | Thursday to Wednesday | Early Thursday |
| CFTC positions | Tuesday's close | Friday afternoon of the same week |
| US short interest | Twice a month | Several business days after the settlement date |
| Margin debt | Month end | Weeks later |

A position report dated Tuesday and used on Tuesday gives the test three days of future information. In a week with a large move, those three days contain much of the move.

## 3.2 Orient and smooth

**Orient.** Multiply each series by +1 or −1 so that a high value means optimism. The VIX and put/call ratios take −1. Breadth takes +1. A consistent sign prevents errors in later steps that combine series.

**Smooth.** Daily put/call ratios and advance–decline counts contain day-of-week and expiry effects. **[Practice]** A 5- or 10-day average is conventional. Smoothing introduces delay: an $n$-day simple average lags by $(n-1)/2$ days, so a 10-day average describes conditions 4.5 days ago. For signals that decay within weeks, a longer average removes much of the usable period.

**Take logs of ratios.** A ratio of 2.0 and a ratio of 0.5 are equally far from balance, but their average is 1.25. The average of their logarithms is zero, which is correct. This matters for the Arms index (§4.2) and for put/call ratios.

## 3.3 Normalise

Raw levels are not comparable across indicators or across decades. Three transforms are common.

**The $z$-score** measures distance from a trailing mean $\bar{s}_t$ in units of a trailing standard deviation $\hat\sigma_t$:

$$
z_t = \frac{s_t - \bar{s}_t}{\hat\sigma_t}.
\tag{3.1}
$$

It assumes roughly symmetric variation. The VIX violates this, so use its logarithm.

**The percentile rank** $q_t$ is the share of past readings at or below today's. It is robust to outliers and needs no distributional assumption. It cannot distinguish a record from a value far beyond the record.

**The range index** places today's reading between the lowest and highest of a window of length $L$:

$$
\text{index}_t = 100\times\frac{s_t - \min_{L} s}{\max_{L} s - \min_{L} s}.
\tag{3.2}
$$

Applied to futures positions this is the COT index. Applied to the closing price it is the stochastic oscillator, which takes the window's extremes from daily lows and highs. The scale depends on only two extreme observations. When an outlier leaves the window, the index moves with no change in the current reading.

**The window is a modelling choice.** A one-year window defines "extreme" relative to recent conditions. An expanding window defines it relative to all history. With an expanding window, a series that trends stays at an extreme for years. **[Computed]** The SKEW index averaged 121 in 1990 and 148 in 2025. Ranked within its expanding history since 1990, it was in its highest decile on 32% of days. A 10% tail that occurs 32% of the time is evidence of drift.

Compute every mean, standard deviation, percentile and range from data up to time $t$ only. Full-sample normalisation gives a test dated 2007 information from 2008.

## 3.4 Remove what is already known

Equation 2.1 becomes a regression, $s_t = a + \mathbf{b}^{\top}\mathbf{c}_t + e_t$. The error $e_t = m_t + u_t$ contains both structural change and the residual, because the controls measure neither. Fit the regression on past data and keep the forecast error for today:

$$
\hat u_t = s_t - \hat a_{t^-} - \hat{\mathbf{b}}_{t^-}^{\top}\mathbf{c}_t ,
\tag{3.3}
$$

where $t^-$ marks coefficients estimated on data before $t$. The estimated residual $\hat u_t$ measures whether investors are more fearful than they usually are after a market move like the current one. A VIX of 30 after a 15% fall is ordinary. A VIX of 30 after a flat month is unusual.

Slow structural change $m_t$ remains in $\hat u_t$ when the fit uses an expanding window. A rolling window of two to five years, or a trend term, removes part of it. No method removes it completely without also removing slow changes in sentiment, because the two look the same in the data.

The residual is a diagnostic as well as a signal. If the raw indicator predicts returns and the residual does not, the indicator works through the price path. A price-based rule would then do the same work with a longer history and no data cost.

The function below implements the steps. It refits monthly on past rows only, and it divides $\hat u_t$ by the standard deviation of the fitting errors. Take logs and smooth `raw` before the call.

```python
import numpy as np
import pandas as pd


def sentiment_residual(
    raw: pd.Series, close: pd.Series, sign: int, delay: int = 0, burn: int = 756
) -> pd.DataFrame:
    """Point-in-time sentiment score. `sign` is +1 when a high reading means optimism."""
    r = np.log(close).diff()
    controls = pd.DataFrame({f"r{n}": r.rolling(n).sum() for n in (5, 21, 63, 252)})
    controls["log_rv"] = np.log(r.pow(2).rolling(21).mean()) / 2
    controls["const"] = 1.0

    s = (sign * raw).shift(delay).reindex(close.index).ffill(limit=5)
    data = controls.assign(s=s).dropna()
    x, y = data.drop(columns="s").to_numpy(), data["s"].to_numpy()

    residual = np.full(len(y), np.nan)
    for t in range(burn, len(y), 21):  # refit monthly, on rows before t only
        beta = np.linalg.lstsq(x[:t], y[:t], rcond=None)[0]
        scale = (y[:t] - x[:t] @ beta).std()
        end = min(t + 21, len(y))
        residual[t:end] = (y[t:end] - x[t:end] @ beta) / scale

    percentile = data["s"].expanding(burn).rank(pct=True)
    return pd.DataFrame({"percentile": percentile, "residual_z": residual}, index=data.index)
```

`delay` counts rows of `raw`, so set it from the publication schedule in §3.1. For weekly data, index `raw` by publication date and leave `delay` at zero. The function carries a reading forward for at most five trading days, so raise that limit for monthly series.

## 3.5 Combine

Averaging several indicators reduces the noise specific to each. The gain depends on how independent they are. For $K$ standardised indicators, let $\ell_1,\dots,\ell_K$ be the eigenvalues of their correlation matrix ([A.11](#a11)). A common measure of the effective number of independent indicators is

$$
K_{\text{eff}} = \frac{\left(\sum_i \ell_i\right)^2}{\sum_i \ell_i^2}.
\tag{3.4}
$$

It equals $K$ when all correlations are zero and 1 when all are one.

**[Computed]** Consider five inputs like those in popular fear-and-greed composites: price relative to its 125-day average, breadth, advancing industries, the VIX relative to its 50-day average, and the VIX level. Their first principal component explains 59% of total variance, and $K_{\text{eff}}$ is 2.5. The average of their percentile ranks has an $R^2$ of 0.67 on the price path. Five agreeing indicators in this set amount to about two and a half pieces of evidence, most of which concern recent returns.

Two rules follow. Choose components from different categories in §1.4, because each category observes a different kind of behaviour. Average the residuals when the aim is information beyond price.

## 3.6 Convert the measure into a decision

Three designs are common, and they make different demands on the data.

- **Threshold rule.** Act when $q_t<0.1$ or $q_t>0.9$. It is easy to explain. It produces few independent trades, so testing it is difficult (§6.4).
- **Continuous forecast.** Hold a position proportional to $-\hat u_t$ or to a regression forecast. It uses every observation and avoids an arbitrary cut-off.
- **Conditioning variable.** Use sentiment to change the size, entry timing or risk limit of another strategy. This is the recommended default, because the evidence for sentiment as an independent directional signal is weak (§5).

> ### §3 Key takeaways
>
> 1. Date every reading by its publication time. CFTC positions are three days old when published.
> 2. Take logs of ratios, orient all series the same way, and normalise with past data only.
> 3. Percentiles do not remove drift. SKEW was in its top expanding decile on 32% of days.
> 4. Regress each indicator on trailing returns and realised volatility. Keep the residual, and compare its forecasts with those of the raw indicator.
> 5. Five typical composite inputs contain about 2.5 independent ones. Diversify across what investors pay, trade, hold and say.

---

```{=latex}
\newpage
```

# 4. The indicators {#indicators}

Each entry uses the same fields: idea, definition, conventional reading, evidence, failure modes, and when to use it. The conventional thresholds are **[Practice]** throughout. Their authors chose most of them on data from the 1970s to the 1990s.

## 4.1 Breadth

**Idea.** An index can rise because most stocks rise or because a few large ones do. Breadth measures how many stocks take part.

**Definition.** Let $A_t$ and $B_t$ be the numbers of advancing and declining issues on day $t$.

- *Advance–decline line:* the running sum of $A_t - B_t$.
- *Share above a moving average:* the percentage of index members whose price exceeds their own 50-day or 200-day average.
- *New highs minus new lows:* the count of stocks at 52-week highs less the count at 52-week lows.
- *McClellan oscillator:* the 19-day exponential average of $A_t - B_t$ less its 39-day exponential average (smoothing constants 0.10 and 0.05).
- *McClellan summation index:* the running sum of the oscillator.
- *Breadth thrust:* attributed to Martin Zweig. A 10-day average of $A_t/(A_t+B_t)$ rises from below 0.40 to above 0.615 within 10 days ([rule as documented in a public implementation](https://www.tradingview.com/script/M3p31Lpg-Zweig-Breadth-Thrust-ZBT-Complete-Validation/){target="_blank"}).

The summation index is a cumulative sum, but its changes depend only on recent data. Write $E^{19}_t$ and $E^{39}_t$ for the two exponential averages. An exponential average with smoothing constant $\alpha$ satisfies $E_t - E_{t-1} = \alpha\,[(A_t - B_t) - E_{t-1}]$, so $(A_t - B_t) - E_t = \frac{1-\alpha}{\alpha}(E_t - E_{t-1})$. Write this for both averages and subtract. The daily values cancel, and the changes on the right sum to current levels. With $\alpha = 0.10$ and $\alpha = 0.05$ the factors $(1-\alpha)/\alpha$ are 9 and 19, which gives exactly

$$
\sum_{i\le t}\left(E^{19}_i - E^{39}_i\right) = 19\,E^{39}_t - 9\,E^{19}_t + \text{constant}.
\tag{4.1}
$$

The running sum therefore depends only on the two current averages. A dispute about its starting date is a dispute about the constant.

**Conventional reading.** Rising breadth confirms a rising index. A new index high without a new high in the advance–decline line is a *divergence* and a warning. An oscillator above +100 is overbought, and one below −100 is oversold. A breadth thrust is bullish.

**Evidence.** **[Contested]** High-breadth country and industry portfolios outperform low-breadth ones, and the effect remains after controls for momentum and other characteristics ([Zaremba, Szyszka, Karathanasopoulos & Mikutowski, 2021](https://doi.org/10.1016/j.econmod.2020.04.006){target="_blank"}). That result supports the confirmation reading. For the US market in the near term, sentiment measures of this kind move with current returns and have little power to predict future ones ([Brown & Cliff, 2004](https://doi.org/10.1016/j.jempfin.2002.12.001){target="_blank"}). §5 reports similar results for industry breadth.

**Failure modes.**

- *Survivorship.* Breadth computed from today's index members omits the stocks that fell and left the index. It overstates past breadth, because most of the omitted stocks had fallen.
- *Universe drift.* NYSE issue counts include preferred shares and closed-end funds, many of which hold bonds. The advance–decline line then responds to interest rates.
- *Undated divergences.* A divergence has no specified length, size or expiry. An analyst can find one before most declines, and many others that no decline followed.
- *Few thrusts.* Breadth thrusts occur about once every few years. §6.4 shows how little such a record can prove.

**When to use it.** As a measure of participation in a trend, with point-in-time membership.

## 4.2 Volume-based internals: up/down volume, the Arms index and TICK

**Idea.** Compare the trading volume in rising stocks with the volume in falling stocks, to judge how urgently investors trade in each direction.

**Definition.** With $A_t, B_t$ as above and $\text{Vol}^A_t, \text{Vol}^B_t$ the share volume in advancing and declining issues, the Arms index (also called TRIN) is

$$
\text{TRIN}_t = \frac{A_t/B_t}{\text{Vol}^A_t/\text{Vol}^B_t}.
\tag{4.2}
$$

TRIN equals the average volume per declining stock divided by the average volume per advancing stock. A value above 1 means that falling stocks trade more heavily. The NYSE TICK is the number of stocks whose last trade was on an uptick minus the number on a downtick. An uptick is a trade above the previous price, and a downtick is a trade below it.

**Worked example.** On one day 2,000 stocks advance on 3 billion shares, and 1,000 decline on 1 billion. TRIN is $(2000/1000)/(3/1) = 0.67$. On the opposite day, with advances and declines exchanged, TRIN is 1.5. The arithmetic average of the two is 1.08 although the days are exact opposites. The average of the logarithms is zero.

**Conventional reading.** A 10-day average above about 1.2 is oversold, hence bullish. One below about 0.7–0.8 is overbought. Arms's own levels are 1.20 and 0.70 (Murphy, 1999, Chapter 18).

**Evidence.** **[Contested]** The trading index, the put/call ratio and a volatility index frequently predicted S&P 500 futures returns over 10, 20 and 30 days ([Simon & Wiggins, 2001](https://doi.org/10.1002/fut.4){target="_blank"}). The sign is contrarian, and the sample runs from January 1989 to June 1999. The sample is one decade, and the market rose strongly in most of it.

**Failure modes.**

- *Neutral readings on extreme days.* If 90% of issues advance on 90% of volume, TRIN is exactly 1.0. The ratio removes the direction of the market, so read it with $A_t$ and $B_t$.
- *Asymmetry.* TRIN is bounded below by zero and unbounded above. Averages without logs are biased towards fear readings.
- *Share volume.* A heavily traded low-priced stock can dominate the volume terms.
- *Dispersed trading.* Exchange-specific volume covers only part of trading in modern US markets, so the series are not comparable across decades.

**When to use it.** For intraday description. At daily horizons use $\ln \text{TRIN}$ smoothed over 10 days, and test it against the plain advance–decline ratio.

## 4.3 Put/call ratios

**Idea.** Puts gain when prices fall and calls gain when prices rise. Heavy put trading suggests fear, and heavy call trading suggests optimism.

**Definition.** The volume put/call ratio is the number of puts traded divided by the number of calls traded. Cboe publishes ratios for equity options, index options, exchange-traded products and the total. Open-interest ratios use contracts outstanding in place of volume.

**Conventional reading.** Contrarian. A high equity ratio signals excess fear and is bullish. A low ratio is bearish.

**Evidence.** **[Fact]** Signed option volume contains information about single stocks. Some data identify buyers who open new positions. In such data, stocks with low put/call ratios outperform those with high ratios. The gap exceeds 40 basis points the next day and 1% over the next week ([Pan & Poteshman, 2006](https://www.nber.org/papers/w10925){target="_blank"}). Two details matter for the public ratio. The relation has the confirmation sign: heavy put buying precedes lower returns. The proposed source of the predictability is nonpublic information that option traders hold. The published ratio does not separate buyers from sellers, or opening trades from closing ones.

**[Contested]** For the market as a whole, the predictability is contrarian ([Simon & Wiggins, 2001](https://doi.org/10.1002/fut.4){target="_blank"}). Returns and volatility Granger-cause most sentiment measures (they improve forecasts of them, [A.9](#a9)), and the reverse effect is weak ([Wang, Keswani & Taylor, 2006](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=499502){target="_blank"}).

**Failure modes.**

- *Ambiguous trades.* The same put volume can come from four activities with different meanings:

| Trade behind one unit of put volume | View of the customer |
|---|---|
| Buys a put with no stock position | Pessimistic |
| Buys a put to protect stock already held | Optimistic enough to keep the stock |
| Sells a put to collect premium | Neutral to optimistic |
| Closes an earlier long put | Less pessimistic than before |

- *Index puts are mostly hedges.* The index ratio averaged 1.0–1.5 every year from 2007 to 2025. A value above 1 is normal there, and the equity ratio is the usual sentiment gauge.
- *Structural drift.* See Figure 4.1.
- *Definition changes.* According to the notes in [its archive file](https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/equitypc.csv){target="_blank"}, Cboe removed exchange-traded products from its equity ratio in June 2012. It changed the source of its index volume at about the same time.

**[Computed]** The figure compares annual means of the equity ratio with the 5th and 95th percentiles of its 10-day average in the archive file (November 2006 to October 2019).

```{=html}
<img class="mdd-fig" src="quant-research/figures/ts_put_call_drift.svg"
     alt="Annual mean equity put/call ratio, 2007 to 2025. Most years lie between 0.58 and 0.78. The means for 2020 (0.542) and 2021 (0.475) fall below 0.55, the 5th percentile of the 2006–2019 sample.">
```

```{=latex}
\begin{center}
\includegraphics[width=0.88\linewidth]{quant-research/figures/ts_put_call_drift.pdf}
\end{center}
```

*Figure 4.1. Annual mean of the Cboe equity put/call ratio. The shaded band runs from the 5th to the 95th percentile of the 10-day average in 2006–2019.*

A trader who had fixed the "extreme greed" threshold at 0.55 on data to 2019 would have classified the average day of 2020 and of 2021 as extreme. Retail investors, who mostly buy calls, entered the option market in large numbers in those years ([Bryzgalova, Pavlova & Sikorskaya, 2023](https://doi.org/10.1111/jofi.13285){target="_blank"}). The low ratio is consistent with speculative call buying. The threshold still gave no usable timing, because the annual mean stayed below it for two years. In 2022 and 2023 the ratio returned to 0.69.

**When to use it.** Use the equity ratio, in logs, normalised over one to two years, and residualised. Where signed volume is available, prefer it, because it identifies the buyer and the opening trades.

## 4.4 The VIX and its term structure

**Idea.** The VIX measures the price of 30-day S&P 500 options. Investors pay more for them when they expect larger moves or want more protection.

**Definition.** The squared VIX is the option market's risk-neutral expectation ([A.13](#a13)) of the variance of index returns over 30 days, annualised. It has two parts:

$$
\text{VIX}_t^2 = \underbrace{\mathbb{E}_t[\text{realised variance}]}_{\text{expected risk}} + \underbrace{\text{VRP}_t}_{\text{variance risk premium}} .
\tag{4.3}
$$

The premium is what buyers pay above the expected outcome. [Implied Volatility](implied_volatility.html) gives the derivation. Practitioners usually summarise the *term structure* by VIX/VIX3M, the ratio of the 30-day index to the three-month index.

**Conventional reading.** Contrarian. A high VIX is a buying opportunity, and a low VIX signals complacency. A ratio VIX/VIX3M above 1 (an inverted term structure) marks acute stress.

**Evidence.**

- **[Fact]** The VIX moves opposite to the market on the same day. **[Computed]** The correlation between its daily log change and the return of the value-weighted US market is −0.72 since 1990.
- **[Contested]** Returns after very high implied volatility have been favourable, but the sample covers few such episodes ([Giot, 2005](https://doi.org/10.3905/jpm.2005.500363){target="_blank"}).
- **[Contested]** The variance risk premium predicted quarterly market returns between 1990 and 2007 ([Bollerslev, Tauchen & Zhou, 2009](https://doi.org/10.1093/rfs/hhp008){target="_blank"}). With the sample extended to 2021, the in-sample $t$-statistic drops to 0.72, and the re-examination dismisses the variable ([Goyal, Welch & Zafirov, 2024](https://doi.org/10.1093/rfs/hhae044){target="_blank"}).

**Failure modes.**

- *Expected risk is mistaken for fear.* Realised volatility and trailing returns explain 75% of the variance of the log VIX (Figure 2.1). A VIX of 35 with realised volatility of 35 shows no unusual pessimism.
- *Low values persist.* The VIX can remain low for years while the market rises. "Complacency" is not a timing signal.
- *Early entries.* **[Computed]** On 29 September 2008 the VIX closed at 46.7. The market lost a further 18% over the next 21 days and 24.5% over 63 days (excess log returns). On 28 February 2020 it closed at 40.1, and the market lost a further 13% in 21 days.

**When to use it.** Use the VIX to forecast volatility and size positions, where the evidence is strong. Use the term-structure ratio as a stress marker. For sentiment, use the VIX residual after realised volatility and returns.

## 4.5 SKEW

**Idea.** Out-of-the-money index puts protect against crashes. If they become expensive relative to other options, investors are paying more for crash protection.

**Definition.** The Cboe SKEW index is $100 - 10\times$ the risk-neutral skewness of 30-day S&P 500 log returns. A value of 100 corresponds to no skewness. Higher values mean a more expensive left tail.

**Conventional reading.** High SKEW is a warning of a crash.

**Evidence.** **[Contested]** The academic evidence on whether SKEW predicts returns or crashes is mixed. **[Computed]** SKEW is only weakly related to the price path ($R^2$ of 0.09). Its correlation with the log VIX is negative: −0.18 since 1990, and −0.42 on the days from 2009 to 2019 when all eight indicators are available. In the tests of §5.3, its $t$-statistics are all below 0.4 in absolute value.

**Failure modes.**

- *Relative price.* SKEW is a shape measure. In a sell-off, at-the-money implied volatility often rises proportionally more than the implied volatility of far out-of-the-money puts. SKEW then falls while the VIX is high.
- *Drift.* The annual mean rose from 121 in 1990 to 148 in 2025.

**When to use it.** To describe the price of tail insurance. The tests here give no support for its use as a directional signal.

## 4.6 Futures positioning: the Commitments of Traders report

**Idea.** The US regulator publishes what groups of traders hold. Crowded positions may later unwind.

**Definition.** The CFTC publishes positions as of each Tuesday on the following Friday. The legacy report separates *commercial* traders (hedgers), *noncommercial* traders (large speculators) and small traders. The Traders in Financial Futures report, whose data start in 2006, separates dealers, asset managers, leveraged funds and others. A comparable measure is the net position as a share of open interest:

$$
\text{net}_t = \frac{\text{long}_t - \text{short}_t}{\text{open interest}_t}.
\tag{4.4}
$$

The COT index applies equation 3.2 to this series over one to three years.

**Conventional reading.** Follow commercials and oppose speculators at extremes. **[Practice]** The convention rests on the view that commercials are usually right (Murphy, 1999, Chapter 7).

**Evidence.**

- **[Fact]** Speculators follow trends. They are net long after positive 12-month returns. Hedgers take the other side. A record speculative long is therefore usually evidence of a strong past trend.
- **[Contested]** Tests on 10 agricultural markets find very little evidence that positions lead returns and substantial evidence that traders respond to price changes ([Sanders, Irwin & Merrin, 2009](https://ageconsearch.umn.edu/record/54547/files/JARE_Aug09__04R_pp276-296.pdf){target="_blank"}).
- **[Contested]** Hedging pressure affects futures returns across 20 markets ([De Roon, Nijman & Veld, 2000](https://doi.org/10.1111/0022-1082.00253){target="_blank"}). Separating two premiums reconciles these results. Hedgers pay speculators for price insurance, and speculators pay hedgers for short-term liquidity. The two premiums have opposite signs, so tests that mix them find little.

**Failure modes.**

- *The commercial category is not a forecast.* A producer who sells futures against inventory expresses no view on price.
- *One leg of a larger position.* Leveraged funds that short S&P 500 futures often hold the stocks. The net short is an arbitrage. **[Computed]** The leveraged-fund position shares only 7% of its variance with the price path and has no significant relation to later returns (§5.3).
- *Publication delay.* Three days, or longer around US holidays.
- *Level drift.* **[Computed]** Asset managers' net long position in E-mini S&P 500 futures averaged 12% of open interest in 2016 and 43% in 2025.

**When to use it.** In commodity and currency futures, as a measure of crowding that affects tail risk. In equity index futures, only with an explanation of what the other leg is.

## 4.7 Short interest, margin debt and fund flows

**Idea.** These series measure what investors hold with borrowed shares or borrowed money, and where they move their savings.

**Definitions.** *Short interest* is the number of shares sold short, as a share of shares outstanding or of daily volume. *Margin debt* is customer borrowing at brokers, best expressed as a share of market value. *Fund flows* are purchases less redemptions of mutual funds and ETFs. *Net exchanges* are transfers between funds in the same family, for example from bond to equity funds.

**Conventional reading.** High short interest has two readings: informed pessimism (bearish) or future buying by short sellers (bullish). High margin debt and heavy inflows indicate excess optimism.

**Evidence.**

- **[Contested]** Detrended aggregate short interest predicts lower market returns, which supports the informed-pessimism reading. The original study calls it arguably the strongest known predictor of the equity premium ([Rapach, Ringgenberg & Zhou, 2016](https://doi.org/10.1016/j.jfineco.2016.03.004){target="_blank"}). With data to 2021, its in-sample $t$-statistic weakens to −1.88, while its out-of-sample performance remains positive, and the re-examination suggests watching it ([Goyal, Welch & Zafirov, 2024](https://doi.org/10.1093/rfs/hhae044){target="_blank"}).
- Net exchanges into US equity funds from 1984 to 2008 coincide with rising prices, and 85% of that co-movement reverses within four months ([Ben-Rephael, Kandel & Wohl, 2012](https://en-coller.tau.ac.il/sites/nihul_en.tau.ac.il/files/RP_219_Wohl_0.pdf){target="_blank"}). This is close to direct evidence for the mechanism in §2.1.
- Stocks held by funds with large inflows have low returns over the following years.

**Failure modes.** Short interest contains hedges for convertible bonds, options and index arbitrage. Margin debt rises with the market because collateral values rise, so its level is mainly a restatement of price. ETF flows include share creation that market makers use for hedging.

**When to use it.** At horizons of a month or longer. Net exchanges and detrended short interest have better published support than the other series in this section.

## 4.8 Surveys

**Idea.** Surveys record what investors say they expect. They are not technical data, but practitioners often combine them with technical sentiment.

**Definitions.** The *AAII survey* asks members each week whether stocks will rise, stay flat or fall over six months. It began in 1987. AAII reports long-run averages of about 38% bullish, 31.5% neutral and 31% bearish ([AAII](https://www.aaii.com/sentimentsurvey){target="_blank"}). *Investors Intelligence* classifies newsletter writers as bullish, bearish or expecting a correction. The *NAAIM Exposure Index* averages active managers' reported equity exposure on a scale from −200% to +200%.

**Conventional reading.** Contrarian, using the difference between the bullish and bearish percentages (the bull–bear spread).

**Evidence.**

- **[Fact]** Survey answers follow past returns. In several surveys, including AAII and Investors Intelligence, expectations correlate with each other and with past returns, and they correlate negatively with model-based expected returns.
- **[Contested]** Individual investors' sentiment has a negative, significant relation with later S&P 500 returns ([Fisher & Statman, 2000](https://doi.org/10.2469/faj.v56.n2.2340){target="_blank"}). The ratio of bearish newsletter writers has no forecasting value ([Solt & Statman, 1988](https://doi.org/10.2469/faj.v44.n5.45){target="_blank"}), and a later test of newsletter writers reached the same conclusion.
- Survey sentiment relates negatively to returns over multiyear horizons.
- AAII examined its own survey for 1987–2013. After bullish readings more than two standard deviations below average, the S&P 500 rose 14.0% on average over six months, against 4.0% for all periods. The sample has 16 such weeks, and it counts overlapping six-month windows separately. The article concludes that the survey does not predict market direction ([Rotblut, 2013](https://www.aaii.com/journal/article3/is-the-aaii-sentiment-survey-a-contrarian-indicator){target="_blank"}).
- NAAIM states that its index is [not predictive](https://naaim.org/programs/naaim-exposure-index/faqs/){target="_blank"}.

**Failure modes.** Respondents choose to respond, so the sample changes from week to week. Answers may not match positions: investors' actual stock allocations have no significant relation with later returns ([Fisher & Statman, 2000](https://doi.org/10.2469/faj.v56.n2.2340){target="_blank"}).

**When to use it.** As one low-frequency input to a composite, residualised on past returns.

## 4.9 Composites, technical ratings and price oscillators

**Idea.** Combine several measures into one number.

**Definitions.** The [CNN Fear & Greed Index](https://money.cnn.com/data/fear-and-greed/){target="_blank"} averages seven components on a scale from 0 to 100. The components are price momentum, the balance of new highs and lows, breadth, the put/call ratio, junk-bond demand, volatility, and the relative return of stocks and Treasuries. A *technical rating* averages the signals of trend and oscillator indicators on one instrument (§1.2). The *relative strength index* (RSI) is the standard oscillator. With $\text{Up}_t$ and $\text{Down}_t$ the smoothed averages of up-moves and down-moves over 14 days,

$$
\text{RSI}_t = 100\times\frac{\text{Up}_t}{\text{Up}_t + \text{Down}_t}.
\tag{4.5}
$$

The Baker–Wurgler index is the main academic composite. It is the first principal component of several proxies, including the closed-end fund discount, share turnover, and the number and first-day returns of initial public offerings.

**Conventional reading.** Contrarian at extremes for fear-and-greed indices and oscillators. Practitioners read technical ratings as confirmation.

**Evidence.**

- **[Fact]** RSI is a function of the price path, and technical ratings are functions of price and volume. Neither contains separate evidence about investors. **[Contested]** Price-based indicators can still forecast. Technical indicators match or exceed macroeconomic variables in predicting the equity premium ([Neely, Rapach, Tu & Zhou, 2014](https://doi.org/10.1287/mnsc.2013.1838){target="_blank"}). A re-examination describes their in-sample performance as marginal, and as poor since the 2008 crisis ([Goyal, Welch & Zafirov, 2024](https://doi.org/10.1093/rfs/hhae044){target="_blank"}).
- **[Contested]** The Baker–Wurgler index works mainly in the cross-section ([A.19](#a19)). After high sentiment, stocks that are hard to value and hard to arbitrage (small, young, volatile, unprofitable) earn low relative returns. Anomaly strategies also earn more after high sentiment, mostly on their short legs ([Stambaugh, Yu & Yuan, 2012](https://doi.org/10.1016/j.jfineco.2011.12.001){target="_blank"}). Risk and business-cycle variables explain about 63% of the index's variation, and this part drives most of its predictive power ([Sibley, Wang, Xing & Zhang, 2016](https://doi.org/10.1016/j.jbankfin.2015.10.001){target="_blank"}).
- **[Contested]** A reweighting of the Baker–Wurgler components targets market returns. A re-examination finds negative out-of-sample performance for it and dismisses the variable ([Goyal, Welch & Zafirov, 2024](https://doi.org/10.1093/rfs/hhae044){target="_blank"}).

**Failure modes.** A composite of correlated inputs counts the same information several times (§3.5). If most of the inputs restate price, their equal-weighted average is mainly a price indicator. Published composites also change their components, which breaks the history.

**When to use it.** To summarise market conditions for a general reader. For research, rebuild the composite from components, so that weights, timing and residuals are under control.

## 4.10 Comparison

The last two columns are the author's assessment, based on §4 and §5.

```{=latex}
\newpage
```

| Indicator | Observes | Delay | Share from price path | Main defect | Best use |
|---|---|---|---|---|---|
| Breadth | Trades | None | 63% | Survivorship | Trend participation |
| TRIN, TICK | Trades | None | Not tested | Neutral on extreme days | Intraday description |
| Equity put/call | Trades | Same evening | 52% | Unknown trade direction | Residual, short horizon |
| VIX | Prices paid | None | 75% | Mostly expected risk | Volatility forecast, sizing |
| VIX/VIX3M | Prices paid | None | 50% | History from 2009 | Stress marker |
| SKEW | Prices paid | None | 9% | Drift | Description |
| COT positions | Holdings | 3 days | 7–16% | Unreported offsetting legs | Crowding risk |
| Short interest | Holdings | 1–2 weeks | Not tested | Mixed motives | Monthly input |
| Net fund exchanges | Trades | Weeks | Not tested | Reporting delay | Monthly input |
| Surveys | Statements | Days | Not tested | Follows past returns | Composite input |
| RSI, technical rating | Own price and volume | None | All, by construction† | No separate evidence | Trend or reversal rule |

*Table 4.1. Indicators compared. "Share from price path" is the total $R^2$ of Figure 2.1.*

† Not an $R^2$. The formula uses only the instrument's own price, and for some rating inputs its volume. A regression on the controls of Figure 2.1 would explain less than 100%, because the relation is not linear in them.

> ### §4 Key takeaways
>
> 1. Breadth has better evidence as confirmation across countries and industries than as a contrarian market signal.
> 2. Put volume does not identify pessimists. Signed opening volume predicts single-stock returns, and the public ratio lacks the sign.
> 3. The VIX is mostly a forecast of volatility. The sentiment component is what remains after realised volatility and returns.
> 4. Speculators follow trends, so an extreme speculative position usually reports a strong past trend.
> 5. Among slower series, net fund exchanges and detrended short interest have the better published support.
> 6. RSI and technical ratings are transformations of the instrument's own price and volume. They add no separate evidence about investors.

---

```{=latex}
\newpage
```

# 5. Evidence {#evidence}

## 5.1 What the literature supports

Four conclusions hold across the studies cited in §4.

1. **[Fact]** Past returns drive sentiment measures. The finding holds for surveys, newsletters, option ratios and futures positions.
2. **[Contested]** Sentiment predicts the cross-section of stock returns, mostly through low returns on speculative stocks after optimistic periods. The dispute concerns whether the predictor is sentiment or the business cycle. A spurious result from a persistent predictor appears unlikely. None of 200 million simulated persistent series supports the full set of conclusions about anomaly returns as strongly as investor sentiment does ([Stambaugh, Yu & Yuan, 2014](https://www.nber.org/papers/w18231){target="_blank"}).
3. **[Contested]** Sentiment predicts the aggregate market weakly. Many predictors published since 2008 lose significance in longer samples. A re-test on longer data covers 29 such predictors. More than a third are no longer significant even in sample, and half of the remainder perform poorly out of sample ([Goyal, Welch & Zafirov, 2024](https://doi.org/10.1093/rfs/hhae044){target="_blank"}).
4. The horizon matters. Short-horizon effects (days to weeks) relate to liquidity after sell-offs. Long-horizon effects (one to three years) relate to valuation. Evidence for the months in between, where many practitioners apply these signals, is mixed: several published predictors weakened in later data (§4.4, §4.7).

## 5.2 Design of the tests in this chapter

**[Computed]** The tests ask three questions of eight indicators built from public data: whether the raw indicator predicts market returns, whether its residual does, and what happens after extremes.

- *Market.* The value-weighted US market return less the Treasury bill rate, from the [Kenneth French data library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){target="_blank"}, in logs. Samples start on the dates given under Figure 2.1 and end in December 2025, except the put/call file.
- *Breadth.* The share of 49 value-weighted industry portfolios above their 200-day average. Industry portfolios include stocks that were later delisted, so this measure has no survivorship bias. It is coarser than stock-level breadth.
- *Orientation.* A high value means optimism for every indicator. A negative slope is therefore contrarian.
- *Standard errors.* Newey–West ([A.6](#a6)), with lags of 1.5 times the forecast horizon, because overlapping returns are correlated.
- *Out-of-sample $R^2$ (OOS $R^2$, [A.7](#a7)).* The reduction in squared forecast error relative to the average return known at the time. The first five years serve only for estimation. After that, the test refits the coefficients every 21 days on outcomes already known. A negative value means that the average was a better forecast.
- *Residuals.* In Tables 5.1 and 5.2 only, the regression on price-path controls uses the full sample. This choice favours the residuals slightly. A trading test should use equation 3.3.

## 5.3 Linear forecasts

| Indicator (high = optimism) | Raw slope | $t$ | OOS $R^2$ | Residual slope | $t$ |
|------------------------------|-------------:|-------------:|-------------:|-------------:|-------------:|
| Breadth | −0.22 | −0.89 | −0.9% | −0.19 | −0.95 |
| Advancing industries | −0.24 | −1.82 | 0.0% | −0.12 | −1.00 |
| VIX | −0.32 | −1.32 | −0.4% | −0.31 | −1.99 |
| VIX/VIX3M | −0.55 | −1.95 | 1.2% | −0.02 | −0.05 |
| Equity put/call | −0.13 | −0.28 | −0.5% | −0.22 | −0.72 |
| SKEW | 0.05 | 0.28 | −0.7% | 0.05 | 0.32 |
| Leveraged-fund position | 0.19 | 0.63 | −0.1% | 0.15 | 0.56 |
| Asset-manager position | −0.54 | −1.99 | 0.4% | −0.55 | −2.04 |

*Table 5.1. Forecasts of the next 21-day excess market return. Slopes are in percent per standard deviation of the indicator.*

```{=latex}
\newpage
```

| Indicator (high = optimism) | Raw slope | $t$ | OOS $R^2$ | Residual slope | $t$ |
|------------------------------|-------------:|-------------:|-------------:|-------------:|-------------:|
| Breadth | −0.60 | −0.86 | −3.2% | −0.81 | −1.57 |
| Advancing industries | −0.24 | −0.95 | −0.2% | −0.05 | −0.25 |
| VIX | −0.81 | −1.22 | −1.5% | −0.82 | −2.35 |
| VIX/VIX3M | −1.60 | −4.07 | 5.2% | −0.44 | −1.02 |
| Equity put/call | 0.58 | 0.48 | −9.4% | 0.41 | 0.60 |
| SKEW | −0.07 | −0.13 | −1.5% | −0.06 | −0.14 |
| Leveraged-fund position | 0.86 | 1.21 | −1.2% | 0.99 | 1.39 |
| Asset-manager position | −0.93 | −1.47 | −1.4% | −1.17 | −1.63 |

*Table 5.2. Forecasts of the next 63-day excess market return.*

Four results stand out.

**The sign is mostly contrarian and mostly insignificant.** Twelve of the 16 raw slopes are negative. Two of them have a $t$-statistic beyond ±1.96: VIX/VIX3M at 63 days and the asset-manager position at 21 days.

**The strongest indicator works through price.** The VIX term structure has the largest $t$-statistic (−4.07 at 63 days) and the only sizeable out-of-sample $R^2$. After removing trailing returns and realised volatility, its slope falls by nearly three quarters at 63 days and to zero at 21 days. It identifies sharp recent sell-offs, and the market recovered after most sell-offs since 2009. The sample contains no decline as long as those of 1929–1932, 1973–1974 or 2000–2002.

**The VIX residual behaves differently.** The controls leave its slope almost unchanged, and its $t$-statistic moves from about −1.3 to −1.99 at 21 days and −2.35 at 63 days. A VIX that is high relative to recent volatility and returns is an approximate measure of the variance risk premium (§4.4). Its out-of-sample $R^2$ is 0.1% at both horizons, close to zero. The asset-manager position also keeps its slope after the controls, with $t$-statistics of −2.04 at 21 days and −1.63 at 63 days. Its level drifts (§4.6), so the sample contains far fewer independent observations than days.

**The number of tests matters.** The two tables contain 32 slope tests. If no indicator had any predictive power, about 1.6 would exceed ±1.96 by chance. Five do. The tests are correlated with each other, so this excess is weak evidence. Only the VIX/VIX3M result at 63 days would pass a Bonferroni correction for 32 tests (a threshold near 3.2). Its sample is also the shortest in years apart from the put/call file, with about 65 non-overlapping 63-day windows.

## 5.4 Extremes

Practitioners apply sentiment at extremes, so a linear test may miss the effect. The figure's left panel classifies days by the expanding percentile rank with a three-year initial window. "Extreme fear" is the lowest decile of optimism, and "extreme greed" the highest.

```{=html}
<img class="mdd-fig" src="quant-research/figures/ts_extremes.svg"
     alt="Left: next 21-day excess returns after extreme fear, neutral and extreme greed for five indicators; fear readings are followed by 1.8% to 3.3%, neutral by 0.4% to 1.0%, greed by 0.0% to 1.0%. Right: returns after extreme fear in industry breadth by period, averaged over all signal days (−0.2%, 0.0%, 2.3%, 5.6%) and over first days only (−3.1%, 0.6%, −1.4%, −1.2%).">
```

```{=latex}
\begin{center}
\includegraphics[width=\linewidth]{quant-research/figures/ts_extremes.pdf}
\end{center}
```

*Figure 5.1. Returns after sentiment extremes. Left: by indicator (put/call from 2006 to 2019, VIX/VIX3M from 2009). Right: extreme fear in industry breadth in four separate periods, with percentile ranks restarted in each.*

**Fear preceded higher average returns than neutral readings after 1990.** For the five indicators shown, the average excess return over the next 21 days was 1.8–3.3% after extreme fear and 0.4–1.0% after neutral readings. The three indicators not shown disagree with each other. The averages after extreme fear and after neutral readings were 1.89% and 1.13% for the asset-manager position, 0.54% and 0.64% for SKEW, and −0.71% and 1.22% for the leveraged-fund position.

**Greed did not precede losses.** The average return after extreme greed was positive for breadth, advancers, the VIX and the term structure, and zero for the put/call ratio. For breadth it was 0.98%, about twice the neutral figure. A rule that sold on extreme breadth would have lost money relative to holding.

**The return after fear came with proportionately more risk.** After a high-VIX reading the average 21-day return was 1.83% with a standard deviation of 7.3%, a ratio of 0.25. After a neutral reading the ratio was $0.47/4.5 = 0.10$. After a low-VIX reading the average was 0.61% with a standard deviation of 2.3%, a ratio of 0.27. Per unit of risk, low-VIX readings preceded returns as high as high-VIX readings did.

**The averages depend on the method of counting episodes.** The right panel averages over all signal days and then over the first signal day of each episode. A new episode starts when more than 63 trading days have passed since the last signal day. For breadth in 1990–2007 and 2008–2025, the all-days average is strongly positive and the first-day average is negative. Fear readings begin before the low and continue through the first part of the recovery. The all-days average contains many days near the low. A trader who acts on the first signal does not receive it. The size of the gap depends on the indicator. Since 1990 the all-days and first-day averages were 2.12% and −0.96% for breadth, 1.83% and 0.54% for the VIX, 1.78% and 1.32% for advancing industries, and 2.97% and 2.96% for VIX/VIX3M.

**The pattern is not stable.** In 1928–1945 and 1946–1989, extreme fear in breadth preceded returns of −0.2% and 0.0%, below the neutral average in both periods. The result since 1990 rests on 13 episodes in the two later periods.

**A high-threshold example.** The VIX closed at or above 40 on 208 days between 1990 and 2025. Those days form 10 episodes. Buying at the close of the first day of each gave an average excess return of 2.0% over 21 days (standard deviation 10.6%, $t = 0.6$) and 7.2% over 63 days (standard deviation 12.8%, $t = 1.8$). Nine of the 10 were positive after 63 days. The exception was September 2008, at −24.5%.

## 5.5 Assessment

The evidence supports three statements about US equity market sentiment. These are the author's conclusions from the literature and the tests above.

1. Fear readings identify conditions in which expected returns and risk are both high. The increase in expected return is plausible, but the estimates rest on few episodes. In breadth, the only indicator tested before 1990, the increase appears only after 1990.
2. Optimistic readings are not sell signals at horizons up to three months.
3. The strongest predictor tested, VIX/VIX3M, works mainly through the price path. The VIX residual and the asset-manager position are possible exceptions, and their out-of-sample gains are below 1%.

> ### §5 Key takeaways
>
> 1. At 21 days, only one of eight raw indicators has a $t$-statistic beyond ±1.96 (the asset-manager position, −1.99), and six of the eight out-of-sample $R^2$ values are zero or negative.
> 2. The VIX term structure predicts 63-day returns since 2009 ($t=-4.1$), but most of the effect disappears after controls for past returns and volatility.
> 3. Extreme fear in breadth preceded above-average returns after 1990 and not before.
> 4. An average over all signal days can overstate what a trader who acts on the first signal earns. For breadth the sign reverses, and for VIX/VIX3M the two averages agree.
> 5. Per unit of risk, returns after low-VIX readings (0.27) matched those after high-VIX readings (0.25).

---

```{=latex}
\newpage
```

# 6. Pitfalls {#pitfalls}

Each entry states the error, its mechanism, a check that detects it, and a remedy. The order follows the size of the error in the tests of this chapter, as the author judges it.

## 6.1 Counting price information twice

**Error.** A strategy that already uses momentum, trend or a drawdown rule adds a sentiment indicator and treats it as independent confirmation.

**Mechanism.** By equation 2.1, a large share of the indicator is the same price information. "The market is oversold, breadth is washed out, put/call is high and the VIX has spiked" describes one event, a sharp fall, four times.

**Check.** Compute the $R^2$ of the indicator on trailing returns and realised volatility. Then add the indicator to a price-only model and measure the change in out-of-sample error.

**Remedy.** Use the residual (§3.4). Drop the indicator if the change is not positive.

## 6.2 Judging by the lows it marked

**Error.** An analyst selects past market lows, observes extreme fear at each, and concludes that extreme fear marks lows.

**Mechanism.** The analyst has estimated $P(\text{extreme}\mid\text{low})$. The trade depends on $P(\text{low}\mid\text{extreme})$. Bayes' rule relates them:

$$
P(\text{low}\mid\text{extreme}) = \frac{P(\text{extreme}\mid\text{low})\,P(\text{low})}{P(\text{extreme})}.
\tag{6.1}
$$

Lows are rare, so the second probability is much smaller. In the simulation of §2.6 the two were 68% and 14%, with no predictability present. Those two figures count readings within five days on either side, so they do not satisfy equation 6.1 exactly.

**Check.** List every extreme reading, including those followed by further losses, and report the average forward return with its standard error.

**Remedy.** Define the signal first, then collect outcomes. Never start from the outcomes.

## 6.3 Fixed thresholds on drifting series

**Error.** A rule uses an absolute level, such as "equity put/call below 0.55" or "SKEW above 140", chosen on old data.

**Mechanism.** Products, participants and index definitions change ($m_t$ in equation 2.1). The average day of 2021 had an equity put/call ratio of 0.475, below the 5th percentile of 2006–2019 (§4.3).

**Check.** Plot the annual mean and the share of days beyond the threshold in each year. If that share ranges from 0% to 80% across years, the threshold mainly identifies the series' level in that year.

**Remedy.** Normalise over a rolling window of one to three years, and look for documented changes in definition.

## 6.4 Few independent episodes

**Error.** A study reports hundreds of signal days as if they were hundreds of observations.

**Mechanism.** Extreme readings come in runs. Since 1990 the expanding lowest decile of breadth contains 820 days and 15 episodes. The information is close to that of 15 observations.

**Worked example.** Suppose the true extra return after fear is 1.5% over 21 days and the standard deviation of the outcome is 7%. The number of episodes needed for an expected $t$-statistic of 2 is

$$
N_e = \left(\frac{2\times 7}{1.5}\right)^2 \approx 87 .
\tag{6.2}
$$

At 15 episodes in 33 years, collecting 87 takes about 190 years.

**High hit rates.** A signal followed by a higher market one year later on 14 of 14 occasions can appear conclusive. **[Computed]** The market was higher after 252 trading days on 79% of all days between 1950 and 2025. A signal with no information has a probability of $0.79^{14} = 3.7\%$ of the same record if the occasions are independent. An analyst who tried 20 unrelated rules would find at least one such record with probability $1-(1-0.037)^{20} = 53\%$.

**Check.** Report the number of episodes and the first-day return of each.

**Remedy.** Use continuous forecasts, more markets, or a horizon short enough to provide more independent outcomes. Compare hit rates with the base rate for the same horizon.

## 6.5 Averaging over signal days instead of trades

**Error.** The backtest averages forward returns over every day in the extreme zone.

**Mechanism.** The long episodes contribute most days, and many of those days fall near the low or after it. A trader who enters on the first day holds through the decline. For breadth since 1990 the all-days average is +2.12% and the first-day average is −0.96% (§5.4).

**Check.** Compute both averages. A large gap means that the result depends on adding to the position or on waiting.

**Remedy.** Simulate the actual entry rule, including the capital needed to add to a losing position. If the rule waits for the reading to leave the extreme zone, test that rule and count its missed trades.

## 6.6 Ignoring the change in risk

**Error.** The study compares average returns after fear and after neutral readings, and omits volatility.

**Mechanism.** Fear readings coincide with high volatility. In §5.4 the standard deviation of 21-day returns was 7.3% after high-VIX readings and 4.5% after neutral ones. A fixed-size position takes about 60% more risk in the first state.

**Check.** Report the mean, the standard deviation and the worst outcome in each state.

**Remedy.** Size the position by forecast volatility, and compare results per unit of risk. The fear premium then appears as a smaller position with a higher expected return per unit of risk.

## 6.7 Reading intent into ambiguous data

**Error.** An analyst reads put volume as pessimism, a short futures position as a bearish view, or a high VIX as panic.

**Mechanism.** Trades and positions have several possible motives (§4.3, §4.6), and prices of insurance include a fair charge for risk (§4.4).

**Check.** Ask which other activity would produce the same reading, and find a series that separates the two. For a leveraged-fund short in index futures, compare the futures basis with financing rates to see whether arbitrage explains it.

**Remedy.** Prefer data that identify direction and trader type. Otherwise treat the reading as evidence of activity, with unknown sign.

## 6.8 Timing and data errors

**Error.** The test uses data that were not yet available or that were later changed.

**Mechanism and examples.**

- CFTC positions dated Tuesday but published on Friday.
- A signal computed from the closing VIX and traded at the same close. The VIX value for the close is final only after the stock market has closed.
- Breadth computed with today's index members (§4.1).
- Index histories published before the index existed. Cboe launched SKEW in 2011 and calculated its earlier values back to 1990 from archived prices. The values are correct in their inputs, but no trader saw them.
- Series that the vendor has revised, moved or restricted. NAAIM, for example, moved its index to subscription access in August 2026.

**Check.** Delay every input by one more day and rerun. A large drop in performance indicates timing dependence.

**Remedy.** Store each reading together with its time of receipt.

## 6.9 Searching over definitions

**Error.** The analyst tries several smoothing lengths, thresholds, horizons and confirmation filters, and reports the best.

**Mechanism.** Each choice is a separate test. Four smoothing windows, five thresholds, four horizons and three filters give 240 rules for one indicator. Given the number of factors already tried, a new one needs a $t$-statistic above 3.0 ([Harvey, Liu & Zhu, 2016](https://www.nber.org/papers/w20592){target="_blank"}).

**Check.** Record every variant tried. Compare the best with the distribution of the best result from the same search on data with shuffled signals.

**Remedy.** Fix one definition per indicator from published convention before looking at returns, and test all indicators with the same design, as in §5.

## 6.10 Persistent predictors and overlapping returns

**Error.** A regression of one-year returns on a slow sentiment index reports a high $R^2$ and a large $t$-statistic.

**Mechanism.** Two statistical effects inflate the result. First, the slope is biased in small samples when the predictor is persistent and its shocks are correlated with returns. Both conditions hold here: a return shock changes the VIX and breadth on the same day. Second, with persistent predictors, estimates at different horizons are almost perfectly correlated even when nothing is predictable. An $R^2$ that rises with the horizon is therefore not independent confirmation.

**Check.** Simulate returns with no predictability and a predictor with the same persistence and shock correlation. Compare the actual $t$-statistic with the simulated distribution.

**Remedy.** Rely on non-overlapping or out-of-sample results, and use heteroskedasticity- and autocorrelation-consistent standard errors.

## 6.11 Treating an extreme as a turning point

**Error.** A trader sells because sentiment is at a record high.

**Mechanism.** Returns depend on the change in demand (§2.1). A record level shows that demand has grown. It does not show that the growth has ended. Records also cluster: after one record, another is more likely than on an average day.

**Check.** Measure how long past extremes lasted. In 2020–2021 the equity put/call ratio stayed at levels previously classed as extreme for about two years.

**Remedy.** Add a condition on the change, such as a reading that has moved back inside its normal range. The condition reduces early entries at the price of later ones, and it must pass the same tests as any other rule.

## 6.12 Applying results from one market to another

**Error.** An investor applies US equity-index findings to single stocks, commodities or cryptocurrency.

**Mechanism.** The sign can differ by market. Put buying predicts lower returns for single stocks (§4.3), while practitioners read heavy index put buying as bullish. The period matters too. US equities gained more in the month after weak breadth since 1990 than in 1928–1989 (§5.4), which favours rules that buy after falls.

**Check.** Test each market separately, and test the period before 1990 where data exist. In §5.4 the breadth result disappeared in both earlier periods.

**Remedy.** State the market, horizon and period together with every sentiment result.

> ### §6 Key takeaways
>
> 1. Several sentiment indicators agreeing after a sell-off is one observation, because each restates the same price move.
> 2. Estimate returns after all extreme readings. Do not start from past lows.
> 3. Count episodes. Eighty-seven are needed to detect a 1.5% effect when outcomes have a 7% standard deviation.
> 4. A 14-for-14 record at a one-year horizon has a 3.7% probability with no information, and becomes likely after 20 attempts.
> 5. Simulate the entry a trader would make. All-days averages give credit for buying near the low.
> 6. Fixed thresholds fail when the series drifts. Level extremes do not indicate that demand has started to reverse.

---

```{=latex}
\newpage
```

# 7. A procedure for using sentiment {#procedure}

The following are recommendations. They reflect the evidence in §5 and the author's judgment.

## 7.1 Choose the role first

```mermaid
flowchart TD
    Q0["What decision should<br/>sentiment inform?"]
    Q0 -->|"Position size or risk limit"| A1["Use VIX and realised volatility<br/>as a volatility forecast"]
    Q0 -->|"Entry timing of an existing strategy"| Q1["Is the strategy hurt<br/>by sharp sell-offs?"]
    Q0 -->|"Direction of the market"| Q2["Does the residual beat a<br/>price-only model out of sample?"]
    Q0 -->|"Choice among stocks"| A5["Use slow composite sentiment<br/>to scale short legs of anomalies"]
    Q1 -->|"Yes"| A2["Use VIX/VIX3M above 1<br/>as a stress flag"]
    Q1 -->|"No"| A3["Leave sentiment out"]
    Q2 -->|"Yes"| A4["Small, volatility-scaled tilt<br/>after fear readings"]
    Q2 -->|"No"| A3
    style A1 fill:#0B6E75,color:#fff
    style A2 fill:#0B6E75,color:#fff
    style A4 fill:#0B6E75,color:#fff
    style A5 fill:#0B6E75,color:#fff
    style A3 fill:#58666E,color:#fff
```

Every branch shares three requirements: publication-time data, a price-only benchmark, and a count of independent episodes.

**Sizing.** This use has the strongest support. The VIX and realised volatility forecast risk over the next month. The forecast does not depend on whether investors are irrational.

**Conditioning.** Sentiment can indicate when another strategy faces unusual conditions. A short-term reversal strategy earns more when the VIX is high (§2.4). A momentum strategy is exposed to sharp rebounds after panics, which [Momentum in Financial Markets](momentum_deep_dive.html) discusses.

**Direction.** This use has the weakest support. If the residual passes the tests, use a small tilt after fear readings and none after greed readings, in line with the asymmetry in §5.4.

**Cross-section.** Slow composite sentiment has published support for scaling the short legs of anomaly strategies (§4.9). Borrowing costs reduce the available profit, because the affected stocks are expensive to short.

## 7.2 A minimal starting set

Choose one indicator from each kind of evidence in §1.4, so that the inputs differ.

| Role | Indicator | Transform |
|---|---|---|
| What investors pay | VIX | Residual after realised volatility and trailing returns |
| Acute stress | VIX/VIX3M | Log ratio, no smoothing |
| What investors trade | Equity put/call | 10-day average, log, two-year normalisation, residual |
| What investors hold | Aggregate short interest | Log, less a trend fitted to past data, dated by release |
| What investors say | AAII bull–bear spread | Four-week average, residual |

Add breadth if the strategy trades trends. Omit RSI and technical ratings from the sentiment set, and evaluate them as price rules.

## 7.3 Build order

1. **Data store.** Save each series with the date it describes and its publication time. *Gate:* a reading requested as of any past moment returns only values with an earlier publication time.
2. **Price-only benchmark.** Fit the forecasting model on trailing returns and realised volatility. *Gate:* record its out-of-sample error before loading any sentiment series.
3. **Residuals.** Compute equation 3.3 for each indicator. *Gate:* the residuals have a correlation near zero with the controls out of sample.
4. **One pre-specified test per indicator.** Use the design of §5.2. *Gate:* the improvement over the benchmark is positive out of sample and in at least two sub-periods.
5. **Trade simulation.** Include first-day entry, volatility scaling, costs and the worst episode. *Gate:* results hold with one extra day of delay.
6. **Small live allocation.** Record forecasts before outcomes. *Gate:* realised forecast errors match the test period.

A common outcome is that no indicator passes step 4. In that case the correct decision is to use the benchmark alone.

## 7.4 Questions for any sentiment chart

These questions apply to published claims as well as to in-house research.

1. How much of the indicator is explained by the last three months of returns?
2. How many independent episodes does the claim rest on?
3. What was the average outcome after every such reading, compared with the unconditional average?
4. Was the threshold set before the data shown?
5. Has the definition or the composition of participants changed?
6. Which other motive could produce the same reading?

> ### §7 Key takeaways
>
> 1. Use volatility-based sentiment for sizing first. The evidence for that use is the strongest.
> 2. Use sentiment as a condition on other strategies before using it as a directional signal.
> 3. If a directional tilt passes the tests, apply it after fear readings only.
> 4. Establish the price-only benchmark before loading any sentiment data.

---

# 8. Synthesis {#synthesis}

Three ideas account for most of this chapter.

**Returns depend on the change in sentiment-driven demand.** The level of optimism is informative only through what it implies about future changes. This explains why the same reading supports both a confirmation and a contrarian interpretation, and why extremes can last.

**An indicator is price path plus structure plus residual.** Equation 2.1 supplies the main diagnostic. The price path explains most of the variance of breadth, put/call and volatility indicators. Structural change explains why fixed thresholds stop working. Only the residual can add information.

**Extremes are rare and come in runs.** The number of independent episodes, 5 to 38 in the tests here, limits what any study of extremes can establish.

The table collects relations that prevent double counting.

| Statement | Status |
|---|---|
| RSI and technical ratings are functions of the instrument's own price and volume | Exact |
| The McClellan summation index depends only on two current averages (equation 4.1) | Exact |
| TRIN is average volume per decliner divided by average volume per advancer | Exact |
| The COT index and the stochastic oscillator apply the same range formula to different series | Exact, except that the stochastic takes its extremes from daily lows and highs |
| VIX² is expected variance plus a risk premium | Exact under the VIX definition, up to discretisation and jumps |
| A record speculative long position reflects a strong past trend | Approximate |
| "Oversold", "washed-out breadth" and "panic put buying" after a sell-off are one event | Approximate |
| "Technical sentiment" on a trading platform and in this chapter | Same name, different quantities |

The evidence supports a few limited conclusions. Investors extrapolate, their flows move prices, and part of the movement reverses. Buyers who supply liquidity in a panic have earned a positive return on average, with large losses in some episodes. The evidence does not settle whether public technical indicators add anything to a model that already includes the price path. In the tests of this chapter, the gain was small and close to the limits of what 13 to 36 years of data can detect.

> ### §8 Key takeaways
>
> 1. Ask what a reading implies about the change in demand.
> 2. Judge an indicator by its residual after returns and volatility.
> 3. State the number of independent episodes with every result.

---

```{=latex}
\newpage
```

# 9. Literature {#literature}

The body does not depend on this section. It records the sources behind the body, the disagreements among them, and which sources publish or sell the indicators they discuss.

§1. [Baker & Wurgler (2007)](https://www.nber.org/papers/w13189){target="_blank"} give the definition of investor sentiment used in §1.1, and their article is the most accessible overview. TradingView (2026), a charting platform, documents its own technical rating. [Tetlock (2007)](https://doi.org/10.1111/j.1540-6261.2007.01232.x){target="_blank"} is an early study of text-based sentiment from the media.

§2.1–2.2. [De Long, Shleifer, Summers & Waldmann (1990)](https://gwern.net/doc/economics/1990-delong.pdf){target="_blank"} model why informed investors do not fully offset mistaken beliefs. [Shleifer & Vishny (1997)](https://doi.org/10.1111/j.1540-6261.1997.tb03807.x){target="_blank"} show how arbitrage capital shrinks when mispricing grows. [Barberis, Greenwood, Jin & Shleifer (2018)](https://www.nber.org/papers/w21944){target="_blank"} model the building of demand from extrapolation.

§2.3–2.4. Murphy (1999) states the conventional argument from contrary opinion. [Nagel (2012)](https://www.nber.org/papers/w17653){target="_blank"} shows that the returns to supplying liquidity rise with the VIX.

§4.1–4.2. [Zaremba, Szyszka, Karathanasopoulos & Mikutowski (2021)](https://doi.org/10.1016/j.econmod.2020.04.006){target="_blank"} support breadth as a confirmation signal across countries and industries. [Brown & Cliff (2004)](https://doi.org/10.1016/j.jempfin.2002.12.001){target="_blank"} find that sentiment follows returns more than it leads them in the US near term. Murphy (1999) reports the conventional levels for breadth and the Arms index. [Simon & Wiggins (2001)](https://doi.org/10.1002/fut.4){target="_blank"} give the most direct test in favour of the contrarian reading, on one decade of data.

§4.3. [Pan & Poteshman (2006)](https://www.nber.org/papers/w10925){target="_blank"} show that signed option volume predicts single-stock returns, which the public ratio cannot reproduce because it lacks the sign. For the market as a whole, [Simon & Wiggins (2001)](https://doi.org/10.1002/fut.4){target="_blank"} support the contrarian reading, while [Wang, Keswani & Taylor (2006)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=499502){target="_blank"} find that returns and volatility lead sentiment measures. The reverse effect is weak. [Bryzgalova, Pavlova & Sikorskaya (2023)](https://doi.org/10.1111/jofi.13285){target="_blank"} document the change in who trades options. Cboe, which publishes the ratios, records the definition changes in its archive file.

§4.4–4.5. [Giot (2005)](https://doi.org/10.3905/jpm.2005.500363){target="_blank"} studies returns after high implied volatility. [Bollerslev, Tauchen & Zhou (2009)](https://doi.org/10.1093/rfs/hhp008){target="_blank"} study the variance risk premium as a predictor. [Goyal, Welch & Zafirov (2024)](https://doi.org/10.1093/rfs/hhae044){target="_blank"} challenge that result on a longer sample. Cboe publishes both the VIX and SKEW.

§4.6. [Moskowitz, Ooi & Pedersen (2012)](https://doi.org/10.1016/j.jfineco.2011.11.003){target="_blank"} document that speculators hold trend positions. Murphy (1999) gives the convention of following commercials. Studies disagree on whether positions forecast returns. [Sanders, Irwin & Merrin (2009)](https://ageconsearch.umn.edu/record/54547/files/JARE_Aug09__04R_pp276-296.pdf){target="_blank"} find that positions follow prices in agricultural markets, and [De Roon, Nijman & Veld (2000)](https://doi.org/10.1111/0022-1082.00253){target="_blank"} find an effect of hedging pressure on futures returns. [Kang, Rouwenhorst & Tang (2020)](https://doi.org/10.1111/jofi.12845){target="_blank"} reconcile the two views by separating the insurance premium from the liquidity premium.

§4.7. [Rapach, Ringgenberg & Zhou (2016)](https://doi.org/10.1016/j.jfineco.2016.03.004){target="_blank"} propose aggregate short interest as a bearish predictor. [Goyal, Welch & Zafirov (2024)](https://doi.org/10.1093/rfs/hhae044){target="_blank"} find it weaker in sample on later data but still positive out of sample. [Ben-Rephael, Kandel & Wohl (2012)](https://en-coller.tau.ac.il/sites/nihul_en.tau.ac.il/files/RP_219_Wohl_0.pdf){target="_blank"} measure price pressure from fund flows and its reversal. [Frazzini & Lamont (2008)](https://www.nber.org/papers/w11526){target="_blank"} use fund flows as a sentiment measure for individual stocks.

§4.8. [Greenwood & Shleifer (2014)](https://www.nber.org/papers/w18686){target="_blank"} show that survey expectations extrapolate past returns. [Fisher & Statman (2000)](https://doi.org/10.2469/faj.v56.n2.2340){target="_blank"} find that individual investors' sentiment works as a contrarian indicator. [Solt & Statman (1988)](https://doi.org/10.2469/faj.v44.n5.45){target="_blank"} find no forecasting value in newsletter sentiment, and [Clarke & Statman (1998)](https://econpapers.repec.org/RePEc:taf:ufajxx:v:54:y:1998:i:3:p:63-72){target="_blank"} reach the same conclusion a decade later. [Brown & Cliff (2005)](https://doi.org/10.1086/427633){target="_blank"} relate surveys to multiyear returns. Two sources here publish the survey they discuss. AAII runs the AAII survey, and [Rotblut (2013)](https://www.aaii.com/journal/article3/is-the-aaii-sentiment-survey-a-contrarian-indicator){target="_blank"} is its own journal's test of that survey. NAAIM publishes the NAAIM index, states that it is not predictive, and moved it to subscription access in 2026.

§4.9. [Baker & Wurgler (2006)](https://www.nber.org/papers/w10449){target="_blank"} construct the main academic composite and measure its effect across stocks. [Stambaugh, Yu & Yuan (2012)](https://doi.org/10.1016/j.jfineco.2011.12.001){target="_blank"} extend the result to anomaly short legs. [Sibley, Wang, Xing & Zhang (2016)](https://doi.org/10.1016/j.jbankfin.2015.10.001){target="_blank"} argue that business-cycle and risk variables account for much of the index. [Huang, Jiang, Tu & Zhou (2015)](https://doi.org/10.1093/rfs/hhu080){target="_blank"} reweight it to forecast the market, and [Goyal, Welch & Zafirov (2024)](https://doi.org/10.1093/rfs/hhae044){target="_blank"} reject that variable out of sample. [Neely, Rapach, Tu & Zhou (2014)](https://doi.org/10.1287/mnsc.2013.1838){target="_blank"} support price-based rules as predictors of the equity premium, which the same re-examination also disputes.

§5. [Stambaugh, Yu & Yuan (2014)](https://www.nber.org/papers/w18231){target="_blank"} test by simulation whether a persistent series could produce the anomaly results by chance. [Goyal, Welch & Zafirov (2024)](https://doi.org/10.1093/rfs/hhae044){target="_blank"} re-examine most of the market-level predictors cited in this chapter. Whether the cross-sectional predictor is sentiment or the business cycle remains disputed. So does the question of whether public technical indicators add anything to a model that already includes the price path.

§6. [Harvey, Liu & Zhu (2016)](https://www.nber.org/papers/w20592){target="_blank"} set a higher significance threshold under multiple testing. [Stambaugh (1999)](https://www.nber.org/papers/t0240){target="_blank"} derives the small-sample bias with persistent predictors, and [Boudoukh, Richardson & Whitelaw (2008)](https://www.nber.org/papers/w11841){target="_blank"} show why results at long horizons are not independent evidence.

Murphy (1999) and [Rotblut (2013)](https://www.aaii.com/journal/article3/is-the-aaii-sentiment-survey-a-contrarian-indicator){target="_blank"} come from an author and an organisation that sell research, data or trading services, so their performance claims need independent tests.

**Recommended reading.**

1. [Baker & Wurgler (2007)](https://www.nber.org/papers/w13189){target="_blank"}, for the concept.
2. [Greenwood & Shleifer (2014)](https://www.nber.org/papers/w18686){target="_blank"}, for what surveys measure.
3. [Ben-Rephael, Kandel & Wohl (2012)](https://en-coller.tau.ac.il/sites/nihul_en.tau.ac.il/files/RP_219_Wohl_0.pdf){target="_blank"}, for price pressure and reversal in data.
4. [Pan & Poteshman (2006)](https://www.nber.org/papers/w10925){target="_blank"}, for what option volume does and does not reveal.
5. [Goyal, Welch & Zafirov (2024)](https://doi.org/10.1093/rfs/hhae044){target="_blank"}, for how few market predictors keep working.

---

```{=latex}
\newpage
```

# 10. References {#references}

For entries marked *Paywalled*, the search found no free copy.

- **Baker, M. & Wurgler, J. (2006).** ["Investor Sentiment and the Cross-Section of Stock Returns."](https://www.nber.org/papers/w10449){target="_blank"} *Journal of Finance* 61(4), 1645–1680.
- **Baker, M. & Wurgler, J. (2007).** ["Investor Sentiment in the Stock Market."](https://www.nber.org/papers/w13189){target="_blank"} *Journal of Economic Perspectives* 21(2), 129–151.
- **Barberis, N., Greenwood, R., Jin, L. & Shleifer, A. (2018).** ["Extrapolation and Bubbles."](https://www.nber.org/papers/w21944){target="_blank"} *Journal of Financial Economics* 129(2), 203–227.
- **Ben-Rephael, A., Kandel, S. & Wohl, A. (2012).** ["Measuring Investor Sentiment with Mutual Fund Flows."](https://en-coller.tau.ac.il/sites/nihul_en.tau.ac.il/files/RP_219_Wohl_0.pdf){target="_blank"} *Journal of Financial Economics* 104(2), 363–382.
- **Bollerslev, T., Tauchen, G. & Zhou, H. (2009).** ["Expected Stock Returns and Variance Risk Premia."](https://doi.org/10.1093/rfs/hhp008){target="_blank"} *Review of Financial Studies* 22(11), 4463–4492. [[Working paper]](https://repec.econ.au.dk/repec/creates/rp/08/rp08_48.pdf){target="_blank"}
- **Boudoukh, J., Richardson, M. & Whitelaw, R. F. (2008).** ["The Myth of Long-Horizon Predictability."](https://www.nber.org/papers/w11841){target="_blank"} *Review of Financial Studies* 21(4), 1577–1605.
- **Brown, G. W. & Cliff, M. T. (2004).** ["Investor Sentiment and the Near-Term Stock Market."](https://doi.org/10.1016/j.jempfin.2002.12.001){target="_blank"} *Journal of Empirical Finance* 11(1), 1–27. *Paywalled.*
- **Brown, G. W. & Cliff, M. T. (2005).** ["Investor Sentiment and Asset Valuation."](https://doi.org/10.1086/427633){target="_blank"} *Journal of Business* 78(2), 405–440. *Paywalled.*
- **Bryzgalova, S., Pavlova, A. & Sikorskaya, T. (2023).** ["Retail Trading in Options and the Rise of the Big Three Wholesalers."](https://doi.org/10.1111/jofi.13285){target="_blank"} *Journal of Finance* 78(6), 3465–3514. *Paywalled.*
- **Clarke, R. G. & Statman, M. (1998).** ["Bullish or Bearish?"](https://econpapers.repec.org/RePEc:taf:ufajxx:v:54:y:1998:i:3:p:63-72){target="_blank"} *Financial Analysts Journal* 54(3), 63–72. *Paywalled.*
- **De Long, J. B., Shleifer, A., Summers, L. H. & Waldmann, R. J. (1990).** ["Noise Trader Risk in Financial Markets."](https://gwern.net/doc/economics/1990-delong.pdf){target="_blank"} *Journal of Political Economy* 98(4), 703–738.
- **De Roon, F. A., Nijman, T. E. & Veld, C. (2000).** ["Hedging Pressure Effects in Futures Markets."](https://doi.org/10.1111/0022-1082.00253){target="_blank"} *Journal of Finance* 55(3), 1437–1456. *Paywalled.*
- **Fisher, K. L. & Statman, M. (2000).** ["Investor Sentiment and Stock Returns."](https://doi.org/10.2469/faj.v56.n2.2340){target="_blank"} *Financial Analysts Journal* 56(2), 16–23. *Paywalled.*
- **Frazzini, A. & Lamont, O. A. (2008).** ["Dumb Money: Mutual Fund Flows and the Cross-Section of Stock Returns."](https://www.nber.org/papers/w11526){target="_blank"} *Journal of Financial Economics* 88(2), 299–322.
- **Giot, P. (2005).** ["Relationships Between Implied Volatility Indexes and Stock Index Returns."](https://doi.org/10.3905/jpm.2005.500363){target="_blank"} *Journal of Portfolio Management* 31(3), 92–100. *Paywalled.*
- **Goyal, A., Welch, I. & Zafirov, A. (2024).** ["A Comprehensive 2022 Look at the Empirical Performance of Equity Premium Prediction."](https://doi.org/10.1093/rfs/hhae044){target="_blank"} *Review of Financial Studies* 37(11), 3490–3557.
- **Greenwood, R. & Shleifer, A. (2014).** ["Expectations of Returns and Expected Returns."](https://www.nber.org/papers/w18686){target="_blank"} *Review of Financial Studies* 27(3), 714–746.
- **Harvey, C. R., Liu, Y. & Zhu, H. (2016).** ["…and the Cross-Section of Expected Returns."](https://www.nber.org/papers/w20592){target="_blank"} *Review of Financial Studies* 29(1), 5–68.
- **Huang, D., Jiang, F., Tu, J. & Zhou, G. (2015).** ["Investor Sentiment Aligned: A Powerful Predictor of Stock Returns."](https://doi.org/10.1093/rfs/hhu080){target="_blank"} *Review of Financial Studies* 28(3), 791–837. *Paywalled.*
- **Kang, W., Rouwenhorst, K. G. & Tang, K. (2020).** ["A Tale of Two Premiums: The Role of Hedgers and Speculators in Commodity Futures Markets."](https://doi.org/10.1111/jofi.12845){target="_blank"} *Journal of Finance* 75(1), 377–417. [[Working paper]](https://conference.nber.org/conf_papers/f69870/f69870.pdf){target="_blank"}
- **Moskowitz, T. J., Ooi, Y. H. & Pedersen, L. H. (2012).** ["Time Series Momentum."](https://doi.org/10.1016/j.jfineco.2011.11.003){target="_blank"} *Journal of Financial Economics* 104(2), 228–250.
- **Murphy, J. J. (1999).** *Technical Analysis of the Financial Markets.* New York Institute of Finance.
- **Nagel, S. (2012).** ["Evaporating Liquidity."](https://www.nber.org/papers/w17653){target="_blank"} *Review of Financial Studies* 25(7), 2005–2039.
- **Neely, C. J., Rapach, D. E., Tu, J. & Zhou, G. (2014).** ["Forecasting the Equity Risk Premium: The Role of Technical Indicators."](https://doi.org/10.1287/mnsc.2013.1838){target="_blank"} *Management Science* 60(7), 1772–1791.
- **Pan, J. & Poteshman, A. M. (2006).** ["The Information in Option Volume for Future Stock Prices."](https://www.nber.org/papers/w10925){target="_blank"} *Review of Financial Studies* 19(3), 871–908.
- **Rapach, D. E., Ringgenberg, M. C. & Zhou, G. (2016).** ["Short Interest and Aggregate Stock Returns."](https://doi.org/10.1016/j.jfineco.2016.03.004){target="_blank"} *Journal of Financial Economics* 121(1), 46–65. *Paywalled.*
- **Rotblut, C. (2013).** ["Is the AAII Sentiment Survey a Contrarian Indicator?"](https://www.aaii.com/journal/article3/is-the-aaii-sentiment-survey-a-contrarian-indicator){target="_blank"} *AAII Journal*, June 2013.
- **Sanders, D. R., Irwin, S. H. & Merrin, R. P. (2009).** ["Smart Money: The Forecasting Ability of CFTC Large Traders in Agricultural Futures Markets."](https://ageconsearch.umn.edu/record/54547/files/JARE_Aug09__04R_pp276-296.pdf){target="_blank"} *Journal of Agricultural and Resource Economics* 34(2), 276–296.
- **Shleifer, A. & Vishny, R. W. (1997).** ["The Limits of Arbitrage."](https://doi.org/10.1111/j.1540-6261.1997.tb03807.x){target="_blank"} *Journal of Finance* 52(1), 35–55. *Paywalled.*
- **Sibley, S. E., Wang, Y., Xing, Y. & Zhang, X. (2016).** ["The Information Content of the Sentiment Index."](https://doi.org/10.1016/j.jbankfin.2015.10.001){target="_blank"} *Journal of Banking & Finance* 62, 164–179. *Paywalled.*
- **Simon, D. P. & Wiggins, R. A. (2001).** ["S&P Futures Returns and Contrary Sentiment Indicators."](https://doi.org/10.1002/fut.4){target="_blank"} *Journal of Futures Markets* 21(5), 447–462. *Paywalled.*
- **Solt, M. E. & Statman, M. (1988).** ["How Useful Is the Sentiment Index?"](https://doi.org/10.2469/faj.v44.n5.45){target="_blank"} *Financial Analysts Journal* 44(5), 45–55. *Paywalled.*
- **Stambaugh, R. F. (1999).** ["Predictive Regressions."](https://www.nber.org/papers/t0240){target="_blank"} *Journal of Financial Economics* 54(3), 375–421.
- **Stambaugh, R. F., Yu, J. & Yuan, Y. (2012).** ["The Short of It: Investor Sentiment and Anomalies."](https://doi.org/10.1016/j.jfineco.2011.12.001){target="_blank"} *Journal of Financial Economics* 104(2), 288–302. *Paywalled.*
- **Stambaugh, R. F., Yu, J. & Yuan, Y. (2014).** ["The Long of It: Odds That Investor Sentiment Spuriously Predicts Anomaly Returns."](https://www.nber.org/papers/w18231){target="_blank"} *Journal of Financial Economics* 114(3), 613–619.
- **Tetlock, P. C. (2007).** ["Giving Content to Investor Sentiment: The Role of Media in the Stock Market."](https://doi.org/10.1111/j.1540-6261.2007.01232.x){target="_blank"} *Journal of Finance* 62(3), 1139–1168. *Paywalled.*
- **Wang, Y.-H., Keswani, A. & Taylor, S. J. (2006).** ["The Relationships Between Sentiment, Returns and Volatility."](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=499502){target="_blank"} *International Journal of Forecasting* 22(1), 109–123.
- **Zaremba, A., Szyszka, A., Karathanasopoulos, A. & Mikutowski, M. (2021).** ["Herding for Profits: Market Breadth and the Cross-Section of Global Equity Returns."](https://doi.org/10.1016/j.econmod.2020.04.006){target="_blank"} *Economic Modelling* 97, 348–364. *Paywalled.*

---

```{=latex}
\newpage
```

# Appendix A. Concepts and prerequisites {#concepts}

This appendix explains the statistical and market concepts that the chapter uses without building them up. A later entry may use an earlier one, so the order runs from returns and regression to options, futures and trading. Each entry gives the idea in words, the formal definition, the place in the chapter that relies on it, and a source for further study. The symbols follow the notation block. $K$ is a number of indicators or tests, as in §3.5, so option entries write the strike price as $X$.

**Index.** The table lists each concept and the section that first relies on it.

| Concept | Used in | Entry |
|---|---|---|
| Log returns and excess returns | §2.1, §5.2 | [A.1](#a1) |
| Standard errors and the $t$-statistic | §2.2, §5.3 | [A.2](#a2) |
| Regression on controls, $R^2$ and residuals | §2.5, §3.4 | [A.3](#a3) |
| Autocorrelation and persistence | §2.2, §6.10 | [A.4](#a4) |
| Simple and exponential moving averages | §3.2, §4.1 | [A.5](#a5) |
| Overlapping returns and Newey–West standard errors | §5.2 | [A.6](#a6) |
| Out-of-sample $R^2$ and look-ahead | §5.2 | [A.7](#a7) |
| Bias with persistent predictors | §6.10 | [A.8](#a8) |
| Granger causality | §4.3 | [A.9](#a9) |
| Multiple testing and the Bonferroni correction | §5.3, §6.9 | [A.10](#a10) |
| Principal components and eigenvalues | §3.5, §4.9 | [A.11](#a11) |
| Options: puts, calls and implied volatility | §1.4, §4.3 | [A.12](#a12) |
| Risk-neutral expectation and the variance risk premium | §4.4 | [A.13](#a13) |
| Skewness | §4.5 | [A.14](#a14) |
| Futures, open interest and index arbitrage | §4.6 | [A.15](#a15) |
| Hedging pressure | §4.6 | [A.16](#a16) |
| Short selling, margin and limits of arbitrage | §2.1, §2.4 | [A.17](#a17) |
| Liquidity supply and price impact | §2.1, §2.4 | [A.18](#a18) |
| The cross-section, anomalies and the equity premium | §4.7, §4.9 | [A.19](#a19) |
| The closed-end fund discount | §4.9 | [A.20](#a20) |

## A.1 Log returns and excess returns {#a1}

**The idea.** A log return is the logarithm of a price ratio. Log returns add across time, so the return over a month is the sum of its daily returns. An excess return subtracts what the same money would have earned in Treasury bills. It measures the reward for holding a risky asset instead of cash.

**Formally.** With $r_t = \ln(S_t/S_{t-1})$, the return over the next $h$ days is $r_{t,h} = \sum_{i=1}^{h} r_{t+i}$. The simple return is $e^{r_{t,h}} - 1$. The two are close for small moves and differ for large ones: a log return of −24.5% is a simple return of −21.7%. If $r^f_t$ is the log return on bills on day $t$, the excess return is $r_t - r^f_t$, summed over the same days.

**Why it appears here.** §2.1 uses the additivity to separate changes in value from changes in demand. Every forecast target in §5 is an excess log return.

**Deeper.** [Log Returns](log_returns.html) covers the conversion between the two kinds of return.

## A.2 Standard errors and the $t$-statistic {#a2}

**The idea.** An average computed from a sample differs from the true average by chance. The standard error measures the typical size of that difference. The $t$-statistic divides the estimate by its standard error. A value near zero means that chance alone could easily produce the estimate.

**Formally.** For $N$ independent outcomes with mean $\mu$ and standard deviation $\sigma$, the standard error of the average is $\sigma/\sqrt{N}$, and the $t$-statistic is $t = \hat\mu\sqrt{N}/\hat\sigma$. If the true mean is zero and $N$ is large, $|t|$ exceeds 1.96 in 5% of samples. The expected $t$-statistic is about $\mu\sqrt{N}/\sigma$, so an expected value of 2 needs

$$
N \approx \left(\frac{2\sigma}{\mu}\right)^2 .
$$

When the true effect has exactly this size, the estimated $t$-statistic falls below 2 in about half of all samples. A study that should detect the effect reliably needs more observations.

**Why it appears here.** The formula gives the 127 months of §2.2 and the 87 episodes of §6.4. §5.3 reports a $t$-statistic for every slope.

**Deeper.** [Econometrics Foundations](econometrics_foundations.html#4-inference), Section 4.

## A.3 Regression on controls, $R^2$ and residuals {#a3}

**The idea.** A regression finds the weighted sum of some variables (the controls) that best matches another variable. The $R^2$ is the share of the variable's variance that this weighted sum reproduces. The residual is the part that the controls do not reproduce.

**Formally.** The regression of $s_t$ on $\mathbf{c}_t$ chooses $\hat a$ and $\hat{\mathbf{b}}$ to minimise $\sum_t (s_t - a - \mathbf{b}^{\top}\mathbf{c}_t)^2$. The residuals are $\hat e_t = s_t - \hat a - \hat{\mathbf{b}}^{\top}\mathbf{c}_t$, and

$$
R^2 = 1 - \frac{\operatorname{Var}(\hat e_t)}{\operatorname{Var}(s_t)} .
$$

In the sample used for fitting, the residuals have zero correlation with every control. On later data the correlation is only approximately zero. The regression captures linear relations only, so a residual can still depend on the controls in a nonlinear way.

**Why it appears here.** Figure 2.1 reports this $R^2$ for eight indicators. Equation 3.3 is the residual computed with coefficients from past data. In a regression of returns on an in-sample residual, the slope equals the indicator's slope in a regression of returns on the indicator and the controls together.

**Deeper.** [Econometrics Foundations](econometrics_foundations.html#3-regression), Section 3.

## A.4 Autocorrelation and persistence {#a4}

**The idea.** A series is persistent if a high value today makes a high value tomorrow likely. The VIX and breadth are persistent. Daily market returns have almost no persistence. A persistent series contains fewer independent observations than its length suggests, because neighbouring values repeat much of the same information.

**Formally.** The autocorrelation at lag $j$ is $\rho_j = \operatorname{Corr}(x_t, x_{t-j})$. The simplest persistent process is the first-order autoregression

$$
x_t = \phi\,x_{t-1} + v_t, \qquad 0<\phi<1,
$$

where $v_t$ is an unpredictable shock with mean zero. Its autocorrelation is $\rho_j = \phi^j$. The expected value $h$ periods ahead is $\phi^h x_t$, so the expected change is $-(1-\phi^h)x_t$. A shock loses half its size after $\ln 0.5/\ln\phi$ periods, its half-life. With $\phi = 0.8$ per month, the half-life is 3.1 months.

**Why it appears here.** §2.2 applies the process to demand $D_t$. Persistence also makes extreme readings come in runs (§6.4) and biases predictive regressions (A.8).

**Deeper.** [Econometrics Foundations](econometrics_foundations.html#8-time-series), Section 8.

## A.5 Simple and exponential moving averages {#a5}

**The idea.** A moving average reduces day-to-day noise by averaging recent values. A simple average weights the last $n$ values equally and ignores older ones. An exponential average gives each older value a constant fraction of the weight of the next newer one, so it needs only yesterday's average and today's value.

**Formally.** The exponential average of a series $x_t$ is $E_t = \alpha x_t + (1-\alpha)E_{t-1}$, where the smoothing constant $\alpha$ lies between 0 and 1. The value from $j$ days ago has weight $\alpha(1-\alpha)^j$, and the average age of the data is $(1-\alpha)/\alpha$ days. An $n$-day simple average has an average age of $(n-1)/2$ days. The two ages are equal when $\alpha = 2/(n+1)$. This is why an average with $\alpha = 0.10$ is called a 19-day average, and one with $\alpha = 0.05$ a 39-day average.

**Why it appears here.** The McClellan oscillator in §4.1 is the difference between two exponential averages. The factors 9 and 19 in equation 4.1 are their average ages. The lag in §3.2 is the average age of a simple average.

**Deeper.** *Forecasting: Principles and Practice*, 3rd ed., [chapter on exponential smoothing](https://otexts.com/fpp3/ses.html){target="_blank"}.

## A.6 Overlapping returns and Newey–West standard errors {#a6}

**The idea.** The 63-day return that starts today shares 62 of its 63 days with the return that starts tomorrow. Daily observations of 63-day returns are therefore almost copies of each other. The usual standard error treats them as independent and is too small. The Newey–West estimator adds the correlations between nearby observations. It belongs to the class called heteroskedasticity- and autocorrelation-consistent (HAC), which allows both changing variance and serial correlation.

**Formally.** Consider the regression $r_{t,h} = a + b\,z_t + \varepsilon_t$, where $z_t$ has mean zero and unit variance. Let $\hat\gamma_j$ be the sample autocovariance at lag $j$ of the product $z_t\hat\varepsilon_t$. With $J$ lags, the Newey–West standard error of $\hat b$ is

$$
\operatorname{se}(\hat b) = \sqrt{\frac{1}{N}\left[\hat\gamma_0 + 2\sum_{j=1}^{J}\left(1 - \frac{j}{J+1}\right)\hat\gamma_j\right]} .
$$

The weights fall linearly with the lag and keep the estimated variance from being negative. With $J = 0$ the formula ignores serial correlation. Overlap creates correlation up to lag $h-1$, so $J$ should be at least that large.

The correction is incomplete in samples of realistic length. When the predictor is persistent and the horizon is long, Newey–West tests still reject a true null hypothesis too often.

**Why it appears here.** §5.2 uses $J = 1.5h$, which is 31 lags at 21 days and 94 lags at 63 days. The remaining tendency to over-reject is one reason §6.10 also recommends non-overlapping and out-of-sample results.

**Deeper.** [Econometrics Foundations](econometrics_foundations.html#4-inference), Section 4.5, for a derivation and simulated rejection rates. Campbell, J. Y., Lo, A. W. & MacKinlay, A. C. (1997), *The Econometrics of Financial Markets*, Princeton University Press, Chapter 7, for long-horizon return regressions.

## A.7 Out-of-sample $R^2$ and look-ahead {#a7}

**The idea.** A regression fitted to a sample describes that sample better than it forecasts new data. An out-of-sample test forecasts each outcome with coefficients estimated only from earlier data. It then compares the errors with those of a simple benchmark. Look-ahead is the error of using information that was not available at the time of the forecast.

**Formally.** Let $\hat r_{t,h}$ be the forecast made at $t$, and let $\bar r_{t,h}$ be the average of the $h$-day returns completed by $t$. Then

$$
R^2_{\text{OOS}} = 1 - \frac{\sum_t (r_{t,h} - \hat r_{t,h})^2}{\sum_t (r_{t,h} - \bar r_{t,h})^2} .
$$

The value is 1 for perfect forecasts, zero when the model matches the benchmark, and negative when the benchmark is more accurate. It can be negative even when the true slope is not zero, because errors in the estimated coefficients add to the forecast error.

An $h$-day return that starts at day $i$ is known only at day $i+h$. A forecast at $t$ may therefore use only starting days up to $t-h$ for estimation.

**Why it appears here.** Tables 5.1 and 5.2 report this statistic for each raw indicator. §3.1 and §6.8 list other sources of look-ahead.

**Deeper.** Campbell & Thompson (2008), ["Predicting Excess Stock Returns Out of Sample: Can Anything Beat the Historical Average?"](https://doi.org/10.1093/rfs/hhm055){target="_blank"}, *Review of Financial Studies* 21(4).

## A.8 Bias with persistent predictors {#a8}

**The idea.** A regression of returns on a persistent predictor can have a slope that differs from zero on average, even when returns are unpredictable. This happens when a shock to returns also moves the predictor. In a finite sample, the estimated persistence of the predictor is too low on average. The correlation between the two shocks passes part of that error to the return slope.

**Formally.** Let $r_{t+1} = a + b\,x_t + \varepsilon_{t+1}$ and $x_{t+1} = \theta + \phi\,x_t + v_{t+1}$, with constant $\theta$. The estimate $\hat\phi$ has a bias of about $-(1+3\phi)/N$. The bias of the slope is approximately

$$
\mathbb{E}[\hat b - b] \approx -\,\frac{\operatorname{Cov}(\varepsilon,v)}{\operatorname{Var}(v)}\cdot\frac{1+3\phi}{N} .
$$

The bias is zero when the shocks are uncorrelated, and it shrinks as $N$ grows. A positive return shock raises an indicator oriented towards optimism, so the covariance is positive and the bias is negative. A negative slope is the contrarian sign. For these indicators the bias therefore favours the contrarian reading.

**Why it appears here.** §6.10 lists this bias as one of two effects that inflate the results of predictive regressions.

**Deeper.** [Stambaugh (1999)](https://www.nber.org/papers/t0240){target="_blank"}, and [Econometrics Foundations](econometrics_foundations.html#9-financial-econometrics), Section 9.2.

## A.9 Granger causality {#a9}

**The idea.** One series Granger-causes another if its past values improve forecasts of the other, beyond what the other's own past provides. The term describes forecasting ability. It does not show that changing the first series would change the second.

**Formally.** Regress $y_t$ on its own lags and on lags of $x_t$:

$$
y_t = a + \sum_{j=1}^{p}\beta_j\,y_{t-j} + \sum_{j=1}^{p}\delta_j\,x_{t-j} + \varepsilon_t .
$$

The series $x$ Granger-causes $y$ if the hypothesis $\delta_1 = \dots = \delta_p = 0$ is false. An $F$-test of that hypothesis compares the fit with and without the lags of $x$. $p$ is the number of lags.

**Why it appears here.** The studies in §4.3 and §4.6 that ask whether sentiment or positions lead returns, or follow them, compare forecasting ability in the two directions.

**Deeper.** [Econometrics Foundations](econometrics_foundations.html#8-time-series), Section 8.5.

## A.10 Multiple testing and the Bonferroni correction {#a10}

**The idea.** A 5% test rejects a true null hypothesis once in 20 attempts on average. An analyst who runs many tests therefore expects some significant results by chance. A correction raises the threshold so that the whole set of tests has a small probability of any false rejection.

**Formally.** With $K$ tests at level $p$ each and no true effects, the expected number of false rejections is $Kp$. If the tests are independent, the probability of at least one is $1-(1-p)^K$. The Bonferroni correction tests each hypothesis at level $p/K$. The probability of any false rejection is then at most $p$, for any dependence between the tests. For $K = 32$ and $p = 0.05$, the level is 0.0016, which corresponds to $|t| > 3.16$. The correction is conservative when the tests are strongly correlated.

**Why it appears here.** §5.3 applies the correction to 32 slopes. §6.4 uses the formula for at least one success in 20 attempts. §6.9 applies the argument to searches over definitions.

**Deeper.** [Harvey, Liu & Zhu (2016)](https://www.nber.org/papers/w20592){target="_blank"}, and [Econometrics Foundations](econometrics_foundations.html#a15), Appendix A.15.

## A.11 Principal components and eigenvalues {#a11}

**The idea.** Several correlated series often move together along a few common directions. Principal component analysis finds the weighted average of the series that has the largest variance. It then finds the next one, uncorrelated with the first, and so on. If one component explains most of the variance, the series contain little separate information.

**Formally.** Let $\mathbf{C}$ be the $K\times K$ correlation matrix of the series. An eigenvector $\mathbf{w}_i$ and its eigenvalue $\ell_i$ satisfy $\mathbf{C}\mathbf{w}_i = \ell_i\mathbf{w}_i$. The vector $\mathbf{w}_i$, scaled to unit length, holds the weights of component $i$, and $\ell_i$ is that component's variance. The eigenvalues sum to $K$, so component $i$ explains the share $\ell_i/K$. For two indicators with correlation $\rho$, the eigenvalues are $1+\rho$ and $1-\rho$, and equation 3.4 gives $K_{\text{eff}} = 2/(1+\rho^2)$. At $\rho = 0.5$ this is 1.6.

**Why it appears here.** §3.5 uses the eigenvalues to count independent indicators. The Baker–Wurgler index of §4.9 is a first principal component.

**Deeper.** [Implied Volatility](implied_volatility.html#a22), Appendix A.22, applies the method to option prices.

## A.12 Options: puts, calls and implied volatility {#a12}

**The idea.** A call gives its owner the right to buy an asset at a fixed price, the strike, until or at a fixed date. A put gives the right to sell. The buyer pays a premium and cannot lose more than that. The seller receives the premium and must perform if the buyer exercises. A put on an asset that the buyer owns works like insurance, because it sets a minimum sale price.

**Formally.** At expiry $T$ with strike $X$, a call pays $\max(S_T - X, 0)$ and a put pays $\max(X - S_T, 0)$. An option is *at the money* when $X$ is near the current price. It is *out of the money* when immediate exercise would pay nothing: a put with $X$ below the price, or a call with $X$ above it. *Implied volatility* is the volatility that makes a standard pricing formula match the option's market price. *Volume* counts the contracts traded in a period. *Open interest* counts the contracts that exist at the end of a day. A trade that opens a position for both sides raises open interest, and a trade that closes a position for both sides lowers it.

**Why it appears here.** §4.3 divides put volume by call volume. The table in §4.3 depends on who buys, who sells, and whether the trade opens or closes a position. §4.4 and §4.5 use option prices.

**Deeper.** Hull, J. C., *Options, Futures, and Other Derivatives*, Pearson. [Implied Volatility](implied_volatility.html) covers implied volatility in full.

## A.13 Risk-neutral expectation and the variance risk premium {#a13}

**The idea.** Realised variance measures how much prices moved in a period. Before the period, option prices imply a value for it. That value has two parts. The first is a forecast of the variance. The second is an extra amount that buyers pay because high variance tends to arrive with losses elsewhere in their portfolios. The risk-neutral expectation is the value implied by prices, including that extra amount.

**Formally.** The annualised realised variance over $n$ days is $\frac{252}{n}\sum_{i=1}^{n} r_{t+i}^2$, and realised volatility is its square root. For a payoff $Y$ at a future date, the risk-neutral expectation $\mathbb{E}^{\mathbb{Q}}_t[Y]$ is today's price of the payoff divided by the price of one certain dollar at that date. The ordinary expectation $\mathbb{E}_t[Y]$ uses actual probabilities. The variance risk premium is

$$
\text{VRP}_t = \mathbb{E}^{\mathbb{Q}}_t[\text{realised variance}] - \mathbb{E}_t[\text{realised variance}] ,
$$

which rearranges to equation 4.3. For example, suppose the VIX is 20 and expected volatility is 16%, with no uncertainty about that forecast. In squared percentage points, the squared VIX is 400, expected variance is 256, and the premium is 144. The second expectation is not observable. An estimate of the premium therefore depends on the volatility forecast behind it.

**Why it appears here.** §4.4 uses the split to separate expected risk from the premium. §5.3 interprets the VIX residual as an approximate measure of the premium.

**Deeper.** [Implied Volatility](implied_volatility.html#5-price-of-variance), Sections 5 and 6, and the [Cboe VIX methodology](https://cdn.cboe.com/api/global/us_indices/governance/Volatility_Index_Methodology_Cboe_Volatility_Index.pdf){target="_blank"}.

## A.14 Skewness {#a14}

**The idea.** Skewness measures the asymmetry of a distribution. It is negative when large falls are more likely, or larger, than large rises. Index option prices imply a negative skewness, because puts that protect against crashes cost more than calls equally far from the current price.

**Formally.** For a return $Y$ with mean $\mu$ and standard deviation $\sigma$, skewness is $\mathbb{E}[(Y-\mu)^3]/\sigma^3$. A symmetric distribution has skewness zero. The SKEW index uses the risk-neutral expectation (A.13) of the 30-day log return and reports 100 minus 10 times the result. A SKEW of 121 corresponds to a skewness of −2.1, and a SKEW of 148 to −4.8. Division by $\sigma^3$ removes the level of volatility, so skewness describes shape only.

**Why it appears here.** §4.5 defines SKEW with this quantity. The scaling explains why SKEW can fall when the VIX rises.

**Deeper.** [Cboe's SKEW white paper](https://cdn.cboe.com/resources/indices/documents/SKEWwhitepaperjan2011.pdf){target="_blank"}, and [Implied Volatility](implied_volatility.html#a17), Appendix A.17.

## A.15 Futures, open interest and index arbitrage {#a15}

**The idea.** A futures contract is an agreement to exchange an asset at a fixed price on a future date. The two sides post collateral and pay no purchase price at the start. Each contract has one long side, which gains when the price rises, and one short side. Total long positions therefore equal total short positions, and a net long position in one group of traders requires a net short position in the others.

**Formally.** Open interest is the number of contracts outstanding, counted once per pair of long and short. Let $F_t$ be the futures price for delivery after a time $\tau$ in years, $R$ the annual financing rate and $d$ the annual dividend yield, both continuously compounded. Without arbitrage opportunities,

$$
F_t = S_t\,e^{(R-d)\tau} .
$$

The *basis* is the difference between the futures price and the spot price. If $F_t$ is above this value, a trader can borrow, buy the stocks and sell the futures. The profit does not depend on the direction of the market. The financing rate implied by $F_t$ then exceeds the rate at which the trader borrows.

**Why it appears here.** Equation 4.4 divides a net position by open interest. §4.6 explains why a leveraged fund's short futures position can be one side of this trade, and §6.7 uses the basis to check for it.

**Deeper.** [Futures Mechanics and Carry](futures_mechanics.html#a26), Appendix A.26. The CFTC describes its [Commitments of Traders reports](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm){target="_blank"}.

## A.16 Hedging pressure {#a16}

**The idea.** A producer who will sell a commodity later can sell futures now to fix the price. If producers want to sell more futures than other hedgers want to buy, speculators must take the long side. They require an expected profit for bearing the price risk. The imbalance among hedgers is called hedging pressure.

**Formally.** One common measure is hedgers' net short position divided by their total position:

$$
\frac{\text{short}^{\text{hedgers}}_t - \text{long}^{\text{hedgers}}_t}{\text{short}^{\text{hedgers}}_t + \text{long}^{\text{hedgers}}_t} .
$$

The theory predicts a positive relation between this measure and later futures returns, because speculators who are long earn the premium.

**Why it appears here.** The studies in §4.6 test this prediction. A speculator's profit may be payment for insurance, so it need not reflect better forecasts.

**Deeper.** [De Roon, Nijman & Veld (2000)](https://doi.org/10.1111/0022-1082.00253){target="_blank"}, and [Futures Mechanics and Carry](futures_mechanics.html#a33), Appendix A.33.

## A.17 Short selling, margin and limits of arbitrage {#a17}

**The idea.** A short seller borrows shares, sells them, and must buy them back later. The position gains when the price falls, and its possible loss has no upper limit. An investor who buys on margin borrows part of the purchase price from the broker. In both cases the broker requires a minimum of the investor's own money. When losses reduce that amount below the minimum, the broker demands more cash (a margin call) or closes the position. Limits of arbitrage are the reasons why informed investors do not remove every mispricing. Losses, borrowing costs and withdrawals by their own clients can force them to close a position before the price corrects.

**Formally.** Let $W$ be the value of shares bought partly with a loan $M$, and let $k$ be the required ratio of equity to position value. The broker issues a margin call when

$$
\frac{W - M}{W} < k \quad\Longleftrightarrow\quad W < \frac{M}{1-k} .
$$

An investor who buys 100 of stock with a loan of 50 and faces $k = 25\%$ receives a call when the value falls below 66.7. The sales that follow can lower the price further and cause calls for other investors.

**Why it appears here.** Limited arbitrage is one of the two conditions in §2.1. Margin calls cause forced selling in §2.4. Short sellers' purchases to close positions are the only forced buying that §2.4 identifies.

**Deeper.** [Shleifer & Vishny (1997)](https://doi.org/10.1111/j.1540-6261.1997.tb03807.x){target="_blank"}. Harris, L. (2003), *Trading and Exchanges*, Oxford University Press, Chapter 17, covers arbitrageurs.

## A.18 Liquidity supply and price impact {#a18}

**The idea.** An investor who wants to trade at once needs someone willing to take the other side. That counterparty supplies liquidity. It accepts a position it did not seek and may lose if the price keeps moving. It therefore buys below, or sells above, the price it expects later. The initial price change is price impact. The later return towards the expected price is the supplier's compensation.

**Formally.** A linear model sets the change in log price equal to $\lambda$ times net demand, as in §2.1. If the demand contains no information about value and later disappears, the whole impact $\lambda D_t$ reverses. If the demand reflects information, value itself changes and that part does not reverse. A *short-term reversal strategy* buys recent losers and sells recent winners. Its return estimates the reversing part.

**Why it appears here.** $\lambda$ in §2.1 is this coefficient. §2.4 uses the supplier's compensation to explain returns after extreme fear. The net exchanges of §4.7 give a direct measurement of price impact and reversal.

**Deeper.** Harris (2003), Chapters 13 and 19, for dealers and liquidity. [Nagel (2012)](https://www.nber.org/papers/w17653){target="_blank"} for reversal returns and the VIX.

## A.19 The cross-section, anomalies and the equity premium {#a19}

**The idea.** Two forecasting questions are separate. The time-series question asks when the whole market will earn more than bills. Its average reward is the equity premium. The cross-sectional question asks which stocks will earn more than others in the same period. A variable can answer one and not the other.

**Formally.** The equity premium at time $t$ is $\mathbb{E}_t[r_{t,h} - r^f_{t,h}]$ for the market, where $r^f_{t,h}$ is the bill return over the same $h$ days. A cross-sectional test sorts stocks by a characteristic. It buys the group with the higher expected return (the long leg) and sells short the group with the lower one (the short leg). The strategy return is the long leg's return minus the short leg's return. An *anomaly* is a characteristic whose long–short return a standard risk model does not explain. If sentiment raises the prices of some stocks too far, and short selling is difficult, most of the profit comes from the short leg.

**Why it appears here.** The evidence in §4.9 for the Baker–Wurgler index is cross-sectional, and the tests in §5 are time-series tests. §7.1 recommends different uses for the two.

**Deeper.** [Baker & Wurgler (2006)](https://www.nber.org/papers/w10449){target="_blank"}. Cochrane, J. H., *Asset Pricing*, Princeton University Press, covers return prediction and cross-sectional tests.

## A.20 The closed-end fund discount {#a20}

**The idea.** A closed-end fund issues a fixed number of shares, which then trade on an exchange. Investors cannot redeem them with the fund, so the share price can differ from the value of the fund's holdings. The holdings have observable prices, so the gap measures what investors pay for the fund relative to its contents. Some researchers read a large discount as low sentiment among the individual investors who hold most of these funds.

**Formally.** With net asset value per share $\text{NAV}_t$ and share price $P_t$, the discount is $(\text{NAV}_t - P_t)/\text{NAV}_t$. Fees, taxes and illiquid holdings can also produce a discount, so its level is not a pure measure of sentiment.

**Why it appears here.** The discount is one component of the Baker–Wurgler index in §4.9.

**Deeper.** [Baker & Wurgler (2007)](https://www.nber.org/papers/w13189){target="_blank"} describe each component of their index.

---

These documents were generated in whole or in part with the help of a large language model.
Dedicated to the public domain under the [CC0 1.0 Universal Public Domain Dedication](https://creativecommons.org/publicdomain/zero/1.0/).

[Index](index.html) · [Source](https://github.com/rmahfoud/quant-research)
