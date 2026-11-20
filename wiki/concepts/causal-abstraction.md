# Causal Abstraction — When a Coarse Causal Model Commutes with a Fine One

**A high-level causal model `M_H` is a *τ-abstraction* of a low-level model `M_L` when two paths agree for every allowed low-level intervention and every context. Path one: run `M_L`, then map its state up by `τ`. Path two: map the intervention and the context up, then run `M_H`. It is a *τ-α approximate abstraction* when the two paths are at most `α` apart under a chosen metric on high-level states. The gap is taken in the worst case over allowed interventions and for the best map of contexts, and `α = 0` is exact abstraction. The distance can be worst-case, expected or a tail probability. An *intervention distribution* states how each high-level intervention is implemented below.**

[[wiki/concepts/computational-closure.md]] and [[wiki/concepts/exact-coarse-graining.md]] state a commuting square for *passive dynamics*: the first observationally and information-theoretically, the second deterministically for every initial condition. This page states the square for *intervention maps*, and it gives the wiki's first graded (approximate) version of any such square. It is the formal object that [[wiki/concepts/abstraction-graph.md]] listed as "a valid causal abstraction", absent from the wiki.

> **Provenance.** Beckers, Eberhardt & Halpern 2019, *Approximate Causal Abstraction*, arXiv:1906.11583 (`raw/beckers-2019-approximate-causal-abstraction.md`). The clip's style warning and the acknowledgement of "the UAI reviewers" place it at the Conference on Uncertainty in Artificial Intelligence (UAI) 2019; the proceedings citation is not in the clip. It is a theory paper: definitions, propositions and theorems with proofs, and two counterexamples. It has no data and runs no algorithm. It builds on Beckers & Halpern 2019 (AAAI-19, τ-abstraction) and Rubenstein et al. 2017 (exact transformations), neither of which is in `raw/`. The clip is ar5iv HTML: the four figures survive only as captions, in-text citations render as "(?)", and the footnote list is the bibliography, misnumbered. Source typos corrected on this page:
> - Theorem 5.5 reads "an abstraction of `(M_L, I_L)` (resp., `(M_L, I_L)`)". The second case is a low-level `M′_L` of which `M_H` is an abstraction.
> - Example 5.3 concludes "`M_H` cannot be recursive", but the argument shows that `M′_L` cannot be.
> - The proof of Theorem 5.6 calls `τ⁻¹` a "left inverse", but it constructs a right inverse.
> - `Pr(v) = {u : M(u) = v}` should read `Pr({u : M(u) = v})`.

---

## Formalism

Finite signatures and recursive (acyclic) models only. Given a context `u`, a model has the unique state `M(u)`; after an intervention `i = (X ← x)` the state is `M(u, i)`.

| Object | Definition | Reading |
|---|---|---|
| **Causal model** | `M = (S, F, I)`: a signature `S = (U, V, R)` of exogenous variables, endogenous variables and finite ranges; structural equations `F_X`; a set `I` of **allowed interventions** | Not every intervention is in the model. Some cannot be abstracted, and some are not meaningful at the high level |
| Abstraction function | `τ : R_L(V_L) → R_H(V_H)`, surjective. It induces `τ_U` on contexts and `ω_τ` on interventions | Beckers & Halpern show that `τ_U` and `ω_τ` can be derived from `τ` |
| **Intervention map** `ω_τ` | `ω_τ(X ← x) = (Y ← y)` iff `τ(Rst(V_L, x)) = Rst(V_H, y)`, where `Rst(V, x)` is the set of full states that agree with `x` | A low-level intervention has a high-level image only if the states it allows map onto exactly the states some high-level intervention allows. A *partial* intervention on a cluster has no image. This is why `I` must be restricted |
| τ-consistency | `τ` surjective, `I_H = ω_τ(I_L)`, and `\|R_L(U_L)\| ≥ \|R_H(U_H)\|` | The minimal compatibility of the two signatures |
| **τ-abstraction** (exact) | A surjective `τ_U` exists with `τ(M_L(u_L, i)) = M_H(τ_U(u_L), ω_τ(i))` for all `u_L` and all `i ∈ I_L` | **The commuting square** |
| **Constructive** τ | A partition of `V_L` into `Z_1 … Z_n` and `Z_{n+1}`, with `τ = (τ_1, …, τ_n)`, `τ_i : R(Z_i) → R(Y_i)`; the variables in `Z_{n+1}` are marginalised away; and `I_L = I_L^τ` | Each macro variable reads a disjoint cluster of micro variables |
| Exact transformation (Rubenstein et al. 2017) | The least restrictive rung of Beckers & Halpern's ladder of definitions | Judged too flexible. Every definition on this page carries over to it unchanged |
| **Probabilistic** τ-abstraction | Add `Pr` on contexts, with `Pr^i(v) = Pr({u : M(u, i) = v})`. Exact when `τ(Pr_L^i) = Pr_H^{ω_τ(i)}` for every `i ∈ I_L` | The pushed-up interventional distribution equals the high-level one |

### Distances, and approximation

Every distance on models is lifted from a metric `d_V` on states. **The metric is the modeller's choice.** The source's example weights five variables by how much each matters to the researcher, so one researcher sets gender's weight to 0 and another sets height's weight to 0. The source leaves `d_V` unspecified and says that the choice makes "a crucial difference".

| Distance | Definition | What it scores |
|---|---|---|
| `d_max`, deterministic | Defined for *similar* models (same signature, different equations): `max_{i ∈ I, u} d_V(M_1(u,i), M_2(u,i))` | Approximation at one level |
| **`d_τ`, deterministic** | `min_{τ_U} max_{i ∈ I_L, u_L} d_{V_H}( τ(M_L(u_L, i)), M_H(τ_U(u_L), ω_τ(i)) )` | **The worst-case gap between the two paths around the square, for the best context map** |
| `d_max`, probabilistic | `max_{i} E_u[ d_V(M_1(u,i), M_2(u,i)) ]` | Expected error under the worst intervention |
| `d_β` | `max_{i} Pr(u : d_V(…) ≥ β)` | The probability of a serious error; small errors are ignored |
| `d_τ`, probabilistic | `min_{τ_U : τ_U(Pr_L) = Pr_H} max_{i ∈ I_L} E_{u_L}[ d_{V_H}(…) ]` | |
| **`d_τ^{Pr_I}`** | `min_{τ_U} max_{j ∈ I_H} E_{u_L} E_{i ∼ Pr_I(·\|j)} [ d_{V_H}(…) ]`, where `Pr_I(i \| j) > 0` iff `ω_τ(i) = j` | The worst **high-level** intervention, averaged over how it is implemented below |

- **Sanity results.** Props 3.3 and 4.5: an α of 0 is the same as exact abstraction. Props 3.4 and 4.6: with `τ` the identity, approximate abstraction is `d_max` approximation.
- **Why the intervention distribution.** The worst case over `I_L` lets rare boundary implementations set the score, although excluding them is often the point of the abstraction (the ideal gas law refers to equilibrium states). The modeller often knows the intervention only at the high level. Setting a room to 70°F has implementations that superheat one corner and freeze the rest so that the mean kinetic energy works out. Such *ambiguous manipulations* are problematic without further information (Spirtes & Scheines 2004, cited). A heater's fan makes uniform implementations likely, and `Pr_I` encodes that knowledge.
- **Against graph distances.** Structural Hamming distance counts the node pairs on which two directed acyclic graphs over the same nodes disagree about an edge. It ignores what interventions do. Structural intervention distance (Peters & Bühlmann 2015, cited) counts the pairs `(X, Y)` for which some single-variable intervention on `X` gives a different distribution of `Y`. The distances here differ from it in three ways:
  - they allow **arbitrary multi-variable interventions**, because variables can act together and only a joint intervention may separate two models;
  - they score **how far apart** two predictions are, not only whether they differ;
  - they apply to models with **different signatures**.

---

## Composing abstraction and approximation

| Result | Statement | Reading |
|---|---|---|
| Prop 5.1 | An exact τ-abstraction followed by a high-level `d_max`-α approximation is a τ-α approximate abstraction | High-level error passes through unchanged |
| **Prop 5.2** | A low-level `d_max`-α approximation followed by an exact τ-abstraction is a τ-`kα` approximate abstraction, where `k = max d_{V_H}(τ(v′), τ(v)) / d_{V_L}(v′, v)` over the states the allowed interventions reach | **Micro error is amplified by τ's worst-case stretch.** The low-level and high-level metrics may be unrelated |
| Ex 5.3 | Non-constructive `τ(a, b, c) = (a⊕b, b⊕c)`. `M_H` is a τ-√2 approximate abstraction of `M_L`, but no model with `M_L`'s signature has `M_H` as an exact abstraction: it would need both `A ≺ B` and `B ≺ A` | An approximate abstraction need not be the exact abstraction of any perturbed micro model |
| **Ex 5.4** | Constructive `τ` on the chain `X_1 → X_2 → X_3`, merging the non-adjacent `{X_1, X_3}` into `Y_1` and keeping `X_2` as `Y_2`. No recursive `M′_H` similar to `M_H` is an exact abstraction of `M_L`: it would need both `Y_1 ≺ Y_2` and `Y_2 ≺ Y_1` | Clustering non-adjacent micro variables can force a cycle at the macro level, so "exact abstraction plus high-level error" is not always available, even for constructive `τ` |
| Thm 5.5 | Deciding whether either decomposition exists is in NP, i.e. nondeterministic time polynomial in `\|I_L\| × \|R_L(U_L)\|`. The procedure guesses `τ_U` and one partial order per context, then checks two compatibility conditions | |
| **Thm 5.6** | If `τ` is constructive, a micro model `M′_L` with `M_L`'s signature, of which `M_H` is an exact abstraction, always exists. It is found in polynomial time by pulling `M_H`'s output back through a right inverse of `τ` | **With clustered variables, every approximate abstraction reads as the exact abstraction of a slightly wrong micro model** |

## Instantiations in the source

| Case | Low → high | What it illustrates |
|---|---|---|
| El Niño (Chalupka et al. 2016, cited) | Wind field `W` → sea-surface temperature field `T` on a Pacific grid, possibly confounded by an unobserved `U`. A learned macro model `C → E`, in which one state of `E` matched the conventional El Niño definition | Nearly constructive `τ`. The learned model is an approximate abstraction, not an exact one |
| Ideal gas law | An approximation (frictionless elastic collisions) followed by an abstraction (kinetic energy → temperature) | The Prop 5.1/5.2 decomposition. "Change temperature at fixed pressure and volume" is not a meaningful high-level intervention, which is why `I_H` is restricted |
| Thermostat | One macro setting with many micro implementations | `Pr_I` |

---

## What it says for building a reasoning model

| Consequence | Detail |
|---|---|
| **Two errors on one lossy edge** **(brainstorm)** | The `ε` of [[wiki/concepts/abstraction-graph.md]] is closure error: observational and metric-free. `d_τ` is the interventional error: the gap between doing-then-abstracting and abstracting-then-doing. It needs a metric on coarse states and an intervention set, so it is a number per (edge, `d_{V_H}`, `I_H`), not one per edge. A coarse concept that is only predicted from needs the first. A concept that the agent *acts through* (it issues coarse actions and expects coarse outcomes) needs the second |
| **A coarse node carries its admissible actions** (`L2`) **(brainstorm)** | `ω_τ` is undefined for partial interventions on a cluster, and some macro interventions are meaningless. A planner at the coarse level may issue only `I_H` and is *denied* every micro intervention without a macro image. The abstraction is valid only relative to that denial, so the intervention set belongs on the node with the abstraction |
| **The implementation distribution is the lower controller's policy** **(brainstorm)** | In a hierarchy where a lower controller executes the coarse action, `Pr_I(i \| j)` is that controller's policy. So `d_τ^{Pr_I}` changes when the lower policy changes, with no change in the world. This is the interventional counterpart of a weakly lumpable abstraction that breaks when the behaviour policy shifts ([[wiki/concepts/computational-closure.md]], `G63`). Worst-case `d_τ` is immune to it, which is the analogue of requiring strong lumpability |
| **An error budget per step, with no chain rule** **(brainstorm)** | Prop 5.1 passes high-level error through. Prop 5.2 multiplies micro error by `τ`'s stretch `k`. An encoder with a large `k`, one that sends nearby fine states to distant coarse ones as near a category boundary, turns a good micro model into a poor macro model. These are one-step pieces of the "trust along a chain" rule that [[wiki/concepts/abstraction-graph.md]] lacks. The triangle inequality would give `α + α′` for an approximate abstraction followed by an approximation, but the source does not state it. Nothing here composes two abstraction steps `τ₂ ∘ τ₁` |
| **Constructive encoders keep the error attributable** **(brainstorm)** | Under a constructive `τ` (Thm 5.6), any residual can be blamed on a wrong micro model, and that model is built in polynomial time. A `τ` that mixes variables (Ex 5.3, XOR across variables) can lose this. A factorised encoder, in which each code dimension reads a disjoint input block, is the constructive case; an entangled one is not (`G40`). Ex 5.4 is a warning for any learned clustering: merging variables that are not adjacent in the causal order can force a cycle the coarse model cannot represent |
| **An interventional score for discovered causal structure** (`G17`, `I50`) **(brainstorm)** | Score a discovered causal model by `d_max` or `d_τ` against a known generator. The score covers arbitrary interventions, reports magnitudes, and works across granularities. Edge-count distances need the same node set and ignore what interventions do. The score needs the ground-truth model, `τ` and a metric, so it is a benchmark-side instrument ([[wiki/concepts/certification-instruments.md]]) |
| **Causal scrubbing is an approximate-abstraction test** **(brainstorm)** | Read the interpretation graph as `M_H` and the network as `M_L`. Resampling the activations that agree on an interpretation node implements one high-level intervention by a random low-level one, so the resampling distribution is a `Pr_I`. Scrubbing's own inconsistency, exact equivalence classes with partial recovery still accepted ([[wiki/concepts/causal-scrubbing.md]], L1), is what `d_τ^{Pr_I}` with `α > 0` formalises |
| **What interventions at level `Z` can certify** (`T410`) **(brainstorm)** | Exact probabilistic abstraction compares two distributions over coarse states. An agent that acts at `Z` and observes `Z` can therefore estimate `τ(Pr_L^i)` for the implementations its own actions draw. It checks the square under its own `Pr_I`, not for all of `I_L` |

---

## Open problems

- **`τ` is given.** Nothing here learns the abstraction function. Chalupka et al.'s causal feature learning, which is not in `raw/`, is the cited learner. The first alphabet is still not supplied (`G27`).
- **The metric is unspecified**, so `d_τ` values are not comparable across metrics, and no criterion picks a metric.
- **No theorem says what an `α` buys.** No bound links `d_τ` to decision or planning loss. The nearest bound is now [[wiki/concepts/approximate-state-abstraction.md]] (Abel, Hershkowitz & Littman 2016), for MDP state aggregation. Cells whose members agree within `ε` on reward and on block-summed transitions, for every action, give a policy that loses at most `2ε(1 + γ(|S_G|−1))/(1−γ)³` value. That condition is a per-cell, per-action commuting square with actions as the interventions **(brainstorm)**, but it is stated on transition probabilities, not on a metric `d_{V_H}` over coarse states, and its constant is vacuous. [[wiki/entities/near-optimal-goal-representation.md]] has a return bound for goal spaces, priced in return rather than model distance.
- **Finite, recursive and static only.** There is no time, no dynamics and no cycles, yet Exs 5.3 and 5.4 show that cycles arise at the macro level.
- **Computing `d_τ` is combinatorial.** It minimises over surjections `τ_U`. Thm 5.5 places only the decomposition question in NP and gives no algorithm for the distance.
- **No composition of abstractions.** A chain of levels `M_1 → M_2 → M_3` is not treated, so a hierarchy's total error is not bounded.
- **`Pr_I` must be supplied.** It moves the boundary-case problem into a distribution that nobody estimates.

---

## Connections

- **[[wiki/concepts/abstraction-graph.md]]** — supplies the interventional `ε` for that page's lossy edge: `d_τ` is the gap between acting then abstracting and abstracting then acting. It is a second number beside the closure error, relative to a coarse metric and an intervention set, and Prop 5.2 gives the one-step error amplification that the page's "trust along a chain" problem lacks.
- **[[wiki/concepts/computational-closure.md]]** — the same commuting square for passive dynamics, stated observationally and exactly. This page states it for intervention maps and grades it with a distance, which is the "approximate closure" that page has no theorem for. Its weak-against-strong lumpability split reappears here as `d_τ^{Pr_I}` against worst-case `d_τ`.
- **[[wiki/concepts/exact-coarse-graining.md]]** — **(brainstorm)** a cellular-automaton block projection is a constructive τ-abstraction. The intervention set is the settings of the initial condition, and intermediate time steps are marginalised. `d_τ` is the approximate version that page's "exact and deterministic only" open problem asks for: it is a definition, with no result on what it buys.
- **[[wiki/concepts/independent-causal-mechanisms.md]]** — answers part of that page's "coarse-graining has no general theory" for a given `τ`. A coarse intervention is well-defined exactly when `ω_τ` gives it a low-level preimage set that maps onto it, and the allowed set must be restricted to those. Finding `τ` stays open.
- **[[wiki/concepts/abstraction.md]]** — a fifth state-abstraction criterion for sense O2: a coarse level is legitimate when interventions commute with the coarse-graining, within `α` under a stated metric.
- **[[wiki/concepts/causal-scrubbing.md]]** — **(brainstorm)** scrubbing tests an approximate abstraction of a network by an interpretation graph, with resampling as the intervention distribution. Its accepted-but-incomplete hypotheses are the `α > 0` case this page defines, and its granularity dependence is what a τ-abstraction between graphs of different grain would make explicit.
- **[[wiki/concepts/certification-instruments.md]]** — supplies `I50`: score a discovered causal model by its interventional distance from the generator, across granularities, in place of edge-count distances that need identical node sets.
- **[[wiki/concepts/approximate-state-abstraction.md]]** — the nearest thing to the decision-loss theorem this page lacks: for MDP state aggregation, a tolerance `ε` on reward and on block-summed transitions within a cell bounds value loss at `2εη_model`. Read with actions as interventions, the condition is an approximate commuting square per cell **(brainstorm)**.
- **[[wiki/concepts/causal-model-building.md]]** — that page's structural causal model is the object this page relates across two granularities. Its interventional and counterfactual queries are what a valid abstraction must preserve when one is asked at the coarse level.
