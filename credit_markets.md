---
pagetitle: "Credit Markets"
description: "US credit markets: participants, spreads, lending standards, the credit cycle, and evidence on growth, recessions and equities."
keywords: ["credit markets", "credit spreads", "excess bond premium", "credit cycle", "private credit", "corporate bonds"]
author: "Robert Mahfoud"
lang: en
---

# Credit Markets
### Who lends to whom, how to read spreads and credit conditions, and how the credit cycle relates to the economy and equities

---

```{=html}
<aside class="abstract">
```

# Abstract {#abstract}

```{=latex}
\begin{chapterabstract}
```

US credit markets depend on the condition of lenders as well as borrowers, so a credit spread is a composite price of default risk, risk appetite, liquidity and funding. A spread alone cannot show which of these changed. In June 2026 one long-run measure of corporate spreads sat near the fifth percentile of its history and another near the thirty-first.

The market is large and concentrated by type of claim. The federal government, mortgage borrowers, corporations and banks account for most of it. High-yield bonds, leveraged loans and direct lending together total about four to five trillion dollars. Since 2007 funds and exchange-traded funds have increased their corporate bond holdings more than fivefold, while dealer inventories have fallen. Holders' liabilities and rules therefore shape behavior under stress.

A bond's return over Treasuries equals carry, minus the effect of spread changes, minus default losses. In an illustrative investment-grade position, about 11 basis points of widening erases a year of net carry. A doubling of spreads costs as many years of carry as the bond's spread duration.

Credit carries information about growth, and the information depends on the target. In data from 1982 to 2025, a one-standard-deviation rise in the excess bond premium is associated with about 0.9 percentage points lower payroll growth over the next year. For classifying recession windows, the term spread did better, with four recession starts behind that comparison. Rapid credit and asset-price growth raises long-run crisis risk, without giving timing. Sharp widening produced five false alarms in nine episodes since 1973.

Equities and spreads move together, with a monthly correlation near minus 0.42, and equity returns led spread changes more than the reverse. Spread levels gave no reliable forecast of next-year equity returns, while the widest spreads came with higher equity volatility. Practitioners should use credit first for scenarios and risk, use release-dated data, and count independent episodes rather than months.

```{=latex}
\end{chapterabstract}
```

```{=html}
</aside>
```

## How to read this

**What this chapter covers.** This chapter describes US credit markets as a system of borrowers, lenders, intermediaries and rules. [Bonds and Bond Markets](bond_markets.html) defines the instruments: a bond's cash flows, duration, the family of spread measures, and default mechanics. This chapter assumes those definitions and adds what happens at market level: who holds the debt, what constrains the holders, how to measure credit conditions, and how the credit cycle relates to growth, defaults and equity prices.

**Order of reading.** Part I (§1–§6) describes the structure of the market. Part II (§7–§8) defines the measurements. Part III (§9–§12) covers the dynamics and contains the empirical work. Part IV (§13–§14) turns the material into a monitoring procedure and an implementation plan. Two closing sections collect the sources: §15 describes the literature, which the reader can skip, and §16 lists the references. A reader who wants only the dynamics can read §1.3, §7.2, §8.1 and then Part III. Appendix A defines concepts the main text uses without deriving them.

**Data.** The worked numbers use public series from the Federal Reserve, FRED and the Kenneth French data library. Most are pinned to June 2026, and the dated reading in §8.8 uses October 2026 values. Size figures are dated where they appear, and they change every quarter. The generators are [`figures/cm_*.py`](https://github.com/rmahfoud/quant-research/tree/master/figures){target="_blank"}, and [`figures/cm_common.py`](https://github.com/rmahfoud/quant-research/blob/master/figures/cm_common.py){target="_blank"} prints every number quoted from them.

**Epistemic tags.** A tag appears where it changes what the reader should do.

- **[Fact]** Replicated across independent datasets or implementations, with broad agreement.
- **[Contested]** Documented, with live disagreement about magnitude, robustness or cause.
- **[Hypothesis]** A proposed mechanism without a decisive test.
- **[Practice]** A practitioner convention. The evidence may be private or absent.

**Notation.** Spreads and yields are annualized. Unless stated otherwise, a spread is an option-adjusted spread over a Treasury curve.

| Symbol | Meaning |
|---|---|
| $s$ | Credit spread, in basis points (bps) or percentage points |
| $D_s$ | Spread duration: percentage price change per unit change in the spread |
| $L$ | Expected annual credit loss, equal to $p \times \mathrm{LGD}$ |
| $p$ | Annual default probability |
| $\mathrm{LGD}$ | Loss given default, equal to one minus the recovery rate |
| $R^{ex}$ | Bond return in excess of a Treasury position with equal duration |
| $V$, $F$ | Firm asset value and face value of debt in the Merton model |
| $E$, $B$ | Market values of equity and debt in the Merton model |
| $\sigma_V$ | Volatility of firm asset value |
| $T$ | Debt maturity, in years |
| $\tau$ | Holding period, in years |
| $r$ | Risk-free rate |
| $h$ | The hedge ratio: percentage change in debt value per percentage change in equity value |

**Chapter objectives.** After reading this chapter, a practitioner can:

1. map who borrows, who lends and which intermediary stands between them, with approximate sizes;
2. state which constraint each large holder faces and how that constraint changes its trading under stress;
3. decompose a credit spread and calculate the spread widening that erases a year of carry;
4. assemble a credit monitor from price, standards, quantity, quality, outcome and funding measures, including each measure's publication lag;
5. explain what the evidence supports about credit as a predictor of growth, recessions and equity returns, and what it does not support;
6. use credit data in a study without look-ahead bias.

## Table of contents

- [Abstract](#abstract)
- [How to read this](#how-to-read-this)
- [Part I: Structure](#part-i-structure)
  - [1. The credit market as a system](#1-system)
  - [2. Instruments and segments](#2-instruments)
  - [3. Primary and secondary market structure](#3-structure)
  - [4. Participants and their constraints](#4-participants)
  - [5. Government debt and corporate debt](#5-government-corporate)
  - [6. International credit and the dollar](#6-international)
- [Part II: Measurement](#part-ii-measurement)
  - [7. What a spread measures](#7-spreads)
  - [8. The credit dashboard](#8-dashboard)
- [Part III: Dynamics](#part-iii-dynamics)
  - [9. The credit cycle](#9-credit-cycle)
  - [10. Credit and the business cycle](#10-business-cycle)
  - [11. Credit and equities](#11-equities)
  - [12. Credit events since 1970](#12-episodes)
- [Part IV: Use](#part-iv-use)
  - [13. Reading the market and building a study](#13-use)
  - [14. Synthesis](#14-synthesis)
- [15. Literature](#literature)
- [16. References](#15-references)
- [Appendix A: Concepts and prerequisites](#appendix-a)
- [Subject index](#subject-index)

---

# Part I: Structure {#part-i-structure}

## 1. The credit market as a system {#1-system}

### 1.1 Definition

A **credit market** is the set of contracts in which one party provides money now in exchange for a promise of fixed or formula-based payments later. The lender's upside is capped at the promised payments. The lender's downside extends to the full amount lent. An equity holder's gains have no contractual limit, and the loss is limited to the amount invested. This payoff difference explains most of the behavior in the rest of this chapter.

The market has four kinds of participant. **Borrowers** issue claims: governments, firms and households. **End lenders** hold claims with the savings they manage: households, pension funds, insurers and foreign investors. **Intermediaries** stand between them and transform risk, maturity or liquidity: banks, dealers, funds and securitization vehicles. **Rule makers** set the constraints: central banks, prudential regulators, securities regulators, rating agencies and index providers. Rating agencies and index providers are private firms. They appear in this group because regulation and investment mandates refer to their outputs.

Every debt is an asset of some other party. Total debt therefore does not measure wealth lost or gained. It measures the size of promises between sectors. A debt becomes an economic problem when the borrower's cash flow or asset value can no longer support the promise, or when the lender's own funding depends on the promise being kept.

### 1.2 Size of the US market

Figure 1 places the main borrowers on one scale. Federal debt held by the public equals about 97% of GDP. Nonfinancial corporate debt equals about 48%, household mortgages about 43%, and consumer credit about 16%. Federal debt rose from about 31% of GDP in 1980 on the total-debt measure to about 121% in 2026. Nonfinancial corporate debt has stayed between 39% and 62% of GDP since 1990 (the high was in Q2 2020, when output fell). Corporate debt rose by about 18 percentage points of GDP from 1980 to 2026 and federal debt by about 90, so the federal sector accounts for most of the rise in these two debt measures.

```{=html}
<style>
/* Figures for this document. Prefix "mdd-", shared with the other notes. */
.mdd-fig {
  display: block; width: 100%; height: auto; box-sizing: border-box;
  max-width: 660px; margin: 1.6rem auto;
}
</style>
<img class="mdd-fig" src="quant-research/figures/cm_debt_stocks.svg"
     alt="US federal, corporate, mortgage and consumer debt as a percent of GDP since 1952">
```

```{=latex}
\begin{center}
\includegraphics[width=0.92\linewidth]{quant-research/figures/cm_debt_stocks.pdf}
\end{center}
```

*Figure 1. US debt by borrower as a percent of GDP. Source: Federal Reserve Financial Accounts through FRED, Bureau of Economic Analysis. Generator: [`figures/cm_debt_stocks.py`](https://github.com/rmahfoud/quant-research/blob/master/figures/cm_debt_stocks.py){target="_blank"}.*

Table 1 gives approximate sizes. The two kinds of figure overlap and do not sum: a borrower total includes both securities and loans, and an instrument total can include foreign issuers. Estimates for private markets vary with the definition.

*Table 1. Approximate size of US credit claims.*

| Claim | Approximate size, USD trillion | Date and source |
|---|---:|---|
| All US debt securities and loans, all sectors | 118.9 | Q2 2026, Financial Accounts |
| Total federal debt | 39.5 | Q2 2026, Treasury via FRED |
| Federal debt held by the public | 31.7 | Q2 2026, Treasury via FRED |
| Marketable Treasury securities | 31.1 | Q2 2026, SIFMA |
| Nonfinancial corporate debt (securities and loans) | 15.7 | Q2 2026, Financial Accounts |
| Household mortgages | 14.0 | Q2 2026, Financial Accounts |
| Commercial bank loans and leases | 13.9 | June 2026, H.8 |
| Corporate bonds | 12.1 | Q2 2026, SIFMA |
| Consumer credit | 5.2 | Q2 2026, Financial Accounts |
| Municipal bonds | 4.5 | Q2 2026, SIFMA |
| Commercial and industrial bank loans | 2.9 | June 2026, H.8 |
| Federal agency debt | 2.2 | Q2 2026, SIFMA |
| High-yield bonds | about 1.5–2 | Market estimates, 2026 |
| Broadly syndicated leveraged loans | about 1.5 | Market estimates, 2026 |
| Commercial paper | 1.4 | Q2 2026, SIFMA |
| US direct lending | above 1.3 | New York and Dallas Fed, 2026 |

For comparison, US GDP was about 32.6 trillion dollars in Q2 2026. Four groups account for most of the market: the federal government, mortgage borrowers, investment-grade corporations and banks' loan books. The segments that receive the most attention in a downturn are much smaller. High-yield bonds, leveraged loans and direct lending together total about 4 to 5 trillion dollars, or about 30% of nonfinancial corporate debt on this rough comparison. The comparison is approximate because some borrowers and vehicles fall outside the nonfinancial corporate sector.

### 1.3 Three ideas that organize the chapter

Three ideas generate most of the results that follow.

**Idea 1: a lender holds a risk-free claim and has sold a put.** In the Merton model, a firm's debt is a risk-free bond minus a put option on the firm's assets. The put's strike equals the debt's face value. This relation implies a capped, concave payoff. It also implies that spreads depend on leverage and asset volatility, and that debt and equity are claims on the same assets. §11 uses this idea to link credit to equities.

**Idea 2: the spread pays for more than expected default.** A spread contains expected loss, a premium for bearing default risk at bad times, a premium for illiquidity, and tax effects. A bond's return over a Treasury equals carry, minus the effect of spread changes, minus realized losses (§7.2). Two consequences follow. Wide spreads can reflect fear rather than high expected default. Most of the variation in short-horizon credit returns comes from spread changes, and default losses arrive later.

**Idea 3: credit supply depends on the condition of lenders.** Lending requires intermediary capital, funding and willingness to bear risk. These change over time and they move with collateral values. Borrowers' conditions therefore do not fully determine the price and availability of credit. The same borrower can face different terms in 2006 and in 2009. This idea generates the credit cycle (§9) and the predictive content of spreads and lending standards (§10).

```mermaid
flowchart LR
    S["End lenders<br/>households, pensions,<br/>insurers, foreign investors"] --> F["Funds and<br/>securitization vehicles"]
    S --> B["Banks"]
    S --> M["Public securities"]
    F --> M
    F --> P["Private loans"]
    B --> L["Bank loans"]
    D["Dealers<br/>make markets in securities"] --- M
    M --> R["Borrowers<br/>government, firms, households"]
    L --> R
    P --> R
    G["Rule makers<br/>Fed, regulators, ratings, indexes"] -.-> B
    G -.-> F
    G -.-> D
```

*Figure 2. Flow of funds through the credit system. Solid arrows show money moving to borrowers. Dotted arrows show constraints.*

> ### §1 Key takeaways
>
> 1. **A credit claim has a capped upside and a large downside.** This asymmetry distinguishes it from equity.
> 2. **The federal government is the largest single borrower.** Its debt held by the public equals about 97% of GDP and about twice the debt of nonfinancial corporations.
> 3. **High-yield bonds, leveraged loans and direct lending total about 4 to 5 trillion dollars.** These riskier corporate segments are a minority of total corporate debt.
> 4. **Spreads contain risk premia and liquidity premia as well as expected default.** A wide spread therefore does not by itself identify high expected default.
> 5. **Credit supply varies with lender capital, funding and collateral values.** Borrower fundamentals alone do not determine credit conditions.

## 2. Instruments and segments {#2-instruments}

Table 2 describes each segment with the same fields. [Bonds and Bond Markets](bond_markets.html) defines the bond contracts in detail. This section compares them by the features that matter for market behavior.

```{=latex}
\newpage
```

*Table 2. Credit segments compared on borrower, security, holders, liquidity and stress behavior.*

| Segment | Borrower | Rate and security | Main holders | Liquidity | Stress behavior |
|---|---|---|---|---|---|
| Treasuries | Federal government | Fixed or floating, no collateral | Foreign, Fed, funds, households | Highest in the market | Usually rally. Sold in 2020 when many holders needed cash |
| Agency MBS | Mortgage pools, guaranteed | Fixed, mortgage collateral | Fed, banks, foreign, funds | High in to-be-announced form | Spread widens with rate volatility |
| Municipal bonds | State and local governments | Mostly fixed, tax-advantaged | Households, funds, insurers | Low per bond | Fund outflows can move prices sharply |
| Investment-grade corporates | Rated BBB− and above | Fixed, mostly unsecured | Insurers, pensions, foreign, funds | Moderate in large recent issues | Duration loss plus spread widening |
| High-yield corporates | Rated BB+ and below | Fixed, callable, mixed security | Funds, ETFs, insurers | Lower than investment grade | Moves with equities |
| Leveraged loans | Rated BB and below, usually | Floating, senior secured | CLOs, loan funds, banks | Lower, with long settlement | Mark-to-market losses, fund outflows |
| CLO tranches | Loan pool in a special vehicle | Floating, tranched | Banks, insurers, CLO equity funds | Lower for junior tranches | Reinvestment tests divert cash from junior tranches |
| Direct loans | Mostly mid-sized sponsor-backed firms | Floating, senior secured | BDCs, insurers, pensions, closed funds | No regular market | Few visible prices, payment-in-kind, amendments |
| Bank C&I loans | Firms of all sizes | Mostly floating, often secured | Banks | Held on balance sheet | Credit line draws, then tighter standards |
| Commercial paper | Large firms and financials | Discount, short maturity | Money funds | Short maturity, limited secondary trading | Maturities shorten, rollovers can fail |
| Credit default swaps | Reference firm or index | Fixed premium, contingent payment | Dealers, hedge funds, asset managers | Index contracts high, single names lower | Index widens quickly, can trade away from bonds |
| Consumer credit, auto and card ABS | Households | Mixed, tranched | Banks, finance firms, funds | Moderate to low | Losses follow unemployment |
| Commercial mortgages, CMBS | Property owners | Mixed, property collateral | Banks, insurers, funds | Low | Losses concentrate in maturing loans at refinancing |

Three distinctions recur.

**Fixed against floating.** A fixed-rate borrower bears little immediate cost when the Fed raises rates, because its coupon stays fixed until refinancing. A floating-rate borrower's interest expense rises within months. So rate increases reach loan and private-credit borrowers sooner than bond borrowers. In the 2022–2023 tightening, this difference delayed the effect on firms that had issued long-term fixed-rate bonds at low rates in 2020–2021.

**Mark-to-market against held at cost.** A publicly traded bond has a visible price each day. A bank loan held for investment and a direct loan are usually carried with periodic or model-based valuation. Reported volatility is therefore lower in private credit. This difference does not show that the underlying risk is lower. It means the reported return series understates the variation in value (§4.6).

**Run risk.** A vehicle's stability depends on its liabilities. A CLO has term funding with no redemption right, so it cannot suffer a run from its debt holders. An open-end bond fund promises daily redemption of illiquid assets, so it can suffer large outflows. A bank has insured and uninsured deposits, and uninsured deposits can leave quickly. Repo and commercial paper must roll over at short intervals.

> ### §2 Key takeaways
>
> 1. **Fixed-rate debt delays the effect of a rate rise until refinancing.** Floating-rate loans transmit it within months.
> 2. **Infrequent valuation lowers reported volatility.** It does not lower the economic risk of a private loan.
> 3. **A vehicle's liabilities determine its stress behavior.** CLOs have term funding, open-end funds have daily redemptions, and repo and commercial paper have rollover risk.

## 3. Primary and secondary market structure {#3-structure}

### 3.1 How credit is created

**Bonds.** An investment-grade issuer usually sells a registered or SEC Rule 144A bond through underwriters within hours. The deal is marketed through a bookbuilding process: the underwriter announces price talk, collects orders, tightens the price if demand allows, and allocates the bonds. The difference between the new bond's spread and the spread of comparable existing bonds is the **new-issue concession**. High-yield deals take longer and involve a marketing period and more documentation. **[Practice]** Issuers concentrate issuance after earnings blackout periods and before holidays.

**Syndicated loans.** An arranging bank commits to a loan, then sells parts to other banks and institutional investors. The banks usually keep the revolving credit line and the term loan A. Institutional investors, mainly CLOs and loan funds, buy term loan B. Investor demand can change the pricing of the loan independent of the borrower: periods of strong institutional inflows lowered loan spreads ([Ivashina & Sun, 2011](https://doi.org/10.1016/j.jfineco.2010.10.009){target="_blank"}). Most institutional loans are now covenant-lite, meaning they have no regular maintenance tests of leverage or coverage. **[Practice]**

**Direct lending.** A private fund negotiates directly with a borrower, often a firm owned by a private-equity sponsor. The lender holds the loan to maturity or sells it in a thin secondary market. A borrower pays a higher spread for speed, certainty of terms, and flexibility. In a sample of middle-market firms, nonbanks provide 32% of lending, and firms with negative EBITDA and higher leverage are more likely to borrow from nonbanks ([Chernenko, Erel & Prilmeier, 2022](https://www.nber.org/papers/w26458){target="_blank"}). This pattern is consistent with bank regulation pushing riskier loans outside the banking system.

**Banks.** A bank originates a loan and usually holds it. It funds the loan with deposits and wholesale funding and must hold capital against it. Monetary tightening reduces lending most at small banks with less-liquid balance sheets ([Kashyap & Stein, 2000](https://doi.org/10.1257/aer.90.3.407){target="_blank"}). This result is evidence that bank lending depends partly on bank funding conditions.

**Securitization.** A vehicle buys loans and funds them by selling tranches with different priority. Tranching produces senior securities with low expected default from pools of riskier loans. Their risk, however, is concentrated in systematic states of the economy, because pooling and tranching amplify errors in estimating default correlation. CLO-securitized loans show little evidence of worse performance than comparable loans, in contrast to the adverse-selection evidence often cited for subprime mortgages ([Benmelech, Dlugosz & Ivashina, 2012](https://doi.org/10.1016/j.jfineco.2012.05.006){target="_blank"}).

### 3.2 How credit trades

Corporate bonds trade over the counter. A buyer asks one or more dealers for a price, and most transactions are bilateral. A US issuer may have dozens of bonds, each with its own coupon and maturity. Most trade rarely. Equities concentrate trading in one share class on electronic order books. This structure has four consequences.

**Post-trade transparency came first.** The TRACE system, run by FINRA (and by its predecessor NASD before 2007), publishes corporate bond trades. Its introduction lowered transaction costs. **[Fact]** Pre-trade quotes remain less complete than in equities, and large block trades can be reported with capped sizes.

**Electronic trading grew through request-for-quote protocols.** Investors can ask many dealers at once and increasingly trade through all-to-all systems. **Portfolio trades**, which transact a basket at one price, and bond ETFs add ways to transfer index-like risk.

**Dealers hold less inventory relative to the market.** Primary-dealer and broker-dealer holdings of corporate bonds fell after 2008 while the market grew. Financial Accounts data put broker-dealer holdings of corporate and foreign bonds at about 337 billion dollars in late 2007 and 79 billion in Q2 2026. The series changes with classification, so the direction is more reliable than the ratio. Post-crisis capital and leverage rules and the Volcker Rule raised the cost of inventory. Dealers subject to the Volcker Rule provided less liquidity after bond downgrades ([Bao, O'Hara & Zhou, 2018](https://doi.org/10.1016/j.jfineco.2018.06.001){target="_blank"}). The cost of immediacy, measured from forced sales around index exclusions, rose after the crisis ([Dick-Nielsen & Rossi, 2019](https://doi.org/10.1093/rfs/hhy080){target="_blank"}). **[Contested]** Whether this reduction harmed average market quality is less clear, because everyday transaction costs did not rise much. Evidence of lower dealer capacity is stronger in stress periods.

**The same bond can trade at several prices.** Search frictions produce price dispersion: an investor who cannot easily find another counterparty pays more. A dealer now more often finds the other side before it trades, rather than holding the bond in inventory.

**Implications for a practitioner.** A reported corporate bond price may be stale, a dealer's estimate, or a matrix price. Bond index and fund returns can therefore lag equity returns by days to weeks because of pricing, independent of investor views. Treat any short-horizon lead of equities over credit, or the reverse, with this in mind. A fund's net asset value can differ from the price at which it could sell its holdings. ETF discounts during March 2020 showed that difference directly ([Haddad, Moreira & Muir, 2021](https://doi.org/10.1093/rfs/hhaa145){target="_blank"}).

### 3.3 Ratings, indexes and thresholds

**Credit ratings.** Moody's, S&P and Fitch dominate the rating of large issuers. They express relative credit risk on ordinal scales. The issuer usually pays for the rating. More competition among rating agencies goes with higher ratings and less informative ratings ([Becker & Milbourn, 2011](https://doi.org/10.1016/j.jfineco.2011.03.012){target="_blank"}). Agencies rate through the cycle, so ratings change more slowly than spreads.

**Thresholds create behavior.** The boundary between BBB− (Baa3) and BB+ (Ba1) separates investment grade from high yield. Crossing it changes which mandates can hold a bond, how much capital an insurer holds against it, and which index includes it. A downgraded bond is called a **fallen angel**, and a bond that crosses upward is a **rising star**. Capital-constrained insurers sell downgraded bonds, which depresses their prices temporarily. Insurers also buy higher-yielding bonds within a capital-charge rating bucket, a behavior known as reaching for yield.

**Indexes.** Bloomberg and ICE indexes define the benchmarks that active and passive funds track. Index weight rises with debt outstanding, so a bond index gives the largest weight to the largest borrowers. Index rules also generate predictable monthly rebalancing flows and rules for exclusion, which is one reason bonds can be displaced by non-fundamental selling.

> ### §3 Key takeaways
>
> 1. **Most corporate bonds trade bilaterally and rarely.** Reported prices can be stale, so measured lead-lag effects can reflect pricing delays.
> 2. **Dealers now hold less inventory and more often act as agents.** Evidence for reduced liquidity is stronger in stress periods than in normal periods.
> 3. **The BBB−/BB+ boundary changes the set of eligible holders.** Forced sales around downgrades temporarily depress prices.
> 4. **Institutional demand can lower loan spreads regardless of the borrower's condition.** Issuance and pricing therefore contain information about lender appetite.

## 4. Participants and their constraints {#4-participants}

A participant's behavior under stress depends on its liabilities, its regulatory constraint and its mandate. Its opinion of value is often secondary. Table 3 summarizes these features, and the subsections add evidence.

```{=latex}
\newpage
```

*Table 3. Funding, constraint and stress behavior by participant.*

| Participant | Liability or funding | Main constraint | Typical action under stress |
|---|---|---|---|
| Commercial banks | Deposits, wholesale funding | Capital, liquidity rules, stress tests | Tighten standards, reduce new lending |
| Dealers | Repo, parent's balance sheet | Leverage ratio, risk limits, capital | Widen quotes, reduce inventory |
| Life insurers | Long-dated policies | Risk-based capital, ratings | Hold, sell downgraded bonds, often buy after a sell-off |
| Pension funds | Long-dated benefits | Funding ratio, liability matching | Rebalance to policy weights, sometimes buy |
| Mutual funds | Daily redemption | Liquidity and mandate | Sell the most liquid assets, then riskier ones |
| ETFs | Exchange-traded shares, authorized participants | Index tracking | Trade at discounts, redeem in kind |
| CLOs | Term tranches | Rating and overcollateralization tests | Divert cash, limit purchases of low-rated loans |
| BDCs and private funds | Equity, committed capital, bank lines | Leverage limits, redemption gates | Amend loans, accept payment-in-kind |
| Hedge funds | Prime brokerage, repo | Margin | Reduce positions when margin rises |
| Foreign investors | Home-currency liabilities | Hedging costs, reserves policy | Reduce holdings when hedging costs or dollar needs rise |
| Federal Reserve | Reserves and currency | Mandate, legal authority | Lend, buy, set up facilities |

### 4.1 Banks

Banks make loans and provide credit lines. Large banks also own the largest dealers. Bank lending remains central for small firms, households and commercial property. The Federal Reserve's Senior Loan Officer Opinion Survey records standards at these lenders (§8.3).

Bank credit lines are also the first source of cash for many firms in a crisis. Firms drew heavily on existing credit lines in late 2008. New loans to large borrowers fell 47% from the prior quarter in Q4 2008 and 79% from the peak of the boom ([Ivashina & Scharfstein, 2010](https://doi.org/10.1016/j.jfineco.2009.12.001){target="_blank"}). The same pattern recurred in March 2020 when firms drew lines to raise cash. So a bank's total loan balance can rise at the start of a crisis while new lending falls.

Banks fund long assets with short liabilities. They can suffer losses from a rise in rates as well as from defaults. In 2023, banks with large unrealized losses on low-coupon securities and many uninsured deposits became vulnerable to runs ([Jiang, Matvos, Piskorski & Seru, 2023](https://www.nber.org/papers/w31048){target="_blank"}). This episode combined interest-rate risk and funding risk with little credit loss.

### 4.2 Dealers and primary dealers

The largest US dealers belong to the bank holding companies JPMorgan Chase, Goldman Sachs, Morgan Stanley, Bank of America, Citigroup and Wells Fargo. Large foreign banks and some nonbank firms also deal in corporate bonds. Primary dealers, designated by the New York Fed, are the Fed's counterparties in open-market operations and are expected to bid in Treasury auctions. Limits on dealer balance sheets connect regulation to stress-period liquidity. Stressed dealers can reduce market making at the time customers need it.

### 4.3 Insurers and pension funds

Life insurers hold about 3.9 trillion dollars of corporate and foreign bonds, among the largest holdings of any US sector. Their liabilities are long-dated, so they rarely need to sell in response to market prices. Regulators set capital by rating, which makes insurers sensitive to downgrades and encourages the reach for yield within a rating bucket. The past decade added a new channel: private-equity-affiliated insurance groups, including firms associated with Apollo, Brookfield and KKR, fund private and structured credit with annuity liabilities. **[Contested]** Supporters point to stable long-term funding that does not depend on daily redemptions. Critics point to complex offshore reinsurance and reliance on private-letter ratings, and the structure has not gone through a severe default cycle at its present size.

Defined-benefit pension funds hold long corporate bonds to match liabilities. Their purchases can be countercyclical if funds rebalance to fixed policy weights after equity declines. A pension fund with a funding shortfall may instead reduce risk, so this benefit depends on the plan's condition.

### 4.4 Mutual funds and ETFs

Corporate bond mutual funds offer daily liquidity against illiquid assets. Investors withdrawing early avoid the cost imposed when the fund later sells, which gives them a reason to run. The flow-performance relation is concave: outflows respond more to bad performance than inflows respond to good performance ([Goldstein, Jiang & Ng, 2017](https://doi.org/10.1016/j.jfineco.2017.09.002){target="_blank"}). Corporate bond funds had heavy outflows and fire-sale effects in March 2020.

Funds that need cash sell their most liquid assets first. In March 2020 funds sold liquid bonds, including Treasuries ([Ma, Xiao & Zeng, 2022](https://doi.org/10.1093/rfs/hhac007){target="_blank"}). Corporate ETFs held about 1.5 trillion dollars of corporate and foreign bonds in Q2 2026 compared with about 14 billion in 2007. Their shares trade on exchanges and can trade at a discount to reported net asset value, so an ETF price can reveal market stress earlier than the fund's underlying pricing.

### 4.5 CLOs and loan funds

A CLO buys a diversified pool of leveraged loans and funds it mainly with AAA to BB tranches and a thin equity tranche. Term funding removes the risk of a daily run. However, tests based on ratings and overcollateralization restrict the CLO when loans are downgraded: CCC-rated loans above a limit, usually 7.5% of the pool, count at market value in the overcollateralization test, and a failed test diverts cash from junior holders to senior tranches. **[Practice]** So a wave of downgrades can reduce CLO demand for low-rated loans and new issues, raising financing costs for borrowers at the lower end of the rating scale.

### 4.6 Private credit and business development companies

**Private credit** is credit originated or held by funds outside the banking system and public markets. Its largest strategy is **direct lending** to corporations. Apollo, Ares, Blackstone, Blue Owl, HPS (now part of BlackRock), Golub and Oaktree are among the large managers. Investors include pension funds, insurers and, through semi-liquid vehicles and business development companies (BDCs), individual investors. The Federal Reserve Banks of New York and Dallas describe the US direct lending market as above 1.3 trillion dollars, close to the sizes of the high-yield and broadly syndicated loan markets. The Financial Stability Board's estimate for the global market is 1.5 to 2 trillion dollars at the end of 2024. Broader definitions reach above 2.5 trillion. The differences come mainly from which strategies and which uncalled capital are counted.

Private credit has three features. Its funding is more stable than that of open-end funds, though semi-liquid vehicles allow limited redemptions. Reported marks are infrequent, so reported volatility and correlation understate economic risk. And banks remain exposed through loans to funds and to nonbank lenders.

The evidence on returns is mixed. Private debt funds have positive gross risk-adjusted returns, and fees absorb most of the excess return for fund investors ([Erel, Flanagan & Weisbach, 2024](https://www.nber.org/papers/w32278){target="_blank"}). Managers report a large illiquidity and origination premium, and they have a commercial interest in that view. **[Contested]** Whether private credit reduces systemic risk by holding loans in long-term funding, or adds risk by hiding losses and increasing leverage, depends on behavior in a severe downturn, which the market has not faced at its current size. The Federal Reserve's May 2026 Financial Stability Report characterized risks from redemption in semi-liquid vehicles as limited, while its survey of market contacts showed that private credit was among the most-cited risks: 50% of contacts in spring 2026, up from 22% in autumn 2025.

The September 2025 bankruptcies of First Brands and Tricolor illustrate the measurement problem. Reports of fraud and of off-balance-sheet or double-pledged receivables caused losses across private funds, public asset-backed securities, syndicated loans and bank warehouse lines. These failures did not establish a systemic deterioration in private credit by themselves, and no public default series can settle the question because default definitions differ among providers. Fitch and Proskauer, for example, reported rates from about 2.5% to about 6% for overlapping periods in 2026.

### 4.7 Hedge funds and relative-value capital

Hedge funds supply liquidity in several relative-value trades, including capital-structure arbitrage, the CDS-bond basis and the Treasury basis trade. They depend on margin financing. When margins rise or prime brokers reduce financing, hedge funds must cut positions, and mispricing can widen at the time capital is scarcest. Slowly moving capital also causes prices to overshoot and recover gradually.

### 4.8 Foreign investors

Foreign holdings of corporate bonds issued in the United States equal about 5.2 trillion dollars according to the Financial Accounts. Foreign holders also owned about 9.4 trillion dollars of federal debt in Q1 2026, about 30% of debt held by the public. Asian life insurers and European banks hold large dollar positions. Their demand depends on hedging costs (§6.3), so it can fall when dollar funding is expensive.

### 4.9 The Federal Reserve and regulators

The **Federal Reserve** sets the short-term rate, buys securities and lends in emergencies. It held about 4.8 trillion dollars of Treasury debt in Q2 2026. Under Section 13(3) of the Federal Reserve Act it can lend to nonbanks in unusual circumstances, with Treasury approval. Its 2008 and 2020 facilities supported commercial paper, money funds, asset-backed securities and corporate bonds. The 2020 corporate facilities lowered spreads largely through the announcement. Spreads narrowed by far more than the purchased volume would suggest, and actual purchases were small ([Gilchrist, Wei, Yue & Zakrajšek, 2024](https://doi.org/10.1016/j.jmoneco.2024.103573){target="_blank"}).

Other public actors include the **Treasury**, which issues debt and manages its maturity; the **OCC** and **FDIC**, which supervise banks and insure deposits; the **SEC** and **FINRA**, which regulate securities and dealers and operate TRACE; the **CFTC**, which regulates swaps with the SEC; and the **Financial Stability Oversight Council**. **ICE Clear Credit** and **FICC** clear index CDS and Treasury trades. **NAIC** sets insurers' capital rules at state level.

```{=latex}
\newpage
```

Table 4 lists selected holders of corporate and foreign bonds in Q2 2026 and late 2007.

*Table 4. Selected holders of corporate and foreign bonds. Source: Federal Reserve Financial Accounts through FRED. The category includes foreign issuers held by US investors and some securitized products. Household holdings are a residual and are revised often.*

| Holder of corporate and foreign bonds | Q2 2026, USD billion | Late 2007, USD billion |
|---|---:|---:|
| Foreign investors | 5,196 | 2,775 |
| Life insurers | 3,944 | 1,886 |
| Mutual funds | 2,672 | 748 |
| ETFs | 1,518 | 14 |
| Property and casualty insurers | 906 | 290 |
| Private pension funds | 897 | 362 |
| Commercial banks | 818 | 716 |
| State and local pension funds | 635 | 446 |
| Households (residual estimate) | 192 | 850 |
| Broker-dealers | 79 | 337 |

Table 4 shows the main change in the investor base since 2007. Funds and ETFs increased their holdings more than fivefold, from about 762 billion to 4.2 trillion dollars. Dealer inventory fell. Daily-redemption vehicles therefore hold a larger share of corporate bonds than before 2008, and intermediaries have less capacity to absorb their sales. This change helps explain the speed of the March 2020 sell-off.

> ### §4 Key takeaways
>
> 1. **Liabilities and rules drive behavior under stress.** Forced sellers can move prices independent of their views on value.
> 2. **Funds and ETFs now hold far more corporate bonds than dealers.** Holdings rose more than fivefold since 2007 while dealer inventory fell.
> 3. **Term funding removes run risk at a CLO.** Rating and overcollateralization tests can still cut demand for low-rated loans.
> 4. **Private credit has grown to about the size of high yield or leveraged loans.** Its marks are infrequent and its behavior in a severe default cycle is untested.
> 5. **Fed facilities can lower spreads through the announcement.** In 2020 spreads narrowed far more than purchased volume alone would explain.

## 5. Government debt and corporate debt {#5-government-corporate}

### 5.1 Treasury debt as benchmark and collateral

Treasury debt plays three roles in the credit market. It provides the benchmark rate against which credit is quoted. It provides the main collateral in the repo market. And it serves as the asset that investors, banks and foreign reserve managers hold for safety and liquidity. A corporate yield therefore equals a Treasury yield plus a spread, and each component has separate drivers. [Bonds and Bond Markets](bond_markets.html) decomposes the Treasury component into expected short rates and term premium.

Investors accept a lower yield on Treasuries for their safety and liquidity. This **convenience yield** averaged about 73 basis points per year over 1926–2008, and it falls when Treasury supply rises relative to GDP ([Krishnamurthy & Vissing-Jorgensen, 2012](https://doi.org/10.1086/666526){target="_blank"}). One implication affects spread interpretation. A spread to Treasuries contains the convenience premium on Treasuries as well as compensation for corporate risk. If Treasury convenience falls, as it did for some maturities after 2020, spreads to Treasuries can narrow without any improvement in corporate credit. Negative long-dated swap spreads since 2015 show a related effect: dealers' balance-sheet costs make holding Treasuries relative to swaps expensive, which is why Treasuries can yield more than the matched overnight swap rate.

The Treasury market can itself be a source of stress. In March 2020, investors sold Treasuries to raise cash, and dealer balance sheets could not absorb the flow. Long-term Treasury yields rose while equities fell. Levered hedge funds also hold cash Treasuries against short futures in the basis trade. This trade adds a channel through which margin calls can reach the Treasury market.

### 5.2 Effect of government borrowing on private credit

Government borrowing affects private credit through three channels.

**Crowding out.** Greater Treasury supply can raise yields and reduce private borrowing. Government debt and corporate debt are negatively related over a long US sample, most strongly for large, low-risk firms whose debt competes most closely with Treasuries ([Graham, Leary & Roberts, 2014](https://www.nber.org/papers/w20581){target="_blank"}).

**Gap-filling.** Corporations adjust maturity to the supply of government debt. Firms issue more long-term debt when the government issues less, which helps supply long-duration assets to investors with long-dated liabilities.

**Fiscal and monetary interactions.** Quantitative easing buys duration and creates reserves, which pushes investors into riskier assets. Quantitative tightening reverses this effect, although estimates of its size carry error. Fiscal transfers and deficits also support household and corporate income, which reduces default risk in the private sector. Large pandemic transfers in 2020–2021 helped lower corporate and household debt relative to income. A government deficit can therefore improve private credit quality in the short term while increasing total debt.

**Debt sustainability.** The debt-to-GDP ratio $d$ changes by approximately $(r-g)d$ minus the primary surplus, where $r$ is the average interest rate on the debt and $g$ is nominal GDP growth. The ratio is stable when the primary surplus equals $(r-g)d$. Debt is less costly when $r<g$. The market value of US debt is high relative to the present value of projected surpluses. Convenience or expected future surpluses would have to explain the gap ([Jiang, Lustig, Van Nieuwerburgh & Xiaolan, 2024](https://www.nber.org/papers/w26583){target="_blank"}). **[Contested]** Economists disagree on how close the limit is. Current US conditions, with a 10-year yield near 5% in October 2026 and debt above GDP, raise the importance of this calculation relative to the 2010s. For a government that borrows in its own currency, a fall in the real value of the debt through inflation, a rise in term premium or a weaker dollar is more likely than default.

### 5.3 Why firms borrow, and how much

Corporate debt has a tax advantage, because interest is usually deductible. It also imposes discipline on managers and allows owners to avoid selling equity. Its costs include financial distress and debt overhang, where existing debt discourages new investment. The Modigliani–Miller theorem provides the benchmark: without taxes and frictions, capital structure does not change firm value.

Aggregate corporate debt has varied with institutions, taxes and financial innovation. Leverage among unregulated US corporations more than tripled from 1945 to 1970 ([Graham, Leary & Roberts, 2015](https://doi.org/10.1016/j.jfineco.2014.08.005){target="_blank"}). Corporate debt relative to GDP has moved between 39% and 62% since 1990. In Q2 2026, this measure was about 48%, and corporate debt was only about 17% of the market value of corporate equity. The second ratio looks low because equity prices are high. Debt relative to market equity can rise quickly when equity prices fall. Book leverage and interest coverage (§8.5) therefore add information.

Corporate debt is highly concentrated by credit quality and sector. Aggregate ratios can improve while weaker borrowers deteriorate. The May 2026 Federal Reserve Financial Stability Report describes aggregate business and household debt to GDP at levels not seen since the early 2000s, and it notes debt-service difficulty among riskier firms, especially those relying on private credit. Both statements can hold at once. Monitors need the distribution across firms as well as the total.

### 5.4 Maturity and refinancing

A firm rarely repays corporate debt out of operating cash. It usually refinances. A rate shock therefore transmits to interest expense over the debt's maturity schedule. A **maturity wall** is a concentration of debt due in a short interval, typically from issuance in earlier low-rate periods. Refinancing risk matters when market access is impaired at the time debt falls due. Issuers usually address high-yield and loan maturities 12 to 24 months before the due date, because debt classified as current can impair auditors' going-concern opinions and borrower flexibility. **[Practice]**

Default costs are large because they occur in bad states. Spreads and cash holdings are positively related in the cross-section, because riskier firms hold more cash for precaution. So a simple leverage measure net of cash can mis-rank firms.

### 5.5 Households and real estate

Household mortgages are the largest private debt, about 14 trillion dollars. Most mortgages are long-term and fixed-rate and most are guaranteed through government agencies or held by banks. Borrowers who locked in low fixed rates before 2022 have less incentive to move or refinance, which has slowed housing turnover. **[Practice]** The guarantee moves default risk to the agencies and the taxpayer, so the agency MBS spread mostly prices prepayment risk.

Household credit also has predictive content. The US expansion of mortgage credit is tied to subsequent default. Across 30 countries, a rise in household debt relative to GDP predicts lower subsequent growth ([Mian, Sufi & Verner, 2017](https://doi.org/10.1093/qje/qjx017){target="_blank"}). Commercial real estate loans are concentrated at small and midsized banks. Falling office values after 2020 created refinancing losses, which are typically recognized only when a loan matures or is modified.

> ### §5 Key takeaways
>
> 1. **Treasuries are the benchmark, the main collateral and the safe asset.** A spread to Treasuries therefore contains the Treasury's convenience premium as well as corporate risk.
> 2. **Government borrowing affects private debt.** Evidence shows lower corporate debt and shifted corporate maturity when government supply rises.
> 3. **A sovereign that borrows in its own currency faces inflation, term-premium and currency channels before default.** These are the relevant US sovereign risks.
> 4. **Corporate debt relative to GDP has stayed between 39% and 62% since 1990.** Aggregate ratios can improve while weaker firms worsen.
> 5. **Interest-rate shocks reach firms mainly at refinancing or through floating-rate debt.** Lags are long for firms with long-dated fixed-rate bonds.

## 6. International credit and the dollar {#6-international}

### 6.1 Dollar debt outside the United States

The dollar is the main currency of cross-border credit. Non-US borrowers issue and borrow in dollars because investors want dollar assets and because many global trade and commodity contracts are priced in dollars. Investors overweight bonds in their own currency. The dollar is an exception: global investors hold dollar bonds of issuers outside their home countries. Large firms issue most of these foreign-currency bonds ([Maggiori, Neiman & Schreger, 2020](https://doi.org/10.1086/705688){target="_blank"}).

**Eurodollars** are dollar deposits and loans held outside US banking regulation. "Euro" here refers to location and has no connection with the euro currency. Eurodollar deposits, offshore dollar bonds and foreign-exchange swaps create dollar obligations outside the United States. Foreign banks and firms therefore need access to dollar funding, but they do not have direct access to the Federal Reserve's deposit base. This structure explains why a global scramble for dollars can occur when US borrowers themselves are not distressed.

### 6.2 The global financial cycle

Capital flows, asset prices and credit growth share a common global cycle that moves inversely with the VIX. US monetary policy is one driver of this cycle: Fed tightening reduces risk-taking, global leverage and cross-border credit. Global banks' risk capacity also varies with the dollar, because a stronger dollar worsens the balance sheets of foreign dollar borrowers. A stronger dollar goes with wider covered-interest-parity deviations and lower cross-border bank lending. **[Contested]** The strength of this cycle's independence from global fundamentals is debated, and some estimates give the common factor a smaller role than the original results.

### 6.3 Covered interest parity and hedging costs

Covered interest parity states that borrowing dollars directly should cost the same as borrowing another currency and swapping it to dollars at the forward exchange rate. An arbitrageur would otherwise exploit the difference. The **cross-currency basis** measures the violation. A negative basis means a foreign-currency holder pays above the dollar interest rate to obtain dollars through a swap.

CIP deviations have been persistent since 2008 and are largest at quarter-ends ([Du, Tepper & Verdelhan, 2018](https://www.nber.org/papers/w23170){target="_blank"}). Bank balance-sheet costs limit the arbitrage. Foreign demand for US bonds therefore depends on a hedged yield:

$$
\text{hedged yield} \approx y_{\mathrm{USD}} - (r_{\mathrm{USD}} - r_{\mathrm{foreign}}) + \text{cross-currency basis}
$$

The term $y_{\mathrm{USD}}$ is the US bond yield. The other terms are short-term rates and the basis, with the basis entering as a cost when negative. A Japanese insurer hedging a dollar bond gives up the short-rate differential. When US short rates rise far above Japanese rates, the hedged yield can fall below the yield on Japanese government bonds. The insurer then has a reason to reduce hedged dollar holdings, or to hold them unhedged and take currency risk. Fed policy can thereby affect foreign demand for US credit.

### 6.4 Reserve currency status and foreign demand

The United States runs persistent current-account deficits and issues safe assets to foreign holders. Its external position has moved from world banker to world venture capitalist ([Gourinchas & Rey, 2005](https://www.nber.org/papers/w11563){target="_blank"}): it issues low-yielding safe liabilities and holds higher-yielding risky foreign assets. This position has been called the "exorbitant privilege". Foreign investors' convenience yield on Treasuries also relates to the dollar's exchange rate. Treasury International Capital (TIC) data report foreign holdings monthly, but they attribute holdings to the custodian's country, so they misstate the beneficial owner's location. Foreign official holders have become a smaller share of the Treasury market since 2014, and price-sensitive private foreign holders and domestic funds have become larger. **[Practice]** A larger share of price-sensitive holders implies that Treasury supply may require higher yields, which also affects the base rate for all US credit.

### 6.5 Sovereign and emerging-market credit

A sovereign that borrows in foreign currency can default for lack of foreign exchange, even when its domestic economy is otherwise stable. **Original sin** refers to emerging-market governments' inability to borrow abroad in their own currency. Sovereign debt has no international bankruptcy court. Creditors negotiate through collective action clauses, restructurings and sometimes litigation. Sovereign default and banking crises have recurred over centuries. Sovereign CDS spreads load more on global risk factors than on local fundamentals ([Longstaff, Pan, Pedersen & Singleton, 2011](https://www.nber.org/papers/w13658){target="_blank"}). So holdings of many emerging-market sovereigns do not diversify as much as country counts would suggest. Euro-area sovereign debt is a middle case: each country borrows in a currency it does not individually control, so a loss of market confidence can feed on itself, as in 2010–2012.

### 6.6 Transmission to US credit

International conditions reach US credit through four channels. A stronger dollar reduces foreign borrowers' capacity and lowers earnings of US multinationals. Higher foreign yields or hedging costs reduce foreign demand for US bonds. Foreign banking stress reduces dollar lending and raises the cross-currency basis. Global risk-off episodes raise correlations across risk assets. In periods of acute dollar stress, the Federal Reserve provides dollars through central-bank liquidity swap lines and its Foreign and International Monetary Authorities repo facility. These backstops cap some funding stress, and they extend the role of the Federal Reserve beyond the US banking system.

> ### §6 Key takeaways
>
> 1. **Dollar credit extends well beyond US borrowers.** A global shortage of dollars can arise outside the US banking system.
> 2. **The global financial cycle moves inversely with the VIX and is linked to Fed policy and dollar strength.** The exact share explained by common factors is contested.
> 3. **Foreign demand for US bonds depends on the hedged yield.** Rising US short rates or a more negative basis can lower that hedged yield.
> 4. **Original sin explains why many emerging-market sovereigns can face default in a foreign currency.** Their spreads often co-move through global risk factors.

# Part II: Measurement {#part-ii-measurement}

## 7. What a spread measures {#7-spreads}

### 7.1 Decomposition

A credit spread is the yield above a risk-free benchmark. It can be decomposed conceptually as

$$
s = \underbrace{L}_{\text{expected loss}} + \underbrace{\mathrm{RP}}_{\text{credit risk premium}} + \underbrace{\mathrm{LP}}_{\text{liquidity premium}} + \underbrace{\mathrm{TX}}_{\text{tax and convenience effects}} .
$$

Only the first term compensates for losses expected on average. The rest compensate for bearing risk or holding a costlier position. The terms are not separately observed, so estimates depend on assumptions. **[Contested]** Studies based on historical default rates find that expected default explains only a small share of investment-grade spreads, especially at short maturity. Estimates of the rest vary in composition. A decomposition based on default history assigns substantial parts of the spread to taxes and systematic risk ([Elton, Gruber, Agrawal & Mann, 2001](https://doi.org/10.1111/0022-1082.00324){target="_blank"}). A decomposition based on CDS attributes the majority of the spread to default risk and relates the residual to liquidity ([Longstaff, Mithal & Neis, 2005](https://doi.org/10.1111/j.1540-6261.2005.00797.x){target="_blank"}). The CDS approach and the default-history approach use different definitions of the default component, which accounts for part of the apparent disagreement.

**Credit spread puzzle.** Structural models calibrated to observed defaults and recoveries have given investment-grade spreads below market spreads. **[Contested]** One position holds that the puzzle largely reflects statistical noise in historical default-rate estimates. On this view the Black–Cox model matches investment-grade levels when calibrated over a long history ([Feldhütter & Schaefer, 2018](https://doi.org/10.1093/rfs/hhy032){target="_blank"}). The opposing position holds that a jump-to-default extension is needed and that the puzzle remains at short maturities ([Bai, Goldstein & Yang, 2020](https://doi.org/10.1016/j.jfineco.2020.02.009){target="_blank"}). A further explanation relates spreads to the same high marginal utility in bad states that generates the equity premium. For a practitioner, the working conclusion holds under each view: investment-grade spreads exceed historical average loss by a large margin, because defaults cluster in bad states and bonds are costly to hold. Whether that gap is mainly compensation for risk or for frictions remains unsettled.

**Spread changes.** A separate result covers changes in spreads. Firm-level structural proxies explain only about a quarter of spread changes, and the residuals have a large common component ([Collin-Dufresne, Goldstein & Martin, 2001](https://doi.org/10.1111/0022-1082.00402){target="_blank"}). This points to market-wide credit supply or risk-appetite factors. **[Fact]**

### 7.2 Excess return identity

A credit position's return over a duration-matched Treasury position over a short period is approximately

$$
R^{ex}_{t,t+\tau} \approx s_t\,\tau \;-\; D_s\,(s_{t+\tau}-s_t) \;-\; \mathrm{Loss}_{t,t+\tau}.
$$

The first term is **carry**, which accrues every period with no change in price. The second term is the **spread return**. The third is realized default loss, which equals $p \times \mathrm{LGD}$ in expectation. Rolling down the credit curve adds a further term when curves slope upward. The identity is an accounting statement rather than a model. It holds for small spread changes and short horizons. Convexity adds a further term for large moves.

Setting expected excess return to zero gives the **breakeven spread widening** over one year:

$$
\Delta s^{*} = \frac{s - L}{D_s}.
$$

Table 5 evaluates the identity with illustrative inputs, roughly aligned with market spreads in 2026. The expected losses are assumptions chosen for this illustration and they differ from cycle-average estimates in the literature.

*Table 5. Carry net of expected loss and breakeven spread widening, by segment.*

| Segment | Spread (bps) | $D_s$ | $L$ (bps per year) | Carry net of loss (bps) | Breakeven widening (bps) |
|---|---:|---:|---:|---:|---:|
| Investment grade | 90 | 7.0 | 10 | 80 | 11 |
| BB | 180 | 4.0 | 30 | 150 | 38 |
| High-yield index | 325 | 3.2 | 150 | 175 | 55 |
| CCC | 900 | 3.0 | 650 | 250 | 83 |

The arithmetic has three direct consequences.

First, a small spread change can erase a year of investment-grade carry. A rise of 11 bps eliminates a year's net carry for the investment-grade example. Investment-grade return therefore depends largely on spread changes in the short term.

Second, a doubling of spreads costs $s \times D_s$ in price, which equals $D_s$ years of gross carry. For the examples above, a doubling costs 6.3% for investment grade and 10.4% for high yield. These equal 7 years and 3.2 years of gross carry. The percentage loss is smaller for investment grade, but recovering it through gross carry takes about twice as many years.

Third, risk scales with the product of spread duration and spread. Authors at a firm that sells related products find that spread changes are approximately proportional to the spread level ([Ben Dor et al., 2007](https://doi.org/10.3905/jpm.2007.674795){target="_blank"}). So the measure **duration times spread** (DTS) ranks bonds by volatility better than duration or rating alone. A bond with a spread of 300 bps and a duration of 4 has a DTS of 1,200, compared with 630 for the investment-grade example.

**Credit premium evidence.** Authors at a firm that sells credit strategies measure a positive long-run premium over duration-matched Treasuries ([Asvanunt & Richardson, 2017](https://doi.org/10.3905/jfi.2017.26.3.006){target="_blank"}). The average default rate was about 1.5% per year from 1866 to 2008, and credit spreads averaged about twice default losses ([Giesecke, Longstaff, Schaefer & Strebulaev, 2011](https://doi.org/10.1016/j.jfineco.2011.01.011){target="_blank"}). Credit therefore earned a positive average premium over that history.

### 7.3 Bond-market risk factors

The cross-section of corporate bond returns has its own factor models. Proposed factors include downside, credit and liquidity risk. After correcting for data errors and evaluating models jointly, proposed bond factors do not improve on the bond-market factor ([Dickerson, Mueller & Robotti, 2023](https://doi.org/10.1016/j.jfineco.2023.103707){target="_blank"}). Prominent bond-factor anomalies can come from microstructure noise. Authors at a firm that sells related strategies document carry, defensive, momentum and value characteristics ([Israel, Palhares & Richardson, 2018](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2576784){target="_blank"}). Another approach models returns with a latent factor structure whose loadings vary over time with bond characteristics. **[Contested]** Results depend on data filters, transaction costs and the choice of TRACE or vendor prices. Any bond factor study should use transaction data with a filter documented before estimation and costs from the same data.

> ### §7 Key takeaways
>
> 1. **Spreads compensate for more than expected loss.** Historical losses explain a minority of investment-grade spreads, and the composition of the remainder is contested.
> 2. **Excess return equals carry minus spread change effect minus default loss.** The relation is an identity for small spread moves.
> 3. **A one-year breakeven widening is $(s-L)/D_s$.** It is about 11 bps in the investment-grade example in Table 5.
> 4. **A doubling of spreads costs $D_s$ years of gross carry.** Investment grade loses less in percentage terms and needs more years to recover through carry.
> 5. **Duration times spread is a better measure of credit risk than either component alone.** Spread changes tend to be proportional to spread levels.
> 6. **Published bond factors are sensitive to data errors.** A study should settle its data rules before evaluating signals.

## 8. The credit dashboard {#8-dashboard}

### 8.1 Six categories of measurement

A single spread cannot describe credit conditions. A useful monitor separates six questions, shown in Table 6. **Price** shows what lenders charge now. **Standards** show what lenders say they will do. **Quantity** shows how much credit is being extended. **Quality** shows who is receiving credit. **Outcomes** show what subsequently happened to borrowers. **Funding** shows whether intermediaries can finance positions. The categories have different timing. Standards and quality typically move before losses. Default outcomes usually lag spreads.

```{=latex}
\newpage
```

*Table 6. The six measurement categories.*

| Category | Example measures | Frequency | Publication lag | Main failure mode |
|---|---|---|---|---|
| Price | OAS, CDX, GZ spread, EBP, Baa-Treasury | Daily to monthly | Immediate to weeks | Composition changes, convenience and duration effects |
| Standards | SLOOS net tightening, Fed FSR surveys | Quarterly | About a month after the survey | Small samples and bank-only coverage |
| Quantity | Issuance, loan growth, debt-to-GDP | Weekly to quarterly | Days to about 10 weeks | Revisions, line draws during crises |
| Quality | B-rated and CCC share, leverage, coverage, covenant quality | Monthly to quarterly | Weeks to months | Vendor definitions, adjusted EBITDA |
| Outcomes | Default rate, downgrade ratio, charge-offs, delinquency, recovery | Monthly to quarterly | Weeks to months | Lagging, definition differences |
| Funding | FRA-OIS, SOFR-IORB, repo, cross-currency basis, CP spreads, bid-ask, ETF discount | Daily | Immediate to days | Regulatory and calendar effects |

### 8.2 Price measures

**Option-adjusted spread indexes.** ICE BofA and Bloomberg report OAS by rating and sector. In October 2026 the ICE BofA US High Yield OAS on FRED stood near 3.26 percentage points. FRED has limited the free history for these series to about three years since April 2026, so long backtests need a licensed source or another public series. An index's composition changes over time, so a change in its average spread can reflect a change in its constituents. Between 2000 and 2024, for example, the share of BB in the US high-yield index increased, which reduces its average spread relative to a fixed-quality measure. **[Practice]** Index duration has also changed. Compare fixed-rating and fixed-duration measures when possible.

**Moody's Baa and Aaa yields.** FRED carries monthly Baa and Aaa corporate bond yields from 1919 and the daily Baa-10-year spread from 1986. These series are long and public. However, they measure seasoned long-term bonds and contain duration, callability and survivor effects. The spread of Baa over the 10-year Treasury has a mean of 1.91 percentage points since 1953 and stood at 1.53 in June 2026, near the 31st percentile. The Baa-Aaa spread has a mean of 1.16 since 1919 and stood at 0.48, near the 4th percentile. The difference between these two readings shows how much a percentile depends on the benchmark and the sample.

**GZ spread and excess bond premium.** The **GZ spread** is a monthly bond-level spread for US nonfinancial firms ([Gilchrist & Zakrajšek, 2012](https://doi.org/10.1257/aer.102.4.1692){target="_blank"}). It compares each bond with a synthetic Treasury that has matched payments. This construction removes much of the duration mismatch. The **excess bond premium (EBP)** is the part of the spread left after accounting for firms' expected default risk and bond characteristics. The Federal Reserve publishes both series. Figure 3 plots them since 1973. In June 2026, the GZ spread of 0.86 was near the 5th percentile of its history since 1973, and the EBP of −0.28 was near the 21st percentile.

```{=html}
<img class="mdd-fig" src="quant-research/figures/cm_spread_history.svg"
     alt="GZ spread and excess bond premium since 1973 with recession shading">
```

```{=latex}
\begin{center}
\includegraphics[width=0.92\linewidth]{quant-research/figures/cm_spread_history.pdf}
\end{center}
```

*Figure 3. GZ spread and excess bond premium, 1973 to June 2026. Source: Federal Reserve, FRED. The peak of 7.84 occurred in November 2008. Generator: [`figures/cm_spread_history.py`](https://github.com/rmahfoud/quant-research/blob/master/figures/cm_spread_history.py){target="_blank"}.*

**CDS indexes.** CDX and iTraxx indexes reference baskets of firms with standardized terms. They trade actively and reflect credit risk without funding a bond position, though they contain counterparty, index-roll and basis effects. The **CDS-bond basis** equals the CDS spread minus the bond's spread. It moved sharply in 2008 and 2020 when bond sellers needed cash and arbitrageurs lacked balance sheet.

**ETF proxies.** Prices of LQD (investment grade), HYG and JNK (high yield), together with Treasury ETFs such as IEF, offer a free daily approximation. The ratio of HYG to IEF responds to duration differences and fund fees, so it measures total-return relative performance rather than a true spread.

### 8.3 Lending standards

The **Senior Loan Officer Opinion Survey (SLOOS)** asks US banks and US branches of foreign banks whether they have tightened or eased standards over the prior three months. The headline for commercial and industrial loans is the net percentage of respondents reporting tightening. Over April 1990 to April 2025, the measure for large and medium firms had a mean of 6.6 and a maximum of 83.6, and it stood at 0.0 in July 2026.

Among a set of lending variables, changes in standards are the strongest in explaining loan growth and output ([Lown & Morgan, 2006](https://doi.org/10.1353/mcb.2006.0086){target="_blank"}). A measure that removes the components of survey responses explained by macroeconomic conditions still predicts declines in output and lending capacity ([Bassett, Chosak, Driscoll & Zakrajšek, 2014](https://doi.org/10.1016/j.jmoneco.2013.12.005){target="_blank"}). The survey has only about 80 domestic respondents and covers no nonbank lending, so it is a stronger measure of bank credit than of total credit. As private credit grows, its coverage of total corporate lending becomes less complete. The Dallas and New York Federal Reserve Banks' 2026 pilot survey of direct lenders is intended to narrow this gap.

### 8.4 Quantity

Issuance and credit growth show actual credit flow. **Gross issuance** measures new bonds or loans sold. **Net issuance** subtracts redemptions and is better for assessing demand for funds. Refinancing can make gross issuance large with little net new borrowing. Credit-to-GDP measures stock, and the BIS **credit-to-GDP gap** measures deviation from a long-term trend. Its one-sided trend is designed to use only past data. **[Contested]** The gap performed well as a crisis indicator across countries, and it can stay above or below its trend for long periods after a structural change in the financial system. Line draws cause loan balances to rise at the start of a crisis, so a rise in loans can indicate stress rather than expansion (§4.1).

### 8.5 Quality

Credit quality can deteriorate before prices respond. Useful measures include the following.

- **Issuer quality.** This measure compares how much low-quality firms issue with how much high-quality firms issue. A high low-quality share predicts low subsequent corporate bond excess returns ([Greenwood & Hanson, 2013](https://www.nber.org/papers/w17197){target="_blank"}).
- **High-yield share.** The share of high-yield issuance in total issuance, used along with spreads, measures credit-market sentiment (§10.3).
- **Interest coverage.** EBITDA divided by interest expense. Practitioners often treat coverage below 1.5 as weak, because a 33% fall in EBITDA would then bring coverage below 1. Reported figures can include EBITDA add-backs. **[Practice]** Lag coverage correctly. Interest expense on fixed-rate debt rises only when debt refinances.
- **Leverage.** Debt divided by EBITDA or assets. Adjusted EBITDA can make leverage appear lower. Compare reported and vendor-adjusted figures.
- **Covenant quality.** Covenant-lite share and scoring of documentation. Weak covenants delay default and reduce lenders' ability to act, and they can lower recoveries. Liability-management exercises shift collateral between creditors and can make recoveries less predictable.
- **Payment-in-kind share.** The share of interest paid by adding to principal in private credit and BDC filings. Its rise can indicate stress before formal default.

### 8.6 Outcomes

**Default rates.** A trailing 12-month speculative-grade default rate from Moody's or S&P is standard. Rates differ across sources because of counts by issuer or value, the treatment of distressed exchanges, and whether loans or private loans are included. **[Practice]** Treat any single rate as definition-specific. Stock returns, stock-return volatility and changes in GDP forecast defaults, while credit spreads do not ([Giesecke et al., 2011](https://doi.org/10.1016/j.jfineco.2011.01.011){target="_blank"}). So a spread reflects compensation for risk as well as default forecasts.

**Recovery.** Recovery rates and default rates are negatively related. Recovery is also lower in distressed industries. A cycle with many defaults therefore has larger loss per default as well. Losses can be much larger in a downturn than an average-loss estimate would suggest.

**Upgrade-to-downgrade ratio, distress ratio.** The upgrade-to-downgrade ratio measures rating momentum. The **distress ratio** is the share of high-yield bonds with spreads above 1,000 bps and has often preceded defaults. **[Practice]**

**Bank charge-offs and delinquencies.** FRED reports quarterly delinquency and charge-off rates on business and consumer loans. In Q2 2026, charge-offs on business loans were 0.58% and delinquencies 1.27%. These series lag, but they show realized losses in a bank-based segment that public bond indexes exclude.

### 8.7 Funding and liquidity

**Bank funding spreads.** The FRA-OIS spread and the commercial paper spread measure the cost of short-term unsecured funding. Since LIBOR's end, the set of rates has changed, and a practitioner should check each series' continuity. **Repo and reserves.** The spread between SOFR and interest on reserve balances indicates tightness in dollar liquidity. The Federal Reserve's standing repo facility caps some of this pressure. **Cross-currency basis.** See §6.3. **Market liquidity.** Bid-ask spreads and price dispersion in bonds, and ETF premiums and discounts, measure trading cost. Illiquidity is priced in corporate bonds and rises with market stress. Bond transaction data allow an estimate of how much of the crisis-era spread widening reflected illiquidity ([Dick-Nielsen, Feldhütter & Lando, 2012](https://doi.org/10.1016/j.jfineco.2011.10.009){target="_blank"}).

**Financial conditions indexes.** The Chicago Fed National Financial Conditions Index (NFCI) combines many measures into a single weekly figure. A negative reading indicates looser-than-average conditions. It stood at −0.49 in October 2026. It has a useful property and a limitation: tighter NFCI lowers the lower tail of future GDP growth much more than the upper tail ([Adrian, Boyarchenko & Giannone, 2019](https://doi.org/10.1257/aer.20161923){target="_blank"}). However, the index is revised with every release, including history. A backtest using the current vintage therefore has look-ahead bias.

### 8.8 Dated reading of the dashboard

Table 7 shows one dated reading. It illustrates how to report a dashboard. The levels will change.

*Table 7. Dashboard reading as of 30 October 2026.*

| Measure | Latest reading | Reference point | Date |
|---|---:|---|---|
| ICE BofA US HY OAS | 3.26 | Federal Reserve notes about 3 in April 2026 | 29 Oct 2026 |
| Baa minus 10-year Treasury | 1.49 | Mean since 1953 of 1.91 (monthly) | 29 Oct 2026 |
| GZ spread | 0.93 | Mean since 1973 of 1.74 | Sep 2026 |
| Excess bond premium | −0.39 | Mean since 1973 of 0.07 | Sep 2026 |
| SLOOS C&I net tightening | 0.0 | Mean since 1990 of 6.6 | Jul 2026 |
| NFCI | −0.49 | Zero is the historical average | 23 Oct 2026 |
| 10-year minus 3-month Treasury | 0.78 | Positive slope | 30 Oct 2026 |
| Business loan charge-off rate | 0.58% | Compare with history by segment | Q2 2026 |

This reading shows narrow spreads, a negative EBP and neutral standards. Those conditions indicate that lenders were pricing credit risk at a low level. They do not indicate that a recession or default wave is improbable, and the §10.3 evidence means narrow spreads can themselves precede later widening. The dashboard shows public measures only. It does not show private-credit marks or the quality of recent private loans.

> ### §8 Key takeaways
>
> 1. **Six categories separate different questions.** Price, standards, quantity, quality, outcomes and funding have different timing and failure modes.
> 2. **The EBP removes estimated default risk and bond features from the spread.** It measures the residual price of corporate credit risk.
> 3. **Percentile readings depend on the benchmark.** In June 2026, Baa-10-year and Baa-Aaa stood near the 31st and the 4th percentiles.
> 4. **Credit spreads have less forecasting power for defaults than equity variables and GDP do.** Spreads also contain compensation for risk.
> 5. **NFCI and the EBP are revised or re-estimated.** Current-vintage backtests can contain look-ahead bias.
> 6. **Loan balances can rise at the start of a crisis because firms draw credit lines.** A rise in loans alone therefore does not indicate looser credit.

# Part III: Dynamics {#part-iii-dynamics}

## 9. The credit cycle {#9-credit-cycle}

### 9.1 Definition

The **credit cycle** is the recurring expansion and contraction of credit supply, lending standards, leverage and credit losses. It differs from the business cycle, which measures output and employment. The two interact. A credit cycle can lead, amplify or follow a recession. The medium-term financial cycle, measured by credit and property prices, is much longer than the typical business cycle ([Drehmann, Borio & Tsatsaronis, 2012](https://www.bis.org/publ/work380.htm){target="_blank"}). The length estimate rests on few complete cycles in each country.

### 9.2 Mechanisms

Several mechanisms have been proposed. They differ in the source of the cycle and in what they predict.

**Financial accelerator and collateral.** Weaker borrower balance sheets raise the external finance premium, which lowers investment and output, which weakens balance sheets again. Collateral produces the same amplification: lower asset prices reduce borrowing capacity, which lowers asset demand and prices. Monetary policy also works through these channels.

**Intermediary balance sheets.** Broker-dealers raise book leverage when asset prices rise, which increases balance-sheet size and supports asset prices further. In intermediary asset pricing models, risk premia rise when intermediary capital falls, and intermediary risk factors price many assets. **[Contested]** The sign of leverage depends on the measure. Book leverage rises in good times. Under market capital ratios, leverage rises in bad times.

**The leverage cycle.** Collateral haircuts are a price that markets set separately from the interest rate. In good times optimists can buy assets with thin haircuts. When bad news arrives, optimists lose wealth and haircuts rise, so forced selling lowers prices by more than the news alone would imply.

**Beliefs and sentiment.** Minsky's financial instability hypothesis holds that stable periods encourage more speculative financing, which increases fragility. Unusually low credit spreads and low issuer quality give measurable forms of this mechanism, and they predict later low returns. Bank credit expansion predicts bank-equity crashes across 20 developed economies, with no compensating rise in average returns ([Baron & Xiong, 2017](https://doi.org/10.1093/qje/qjx004){target="_blank"}).

**Monetary policy and risk-taking.** Tight policy raises funding costs and reduces bank lending. Low rates can encourage risk-taking and lower lending standards. Monetary surprises move credit spreads and term premia beyond their effect on expected short rates.

**Assessment.** These mechanisms overlap. Mechanisms based on balance sheets explain amplification once a downturn begins. Mechanisms based on beliefs explain why fragile positions build up during good times. Collateral and funding models explain why stress can spread quickly across assets. No test has isolated their shares, so a practitioner should read them as complementary until better identification exists. **[Hypothesis]**

### 9.3 Phases of the cycle

Practitioners often divide the credit cycle into four phases, summarized in Table 8. **[Practice]** The phases are descriptive, and they do not have sharp or observable boundaries. Their sequence and length vary, and the 2020 cycle passed through downturn and repair within months.

*Table 8. Four descriptive phases of the credit cycle.*

| Phase | Corporate behavior | Lender behavior | Spreads and standards | Defaults |
|---|---|---|---|---|
| Repair | Reduce debt, cut investment, build cash | Restrict credit, rebuild capital | High but falling; standards tight | High, peaking |
| Recovery | Earnings rise faster than debt | Standards ease from tight levels | Falling quickly | Falling |
| Expansion | Debt rises with growth, more buybacks and M&A | Competition rises, weaker terms | Low and stable | Low |
| Downturn | Earnings fall, leverage rises, refinancing harder | Tighten, reduce lines | Widen sharply | Rising |

```mermaid
flowchart LR
    A["Good returns, low defaults"] --> B["Lenders compete:<br/>spreads fall, terms weaken"]
    B --> C["More debt, lower-quality issuance"]
    C --> D["Shock: earnings, rates,<br/>collateral or funding"]
    D --> E["Losses and lower collateral values"]
    E --> F["Lenders tighten, funds sell,<br/>spreads widen"]
    F --> G["Less investment and hiring,<br/>defaults rise"]
    G --> H["Debt reduction, restructuring,<br/>policy response"]
    H --> A
```

*Figure 4. Stylized credit cycle. The diagram describes a typical sequence, and individual cycles can skip steps.*

### 9.4 Long-run evidence on credit booms

Cross-country history gives the strongest evidence that rapid credit growth carries risk. Across 14 countries from 1870 to 2008, lagged credit growth predicts financial crises ([Schularick & Taylor, 2012](https://doi.org/10.1257/aer.102.2.1029){target="_blank"}). Deeper recessions and slower recoveries follow more credit-intensive expansions. In postwar data from many countries, a joint rapid rise of credit and asset prices over three years in the business or household sector precedes a crisis within the next three years about 40% of the time. The comparable figure when neither is elevated is about 7% ([Greenwood, Hanson, Shleifer & Sørensen, 2022](https://doi.org/10.1111/jofi.13105){target="_blank"}). Spreads are also low and credit growth high before crises, and the size of the spread increase is related to the depth of the subsequent output decline.

**Limits of the evidence.** A crisis outcome in these studies is a banking crisis, which differs from an ordinary credit-spread widening or a recession. The US sample contains few such crises. These predictors have long horizons and false positives, so they measure fragility and do not time a crisis. Forecasts based on them should state conditional probabilities and avoid dates.

> ### §9 Key takeaways
>
> 1. **The credit cycle measures supply, standards, leverage and losses.** The business cycle measures output and employment.
> 2. **Balance-sheet models explain amplification, and belief models explain the buildup.** Evidence does not yet isolate their shares.
> 3. **Rapid growth in credit and asset prices raises crisis probability.** When both rise rapidly, the estimated probability of a crisis within three years is about 40%, compared with about 7% when neither grows rapidly.
> 4. **Credit booms are better evidence of fragility than of timing.** They have long horizons and false positives.
> 5. **Practitioner phase labels are descriptive.** A study should measure observable inputs rather than rely on a discretionary label.

## 10. Credit and the business cycle {#10-business-cycle}

### 10.1 Channels from credit to the economy

Tighter credit affects the economy through four channels. Firms that depend on external finance cut investment and hiring when financing costs rise. After 2008, firms with less cash and more short-term debt cut investment more ([Duchin, Ozbas & Sensoy, 2010](https://doi.org/10.1016/j.jfineco.2009.12.008){target="_blank"}). Small firms depend on banks, so bank standards affect them more directly. Households respond to mortgage and consumer credit. And higher spreads tighten collateral and valuation constraints, which feed back into lending. Firms that switch from loans to bonds help isolate credit supply, and these switches indicate that bank credit supply is procyclical and has real effects ([Becker & Ivashina, 2014](https://doi.org/10.1016/j.jmoneco.2013.10.002){target="_blank"}). Causality also runs from the economy to credit: a growth slowdown raises expected default and spreads. Identifying the direction requires a design such as these or a residual such as the EBP.

### 10.2 Predictive evidence from spreads

Credit spreads forecast growth better when their composition is controlled. The high-yield spread forecast output strongly in the 1990s. The term structure of spreads adds information. Bond prices can give a better proxy for investment opportunities than equity's Tobin's q. Most of the GZ spread's forecasting power for economic activity comes from the EBP, the residual after default risk ([Gilchrist & Zakrajšek, 2012](https://doi.org/10.1257/aer.102.4.1692){target="_blank"}). One interpretation of the EBP is that it measures financial-sector risk appetite. Credit spreads also improve real-time forecasts of activity.

**Worked example.** Table 9 reports regressions of the next 12 months' growth on each predictor, standardized so each coefficient is the growth effect of a one-standard-deviation change. The sample runs monthly from January 1982 to mid-2025. The overlapping observations produce 522 monthly data points with far fewer independent observations, and t-statistics use Newey-West standard errors with 18 lags.

*Table 9. Regressions of next-12-month payroll and industrial production growth on standardized predictors, January 1982 to June 2025.*

| Predictor | Payroll growth, coef. (t) | Payroll $R^2$ | Industrial production, coef. (t) | IP $R^2$ |
|---|:---:|---:|:---:|---:|
| Term spread (10y−3m) | +0.40 (1.5) | 0.03 | +0.99 (2.8) | 0.06 |
| Baa−10y | −0.54 (−2.1) | 0.06 | −0.35 (−0.7) | 0.01 |
| GZ spread | −0.94 (−5.4) | 0.17 | −1.14 (−2.1) | 0.08 |
| EBP | −0.90 (−5.8) | 0.16 | −1.14 (−2.8) | 0.08 |
| Term spread and EBP | +0.45, −0.92 | 0.20 | +1.06, −1.20 | 0.14 |
| Term spread and GZ | +0.58, −1.04 | 0.24 | +1.24, −1.36 | 0.16 |

Coefficients are in percentage points of annualized growth. A one-standard-deviation rise in the EBP, about 0.53 percentage points in the full sample, predicts about 0.9 percentage points lower payroll growth over the next year. The term spread and the credit measures carry separate information, because the joint $R^2$ exceeds either alone. The Baa spread has lower $R^2$ than GZ or the EBP for payroll growth (0.06 against 0.17 and 0.16). This is consistent with the maturity and callability mismatch of the Baa series (§13.3).

Two caveats limit this result. The full-sample regressions use in-sample standardization, and the EBP itself is estimated with data through 2026. So Table 9 measures in-sample association and is not a real-time forecasting test. The sample contains four recession starts, and 2008 and 2020 have large influence.

### 10.3 Recession classification

A forecast of a recession is a different target from a forecast of growth. Table 10 reports the area under the ROC curve (AUC) for classifying whether a recession begins within the next 12 months. The sample contains only months not already in recession, January 1982 to June 2025. It has 475 months, of which 10.1% are positive. An AUC of 0.5 corresponds to no information, and 1.0 to a perfect ordering.

*Table 10. Area under the ROC curve for recession classification within 12 months.*

| Predictor | AUC, 1982–mid-2025 |
|---|---:|
| Term spread (lower is riskier) | 0.88 |
| EBP (higher is riskier) | 0.69 |
| GZ spread (higher is riskier) | 0.64 |
| Baa−10y (higher is riskier) | 0.46 |

The term spread has the highest AUC over this sample, consistent with its established use as a recession predictor, and credit spreads rank lower. This ranking differs from Table 9 for two reasons. A recession start is a rare threshold event, while the growth regressions use every month's growth rate. Spreads also tend to rise near or after a recession's start, so they rank the months just before a start less well. Four recession starts give little power to separate 0.88 from 0.69. The 2022–2024 inversion, which was not followed by a recession through June 2026, lies in this sample and lowers the term spread's score.

**Narrow spreads as a warning.** Low credit spreads together with a high share of high-yield issuance predict spread widening two years later and lower real activity ([López-Salido, Stein & Zakrajšek, 2017](https://doi.org/10.1093/qje/qjx014){target="_blank"}). So the sign of the relation depends on the horizon: a narrow spread goes with continued growth over the next year and with weakness two to three years later. The distribution of growth shows a related pattern: loose financial conditions go with low near-term volatility of growth, and tight conditions lower its left tail ([Adrian, Boyarchenko & Giannone, 2019](https://doi.org/10.1257/aer.20161923){target="_blank"}). In Table 11, the GZ spread was below its full-sample median of 1.52 at the peak in four of seven recessions (1973, 1980, 1981, 1990). This is consistent with spreads staying narrow until shortly before stress. **[Contested]** Estimates are based on a few episodes, and their horizon patterns vary by measure and sample.

### 10.4 Behavior around recessions

Figure 5 (left panel) shows that spreads rise mainly around and after business-cycle peaks. Median EBP rises from −0.23 two years before the peak to 0.29 at the peak and 0.58 six months after it, then returns to −0.08 two years after. The median Baa spread rises from 1.47 six months before the peak to 2.46 twelve months after. Each median combines recessions that differ widely, as Table 11 shows.

```{=html}
<img class="mdd-fig" src="quant-research/figures/cm_event_study.svg"
     alt="Median spreads around NBER peaks and the lead-lag correlation between spread changes and equity returns">
```

```{=latex}
\begin{center}
\includegraphics[width=0.96\linewidth]{quant-research/figures/cm_event_study.pdf}
\end{center}
```

*Figure 5. Left: median Baa−10y (11 peaks since 1953) and EBP (6 peaks since 1980) around NBER business-cycle peaks, in percentage points. Right: correlation between monthly GZ spread changes and equity excess returns at leads and lags, 1973–2026. Negative horizontal values mean the equity return came first. Sources: Federal Reserve, FRED, Kenneth French data library. Generator: [`figures/cm_event_study.py`](https://github.com/rmahfoud/quant-research/blob/master/figures/cm_event_study.py){target="_blank"}.*

Table 11 lists individual recessions since 1973. The median GZ spread at the seven peaks, 1.35, is below the full-sample median of 1.52. The GZ spread fell into the 1990 peak, from 1.96 to 1.12, and then reached a maximum of only 1.48. Its maximum in the 2008–2009 episode, 7.84, was far above other cycles. The 2008–2009 episode is consistent with the §9.4 relation between the size of the spread increase and the depth of the following output decline.

*Table 11. GZ spread, excess bond premium and equity drawdown around NBER business-cycle peaks since 1973 (GZ and EBP in percentage points).*

| NBER peak | GZ 12 months before | GZ at peak | Max GZ, −6 to +18 months | EBP at peak | Largest equity drawdown, −12 to +24 months |
|---:|---:|---:|---:|---:|---:|
| Nov 1973 | n/a | 1.35 | 2.66 | +0.05 | −47% |
| Jan 1980 | 0.70 | 0.88 | 1.31 | −0.01 | −13% |
| Jul 1981 | 1.21 | 1.17 | 1.81 | +0.49 | −16% |
| Jul 1990 | 1.96 | 1.12 | 1.48 | +0.09 | −17% |
| Mar 2001 | 2.47 | 3.25 | 4.30 | +1.13 | −45% |
| Dec 2007 | 1.59 | 2.85 | 7.84 | +0.53 | −50% |
| Feb 2020 | 1.65 | 1.99 | 3.82 | −0.15 | −20% |

Equity drawdowns here are on month-end total returns, so they understate daily peak-to-trough declines. The 2020 calendar-month value is −20%, while the daily decline in the S&P 500 was about −34%.

### 10.5 False alarms

Table 12 lists each episode in which the GZ spread rose at least 75 bps over six months. A new episode starts only after 12 months without such a rise. The threshold was chosen after looking at the series, so this count describes history and is not a tested rule. It flags nine episodes since 1973. In four, a recession had started or started within the next 12 months: 1974, 2000, 2007 and 2020. In five it did not: 1986, 1998, 2002, 2011 and 2016. Equity returns in the table are total returns on the US market.

*Table 12. Episodes of GZ widening by at least 75 bps over six months, with the surrounding equity returns.*

| First month | GZ level | Recession within 12 months or under way | Prior 6-month equity return | Next 12-month equity return |
|---:|---:|---|---:|---:|
| Jul 1974 | 2.57 | Yes | −19% | +21% |
| Mar 1986 | 2.00 | No | +35% | +22% |
| Sep 1998 | 2.09 | No | −10% | +28% |
| May 2000 | 2.80 | Yes | +2% | −10% |
| Jul 2002 | 4.09 | No | −18% | +13% |
| Aug 2007 | 2.29 | Yes | +5% | −10% |
| Aug 2011 | 2.83 | No | −8% | +17% |
| Jan 2016 | 3.11 | No | −9% | +23% |
| Mar 2020 | 3.82 | Yes | −13% | +65% |

The table shows two patterns. A sharp widening often follows an equity decline: six of the nine episodes followed a negative prior six-month equity return. And next-year equity returns were positive in seven of nine cases, so selling equities after the widening would have forgone positive returns in most episodes. The two negative cases, 2000 and 2007, began when equities had not yet fallen (prior six-month returns of +2% and +5%). The third episode with a non-negative prior return, 1986 (+35%), was followed by +22%. This small sample suggests a hypothesis: widening without prior equity weakness may carry more information than widening after equity declines. **[Hypothesis]** Three such episodes cannot establish it.

The SLOOS gives a similar result. The net tightening rate for C&I loans reached 30 or more in six episodes since the survey's 1990 start. Four came with a recession within 12 months: 1990, 2000, 2008 and 2020. Two did not: 1998 and 2022–2023. In quarterly data from 1990 to 2025, a one-standard-deviation increase of about 23.5 points predicted about 0.83 percentage points lower payroll growth over the following year ($t$ = 2.1, $R^2$ = 0.11, in-sample).

### 10.6 Credit transmission in the 2022 cycle

The 2022–2023 tightening shows how the lag between rates and credit stress depends on debt composition. Firms and households had extended maturities and locked in low fixed rates in 2020–2021, and many firms held extra cash. Bond spreads therefore rose moderately despite a sharp rise in the policy rate. Rate-sensitive areas responded first: banks with duration losses in 2023, commercial real estate, and floating-rate borrowers. The same rise in rates therefore has different effects depending on the existing maturity and rate mix. Historical credit indicators also have a limit: their past relationships may not carry over when the composition of debt changes.

> ### §10 Key takeaways
>
> 1. **The EBP and GZ spread forecast payroll growth better than the Baa spread in this sample.** A one-standard-deviation rise in the EBP predicts about 0.9 percentage points lower payroll growth over 12 months, in-sample.
> 2. **The term spread classifies recession windows better than credit spreads in 1982–2025.** The AUCs are 0.88 and 0.69 for the term spread and the EBP, based on four recession starts.
> 3. **Narrow spreads can precede later weakness.** Evidence relates low spreads and high low-quality issuance to weaker activity about two years later.
> 4. **Spreads rise mainly around and after business-cycle peaks.** The median EBP rises from 0.29 at the peak to 0.58 six months later.
> 5. **Rapid spread widening has many false alarms.** Five of nine episodes since 1973 had no recession within 12 months, and equities usually rose in the following year.

## 11. Credit and equities {#11-equities}

### 11.1 Debt and equity as claims on the same assets

In the Merton model, debt and equity share a firm's assets. Equity is a call option on the asset value $V$ with strike equal to debt's face value $F$ at maturity $T$:

$$
E = V\Phi(d_1) - Fe^{-rT}\Phi(d_2),\qquad
d_{1} = \frac{\ln(V/F) + (r+\sigma_V^2/2)T}{\sigma_V\sqrt{T}},\quad d_2=d_1-\sigma_V\sqrt{T}.
$$

Debt is the residual, $B = V - E$. Its spread is $s = -\ln(B/F)/T - r$. When $V$ falls, debt and equity both lose value, and equity loses more in percentage terms. The **hedge ratio** $h$ is the percentage fall in debt value per percentage fall in equity value.

Table 13 evaluates the model with $V=100$, $\sigma_V=25\%$, $T=5$ and $r=4\%$. Higher face value means more leverage. The hedge ratio is measured by reducing equity value 10%, solving for the implied asset value, and revaluing the debt. Debt/value is $B/V$.

*Table 13. Merton model spread and hedge ratio by face value of debt.*

| $F$ | Debt/value | Spread (bps) | Risk-neutral default probability | $h$ |
|---:|---:|---:|---:|---:|
| 30 | 24% | 4 | 1.3% | 0.01 |
| 50 | 40% | 40 | 9.4% | 0.05 |
| 70 | 54% | 125 | 23.7% | 0.11 |
| 90 | 65% | 250 | 39.5% | 0.15 |
| 110 | 74% | 399 | 53.7% | 0.18 |

Three results follow. The spread rises more than proportionally with leverage over this range. The hedge ratio also rises with leverage, so low-quality debt behaves more like equity. And asset volatility raises the spread: at $F=70$ the spread is 18 bps at $\sigma_V=15\%$ and 402 bps at 40%. Higher asset volatility also raises equity volatility, so equity volatility and spreads should move together. Idiosyncratic firm-level equity volatility explains as much cross-sectional variation in corporate yields as ratings do ([Campbell & Taksler, 2003](https://doi.org/10.1046/j.1540-6261.2003.00607.x){target="_blank"}).

**Assumptions and limits.** The model assumes one zero-coupon debt issue, default only at maturity, continuous trading in assets, and no liquidity premium or stochastic volatility. Many of these fail in practice. Short-maturity spreads are positive at most firms even when the model implies almost none. This is one reason for jump-to-default extensions and for first-passage extensions such as the Black–Cox model. Asset value is unobserved and must be inferred. The model does better on sensitivities than on levels: structural model hedge ratios approximate bond sensitivity to equity, although the same models understate spread levels ([Schaefer & Strebulaev, 2008](https://doi.org/10.1016/j.jfineco.2007.10.006){target="_blank"}). Its hedge ratio therefore has more empirical support than its implied spreads.

### 11.2 Contemporaneous relation and lead-lag

Monthly GZ spread changes have a correlation of −0.42 with equity excess returns from 1973 to mid-2026. A linear regression of the change in spread on equity excess return gives a slope of −2.0 percentage points per 100% return ($R^2$ = 0.18), so a −10% equity month has an expected widening of about 20 bps. The response is somewhat larger in down months. In the worst tenth of equity months, the mean excess return was −8.3% and the mean GZ spread change was +0.20 percentage points. In the best tenth, the mean excess return was +8.2% and the mean change was −0.12. In all months outside the worst tenth, the mean change was −0.02.

Figure 5 (right panel) shows the lead-lag structure. The previous month's equity return correlates −0.19 with this month's spread change. Next month's equity return correlates only −0.06 with this month's spread change. Equities lead spreads more than spreads lead equities at monthly horizons. Two explanations fit this finding, and they do not exclude each other. Equity markets may incorporate information first: at the firm level, stock returns lead bond yield changes ([Kwan, 1996](https://doi.org/10.1016/0304-405X(95)00836-4){target="_blank"}). And corporate bond prices may adjust late because of stale prices and infrequent trading (§3.2). Either way, the month-end data do not support a general claim that credit "leads" equity at these horizons. Faster or more liquid instruments, such as CDS indexes, can show different lead-lag results. **[Contested]** Results vary by instrument, firm and period.

### 11.3 Credit spreads as predictors of stock returns

Stock and bond returns have been higher after wider default spreads, consistent with higher risk premia in bad times ([Fama & French, 1989](https://doi.org/10.1016/0304-405X(89)90095-0){target="_blank"}). The Fama–French bond-return model also includes a default factor. However, many such equity-premium predictors perform poorly out of sample ([Welch & Goyal, 2008](https://doi.org/10.1093/rfs/hhm014){target="_blank"}).

The worked data agree with this out-of-sample result. Table 14 reports regressions of the next period's excess market return on the spread level. All |t| are below 1.5 and the 12-month $R^2$ is at most 0.01. The 12-month and 36-month samples end in June 2025 and June 2023, because the return window must be complete. The t-statistics use Newey-West standard errors with lags of 1.5 times the horizon in months (1 for the one-month horizon).

*Table 14. Regressions of next-period annualized excess market return on standardized spread levels.*

| Predictor, sample | Next month, coef. (t) | Next 12 months, coef. (t) | Next 36 months, coef. (t) | 12-month $R^2$ |
|---|:---:|:---:|:---:|---:|
| GZ spread, 1973–2026 | −1.2 (−0.3) | +0.8 (0.4) | +0.6 (0.5) | 0.00 |
| EBP, 1973–2026 | −3.6 (−1.0) | −0.4 (−0.2) | +0.3 (0.3) | 0.00 |
| Baa−10y, 1953–2026 | +2.9 (1.2) | +1.9 (1.3) | +1.1 (1.2) | 0.01 |

Coefficients are the annualized excess return difference, in percentage points, per one standard deviation of the predictor.

Conditional means give a similar answer. Next-12-month excess market returns, measured as the sum of monthly returns, average +4.8%, +9.1%, +10.5% and +7.0% across GZ spread quartiles from tightest to widest. Annualized next-month volatility is 13.8%, 15.4%, 14.3% and 19.4%. The worst 12-month sums are −58.5%, −41.6%, −20.4% and −52.9%. The tightest quartile had the lowest average return and the worst outcome, and the widest quartile had the highest volatility. The 12-month windows overlap and come from a few cycles, so the differences between these averages are not tested.

**Interpretation.** In this sample the spread level carries little information about next-year equity returns and some information about next-month equity volatility (19.4% in the widest quartile against 13.8% to 15.4% in the others). This result matches the broader finding in [Market Regimes and Hidden Markov Models](market_regimes.html) that volatility is identified more easily than expected return. It also matches [Classifying Market Regimes](regime_classification.html), which finds that the Baa spread adds little to a volatility classifier beyond price features. It does not rule out value at extreme points or in combinations with other variables, but those claims need longer tests with fewer free choices.

### 11.4 Why credit and equities can diverge

Credit and equity can diverge in five ways.

**Payoff asymmetry.** A bondholder's gains are capped, while equity holders benefit from growth. Positive growth surprises therefore help equities more than bonds. When spreads are already narrow, little upside remains for bonds.

**Shareholder-friendly actions.** Buybacks, leveraged buyouts and debt-funded M&A can lift equity while hurting bondholders. Asset transfers in liability-management exercises can do the same.

**Index composition.** Equity indexes are weighted by market value, and in recent years they have been concentrated in a few low-leverage technology firms. Credit indexes are weighted by debt outstanding and contain more leveraged sectors. So index-level comparisons can compare very different firms. A rally in a few large technology stocks gives limited information about the median corporate borrower.

**Funding.** A forced seller of bonds can widen spreads independently of firm news. Equities, in contrast, trade in deeper and more liquid secondary markets. March 2020 shows this effect.

**Rate sensitivity.** Rising inflation and Treasury yields can raise bond losses even when equity earnings remain strong, because investment-grade bonds have long durations. The 2022 experience shows both falling together. See also [Bonds and Bond Markets](bond_markets.html) on the stock-bond correlation.

Divergence is therefore a prompt for further analysis, not a trading signal in itself. Specify whether the divergence is at index level or in matched firms, whether it reflects leverage, whether bond prices are stale, and how large the difference is relative to historical noise.

### 11.5 Equity market effects of credit stress

Credit affects equity value through three routes. It affects financing costs directly, especially for highly leveraged or unprofitable firms. It raises the discount rate if the same risk premium affects both markets. And it reduces earnings by slowing the economy. Equities of highly levered firms tend to fall more than other equities when credit conditions tighten, so the cross-section can carry information that the index average does not. Default risk and leverage enter both equity and bond prices. Research that tests a cross-sectional signal should use firm-level debt maturity, leverage and rating, each lagged by publication date.

> ### §11 Key takeaways
>
> 1. **In the Merton model, debt and equity are claims on the same assets.** Leverage raises both the spread and the hedge ratio.
> 2. **Hedge ratios have better support than model-implied spread levels.** Use structural models for sensitivities more readily than for pricing.
> 3. **Monthly GZ spread changes and equity excess returns have a correlation of about −0.42.** A −10% equity month is associated with about 20 bps of GZ widening.
> 4. **Equity returns led monthly GZ changes more than the reverse.** Bond price staleness is one possible explanation.
> 5. **The spread level did not predict equity returns in the worked regressions (|t| below 1.5).** Next-month equity volatility was highest in the widest GZ quartile.
> 6. **Credit and equity can diverge for structural reasons.** Check composition, shareholder actions, funding and rates before treating divergence as information.

## 12. Credit events since 1970 {#12-episodes}

Table 15 compares ten episodes. The table lists the trigger, the transmission mechanism and the policy response. Each episode involves a different combination of solvency, liquidity and collateral problems, so no single template describes all of them.

```{=latex}
\newpage
```

*Table 15. Ten credit events since 1970: trigger, transmission, policy response and lasting effect.*

| Episode | Trigger | Transmission | Main segment | Policy response | Lasting effect |
|---|---|---|---|---|---|
| 1970 Penn Central | Commercial paper default | CP rollover failure | Commercial paper | Discount-window support | Backup lines for CP |
| 1989–91 junk bonds and S&Ls | Leveraged buyouts, thrift losses, FIRREA | Forced thrift sales; Drexel's collapse | High yield, banks | Thrift resolution, bank recapitalization | Regulatory limits on thrift holdings |
| 1998 Russia and LTCM | Russian default | Hedge-fund deleveraging | Relative value, swap spreads | Fed cuts, private recapitalization | Attention to leverage and crowded trades |
| 2000–02 telecom | Earnings collapse, fraud | Fallen angels, falling recoveries | Telecom, investment grade | Rate cuts, Sarbanes-Oxley | Governance rules, focus on accounting |
| 2007–09 global crisis | Subprime losses, structured credit | Repo and ABCP runs, collateral | Structured credit, banks, funding | Fed facilities, TARP, QE | Post-crisis bank rules |
| 2010–12 euro area | Sovereign and bank doubts | Sovereign-bank links | Euro periphery, banks | ECB OMT, LTRO | Banking union steps |
| 2015–16 energy | Oil decline | Energy-sector defaults, HY sell-off | Energy high yield | Limited policy shift | Sector concentration awareness |
| 2020 COVID | Pandemic shutdown | Dash for cash | Corporates, Treasuries, MMFs | Fed purchases and facilities, fiscal aid | Fed backstop of corporates |
| 2022–23 rates | Inflation, rate rise | Duration losses, deposit flight | Regional banks, CRE | Bank Term Funding Program | Attention to unrealized losses |
| 2025–26 isolated private-credit failures | Reported fraud at First Brands, Tricolor | Losses across vehicles | Loans, ABS, private credit | Supervisory attention, survey pilot | Transparency debate, outcome open |

**2007–2009.** The crisis combined default losses with a run on short-term funding. Senior structured tranches concentrated systematic risk. Structured products received high ratings against weak collateral. Asset-backed commercial paper suffered a run, and banks retained much of the risk through support guarantees. Repo haircuts rose across asset classes. The result was a contraction in credit, including a fall in new bank loans. The GZ spread reached 7.84 percentage points in November 2008 and the EBP reached 3.41 in October 2008.

**March 2020.** Demand for cash exceeded market-making capacity across markets. Investment-grade bonds traded at a discount to CDS, and ETFs traded at larger discounts to net asset value for safer bonds ([Haddad, Moreira & Muir, 2021](https://doi.org/10.1093/rfs/hhaa145){target="_blank"}). The cost of immediate execution rose as dealers shifted toward agency trades. The Fed announced corporate credit facilities on 23 March and extended them to some fallen angels on 9 April. Spreads narrowed before significant purchases. The episode has three implications. A liquidity shock can widen spreads quickly. The Fed can narrow spreads through an announcement. And the speed of the recovery reflected this backstop and large fiscal transfers. One episode of unusual policy supports little generalization, because inflation or institutional limits may restrain a future response.

**Inflation and 2022–2023.** Spreads widened moderately in 2022 while high inflation produced large duration losses. In March 2023, Silicon Valley Bank failed after losses on securities whose value fell as rates rose and a run by uninsured depositors. A deposit run closed Signature Bank two days later. Credit stress can therefore come from rates and funding without a rise in corporate defaults.

**Comparison.** Across these episodes, the initial shock varied, while the transmission often ran through the same channels: rollover risk, collateral values, forced selling and dealer capacity. So a credit monitor should ask which funding chain is fragile as well as which borrowers are weak.

> ### §12 Key takeaways
>
> 1. **Credit events differ in trigger and share transmission channels.** Rollover risk, collateral, forced sales and dealer capacity recur.
> 2. **2008 combined solvency and funding stress.** The GZ spread reached 7.84 percentage points at its peak.
> 3. **March 2020 was largely a liquidity and funding event.** Announced Fed backstops narrowed spreads before large purchases occurred.
> 4. **2023 bank stress came from rates and deposits.** Corporate default did not initiate it.
> 5. **The fraud-related private-credit failures of 2025 do not show whether private credit is weak overall.** Public data cannot yet confirm or rule out broader weakness.

# Part IV: Use {#part-iv-use}

## 13. Reading the market and building a study {#13-use}

### 13.1 A monitoring procedure

**Recommendation.** Read the dashboard in the following order. The order moves from the current price to slower measures and then to funding.

1. **Price.** Record the fixed-rating OAS, the GZ spread and the EBP, each as a level and as a six-month change. Compare with its own history.
2. **Decompose the change.** Ask whether the spread change comes from default risk, the EBP residual, one sector or liquidity. Compare CDS, cash bonds, ETF discounts and sector spreads.
3. **Standards.** Check SLOOS and the survey's reasons for tightening. Add private-lender information as it becomes available.
4. **Quantity and quality.** Examine net issuance, the low-quality share, covenant quality, maturity walls and payment-in-kind.
5. **Fundamentals and outcomes.** Examine interest coverage by rating and sector, the upgrade-to-downgrade ratio, the default and distress ratios, and charge-offs.
6. **Funding.** Examine repo, CP, the cross-currency basis, dealer inventories and fund flows.
7. **Scenario.** Translate the view into returns using the §7.2 identity. For a chosen spread and loss scenario, compute carry, spread return and default loss.

Each step answers a different question. A low spread answers what the market charges. Weak issuer quality suggests fragility that may build for years. A sudden widening of the cross-currency basis indicates funding stress and can precede forced selling.

### 13.2 Using credit in a quantitative study

**Choose the target first.** Evidence supports different uses of credit measures for different targets, as Table 16 summarizes.

*Table 16. Evidence for using credit measures, by study target.*

| Target | What the evidence supports | Evidence level | Recommended baseline |
|---|---|---|---|
| Next-year activity | EBP and GZ add information | **[Fact]** in-sample; real-time evidence is thinner | Compare against term spread and survey forecasts |
| Recession within 12 months | Term spread stronger than credit in 1982–2025 | **[Contested]** few episodes | Combine term spread and EBP, report episode count |
| Equity volatility | Widest spread states have higher volatility | **[Contested]** limited evidence | Compare against trailing volatility and VIX |
| Next-year equity return | No reliable spread-level result here | **[Contested]** | Treat as weak until out-of-sample evidence exists |
| Credit excess return | Carry, quality and momentum are documented, data sensitive | **[Contested]** | Bond market beta after costs |
| Crisis fragility, multi-year | Credit and asset-price growth raise crisis risk | **[Fact]** in cross-country history | Report conditional probabilities, not timing |

**Avoid look-ahead bias.** Use release dates rather than reference dates. SLOOS publication usually follows the survey by about a month. The Financial Accounts are published about 10 to 11 weeks after the quarter ends. Macro series are revised, so backtests should use a real-time database such as ALFRED where possible. NFCI's history is revised with each weekly release. The EBP is estimated with full-sample data and has look-ahead in its current vintage. Index spreads contain index-rule changes. Rating actions have effective dates that can differ from release dates.

**Handle bond data carefully.** A study of bond returns should deal with stale prices, TRACE errors and reversals, accrued interest, callable structures, index-rebalance flows and survivorship. Measure credit returns net of duration exposure: subtract a matched-Treasury return. If using ETFs, account for fees and the difference between NAV and price. A strategy trading corporate bonds needs realistic costs, which vary with bond size, age and market state.

**Count episodes rather than months.** The effective sample for a recession or crisis study is its number of independent episodes. Table 9's 522 months contain four recession starts. The nine episodes in Table 12 have no statistical power on their own. Report results by episode, with leave-one-episode-out checks, particularly for 2008 and 2020.

**Treat regime change as an assumption.** The market has moved loans to CLOs and private funds, moved holdings to ETFs and insurers, increased the share of long-dated fixed-rate debt and changed bank regulation. Past relationships may not hold when these composition changes affect how stress transmits. A model should list which of these assumptions it depends on.

### 13.3 Failure modes

Table 17 lists ten ways a credit study or reading fails, with the mechanism and a check for each.

*Table 17. Failure modes in reading credit data, with mechanism and check.*

| Failure mode | Mechanism | Check |
|---|---|---|
| Reading low spreads as low risk | Spreads contain risk appetite and can be low before weakness | Add issuer quality and credit growth |
| Reading high spreads as expected default | Spreads contain liquidity and risk premia | Compare with EBP, default forecasts, CDS |
| Using a Baa spread as a pure credit measure | Maturity and callability differ from the Treasury benchmark | Compare with GZ, OAS by rating |
| Relying on an index average | Composition and duration change | Use fixed-rating and fixed-duration data |
| Treating a Fed backstop as permanent | Inflation or legal limits can restrict policy | Stress the scenario without a backstop |
| Treating private-credit marks as market prices | Valuation is infrequent and estimated | Compare BDC market discounts to net asset value |
| Ignoring recovery | Recovery falls in default waves | Use cycle-dependent LGD in stress tests |
| Reading an equity-credit gap as an arbitrage | Composition, staleness, payoffs and funding differ | Match firms and maturities, adjust for leverage |
| Inferring a crisis date from credit growth | Boom predictors have long horizons and false positives | Use conditional probabilities |
| Fitting many indicators to few recessions | High overfit risk, few episodes | Leave-one-episode-out and pre-specified thresholds |

> ### §13 Key takeaways
>
> 1. **Read price first and then separate the cause of any change.** Default risk, risk appetite, liquidity and funding imply different responses.
> 2. **Choose a target before choosing a credit indicator.** Evidence differs for growth, recession, volatility, returns and crises.
> 3. **Use release dates and real-time data.** NFCI and EBP in current vintage contain look-ahead bias.
> 4. **Count independent episodes.** Four recessions in over 500 months give few independent tests.
> 5. **Identify structural assumptions.** Changes in lenders and funding may alter historical relationships.

## 14. Synthesis {#14-synthesis}

### 14.1 Unifying framework

Three ideas summarize the chapter.

**Debt as a short put (Idea 1).** A lender's payoff is concave and its value depends on leverage and asset volatility. This idea explains the equity-credit correlation, the high hedge ratio for low-quality debt, and the limited upside of bonds at narrow spreads.

**Spread as a composite price (Idea 2).** A spread reflects expected loss, risk premium, liquidity and convenience. The identity $R^{ex}_{t,t+\tau} \approx s_t\tau - D_s(s_{t+\tau}-s_t) - \mathrm{Loss}_{t,t+\tau}$ (§7.2) converts a view into a return. This idea explains why investment-grade return over a short period depends mainly on spread changes. It also means a narrow or wide spread needs decomposition before interpretation.

**Credit supply as lender state (Idea 3).** Lender capital, funding, collateral and beliefs vary through time. This idea explains the credit cycle, the predictive value of standards and the EBP, the role of forced sellers and the effects of central-bank backstops.

These ideas connect to a timing sequence. Credit quantity and low-quality issuance change slowly over years. Lending standards and residual risk premia change over quarters. Spreads and equities move together in days to months, with equities leading at the monthly frequency in this data. Defaults, charge-offs and rating actions follow over several quarters. Tables 11 and 12 show that actual episodes vary around this sequence.

```mermaid
flowchart LR
    A["Years before: credit growth,<br/>lower-quality issuance"] --> B["Quarters before: tighter standards,<br/>higher residual premium"]
    B --> C["Months: equities fall,<br/>spreads widen, funding tightens"]
    C --> D["Quarters after: downgrades,<br/>defaults, charge-offs"]
    D --> E["Repair: lower debt,<br/>policy support, tighter terms"]
```

*Figure 6. Typical timing of credit measures. Individual episodes can skip or reorder steps.*

### 14.2 Decision path

**Recommendation.** Use the following path to choose an interpretation of a rise in spreads.

```mermaid
flowchart TB
    Q1("Spreads widened. Did a funding or liquidity measure move at the same time?")
    Q1 -->|"Yes"| Q2("Are forced sellers visible: ETF discounts, outflows, basis?")
    Q1 -->|"No"| Q3("Did the rise come with weaker earnings, defaults or standards?")
    Q2 -->|"Yes"| A1["Liquidity event: watch policy response,<br/>limit positions exposed to funding"]
    Q2 -->|"No"| A2["Risk-appetite shift: track EBP<br/>and equity volatility"]
    Q3 -->|"Yes"| Q4("Broad or confined to one sector?")
    Q3 -->|"No"| A2
    Q4 -->|"Broad"| A3["Credit-cycle downturn: use cyclical LGD,<br/>raise recession probability"]
    Q4 -->|"Sector"| A4["Sector repricing: check index weight,<br/>limit the macro inference"]
```

*Figure 7. Interpreting a spread widening. The diagram is the author's assessment. Treat each branch as a hypothesis to test against the §8 measures.*

### 14.3 Staged roadmap for a credit study

**Stage 1: public monitor.** Build a table of the §8 series with release dates, vintages and units. Include GZ, EBP, Baa-Aaa, Baa-10y, SLOOS, NFCI, Financial Accounts debt, delinquency and charge-offs. Gate: reproduce Figures 1, 3 and 5.

**Stage 2: baseline forecasts.** Reproduce Tables 9 and 10 with point-in-time data and report results by episode. Gate: forecasts must beat the term spread and a recent-growth benchmark out of sample before any credit measure enters a trading rule.

**Stage 3: credit-return identity.** Add index or bond return data. Reconcile index returns to carry, spread and default terms. Gate: report the share of index excess return the identity explains, and document the cause of each large residual.

**Stage 4: market-specific signals.** Test CDS, sector, quality, flow and valuation signals with a pre-specified set of thresholds and bond-level costs. Gate: positive net returns over several episodes, with leave-one-episode-out results.

**Stage 5: production.** Monitor release delays, vintage changes, index reconstitutions and changes in market structure. Gate: the production feed reproduces the research data, and each signal has a documented stop condition.

**Recommendations for a first implementation.**

1. Start with the excess-return identity and DTS. They give transparent risk and scenario calculations.
2. Use the EBP as a stress measure, while treating its current vintage as look-ahead for historical tests.
3. Pair the term spread with the EBP rather than treating them as substitutes, since they add information to each other in Table 9.
4. Use spreads to scale risk and scenarios before testing them as a direction signal for equities.
5. Keep private-credit claims separate from public-market evidence, because the available data differ.
6. Report episode counts next to all recession or crisis results.

### 14.4 What is known and unknown

**Well supported.** Spreads exceed historical average default losses. Defaults cluster in bad states, and recoveries fall when defaults rise. Tighter lending standards and higher residual credit premia go with lower subsequent activity. Rapid growth in private credit and asset prices raises the historical probability of banking crises. Equities and credit spreads move together, and low-rated debt has greater equity sensitivity.

**Open.** The relative shares of risk, illiquidity and frictions in spreads remain disputed. No test has separated the shares of beliefs and intermediary capital in the credit cycle. Evidence that credit forecasts equity index returns is absent in Table 14 (|t| below 1.5) and in out-of-sample tests of similar predictors. The size of current private-credit losses and their behavior in a severe cycle are unknown. The effect of a future Fed backstop under high inflation is uncertain. These questions determine how much weight a practitioner should place on any single reading.

> ### §14 Key takeaways
>
> 1. **Three ideas generate most results.** Debt is a short put, the spread is a composite price, and credit supply depends on lenders' state.
> 2. **Timing runs from slow quantity and quality measures to fast prices and then to defaults.** Individual episodes can vary from this sequence.
> 3. **A spread widening calls for diagnosis first.** Liquidity, risk appetite, a credit downturn and a sector repricing imply different responses.
> 4. **Build a public monitor with vintages before designing signals.** Revised series, current-vintage estimates and release lags introduce look-ahead bias into historical credit tests.

# 15. Literature {#literature}

The chapter body does not depend on this section. It records where the results come from, in the order of the body, and a reader can skip it.

§1 and §11 rest on [Merton (1974)](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x){target="_blank"}, the source of the view of corporate debt as a risk-free bond less a put option. [Black & Cox (1976)](https://doi.org/10.1111/j.1540-6261.1976.tb01891.x){target="_blank"} added default before maturity.

§3 draws on work on loan and bond market structure. [Ivashina & Sun (2011)](https://doi.org/10.1016/j.jfineco.2010.10.009){target="_blank"} measure the effect of institutional demand on loan spreads. [Chernenko, Erel & Prilmeier (2022)](https://www.nber.org/papers/w26458){target="_blank"} give evidence on middle-market borrowing from nonbanks, and [Kashyap & Stein (2000)](https://doi.org/10.1257/aer.90.3.407){target="_blank"} give bank-level evidence on the lending channel. [Coval, Jurek & Stafford (2009a)](https://doi.org/10.1257/jep.23.1.3){target="_blank"} explain tranching, and [Benmelech, Dlugosz & Ivashina (2012)](https://doi.org/10.1016/j.jfineco.2012.05.006){target="_blank"} test adverse selection in CLOs. On trading, [Bessembinder, Maxwell & Venkataraman (2006)](https://doi.org/10.1016/j.jfineco.2005.11.001){target="_blank"} and [Edwards, Harris & Piwowar (2007)](https://doi.org/10.1111/j.1540-6261.2007.01240.x){target="_blank"} study transparency and transaction costs, and [Hendershott & Madhavan (2015)](https://doi.org/10.1111/jofi.12185){target="_blank"} and [O'Hara & Zhou (2021)](https://doi.org/10.1016/j.jfineco.2021.01.001){target="_blank"} study electronic trading. [Bao, O'Hara & Zhou (2018)](https://doi.org/10.1016/j.jfineco.2018.06.001){target="_blank"} and [Dick-Nielsen & Rossi (2019)](https://doi.org/10.1093/rfs/hhy080){target="_blank"} report lower dealer capacity after the crisis. [Duffie, Gârleanu & Pedersen (2005)](https://www.nber.org/papers/w10816){target="_blank"}, [Feldhütter (2012)](https://doi.org/10.1093/rfs/hhr093){target="_blank"} and [Goldstein & Hotchkiss (2020)](https://doi.org/10.1016/j.jfineco.2019.05.014){target="_blank"} cover search frictions and dealer behavior. [Becker & Milbourn (2011)](https://doi.org/10.1016/j.jfineco.2011.03.012){target="_blank"}, [Ellul, Jotikasthira & Lundblad (2011)](https://doi.org/10.1016/j.jfineco.2011.03.020){target="_blank"} and [Becker & Ivashina (2015)](https://doi.org/10.1111/jofi.12199){target="_blank"} cover rating competition, forced sales and reaching for yield.

§4 combines evidence on each holder's constraint. [Ivashina & Scharfstein (2010)](https://doi.org/10.1016/j.jfineco.2009.12.001){target="_blank"} document line draws and the fall in new bank loans, and [Jiang, Matvos, Piskorski & Seru (2023)](https://www.nber.org/papers/w31048){target="_blank"} measure bank fragility in 2023. [Goldstein, Jiang & Ng (2017)](https://doi.org/10.1016/j.jfineco.2017.09.002){target="_blank"}, [Falato, Goldstein & Hortaçsu (2021)](https://doi.org/10.1016/j.jmoneco.2021.07.001){target="_blank"} and [Ma, Xiao & Zeng (2022)](https://doi.org/10.1093/rfs/hhac007){target="_blank"} study bond-fund flows and sales. [Shleifer & Vishny (1997)](https://doi.org/10.1111/j.1540-6261.1997.tb03807.x){target="_blank"}, [Duffie (2010)](https://doi.org/10.1111/j.1540-6261.2010.01569.x){target="_blank"} and [Mitchell & Pulvino (2012)](https://doi.org/10.1016/j.jfineco.2011.09.002){target="_blank"} explain why arbitrage capital shrinks and returns slowly. On private credit, [Erel, Flanagan & Weisbach (2024)](https://www.nber.org/papers/w32278){target="_blank"} adjust fund returns for risk, and [Block, Jang, Kaplan & Schulze (2024)](https://www.nber.org/papers/w30868){target="_blank"} survey how managers underwrite and price loans. Managers of these funds, and Cambridge Associates, which advises private-market investors and reviewed the 2025 bankruptcies, have a commercial interest. The open question is behavior in a severe default cycle. [Boyarchenko, Kovner & Shachar (2022)](https://doi.org/10.1016/j.jfineco.2022.03.001){target="_blank"} and [Gilchrist, Wei, Yue & Zakrajšek (2024)](https://doi.org/10.1016/j.jmoneco.2024.103573){target="_blank"} evaluate the 2020 corporate credit facilities.

§5 starts from the convenience yield of [Krishnamurthy & Vissing-Jorgensen (2012)](https://doi.org/10.1086/666526){target="_blank"}. [Duffie (2020)](https://www.brookings.edu/wp-content/uploads/2020/05/WP62_Duffie_updated.pdf){target="_blank"}, [He, Nagel & Song (2022)](https://www.nber.org/papers/w27416){target="_blank"}, [Vissing-Jorgensen (2021)](https://doi.org/10.1016/j.jmoneco.2021.10.007){target="_blank"} and [Barth & Kahn (2025)](https://doi.org/10.1016/j.jmoneco.2025.103823){target="_blank"} analyze Treasury market stress and the basis trade. [Graham, Leary & Roberts (2014)](https://www.nber.org/papers/w20581){target="_blank"} and [Greenwood, Hanson & Stein (2010)](https://doi.org/10.1111/j.1540-6261.2010.01559.x){target="_blank"} study how government borrowing affects corporate debt. [Gagnon, Raskin, Remache & Sack (2011)](https://www.ijcb.org/journal/ijcb11q1a1.htm){target="_blank"} and [Krishnamurthy & Vissing-Jorgensen (2011)](https://doi.org/10.1353/eca.2011.0019){target="_blank"} estimate the effects of asset purchases. Economists dispute debt sustainability. [Blanchard (2019)](https://www.nber.org/papers/w25621){target="_blank"} emphasizes the low cost of debt when $r<g$. [Jiang, Lustig, Van Nieuwerburgh & Xiaolan (2024)](https://www.nber.org/papers/w26583){target="_blank"} set the market value of US debt against projected surpluses. The theory of corporate borrowing comes from [Modigliani & Miller (1958)](https://www.jstor.org/stable/1809766){target="_blank"}, [Myers (1977)](<https://doi.org/10.1016/0304-405X(77)90015-0>){target="_blank"} and [Jensen (1986)](https://www.jstor.org/stable/1818789){target="_blank"}. [Graham, Leary & Roberts (2015)](https://doi.org/10.1016/j.jfineco.2014.08.005){target="_blank"} give the long leverage record, and [Almeida & Philippon (2007)](https://doi.org/10.1111/j.1540-6261.2007.01286.x){target="_blank"} and [Acharya, Davydenko & Strebulaev (2012)](https://doi.org/10.1093/rfs/hhs106){target="_blank"} cover distress costs and cash holdings. [Mian & Sufi (2009)](https://doi.org/10.1162/qjec.2009.124.4.1449){target="_blank"} and [Mian, Sufi & Verner (2017)](https://doi.org/10.1093/qje/qjx017){target="_blank"} supply the household debt evidence.

§6 on the dollar draws on [Maggiori, Neiman & Schreger (2020)](https://doi.org/10.1086/705688){target="_blank"} for currency and portfolio holdings. [Rey (2015)](https://www.nber.org/papers/w21162){target="_blank"}, [Miranda-Agrippino & Rey (2020)](https://doi.org/10.1093/restud/rdaa019){target="_blank"}, [Bruno & Shin (2015)](https://doi.org/10.1093/restud/rdu042){target="_blank"} and [Avdjiev, Du, Koch & Shin (2019)](https://doi.org/10.1257/aeri.20180322){target="_blank"} develop the global financial cycle and the role of the dollar. The size of the common factor remains disputed. [Du, Tepper & Verdelhan (2018)](https://www.nber.org/papers/w23170){target="_blank"} document the failure of covered interest parity. [Gourinchas & Rey (2005)](https://www.nber.org/papers/w11563){target="_blank"} and [Jiang, Krishnamurthy & Lustig (2021)](https://doi.org/10.1111/jofi.13003){target="_blank"} address the US external position and foreign demand for safe assets. On sovereigns, see [Eichengreen, Hausmann & Panizza (2003)](https://www.nber.org/papers/w10036){target="_blank"}, [Reinhart & Rogoff (2009)](https://doi.org/10.1515/9781400831722){target="_blank"} and [Longstaff, Pan, Pedersen & Singleton (2011)](https://www.nber.org/papers/w13658){target="_blank"}.

§7 covers two long disputes. The first is the composition of spreads, addressed by [Elton, Gruber, Agrawal & Mann (2001)](https://doi.org/10.1111/0022-1082.00324){target="_blank"} from default history and by [Longstaff, Mithal & Neis (2005)](https://www.nber.org/papers/w10418){target="_blank"} from CDS. The second is the credit spread puzzle. [Huang & Huang (2012)](https://doi.org/10.1093/rapstu/ras011){target="_blank"} give its standard statement. [Chen, Collin-Dufresne & Goldstein (2009)](https://doi.org/10.1093/rfs/hhn078){target="_blank"} connect it to the equity premium puzzle. [Feldhütter & Schaefer (2018)](https://doi.org/10.1093/rfs/hhy032){target="_blank"} argue that it reflects estimation noise, and [Bai, Goldstein & Yang (2020)](https://doi.org/10.1016/j.jfineco.2020.02.009){target="_blank"} dispute that result. [Collin-Dufresne, Goldstein & Martin (2001)](https://doi.org/10.1111/0022-1082.00402){target="_blank"} established the common factor in spread changes. [Giesecke, Longstaff, Schaefer & Strebulaev (2011)](https://doi.org/10.1016/j.jfineco.2011.01.011){target="_blank"} provide the long default record. Duration times spread comes from Ben [Dor et al. (2007)](https://doi.org/10.3905/jpm.2007.674795){target="_blank"}, and [Asvanunt & Richardson (2017)](https://doi.org/10.3905/jfi.2017.26.3.006){target="_blank"} estimate the long-run credit premium. Both sets of authors work at firms that sell related products or strategies. Bond factor models include [Bai, Bali & Wen (2019)](https://doi.org/10.1016/j.jfineco.2018.08.002){target="_blank"}, [Israel, Palhares & Richardson (2018)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2576784){target="_blank"}, whose authors work at an asset manager, and [Kelly, Palhares & Pruitt (2023)](https://doi.org/10.1111/jofi.13233){target="_blank"}. [Dickerson, Mueller & Robotti (2023)](https://doi.org/10.1016/j.jfineco.2023.103707){target="_blank"} challenge the added factors after correcting the data.

§8 takes the spread and excess bond premium from [Gilchrist & Zakrajšek (2012)](https://doi.org/10.1257/aer.102.4.1692){target="_blank"}, survey evidence from [Lown & Morgan (2006)](https://doi.org/10.1353/mcb.2006.0086){target="_blank"} and [Bassett, Chosak, Driscoll & Zakrajšek (2014)](https://doi.org/10.1016/j.jmoneco.2013.12.005){target="_blank"}. The credit gap comes from [Drehmann, Borio & Tsatsaronis (2012)](https://www.bis.org/publ/work380.htm){target="_blank"}. [Greenwood & Hanson (2013)](https://www.nber.org/papers/w17197){target="_blank"} introduced the issuer-quality measure. [Altman, Brady, Resti & Sironi (2005)](https://doi.org/10.1086/497044){target="_blank"} and [Acharya, Bharath & Srinivasan (2007)](https://doi.org/10.1016/j.jfineco.2006.05.011){target="_blank"} study recovery. [Schrimpf & Sushko (2019)](https://www.bis.org/publ/qtrpdf/r_qt1903e.htm){target="_blank"} explain the post-LIBOR benchmarks, and [Bao, Pan & Wang (2011)](https://doi.org/10.1111/j.1540-6261.2011.01655.x){target="_blank"} and [Dick-Nielsen, Feldhütter & Lando (2012)](https://doi.org/10.1016/j.jfineco.2011.10.009){target="_blank"} measure bond illiquidity. The SIFMA size figures in §1 come from a trade association.

§9 separates several accounts of the cycle. [Bernanke & Gertler (1995)](https://doi.org/10.1257/jep.9.4.27){target="_blank"}, [Kiyotaki & Moore (1997)](https://doi.org/10.1086/262072){target="_blank"} and [Bernanke, Gertler & Gilchrist (1999)](<https://doi.org/10.1016/S1574-0048(99)10034-X>){target="_blank"} develop the credit channel, collateral and the financial accelerator. [Adrian & Shin (2010)](https://doi.org/10.1016/j.jfi.2008.12.002){target="_blank"}, [He & Krishnamurthy (2013)](https://doi.org/10.1257/aer.103.2.732){target="_blank"}, [Adrian, Etula & Muir (2014)](https://doi.org/10.1111/jofi.12189){target="_blank"} and [He, Kelly & Manela (2017)](https://doi.org/10.1016/j.jfineco.2017.08.002){target="_blank"} develop intermediary asset pricing; the last two disagree on the cyclical sign of leverage. [Geanakoplos (2010)](https://doi.org/10.1086/648285){target="_blank"} models the leverage cycle. [Minsky (1992)](https://www.levyinstitute.org/pubs/wp74.pdf){target="_blank"} gives a theoretical account of instability, and [López-Salido, Stein & Zakrajšek (2017)](https://doi.org/10.1093/qje/qjx014){target="_blank"} and [Baron & Xiong (2017)](https://doi.org/10.1093/qje/qjx004){target="_blank"} offer measurable evidence on sentiment. [Borio & Zhu (2012)](https://doi.org/10.1016/j.jfs.2011.12.003){target="_blank"} and [Gertler & Karadi (2015)](https://doi.org/10.1257/mac.20130329){target="_blank"} study monetary transmission. Long-run evidence on booms and crises comes from [Schularick & Taylor (2012)](https://doi.org/10.1257/aer.102.2.1029){target="_blank"}, [Jordà, Schularick & Taylor (2013)](https://doi.org/10.1111/jmcb.12069){target="_blank"}, [Greenwood, Hanson, Shleifer & Sørensen (2022)](https://doi.org/10.1111/jofi.13105){target="_blank"} and [Krishnamurthy & Muir (2025)](https://doi.org/10.1111/jofi.13431){target="_blank"}.

§10 builds on [Duchin, Ozbas & Sensoy (2010)](https://doi.org/10.1016/j.jfineco.2009.12.008){target="_blank"} and [Becker & Ivashina (2014)](https://doi.org/10.1016/j.jmoneco.2013.10.002){target="_blank"} for the effects of credit supply. [Gertler & Lown (1999)](https://doi.org/10.1093/oxrep/15.3.132){target="_blank"}, [Mueller (2009)](https://doi.org/10.2139/ssrn.1105728){target="_blank"}, [Philippon (2009)](https://doi.org/10.1162/qjec.2009.124.3.1011){target="_blank"} and [Faust, Gilchrist, Wright & Zakrajšek (2013)](https://doi.org/10.2139/ssrn.2197492){target="_blank"} study spreads as forecasters. [Estrella & Mishkin (1998)](https://doi.org/10.1162/003465398557320){target="_blank"} examine the term spread as a recession predictor. [Adrian, Boyarchenko & Giannone (2019)](https://doi.org/10.1257/aer.20161923){target="_blank"} relate financial conditions to the distribution of growth.

§11 relies on [Campbell & Taksler (2003)](https://doi.org/10.1046/j.1540-6261.2003.00607.x){target="_blank"} for equity volatility and yields, [Schaefer & Strebulaev (2008)](https://doi.org/10.1016/j.jfineco.2007.10.006){target="_blank"} for hedge ratios and [Kwan (1996)](<https://doi.org/10.1016/0304-405X(95)00836-4>){target="_blank"} for firm-level lead-lag. [Keim & Stambaugh (1986)](<https://doi.org/10.1016/0304-405X(86)90070-X>){target="_blank"} and [Fama & French (1989)](<https://doi.org/10.1016/0304-405X(89)90095-0>){target="_blank"} reported that default spreads relate to expected returns. [Fama & French (1993)](<https://doi.org/10.1016/0304-405X(93)90023-5>){target="_blank"} added a default factor. [Welch & Goyal (2008)](https://doi.org/10.1093/rfs/hhm014){target="_blank"} found weak out-of-sample performance for such predictors. [Gomes & Schmid (2021)](https://doi.org/10.1111/jofi.12987){target="_blank"} connect leverage, default, credit and equity in general equilibrium.

§12 draws its account of 2007–2009 from [Benmelech & Dlugosz (2009)](https://doi.org/10.1016/j.jmoneco.2009.04.007){target="_blank"} on ratings, [Coval, Jurek & Stafford (2009b)](https://doi.org/10.1257/aer.99.3.628){target="_blank"} on senior tranches and [Gorton & Metrick (2012)](https://doi.org/10.1016/j.jfineco.2011.03.016){target="_blank"} on repo. On asset-backed commercial paper it draws on [Covitz, Liang & Suarez (2013)](https://doi.org/10.1111/jofi.12023){target="_blank"} and [Acharya, Schnabl & Suarez (2013)](https://doi.org/10.1016/j.jfineco.2012.09.004){target="_blank"}. For March 2020, [Haddad, Moreira & Muir (2021)](https://doi.org/10.1093/rfs/hhaa145){target="_blank"} and [Kargar et al. (2021)](https://www.nber.org/papers/w27355){target="_blank"} cover bond discounts and trading costs.

§13 and §14 add [Das, Duffie, Kapadia & Saita (2007)](https://doi.org/10.1111/j.1540-6261.2007.01202.x){target="_blank"}, [Duffie, Eckner, Horel & Saita (2009)](https://doi.org/10.1111/j.1540-6261.2009.01495.x){target="_blank"} and [Duffie, Saita & Wang (2007)](https://doi.org/10.1016/j.jfineco.2005.10.011){target="_blank"} on correlated default and default prediction.

**Recommended reading**, in order:

1. [Gilchrist & Zakrajšek (2012)](https://doi.org/10.1257/aer.102.4.1692){target="_blank"}, for the GZ spread and the excess bond premium.
2. [Collin-Dufresne, Goldstein & Martin (2001)](https://doi.org/10.1111/0022-1082.00402){target="_blank"}, for the common factor in spread changes.
3. [López-Salido, Stein & Zakrajšek (2017)](https://doi.org/10.1093/qje/qjx014){target="_blank"}, for credit sentiment and the timing of narrow spreads.
4. [Greenwood, Hanson, Shleifer & Sørensen (2022)](https://doi.org/10.1111/jofi.13105){target="_blank"}, for credit booms and crises.
5. [Haddad, Moreira & Muir (2021)](https://doi.org/10.1093/rfs/hhaa145){target="_blank"}, for market stress and Federal Reserve backstops.

# 16. References {#15-references}

## Books

- Reinhart, C. & Rogoff, K. (2009). ["This Time Is Different: Eight Centuries of Financial Folly."](https://doi.org/10.1515/9781400831722) Princeton University Press.

## Papers

- Acharya, V., Bharath, S. & Srinivasan, A. (2007). ["Does Industry-wide Distress Affect Defaulted Firms? Evidence from Creditor Recoveries."](https://doi.org/10.1016/j.jfineco.2006.05.011) *Journal of Financial Economics* 85(3), 787–821.
- Acharya, V., Davydenko, S. & Strebulaev, I. (2012). ["Cash Holdings and Credit Risk."](https://doi.org/10.1093/rfs/hhs106) *Review of Financial Studies* 25(12), 3572–3609.
- Acharya, V., Schnabl, P. & Suarez, G. (2013). ["Securitization without Risk Transfer."](https://doi.org/10.1016/j.jfineco.2012.09.004) *Journal of Financial Economics* 107(3), 515–536.
- Adrian, T. & Shin, H. S. (2010). ["Liquidity and Leverage."](https://doi.org/10.1016/j.jfi.2008.12.002) *Journal of Financial Intermediation* 19(3), 418–437.
- Adrian, T., Boyarchenko, N. & Giannone, D. (2019). ["Vulnerable Growth."](https://doi.org/10.1257/aer.20161923) *American Economic Review* 109(4), 1263–1289.
- Adrian, T., Etula, E. & Muir, T. (2014). ["Financial Intermediaries and the Cross-Section of Asset Returns."](https://doi.org/10.1111/jofi.12189) *Journal of Finance* 69(6), 2557–2596.
- Almeida, H. & Philippon, T. (2007). ["The Risk-Adjusted Cost of Financial Distress."](https://doi.org/10.1111/j.1540-6261.2007.01286.x) *Journal of Finance* 62(6), 2557–2586.
- Altman, E., Brady, B., Resti, A. & Sironi, A. (2005). ["The Link between Default and Recovery Rates."](https://doi.org/10.1086/497044) *Journal of Business* 78(6), 2203–2228.
- Asvanunt, A. & Richardson, S. (2017). ["The Credit Risk Premium."](https://doi.org/10.3905/jfi.2017.26.3.006) *Journal of Fixed Income* 26(3), 6–24.
- Avdjiev, S., Du, W., Koch, C. & Shin, H. S. (2019). ["The Dollar, Bank Leverage, and Deviations from Covered Interest Parity."](https://doi.org/10.1257/aeri.20180322) *American Economic Review: Insights* 1(2), 193–208.
- Bai, J., Bali, T. & Wen, Q. (2019). ["Common Risk Factors in the Cross-Section of Corporate Bond Returns."](https://doi.org/10.1016/j.jfineco.2018.08.002) *Journal of Financial Economics* 131(3), 619–642.
- Bai, J., Goldstein, R. & Yang, F. (2020). ["Is the Credit Spread Puzzle a Myth?"](https://doi.org/10.1016/j.jfineco.2020.02.009) *Journal of Financial Economics* 137(2), 297–319.
- Bao, J., O'Hara, M. & Zhou, X. (2018). ["The Volcker Rule and Corporate Bond Market Making in Times of Stress."](https://doi.org/10.1016/j.jfineco.2018.06.001) *Journal of Financial Economics* 130(1), 95–113.
- Bao, J., Pan, J. & Wang, J. (2011). ["The Illiquidity of Corporate Bonds."](https://doi.org/10.1111/j.1540-6261.2011.01655.x) *Journal of Finance* 66(3), 911–946.
- Baron, M. & Xiong, W. (2017). ["Credit Expansion and Neglected Crash Risk."](https://doi.org/10.1093/qje/qjx004) *Quarterly Journal of Economics* 132(2), 713–764.
- Barth, D. & Kahn, R. J. (2025). ["Hedge Funds and the Treasury Cash-Futures Basis Trade."](https://doi.org/10.1016/j.jmoneco.2025.103823) *Journal of Monetary Economics* 155.
- Bassett, W., Chosak, M., Driscoll, J. & Zakrajšek, E. (2014). ["Changes in Bank Lending Standards and the Macroeconomy."](https://doi.org/10.1016/j.jmoneco.2013.12.005) *Journal of Monetary Economics* 62, 23–40.
- Becker, B. & Ivashina, V. (2014). ["Cyclicality of Credit Supply: Firm Level Evidence."](https://doi.org/10.1016/j.jmoneco.2013.10.002) *Journal of Monetary Economics* 62, 76–93.
- Becker, B. & Ivashina, V. (2015). ["Reaching for Yield in the Bond Market."](https://doi.org/10.1111/jofi.12199) *Journal of Finance* 70(5), 1863–1902.
- Becker, B. & Milbourn, T. (2011). ["How Did Increased Competition Affect Credit Ratings?"](https://doi.org/10.1016/j.jfineco.2011.03.012) *Journal of Financial Economics* 101(3), 493–514.
- Ben Dor, A., Dynkin, L., Hyman, J., Houweling, P., van Leeuwen, E. & Penninga, O. (2007). ["DTS (Duration Times Spread)."](https://doi.org/10.3905/jpm.2007.674795) *Journal of Portfolio Management* 33(2), 77–100.
- Benmelech, E. & Dlugosz, J. (2009). ["The Alchemy of CDO Credit Ratings."](https://doi.org/10.1016/j.jmoneco.2009.04.007) *Journal of Monetary Economics* 56(5), 617–634.
- Benmelech, E., Dlugosz, J. & Ivashina, V. (2012). ["Securitization without Adverse Selection: The Case of CLOs."](https://doi.org/10.1016/j.jfineco.2012.05.006) *Journal of Financial Economics* 106(1), 91–113.
- Bernanke, B. & Gertler, M. (1995). ["Inside the Black Box: The Credit Channel of Monetary Policy Transmission."](https://doi.org/10.1257/jep.9.4.27) *Journal of Economic Perspectives* 9(4), 27–48.
- Bernanke, B., Gertler, M. & Gilchrist, S. (1999). ["The Financial Accelerator in a Quantitative Business Cycle Framework."](https://doi.org/10.1016/S1574-0048(99)10034-X) *Handbook of Macroeconomics* 1, 1341–1393.
- Bessembinder, H., Maxwell, W. & Venkataraman, K. (2006). ["Market Transparency, Liquidity Externalities, and Institutional Trading Costs in Corporate Bonds."](https://doi.org/10.1016/j.jfineco.2005.11.001) *Journal of Financial Economics* 82(2), 251–288.
- Black, F. & Cox, J. (1976). ["Valuing Corporate Securities: Some Effects of Bond Indenture Provisions."](https://doi.org/10.1111/j.1540-6261.1976.tb01891.x) *Journal of Finance* 31(2), 351–367.
- Blanchard, O. (2019). ["Public Debt and Low Interest Rates."](https://www.nber.org/papers/w25621) *American Economic Review* 109(4), 1197–1229. [[DOI]](https://doi.org/10.1257/aer.109.4.1197)
- Block, J., Jang, Y. S., Kaplan, S. & Schulze, A. (2024). ["A Survey of Private Debt Funds."](https://www.nber.org/papers/w30868) NBER Working Paper 30868.
- Borio, C. & Zhu, H. (2012). ["Capital Regulation, Risk-Taking and Monetary Policy: A Missing Link in the Transmission Mechanism?"](https://doi.org/10.1016/j.jfs.2011.12.003) *Journal of Financial Stability* 8(4), 236–251.
- Boyarchenko, N., Kovner, A. & Shachar, O. (2022). ["It's What You Say and What You Buy: A Holistic Evaluation of the Corporate Credit Facilities."](https://doi.org/10.1016/j.jfineco.2022.03.001) *Journal of Financial Economics* 144(3), 695–731.
- Bruno, V. & Shin, H. S. (2015). ["Cross-Border Banking and Global Liquidity."](https://doi.org/10.1093/restud/rdu042) *Review of Economic Studies* 82(2), 535–564.
- Campbell, J. & Taksler, G. (2003). ["Equity Volatility and Corporate Bond Yields."](https://doi.org/10.1046/j.1540-6261.2003.00607.x) *Journal of Finance* 58(6), 2321–2350.
- Chen, L., Collin-Dufresne, P. & Goldstein, R. (2009). ["On the Relation Between the Credit Spread Puzzle and the Equity Premium Puzzle."](https://doi.org/10.1093/rfs/hhn078) *Review of Financial Studies* 22(9), 3367–3409.
- Chernenko, S., Erel, I. & Prilmeier, R. (2022). ["Why Do Firms Borrow Directly from Nonbanks?"](https://www.nber.org/papers/w26458) *Review of Financial Studies* 35(11), 4902–4947. [[DOI]](https://doi.org/10.1093/rfs/hhac016)
- Collin-Dufresne, P., Goldstein, R. & Martin, J. S. (2001). ["The Determinants of Credit Spread Changes."](https://doi.org/10.1111/0022-1082.00402) *Journal of Finance* 56(6), 2177–2207.
- Coval, J., Jurek, J. & Stafford, E. (2009a). ["The Economics of Structured Finance."](https://doi.org/10.1257/jep.23.1.3) *Journal of Economic Perspectives* 23(1), 3–25.
- Coval, J., Jurek, J. & Stafford, E. (2009b). ["Economic Catastrophe Bonds."](https://doi.org/10.1257/aer.99.3.628) *American Economic Review* 99(3), 628–666.
- Covitz, D., Liang, N. & Suarez, G. (2013). ["The Evolution of a Financial Crisis: Collapse of the Asset-Backed Commercial Paper Market."](https://doi.org/10.1111/jofi.12023) *Journal of Finance* 68(3), 815–848.
- Das, S., Duffie, D., Kapadia, N. & Saita, L. (2007). ["Common Failings: How Corporate Defaults Are Correlated."](https://doi.org/10.1111/j.1540-6261.2007.01202.x) *Journal of Finance* 62(1), 93–117.
- Dickerson, A., Mueller, P. & Robotti, C. (2023). ["Priced Risk in Corporate Bonds."](https://doi.org/10.1016/j.jfineco.2023.103707) *Journal of Financial Economics* 150(2), 103707.
- Dick-Nielsen, J. & Rossi, M. (2019). ["The Cost of Immediacy for Corporate Bonds."](https://doi.org/10.1093/rfs/hhy080) *Review of Financial Studies* 32(1), 1–41.
- Dick-Nielsen, J., Feldhütter, P. & Lando, D. (2012). ["Corporate Bond Liquidity Before and After the Onset of the Subprime Crisis."](https://doi.org/10.1016/j.jfineco.2011.10.009) *Journal of Financial Economics* 103(3), 471–492.
- Drehmann, M., Borio, C. & Tsatsaronis, K. (2012). ["Characterising the Financial Cycle: Don't Lose Sight of the Medium Term!"](https://www.bis.org/publ/work380.htm) BIS Working Paper 380.
- Du, W., Tepper, A. & Verdelhan, A. (2018). ["Deviations from Covered Interest Rate Parity."](https://www.nber.org/papers/w23170) *Journal of Finance* 73(3), 915–957. [[DOI]](https://doi.org/10.1111/jofi.12620)
- Duchin, R., Ozbas, O. & Sensoy, B. (2010). ["Costly External Finance, Corporate Investment, and the Subprime Mortgage Credit Crisis."](https://doi.org/10.1016/j.jfineco.2009.12.008) *Journal of Financial Economics* 97(3), 418–435.
- Duffie, D. (2010). ["Presidential Address: Asset Price Dynamics with Slow-Moving Capital."](https://doi.org/10.1111/j.1540-6261.2010.01569.x) *Journal of Finance* 65(4), 1237–1267.
- Duffie, D. (2020). ["Still the World's Safe Haven? Redesigning the U.S. Treasury Market After the COVID-19 Crisis."](https://www.brookings.edu/wp-content/uploads/2020/05/WP62_Duffie_updated.pdf) Brookings.
- Duffie, D., Eckner, A., Horel, G. & Saita, L. (2009). ["Frailty Correlated Default."](https://doi.org/10.1111/j.1540-6261.2009.01495.x) *Journal of Finance* 64(5), 2089–2123.
- Duffie, D., Gârleanu, N. & Pedersen, L. H. (2005). ["Over-the-Counter Markets."](https://www.nber.org/papers/w10816) *Econometrica* 73(6), 1815–1847. [[DOI]](https://doi.org/10.1111/j.1468-0262.2005.00639.x)
- Duffie, D., Saita, L. & Wang, K. (2007). ["Multi-period Corporate Default Prediction with Stochastic Covariates."](https://doi.org/10.1016/j.jfineco.2005.10.011) *Journal of Financial Economics* 83(3), 635–665.
- Edwards, A., Harris, L. & Piwowar, M. (2007). ["Corporate Bond Market Transaction Costs and Transparency."](https://doi.org/10.1111/j.1540-6261.2007.01240.x) *Journal of Finance* 62(3), 1421–1451.
- Eichengreen, B., Hausmann, R. & Panizza, U. (2003). ["Currency Mismatches, Debt Intolerance and Original Sin."](https://www.nber.org/papers/w10036) NBER Working Paper 10036.
- Ellul, A., Jotikasthira, C. & Lundblad, C. (2011). ["Regulatory Pressure and Fire Sales in the Corporate Bond Market."](https://doi.org/10.1016/j.jfineco.2011.03.020) *Journal of Financial Economics* 101(3), 596–620.
- Elton, E., Gruber, M., Agrawal, D. & Mann, C. (2001). ["Explaining the Rate Spread on Corporate Bonds."](https://doi.org/10.1111/0022-1082.00324) *Journal of Finance* 56(1), 247–277.
- Erel, I., Flanagan, T. & Weisbach, M. (2024). ["Risk-Adjusting the Returns to Private Debt Funds."](https://www.nber.org/papers/w32278) NBER Working Paper 32278.
- Estrella, A. & Mishkin, F. (1998). ["Predicting U.S. Recessions: Financial Variables as Leading Indicators."](https://doi.org/10.1162/003465398557320) *Review of Economics and Statistics* 80(1), 45–61.
- Falato, A., Goldstein, I. & Hortaçsu, A. (2021). ["Financial Fragility in the COVID-19 Crisis: The Case of Investment Funds in Corporate Bond Markets."](https://doi.org/10.1016/j.jmoneco.2021.07.001) *Journal of Monetary Economics* 123, 35–52.
- Fama, E. & French, K. (1989). ["Business Conditions and Expected Returns on Stocks and Bonds."](https://doi.org/10.1016/0304-405X(89)90095-0) *Journal of Financial Economics* 25(1), 23–49.
- Fama, E. & French, K. (1993). ["Common Risk Factors in the Returns on Stocks and Bonds."](https://doi.org/10.1016/0304-405X(93)90023-5) *Journal of Financial Economics* 33(1), 3–56.
- Faust, J., Gilchrist, S., Wright, J. & Zakrajšek, E. (2013). ["Credit Spreads as Predictors of Real-Time Economic Activity: A Bayesian Model-Averaging Approach."](https://doi.org/10.2139/ssrn.2197492) *Review of Economics and Statistics*.
- Feldhütter, P. & Schaefer, S. (2018). ["The Myth of the Credit Spread Puzzle."](https://doi.org/10.1093/rfs/hhy032) *Review of Financial Studies*.
- Feldhütter, P. (2012). ["The Same Bond at Different Prices: Identifying Search Frictions and Selling Pressures."](https://doi.org/10.1093/rfs/hhr093) *Review of Financial Studies* 25(4), 1155–1206.
- Gagnon, J., Raskin, M., Remache, J. & Sack, B. (2011). ["The Financial Market Effects of the Federal Reserve's Large-Scale Asset Purchases."](https://www.ijcb.org/journal/ijcb11q1a1.htm) *International Journal of Central Banking* 7(1), 3–43.
- Geanakoplos, J. (2010). ["The Leverage Cycle."](https://doi.org/10.1086/648285) *NBER Macroeconomics Annual* 24, 1–66.
- Gertler, M. & Karadi, P. (2015). ["Monetary Policy Surprises, Credit Costs, and Economic Activity."](https://doi.org/10.1257/mac.20130329) *American Economic Journal: Macroeconomics* 7(1), 44–76.
- Gertler, M. & Lown, C. (1999). ["The Information in the High-Yield Bond Spread for the Business Cycle."](https://doi.org/10.1093/oxrep/15.3.132) *Oxford Review of Economic Policy* 15(3), 132–150.
- Giesecke, K., Longstaff, F., Schaefer, S. & Strebulaev, I. (2011). ["Corporate Bond Default Risk: A 150-Year Perspective."](https://doi.org/10.1016/j.jfineco.2011.01.011) *Journal of Financial Economics* 102(2), 233–250.
- Gilchrist, S. & Zakrajšek, E. (2012). ["Credit Spreads and Business Cycle Fluctuations."](https://doi.org/10.1257/aer.102.4.1692) *American Economic Review* 102(4), 1692–1720.
- Gilchrist, S., Wei, B., Yue, V. & Zakrajšek, E. (2024). ["The Fed Takes On Corporate Credit Risk: An Analysis of the Efficacy of the SMCCF."](https://doi.org/10.1016/j.jmoneco.2024.103573) *Journal of Monetary Economics* 146, 103573.
- Goldstein, I., Jiang, H. & Ng, D. (2017). ["Investor Flows and Fragility in Corporate Bond Funds."](https://doi.org/10.1016/j.jfineco.2017.09.002) *Journal of Financial Economics* 126(3), 592–613.
- Goldstein, M. & Hotchkiss, E. (2020). ["Providing Liquidity in an Illiquid Market: Dealer Behavior in US Corporate Bonds."](https://doi.org/10.1016/j.jfineco.2019.05.014) *Journal of Financial Economics* 135(1), 16–40.
- Gomes, J. & Schmid, L. (2021). ["Equilibrium Asset Pricing with Leverage and Default."](https://doi.org/10.1111/jofi.12987) *Journal of Finance* 76(2), 977–1018.
- Gorton, G. & Metrick, A. (2012). ["Securitized Banking and the Run on Repo."](https://doi.org/10.1016/j.jfineco.2011.03.016) *Journal of Financial Economics* 104(3), 425–451.
- Gourinchas, P.-O. & Rey, H. (2005). ["From World Banker to World Venture Capitalist: US External Adjustment and the Exorbitant Privilege."](https://www.nber.org/papers/w11563) NBER Working Paper 11563.
- Graham, J., Leary, M. & Roberts, M. (2014). ["How Does Government Borrowing Affect Corporate Financing and Investment?"](https://www.nber.org/papers/w20581) NBER Working Paper 20581.
- Graham, J., Leary, M. & Roberts, M. (2015). ["A Century of Capital Structure: The Leveraging of Corporate America."](https://doi.org/10.1016/j.jfineco.2014.08.005) *Journal of Financial Economics* 118(3), 658–683.
- Greenwood, R. & Hanson, S. (2013). ["Issuer Quality and Corporate Bond Returns."](https://www.nber.org/papers/w17197) *Review of Financial Studies* 26(6), 1483–1525. [[DOI]](https://doi.org/10.1093/rfs/hht028)
- Greenwood, R., Hanson, S. & Stein, J. (2010). ["A Gap-Filling Theory of Corporate Debt Maturity Choice."](https://doi.org/10.1111/j.1540-6261.2010.01559.x) *Journal of Finance* 65(3), 993–1028.
- Greenwood, R., Hanson, S., Shleifer, A. & Sørensen, J. (2022). ["Predictable Financial Crises."](https://doi.org/10.1111/jofi.13105) *Journal of Finance* 77(2), 863–921.
- Haddad, V., Moreira, A. & Muir, T. (2021). ["When Selling Becomes Viral: Disruptions in Debt Markets in the COVID-19 Crisis and the Fed's Response."](https://doi.org/10.1093/rfs/hhaa145) *Review of Financial Studies* 34(11), 5309–5351.
- He, Z. & Krishnamurthy, A. (2013). ["Intermediary Asset Pricing."](https://doi.org/10.1257/aer.103.2.732) *American Economic Review* 103(2), 732–770.
- He, Z., Kelly, B. & Manela, A. (2017). ["Intermediary Asset Pricing: New Evidence from Many Asset Classes."](https://doi.org/10.1016/j.jfineco.2017.08.002) *Journal of Financial Economics* 126(1), 1–35.
- He, Z., Nagel, S. & Song, Z. (2022). ["Treasury Inconvenience Yields during the COVID-19 Crisis."](https://www.nber.org/papers/w27416) *Journal of Financial Economics* 143(1), 57–79. [[DOI]](https://doi.org/10.1016/j.jfineco.2021.06.002)
- Hendershott, T. & Madhavan, A. (2015). ["Click or Call? Auction versus Search in the Over-the-Counter Market."](https://doi.org/10.1111/jofi.12185) *Journal of Finance* 70(1), 419–447.
- Huang, J.-Z. & Huang, M. (2012). ["How Much of the Corporate-Treasury Yield Spread Is Due to Credit Risk?"](https://doi.org/10.1093/rapstu/ras011) *Review of Asset Pricing Studies* 2(2), 153–202.
- Israel, R., Palhares, D. & Richardson, S. (2018). ["Common Factors in Corporate Bond Returns."](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2576784) *Journal of Investment Management* 16(2).
- Ivashina, V. & Scharfstein, D. (2010). ["Bank Lending during the Financial Crisis of 2008."](https://doi.org/10.1016/j.jfineco.2009.12.001) *Journal of Financial Economics* 97(3), 319–338.
- Ivashina, V. & Sun, Z. (2011). ["Institutional Demand Pressure and the Cost of Corporate Loans."](https://doi.org/10.1016/j.jfineco.2010.10.009) *Journal of Financial Economics* 99(3), 500–522.
- Jensen, M. (1986). ["Agency Costs of Free Cash Flow, Corporate Finance, and Takeovers."](https://www.jstor.org/stable/1818789) *American Economic Review* 76(2), 323–329.
- Jiang, E., Matvos, G., Piskorski, T. & Seru, A. (2023). ["Monetary Tightening and U.S. Bank Fragility in 2023."](https://www.nber.org/papers/w31048) NBER Working Paper 31048.
- Jiang, Z., Krishnamurthy, A. & Lustig, H. (2021). ["Foreign Safe Asset Demand and the Dollar Exchange Rate."](https://doi.org/10.1111/jofi.13003) *Journal of Finance* 76(3), 1049–1089.
- Jiang, Z., Lustig, H., Van Nieuwerburgh, S. & Xiaolan, M. (2024). ["The U.S. Public Debt Valuation Puzzle."](https://www.nber.org/papers/w26583) *Econometrica* 92(4), 1309–1347. [[DOI]](https://doi.org/10.3982/ECTA20497)
- Jordà, Ò., Schularick, M. & Taylor, A. (2013). ["When Credit Bites Back."](https://doi.org/10.1111/jmcb.12069) *Journal of Money, Credit and Banking* 45(s2), 3–28.
- Kargar, M., Lester, B., Lindsay, D., Liu, S., Weill, P.-O. & Zúñiga, D. (2021). ["Corporate Bond Liquidity during the COVID-19 Crisis."](https://www.nber.org/papers/w27355) *Review of Financial Studies*.
- Kashyap, A. & Stein, J. (2000). ["What Do a Million Observations on Banks Say About the Transmission of Monetary Policy?"](https://doi.org/10.1257/aer.90.3.407) *American Economic Review* 90(3), 407–428.
- Keim, D. & Stambaugh, R. (1986). ["Predicting Returns in the Stock and Bond Markets."](https://doi.org/10.1016/0304-405X(86)90070-X) *Journal of Financial Economics* 17(2), 357–390.
- Kelly, B., Palhares, D. & Pruitt, S. (2023). ["Modeling Corporate Bond Returns."](https://doi.org/10.1111/jofi.13233) *Journal of Finance* 78(4), 1967–2008.
- Kiyotaki, N. & Moore, J. (1997). ["Credit Cycles."](https://doi.org/10.1086/262072) *Journal of Political Economy* 105(2), 211–248.
- Krishnamurthy, A. & Muir, T. (2025). ["How Credit Cycles across a Financial Crisis."](https://doi.org/10.1111/jofi.13431) *Journal of Finance* 80(3), 1339–1378.
- Krishnamurthy, A. & Vissing-Jorgensen, A. (2011). ["The Effects of Quantitative Easing on Interest Rates."](https://doi.org/10.1353/eca.2011.0019) *Brookings Papers on Economic Activity* 2011(2), 215–287.
- Krishnamurthy, A. & Vissing-Jorgensen, A. (2012). ["The Aggregate Demand for Treasury Debt."](https://doi.org/10.1086/666526) *Journal of Political Economy* 120(2), 233–267.
- Kwan, S. (1996). ["Firm-specific Information and the Correlation between Individual Stocks and Bonds."](https://doi.org/10.1016/0304-405X(95)00836-4) *Journal of Financial Economics* 40(1), 63–80.
- Longstaff, F., Mithal, S. & Neis, E. (2005). ["Corporate Yield Spreads: Default Risk or Liquidity? New Evidence from the Credit Default Swap Market."](https://www.nber.org/papers/w10418) *Journal of Finance* 60(5), 2213–2253. [[DOI]](https://doi.org/10.1111/j.1540-6261.2005.00797.x)
- Longstaff, F., Pan, J., Pedersen, L. H. & Singleton, K. (2011). ["How Sovereign Is Sovereign Credit Risk?"](https://www.nber.org/papers/w13658) *American Economic Journal: Macroeconomics* 3(2), 75–103. [[DOI]](https://doi.org/10.1257/mac.3.2.75)
- López-Salido, D., Stein, J. & Zakrajšek, E. (2017). ["Credit-Market Sentiment and the Business Cycle."](https://doi.org/10.1093/qje/qjx014) *Quarterly Journal of Economics* 132(3), 1373–1426.
- Lown, C. & Morgan, D. (2006). ["The Credit Cycle and the Business Cycle: New Findings Using the Loan Officer Opinion Survey."](https://doi.org/10.1353/mcb.2006.0086) *Journal of Money, Credit and Banking* 38(6), 1575–1597.
- Ma, Y., Xiao, K. & Zeng, Y. (2022). ["Mutual Fund Liquidity Transformation and Reverse Flight to Liquidity."](https://doi.org/10.1093/rfs/hhac007) *Review of Financial Studies* 35(10), 4674–4711.
- Maggiori, M., Neiman, B. & Schreger, J. (2020). ["International Currencies and Capital Allocation."](https://doi.org/10.1086/705688) *Journal of Political Economy* 128(6), 2019–2066.
- Merton, R. (1974). ["On the Pricing of Corporate Debt: The Risk Structure of Interest Rates."](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x) *Journal of Finance* 29(2), 449–470.
- Mian, A. & Sufi, A. (2009). ["The Consequences of Mortgage Credit Expansion: Evidence from the U.S. Mortgage Default Crisis."](https://doi.org/10.1162/qjec.2009.124.4.1449) *Quarterly Journal of Economics* 124(4), 1449–1496.
- Mian, A., Sufi, A. & Verner, E. (2017). ["Household Debt and Business Cycles Worldwide."](https://doi.org/10.1093/qje/qjx017) *Quarterly Journal of Economics* 132(4), 1755–1817.
- Minsky, H. (1992). ["The Financial Instability Hypothesis."](https://www.levyinstitute.org/pubs/wp74.pdf) Levy Institute Working Paper 74.
- Miranda-Agrippino, S. & Rey, H. (2020). ["U.S. Monetary Policy and the Global Financial Cycle."](https://doi.org/10.1093/restud/rdaa019) *Review of Economic Studies* 87(6), 2754–2776.
- Mitchell, M. & Pulvino, T. (2012). ["Arbitrage Crashes and the Speed of Capital."](https://doi.org/10.1016/j.jfineco.2011.09.002) *Journal of Financial Economics* 104(3), 469–490.
- Modigliani, F. & Miller, M. (1958). ["The Cost of Capital, Corporation Finance and the Theory of Investment."](https://www.jstor.org/stable/1809766) *American Economic Review* 48(3), 261–297.
- Mueller, P. (2009). ["Credit Spreads and Real Activity."](https://doi.org/10.2139/ssrn.1105728) Working paper.
- Myers, S. (1977). ["Determinants of Corporate Borrowing."](https://doi.org/10.1016/0304-405X(77)90015-0) *Journal of Financial Economics* 5(2), 147–175.
- O'Hara, M. & Zhou, X. (2021). ["The Electronic Evolution of Corporate Bond Dealers."](https://doi.org/10.1016/j.jfineco.2021.01.001) *Journal of Financial Economics* 140(2), 368–390.
- Philippon, T. (2009). ["The Bond Market's q."](https://doi.org/10.1162/qjec.2009.124.3.1011) *Quarterly Journal of Economics* 124(3), 1011–1056.
- Rey, H. (2015). ["Dilemma not Trilemma: The Global Financial Cycle and Monetary Policy Independence."](https://www.nber.org/papers/w21162) NBER Working Paper 21162.
- Schaefer, S. & Strebulaev, I. (2008). ["Structural Models of Credit Risk Are Useful: Evidence from Hedge Ratios on Corporate Bonds."](https://doi.org/10.1016/j.jfineco.2007.10.006) *Journal of Financial Economics* 90(1), 1–19.
- Schrimpf, A. & Sushko, V. (2019). ["Beyond LIBOR: A Primer on the New Benchmark Rates."](https://www.bis.org/publ/qtrpdf/r_qt1903e.htm) *BIS Quarterly Review*, March 2019.
- Schularick, M. & Taylor, A. (2012). ["Credit Booms Gone Bust: Monetary Policy, Leverage Cycles, and Financial Crises, 1870–2008."](https://doi.org/10.1257/aer.102.2.1029) *American Economic Review* 102(2), 1029–1061.
- Shleifer, A. & Vishny, R. (1997). ["The Limits of Arbitrage."](https://doi.org/10.1111/j.1540-6261.1997.tb03807.x) *Journal of Finance* 52(1), 35–55.
- Vissing-Jorgensen, A. (2021). ["The Treasury Market in Spring 2020 and the Response of the Federal Reserve."](https://doi.org/10.1016/j.jmoneco.2021.10.007) *Journal of Monetary Economics* 124, 19–47.
- Welch, I. & Goyal, A. (2008). ["A Comprehensive Look at the Empirical Performance of Equity Premium Prediction."](https://doi.org/10.1093/rfs/hhm014) *Review of Financial Studies* 21(4), 1455–1508.

## Data and official sources

- Cambridge Associates. [Do the Recent Bankruptcies of First Brands and Tricolor Suggest Trouble Ahead in Private Credit?](https://www.cambridgeassociates.com/insight/do-the-recent-bankruptcies-of-first-brands-and-tricolor-suggest-trouble-ahead-in-private-credit/) — A practitioner review, from a firm that advises private-market investors.
- Federal Reserve. [Financial Stability Report, May 2026](https://www.federalreserve.gov/publications/2026-may-financial-stability-report-overview.htm). — Official assessment of valuations, leverage and funding.
- Federal Reserve. [Senior Loan Officer Opinion Survey](https://www.federalreserve.gov/data/sloos.htm). — Lending standards.
- Federal Reserve. ["Updating the Recession Risk and the Excess Bond Premium."](https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html) FEDS Notes, with the [data file](https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv). — Source of the GZ and EBP series.
- Federal Reserve Banks of New York and Dallas. [Announcement of a private-credit survey pilot, August 2026](https://www.newyorkfed.org/newsevents/news/markets/2026/20260805). — Direct-lending market size and the data gap.
- FRED. [Federal Reserve Economic Data](https://fred.stlouisfed.org/) and [ALFRED](https://alfred.stlouisfed.org/). — Macro series, including vintages.
- Kenneth R. French. [Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html). — Equity market factor returns.
- SIFMA. [Research Quarterly: Fixed Income Outstanding, 2Q26](https://www.sifma.org/wp-content/uploads/2026/06/SIFMA-Research-Quarterly-Fixed-Income-O-2Q26.pdf). — Outstanding amounts by asset class, from a trade association.

# Appendix A: Concepts and prerequisites {#appendix-a}

The entries follow dependency order. Each gives the idea, a definition, its use in this chapter and a further source.

| Concept | Used in | Entry |
|---|---|---|
| Option-adjusted spread | §1, §7, §8 | [A.1](#a1) |
| Spread duration and DTS | §7 | [A.2](#a2) |
| Hazard rate and loss given default | §7, §8 | [A.3](#a3) |
| Risk-neutral and real-world probability | §7, §11 | [A.4](#a4) |
| Merton model and distance to default | §1, §11 | [A.5](#a5) |
| Credit default swap and the CDS-bond basis | §2, §8 | [A.6](#a6) |
| Repo and haircuts | §2, §5, §9, §12 | [A.7](#a7) |
| Securitization, tranching and overcollateralization | §2, §4 | [A.8](#a8) |
| Convenience yield | §5 | [A.9](#a9) |
| Covered interest parity and the cross-currency basis | §6 | [A.10](#a10) |
| Excess bond premium | §8, §10 | [A.11](#a11) |
| Newey-West standard errors | §10, §11 | [A.12](#a12) |
| ROC curve and AUC | §10 | [A.13](#a13) |
| Quantile regression and growth at risk | §8, §10 | [A.14](#a14) |
| Real-time data and vintages | §8, §13 | [A.15](#a15) |

## A.1 Option-adjusted spread {#a1}

**Idea.** Many corporate bonds are callable, so the borrower holds an option against the investor. A raw yield spread mixes credit compensation with the cost of this option. The option-adjusted spread (OAS) removes the option's estimated value.

**Definition.** OAS is the constant $x$ added to every rate on simulated interest-rate paths so that the average discounted cash flow, given the option's exercise rule, equals the market price.

**Use here.** Index spreads in §1, §7 and §8 are usually OAS. The result depends on the rate model and the volatility assumption.

**Where to go deeper.** §8 of [Bonds and Bond Markets](bond_markets.html).

## A.2 Spread duration and duration times spread {#a2}

**Idea.** Spread duration measures price sensitivity to the credit spread, holding the Treasury curve fixed. DTS scales this sensitivity by the spread level because wider spreads tend to move by more in absolute terms.

**Definition.** $D_s = -(1/P)\,\partial P/\partial s$. DTS equals $D_s \times s$. If $\Delta s/s$ has similar volatility across bonds, then the return volatility from spread changes is proportional to DTS.

**Use here.** §7.2 uses these terms for breakeven widening and scenario losses. A callable bond's spread duration can differ from its rate duration.

**Where to go deeper.** [Ben Dor et al. (2007)](https://doi.org/10.3905/jpm.2007.674795){target="_blank"}.

## A.3 Hazard rate and loss given default {#a3}

**Idea.** A hazard rate is the default rate conditional on survival so far. Loss given default (LGD) is the fraction of the claim lost when default occurs.

**Definition.** With constant hazard $\lambda$, survival to time $t$ has probability $e^{-\lambda t}$. For small $\lambda$, the annual default probability $p$ is close to $\lambda$. Annual expected loss is about $L = p \times \mathrm{LGD}$. The reduced-form approximation $s \approx \lambda \times \mathrm{LGD}$ uses a risk-neutral $\lambda$, which includes risk compensation.

**Use here.** §7 uses $L$ in the excess-return identity, and §8.6 notes that LGD rises in default waves.

**Where to go deeper.** [Duffie, Saita & Wang (2007)](https://doi.org/10.1016/j.jfineco.2005.10.011){target="_blank"}.

## A.4 Risk-neutral and real-world probability {#a4}

**Idea.** Market prices weight outcomes by both their likelihood and how costly they are for investors. Risk-neutral probabilities are the weights that make discounted expected payoffs equal prices. They exceed real-world default probabilities when investors dislike default states.

**Definition.** A price equals $e^{-rT}\mathbb{E}^{Q}[X]$, where $Q$ is the risk-neutral measure. Real-world probabilities $P$ describe event frequencies. The Merton column in Table 13 reports $Q$ probabilities, so it exceeds historical default frequencies.

**Use here.** §7 and §11. The gap explains why a spread-implied default probability overstates the expected default frequency.

**Where to go deeper.** Appendix A of [Bonds and Bond Markets](bond_markets.html).

## A.5 Merton model and distance to default {#a5}

**Idea.** A firm with debt due at a future date defaults if its assets are worth less than the debt on that date.

**Definition.** Equations in §11.1 price equity as a call option. Distance to default measures how many standard deviations the expected log asset value lies above the default point: $\mathrm{DD} = [\ln(V/F) + (\mu - \sigma_V^2/2)T]/(\sigma_V\sqrt{T})$, where $\mu$ is the asset's expected return. Real-world default probability equals $\Phi(-\mathrm{DD})$ under the model's assumptions.

**Use here.** §7, §10 (via the EBP's default measure) and §11.

**Where to go deeper.** [Merton (1974)](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x){target="_blank"}, [Schaefer & Strebulaev (2008)](https://doi.org/10.1016/j.jfineco.2007.10.006){target="_blank"}.

## A.6 Credit default swap and the CDS-bond basis {#a6}

**Idea.** A CDS is insurance-like protection on a borrower. The buyer pays a periodic premium, and the seller pays the loss if a defined credit event occurs. It separates credit exposure from funding a bond.

**Definition.** Without frictions, a CDS spread approximately equals a floating-rate bond's par spread over the risk-free floating rate. The basis equals CDS spread minus bond spread. A negative basis means the bond offers more spread than the CDS costs. An investor can buy the bond and buy protection, but the trade needs funding and balance sheet.

**Use here.** §2, §7 and §8. The basis widened in 2008 and 2020 when financing costs rose.

**Where to go deeper.** [Longstaff, Mithal & Neis (2005)](https://doi.org/10.1111/j.1540-6261.2005.00797.x){target="_blank"}.

## A.7 Repo and haircuts {#a7}

**Idea.** Repo is a short-term loan backed by a security. The borrower sells the security with an agreement to repurchase it later at a higher price.

**Definition.** A haircut $\kappa$ means a security worth $P$ supports a loan of $P(1-\kappa)$. A borrower's maximum leverage on that security is about $1/\kappa$. Raising the haircut from 2% to 10% lowers maximum leverage from 50 to 10, so a levered holder must sell or add capital.

**Use here.** §2, §5, §9 and §12 use haircuts to explain forced sales.

**Where to go deeper.** [Gorton & Metrick (2012)](https://doi.org/10.1016/j.jfineco.2011.03.016){target="_blank"}.

## A.8 Securitization, tranching and overcollateralization {#a8}

**Idea.** A pool of loans pays investors in priority order. Senior tranches are paid first, and equity bears the first losses.

**Definition.** A tranche with attachment $a$ and detachment $b$ has loss $\min(\max(\ell-a,0),b-a)/(b-a)$ for pool loss fraction $\ell$. An overcollateralization test compares pool par with outstanding tranche par. If it fails, cash diverts from junior holders to senior ones.

**Use here.** §2 and §4 use these tests to explain CLO behavior. Senior tranche risk depends strongly on default correlation.

**Where to go deeper.** [Coval, Jurek & Stafford (2009a)](https://doi.org/10.1257/jep.23.1.3){target="_blank"}.

## A.9 Convenience yield {#a9}

**Idea.** Investors accept a lower yield on assets valued for safety, liquidity or collateral use.

**Definition.** Measured as the difference between a comparable asset's yield and the Treasury yield, after adjusting for default risk as far as data allow. No single measure is exact.

**Use here.** §5 explains why spreads to Treasuries can change when Treasury convenience changes.

**Where to go deeper.** [Krishnamurthy & Vissing-Jorgensen (2012)](https://doi.org/10.1086/666526){target="_blank"}.

## A.10 Covered interest parity and the cross-currency basis {#a10}

**Idea.** Borrowing dollars directly should cost the same as borrowing euros and exchanging them into dollars with a forward contract fixing the rate back.

**Definition.** Let $S$ and $G$ be the spot and one-year forward exchange rates, each in foreign currency per dollar, and let $r_{\mathrm{USD}}$ and $r_f$ be the one-year interest rates. Parity requires $1+r_{\mathrm{USD}} = (S/G)(1+r_f)$. The right side converts one dollar into foreign currency, invests it at $r_f$, and converts back at the forward rate. The basis $b$ is the amount added to $r_f$ so that $1+r_{\mathrm{USD}} = (S/G)(1+r_f+b)$. With a negative basis, a party that lends dollars through the swap earns more than $r_{\mathrm{USD}}$, and a party that obtains dollars through the swap pays more.

**Use here.** §6.3 uses this to compute hedged foreign yields.

**Where to go deeper.** [Du, Tepper & Verdelhan (2018)](https://www.nber.org/papers/w23170){target="_blank"}.

## A.11 Excess bond premium {#a11}

**Idea.** Remove the part of a bond spread predicted by default risk and bond features. The remainder is a measure of the market price of bearing corporate credit risk.

**Definition.** Regress log bond spreads on a firm's distance to default and bond characteristics (duration, amount outstanding, coupon, age, callability). Predicted spreads include a correction for error variance. The EBP is the average GZ spread minus the average predicted spread.

**Use here.** §8 and §10. Its value depends on the regression sample and specification. Published histories may change as data are re-estimated, so it can have look-ahead in historical tests.

**Where to go deeper.** [Gilchrist & Zakrajšek (2012)](https://doi.org/10.1257/aer.102.4.1692){target="_blank"}.

## A.12 Newey-West standard errors {#a12}

**Idea.** Overlapping 12-month returns are serially correlated, which makes ordinary standard errors too small.

**Definition.** A heteroskedasticity-and-autocorrelation-consistent covariance estimator weights sample autocovariances up to a lag $m$ with weights $1-k/(m+1)$. This chapter uses $m=18$ for 12-month growth regressions, and comparable lags for other horizons.

**Use here.** §10 and §11. Newey-West corrections do not create independent recessions, so episode counts are still reported.

**Where to go deeper.** [Foundations of Econometrics](econometrics_foundations.html).

## A.13 ROC curve and AUC {#a13}

**Idea.** A classifier produces a score. The ROC curve shows the trade-off between true and false alarms across all thresholds.

**Definition.** AUC equals the probability that a randomly chosen positive case has a higher score than a randomly chosen negative case, with ties counted as half. An AUC of 0.5 means no ranking information.

**Use here.** Table 10. AUC does not measure calibration, and a small number of episodes gives it wide uncertainty.

**Where to go deeper.** [Classifying Market Regimes](regime_classification.html).

## A.14 Quantile regression and growth at risk {#a14}

**Idea.** A regression can model a chosen part of a distribution, such as the 5th percentile of growth, rather than its mean.

**Definition.** A quantile regression at level $\tau$ minimizes $\sum_t \rho_\tau(y_t-x_t'\beta)$, where $\rho_\tau(u) = u(\tau-\mathbf{1}_{u<0})$. "Growth at risk" reports a low conditional growth quantile.

**Use here.** §8 and §10 cite the result that financial conditions affect the lower tail of growth more than its upper tail.

**Where to go deeper.** [Adrian, Boyarchenko & Giannone (2019)](https://doi.org/10.1257/aer.20161923){target="_blank"}.

## A.15 Real-time data and vintages {#a15}

**Idea.** A published series can change after its first release. A backtest must use what was known on each date.

**Definition.** A vintage is the full history of a series as published on one date. For an observation $x_t$ and a decision date $d$, a real-time study uses the value of $x_t$ in the latest vintage published on or before $d$.

**Use here.** §8 and §13. ALFRED stores vintages for many FRED series. The EBP and the NFCI need particular care, because new data can change their earlier values.

**Where to go deeper.** [ALFRED](https://alfred.stlouisfed.org/){target="_blank"}.

## Subject index {#subject-index}

- Banks and bank lending: [§3.1](#3-structure), [§4.1](#4-participants), [§8.3](#8-dashboard).
- Breakeven widening and carry: [§7.2](#7-spreads).
- CDS: [§2](#2-instruments), [§8.2](#8-dashboard), [A.6](#a6).
- CLOs and securitization: [§2](#2-instruments), [§3.1](#3-structure), [§4.5](#4-participants), [A.8](#a8).
- Credit cycle: [§9](#9-credit-cycle), [§14](#14-synthesis).
- Credit spread puzzle: [§7.1](#7-spreads).
- Credit booms and crises: [§9.4](#9-credit-cycle).
- Cross-currency basis and hedged yield: [§6.3](#6-international), [A.10](#a10).
- Dealers and market making: [§3.2](#3-structure), [§4.2](#4-participants).
- Defaults and recovery: [§8.6](#8-dashboard), [A.3](#a3).
- Equity relation and hedge ratio: [§11](#11-equities), [A.5](#a5).
- Excess bond premium: [§8.2](#8-dashboard), [§10](#10-business-cycle), [A.11](#a11).
- Fed facilities: [§4.9](#4-participants), [§12](#12-episodes).
- Foreign holders and the dollar: [§4.8](#4-participants), [§6](#6-international).
- Government debt: [§5](#5-government-corporate).
- Implementation and look-ahead: [§13.2](#13-use).
- Lending standards: [§8.3](#8-dashboard), [§10.5](#10-business-cycle).
- Private credit: [§4.6](#4-participants).
- Ratings and fallen angels: [§3.3](#3-structure).
- Recession classification: [§10.3](#10-business-cycle), [A.13](#a13).

---

These documents were generated in whole or in part with the help of a large language model.
Dedicated to the public domain under the [CC0 1.0 Universal Public Domain Dedication](https://creativecommons.org/publicdomain/zero/1.0/).

[Index](index.html) · [Source](https://github.com/rmahfoud/quant-research)
