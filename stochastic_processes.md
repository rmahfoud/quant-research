---
pagetitle: "Stochastic Processes"
description: "The definition of a stochastic process, its distributions and filtrations, with an appendix on the measure-theoretic foundations."
keywords: ["stochastic processes", "probability theory", "measure theory", "filtration", "Brownian motion"]
author: "Robert Mahfoud"
lang: en
---

# Stochastic Processes

### Definition, distributions, filtrations and measure-theoretic foundations

---

```{=html}
<aside class="abstract">
```

# Abstract {#abstract}

```{=latex}
\begin{chapterabstract}
```

A stochastic process is a family of random variables defined on one probability space. Each outcome specifies the value of every variable in the family, so it determines a complete sample path. The index usually represents time, but it can also represent a location or a component of a vector.

The definition specifies a probability space, an index set, a measurable state space, and a measurability condition. Fixing an index gives a random variable. Fixing an outcome gives a sample path, an ordinary function of the index. Defining all variables on one probability space gives joint events across times their probabilities and allows the model to describe temporal dependence.

Measure theory assigns sizes to measurable sets. A probability measure assigns total size one to the sample space. For a uniform draw from the unit interval, each individual value has probability zero, while an interval has probability equal to its length. A sigma-algebra specifies the sets to which the measure applies. Measurability requires each measurable set of process values to correspond to an event in the probability space. This condition ensures that the event has a probability.

Finite-dimensional distributions specify the joint behavior at every finite set of indices. On the state spaces covered by the Kolmogorov extension theorem, a consistent family of these distributions defines a process law. Distributions at individual times do not determine this joint behavior, and finite-dimensional distributions alone do not ensure continuous paths. Path continuity requires a separate argument or a suitable choice of path space. A filtration specifies the information available at each time. Adaptedness requires each process value to be measurable with respect to that information. In a backtest, this requirement excludes signals that depend on information unavailable at their stated timestamps.

```{=latex}
\end{chapterabstract}
```

```{=html}
</aside>
```

---

**How to read this document.** Part I (Sections 1–9) is the main text. Sections 1–5 explain the formal definition of a stochastic process. Each component of the definition has a separate section. Sections 6–8 cover how the definition is used: the two ways to read a process, the finite-dimensional distributions that identify it, and the filtration that almost every application adds. Section 9 applies the definition to five standard processes and collects the equivalences between its objects. Part II, the appendix (Sections A–K), defines the measure-theoretic terms from the beginning. It covers $\sigma$-algebras, measurable spaces, measures, probability spaces, random variables, integration, conditioning, and product spaces. A reader who knows measure theory can skip Part II. A reader who does not can read it first, or consult it whenever Part I uses an unfamiliar term. Part II ends with a glossary, a Literature section on the sources, and the list of references. The body does not depend on the Literature section, so a reader can skip it.

**Objectives.** The chapter develops the concepts needed to:

- state the definition of a stochastic process and identify the role of each component.
- read a process two ways, as a random variable at each time and as a random function of time.
- explain why measurability decides whether a probability exists at all.
- say what the finite-dimensional distributions determine about a process, and what they leave open.
- express "no lookahead" as adaptedness to a filtration, and check a backtest signal against it.

**Epistemic tags.** The chapters in this collection flag claims by status:

- **[Fact]** — replicated across independent datasets or implementations, with broad agreement.
- **[Contested]** — documented, but with ongoing disagreement about magnitude, robustness, or cause.
- **[Hypothesis]** — a proposed mechanism that lacks decisive testing.
- **[Practice]** — practitioner convention. The evidence may be private or absent. The tag does not imply evidence against the claim.

This chapter is mathematics. Its definitions and theorems are facts by construction, so they carry no tag. The one tag that appears is [Practice], on conventions that textbooks assume rather than prove.

**Notation.** The table lists every symbol that recurs in the chapter, with the section that defines it. Symbols used in a single example are defined where they appear.

| Symbol | Meaning | Defined in |
|---|---|---|
| $(\Omega, \mathcal{F}, \mathbb{P})$ | Probability space: sample space, $\sigma$-algebra of events, probability measure | [§2](#probability-space) |
| $\omega$ | An outcome, one element of $\Omega$: a complete realization of everything random | [§2](#probability-space) |
| $T$; $s, t$; $n$ | Index set; indices in it (times, with $s \le t$ when ordered); an index in discrete time, or the number of times $t_1, \dots, t_n$ in [§7](#fdd) | [§3](#index-set) |
| $(E, \mathcal{E})$ | State space: the set of possible values, with its $\sigma$-algebra | [§4](#state-space) |
| $X = (X_t)_{t \in T}$ | The stochastic process; $X_t : \Omega \to E$ is its value at index $t$ | [§1](#definition) |
| $A$, $B$, $A_n$ | Measurable sets; in Part I, $B$ is a set of values: a member of $\mathcal{E}$, or in [§7](#fdd) a measurable subset of $E^n$ | [§5](#measurability), [B](#app-b) |
| $X_t^{-1}(B)$ | Preimage: the outcomes $\omega$ with $X_t(\omega) \in B$ | [§5](#measurability) |
| $E^T$ | Path space: all functions from $T$ to $E$, with the product $\sigma$-algebra | [§7](#fdd), [K](#app-k) |
| $\mu_{t_1 \dots t_n}$ | Finite-dimensional distribution: the joint law of $(X_{t_1}, \dots, X_{t_n})$ | [§7](#fdd) |
| $\mathcal{N}(m, v)$ | Normal distribution with mean $m$ and variance $v$ | [§7](#fdd) |
| $W_t$; $N_t$ | Brownian motion; a counting process, such as the Poisson process | [§7](#fdd), [§4](#state-space) |
| $(\mathcal{F}_t)_{t \in T}$; $\mathcal{F}_t^X$ | Filtration; natural filtration of $X$ | [§8](#filtrations) |
| $(U, \mathcal{U}, \mu)$, $(V, \mathcal{V}, \nu)$ | Generic measurable spaces with measures, used in Part II | [B](#app-b), [E](#app-e) |
| $2^U$ | Power set: every subset of $U$ | [B](#app-b) |
| $\sigma(\mathcal{C})$; $\sigma(X)$ | $\sigma$-algebra generated by a collection of sets $\mathcal{C}$; by a random variable $X$, or by a family such as $(X_s)_{s \le t}$ | [C](#app-c) |
| $\mathcal{B}(\mathbb{R})$ | Borel $\sigma$-algebra: generated by the open subsets of $\mathbb{R}$ | [C](#app-c) |
| $\lambda$; $\delta_x$ | Lebesgue measure (length); Dirac measure at the point $x$ | [E](#app-e) |
| a.s. | Almost surely: outside a set of probability zero | [F](#app-f) |
| $f$, $g$ | Generic measurable functions; in [H](#app-h), $f$ is a density | [G](#app-g) |
| $\mu_X$; $F_X$ | Law of $X$; its cumulative distribution function | [H](#app-h) |
| $\mu \ll \nu$ | $\mu$ is absolutely continuous with respect to $\nu$ | [H](#app-h) |
| $\mathbb{1}_A$; $\mathbb{1}\{\cdot\}$ | Indicator of $A$: equal to 1 on $A$ and 0 elsewhere; indicator of the condition in braces | [§7](#fdd), [I](#app-i) |
| $\mathbb{E}[X]$; $\mathbb{E}[X \mid \mathcal{G}]$ | Expectation; conditional expectation given a $\sigma$-algebra $\mathcal{G}$ | [I](#app-i), [J](#app-j) |
| $\mathbb{N}$; $\mathbb{N}_0$; $\mathbb{Z}$ | $\{1, 2, \dots\}$; $\{0, 1, 2, \dots\}$; the integers | — |

Two notation conventions apply throughout. In this chapter, $\sigma$ appears only in the names "$\sigma$-algebra" and "$\sigma$-finite" and in the operator $\sigma(\cdot)$. It never denotes volatility, which this chapter does not use. $\mathbb{E}$, in blackboard bold, denotes expectation, while the italic $E$ denotes the state space.

---

## Table of contents

- [Abstract](#abstract)

**Part I — The definition**

1. [The definition](#definition)
2. [Component I: the probability space $(\Omega, \mathcal{F}, \mathbb{P})$](#probability-space)
3. [Component II: the index set $T$](#index-set)
4. [Component III: the state space $(E, \mathcal{E})$](#state-space)
5. [Component IV: measurability](#measurability)
6. [Two readings: slices and paths](#readings)
7. [Finite-dimensional distributions](#fdd)
8. [Filtrations and adaptedness](#filtrations)
9. [Examples and equivalences](#instantiated)

**Part II — Appendix: measure-theoretic foundations**

- [A. Probabilities of sets of outcomes](#app-a)
- [B. $\sigma$-algebras](#app-b)
- [C. Generation and Borel sets](#app-c)
- [D. Measurable spaces](#app-d)
- [E. Measure](#app-e)
- [F. Probability space](#app-f)
- [G. Measurable functions and random variables](#app-g)
- [H. Distributions and pushforward measures](#app-h)
- [I. Integration and expectation](#app-i)
- [J. Independence and conditioning](#app-j)
- [K. Product spaces](#app-k)
- [Glossary](#glossary)
- [Literature](#literature)
- [References](#further-reading)

---

# Part I — The definition {#part-i}

## 1. The definition {#definition}

A stochastic process is a collection of random quantities, one for each index, all defined on the same probability space. The formal definition makes each part of that sentence precise.

Let $(\Omega, \mathcal{F}, \mathbb{P})$ be a probability space, let $(E, \mathcal{E})$ be a measurable space, and let $T$ be a non-empty set. A **stochastic process** with index set $T$ and state space $(E, \mathcal{E})$ is a family of maps

$$X = (X_t)_{t \in T}, \qquad X_t : \Omega \longrightarrow E,$$

such that each $X_t$ is $\mathcal{F}/\mathcal{E}$-measurable:

$$X_t^{-1}(B) \in \mathcal{F} \quad \text{for every } B \in \mathcal{E} \text{ and every } t \in T.$$

Each $X_t$ maps an outcome $\omega$ to a value in $E$. For each measurable set of values $B$, measurability requires the outcomes with values in $B$ to form an event. The probability measure then assigns a probability to that event.

An equivalent form is often more convenient. A stochastic process is a single map $X : T \times \Omega \to E$ such that $X(t, \cdot)$ is measurable for each fixed $t$. Fixing the first argument at $t$ recovers the map $X_t$ above.

The definition specifies a probability space, an index set, a state space, and a measurability condition. Sections 2–5 explain these components in order.

| Component | Symbol | Role | Section |
|---|---|---|---|
| Probability space | $(\Omega, \mathcal{F}, \mathbb{P})$ | Specifies the outcomes, events and their probabilities | [§2](#probability-space) |
| Index set | $T$ | Labels the members of the family, usually by time | [§3](#index-set) |
| State space | $(E, \mathcal{E})$ | Specifies the values and their measurable subsets | [§4](#state-space) |
| Measurability | $X_t^{-1}(B) \in \mathcal{F}$ | Ensures that $\mathbb{P}(X_t \in B)$ exists for each $B \in \mathcal{E}$ | [§5](#measurability) |

Three properties connect the definition to the later sections:

1. A single outcome $\omega$ determines $X_t(\omega)$ for every $t$. The process can therefore be represented as a random function.
2. All the $X_t$ share one probability space. Joint events across times therefore have probabilities, which describe dependence between the values.
3. A $\sigma$-algebra specifies measurable events and can represent available information. A filtration is an increasing family of $\sigma$-algebras that records the information available at each time.

---

## 2. Component I: the probability space {#probability-space}

### Outcomes, events and probabilities

The probability space specifies outcomes, events and their probabilities.

| Object | Name | What it does |
|---|---|---|
| $\Omega$ | Sample space | The set of all possible outcomes. One outcome $\omega \in \Omega$ describes how everything turned out: the entire history, not the value at one moment. |
| $\mathcal{F}$ | $\sigma$-algebra | The subsets of $\Omega$ that count as events, meaning the subsets that receive a probability. It contains $\Omega$ and is closed under complement and countable union. |
| $\mathbb{P}$ | Probability measure | Assigns each event a number in $[0,1]$, with $\mathbb{P}(\Omega) = 1$. The probabilities of countably many disjoint events add up. |

For uniform probability on $[0,1)$, $\mathcal{F}$ contains the Lebesgue-measurable sets. Their probabilities are invariant under shifts with wraparound at 1. No extension to every subset preserves both this invariance and countable additivity ([Section A](#app-a)). The model therefore assigns probabilities only to sets in $\mathcal{F}$.

Every $X_t$ is defined on the same $(\Omega, \mathcal{F}, \mathbb{P})$. The shared space supplies a joint distribution for values at different times.

The values at all times share one space, so a joint event such as $\{X_1 \le 3\} \cap \{X_5 > 7\}$ is a subset of the same $\Omega$. Each of the two sets is an event, because $X_1$ and $X_5$ are measurable ([§5](#measurability)), and $\mathcal{F}$ is closed under intersection. So the joint event belongs to $\mathcal{F}$ and has a probability. Dependence across time is a property of events in this one space. The correlation between $X_1$ and $X_5$, or the probability that a price falls and then recovers, describes how events in a single $\Omega$ overlap.

**Example: coin flips.** Let $\Omega = \{0, 1\}^{\mathbb{N}}$ be the set of all infinite sequences of coin flips, with 1 for heads and 0 for tails. Let $\mathbb{P}$ make the flips fair and independent. One outcome $\omega$ is an entire infinite sequence. Define $X_n(\omega)$ as the number of heads among the first $n$ flips of $\omega$. $X_{10}$ and $X_{11}$ are correlated because both are functions of the same $\omega$ and share its first ten flips. Their correlation is $\sqrt{10/11} \approx 0.95$.

> ### §2 Key takeaways
>
> 1. One outcome $\omega$ is one complete history. Drawing $\omega$ once fixes the value of the process at every time.
> 2. All the $X_t$ are defined on the same probability space. Joint events across times are therefore events with probabilities, and dependence across time can be measured.
> 3. The $\sigma$-algebra $\mathcal{F}$ lists the subsets of $\Omega$ that receive a probability. On the unit interval, countable additivity and translation invariance prevent uniform probability from extending to every subset.

---

## 3. Component II: the index set $T$ {#index-set}

### Time, location and other index sets

$T$ is a non-empty set that labels the members of the family. Applications specify any order or topology needed to represent time or location.

The table lists the common choices.

| $T$ | Regime | Examples |
|---|---|---|
| $\{0, 1, 2, \dots\}$ | Discrete time | Daily closing prices, the steps of a Markov chain, the terms of a time series |
| $[0, \infty)$ | Continuous time | Brownian motion, the Poisson process, a diffusion |
| $\mathbb{R}^2$ or $\mathbb{Z}^2$ | Random field | Ore grade across a deposit, pixel noise, temperature over a map. The index is a location, not a time |
| $\{1, \dots, d\}$ | Finite | A random vector with $d$ components. A random vector is a stochastic process with a finite index set. |

> For countable $T$, the event that a real-valued path stays below 5 is a countable intersection of measurable events at individual times. $\sigma$-algebras are closed under countable operations. With $T$ uncountable, a statement such as "the path is continuous" constrains uncountably many values at once. Such a statement need not define an event, and continuous-time theory needs extra methods to handle it ([§7](#fdd), [Section K](#app-k)).

> ### §3 Key takeaways
>
> 1. The index set $T$ can be any non-empty set. Applications specify additional structure, such as an order or a topology.
> 2. A random vector is a process with a finite index set, and a random field is a process indexed by location.
> 3. For countable $T$, countable combinations of measurable conditions on individual values define events. For uncountable $T$, some path properties require additional measurability arguments.

---

```{=latex}
\newpage
```

## 4. Component III: the state space {#state-space}

### Values and measurable subsets

The state space consists of the set of possible values $E$ and a $\sigma$-algebra $\mathcal{E}$ on that set. Each $B \in \mathcal{E}$ defines an event $\{X_t \in B\}$ through measurability of $X_t$.

The table lists the common choices.

| $(E, \mathcal{E})$ | Use |
|---|---|
| $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$ | The default: a real-valued process with the Borel $\sigma$-algebra, such as a price, a temperature, or a residual. |
| $(\mathbb{R}^d, \mathcal{B}(\mathbb{R}^d))$ | Vector-valued: a particle's position, or the yields at $d$ fixed maturities observed at one instant. |
| $(\{\text{sun}, \text{rain}\}, 2^E)$ | A finite state space with the power set, as in a two-state weather Markov chain. The power set includes every subset of the finite state space. |
| $(\mathbb{N}_0, 2^{\mathbb{N}_0})$ | Counting processes: $N_t$ is the number of arrivals by time $t$. |

$E$ need not be numeric. It can be a space of functions, graphs, or measures, which gives function-valued or measure-valued processes. A whole yield curve that evolves over time is a function-valued process. The definition requires a specified $\sigma$-algebra on $E$.

> ### §4 Key takeaways
>
> 1. The state space must carry a $\sigma$-algebra. $\mathcal{E}$ fixes which sets of values a question about $X_t$ can name.
> 2. Real values default to the Borel $\sigma$-algebra. Finite or countable values use the power set.
> 3. Values need not be numbers. A curve, a graph, or a measure works, provided $\mathcal{E}$ exists.

---

## 5. Component IV: measurability {#measurability}

### Preimages and measurable events

Measurability requires the preimage of every $B \in \mathcal{E}$ to belong to $\mathcal{F}$:

$$X_t^{-1}(B) = \{\, \omega \in \Omega : X_t(\omega) \in B \,\} \in \mathcal{F} \qquad \text{for all } B \in \mathcal{E}.$$

The left side is the **preimage** of $B$: the set of outcomes $\omega$ for which $X_t$ takes a value in $B$. The condition requires that set to be an event.

The condition matters because $\mathbb{P}$ is defined only on $\mathcal{F}$. The expression $\mathbb{P}(X_t \in B)$ is shorthand for $\mathbb{P}\big(X_t^{-1}(B)\big)$. If the preimage is not in $\mathcal{F}$, $\mathbb{P}$ has no value there, and $\mathbb{P}(X_t \in B)$ is undefined. The model assigns no probability to that set.

Measurability translates between two kinds of question. A question about values, such as whether the price is below 90, becomes a question about outcomes: which $\omega$ produce a price below 90. Measurability guarantees that $\mathbb{P}$ answers the second question.

**Measurable at each $t$ versus jointly measurable.** The definition requires each $X_t$ to be measurable on its own. That does not make the map $(t, \omega) \mapsto X_t(\omega)$ measurable on $T \times \Omega$. Joint measurability is a strictly stronger property. For an example, take $T = [0,1]$, let $V \subseteq [0,1]$ be a set that has no length ([Section A](#app-a)), and set $X_t(\omega) = 1$ if $t \in V$ and 0 otherwise. Each $X_t$ is constant in $\omega$, so it is measurable, yet no path can be integrated in $t$. For a real-valued process, joint measurability makes every path measurable in time. If the process is non-negative, its time integral is an extended-valued random variable. For an integrable process, the integral is finite almost surely. [Practice] Continuous-time theory usually assumes joint measurability instead of deriving it. For a real-valued process on a time interval, right-continuous paths imply joint measurability. [Section K](#app-k) defines the $\sigma$-algebra on $T \times \Omega$.

> ### §5 Key takeaways
>
> 1. $\mathbb{P}(X_t \in B)$ means $\mathbb{P}$ of the preimage $X_t^{-1}(B)$. Measurability guarantees the preimage is an event. Without it, the probability is undefined.
> 2. The probability measure assigns values only to events in $\mathcal{F}$. Measurability connects each $B \in \mathcal{E}$ to such an event.
> 3. Measurability at each $t$ is weaker than joint measurability in $(t, \omega)$. For non-negative or integrable real-valued processes, joint measurability makes time integrals random variables.

---

## 6. Two readings: slices and paths {#readings}

A process $X_t(\omega)$ has two arguments, $t$ and $\omega$. Fixing either one gives a different object, and both views are standard.

- **Fix $t$, vary $\omega$.** The result is $X_t(\cdot)$, a single random variable. It describes the value at time $t$ across all possible outcomes, and has a distribution. Its mean and variance exist when the required moments are finite. This chapter calls it the **slice** at $t$.
- **Fix $\omega$, vary $t$.** The result is $t \mapsto X_t(\omega)$, a **sample path**, or **path** for short. A path is an ordinary deterministic function of time.

A stochastic process can be represented as a random function. Each $\omega$ specifies a path, and $\mathbb{P}$ assigns probabilities to measurable collections of outcomes.

Both readings appear in practice. A Monte Carlo simulation draws many outcomes and generates one path for each. A risk measure at a fixed horizon, such as a 10-day value at risk, uses a slice. A rule that depends on the path the price takes, such as a stop-loss, a drawdown limit, or a barrier option, uses whole paths.

The figure below shows both readings for a **simple random walk**. The walk starts at 0. At each step it moves up or down by 1, with equal probability and independently across steps. Each faint line is one path, produced by one $\omega$ from the same $\Omega$. A vertical cut at a fixed $t$ crosses every path. The spread of the crossing points is the distribution of the single random variable $X_t$, also called the **marginal** distribution at $t$. That spread has standard deviation $\sqrt{t}$. After 100 steps, the standard deviation of the position is 10 units.

```{=html}
<style>
.rw-fig {
  --rw-ink: #10171B; --rw-rose: #A63D62; --rw-teal: #0B6E75;
  --rw-faint: #8A979D; --rw-rule: #DCE4E6; --rw-muted: #58666E;
  margin: 1.6rem 0; padding: 1.2rem 0;
  border-top: 1px solid var(--rw-rule); border-bottom: 1px solid var(--rw-rule);
  display: flex; flex-direction: column; gap: 0.8rem;
}
@media (prefers-color-scheme: dark) {
  .rw-fig {
    --rw-ink: #E4ECEE; --rw-rose: #E895B0; --rw-teal: #5FCBD0;
    --rw-faint: #6C7C83; --rw-rule: #222E34; --rw-muted: #97A7AE;
  }
}
.rw-fig canvas { display: block; width: 100%; height: auto; }
.rw-controls {
  display: flex; flex-wrap: wrap; align-items: center; gap: 0.7rem 1.2rem;
  font-size: 0.8rem; color: var(--rw-muted);
}
.rw-controls label { display: flex; align-items: center; gap: 0.55rem; }
.rw-val { font-variant-numeric: tabular-nums; color: var(--rw-teal); font-weight: 700; min-width: 3.6rem; }
.rw-fig input[type="range"] {
  -webkit-appearance: none; appearance: none;
  width: clamp(7rem, 30vw, 13rem); height: 2px;
  background: var(--rw-rule); border-radius: 2px; outline: none;
}
.rw-fig input[type="range"]::-webkit-slider-thumb {
  -webkit-appearance: none; appearance: none; width: 14px; height: 14px;
  border-radius: 50%; background: var(--rw-teal); cursor: pointer; border: none;
}
.rw-fig input[type="range"]::-moz-range-thumb {
  width: 14px; height: 14px; border-radius: 50%;
  background: var(--rw-teal); cursor: pointer; border: none;
}
.rw-fig input[type="range"]:focus-visible { outline: 2px solid var(--rw-teal); outline-offset: 4px; }
.rw-fig button {
  font: inherit; font-size: 0.76rem; font-weight: 600;
  color: inherit; background: transparent;
  border: 1px solid var(--rw-rule); border-radius: 2px;
  padding: 0.35rem 0.7rem; cursor: pointer;
}
.rw-fig button:hover { border-color: var(--rw-rose); }
.rw-fig button:focus-visible { outline: 2px solid var(--rw-rose); outline-offset: 3px; }
.rw-legend { display: flex; flex-wrap: wrap; gap: 0.35rem 1.3rem; font-size: 0.76rem; color: var(--rw-muted); }
.rw-legend span { display: flex; align-items: center; gap: 0.45rem; }
.rw-legend i { width: 1.1rem; height: 2px; border-radius: 2px; display: inline-block; }
.rw-cap { font-size: 0.85rem; color: var(--rw-muted); max-width: 42em; }
</style>

<figure class="rw-fig">
  <div><canvas id="rw-canvas" aria-label="An ensemble of random-walk sample paths with a movable time slice showing the marginal distribution at that time."></canvas></div>
  <div class="rw-controls">
    <label for="rw-slider">Slice at t</label>
    <input id="rw-slider" type="range" min="4" max="180" value="96" step="1">
    <span class="rw-val" id="rw-val">t = 96</span>
    <button id="rw-reseed" type="button">Draw a new ensemble</button>
  </div>
  <div class="rw-legend">
    <span><i style="background:var(--rw-rose)"></i> one &omega; &mdash; a single sample path</span>
    <span><i style="background:var(--rw-teal)"></i> one t &mdash; the marginal of X<sub>t</sub></span>
    <span><i style="background:var(--rw-faint)"></i> &plusmn; &radic;t (one standard deviation)</span>
  </div>
  <figcaption class="rw-cap">A random walk on T = {0, 1, &hellip;, 180}. Each faint line is the path for one outcome &omega;. The histogram shows the simulated values at the selected time t. The distribution of X<sub>t</sub> has standard deviation &radic;t.</figcaption>
</figure>

<script>
(function () {
  var fig = document.querySelector(".rw-fig");
  var canvas = document.getElementById("rw-canvas");
  var ctx = canvas.getContext("2d");
  var slider = document.getElementById("rw-slider");
  var valOut = document.getElementById("rw-val");
  var STEPS = 180, NPATHS = 140, seed = 20260801, paths = [];

  function mulberry32(a) {
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function build(s) {
    var rnd = mulberry32(s);
    paths = [];
    for (var i = 0; i < NPATHS; i++) {
      var w = new Float64Array(STEPS + 1), v = 0;
      for (var n = 1; n <= STEPS; n++) { v += rnd() < 0.5 ? -1 : 1; w[n] = v; }
      paths.push(w);
    }
  }

  function cssVar(name) { return getComputedStyle(fig).getPropertyValue(name).trim(); }

  function draw() {
    var cssW = canvas.parentElement.clientWidth;
    if (!cssW) return;
    var cssH = Math.max(230, Math.min(340, Math.round(cssW * 0.44)));
    var dpr = window.devicePixelRatio || 1;
    canvas.width = Math.round(cssW * dpr);
    canvas.height = Math.round(cssH * dpr);
    canvas.style.height = cssH + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, cssW, cssH);

    var ink = cssVar("--rw-ink"), rose = cssVar("--rw-rose"), teal = cssVar("--rw-teal");
    var faint = cssVar("--rw-faint"), rule = cssVar("--rw-rule");
    var padL = 10, padR = 10, padT = 14, padB = 22;
    var plotW = cssW - padL - padR, plotH = cssH - padT - padB;
    var yMid = padT + plotH / 2;
    var yScale = (plotH / 2) / (3.5 * Math.sqrt(STEPS));
    var X = function (n) { return padL + (n / STEPS) * plotW; };
    var Y = function (v) { return yMid - v * yScale; };

    ctx.strokeStyle = rule; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(padL, yMid); ctx.lineTo(padL + plotW, yMid); ctx.stroke();

    ctx.strokeStyle = faint; ctx.globalAlpha = 0.6; ctx.setLineDash([3, 4]);
    [1, -1].forEach(function (sgn) {
      ctx.beginPath();
      for (var n = 0; n <= STEPS; n++) {
        var y = Y(sgn * Math.sqrt(n));
        if (n === 0) ctx.moveTo(X(n), y); else ctx.lineTo(X(n), y);
      }
      ctx.stroke();
    });
    ctx.setLineDash([]); ctx.globalAlpha = 1;

    ctx.strokeStyle = ink; ctx.lineWidth = 1; ctx.globalAlpha = 0.085;
    for (var i = 1; i < paths.length; i++) {
      ctx.beginPath();
      for (var n2 = 0; n2 <= STEPS; n2++) {
        var yy = Y(paths[i][n2]);
        if (n2 === 0) ctx.moveTo(X(n2), yy); else ctx.lineTo(X(n2), yy);
      }
      ctx.stroke();
    }
    ctx.globalAlpha = 1;

    var tSel = parseInt(slider.value, 10), xSel = X(tSel);
    var vals = paths.map(function (p) { return p[tSel]; });
    var lo = Math.min.apply(null, vals), hi = Math.max.apply(null, vals);
    var bins = 22, span = Math.max(hi - lo, 1), counts = new Array(bins).fill(0);
    vals.forEach(function (v) {
      counts[Math.min(bins - 1, Math.floor(((v - lo) / span) * bins))]++;
    });
    var maxC = Math.max.apply(null, counts);
    var histW = Math.min(78, plotW * 0.2), barH = (span * yScale) / bins;

    ctx.fillStyle = teal; ctx.globalAlpha = 0.28;
    for (var b = 0; b < bins; b++) {
      if (!counts[b]) continue;
      ctx.fillRect(xSel + 1, Y(lo + ((b + 1) / bins) * span), (counts[b] / maxC) * histW, Math.max(barH, 1.2));
    }
    ctx.globalAlpha = 1;

    ctx.strokeStyle = teal; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(xSel, padT); ctx.lineTo(xSel, padT + plotH); ctx.stroke();

    ctx.strokeStyle = rose; ctx.lineWidth = 1.9; ctx.lineJoin = "round";
    ctx.beginPath();
    for (var n3 = 0; n3 <= STEPS; n3++) {
      var y3 = Y(paths[0][n3]);
      if (n3 === 0) ctx.moveTo(X(n3), y3); else ctx.lineTo(X(n3), y3);
    }
    ctx.stroke();

    ctx.fillStyle = rose;
    ctx.beginPath(); ctx.arc(xSel, Y(paths[0][tSel]), 3.4, 0, Math.PI * 2); ctx.fill();

    ctx.fillStyle = faint; ctx.font = "11px system-ui, -apple-system, Helvetica, Arial, sans-serif";
    ctx.textAlign = "left"; ctx.fillText("t = 0", padL, cssH - 7);
    ctx.textAlign = "right"; ctx.fillText("t = " + STEPS, padL + plotW, cssH - 7);
  }

  slider.addEventListener("input", function () {
    valOut.textContent = "t = " + slider.value;
    draw();
  });
  document.getElementById("rw-reseed").addEventListener("click", function () {
    seed = (seed + 8677) | 0; build(seed); draw();
  });

  var lastW = -1;
  function onResize() {
    var w = canvas.parentElement.clientWidth;
    if (w === lastW) return;
    lastW = w; draw();
  }
  if (window.ResizeObserver) new ResizeObserver(onResize).observe(canvas.parentElement);
  else window.addEventListener("resize", onResize);

  var mq = window.matchMedia("(prefers-color-scheme: dark)");
  if (mq.addEventListener) mq.addEventListener("change", draw);

  build(seed);
  draw();
})();
</script>
```

```{=latex}
\begin{center}
\includegraphics[width=\linewidth]{quant-research/figures/random_walk_ensemble.pdf}
\end{center}
```

> ### §6 Key takeaways
>
> 1. Fixing the time gives a random variable, the slice. Fixing the outcome gives a deterministic function of time, the path.
> 2. A process is a random function: one $\omega$ selects one complete path.
> 3. Risk at a fixed horizon depends on slices. Path-dependent rules and payoffs depend on paths. A model can match every slice and still get the joint behavior across times wrong ([§7](#fdd)).

---

## 7. Finite-dimensional distributions {#fdd}

The **law** of a process specifies its distribution on path space. The law is the probability measure the process induces on the **path space** $E^T$. Path space is the set of all functions from $T$ to $E$, equipped with the product $\sigma$-algebra of [Section K](#app-k). Formally, the law is the pushforward of $\mathbb{P}$ through the map $\omega \mapsto (X_t(\omega))_{t \in T}$, which sends each outcome to its path ([Section H](#app-h) defines pushforwards). One way to specify this law is to state the joint distribution of the process at every finite set of distinct times $t_1, \dots, t_n \in T$:

$$\mu_{t_1 \dots t_n}(B) = \mathbb{P}\big((X_{t_1}, \dots, X_{t_n}) \in B\big) \qquad \text{for measurable } B \subseteq E^n.$$

Each $\mu_{t_1 \dots t_n}$ is an ordinary probability distribution on $E^n$: the joint distribution of $n$ values of the process. The family of all of them, over every finite choice of times, is the process's **finite-dimensional distributions**.

The **Kolmogorov extension theorem** ([Kallenberg, 2021](https://doi.org/10.1007/978-3-030-61871-1){target="_blank"}) establishes the existence of a process from a consistent family of finite-dimensional distributions. Consistency requires two properties. First, dropping a time gives the smaller distribution:

$$\mu_{t_1 \dots t_n}(B \times E) = \mu_{t_1 \dots t_{n-1}}(B) \qquad \text{for measurable } B \subseteq E^{n-1}.$$

The left side places no condition on the value at $t_n$, so it must equal the distribution of the first $n - 1$ values. Second, listing the same times in a different order permutes the coordinates of the measure to match. Every process satisfies both conditions automatically, because all of its finite-dimensional distributions come from the same random variables. The theorem says the conditions are also sufficient. It applies to state spaces such as $\mathbb{R}^d$ and, more generally, to any complete separable metric space with its Borel $\sigma$-algebra. For such a space, the theorem guarantees a probability space and a process with exactly those finite-dimensional distributions.

Three properties specify the finite-dimensional distributions of Brownian motion without an explicit choice of $\Omega$. First, $W_0 = 0$. Second, increments over non-overlapping time intervals are independent. Third, $W_t - W_s \sim \mathcal{N}(0, t - s)$ for $s \le t$. These properties fix every finite-dimensional distribution. For times $t_1 < \dots < t_n$, each $W_{t_k}$ is a sum of independent normal increments, so the vector $(W_{t_1}, \dots, W_{t_n})$ is jointly normal with mean zero and covariance $\operatorname{Cov}(W_s, W_t) = \min(s, t)$. The resulting family is consistent, and the theorem supplies a process.

**Marginal and joint distributions.** The finite-dimensional distributions include joint distributions across times, not only the distribution at each single time. To see the difference, let $Z$ be one standard normal draw and set $Y_t = \sqrt{t}\, Z$. At every $t$, $Y_t \sim \mathcal{N}(0, t)$, the same distribution as $W_t$. Every path of $Y$, however, is the same curve rescaled by one draw, so the correlation between $Y_1$ and $Y_4$ is 1. For Brownian motion, the covariance formula above gives a correlation between $W_1$ and $W_4$ of $1 / \sqrt{1 \cdot 4} = 0.5$. The two processes have the same distribution at each time, but different joint distributions at every pair of distinct positive times. Derivatives pricing has the same gap. Vanilla option prices across all strikes at each expiry determine the risk-neutral distribution of the asset price at that expiry, one expiry at a time. A barrier or forward-start option depends on the joint distribution across dates, so two models calibrated to the same vanilla prices can still disagree about its price.

**Path regularity.** Two processes can share every finite-dimensional distribution while one has continuous paths and the other does not. For an example, let $T = [0,1]$, let $\tau$ be uniform on $[0,1]$, and compare the zero process with $J_t = \mathbb{1}\{t = \tau\}$, which equals 1 when $t = \tau$ and 0 otherwise. At each fixed $t$, $J_t$ differs from 0 only when $\tau = t$, which has probability zero. At any $n$ fixed times, the probability that $J$ is non-zero at one of them is at most a sum of $n$ zeros. So the two processes have the same finite-dimensional distributions. Yet every path of the zero process is continuous, and every path of $J$ jumps to 1 at the time $\tau$.

Processes that agree at each fixed $t$ with probability one are called **modifications** of each other. They can still differ in a property that involves uncountably many times at once, such as continuity of the path. A continuous modification therefore needs a separate argument. One example is the Kolmogorov–Chentsov criterion. It produces a continuous modification when the increments $X_t - X_s$ shrink fast enough, on average, as $s$ approaches $t$ ([Kallenberg, 2021](https://doi.org/10.1007/978-3-030-61871-1){target="_blank"}; [Çınlar, 2011](https://doi.org/10.1007/978-0-387-87859-1){target="_blank"}). [Section K](#app-k) explains why the finite-dimensional distributions do not determine all path properties.

> ### §7 Key takeaways
>
> 1. A model specifies a process through its finite-dimensional distributions, the joint laws at every finite set of times. On a complete separable metric state space with its Borel $\sigma$-algebra, the Kolmogorov extension theorem constructs a process from a consistent family.
> 2. Distributions at single times do not determine the finite-dimensional distributions. $\sqrt{t}\,Z$ and Brownian motion have the same distribution at each time, but different joint distributions for distinct positive times.
> 3. The finite-dimensional distributions do not determine path properties such as continuity. Path regularity needs its own argument.

---

## 8. Filtrations and adaptedness {#filtrations}

A filtration extends the definition by specifying the information available at each time.

When the index set $T$ is ordered, a **filtration** is a family of $\sigma$-algebras $(\mathcal{F}_t)_{t \in T}$ inside $\mathcal{F}$ that grows with time:

$$\mathcal{F}_s \subseteq \mathcal{F}_t \subseteq \mathcal{F} \qquad \text{for all } s \le t.$$

$\mathcal{F}_t$ represents the events whose truth is known by time $t$. The inclusion requires information available at one time to remain available later. An event settled at time $s$ stays settled at every later time $t$. A probability space together with a filtration, $(\Omega, \mathcal{F}, (\mathcal{F}_t)_{t \in T}, \mathbb{P})$, is a **filtered probability space**. [Section B](#app-b) works through a small filtration in full.

A process is **adapted** to the filtration if $X_t$ is $\mathcal{F}_t$-measurable for every $t$, meaning $X_t^{-1}(B) \in \mathcal{F}_t$ for every $B \in \mathcal{E}$. Every question about the value at time $t$ is then settled by time $t$, so the value is known by time $t$. Every process is adapted to its own **natural filtration** $\mathcal{F}_t^X = \sigma(X_s : s \le t)$, the information revealed by observing $X$ up to time $t$. Here $\sigma(\cdot)$ denotes the smallest $\sigma$-algebra for which every listed random variable is measurable ([Section C](#app-c)). [Section G](#app-g) makes "known by time $t$" concrete: a real-valued $\mathcal{F}_t^X$-measurable quantity is a function of the observed values $X_s$ for $s \le t$.

Martingales, stopping times, and stochastic integrals all rely on adaptedness, because their definitions restrict which information is available at each time. A **martingale** is an adapted, integrable process whose conditional expectation at any later time, given the information at time $s$, equals its value at $s$ ([Section J](#app-j)). A **stopping time** is a random time whose arrival is known when it happens. For a continuous adapted price process and a fixed closed barrier, the first hitting time is an example. Formally, the event that the stopping time has occurred by time $t$ belongs to $\mathcal{F}_t$. A **stochastic integral** accumulates the gains of a position that the investor chooses from the information available before each move of the price.

Adaptedness is also the formal version of the rule against lookahead bias in a backtest. A signal at time $t$ must be $\mathcal{F}_t$-measurable, where $\mathcal{F}_t$ is the information available at $t$. A signal that is not $\mathcal{F}_t$-measurable uses information unavailable at time $t$, so the backtest cannot represent a decision made at that time. Three violations are typical. A signal uses a day's closing price to trade at that same close. Fundamentals carry the fiscal period end as their date instead of the release date. A feature is standardized with statistics from the full sample.

> ### §8 Key takeaways
>
> 1. A filtration is a growing family of $\sigma$-algebras. $\mathcal{F}_t$ holds the events settled by time $t$.
> 2. A process is adapted when its value at each time is known at that time. Martingales, stopping times, and stochastic integrals all require it.
> 3. Lookahead bias is a failure of adaptedness: a signal that is not measurable with respect to the information available at its timestamp.

```{=latex}
\newpage
```

## 9. Examples and equivalences {#instantiated}

The table applies the definition to five standard processes. Each row names the sample space, the index set, and the state space, then the property that characterizes the process.

| Process | $\Omega$ | $T$ | $(E, \mathcal{E})$ | Character |
|---|---|---|---|---|
| Simple random walk | $\{-1, +1\}^{\mathbb{N}}$ | $\{0,1,2,\dots\}$ | $(\mathbb{Z}, 2^{\mathbb{Z}})$ | $X_n$ sums the first $n$ steps of $\omega$; increments independent |
| Brownian motion | $C([0,\infty), \mathbb{R})$ with Wiener measure | $[0,\infty)$ | $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$ | $W_0 = 0$; independent increments, $W_t - W_s \sim \mathcal{N}(0, t-s)$; continuous paths, almost surely nowhere differentiable |
| Poisson process | Increasing sequences of arrival times | $[0,\infty)$ | $(\mathbb{N}_0, 2^{\mathbb{N}_0})$ | $N_t$ counts arrivals; independent increments whose distribution depends only on the interval length; right-continuous paths, jumps of size 1 |
| Weather chain | $\{\text{sun},\text{rain}\}^{\mathbb{N}_0}$ | $\{0,1,2,\dots\}$ | $(\{\text{sun},\text{rain}\}, 2^E)$ | Markov: the next state depends only on the present state |
| i.i.d. noise | $\mathbb{R}^{\mathbb{Z}}$ with a product measure | $\mathbb{Z}$ | $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$ | Independent values with the same distribution at every index |

In the Brownian row, $C([0,\infty), \mathbb{R})$ is the set of continuous functions from $[0,\infty)$ to $\mathbb{R}$, and Wiener measure is the law of Brownian motion on that set. In the last row, i.i.d. means independent and identically distributed.

The last row shows that the definition requires no dependence between the $X_t$. It also requires no common distribution and no meaningful order. Each named class of processes adds one such property. Its theorems follow from that addition. Markov chains add a rule for how the next state depends on the present one. Stationary processes add invariance under shifts in time.

```{=latex}
\newpage
```

### Equivalences

Several objects in this chapter have more than one description, and a few pairs that look alike are different. The table collects both kinds.

| Objects | Relationship | Section |
|---|---|---|
| A family $(X_t)_{t \in T}$; a single map on $T \times \Omega$; a random element of $E^T$ with the product $\sigma$-algebra | One process, three descriptions | [§1](#definition), [§7](#fdd), [K](#app-k) |
| A random vector in $\mathbb{R}^d$; a process with $T = \{1, \dots, d\}$ | The same object | [§3](#index-set) |
| A $\sigma$-algebra on a finite set; a partition of that set | Same information | [B](#app-b) |
| A $\sigma$-algebra; a list of answerable questions; an observer's information | One object, three readings | [B](#app-b) |
| $Y$ is $\sigma(X)$-measurable; $Y = g(X)$ for a measurable $g$ | Equivalent for real-valued $Y$ (Doob–Dynkin) | [G](#app-g) |
| Adapted to the available information; free of lookahead | Equivalent | [§8](#filtrations) |
| Law; distribution | Two names for $\mathbb{P} \circ X^{-1}$ | [H](#app-h) |
| Probability density function; probability mass function | One Radon–Nikodym density, against Lebesgue measure or against counting measure on a countable set | [H](#app-h) |
| $\mathbb{E}[X \mid \mathcal{G}]$ for square-integrable $X$; orthogonal projection onto square-integrable $\mathcal{G}$-measurable variables | Equal, up to a null set | [J](#app-j) |
| Measurable at each $t$; jointly measurable in $(t, \omega)$ | Different: joint is strictly stronger | [§5](#measurability) |
| Same distribution at each time; same finite-dimensional distributions | Different: the second is strictly stronger | [§7](#fdd) |
| Same finite-dimensional distributions; same path properties | Different: the first does not imply the second | [§7](#fdd), [K](#app-k) |

> ### Part I key takeaways
>
> 1. A process is a family of measurable functions on $\Omega$. Evaluating those functions at an outcome $\omega$ gives one sample path.
> 2. One outcome $\omega$ fixes the whole path in the definition. A simulation constructs a path by stepping forward, drawing a shock, and stepping again.
> 3. The shared probability space turns joint statements across times into events. Random variables on separate spaces have no joint distribution, so dependence between them is undefined.
> 4. Measurability decides whether $\mathbb{P}(X_t \in B)$ is defined at all.
> 5. The finite-dimensional distributions identify the law but not the path properties. Information enters through a filtration, and adaptedness requires values to depend only on information available at their timestamps.

```{=latex}
\newpage
```

# Part II — Appendix: measure-theoretic foundations {#part-ii}

Part II defines the terms that Part I uses, starting from sets. Sections A–F build the probability space in steps: sets, $\sigma$-algebras, measurable spaces, measures, and probability spaces. Sections G–I describe the objects defined on it: measurable functions, distributions, and expectation. Sections J and K cover independence, conditioning, and product spaces. A glossary follows.

Each entry starts with the idea in words, gives the formal definition, and then points back to the place in Part I that relies on it. For proofs, [Literature](#literature) describes the standard texts and the measure theory they assume.

Part II uses $(U, \mathcal{U})$ and $(V, \mathcal{V})$ for generic measurable spaces, so that $X$ stays reserved for random variables and processes.

---

## A. Probabilities of sets of outcomes {#app-a}

The elementary definition of probability, favorable outcomes divided by total outcomes, needs finitely many equally likely outcomes. Its natural extension gives each outcome a weight and adds the weights, which works whenever the outcomes can be listed one by one. A uniform distribution on $[0,1]$ requires a different construction. Each individual point has probability zero, while the interval has probability one. Countable sums of point probabilities cannot describe this distribution.

A probability measure assigns numbers to sets of outcomes. The event "the point lands in $[0, \tfrac14]$" has probability $\tfrac14$, under the uniform distribution. Assigning sizes to sets is the subject of measure theory, which studies consistent notions of size for the subsets of a space.

> Length, area, volume, mass, and probability are all **measures**. Each satisfies the measure axioms below. A probability measure also assigns size 1 to the whole space. Results about measures, integrals, and limits therefore apply to probability when their assumptions hold.

Vitali's construction produces subsets of $[0,1]$ to which Lebesgue length cannot extend. Such an extension cannot preserve countable additivity, translation invariance, and length 1 for $[0,1]$ together. Translation-invariant means that shifting a set does not change its size.

The construction works as follows. Two numbers in $[0,1)$ are equivalent when their difference is rational. The construction uses the axiom of choice to pick one number from each equivalence class. Shifting the chosen set by each rational in $[0,1)$, wrapping around at 1, gives countably many disjoint copies that together fill $[0,1)$. Translation invariance gives every copy the same length. Countable additivity then makes the total either 0 or infinite, never 1.

Measure theory preserves countable additivity to support results about limits. A measure is defined on a specified collection of subsets, which need not include every subset. That collection is a $\sigma$-algebra ([Section B](#app-b)).

[§2](#probability-space) relies on this restriction. For a uniform distribution on an interval with Lebesgue measure, $\mathcal{F}$ excludes nonmeasurable subsets.

---

## B. $\sigma$-algebras and measurable sets {#app-b}

A $\sigma$-algebra specifies the subsets on which a measure is defined. It includes complements and countable unions of its members, so these operations preserve measurability.

**Definition.** Let $U$ be a set. A collection $\mathcal{U}$ of subsets of $U$ is a **$\sigma$-algebra** on $U$ if:

  (i) $U \in \mathcal{U}$;
  (ii) $A \in \mathcal{U} \implies U \setminus A \in \mathcal{U}$ (closed under complement);
  (iii) $A_1, A_2, \dots \in \mathcal{U} \implies \bigcup_n A_n \in \mathcal{U}$ (closed under countable union).

Members of $\mathcal{U}$ are called **measurable sets**, and in probability they are called **events**. The $\sigma$ stands for countability.

The three axioms imply more. Axioms (i) and (ii) give $\emptyset \in \mathcal{U}$. De Morgan's laws turn countable unions into countable intersections, so $\mathcal{U}$ is also closed under countable intersection and under set difference. Together these axioms say that $\mathcal{U}$ is closed under every operation built from countably many of its sets.

### Interpretation as events

Each measurable subset $A \in \mathcal{U}$ represents the event that the outcome belongs to $A$. The axioms then become rules about questions. If the question for $A$ is admissible, so is the question "not $A$." If the questions for $A_1, A_2, \dots$ are admissible, so is the question "at least one of them." A $\sigma$-algebra is a collection of questions closed under these logical operations. Any question built from countably many admissible questions is admissible.

Closure under arbitrary unions would require every subset to be measurable whenever single points are measurable, as they are in $\mathbb{R}$ with its Borel $\sigma$-algebra. Every subset is the union of its points, so $\mathcal{U}$ would contain every subset. That is the power set, which [Section A](#app-a) showed cannot carry length. Closure under countable unions supports limits of sequences without requiring every subset to be measurable.

### Interpretation as information

A $\sigma$-algebra can also represent the events whose occurrence an observer can determine. Inclusion then expresses a comparison of information: an observer with a larger $\sigma$-algebra can distinguish at least as many events. This interpretation defines filtrations.

- $\{\emptyset, U\}$, the **trivial** $\sigma$-algebra, describes an observer who knows only that some outcome occurred. Every real-valued random variable measurable with respect to it is constant.
- $2^U$, the **power set**, allows the observer to distinguish every subset. It works for a countable $U$. On an interval it cannot support a countably additive, translation-invariant extension of length ([Section A](#app-a)).
- **The $\sigma$-algebra of a partition.** The unions of blocks of a partition of $U$ form a $\sigma$-algebra. The observer can tell which block occurred, but not which point inside the block. Every finite $\sigma$-algebra has this form, so on a finite set a $\sigma$-algebra and a partition carry the same information.

**Worked example: two coin flips.** Let $\Omega = \{\mathrm{HH}, \mathrm{HT}, \mathrm{TH}, \mathrm{TT}\}$. Before any flip, the observer cannot tell any outcomes apart. After the first flip, the observer knows which half contains the outcome. After the second flip, the observer knows the outcome.

```
F0    [ HH  HT  TH  TT ]                 knows nothing
F1    [ HH  HT ][ TH  TT ]               knows the first flip
F2    [ HH ][ HT ][ TH ][ TT ]           knows everything
```

The partition gets finer and the $\sigma$-algebra grows: $\mathcal{F}_0 \subset \mathcal{F}_1 \subset \mathcal{F}_2$. $\mathcal{F}_0$ contains two events, $\mathcal{F}_1$ contains four, and $\mathcal{F}_2$ contains all 16 subsets of $\Omega$. That increasing chain is a filtration ([§8](#filtrations)).

Part I uses both readings. The $\mathcal{F}$ of [§2](#probability-space) and the $\mathcal{E}$ of [§4](#state-space) specify measurable sets, while the filtration of [§8](#filtrations) represents information available over time.

---

## C. Generation and Borel sets {#app-c}

A generating collection specifies a $\sigma$-algebra without listing every measurable set. The generated $\sigma$-algebra is the smallest one that contains the specified collection.

**Definition: generated $\sigma$-algebra.** For any collection $\mathcal{C}$ of subsets of $U$, $\sigma(\mathcal{C})$ is the smallest $\sigma$-algebra that contains $\mathcal{C}$. Equivalently, it is the intersection of all $\sigma$-algebras that contain $\mathcal{C}$.

Two facts make the definition work. The power set is a $\sigma$-algebra that contains $\mathcal{C}$, so at least one such $\sigma$-algebra exists. An intersection of $\sigma$-algebras is again a $\sigma$-algebra, because their common members satisfy each closure axiom. So the smallest one exists and is unique.

**Definition: Borel $\sigma$-algebra.** $\mathcal{B}(\mathbb{R}) = \sigma(\{\text{open subsets of } \mathbb{R}\})$. The open intervals generate the same $\sigma$-algebra, and so do the rays $(-\infty, a]$ with $a \in \mathbb{Q}$. The same construction defines the Borel $\sigma$-algebra of any topological space.

The Borel sets are the default answer to the question of which subsets of $\mathbb{R}$ to measure. They include every interval, every open set, every closed set, every countable set, and every set built from these by countable operations. The Borel $\sigma$-algebra has strictly fewer members than the power set. $\mathcal{B}(\mathbb{R})$ has the cardinality of the continuum, while $2^{\mathbb{R}}$ is strictly larger, so most subsets of $\mathbb{R}$ are not Borel.

> Generation also gives "information" a formal definition. For a random variable $X$ with values in $(E, \mathcal{E})$, the $\sigma$-algebra $\sigma(X) = \{X^{-1}(B) : B \in \mathcal{E}\}$ is the information carried by knowing $X$. The preimages already form a $\sigma$-algebra ([Section G](#app-g) shows why). It is the smallest $\sigma$-algebra on $\Omega$ for which $X$ is measurable. For a family of random variables, the preimages of all of them together need not form a $\sigma$-algebra. So $\sigma(X_s : s \le t)$ is the $\sigma$-algebra they generate. It is the smallest one for which every $X_s$ with $s \le t$ is measurable. The natural filtration $\mathcal{F}_t^X = \sigma(X_s : s \le t)$ is the information gathered by observing the process up to time $t$ ([§8](#filtrations)).

The default state space of [§4](#state-space), $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$, uses the Borel $\sigma$-algebra.

---

## D. Measurable spaces {#app-d}

A measurable space is a set together with its collection of measurable subsets. A measure can then assign sizes to those subsets.

**Definition.** A **measurable space** is a pair $(U, \mathcal{U})$, where $U$ is a set and $\mathcal{U}$ is a $\sigma$-algebra on $U$.

The $\sigma$-algebra specifies the domain of a measure without assigning measure values. Different measures can therefore be defined on the same measurable space.

Topological and measurable spaces specify different families of subsets. A topological space is a set plus a chosen family of subsets, the open sets, which makes continuity expressible. A measurable space is a set plus a chosen family of subsets, the measurable sets, which makes measurement expressible. Their closure axioms differ because they support different operations.

For this reason the definition of a stochastic process requires the state space to be a measurable space $(E, \mathcal{E})$ rather than a bare set $E$ ([§4](#state-space)). Without $\mathcal{E}$, the definition does not specify which sets $B$ must have measurable preimages under $X_t$.

---

## E. Measure: a consistent notion of size {#app-e}

A measure assigns a size to each measurable set, and the sizes of disjoint pieces add up to the size of the whole.

**Definition.** Given a measurable space $(U, \mathcal{U})$, a **measure** is a function $\mu : \mathcal{U} \to [0, \infty]$ with

  (i) $\mu(\emptyset) = 0$;
  (ii) $\mu\big(\bigcup_n A_n\big) = \sum_n \mu(A_n)$ for every sequence of pairwise disjoint $A_n \in \mathcal{U}$ (**countable additivity**).

The triple $(U, \mathcal{U}, \mu)$ is a **measure space**.

Countable additivity supports limits of increasing sequences of measurable sets, which finite additivity alone does not guarantee. It gives **continuity of measure**: if $A_1 \subseteq A_2 \subseteq \cdots$ increase to $A$, then $\mu(A_n) \uparrow \mu(A)$. For such an increasing sequence, the measure of the union equals the limit of the measures. The laws of large numbers, martingale convergence, and the construction of the integral all depend on this property.

Two consequences follow at once. **Monotonicity:** $A \subseteq B$ implies $\mu(A) \le \mu(B)$. **Countable subadditivity:** $\mu(\bigcup_n A_n) \le \sum_n \mu(A_n)$, with no disjointness required. Continuity also holds for decreasing sequences of sets, provided the first set has finite measure. Without that proviso it can fail. The rays $[n, \infty)$ all have infinite length, yet they decrease to the empty set.

The table lists four standard measures.

| Measure | Definition | Role |
|---|---|---|
| Counting measure | $\mu(A) = \#A$, the number of elements of $A$ | Turns integration into summation |
| Lebesgue $\lambda$ | On $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$, the unique translation-invariant measure with $\lambda([0,1]) = 1$ | Formalizes length, and in $\mathbb{R}^d$ volume |
| Dirac $\delta_x$ | $\delta_x(A) = 1$ if $x \in A$, and 0 otherwise | Puts all the mass at one point |
| Probability | Any measure with $\mu(U) = 1$ | Assigns total measure one |

The probability measure $\mathbb{P}$ of [§2](#probability-space) is a measure of this kind.

---

## F. Probability space: a measure normalized to one {#app-f}

A probability space is a measure space whose total size is one, with the sizes read as probabilities.

**Definition.** A **probability space** is a measure space $(\Omega, \mathcal{F}, \mathbb{P})$ with $\mathbb{P}(\Omega) = 1$. The axioms are $\mathbb{P}(A) \ge 0$ for all $A \in \mathcal{F}$, $\mathbb{P}(\Omega) = 1$, and $\mathbb{P}$ is countably additive over disjoint sequences. In modern form, these are the Kolmogorov axioms. The original 1933 statement uses finite additivity plus a continuity axiom, which together amount to countable additivity ([Kolmogorov, 1933](https://archive.org/details/kolmogorov_202112){target="_blank"}).

Probability uses the following names for the components of a normalized measure space:

| Symbol | Name | Meaning |
|---|---|---|
| $\Omega$ | Sample space | The set of all possible complete outcomes |
| $\omega \in \Omega$ | Outcome | One fully specified outcome of the model |
| $A \in \mathcal{F}$ | Event | A set of outcomes that receives a probability |
| $\mathbb{P}(A)$ | Probability | A number in $[0,1]$, by monotonicity and normalization |

Two definitions describe events of probability zero. A **null set** is an event $A$ with $\mathbb{P}(A) = 0$. A statement holds **almost surely** (a.s.) if the outcomes where it fails lie inside a null set. Almost-sure statements allow exceptional outcomes with total probability zero. The space of continuous paths that carries Brownian motion ([§9](#instantiated)) contains smooth paths, such as the constant path at zero. The theorem that Brownian paths are nowhere differentiable therefore cannot hold for every outcome. It shows instead that the outcomes where it fails, taken together, form a null set.

Completeness determines whether subsets of null sets are measurable. A measure space is **complete** if every subset of a null set is measurable, with measure zero. The probability axioms allow incomplete spaces. Completing a space makes every subset of a null set measurable without changing the probabilities of existing events. [Practice] Completing probability spaces is the usual convention. Continuous-time theory usually also assumes that $\mathcal{F}_0$ contains every null set and that the filtration is right-continuous, meaning $\mathcal{F}_t = \bigcap_{u > t} \mathcal{F}_u$. Together these two assumptions are called the **usual conditions**. Completeness of the filtration ensures that a measurable modification of an adapted process remains adapted, even when its exceptional null set depends on time ([§7](#fdd)).

### Sets, measurable spaces, and probability spaces

The table summarizes the steps from a bare set to a probability space.

| Object | Name | What it adds |
|---|---|---|
| $U$ | A set | The underlying elements |
| $(U, \mathcal{U})$ | Measurable space | A $\sigma$-algebra specifying measurable subsets |
| $(U, \mathcal{U}, \mu)$ | Measure space | A countably additive measure assigning values in $[0,\infty]$ |
| $(\Omega, \mathcal{F}, \mathbb{P})$, $\mathbb{P}(\Omega)=1$ | Probability space | A measure with total mass one, interpreted as probability |

Each step retains the earlier structure and adds a component or condition. Probability measures satisfy the measure axioms, so results about measures apply whenever their assumptions hold. The probability space is Component I of the definition ([§2](#probability-space)).

---

## G. Measurable functions and random variables {#app-g}

A measurable function has a measurable preimage for every measurable set in its target space. A random variable is such a function on a probability space.

**Definition.** A function $f : (U, \mathcal{U}) \to (V, \mathcal{V})$ is **measurable** if $f^{-1}(B) \in \mathcal{U}$ for every $B \in \mathcal{V}$. A **random variable** is a measurable function on a probability space.

The definition uses preimages because they preserve complements and unions. The identities

$$f^{-1}(B^c) = \big(f^{-1}(B)\big)^c, \qquad f^{-1}\Big(\bigcup_n B_n\Big) = \bigcup_n f^{-1}(B_n)$$

hold for every function $f$. The image version of the first one fails unless $f$ is both one-to-one and onto. If $f$ is constant, for example, the image of any non-empty set is the same single point, so the image of a complement is not the complement of the image. As a result, the preimages of members of a $\sigma$-algebra form a $\sigma$-algebra. Their images need not do so. The definition states measurability in the direction that preserves the structure.

The same fact gives a practical test. The collection $\{B \subseteq V : f^{-1}(B) \in \mathcal{U}\}$ is itself a $\sigma$-algebra. If it contains a generating family, it contains the whole $\sigma$-algebra that family generates. For a real-valued function, the rays generate $\mathcal{B}(\mathbb{R})$ ([Section C](#app-c)), so it is enough to check

$$\{f \le a\} = f^{-1}\big((-\infty, a]\big) \in \mathcal{U} \qquad \text{for every } a \in \mathbb{R}.$$

Borel measurability then follows. Continuous functions are Borel measurable, and real-valued measurable functions remain measurable under sums, products, and composition with measurable maps. Countable suprema and infima and pointwise limits are also measurable whenever their values belong to the specified target space.

> A random variable is a fixed function $X : \Omega \to E$. Its realized value varies with the outcome $\omega$.

**Doob–Dynkin lemma: measurable functions of observations.** [Section C](#app-c) called $\sigma(X)$ the information in $X$. The Doob–Dynkin lemma makes that statement exact. Let $X$ be a random variable with values in any measurable space $(E, \mathcal{E})$, and let $Y$ be real-valued. Then $Y$ is $\sigma(X)$-measurable if and only if $Y = g(X)$ for some measurable function $g : E \to \mathbb{R}$ ([Kallenberg, 2021](https://doi.org/10.1007/978-3-030-61871-1){target="_blank"}). Measurability with respect to the $\sigma$-algebra generated by $X$ means that $Y$ is a measurable function of $X$. For the natural filtration, the observed path $(X_s)_{s \le t}$ takes the role of $X$ in the lemma. It is a random element of a path space, and the $\sigma$-algebra it generates is $\mathcal{F}_t^X$ ([Section K](#app-k)). So a real-valued $\mathcal{F}_t^X$-measurable quantity is a function of the observed values $X_s$ for $s \le t$. That is the precise sense of "known at time $t$" in [§8](#filtrations).

Part I treats each $X_t$ as a random variable in this sense ([§1](#definition), [§5](#measurability)).

---

## H. Distributions and pushforward measures {#app-h}

A random variable transfers the probability measure from $\Omega$ to the state space.

**Definition: law, or pushforward.** The **law** of $X$, also called its **distribution**, is the measure $\mu_X = \mathbb{P} \circ X^{-1}$ on $(E, \mathcal{E})$:

$$\mu_X(B) = \mathbb{P}\big(X^{-1}(B)\big) = \mathbb{P}(X \in B).$$

The law assigns each measurable set $B$ the probability of outcomes for which $X$ belongs to $B$. Measurability of $X$ makes this well defined, and $\mu_X$ is again a probability measure.

The law describes probabilities on the state space without specifying the original sample space. Random variables on different probability spaces can therefore have the same law. For example, one can model a fair coin on $\{0, 1\}$, or on $[0,1]$ with Lebesgue measure as $\mathbb{1}\{\omega \le \tfrac12\}$. The two models have the same law and serve every purpose that depends only on the law. A model specified through its law need not describe $\Omega$ explicitly. [§7](#fdd) applies the same idea to a whole process, whose law is a measure on the path space $E^T$.

On $\mathbb{R}$, the **cumulative distribution function** $F_X(a) = \mu_X((-\infty, a])$ encodes the law. The rays $(-\infty, a]$ generate $\mathcal{B}(\mathbb{R})$. The intersection of two rays is again a ray. A family closed under intersection in this way is a **$\pi$-system**. A uniqueness theorem says that two probability measures that agree on a $\pi$-system agree on the whole $\sigma$-algebra it generates. So the CDF determines the law.

A density describes a law relative to a reference measure $\nu$ on $E$. Suppose $\nu$ is **$\sigma$-finite**, meaning $E$ is a countable union of sets of finite $\nu$-measure. Suppose also that $\mu_X$ is **absolutely continuous** with respect to $\nu$, written $\mu_X \ll \nu$: every $\nu$-null set is also $\mu_X$-null. The **Radon–Nikodym theorem** then supplies a density $f$ with

$$\mu_X(B) = \int_B f \, d\nu \qquad \text{for every } B \in \mathcal{E}.$$

Integrating the density over a measurable set gives its probability ([Section I](#app-i) defines the integral). With $\nu$ equal to Lebesgue measure, $f$ is the probability density function. With $\nu$ equal to counting measure on a countable $E$, $f$ is the probability mass function. The countability matters, because counting measure is $\sigma$-finite only on a countable set. Probability density functions and probability mass functions therefore use the same integral definition, with different reference measures.

---

## I. Integration and expectation {#app-i}

The integral combines a function's values using a measure. For a probability measure, this integral is an average called expectation. The construction of the Lebesgue integral proceeds from indicators to non-negative measurable functions, then to integrable functions of either sign.

1. **Indicators.** The indicator $\mathbb{1}_A$ of a measurable set $A$ equals 1 on $A$ and 0 elsewhere, and $\int \mathbb{1}_A \, d\mu = \mu(A)$. Integrating an indicator returns the measure of its set.
2. **Simple functions.** A simple function is a finite combination $\varphi = \sum_i c_i \mathbb{1}_{A_i}$ of indicators of measurable sets $A_i$, with constants $c_i \ge 0$, and its integral is $\sum_i c_i \mu(A_i)$. Equivalent representations of $\varphi$ give the same integral.
3. **Non-negative measurable $f$.** $\int f \, d\mu = \sup\{\int \varphi \, d\mu : \varphi \text{ simple}, \, 0 \le \varphi \le f\}$. The integral is the best approximation from below by simple functions, and it may be $+\infty$.
4. **Integrable $f$.** Decompose $f = f^+ - f^-$ into its positive and negative parts, $f^+ = \max(f, 0)$ and $f^- = \max(-f, 0)$, and set $\int f \, d\mu = \int f^+ \, d\mu - \int f^- \, d\mu$. Both parts must be finite, which holds exactly when $\int |f| \, d\mu < \infty$.

An integral over a measurable set $A$ restricts the function to that set: $\int_A f \, d\mu = \int f \mathbb{1}_A \, d\mu$. [Section H](#app-h) and [Section J](#app-j) use this form.

**Expectation** is this integral with $\mu = \mathbb{P}$:

$$\mathbb{E}[X] = \int_\Omega X(\omega) \, \mathbb{P}(d\omega).$$

The expectation averages $X$ over outcomes, with $\mathbb{P}$ supplying the weights. As [Section A](#app-a) requires, the weights attach to sets of outcomes, through the simple functions of stage 2, rather than to single outcomes. The **change-of-variables formula** moves the computation from $\Omega$ to the state space, where the law is defined:

$$\int_\Omega g(X) \, d\mathbb{P} = \int_E g \, d\mu_X.$$

It holds for every measurable $g : E \to \mathbb{R}$ that is non-negative or satisfies $\mathbb{E}|g(X)| < \infty$. The formula shows that a density or a mass function alone suffices to compute $\mathbb{E}[g(X)]$, without reference to $\Omega$. When $\mu_X$ has density $f$ with respect to $\nu$ ([Section H](#app-h)), the right side becomes $\int_E g f \, d\nu$. This is the familiar $\int g(x) f(x) \, dx$ for Lebesgue measure, and the sum $\sum_x g(x) f(x)$ for counting measure. A Monte Carlo estimate approximates the left side directly. It averages $g(X(\omega))$ over many simulated outcomes. The mean of a slice in [§6](#readings) is an expectation in this sense.

> Lebesgue integration supports limit operations used in probability. A pointwise limit of Riemann-integrable functions need not be Riemann integrable. The indicator of the rationals in $[0,1]$ is the pointwise limit of indicators of finite sets. Each has Riemann integral zero, yet the limit has no Riemann integral. Its Lebesgue integral is zero. Lebesgue's theory provides monotone convergence, for non-negative functions that increase to a limit, and dominated convergence, for functions bounded in absolute value by one integrable function. Each theorem allows exchanging a limit and an integral. Fatou's lemma covers other non-negative sequences with an inequality. The integral of the limit inferior is at most the limit inferior of the integrals. These convergence theorems justify limit operations for sequences of random variables when their stated assumptions hold.

---

## J. Independence and conditioning {#app-j}

Independence says that learning one event does not change the probability of another. Conditioning says how to update an estimate when partial information arrives.

Events $A$ and $B$ are **independent** when $\mathbb{P}(A \cap B) = \mathbb{P}(A)\mathbb{P}(B)$. Two sub-$\sigma$-algebras $\mathcal{G}, \mathcal{H} \subseteq \mathcal{F}$ are independent when this holds for every $A \in \mathcal{G}$ and $B \in \mathcal{H}$. Random variables are independent when the $\sigma$-algebras they generate are independent.

Independence depends on the probability measure: the same two events can be independent under one $\mathbb{P}$ and dependent under another. "The first flip is heads" and "the second flip is heads" are independent for fair, independent coins. They are dependent under a measure in which the second flip tends to repeat the first.

Conditioning uses the information reading of $\sigma$-algebras ([Section B](#app-b)). Conditional expectation given a single event $A$ with $\mathbb{P}(A) > 0$ is elementary. It is $\mathbb{E}[X \mid A] = \mathbb{E}[X \mathbb{1}_A] / \mathbb{P}(A)$, the average of $X$ over $A$. The theory uses conditional expectation given a $\sigma$-algebra, which applies that idea to every event the $\sigma$-algebra resolves at once.

**Definition: conditional expectation.** For an integrable $X$ and a sub-$\sigma$-algebra $\mathcal{G} \subseteq \mathcal{F}$, $\mathbb{E}[X \mid \mathcal{G}]$ is any random variable $Z$ that is

  (i) $\mathcal{G}$-measurable, and
  (ii) satisfies $\int_G Z \, d\mathbb{P} = \int_G X \, d\mathbb{P}$ for every $G \in \mathcal{G}$.

Such a $Z$ exists and is unique up to a null set. The Radon–Nikodym theorem ([Section H](#app-h)) supplies it. For non-negative $X$, the map $G \mapsto \int_G X \, d\mathbb{P}$ is a measure on $\mathcal{G}$ that is absolutely continuous with respect to $\mathbb{P}$ restricted to $\mathcal{G}$. Its density is $\mathcal{G}$-measurable and satisfies clause (ii), so it is $Z$. The same argument applies to the positive and negative parts of a general $X$.

The two clauses have plain meanings. Clause (i) says the answer may use only the information in $\mathcal{G}$. Clause (ii) says that on every event $\mathcal{G}$ can resolve, the answer has the same integral as $X$, so it matches the averages at the available resolution. For a square-integrable $X$, meaning $\mathbb{E}[X^2] < \infty$, these conditions also characterize the estimate that minimizes mean squared error. The inner product of two square-integrable random variables is the expectation of their product. $\mathbb{E}[X \mid \mathcal{G}]$ is then the orthogonal projection of $X$ onto the square-integrable $\mathcal{G}$-measurable random variables, so it has the smallest mean squared error among them.

In the two-coin example of [Section B](#app-b), let the flips be fair and independent, so each outcome has probability $\tfrac14$. Let $X$ be the number of heads and take $\mathcal{G} = \mathcal{F}_1$. On the block $\{\mathrm{HH}, \mathrm{HT}\}$, $X$ equals 2 or 1 with equal probability, so its average there is 1.5. On $\{\mathrm{TH}, \mathrm{TT}\}$ the average is 0.5. So $\mathbb{E}[X \mid \mathcal{F}_1]$ equals 1.5 on the outcomes where the first flip is heads and 0.5 where it is tails.

$\mathbb{E}[X \mid \mathcal{G}]$ is a random variable whose value depends on the information in $\mathcal{G}$. In the example, it takes one value on each block of the partition. That property lets the **martingale** condition describe a process. An adapted, integrable process is a martingale when

$$\mathbb{E}[X_t \mid \mathcal{F}_s] = X_s \qquad \text{for all } s \le t.$$

Given the information at time $s$, the conditional mean of $X_t$ equals $X_s$. [§8](#filtrations) names martingales among the objects that rely on adaptedness.

---

## K. Product spaces {#app-k}

A product space combines two measurable spaces. Given $(U, \mathcal{U}, \mu)$ and $(V, \mathcal{V}, \nu)$, the **product $\sigma$-algebra** $\mathcal{U} \otimes \mathcal{V}$ is the $\sigma$-algebra on $U \times V$ generated by the rectangles $A \times B$ with $A \in \mathcal{U}$ and $B \in \mathcal{V}$. When $\mu$ and $\nu$ are $\sigma$-finite, exactly one **product measure** $\mu \otimes \nu$ satisfies $(\mu \otimes \nu)(A \times B) = \mu(A)\nu(B)$. The **Fubini–Tonelli theorem** then permits swapping the order of a double integral: always for non-negative integrands, and for general integrands once the absolute value is integrable.

Part I relied on this construction in two places.

- **Joint measurability ([§5](#measurability)).** To call $(t, \omega) \mapsto X_t(\omega)$ measurable, $T \times \Omega$ needs a $\sigma$-algebra. The standard choice is the product of the Borel $\sigma$-algebra on $T$ with $\mathcal{F}$. Joint measurability lets Fubini–Tonelli exchange a time integral with an expectation, as in $\mathbb{E}\big[\int_0^1 X_t \, dt\big] = \int_0^1 \mathbb{E}[X_t] \, dt$, for non-negative $X$ or when $\mathbb{E}\big[\int_0^1 |X_t| \, dt\big] < \infty$. Occupation-time arguments, which measure how long a path spends in a set of values, need it. Stochastic integration needs it too, in a stronger form that also respects the filtration.
- **Path space ([§7](#fdd)).** The law of the whole process is defined on $E^T$ with the product $\sigma$-algebra. The **cylinder sets** generate this $\sigma$-algebra. A cylinder set is a set of paths that constrains the value at finitely many indices only, such as $\{x \in E^T : x(t_1) \in B_1, \dots, x(t_n) \in B_n\}$. Each cylinder set is a finite intersection of sets of the form $\{x : x(t) \in B\}$. So the product $\sigma$-algebra is also the smallest one for which every coordinate map $x \mapsto x(t)$ is measurable. Two consequences follow. The map $\omega \mapsto (X_t(\omega))_{t \in T}$ is measurable exactly when every $X_t$ is, so a process is the same thing as a random element of $E^T$. And the $\sigma$-algebra that random element generates is $\sigma(X_t : t \in T)$.

> This construction explains both results of [§7](#fdd). The finite-dimensional distributions are exactly the probabilities of cylinder sets, and the cylinder sets generate the product $\sigma$-algebra. The intersection of two cylinder sets is again a cylinder set, so the cylinder sets form a $\pi$-system. By the uniqueness theorem of [Section H](#app-h), the finite-dimensional distributions therefore determine the law.
>
> On an uncountable index set, the finite-dimensional distributions alone need not determine continuity of paths. Every event in the product $\sigma$-algebra depends on the path at only countably many indices. The sets with that property form a $\sigma$-algebra, because a countable union of countable index sets is countable. That $\sigma$-algebra contains every cylinder set. So it contains the whole product $\sigma$-algebra. For real-valued paths on a nondegenerate interval $T$, continuity does not depend on only countably many indices. Given a continuous path and any countable set of indices, changing its value at one other index produces a discontinuous path with the same values at the specified indices. Thus the set of continuous paths is not in the product $\sigma$-algebra on $\mathbb{R}^T$. A continuous-path model requires an appropriate path space or a continuous modification when one exists.

```{=latex}
\newpage
```

## Glossary {#glossary}

| Symbol | Name | Read it as |
|---|---|---|
| $\Omega$ | Sample space | The set of complete outcomes. One $\omega$ is one whole history |
| $\mathcal{F}$ | $\sigma$-algebra | The events that receive a probability. Equivalently, the information available |
| $\mathbb{P}$ | Probability measure | A countably additive size on $\mathcal{F}$, normalized so that $\mathbb{P}(\Omega) = 1$ |
| $(U, \mathcal{U})$ | Measurable space | A set with a specified $\sigma$-algebra of measurable subsets |
| $(U, \mathcal{U}, \mu)$ | Measure space | A measurable space plus sizes in $[0, \infty]$ |
| $\mathcal{B}(\mathbb{R})$ | Borel $\sigma$-algebra | Generated by the open sets. These are the default measurable subsets of $\mathbb{R}$ |
| $\sigma(\mathcal{C})$ | Generated $\sigma$-algebra | The smallest $\sigma$-algebra containing $\mathcal{C}$ |
| $\sigma(X)$ | $\sigma$-algebra of $X$ | $\{X^{-1}(B) : B \in \mathcal{E}\}$. These are the events settled by observing $X$ |
| $X : \Omega \to E$ | Random variable | A measurable function. Its realized value depends on $\omega$ |
| $\mu_X = \mathbb{P} \circ X^{-1}$ | Law, or distribution | Probabilities on the state space obtained from preimages under $X$ |
| $\mathbb{E}[X] = \int X \, d\mathbb{P}$ | Expectation | The average over outcomes, weighted by probability |
| $\mathbb{E}[X \mid \mathcal{G}]$ | Conditional expectation | A $\mathcal{G}$-measurable random variable matching the integral of $X$ on each event in $\mathcal{G}$ |
| $(\mathcal{F}_t)_{t \in T}$ | Filtration | Information that grows with time, with $\mathcal{F}_s \subseteq \mathcal{F}_t$ for $s \le t$ |
| a.s. | Almost surely | True outside a set of probability zero |
| $\mu \ll \nu$ | Absolute continuity | Every $\nu$-null set is $\mu$-null. For $\sigma$-finite $\nu$, this is the condition for a density to exist |

---

## Literature {#literature}

The body does not depend on this section. The material in this chapter is standard, and the texts below supply the proofs.

§§1–9 and Sections A–K: for the measure theory, [Williams (1991)](https://doi.org/10.1017/CBO9780511813658){target="_blank"} gives an introduction to the prerequisites of Part II. Its first hundred pages or so cover $\sigma$-algebras, measure, integration and conditional expectation, and the rest covers discrete-time martingales. [Billingsley (2012)](https://www.wiley.com/en-us/Probability+and+Measure,+Anniversary+Edition-p-9781118122372){target="_blank"} is a graduate reference with more detailed constructions and proofs. [Durrett (2019)](https://sites.math.duke.edu/~rtd/PTE/pte.html){target="_blank"} covers the same ground, then continues into Brownian motion and martingales, and its author posts the full text free.

§§1–8: for processes, [Çınlar (2011)](https://doi.org/10.1007/978-0-387-87859-1){target="_blank"} introduces them alongside their measure-theoretic foundations, an approach similar to the one in this chapter. [Kallenberg (2021)](https://doi.org/10.1007/978-3-030-61871-1){target="_blank"} assumes familiarity with measure-theoretic probability. It states the Kolmogorov extension theorem, the Kolmogorov–Chentsov continuity criterion and the Doob–Dynkin lemma in their general forms. For stochastic differential equations and the Itô calculus, which build on the objects defined here, the introduction is [Øksendal (2003)](https://doi.org/10.1007/978-3-642-14394-6){target="_blank"}. Its treatment emphasizes applications more than measure-theoretic constructions.

Section F: the historical source is [Kolmogorov (1933)](https://archive.org/details/kolmogorov_202112){target="_blank"}, the monograph that made probability a branch of measure theory and the source of the axioms.

**Recommended reading**

1. [Williams (1991)](https://doi.org/10.1017/CBO9780511813658){target="_blank"}, for the measure-theoretic foundation.
2. [Çınlar (2011)](https://doi.org/10.1007/978-0-387-87859-1){target="_blank"}, for stochastic processes.
3. [Durrett (2019)](https://sites.math.duke.edu/~rtd/PTE/pte.html){target="_blank"}, as the free alternative to both.

---

## References {#further-reading}

- **Billingsley, P. (2012).** [*Probability and Measure*, Anniversary ed.](https://www.wiley.com/en-us/Probability+and+Measure,+Anniversary+Edition-p-9781118122372) Wiley. [[paywalled]]
- **Çınlar, E. (2011).** [*Probability and Stochastics.*](https://doi.org/10.1007/978-0-387-87859-1) Springer, Graduate Texts in Mathematics 261. [[paywalled]]
- **Durrett, R. (2019).** [*Probability: Theory and Examples*, 5th ed.](https://sites.math.duke.edu/~rtd/PTE/pte.html) Cambridge University Press.
- **Kallenberg, O. (2021).** [*Foundations of Modern Probability*, 3rd ed.](https://doi.org/10.1007/978-3-030-61871-1) Springer. [[paywalled]]
- **Kolmogorov, A. N. (1933).** [*Grundbegriffe der Wahrscheinlichkeitsrechnung*](https://archive.org/details/kolmogorov_202112) (trans. *Foundations of the Theory of Probability*, Chelsea, 1956). Springer.
- **Øksendal, B. (2003).** [*Stochastic Differential Equations: An Introduction with Applications*, 6th ed.](https://doi.org/10.1007/978-3-642-14394-6) Springer. [[paywalled]]
- **Williams, D. (1991).** [*Probability with Martingales.*](https://doi.org/10.1017/CBO9780511813658) Cambridge University Press.

---

These documents were generated in whole or in part with the help of a large language model.
Dedicated to the public domain under the [CC0 1.0 Universal Public Domain Dedication](https://creativecommons.org/publicdomain/zero/1.0/).

[Index](index.html) · [Source](https://github.com/rmahfoud/quant-research)
