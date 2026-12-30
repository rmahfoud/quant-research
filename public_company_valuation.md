---
pagetitle: "Public Company Valuation"
description: "Public-company valuation from financial statements, with worked models, professional practices, and limits of inference for individual investors."
keywords: ["equity valuation", "discounted cash flow", "financial statements", "reverse DCF", "residual income"]
author: "Robert Mahfoud"
lang: en
---

# Public Company Valuation
### Financial statements, valuation models, and decisions with incomplete information

---

```{=html}
<aside class="abstract">
```

# Abstract {#abstract}

```{=latex}
\begin{chapterabstract}
```

Public-company valuation produces a conditional estimate of shareholder value from future cash distributions, required investment, and competing financial claims. Public disclosures can constrain those estimates, but they cannot determine future competition, capital allocation, or required returns. A useful valuation therefore states its assumptions and tests how the conclusion changes when they change. The precision of the arithmetic does not establish the precision of the estimate.

Cash-flow, dividend, and residual-income models can describe the same economic claim when financing, accounting, and terminal assumptions agree. Market multiples provide a comparison with other traded claims, while asset valuations and decision trees address different evidence and business conditions. Growth requires investment, and its value depends on the return earned on that investment. Accounting profit, operating cash flow, and cash available to shareholders therefore require explicit reconciliation. Employee awards, leases, acquisitions, and financing needs can materially change per-share value.

A fictional industrial company illustrates the full calculation. Its base assumptions produce 16.15 dollars per share, while coherent downside and upside scenarios produce 7.09 and 24.40. Terminal operations account for 76.1% of base enterprise value. These figures show how long-run assumptions can dominate a detailed near-term forecast. Reverse valuation identifies the operating requirements consistent with a price under other fixed assumptions, but it cannot uniquely recover market beliefs.

Professional practice combines financial reconstruction, operating forecasts, valuation comparisons, and a decision process. Surveys document these methods without proving their investment superiority. An individual practitioner can reproduce much of this discipline with public filings and a compact model. The recommended process maintains dated sources, conditional ranges, financing scenarios, and explicit reasons to revise the thesis. A trade additionally requires a suitable horizon, feasible funding, and portfolio risk controls. A valuation range can remain too uncertain to justify a position.

```{=latex}
\end{chapterabstract}
```

```{=html}
</aside>
```

## How to read this

This chapter develops an estimate of the value of common shares from public information. The main setting is a listed operating company reporting under US generally accepted accounting principles (GAAP). International Financial Reporting Standards (IFRS), financial institutions, and special situations require adjustments discussed below. All numerical companies, rates, and prices are fictional illustrations, not current market observations. Source verification date: October 20, 2026.

Sections 1–3 explain the economic claim, accounting inputs, and forecasts. Sections 4–6 compare methods and construct a complete numerical valuation. Sections 7–9 cover professional workflow, sector adjustments, and limits of inference. Section 10 gives a decision procedure. A Literature section and the References follow it. The body does not depend on the Literature section, so a reader can skip it. The concepts appendix supplies prerequisites. A practitioner with limited time can start with Sections 2, 6, 7, and 10, then return to the derivations.

**Objectives.** Reconstruct usable financial statements, connect growth to reinvestment, select a model, reconcile enterprise and equity value, and document a range of conditional estimates. Separate an estimate of value from a forecast of price and from a trading decision.

**Evidence labels.** **[Fact]** identifies an established result or replicated observation. **[Practice]** identifies a professional convention, which need not have public performance evidence. **[Contested]** identifies a claim with unresolved disagreement about magnitude, robustness, or cause. **[Hypothesis]** identifies a proposed explanation that evidence has not established. Mathematical identities require stated assumptions rather than an empirical label.

**Notation.** Money quantities refer to the whole company unless a per-share label appears. Rates are annual decimals in equations and percentages in prose. Cash flows occur at year-end. Annual discrete periods need no money-market day-count convention. One basis point is 0.01 percentage point.

```{=latex}
\newpage
```

| Symbol | Meaning |
|---|---|
| $t,T$ | Forecast year and final explicit forecast year |
| $S_t,v_0$ | Market share price at time $t$ and estimated value per share today |
| $V_t,E_t$ | Operating enterprise value and common equity value at time $t$ |
| $C,D,L,N$ | Excess cash plus separately valued nonoperating assets, debt, other senior claims, and share count |
| $D_T$ | Debt payable at terminal liquidation |
| $R_t,m_t,\tau_t$ | Revenue, operating margin, and operating cash tax rate |
| $\tau$ | Tax rate applicable to the interest deduction in WACC |
| $A_t$ | After-tax operating profit, also called NOPAT |
| $I_t,K_t$ | Net operating reinvestment and invested operating capital |
| $F_t,F^e_t,d_t$ | Free cash flow to firm, free cash flow to equity, net owner distributions |
| $k,k_e,k_d,r$ | WACC, cost of equity, pretax cost of debt, risk-free rate |
| $g,q,b$ | Profit growth rate, return on new invested capital, reinvestment fraction |
| $TV_T$ | Terminal enterprise value at year $T$ |
| $B_t,NI_t,RI_t$ | Common book equity, net income, residual income |
| $\beta,ERP,w_e,w_d$ | Equity beta, equity risk premium, equity and debt weights |
| $\pi_j,v_j$ | Assessed probability and conditional per-share value in scenario $j$ |

Appendix entries define their additional local symbols where they appear.

## Table of contents

- [Abstract](#abstract)
- [1. Value, price, and ownership](#ownership)
- [2. Reading and rebuilding the financial statements](#statements)
- [3. Forecasting with incomplete information](#forecasting)
- [4. Valuation methods and their equivalences](#methods)
- [5. Discount rates and terminal economics](#terminal)
- [6. A complete worked valuation](#worked)
- [7. Professional practice and an individual workflow](#workflow)
- [8. Sector adaptations and recurring errors](#sectors)
- [9. Limits of knowledge and evaluation](#limits)
- [10. Synthesis and implementation roadmap](#synthesis)
- [Literature](#literature)
- [References](#bibliography)
- [Concepts and prerequisites](#concepts)
- [Subject index](#subject-index)

---

## 1. Value, price, and ownership {#ownership}

### 1.1 The economic claim

A common share gives its owner a residual claim on a business. Employees, suppliers, tax authorities, and creditors receive payments before common shareholders can receive the remainder. Shareholders can receive dividends, sell shares into repurchases, or sell to another owner. A sale transfers the claim. It does not itself create additional cash within the company.

An estimate of intrinsic value states what those future benefits are worth under specified assumptions about operations, financing, and risk. Market price is the amount at which a transaction occurs. A target price is a forecast of a future transaction price. These quantities answer different questions. A target can use a future earnings multiple even when the analyst's intrinsic valuation uses discounted cash flow.

The starting principle is time value. If a certain payment of 110 arrives in one year and the relevant one-year rate is 10%, 100 today compounds to that payment. Its present value is therefore 110 divided by 1.10. Risky payments require a risk adjustment as well as a time adjustment. A conventional discounted cash flow (DCF) model puts that adjustment into a required return, while using probability-weighted cash flows in the numerator.

For a business whose free cash flow to all capital providers in year $t$ is $F_t$, a constant-rate finite-horizon representation is

$$
V_0=\sum_{t=1}^{T}\frac{F_t}{(1+k)^t}+\frac{TV_T}{(1+k)^T}. \tag{1}
$$

The discount rate $k$ must correspond to the risk and financing assumptions of those cash flows. Terminal value $TV_T$ represents operations after year $T$. Equation (1) does not establish the forecasts or the appropriate rate. It organizes them. When risk or leverage changes substantially over time, period-specific discount factors replace the constant power.

Three ideas organize the chapter. First, the ownership claim determines which cash flow and discount rate belong together. Second, growth creates value only through cash generation after the investment needed to produce it. Third, an estimate combines observations and assumptions, so its precision depends on evidence about the inputs.

### 1.2 Enterprise value and common equity value

**Operating enterprise value** is the value of the operating business available to its capital providers. **Common equity value** is the remainder attributable to common shareholders after recognizing financing and nonoperating assets. In a simplified company,

$$
E_0=V_0+C-D-L,\qquad v_0=E_0/N. \tag{2}
$$

Here $C$ includes only excess cash and separately valued nonoperating assets. Required operating cash stays within the operating model. Debt $D$ and other claims $L$ need economic values consistent with the scenario. In an ordinary solvent company, book debt may approximate market debt. Distressed debt can differ materially.

The reconciliation must also address preferred shares, noncontrolling interests, pension deficits, leases, and employee equity awards when relevant. A consolidated operating forecast includes the earnings of partly owned subsidiaries. Subtracting the value of their noncontrolling interests then removes the part that common shareholders of the parent do not own. Subtracting the accounting balance automatically may misstate that claim.

Published enterprise-value statistics often include all reported cash and use vendor-specific definitions of debt. An analyst's operating valuation can therefore differ from a vendor's enterprise value without an arithmetic error. Record the definition before comparing multiples.

### 1.3 The development of the methods

Present-value models make future distributions explicit. Cash-flow models reorganize those distributions around operating performance and financing. Accounting-based models use book capital and profits in excess of a required return. Relative valuation uses observed prices of other claims to infer a price for the subject claim. These approaches differ in which variables the analyst forecasts most directly.

The historical shift toward cash-flow analysis clarified the role of investment, but did not remove estimation problems. Forecasting distant cash flows can require more unsupported detail than forecasting near-term earnings and book equity. A comparison of finite-horizon dividend, cash-flow, and earnings implementations tests the forecasts that each one uses. It leaves the underlying present-value identities intact. Section 4 explains the assumptions under which the representations agree.

A valuation process distinguishes the purpose of the valuation from the selection of the model. Professional labels do not guarantee a model is suitable for a particular company. The economic claim and available evidence determine that choice.

```{=latex}
\begin{samepage}
```

> ### §1 Key takeaways
>
> 1. Common shareholders own the cash remaining after other claims.
> 2. Operating enterprise value and common equity value require an explicit reconciliation.
> 3. Intrinsic value, market price, and target price have different meanings.
> 4. A DCF makes assumptions calculable but does not verify them.
> 5. Different valuation representations can describe the same economic claim.

```{=latex}
\end{samepage}
```

## 2. Reading and rebuilding the financial statements {#statements}

### 2.1 The source hierarchy

A valuation begins with a dated record of evidence. For a US issuer, the annual report on Form 10-K provides audited statements and notes. Quarterly reports on Form 10-Q update them. Current reports, earnings releases, proxy statements, and investor presentations add events, management forecasts, compensation terms, and operating measures. Foreign issuers may use Form 20-F and Form 6-K.

**[Practice]** Use filings as the reference for reported accounts, then use presentations and calls to understand the operating drivers. An audit gives assurance about financial reporting within its scope. It does not validate a growth forecast or establish realizable asset values. Management guidance is an attributed forecast, even when a manager states it confidently.

Free structured data can reduce transcription work. The [SEC's EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces){target="_blank"} expose submission histories and extracted XBRL facts without authentication. XBRL is the tagging format attached to financial disclosures. A tag identifies an accounting concept, but its context still includes the period, units, entity, and sometimes a segment. Custom tags and changed presentations require inspection of the original filing.

A minimum source register has five fields: item, reporting period, public availability date, filing location, and transformation. For example, a revenue figure for the year ending December 31 becomes usable only when the company publishes it. A historical test that assigns it to December 31 uses information before investors received it.

### 2.2 Connect the statements before forecasting

The income statement measures performance over a period. The balance sheet measures assets and claims at a date. The cash-flow statement explains changes in cash over a period. The equity statement explains changes attributable to earnings, distributions, issuance, and other adjustments. Each contains information the others cannot replace.

Accrual accounting recognizes some revenue before cash collection and some expenses before or after cash payment. A sale of 100 on credit raises revenue and receivables by 100 before any collection. Inventory purchases consume cash before the company recognizes cost of goods sold. Depreciation allocates an earlier capital expenditure across accounting periods. These timing differences explain why net income and operating cash flow differ.

For valuation, **net operating working capital** includes operating current assets less operating current liabilities, excluding cash and financing debt. An increase requires additional cash investment. Supplier credit and customer prepayments reduce the investment requirement, but obligations to deliver products remain. A company that grows through advance customer payments can release cash while growing and consume cash when growth slows.

Reconstruct at least several annual periods and recent quarters when available. The appropriate history length depends on the business cycle and available disclosures. A cyclical business needs enough history to include weak demand and normal demand. A newly listed company may provide less history, which warrants wider assumptions rather than invented observations.

### 2.3 Normalize without deleting the cost of doing business

**Normalization** estimates sustainable operating performance by separating accounting timing, unusual events, and activities outside the forecasted business. Every adjustment needs a reconciliation to reported results. Keep reported, management-adjusted, and analyst-adjusted measures in separate columns.

Regulatory staff guidance on non-GAAP measures addresses misleading adjustments and presentation. Compliance alone does not make an adjusted measure economically suitable for valuation. A company can incur different restructuring programs every year. Removing every program would omit a recurring expected cost.

A finite legal settlement may justify removing its expense from future operating margins while retaining the unpaid settlement as a cash claim. A plant closure can reduce future costs, but its severance and remediation payments still reduce value. A realized gain from selling an investment belongs outside recurring operating income. Its cash proceeds must appear only once in the reconciliation.

Table 1 separates common observations from the additional assumptions they require.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<0.30\textheight
\newpage
\fi
```

*Table 1. Reported quantities do not uniquely determine valuation inputs.*

| Observation | Missing economic quantity | Practical treatment |
|---|---|---|
| Total capital expenditure | Maintenance versus growth spending | Forecast total spending and test alternative replacement needs |
| Stock compensation expense | Cost of future grants and existing awards | Choose a consistent cash-equivalent or dilution treatment |
| Adjusted operating earnings | Sustainable recurring expenses | Reconcile every exclusion and restore recurring costs |
| Large cash balance | Cash available for distribution | Deduct operating needs, restrictions, and relevant transfer costs |
| Rising receivables | Collection quality and timing | Compare collections, aging disclosures, and revenue growth |
| Acquisition-driven sales growth | Organic growth and purchase cost | Separate acquired revenue and include future acquisition investment |


### 2.4 Dilution and leases require consistent accounting

Stock-based compensation transfers part of the business to employees. Adding it back to operating cash flow does not remove that economic cost. Two internally consistent approaches are possible. Treat future compensation as a cash-equivalent operating expense and avoid counting the same future grants again as dilution. Alternatively, forecast the grants and their dilution explicitly while reflecting the cash that the company retains. Existing awards still require a separate treatment under either approach.

Using reported diluted earnings-per-share share counts mechanically can be inadequate. Those counts are period averages and apply accounting rules for dilutive securities. Per-share valuation concerns claims outstanding at the valuation date. Options can have economic value even when accounting rules exclude them from diluted earnings per share. A simplified model can deduct their estimated value from equity and divide by basic shares, while more detailed models track exercise and proceeds.

Lease treatment must match the cash-flow definition. If the forecast keeps lease payments as operating cash costs, subtracting the entire lease liability again can double count those payments. If the model treats leases as financing, it must adjust earnings, reinvestment, debt, and discount-rate inputs consistently. Comparing companies under different accounting regimes requires particular care because their reported operating profit and cash-flow classifications can differ.

```{=latex}
\begin{samepage}
```

> ### §2 Key takeaways
>
> 1. A source register records when information became publicly usable.
> 2. Profit, cash flow, and balance-sheet changes measure different quantities.
> 3. Recurring restructuring and employee compensation remain economic costs.
> 4. Working capital can consume cash even when reported earnings rise.
> 5. Accounting adjustments must remain consistent across cash flows and claims.

```{=latex}
\end{samepage}
```

## 3. Forecasting with incomplete information {#forecasting}

### 3.1 Forecast a small number of operating causes

A forecast becomes inspectable when it links revenue to quantities a business can produce and sell. For a manufacturer, forecast units and realized price by segment. For a subscription business, forecast paying customers and revenue per customer. For a retailer, forecast stores, sales per store, and new-store ramp-up. The required detail depends on disclosures. Unsupported segment detail creates additional assumptions without additional evidence.

A growth estimate should pass capacity and market-share checks. If a business currently sells 10% of a market growing at 3%, revenue growth of 15% for 10 years implies substantial share gains. The ratio of its revenue to market revenue grows by $(1.15/1.03)^{10}$, or about three times. The analyst must explain how share rises toward 30%, including customer acquisition, competitor responses, and required capacity.

Operating margin is operating profit divided by revenue. Forecast the causes of margin changes: pricing, product mix, input costs, utilization, and operating expenses. Holding every cost at a constant revenue percentage assumes constant margins. Forecasting all expenses as fixed assumes indefinite operating leverage. Neither assumption fits every business.

**[Practice]** Build a base case from explicit operational drivers, then construct downside and upside cases by changing related drivers together. A demand shortfall may lower utilization, reduce margin, increase inventory, and raise financing needs. A model that changes revenue alone understates those connected effects.

### 3.2 Reinvestment connects earnings to cash

After-tax operating profit $A_t$, also called net operating profit after tax (NOPAT), starts from revenue $R_t$, operating margin $m_t$, and an operating cash tax rate $\tau_t$:

$$
A_t=R_t m_t(1-\tau_t),\qquad F_t=A_t-I_t. \tag{3}
$$

Net operating reinvestment $I_t$ equals capital expenditure less depreciation, plus the increase in operating working capital, with other operating investments added when the accounting treatment requires them. Equation (3) treats tax as a proportion of operating profit. Loss carryforwards, limits on deductions, and jurisdictional differences can require a separate tax schedule.

The formula removes investment because capital providers cannot receive cash that the business needs to spend. It adds back depreciation within net reinvestment because that expense is an accounting allocation. The replacement investment may exceed depreciation when equipment prices rise or useful lives prove shorter than the accounts assume.

Return on invested capital (ROIC) compares operating profit after tax with invested operating capital. Historical ROIC can use average capital. For growth, the relevant quantity is the return on new investment, denoted $q$. A mature business with an old, depreciated asset base may report high historical ROIC while new plants earn much less.

Suppose an investment $I_t$ creates additional annual operating profit $A_{t+1}-A_t=qI_t$. For positive current profit $A_t$ and nonzero incremental return $q$, define the reinvestment fraction as $b=I_t/A_t$. Dividing the profit increase by current profit gives

$$
g=\frac{A_{t+1}-A_t}{A_t}=qb,\qquad b=g/q. \tag{4}
$$

If $q=0$, investment produces no profit growth in this model, and $g/q$ cannot determine reinvestment. This derivation assumes stable incremental returns, a one-period investment-to-profit relation, and no separate source of profit growth. Price increases, spare capacity, or margin recovery can generate growth without this immediate investment relation during a transition. A perpetual forecast cannot rely indefinitely on a finite reserve of unused capacity.

### 3.3 An assumption register

A useful model distinguishes four input classes. Reported facts come from filings. Derived quantities follow from a documented calculation. Forecast assumptions require a rationale. Unknown quantities remain unknown and enter sensitivity analysis or a decision to abstain.

An assumption register might record terminal margin as 16%, a range of 12–18%, peer history as its evidence, and sustained pricing pressure as a reason to revise it. The range records the analyst's judgments about plausible margins. Its endpoints have no stated probability until a distribution and calibration method exist.

Management guidance can provide a near-term reference, but it does not establish a long-run distribution. Analyst consensus provides another forecast for comparison. Several analysts can share the same management guidance or model template. Their agreement then contains less independent evidence than the number of estimates suggests.

**Recommendation.** Spend research effort on the inputs that combine high valuation sensitivity with plausible additional evidence. If changing tax timing barely changes value but terminal margin changes it by 40%, another hour of margin research has a clearer purpose. If no public evidence can discriminate among margin scenarios, preserve the range rather than narrow it through additional decimal places.

### 3.4 Financing constrains the forecast

A company can have a profitable long-run plan and run out of cash before executing it. Forecast cash balances, debt maturities, interest, covenant requirements, and equity issuance when liquidity is material. A covenant is a contractual financing condition. Breaching it can change creditor rights or financing availability.

A forecast that funds a cash deficit through new shares must specify the issue price or a range of issue prices. Raising 100 at 10 per share creates 10 shares. Raising the same amount at 5 creates 20. The original shareholders own a smaller fraction in the second case. The value per existing share also depends on the proceeds and the investment those proceeds fund. Forecasting only enterprise value misses the allocation between existing and new shareholders.

```{=latex}
\begin{samepage}
```

> ### §3 Key takeaways
>
> 1. Revenue assumptions require quantity, price, and capacity checks.
> 2. Operating profit becomes distributable cash only after reinvestment.
> 3. Returns on new investment can differ from historical ROIC.
> 4. A judgment range becomes probabilistic only through additional assumptions.
> 5. Financing needs can change existing shareholders' participation in future value.

```{=latex}
\end{samepage}
```

## 4. Valuation methods and their equivalences {#methods}

The methods below share an economic objective but differ in forecasting burden. Each entry states its idea, definition, assumptions, strengths, weaknesses, implementation cost, robustness, failure modes, and preferred setting. Computational cost is usually negligible for a single company. Data reconciliation and forecast justification consume most of the work.

### 4.1 Free cash flow to the firm

**Idea.** Value the operations before dividing their value among financing claims.

**Definition.** Forecast free cash flow to the firm (FCFF), $F_t$, using Equation (3), discount it at the weighted average cost of capital (WACC), and apply Equation (2).

**Assumptions.** Operating cash flows exclude financing payments. WACC reflects the financing policy, cash-flow risk, and currency. A constant WACC approximates those relationships over the forecast. Major changes in leverage can make that approximation unsuitable.

**Strengths.** FCFF exposes revenue, margins, taxes, and reinvestment separately. It supports comparisons of operating scenarios without first choosing dividend policy.

**Weaknesses.** Much of the estimate can depend on post-forecast operations. Cash-flow classification can require extensive accounting adjustments.

**Cost.** Build operating schedules and a separate claim reconciliation. A compact model may need only several drivers, but complex issuers need segment and financing schedules.

**Robustness.** Near-term cash flows can be well constrained by contracts and disclosures. Long-run competitive returns usually remain uncertain.

**Failure modes.** Discounting after-interest cash flow at WACC counts debt costs twice. Growing cash flow without funding new capacity overstates distributions. Adding all cash despite operational requirements overstates equity value.

**When preferred.** Use FCFF for an operating business with interpretable reinvestment and a manageable financing policy. It is the main method in Section 6.

### 4.2 Equity cash flow and dividends

**Idea.** Value the cash attributable to equity holders after financing payments.

**Definition.** Free cash flow to equity (FCFE), $F^e_t$, subtracts after-tax interest from FCFF and adds net borrowing, under the same tax and financing conventions. Discount FCFE at the cost of equity $k_e$. A dividend-discount model discounts owner distributions $d_t$ instead. At the aggregate equity level, distributions can include dividends plus repurchases less equity issuance.

**Assumptions.** Financing and distributions follow an explicit policy. Retained cash eventually benefits shareholders. A dividend-only per-share model must handle changing share counts consistently and cannot also add total repurchases to the same per-share dividend stream.

**Strengths.** The method directly estimates the shareholder claim. It can fit financial institutions whose funding is part of operations.

**Weaknesses.** Borrowing and payout choices can obscure operating performance. Low current dividends reveal little about capacity to distribute cash later.

**Cost.** Forecast debt issuance, repayment, and distributions alongside operating results. Costs rise when financing changes sharply.

**Robustness.** Regulated or established payout policies can help constrain near-term distributions. Policies can change during stress.

**Failure modes.** Treating new borrowing as a recurring benefit without eventual debt consequences inflates value. Treating all FCFE as immediately distributed while also accumulating it as cash counts it twice.

**When preferred.** Use FCFE when financing needs can be forecast reliably. Use dividends when distributions track sustainable capacity and regulation or policy provides useful constraints.

### 4.3 Residual income and economic profit

**Idea.** Start with capital already recorded and add the value of earnings above the required return on that capital.

**Definition.** Common book equity $B_t$ follows clean-surplus accounting when its change equals net income $NI_t$ less net distributions $d_t$. Define residual income $RI_t$ as profit after charging the required return on beginning book equity:

$$
B_t=B_{t-1}+NI_t-d_t,\qquad RI_t=NI_t-k_e B_{t-1}. \tag{5}
$$

Substitute $d_t=NI_t+B_{t-1}-B_t$ into a dividend valuation. The discounted book-value terms cancel across consecutive years. With a finite horizon and terminal equity value $E_T$, the result is

$$
E_0=B_0+\sum_{t=1}^{T}\frac{RI_t}{(1+k_e)^t}
+\frac{E_T-B_T}{(1+k_e)^T}. \tag{6}
$$

Thus book equity is a starting accounting quantity, and future residual income explains the excess or shortfall in economic value. At a finite horizon, the terminal term vanishes only if terminal equity value equals terminal book equity. An infinite-horizon version instead requires the discounted difference to approach zero, as Appendix A.3 specifies.

**Assumptions.** Earnings and book equity must reconcile. Items recognized directly in equity require adjustments, and the terminal residual must remain consistent with the distribution model.

**Strengths.** The method uses near-term earnings and book capital explicitly. It can remain informative when free cash flow is negative because investment is high.

**Weaknesses.** Impairments, omitted internally developed assets, and inconsistent accounting can distort book capital and earnings.

**Cost.** Reconcile equity changes and estimate sustainable profitability relative to the equity charge.

**Robustness.** Changing accounting recognition can shift value between initial book equity and residual income without changing total value, if all future effects adjust consistently. Truncated forecasts rarely preserve that consistency automatically.

**Failure modes.** Using reported earnings with an independently adjusted book value can break Equation (5). Setting terminal residual income to zero prematurely assumes excess returns disappear immediately.

**When preferred.** Use it for businesses where book capital and profitability provide useful information, including some banks. Use it as an accounting-based check on a DCF when reinvestment dominates near-term cash flow.

An enterprise version starts with operating invested capital $K_0$ and discounts economic profit $A_t-kK_{t-1}$. It agrees with FCFF only when invested capital, reinvestment, discounting, and terminal assumptions reconcile. The labels “economic value added” and “residual income” can refer to different operating or equity quantities. Inspect the capital charge before using them interchangeably.

### 4.4 Comparable-company and transaction multiples

**Idea.** Infer a value from the prices paid for similar financial claims.

**Definition.** Multiply a selected earnings, revenue, cash-flow, or asset measure by a comparable ratio. Price-to-earnings (P/E) pairs common equity value with common earnings. Enterprise value to earnings before interest, tax, depreciation, and amortization (EV/EBITDA) pairs operating value with a pre-financing measure.

**Assumptions.** Peers have comparable growth, returns on capital, risk, accounting, and measurement periods. Their prices provide a relevant reference. Identical industry codes do not establish those conditions.

**Strengths.** Multiples reveal how the market currently prices related businesses. They provide an interpretable check on extreme DCF assumptions.

**Weaknesses.** Every peer can share the same pricing error. A peer multiple transfers that error to the subject company.

**Cost.** Calculation is short. Selecting peers, normalizing accounts, and aligning fiscal periods can require substantial work.

**Robustness.** Medians reduce the effect of extreme positive ratios but cannot repair a mismatched peer group. Negative or near-zero denominators make some ratios unusable.

**Failure modes.** A low trailing P/E at peak cyclical earnings can imply a high multiple of normal earnings. EV/EBITDA overlooks capital expenditure and working capital. Transaction prices may include control, synergies, financing conditions, and deal-specific competition that a minority share does not provide.

**When preferred.** Use trading multiples as a market cross-check or an explicit relative-price thesis. Use transaction multiples only when the deal economics fit the valuation purpose.

A justified multiple can also come from fundamentals. Under perpetual stable growth, Equation (4) implies

$$
\frac{V_0}{A_1}=\frac{1-g/q}{k-g}. \tag{7}
$$

At $g=3\%$, $q=12\%$, and $k=9\%$, the ratio is 12.5 times next-year after-tax operating profit. The same growth with $q=6\%$ gives 8.33 times. Growth alone cannot justify a multiple. The investment needed to produce it changes the cash available to owners.

### 4.5 Net assets, liquidation, and sum of the parts

**Idea.** Value identifiable assets or distinct businesses separately, then recognize the liabilities and costs associated with realizing their value.

**Definition.** Net asset value sums realizable asset values and subtracts obligations. Liquidation value includes disposal discounts, taxes, closure expenses, and timing. A sum-of-the-parts valuation adds segment operating values and nonoperating assets, then subtracts corporate costs and common financing claims.

**Assumptions.** Asset values are observable or reasonably estimable. Separation is operationally and legally possible when the investment thesis requires it.

**Strengths.** These methods can reveal value obscured by consolidated accounts. They fit real estate, investment holdings, and businesses with distinct segments.

**Weaknesses.** Common expenses, tax consequences, and intersegment dependencies can be difficult to allocate. Marketable assets need not be distributable to minority shareholders.

**Cost.** Asset-by-asset or segment research can exceed the cost of a consolidated DCF.

**Robustness.** Listed investments supply observable reference prices. Specialized equipment and intangible assets may have little reliable resale evidence.

**Failure modes.** Book value is not a liquidation estimate. Adding segment values without corporate expenses overstates the total. Adding a separate “brand value” to a DCF that already includes brand-supported earnings counts the same benefits twice.

**When preferred.** Use net assets when asset realization is the relevant source of distributions. Use sum of the parts when segments have different economics and sufficient disclosures.

### 4.6 Contingent claims and decision trees

**Idea.** Value outcomes that depend on discrete events or management's future choices.

**Definition.** A decision tree follows outcomes, conditional probabilities, future funding, and payoffs. An option model values a right to expand, delay, or abandon under a specified stochastic process. Equity also has a limited-liability payoff: in a simplified liquidation at time $T$, it receives $\max(V_T-D_T,0)$.

**Assumptions.** The analyst must specify event probabilities, decision rules, funding terms, and dependencies. Market option formulas require stronger assumptions about trading and hedging than most corporate projects satisfy.

**Strengths.** The method represents failure, rescue financing, and abandonment explicitly.

**Weaknesses.** Probabilities and strategic choices may have little observable support. Additional model detail can create unwarranted precision.

**Cost.** Mapping events and financing terms usually dominates calculation time.

**Robustness.** Results are sensitive to event dependencies and dilution in adverse outcomes.

**Failure modes.** Adding an option premium when the base DCF already includes the corresponding expansion benefits double counts them. Replacing risk-neutral probabilities with subjective success probabilities requires a corresponding risk adjustment to discounting or payoffs.

**When preferred.** Use explicit scenarios for biotechnology milestones, commodity development, litigation, and distress. Use a formal option model only when its assumptions improve the analysis.

### 4.7 Relationships and method selection

Table 2 distinguishes identities from cross-checks. Agreement among several models is informative only to the extent that they use independent evidence.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<0.30\textheight
\newpage
\fi
```

*Table 2. Equivalence depends on consistent assumptions.*

| Relationship | Status | Required condition |
|---|---|---|
| FCFF less net financial claims equals equity value | Exact within a consistent model | Same cash flows, risk, financing, and asset definitions |
| Dividends and residual income give the same value | Algebraic identity | Clean surplus and consistent terminal treatment |
| Economic profit and FCFF give the same value | Algebraic identity | Capital accumulation and terminal values reconcile |
| A terminal multiple and a perpetual DCF agree | Conditional equivalence | Multiple encodes the same growth, investment, and risk |
| Peer and DCF values are close | Cross-check | No identity requires agreement |
| Book value bounds the share price from below | Generally invalid | Realization and claim conditions may prevent recovery |


The practical comparison is the evidence burden, summarized in Table 3. These assessments compare implementation requirements. They provide no evidence that one method earns higher investment returns.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<0.28\textheight
\newpage
\fi
```

*Table 3. Model choice follows the quantity that public evidence can constrain.*

| Method | Primary evidence | Main sensitivity | Useful setting |
|---|---|---|---|
| FCFF | Operating drivers and investment | Long-run margins and returns | Nonfinancial operations |
| FCFE or dividends | Equity funding and payout capacity | Financing policy | Explicit capital constraints |
| Residual income | Book equity and earnings quality | Persistence of excess returns | Informative accounting capital |
| Multiples | Comparable prices and normalized metrics | Peer selection | Relative valuation |
| Assets or parts | Asset prices and segment economics | Realization costs | Holdings and separable assets |
| Decision trees | Events, probabilities, funding terms | Failure and dilution | Discrete outcomes |


```{=latex}
\begin{samepage}
```

> ### §4 Key takeaways
>
> 1. FCFF and FCFE require different discount rates because they value different claims.
> 2. Residual income reorganizes distributions through an accounting identity.
> 3. Multiples contain assumptions about growth, risk, and investment.
> 4. Asset values require realization costs and shareholder access to proceeds.
> 5. Several models using the same forecasts provide limited independent confirmation.

```{=latex}
\end{samepage}
```

## 5. Discount rates and terminal economics {#terminal}

### 5.1 Match the rate to the claim

A discount rate expresses compensation for time and risk within a valuation model. An analyst commonly estimates the cost of equity through the capital asset pricing model (CAPM):

$$
k_e=r+\beta ERP,\qquad k=w_e k_e+w_d k_d(1-\tau). \tag{8}
$$

The risk-free rate $r$ matches the cash-flow currency and relevant horizon. Equity beta $\beta$ measures exposure to market returns, and $ERP$ is the expected equity market premium over the risk-free rate. Debt cost $k_d$ is the current marginal borrowing cost. The market-value financing weights $w_e$ and $w_d$ sum to one in this two-claim example. The tax adjustment assumes interest deductions have value at rate $\tau$.

**[Practice]** CAPM supplies a reproducible rate estimate, but its inputs remain estimates. Historical beta depends on the benchmark, sample, frequency, and leverage. An industry beta can reduce dependence on one company's noisy history, provided the analyst adjusts for financing and business differences. A corporate hurdle rate can exceed estimated market cost of capital. That hurdle expresses an investment policy and should not automatically become a claim about market value.

Surveys of chief financial officers record corporate finance practice ([Graham & Harvey, 2001](https://scholars.duke.edu/publication/774079){target="_blank"}). Such evidence supports statements about corporate methods, not their accuracy in valuing listed shares. Managerial rules continue to differ from theoretical prescriptions ([Graham, 2022](https://www.nber.org/papers/w29841){target="_blank"}). These surveys establish adoption rates rather than valuation accuracy.

Currency and inflation must match. Nominal dollar cash flows require a nominal dollar rate. A real model removes inflation from both cash flows and rates. Valuing foreign revenue with a domestic rate while ignoring exchange-rate and country exposure can create an inconsistent estimate. Company domicile alone does not identify the currency risk of its operations.

### 5.2 Avoid counting the same risk twice

Expected cash flow already incorporates scenario probabilities. If a project pays 200 with probability one-half and zero otherwise, its expected payment is 100. Discounting 100 may still require a market risk premium because the outcome can covary with investors' other wealth. Reducing it again solely for the same 50% failure probability duplicates the expected-loss adjustment.

An arbitrary high discount rate does not represent every kind of uncertainty well. A near-term binary legal loss, permanent dilution, and ordinary market covariance affect value through different mechanisms. Explicit scenarios make the first two visible. A risk premium addresses priced risk under the chosen asset-pricing model. Their separation will remain imperfect when public information is limited.

**Recommendation.** State the rate range and its construction. Show a second analysis using a personal required return if that is useful for a purchase decision. Label it as an investor-specific threshold rather than presenting both analyses as the same market valuation.

### 5.3 Derive terminal value from sustainable operations

For cash flow growing at constant rate $g$, the post-horizon value is a geometric series. Its first payment arrives in year $T+1$. For annual rates $k>-1$ and $g>-1$, the series converges when $k>g$. Summing it gives

$$
TV_T=\frac{F_{T+1}}{k-g}
=\frac{A_{T+1}(1-g/q)}{k-g}. \tag{9}
$$

The second equality uses Equation (4) and assumes stable operating profitability and return on new capital.

A terminal growth rate must fit the currency's long-run inflation and the company's eventual scale. A company cannot outgrow its relevant economy indefinitely while remaining a bounded share of that economy. A negative rate can fit a declining business, but a finite asset-life model may describe its closure and liabilities more clearly.

Terminal assumptions should describe the same business. A mature company's growth, margin, financing, reinvestment, and risk need to converge together. Extending a forecast from five years to 10 does not solve this problem if the extra years contain unsupported extrapolation. A longer period is useful when it describes a justified transition, such as capacity coming online or margins declining toward competitive levels.

If $q=k>0$ and the analyst holds next-year profit fixed, Equation (9) reduces to $TV_T=A_{T+1}/k$. Higher perpetual growth requires exactly enough additional investment to offset its cash-flow benefit. If $q>k$, growth adds value under these assumptions. If $q<k$, additional investment reduces value. The comparison holds next-year profit, discount rate, and incremental return fixed. Changing those quantities can change the effect of growth on value.

### 5.4 Terminal dominance as a diagnostic

A high terminal-value share means that distant operations account for much of today's estimate. It is mathematically normal for a durable business with a short explicit forecast. It also directs attention toward the least observable assumptions. Reporting only a narrow discount-rate sensitivity table can miss larger uncertainty in long-run margin or investment returns.

An exit multiple replaces the perpetual-growth expression with an assumed future market price. That can suit a forecast of sale proceeds. It still requires evidence for the multiple. Derive the implied growth and reinvestment assumptions when possible. Using today's peer multiple in year 10 assumes future pricing conditions resemble today's, even if the company changes substantially.

```{=latex}
\begin{samepage}
```

> ### §5 Key takeaways
>
> 1. Cash-flow currency, inflation, financing, and discount rate must agree.
> 2. CAPM estimates depend on choices that public data do not uniquely settle.
> 3. Expected failure losses and market risk premiums require distinct treatment.
> 4. Terminal growth requires investment and a sustainable return on new capital.
> 5. Terminal-value dominance directs research toward long-run operating assumptions.

```{=latex}
\end{samepage}
```

## 6. A complete worked valuation {#worked}

### 6.1 Reconstruct the starting year

Consider a fictional industrial company, Example Components. All monetary quantities are millions of nominal dollars except per-share values. The company has 100 million shares, 200 of debt, and 50 of excess cash. It has no leases, noncontrolling interests, preferred shares, or employee awards in this illustration. Debt's economic value equals 200. Operating expenses include all employee compensation in cash.

The starting income statement has revenue of 1,000, cash operating expenses of 810, and depreciation of 30. Operating profit is therefore 160. Interest is 12, pretax income is 148, and tax at 25% is 37. Net income is 111. For valuation, after-tax operating profit is $160(1-0.25)=120$, because financing interest does not enter FCFF.

Suppose starting-year working capital rises by 9 and capital expenditure is 50. Operating cash flow under this illustration's classification is $111+30-9=132$. Cash flow after capital expenditure is 82. Adding after-tax interest of 9 recovers FCFF of 91. The operating calculation agrees: $120+30-50-9=91$. This reconciliation catches the common error of treating operating cash flow less capital expenditure as unlevered cash flow without adjustments.

### 6.2 Forecast operations and investment

Assume revenue grows 6% annually for five years, operating margin stays at 16%, and operating tax remains 25%. Capital expenditure equals 5% of revenue and depreciation equals 3%. Operating working capital equals 15% of revenue, so investment in working capital is 15% of the annual revenue increase. The illustration stipulates these assumptions without fitting them to a real company.

For year one, revenue is 1,060. After-tax operating profit is $1{,}060\times0.16\times0.75=127.2$. Capital expenditure is 53, depreciation is 31.8, and additional working capital is 9. Net reinvestment is $53-31.8+9=30.2$. FCFF is $127.2-30.2=97$.

Table 4 applies the same rules to each explicit year.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<0.20\textheight
\newpage
\fi
```

*Table 4. Fictional operating forecast in millions of dollars. Rounding occurs only for display.*

| Year | Revenue | NOPAT | Net reinvestment | FCFF |
|---|---:|---:|---:|---:|
| 1 | 1,060.00 | 127.20 | 30.20 | 97.00 |
| 2 | 1,123.60 | 134.83 | 32.01 | 102.82 |
| 3 | 1,191.02 | 142.92 | 33.93 | 108.99 |
| 4 | 1,262.48 | 151.50 | 35.97 | 115.53 |
| 5 | 1,338.23 | 160.59 | 38.13 | 122.46 |


The explicit forecast implies relatively high incremental returns. For example, the increase from year-one to year-two NOPAT is 7.632. Relative to year-one reinvestment of 30.2, that is about 25.3%. A real analysis would seek evidence for such productivity. Year-five reinvestment of 38.127 supports the assumed year-six profit increase of 4.818, implying an incremental return of about 12.64%. Investment from year six onward earns the terminal 12% return. These abrupt transitions simplify the forecast. A longer transition schedule would be preferable if public evidence supported it.

### 6.3 Calculate terminal and equity value

Set WACC to 9%, terminal growth to 3%, and terminal return on new capital to 12%. The terminal reinvestment fraction is $0.03/0.12=25\%$. Year-six NOPAT is $160.587\times1.03=165.405$. Terminal FCFF is therefore about $165.405\times0.75=124.054$.

Terminal value at year five is $124.054/(0.09-0.03)=2{,}067.57$. Discounting it five years gives 1,343.77 today. The present value of the five explicit cash flows is 421.13. Enterprise value is 1,764.90, and equity value is $1{,}764.90+50-200=1{,}614.90$. Dividing by 100 million shares gives 16.15 dollars per share.

Terminal operations account for 76.1% of enterprise value. A reader should therefore examine the 12% return on new capital and 3% perpetual growth at least as carefully as the first-year revenue forecast. The displayed 16.15 is an arithmetic output, not evidence that value is known to the nearest cent.

### 6.4 Sensitivities and coherent scenarios

A two-input sensitivity table changes selected assumptions while holding the rest fixed. Table 5 varies WACC and terminal growth. Each growth change also changes reinvestment through $b=g/q$, with terminal return on capital fixed at 12%. Holding terminal cash flow constant while changing growth would answer a different question.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<0.16\textheight
\newpage
\fi
```

*Table 5. Value per share in dollars under controlled input changes.*

| WACC | Growth 2% | Growth 3% | Growth 4% |
|---|---:|---:|---:|
| 8% | 18.31 | 19.71 | 21.77 |
| 9% | 15.38 | 16.15 | 17.18 |
| 10% | 13.19 | 13.60 | 14.12 |


A scenario changes related business assumptions together. Table 6 retains the explicit capital expenditure, depreciation, and working-capital rules but varies growth, margins, risk, and terminal returns. The rates are illustrative judgments. Their combination does not claim that every business downturn raises its WACC by the same amount.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<0.23\textheight
\newpage
\fi
```

*Table 6. Conditional valuations without assigned probabilities.*

| Input or result | Downside | Base | Upside |
|---|---:|---:|---:|
| Five-year revenue growth | 2% | 6% | 9% |
| Operating margin | 12% | 16% | 18% |
| WACC | 10% | 9% | 8.5% |
| Terminal growth | 2% | 3% | 3% |
| Terminal return on new capital | 8% | 12% | 15% |
| Value per share | 7.09 | 16.15 | 24.40 |


The 7.09–24.40 range is a set of scenarios. It carries no coverage probability or guarantee about future values or market prices. An explicit financing crisis could produce a lower value. The calculation currently assumes the company can fund operations in each scenario.

Assigning probabilities would require another judgment. For per-share scenario values $v_j$ and nonnegative weights $\pi_j$ that sum to one, a weighted summary is $\sum_j\pi_jv_j$. Scenario values that use different discount rates also contain different risk adjustments. Their weighted average is a decision summary, not automatically a market-consistent contingent-claim price. A fully specified pricing model must keep outcome probabilities and discounting consistent.

### 6.5 Reverse valuation

A **reverse DCF** fixes market price and solves for an assumption that reproduces it. Suppose the fictional stock trades at 16 dollars. Market equity value is 1,600 and implied operating enterprise value is $1{,}600+200-50=1{,}750$. Holding all base-case assumptions except operating margin fixed, the required margin is about 15.87% throughout the forecast and terminal period.

The calculation does not identify the market's actual margin forecast. Higher growth with a lower margin, lower discount rates, or different capital efficiency can produce the same price. One observed price cannot identify several unknown parameters. The result is a conditional statement: under these other assumptions, price is consistent with a margin of 15.87%.

An investor forecasting 16% margin has little disagreement with this conditional interpretation of price. An investor forecasting 20% needs evidence for the difference and for its persistence. The reverse calculation connects an estimate above market price to a specific operating disagreement that later reports can test.

### 6.6 Cross-checks and reproducibility

Year-one depreciation is 31.8 and operating profit is 169.6, so EBITDA is 201.4. The base DCF implies enterprise value of about 8.76 times year-one EBITDA. It also implies equity value of about 13.65 times year-one earnings if interest stays at 12 and the tax rate stays at 25%. These are consequences of this forecast. A peer median of 11 times EBITDA would require investigation of differences in growth, capital intensity, risk, and market pricing before substituting it.

The companion [calculation script](https://github.com/rmahfoud/quant-research/blob/master/figures/valuation_worked_numbers.py){target="_blank"} reproduces the forecast, sensitivities, scenarios, and reverse margin. It contains no market-data dependency. The calculations deliberately preserve separate operating assumptions, financing claims, and share count so a practitioner can change one convention and trace its effects.

```{=latex}
\begin{samepage}
```

> ### §6 Key takeaways
>
> 1. Income-statement and cash-flow calculations should reconcile before forecasting.
> 2. The base illustration produces 16.15 per share under explicit assumptions.
> 3. Terminal operations account for 76.1% of the example's enterprise value.
> 4. Coherent business scenarios span a wider range than the base arithmetic suggests.
> 5. Reverse valuation identifies requirements conditional on the other model inputs.

```{=latex}
\end{samepage}
```

## 7. Professional practice and an individual workflow {#workflow}

### 7.1 Evidence about professional methods

Professional analysts use both present-value methods and market multiples. A survey of valuation practice with 1,980 completed questionnaires supports the coexistence of methods ([Pinto, Robinson & Stowe, 2019](https://onlinelibrary.wiley.com/doi/10.1002/rfe.1040){target="_blank"}). It does not establish that the most frequently selected model produces the best forecasts or investment returns.

Survey and interview evidence on sell-side analysts shows that their activity includes information gathering and relationships as well as modeling ([Brown, Call, Clement & Sharp, 2015](https://onlinelibrary.wiley.com/doi/abs/10.1111/1475-679X.12067){target="_blank"}). A research report is the visible output of a broader process. Access to management can clarify operating details, but it also creates dependence on the source whose claims the analyst must evaluate.

**[Practice]** A typical fundamental workflow combines historical accounts, operating forecasts, a valuation range, comparisons with expectations, and a written investment thesis. The exact emphasis differs by mandate. A sell-side analyst may publish earnings estimates and a 12-month target. A long-horizon investor may emphasize durable cash generation. An event-focused trader may emphasize the next information release and how positions respond to it. An investment banker may value control or transaction synergies. These are different tasks even when all use a spreadsheet called a valuation model.

### 7.2 What an individual can reproduce

An individual can reproduce source reconciliation, scenario analysis, claim matching, and an assumption register without a large data budget. Filings, company presentations, competitor disclosures, and public industry statistics often support those tasks. A spreadsheet is sufficient for a small coverage list. More automation helps only after the analyst has verified the meaning of the inputs.

Paid services can reduce time spent collecting consensus estimates, historical disclosures, and corporate actions. They do not resolve future competition or management decisions. Historical consensus snapshots also differ from today's estimates for past periods. A backtest needs the former if it claims to reproduce what an investor could have known.

A resource-constrained practitioner can narrow the coverage universe to businesses with understandable economics and adequate disclosures. This choice reduces research burden. It does not guarantee excess returns. Small or neglected companies can combine less analyst attention with higher spreads, weaker governance, and less reliable reporting.

### 7.3 A repeatable research procedure

**Recommendation.** Use the following sequence for a first operating-company model.

1. Specify the valuation date, currency, ownership claim, and intended holding horizon. Record market price and financing claims as of that date.
2. Read the business description, segment notes, risk disclosures, debt notes, cash-flow statement, and compensation disclosures. Record unresolved items before forecasting.
3. Rebuild historical revenue, margins, taxes, investment, and share counts. Reconcile profit to cash and financing changes.
4. Select a small set of operating drivers. Document their sources, ranges, and reasons for change.
5. Choose a primary valuation model and one complementary check. For an industrial issuer, use FCFF and normalized peer multiples. For a bank, consider residual income and price-to-tangible-book comparisons.
6. Forecast adverse operations and funding needs. Verify whether existing shareholders retain their claim without new financing.
7. Compute sensitivities and reverse valuation. Identify the operating assumptions on which the thesis differs from the price-consistent case.
8. Write the decision memo before deciding a position. Record expected information releases, invalidation conditions, and the next review date.

The memo should state the current price, base valuation, conditional range, key assumptions, and major omitted risks. It should distinguish a price below the estimate from an investable opportunity. A useful disagreement might concern customer retention, normalized commodity margins, or capital expenditure needed to maintain revenue. “The multiple should return to its average” leaves the economic mechanism unspecified.

### 7.4 Catalysts, horizon, and risk

A **catalyst** is an event that may change information, distributions, or investor demand. Examples include earnings, debt refinancing, a disposal, a regulatory ruling, or completion of a capacity expansion. A catalyst can reveal adverse information as readily as favorable information. The relevant forecast is the event outcome relative to expectations, not the existence of the date itself.

A discount to estimated value does not determine a return horizon. If a share rises from 60 to 100 with no dividends, the annualized return is about 66.7% over one year, 18.6% over three years, or 7.6% over seven years. The same endpoint can be attractive or inadequate relative to a required return depending on timing and risk. This illustration holds the endpoint fixed and ignores taxes and transaction costs.

**[Practice]** A margin of safety is a purchase discount to a stated valuation benchmark. At price 12 and estimated value 16, the discount to value is 25%, while the upside relative to price is 33.3%. These percentages have different denominators. Neither measures the probability of a loss. A fixed 25% discount can be inadequate for a fragile company and unnecessary for a narrow, well-supported range, depending on the investor's objective.

Position size requires portfolio and loss information beyond standalone value. Correlated exposures can make several apparently different companies fail together. A short position also introduces borrow availability, financing cost, recall risk, and potentially unbounded loss. A high valuation alone does not establish a short trade. The collection's [Portfolio Construction](portfolio_construction.html) develops allocation and estimation risk separately.

### 7.5 Updating without rewriting history

Keep dated model versions. When new results arrive, attribute the change to new operating evidence, changed financing, discount rates, or corrected modeling errors. A price decline alone supplies new price information but does not prove that the operating forecast improved.

Record forecast errors at the driver level. Revenue can meet the forecast while cash conversion disappoints. Earnings can beat through a temporary tax benefit while underlying demand weakens. Updating only the target price discards information about which assumptions performed poorly.

```{=latex}
\begin{samepage}
```

> ### §7 Key takeaways
>
> 1. Surveys describe professional usage without establishing investment superiority.
> 2. Individual investors can reproduce source discipline and scenario analysis with public data.
> 3. A trading thesis needs a horizon and a view about expectations as well as value.
> 4. Margin of safety measures a valuation discount and supplies no loss probability.
> 5. Dated forecasts allow later evaluation of reasoning and revisions.

```{=latex}
\end{samepage}
```

## 8. Sector adaptations and recurring errors {#sectors}

### 8.1 Financial institutions

Banks use financing as part of their operating activity. Deposits fund assets that earn interest, so treating all deposits as ordinary corporate debt in an industrial FCFF model can be uninformative. Equity distributions depend on asset quality, funding cost, and regulatory capital. For these reasons, equity-based methods often fit these firms better.

For a bank, forecast net interest income, fees, operating costs, credit losses, and required capital. Growth in lending can require retained equity even when accounting earnings are positive. Residual income can connect book equity to profitability, but loan-loss estimates and securities marks determine whether the book measure is informative. A low price-to-book ratio can reflect expected losses or returns below the cost of equity.

Insurance requires a related but distinct model. Premium receipts precede uncertain claims, sometimes by years. Reserve adequacy, underwriting results, investment income, and capital requirements constrain distributions. Treating the investment portfolio as freely distributable cash overlooks the liabilities it supports.

### 8.2 Real estate and finite-life assets

Real estate valuation can use property cash flows, capitalization rates, and net asset value. A capitalization rate divides stabilized annual property operating income by property value. It is not interchangeable with a DCF discount rate because growth and future investment affect the relationship.

Funds from operations (FFO) is an industry convention ([Nareit definition](https://www.reit.com/glossary/funds-operation-ffo){target="_blank"}). Nareit is an industry association, so its definition states the measure and provides no independent evidence of valuation performance. FFO adjusts accounting earnings for specified real estate items, but it does not equal cash available after every maintenance cost. Adjusted FFO measures require checking company-specific deductions for recurring capital spending, leasing commissions, and tenant improvements.

A mine, oil field, patent, or concession may have a finite economic life. Forecast production or revenue over that life, include closure or restoration obligations, and value residual assets explicitly. Applying a positive perpetual growth rate to an exhaustible asset requires an additional reinvestment strategy and the cost of obtaining replacement assets.

### 8.3 Cyclicals and commodity producers

A cyclical producer's current margin can reflect temporary scarcity or excess capacity. Normalize volumes, prices, and costs across a relevant cycle rather than extrapolating the latest year. Historical averages also require judgment because technology, market structure, and capital intensity can change.

A scenario should connect commodity prices with costs, capital spending, working capital, and debt capacity. Low prices may reduce operating cash flow while refinancing becomes harder. A “normal” valuation can coexist with a near-term financing failure. The operating recovery must occur soon enough for the original equity holders to benefit.

### 8.4 Software, intangible investment, and early losses

Research, software development, and customer acquisition can create future benefits while appearing partly as current expenses. An analyst can capitalize selected spending analytically and amortize it over an estimated benefit period. That changes measured profit and invested capital. It does not create cash. A DCF that already forecasts the spending and its benefits should not receive an additional asset-value increment for the same spending.

For subscription businesses, examine retention, pricing, gross margin, sales efficiency, stock compensation, and the investment required to serve new customers. A lifetime-value calculation extrapolates customer contribution beyond the observed period. It becomes unreliable if retention deteriorates, acquisition channels saturate, or cohorts differ. Revenue multiples require separate assumptions about the margins and investment that sales will support.

Negative current earnings do not make valuation impossible. Forecast the path to sustainable cash flow and the financing required to reach it. If no public evidence bounds that path, a wide scenario range or a decision to abstain is more defensible than selecting a precise revenue multiple.

### 8.5 Distress and shareholder access

Distressed equity depends on recoveries and financing priority. An ordinary DCF can produce a negative equity residual after subtracting debt even when operating value is positive. That outcome requires a distress model because limited-liability shares cannot have a negative market price. Restructuring may preserve the operating business while cancelling existing equity.

A holding company can own valuable investments while minority shareholders lack a reliable path to distributions. Taxes, cross-holdings, governance, and capital allocation can explain part of a discount to asset value. Applying an arbitrary “holding-company discount” without identifying these mechanisms substitutes a convention for analysis.

Table 7 collects errors that recur across sectors.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<0.35\textheight
\newpage
\fi
```

*Table 7. Accounting and forecasting consistency checks.*

| Error | Why it changes value | Corrective check |
|---|---|---|
| Forecast EPS as distributable cash | Omits investment and financing needs | Reconcile earnings to equity cash flow |
| Count buybacks as value creation automatically | Repurchase price and funding matter | Track cash, share count, and value per share together |
| Remove acquisition costs but keep acquired growth | Omits the cost of expansion | Include acquisition investment or forecast organic growth |
| Use the current tax benefit forever | Loss offsets or credits can expire | Model taxable income and benefit consumption |
| Compare trailing and forward multiples | Denominators describe different periods | Align fiscal calendars and estimate dates |
| Count an asset and its earnings separately | Counts the same benefits twice | Mark each asset as operating or separately valued |
| Assume depreciation equals maintenance spending | Historical cost and useful life can mislead | Test replacement spending explicitly |


```{=latex}
\begin{samepage}
```

> ### §8 Key takeaways
>
> 1. Financial institutions require explicit capital and loss assumptions.
> 2. FFO and EBITDA do not deduct all investment required by owners.
> 3. Finite-life assets need depletion and closure forecasts.
> 4. Intangible accounting adjustments change representation but do not create cash.
> 5. Business continuity does not guarantee that existing equity retains value.

```{=latex}
\end{samepage}
```

## 9. Limits of knowledge and evaluation {#limits}

### 9.1 Observable inputs and unobservable value

Public data can establish reported revenue, debt terms, cash balances, and prior distributions, subject to reporting quality. They can constrain capacity, customer concentration, and historical margins. They cannot reveal future competitor decisions, future required returns, or the exact cash flow of a business decades ahead.

Intrinsic value is therefore a conditional estimate rather than a directly observable target. A later stock price is observable, but it reflects later information and later discount rates. It cannot by itself prove whether an earlier valuation was correct. A realized cash-flow sequence is also only one outcome among those possible at the earlier date.

Table 8 distinguishes kinds of uncertainty because they call for different responses.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<0.25\textheight
\newpage
\fi
```

*Table 8. Additional data can resolve some uncertainty while leaving other forms intact.*

| Uncertainty | Example | Useful response |
|---|---|---|
| Measurement | Vendor misclassifies lease debt | Reconcile to the filing |
| Parameter | Sustainable margin may be 12–18% | Sensitivity analysis and evidence collection |
| Outcome | A regulator approves or rejects a product | Conditional scenarios and funding analysis |
| Model | Competitive erosion differs from assumed fade | Alternative model structures |
| Decision | Price convergence may take many years | Horizon, liquidity, and opportunity-cost analysis |


Monte Carlo simulation samples chosen distributions and propagates them through a model. It can show nonlinear effects and dependencies. It cannot establish that the chosen distributions are correct. Independently sampling revenue growth and margins can generate implausible combinations. A narrow output histogram can reflect narrow assumptions rather than strong knowledge.

### 9.2 Market efficiency and disagreement

**[Contested]** A low market price relative to a valuation model can reflect mispricing, omitted risk, or mistaken forecasts. Observed returns alone rarely identify which explanation dominated. CAPM has empirical problems. Those problems weaken confidence in precise discount-rate estimates, but they do not imply that risk has no price.

Financing constraints and interim losses can limit arbitrage. These mechanisms permit pricing discrepancies to persist. These constraints alone establish neither a pricing error in a particular stock nor an opportunity to profit before the discrepancy changes.

An individual investor can possess useful local or industry knowledge, but a claimed advantage needs an observable implication. **[Hypothesis]** A practitioner who understands a customer's purchasing cycle may forecast near-term demand more accurately than a model based on aggregate sales. The practitioner can test that claim by recording demand forecasts before results and comparing errors with a simple baseline. Familiarity with a product alone does not establish knowledge of shareholder returns.

### 9.3 Evaluate forecasts before attributing investment skill

A model can fail through accounting errors, economic assumptions, or trading implementation. Evaluate these separately. First verify identities, signs, units, dates, and claim matching. Next compare forecast drivers with later outcomes. Finally evaluate the investment decision after costs, taxes where relevant, and risk exposures.

For forecasts, record errors in revenue, margin, investment, and financing. Compare with simple baselines such as unchanged margins and management guidance at the same timestamp. Signed errors reveal persistent optimism or pessimism. Absolute errors measure typical forecast distance. A small sample of companies in one industry cannot establish a general forecasting advantage.

For probabilistic forecasts, a calibration check asks whether events assigned a given probability occur at roughly that frequency over many comparable cases. Ten idiosyncratic cases provide little precision. A practitioner should not claim calibration from a handful of successful predictions. The concepts appendix defines a scoring rule that can record performance without claiming statistical certainty.

For investment results, compare with an investable benchmark that matches broad exposures. A portfolio of highly leveraged cyclical stocks can outperform during a recovery without validating its company-level valuation estimates. The collection's [Foundations of Econometrics](econometrics_foundations.html) treats inference and model evaluation in more depth. Its principles apply to distinguishing forecast evidence from favorable realized outcomes.

### 9.4 Historical tests require information available at the time

A historical valuation strategy needs dated financials, dated forecasts, delisted companies, and corporate actions. Restated accounts and revised estimates can introduce future information. Screening only current constituents omits firms that failed or disappeared. Selecting the best valuation threshold after many trials exaggerates expected performance.

Transaction costs matter especially where apparent valuation discrepancies concentrate in illiquid shares. Include spread, price impact, turnover, and feasible trade size. A short strategy additionally needs borrow history and costs. A historical discount-to-value portfolio with no financing constraints is a different strategy from one an individual can implement.

### 9.5 Abstention and evidence that would change the conclusion

A reasonable estimate can be a range too wide to support a trade. Abstention follows when plausible financing outcomes dominate operating value, disclosures prevent reconciliation, or the investment depends on an unobservable assumption with no useful bound. This is a decision about evidence sufficiency.

An analyst should write what would change the estimate before receiving the evidence. Examples include customer retention falling below the modeled range, maintenance expenditure exceeding depreciation persistently, or debt refinancing at terms that dilute shareholders. This practice limits retrospective changes to the thesis. It also creates a record of whether the model responded to the quantities that determine cash distributions.

```{=latex}
\begin{samepage}
```

> ### §9 Key takeaways
>
> 1. Intrinsic value is conditional and cannot be observed directly like a share price.
> 2. Simulated confidence depends on the distributions and dependencies supplied.
> 3. Persistent price discrepancies can coexist with practical limits on trading them.
> 4. Forecast accuracy, valuation consistency, and investment performance need separate evaluation.
> 5. An uncertainty range can be too wide to justify a position.

```{=latex}
\end{samepage}
```

## 10. Synthesis and implementation roadmap {#synthesis}

### 10.1 The common structure

Every valuation in this chapter identifies a claim, estimates the benefits available to that claim, and accounts for time and risk. Accounting determines how those benefits appear in reported numbers. Forecasting determines how the business may generate them. Financing determines who receives them. Model choice determines which quantities the analyst estimates directly.

Three consistency checks apply throughout. Cash flow and discount rate must value the same claim. Growth and reinvestment must describe the same operating plan. Per-share value must account for every material competing claim and future issuance. These checks cannot establish the forecast, but they prevent avoidable discrepancies between a forecast and its valuation.

Figure 1 maps observable business conditions to initial model choices. The choices identify an initial method whose assumptions still require supporting evidence.

```{=latex}
\newpage
```

```{=latex}
\begingroup
\setkeys{Gin}{height=0.65\textheight,keepaspectratio}
```

```mermaid
flowchart TD
    A["Identify the claim<br/>and financing needs"] --> B{"Failure or<br/>financing event?"}
    B -->|Yes| C["Decision tree<br/>Recoveries and dilution"]
    B -->|No| D{"Financial<br/>institution?"}
    D -->|Yes| E["Residual income<br/>or equity distributions"]
    D -->|No| F{"Value from<br/>separable assets?"}
    F -->|Yes| G["Net assets<br/>or sum of the parts"]
    F -->|No| H["FCFF<br/>Explicit reinvestment"]
    C --> I["Compare assumptions<br/>with price and evidence"]
    E --> I
    G --> I
    H --> I
    I --> J["Add matched<br/>peer comparisons"]
    J --> K["State ranges, revision criteria,<br/>and decision horizon"]
```

```{=latex}
\endgroup
```

*Figure 1. An initial method-selection procedure. Every branch requires source reconciliation and scenario analysis.*

### 10.2 A staged implementation

**Stage one: reconcile one company.** Build a historical sheet with reported values, sources, dates, and adjustments. The completion criterion is a traceable reconciliation of earnings, cash, investment, financing, and share count. Do not automate ambiguous classifications before resolving them manually.

**Stage two: build a compact forecast.** Add operating drivers, reinvestment, cash taxes, financing needs, and terminal assumptions. The completion criterion is an explicit reason for every material forecast input. Unknown inputs receive ranges rather than unsupported point estimates.

**Stage three: test the valuation.** Compute a base case, adverse case, favorable case, and reverse valuation. Add one alternative representation or market comparison. The completion criterion is an explanation of why the methods agree or differ. Averaging unexplained disagreements does not meet it.

**Stage four: connect the estimate to a decision.** State horizon, expected information releases, loss scenarios, opportunity cost, and exposure to other holdings. The completion criterion is a decision memo that remains intelligible without the spreadsheet. A decision to wait can satisfy it.

**Stage five: maintain a forecast record.** Preserve models before results, record driver errors, and revise assumptions based on evidence. Expand coverage only after the process works on a small set of issuers. The completion criterion is reproducibility of earlier judgments with only the information available at the time.

### 10.3 Working assessment

**Recommendations.** Start with an operating business whose accounts and investment requirements are understandable. Use a compact FCFF model, a normalized peer comparison, and a reverse DCF. Allocate effort to assumptions that change the decision. Expand to banks, distress, or event-driven claims only after adding the necessary financing and accounting treatment.

Public information can support disciplined valuation without revealing an exact intrinsic price. Professional practice improves the organization and testing of assumptions. It does not remove uncertainty about future competition, capital allocation, or market pricing. A useful deliverable is a conditional range, an explanation of the price-consistent operating requirements, and a record of evidence that would change the decision.

```{=latex}
\begin{samepage}
```

> ### §10 Key takeaways
>
> 1. The ownership claim, investment requirement, and evidence quality organize model selection.
> 2. A primary model and a complementary check usually expose more than unexplained averaging.
> 3. Reverse valuation makes the operating disagreement with price explicit.
> 4. A reproducible process records uncertainty and revisions as carefully as point estimates.
> 5. A valuation supports a decision only when horizon, financing, and portfolio risk also fit.

```{=latex}
\end{samepage}
```

## Literature {#literature}

The body does not depend on this section. It records the sources behind each part of the chapter and what each one covers. The CFA Institute readings have free public summaries, and the full readings require authorization.

§1. The [CFA Institute valuation-process reading](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/equity-valuation-applications-and-processes){target="_blank"} defines valuation purposes and the analyst's process. [Penman and Sougiannis (1998)](https://business.columbia.edu/faculty/research/comparison-dividend-cash-flow-and-earnings-approaches-equity-valuation){target="_blank"} compare finite-horizon implementations of theoretically related dividend, cash-flow, and earnings models.

§2. The [SEC financial-statement guide](https://www.sec.gov/investor/pubs/begfinstmtguide.htm){target="_blank"} explains the statements, their distinct purposes, and the role of management discussion. The SEC also documents [public access to submissions and XBRL data](https://www.sec.gov/search-filings/edgar-application-programming-interfaces){target="_blank"}. Its [staff interpretations on non-GAAP measures](https://www.sec.gov/rules-regulations/staff-guidance/corporation-finance-interpretations/non-gaap-financial-measures){target="_blank"} apply to adjusted performance measures.

§3 and §5. Damodaran's [growth discussion](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/growth.htm){target="_blank"} connects growth to reinvestment and returns on capital. His [terminal-growth discussion](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/stablegrowthrate.htm){target="_blank"} explains the conditions for perpetual growth. [Graham and Harvey (2001)](https://scholars.duke.edu/publication/774079){target="_blank"} survey chief financial officers on capital budgeting, capital structure, and the cost of capital. [Graham (2022)](https://www.nber.org/papers/w29841){target="_blank"} studies how managerial practice differs from theoretical prescriptions.

§4. Three CFA Institute readings supply the conventions for the main methods. The [cash-flow reading](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/free-cash-flow-valuation){target="_blank"} presents FCFF and FCFE. The [residual-income reading](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/residual-income-valuation){target="_blank"} develops accounting-based value, capital charges, and the related accounting qualifications. The [multiples reading](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/market-based-valuation-price-enterprise-value-multiples){target="_blank"} organizes the ratios, their denominator choices, and adjustments. Damodaran's [valuation teaching materials](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valuation/val.htm){target="_blank"} offer lectures, examples, and spreadsheets across valuation approaches.

§7. [Pinto, Robinson, and Stowe (2019)](https://onlinelibrary.wiley.com/doi/10.1002/rfe.1040){target="_blank"} document which models professional analysts use. [Brown, Call, Clement, and Sharp (2015)](https://onlinelibrary.wiley.com/doi/abs/10.1111/1475-679X.12067){target="_blank"} study the information gathering and incentives of sell-side analysts. Publisher access to both articles may require a subscription.

§8. Damodaran's [financial-services materials](https://people.stern.nyu.edu/adamodar/pdfiles/eqnotes/finsvc.pdf){target="_blank"} explain the funding and regulatory-capital differences of financial institutions, and why equity-based methods often fit them. Nareit defines FFO. Nareit represents the real estate investment trust industry, so it has an interest in the measure.

§9. [Fama and French (2004)](https://www.aeaweb.org/articles?id=10.1257/0895330042162430){target="_blank"} review the empirical difficulties of CAPM, the model commonly used for discount rates. [Shleifer and Vishny (1997)](https://web.stanford.edu/~piazzesi/Reading/ShleiferVishny1997.pdf){target="_blank"} explain why funding constraints and interim losses can limit the correction of pricing discrepancies. [Gromb and Vayanos (2010)](https://www.nber.org/papers/w15821){target="_blank"} review the theory of these constraints. [Gneiting and Raftery (2007)](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf){target="_blank"} develop proper scoring rules for probabilistic forecasts, which Appendix A.8 uses.

**Recommended reading**

1. The [SEC financial-statement guide](https://www.sec.gov/investor/pubs/begfinstmtguide.htm){target="_blank"}, for the accounting objects.
2. The CFA Institute [cash-flow](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/free-cash-flow-valuation){target="_blank"} and [residual-income](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/residual-income-valuation){target="_blank"} summaries, to compare claims and representations.
3. Damodaran's [growth materials](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/growth.htm){target="_blank"}, to work through while rebuilding §6.
4. [Pinto, Robinson, and Stowe (2019)](https://onlinelibrary.wiley.com/doi/10.1002/rfe.1040){target="_blank"}, for evidence on professional practice.
5. [Penman and Sougiannis (1998)](https://business.columbia.edu/faculty/research/comparison-dividend-cash-flow-and-earnings-approaches-equity-valuation){target="_blank"}, for differences between model implementations.
6. [Shleifer and Vishny (1997)](https://web.stanford.edu/~piazzesi/Reading/ShleiferVishny1997.pdf){target="_blank"}, to separate a valuation discrepancy from a feasible trade.

## References {#bibliography}

- **Brown, L. D., Call, A. C., Clement, M. B., and Sharp, N. Y. (2015).** [Inside the “Black Box” of Sell-Side Financial Analysts](https://onlinelibrary.wiley.com/doi/abs/10.1111/1475-679X.12067). *Journal of Accounting Research*.
- **CFA Institute (2026).** [Equity Valuation: Applications and Processes](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/equity-valuation-applications-and-processes).
- **CFA Institute (2026).** [Free Cash Flow Valuation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/free-cash-flow-valuation).
- **CFA Institute (2026).** [Market-Based Valuation: Price and Enterprise Value Multiples](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/market-based-valuation-price-enterprise-value-multiples).
- **CFA Institute (2026).** [Residual Income Valuation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/residual-income-valuation).
- **Damodaran, A.** [The Fundamental Determinants of Growth](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/growth.htm).
- **Damodaran, A.** [The Stable Growth Rate](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/stablegrowthrate.htm).
- **Damodaran, A.** [The Valuation of Financial Service Firms](https://people.stern.nyu.edu/adamodar/pdfiles/eqnotes/finsvc.pdf).
- **Damodaran, A.** [Valuation teaching materials](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valuation/val.htm).
- **Fama, E. F., and French, K. R. (2004).** [The Capital Asset Pricing Model: Theory and Evidence](https://www.aeaweb.org/articles?id=10.1257/0895330042162430). *Journal of Economic Perspectives*.
- **Gneiting, T., and Raftery, A. E. (2007).** [Strictly Proper Scoring Rules, Prediction, and Estimation](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf). *Journal of the American Statistical Association*.
- **Graham, J. R. (2022).** [Presidential Address: Corporate Finance and Reality](https://www.nber.org/papers/w29841). NBER working-paper version.
- **Graham, J. R., and Harvey, C. R. (2001).** [The theory and practice of corporate finance: Evidence from the field](https://scholars.duke.edu/publication/774079). *Journal of Financial Economics*.
- **Gromb, D., and Vayanos, D. (2010).** [Limits of Arbitrage: The State of the Theory](https://www.nber.org/papers/w15821).
- **Penman, S., and Sougiannis, T. (1998).** [A Comparison of Dividend, Cash Flow, and Earnings Approaches to Equity Valuation](https://business.columbia.edu/faculty/research/comparison-dividend-cash-flow-and-earnings-approaches-equity-valuation).
- **Pinto, J. E., Robinson, T. R., and Stowe, J. D. (2019).** [Equity valuation: A survey of professional practice](https://onlinelibrary.wiley.com/doi/10.1002/rfe.1040). *Review of Financial Economics*.
- **Shleifer, A., and Vishny, R. W. (1997).** [The Limits of Arbitrage](https://web.stanford.edu/~piazzesi/Reading/ShleiferVishny1997.pdf). *Journal of Finance*.

### Data and official sources

- **Nareit.** [Funds From Operation (FFO)](https://www.reit.com/glossary/funds-operation-ffo).
- **SEC.** [Beginners' Guide to Financial Statements](https://www.sec.gov/investor/pubs/begfinstmtguide.htm).
- **SEC.** [EDGAR Application Programming Interfaces](https://www.sec.gov/search-filings/edgar-application-programming-interfaces).
- **SEC.** [Non-GAAP Financial Measures](https://www.sec.gov/rules-regulations/staff-guidance/corporation-finance-interpretations/non-gaap-financial-measures).

## Concepts and prerequisites {#concepts}

The entries follow their prerequisites. Each formal definition uses local symbols defined in its entry.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<0.40\textheight
\newpage
\fi
```

| Concept | Appendix entry | Main-text use |
|---|---|---|
| Discount factors and geometric series | [A.1](#prereq-discount) | §1.1, §5.3 |
| Accruals, working capital, and invested capital | [A.2](#prereq-capital) | §2.2, §3.2 |
| Clean surplus and terminal conditions | [A.3](#prereq-surplus) | §4.3 |
| Expected value, covariance, and CAPM beta | [A.4](#prereq-risk) | §5.1–5.2 |
| Physical and risk-neutral probabilities | [A.5](#prereq-probability) | §4.6, §6.4 |
| Sensitivity and parameter identification | [A.6](#prereq-identification) | §6.4–6.5 |
| Monte Carlo and confidence intervals | [A.7](#prereq-simulation) | §3.3, §9.1 |
| Calibration and proper scoring | [A.8](#prereq-calibration) | §9.3 |
| Point-in-time data and selection biases | [A.9](#prereq-history) | §2.1, §9.4 |
| Tangible book and regulatory capital | [A.10](#prereq-bank) | §7.3, §8.1 |
| Property capitalization rates and FFO | [A.11](#prereq-property) | §8.2 |
| Capitalized intangibles and customer cohorts | [A.12](#prereq-intangibles) | §8.4 |
| Priority, limited liability, and dilution | [A.13](#prereq-claims) | §1.2, §2.4, §8.5 |
| Market efficiency and limits of arbitrage | [A.14](#prereq-arbitrage) | §7.4, §9.2 |

### A.1 Discount factors and geometric series {#prereq-discount}

A discount factor converts a future payment into a present amount under a specified required return. With annual rates $k_u$ in periods $u=1,\ldots,t$, the factor is $\prod_{u=1}^{t}(1+k_u)^{-1}$. Each $k_u$ must exceed $-1$. Multiplying a payment by this factor gives its present value under the model.

A geometric series adds terms with a constant ratio. For first term $a$ and ratio $z$ with $|z|<1$, its sum is $a/(1-z)$. The terminal cash flows in §5.3 have first discounted term $F_{T+1}/(1+k)$ and ratio $(1+g)/(1+k)$. Substitution produces Equation (9). The convergence condition prevents assigning a finite value to a perpetuity whose discounted payments fail to decline.

**Where to go deeper.** [Damodaran, The Stable Growth Rate](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/stablegrowthrate.htm){target="_blank"}.

### A.2 Accruals, working capital, and invested capital {#prereq-capital}

Accruals record performance when a company earns revenue or incurs expenses, which can differ from cash-payment dates. Operating working capital measures the resulting short-term funding requirement. Formally, it equals noncash operating current assets minus operating current liabilities. Its period change enters net reinvestment with a positive sign when additional funding is necessary.

Invested operating capital adds longer-lived operating assets and deducts operating liabilities. In the consistent accounting model used for economic profit, $K_t=K_{t-1}+I_t$. Revaluations, acquisitions, or write-offs require reconciliation before that equation describes reported balances. Historical ROIC divides after-tax operating profit by a stated capital base, often average capital. Incremental return instead relates additional profit to additional investment, as Equation (4) specifies.

These definitions connect the statements in §2.2 to the operating cash flow and economic-profit models in §3.2 and §4.3.

**Where to go deeper.** [SEC financial-statement guide](https://www.sec.gov/investor/pubs/begfinstmtguide.htm){target="_blank"} and [Damodaran, The Fundamental Determinants of Growth](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/growth.htm){target="_blank"}.

### A.3 Clean surplus and terminal conditions {#prereq-surplus}

Clean surplus requires every change in common book equity, other than transactions with owners, to pass through the earnings measure. Its formal identity is Equation (5). Foreign-currency translation or other items recorded directly in equity can break that identity for reported net income. The analyst must reconcile those items before using the identity.

Equation (6) preserves the remaining difference between market value and book value at a finite forecast horizon. Omitting that term at finite $T$ assumes $E_T=B_T$. An infinite residual-income representation instead requires the limiting condition

$$
\lim_{T\to\infty}\frac{E_T-B_T}{(1+k_e)^T}=0.
$$

This *transversality condition* says that the discounted terminal difference vanishes. It does not require future residual income to become zero at a particular date. Section 4.3 depends on this distinction when comparing truncated models.

**Where to go deeper.** [CFA Institute, Residual Income Valuation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/residual-income-valuation){target="_blank"}.

### A.4 Expected value, covariance, and CAPM beta {#prereq-risk}

Expected value averages possible outcomes using their probabilities. For a payoff $X$ taking values $x_j$ with probabilities $p_j$, $\mathbb E[X]=\sum_j p_jx_j$, where $p_j\geq0$ and $\sum_jp_j=1$. It need not equal any realized outcome.

Covariance measures whether two quantities tend to deviate from their means together. For stock return $U$ and market return $M$, define

$$
\operatorname{Cov}(U,M)=\mathbb E[(U-\mathbb E[U])(M-\mathbb E[M])],
\qquad \beta=\frac{\operatorname{Cov}(U,M)}{\operatorname{Var}(M)}.
$$

Here $\operatorname{Var}(M)=\mathbb E[(M-\mathbb E[M])^2]>0$. Returns must use the same periods. CAPM relates expected return to this market exposure under its equilibrium assumptions. Beta measures market co-movement rather than total uncertainty or failure probability. This distinction explains why §5.2 separates expected losses from market risk premiums.

**Where to go deeper.** [Fama and French (2004), The Capital Asset Pricing Model: Theory and Evidence](https://www.aeaweb.org/articles?id=10.1257/0895330042162430){target="_blank"}.

### A.5 Physical and risk-neutral probabilities {#prereq-probability}

Physical probabilities describe beliefs about how often outcomes occur. Risk-neutral probabilities instead incorporate market risk compensation into pricing weights. They need not describe observed event frequencies.

In a one-period model with replicable payoff $X$, constant risk-free rate $r$, and risk-neutral measure $Q$, no-arbitrage pricing gives $P_0=\mathbb E_Q[X]/(1+r)$. Here $P_0$ is the claim's current price and $\mathbb E_Q$ averages under the pricing measure. A physical measure $P$ generally gives a different expectation. Replacing $Q$ with $P$ requires another risk adjustment unless the relevant risk premium is zero.

Incomplete trading opportunities can leave several pricing measures consistent with traded assets. Consequently, subjective corporate-project probabilities do not by themselves determine an option price. Sections 4.6 and 6.4 require this qualification when combining scenarios and discount rates. This entry uses expected value from [A.4](#prereq-risk).

**Where to go deeper.** [Damodaran's valuation teaching materials, contingent-claim valuation](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valuation/val.htm){target="_blank"}.

### A.6 Sensitivity and parameter identification {#prereq-identification}

Sensitivity measures how model output changes when an input changes. Identification asks whether the observations determine an unknown input uniquely. They are different questions.

Write per-share value as $v=f(\theta)$, where $\theta$ is the tuple of forecast inputs. A sensitivity calculation varies one component while fixing the others. A reverse valuation solves $f(\theta)=S_0$. If several input combinations satisfy that equation, the price does not identify them separately. Even a one-input equation can have multiple solutions unless the valuation function is one-to-one over the chosen range.

Section 6.5 holds all inputs except margin fixed. Its solution therefore identifies a conditional margin within that specification, rather than an independently observed market forecast.

**Where to go deeper.** The collection's [Foundations of Econometrics](econometrics_foundations.html) develops identification and inference.

### A.7 Monte Carlo and confidence intervals {#prereq-simulation}

Monte Carlo simulation repeatedly draws input combinations from a specified joint distribution and evaluates the model. For draws $\theta^{(i)}$, with simulation index $i=1,\ldots,n$, simulated values are $v^{(i)}=f(\theta^{(i)})$. Their empirical distribution approximates the output distribution implied by the chosen model. More draws reduce simulation error but do not correct wrong input distributions.

A frequentist confidence interval is a data-dependent procedure with a coverage property under repeated sampling. For a fixed unknown parameter $\theta_0$ and random data $Z$, a 95% procedure satisfies $\Pr\{\theta_0\in C(Z)\}=0.95$ under its assumptions. The notation $C(Z)$ denotes the resulting interval. An analyst's scenario endpoints in §6.4 have no such coverage guarantee. Simulation quantiles also require justification before they become statements about uncertainty in intrinsic value.

Section 9.1 relies on the distinction between model-implied dispersion and empirically supported uncertainty. This entry uses the model notation of [A.6](#prereq-identification).

**Where to go deeper.** [Foundations of Econometrics](econometrics_foundations.html).

### A.8 Calibration and proper scoring {#prereq-calibration}

Calibration compares stated probabilities with observed event frequencies. For forecast probability $p$ and binary outcome $Y$, ideal calibration means $\Pr(Y=1\mid p)=p$. Finite samples estimate this relationship imperfectly. Calibration alone also does not measure how much forecasts distinguish cases.

The Brier score records probability errors. For $n$ forecasts $p_i$ and outcomes $y_i\in\{0,1\}$, define

$$
\mathrm{BS}=\frac{1}{n}\sum_{i=1}^{n}(p_i-y_i)^2.
$$

Lower scores indicate smaller squared probability errors. If the true event probability is $a$, the expected one-case loss is $(p-a)^2+a(1-a)$. The minimum occurs at $p=a$, making this a strictly proper score. A lower score on a few outcomes does not establish calibration or forecasting skill. Section 9.3 can use the score to preserve a forecast record and compare methods on the same cases.

**Where to go deeper.** [Gneiting and Raftery (2007), Strictly Proper Scoring Rules, Prediction, and Estimation](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf){target="_blank"}.

### A.9 Point-in-time data and selection biases {#prereq-history}

Point-in-time data preserve what an investor could access at each decision date, including the version then available. If a datum becomes public at time $a$, a historical decision at time $t$ may use it only when $a\leq t$. A later restatement has its own availability date even when it describes the same accounting period.

Look-ahead bias uses information before that date. Survivorship bias selects firms based on later survival or continued membership. Multiple testing selects a strategy because it performed best among many trials, which can select favorable noise. Each changes the information set or selection process of the historical experiment.

Sections 2.1 and 9.4 require availability dates, earlier data versions, delisted firms, and a record of attempted model choices.

**Where to go deeper.** [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces){target="_blank"} for filing records and [Foundations of Econometrics](econometrics_foundations.html) for selection and evaluation.

### A.10 Tangible book and regulatory capital {#prereq-bank}

Tangible common book equity removes goodwill and specified other intangible assets from common book equity. Under a stated convention, tangible common equity equals common book equity minus those deductions. Price-to-tangible-book divides market common equity by that measure. Different deduction conventions require reconciliation.

Regulatory capital measures resources that financial regulation recognizes as available to absorb losses. It differs from both market equity value and accounting equity. A simplified capital ratio is eligible regulatory capital divided by risk-weighted assets. Risk-weighted assets aggregate exposures after applying the relevant regulatory weights. Actual eligibility, deductions, minimums, and buffers depend on jurisdiction and institution.

Retaining profit can increase eligible capital and support asset growth. Section 8.1 therefore forecasts distributable equity cash after satisfying capital needs, while §7.3 uses tangible book as a comparison denominator. This entry builds on accounting capital in [A.2](#prereq-capital).

**Where to go deeper.** [Damodaran, The Valuation of Financial Service Firms](https://people.stern.nyu.edu/adamodar/pdfiles/eqnotes/finsvc.pdf){target="_blank"}.

### A.11 Property capitalization rates and FFO {#prereq-property}

A capitalization rate expresses annual property operating income relative to property value. With stabilized annual net operating income $H$ and property value $W$, the rate is $H/W$. The income convention generally precedes financing and capital expenditures. The rate therefore differs from the required return on all future net cash flows.

Funds from operations (FFO) adjusts GAAP net income under Nareit's real estate convention. It reverses real estate depreciation and amortization, specified sale and change-in-control gains or losses, and specified impairment write-downs. The calculation subtracts excluded gains and adds back excluded losses. The exact scope follows the definition and entity reconciliation.

Section 8.2 uses these measures as property-sector inputs. Neither automatically deducts every recurring capital outlay or leasing cost. A forecast still needs those cash requirements.

**Where to go deeper.** [Nareit, Funds From Operation](https://www.reit.com/glossary/funds-operation-ffo){target="_blank"} and [Damodaran's valuation materials](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valuation/val.htm){target="_blank"}.

### A.12 Capitalized intangibles and customer cohorts {#prereq-intangibles}

Analytical capitalization spreads selected spending across the periods expected to benefit. For beginning analytical asset $J_{t-1}$, new spending $X_t$, and amortization $H_t$, the adjusted asset is $J_t=J_{t-1}+X_t-H_t$. Adjusted operating profit adds back the expensed spending and subtracts amortization. Consistent reinvestment and tax adjustments preserve cash flow.

A customer cohort groups customers by a shared starting period or acquisition channel. In a simplified lifetime-value model, value per acquired customer is $\sum_{t=1}^{T}s_t c_t/(1+h)^t-A_c$. Here $s_t$ is the probability of remaining active, $c_t$ is contribution conditional on activity, $h$ is the matched discount rate, and $A_c$ is acquisition cost. The formula assumes the contribution definition includes all relevant servicing costs.

Section 8.4 depends on these definitions when evaluating software spending and retention. Changing the accounting representation or extrapolating cohort performance requires consistent cash assumptions.

**Where to go deeper.** [Damodaran's valuation teaching materials](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valuation/val.htm){target="_blank"}.

### A.13 Priority, limited liability, and dilution {#prereq-claims}

Priority determines which claims receive available proceeds first. Limited liability caps common shareholders' loss at their investment without requiring them to pay a corporate shortfall personally. For realizable assets $X$ and senior obligations $H$, a simplified liquidation pays common equity $\max(X-H,0)$ after realization costs. A going-concern equity option can retain value before liquidation even when current assets fall below debt.

Dilution changes participation in future distributions. Issuing $n$ shares raises the total from $N$ to $N+n$, reducing an existing holder's ownership fraction. The issue proceeds also enter company value, so a lower ownership percentage alone does not prove a lower value per existing share. The issue price and financing benefits matter.

Sections 1.2, 2.4, and 8.5 use these distinctions to reconcile employee awards, minority interests, and distressed claims. Noncontrolling interests are other investors' ownership claims in consolidated subsidiaries.

**Where to go deeper.** [Damodaran's valuation teaching materials](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valuation/val.htm){target="_blank"}.

### A.14 Market efficiency and limits of arbitrage {#prereq-arbitrage}

An informational-efficiency claim states that available information does not permit systematic excess returns after appropriate risk adjustment and implementation costs. Testing it therefore also requires a model of required returns. A rejection can reflect either that model or the efficiency claim.

A strict arbitrage has no positive initial cost, no negative future payoff in any state, and a positive payoff with positive probability. Buying a stock below an estimated intrinsic value usually fails this definition because forecasts can be wrong and prices can fall before realization.

Financing constraints can require an investor to close a position before a price discrepancy narrows. Short sellers can also face a borrow recall, meaning the lender requires return of the shares. Sections 7.4 and 9.2 therefore treat price convergence, interim losses, and feasible funding as part of the investment decision.

**Where to go deeper.** [Shleifer and Vishny (1997), The Limits of Arbitrage](https://web.stanford.edu/~piazzesi/Reading/ShleiferVishny1997.pdf){target="_blank"} and [Gromb and Vayanos (2010), Limits of Arbitrage](https://www.nber.org/papers/w15821){target="_blank"}.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<0.25\textheight
\newpage
\fi
```

## Subject index {#subject-index}

- Accounting normalization, accruals, and working capital: [Section 2](#statements).
- Capital allocation, reinvestment, and incremental returns: [Section 3](#forecasting).
- Clean surplus, residual income, FCFF, FCFE, and multiples: [Section 4](#methods).
- Cost of capital, terminal growth, and risk adjustment: [Section 5](#terminal).
- Scenario analysis, sensitivity, and reverse DCF: [Section 6](#worked).
- Catalysts, margin of safety, and research workflow: [Section 7](#workflow).
- Banks, REITs, cyclicals, intangible investment, and distress: [Section 8](#sectors).
- Calibration, market efficiency, and limits of arbitrage: [Section 9](#limits).
- Model selection and implementation stages: [Section 10](#synthesis).

---

These documents were generated in whole or in part with the help of a large language model.
Dedicated to the public domain under the [CC0 1.0 Universal Public Domain Dedication](https://creativecommons.org/publicdomain/zero/1.0/).

[Index](index.html) · [Source](https://github.com/rmahfoud/quant-research)
