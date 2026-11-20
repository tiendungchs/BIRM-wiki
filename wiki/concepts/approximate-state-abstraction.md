# Approximate State Abstraction — What an ε of Aggregation Costs in Value

**Aggregate the states of a ground MDP into cells. Any two states in a cell must have a chosen quantity `f(s, a)` within `ε` for every action. Plan in the induced abstract MDP and act on the ground state's cell. The resulting policy then loses at most `2εη_f` value at every ground state. Four choices of `f` carry such a bound: optimal `Q`, reward plus transitions, and Boltzmann or multinomial distributions over `Q*`. All four reduce to the `Q*` case. At `ε = 0` the bound is zero, which is the exact-abstraction result. Raising `ε` buys compression, and the price is bounded and polynomial in `ε`.**

> **Provenance.** Abel, Hershkowitz & Littman 2016, *Near Optimal Behavior via Approximate State Abstraction*, ICML 2016 (Proceedings of Machine Learning Research (PMLR) 48), extended version arXiv:1701.04113 (`raw/abel-2016-near-optimal-behavior-approximate-state-abstraction.md`, ar5iv clip). It is a theory paper: one theorem with four lemmas, plus a small planning experiment on five toy domains. It generalises two of the five exact aggregation classes of Li, Walsh & Littman 2006, which is not in `raw/`. **The clip has no plots.** Figures 2–6 are empty captions, so every experimental result below is the text's verbal report. Clip and source defects, noted rather than repaired:
> - **Definition 15** (multinomial) compares `s₁` with itself. `s₂` is meant.
> - **"Lemma 30", "Lemma 40"** are equation-number artefacts. They mean Lemmas 3 and 4.
> - **Lemma 2's proof** goes from `B ≤ ε + γ|S_G|ε·QMax` to `B ≤ (ε + γ(|S_G|−1)ε)/(1−γ)`. The `|S_G|` and `|S_G|−1` do not match, and the first `ε` gains a `1/(1−γ)`. The stated `η_model` follows the second line.
> - **The `T = 1` base case** of Claim 1 prints a stray `εγ^t` term.
> - **Taxi** is reported both as "value fully maintained for `ε` between .02 and .025" and as "stable up to .02, at which point both fall off".

---

## Formalism

**Setting.** A ground MDP `M_G = ⟨S_G, A, T_G, R_G, γ⟩` with finite `S_G`, rewards normalised to `[0,1]`, `QMax = 1/(1−γ)`. The abstract MDP `M_A` has the **same action set**.

| Object | Definition | Reading |
|---|---|---|
| Aggregation `φ` | `S_A = {φ(s) : s ∈ S_G}`; `G(s)` = the ground states in `s`'s cell | A partition of a **given** state set |
| Weights `ω` | A distribution over each cell's ground states, otherwise free | The bound holds for every `ω` |
| `R_A(s, a)` | `Σ_{g∈G(s)} ω(g) R_G(g, a)` | |
| `T_A(s, a, s′)` | `Σ_{g∈G(s)} Σ_{g′∈G(s′)} ω(g) T_G(g, a, g′)` | |
| `π_GA(s)` | `π*_A(φ(s))` | The abstract optimum, executed on the ground |
| **`φ̃_{f,ε}`** | `φ̃(s₁) = φ̃(s₂) ⟹ ∀a: \|f(s₁,a) − f(s₂,a)\| ≤ ε` | **One-way.** It is a necessary condition on co-membership, so many partitions satisfy it, and none is canonical |

### Theorem 1

`∀ s ∈ S_G: V*_G(s) − V_G^{π_GA}(s) ≤ 2εη_f`

| Type | Cells agree on (within `ε`, every `a`) | `η_f` | Needs |
|---|---|---|---|
| `φ̃_{Q*,ε}` | `Q*_G(s, a)` | `1/(1−γ)²` | The solved MDP |
| `φ̃_{model,ε}` | `R_G(s, a)`, **and** for every cell `s_A`: `\|Σ_{g′∈G(s_A)} T_G(s₁,a,g′) − T_G(s₂,a,g′)\| ≤ ε` | `(1 + γ(\|S_G\|−1))/(1−γ)³` | The model only |
| `φ̃_{bolt,ε}` | `softmax_a Q*_G(s, ·)` | `(\|A\|/(1−γ) + εk_bolt + k_bolt)/(1−γ)²` | `Q*`, plus partition functions within `k_bolt·ε` |
| `φ̃_{mult,ε}` | `Q*_G(s, a)/Σ_b Q*_G(s, b)` | `(\|A\|/(1−γ) + k_mult)/(1−γ)²` | `Q*`, plus normalisers within `k_mult·ε` |

The bound is vacuous once `2εη_f ≥ 1/(1−γ)`, and it is 0 at `ε = 0` for all four types.

### Proof structure (the `Q*` case carries the other three)

| Step | Statement | Where a factor `1/(1−γ)` enters |
|---|---|---|
| Claim 1 | `\|Q_G(s, a) − Q_A(φ(s), a)\| ≤ ε/(1−γ)`, by induction on a hybrid process: abstract for the first `T` steps, ground after | Per-step `ε` accumulates through the abstract Bellman backup |
| Claim 2 | `V_G(s) ≤ Q_G(s, a*_A) + 2ε/(1−γ)` | Two applications of Claim 1: the abstract greedy action is near-greedy on the ground |
| Claim 3 | Follow `π_GA` for `t` steps, then `π*_G`; let `t → ∞` | The per-step action loss compounds over the effective horizon |
| Lemmas 2–4 | Each condition implies `Q*` within some `B`: `B_model = (ε + γ(\|S_G\|−1)ε)/(1−γ)`; `B_bolt`, `B_mult` as in the `η` table | Model similarity is a `Q*` abstraction at a coarser tolerance. So are the two distribution types |

- **Boltzmann proof caveat.** The Boltzmann proof linearises `e^x ≈ 1 + x` and drops the residuals `δ₁, δ₂`. `Q*` ranges over `[0, 1/(1−γ)]`, so the linearisation is not small, and Lemma 3 is approximate as written. Lemma 4 takes "the identical strategy" without the approximation.

---

## Evidence

**Method.** `φ̃_{Q*,ε}` only, `γ = 0.95`. Each MDP is **solved first**. Ground states are then aggregated greedily in a randomised order into cells meeting the criterion, with equal weights. The partition depends on the order, so it approximates the maximum compression rather than computing it. The plots show the number of abstract states and the value of the start state against `ε`, with 95% confidence bars. Taxi and Random use 200 trials; the others use 20.

| Domain | Structure | Result (verbal) |
|---|---|---|
| NChain, `N = 10`, slip 0.2 | Exploration chain, two actions | States reduced as `ε` rises; optimal value **fully** kept |
| Upworld, 10 × 4 grid | Reward only on the top row, so "up" is always optimal | Every state in a row has equal `Q*`, so **exact** `φ_{Q*,0}` maps `N × M` to `N` states at no loss. Compression is unbounded as `M` grows |
| Taxi (Dietterich 2000) | Goal-based, hierarchical | Value kept up to `ε ≈ .02–.025`. Beyond that, compression and value both **fall off sharply** |
| Minefield, 10 × 4, `κ = 5` mines, slip 0.01 | Stochastic | Value very nearly kept |
| Random MDP, 100 states, 3 actions | Each action goes to one of two random states | **At `ε = 0` there is no compression at all**: no two states share `Q*`. As `ε` rises, the state count and the value fall smoothly together |

**The authors' reading of the shapes.** In a goal-based domain, once the information needed to reach the goal is merged away, no reward is reachable at all, hence the cliff. A domain with many near-optimal policies degrades gracefully.

**The bound against the measurement (arithmetic on the source's numbers).** At `γ = 0.95`: `QMax = 20` and `η_{Q*} = 400`, so the `Q*` bound is `800ε` and is non-vacuous only for `ε < 0.025`. At `ε = 0.02` it permits a loss of 16 of a possible 20, where Taxi loses about nothing. For `φ̃_model` on the 100-state Random MDP, `η_model ≈ 7.6 × 10⁵`, so the bound is non-vacuous only for `ε < 1.3 × 10⁻⁵`. The guarantee is a form, not a usable number. The same holds for [[wiki/entities/near-optimal-goal-representation.md]]'s constant.

---

## Limitations

| Limitation | Consequence |
|---|---|
| **The experiments compute `Q*` first** | The paper's first claimed benefit is that approximate criteria use "knowledge we expect a planner to compute without fully solving the MDP". The experiments do not test it. The abstraction is built from the solution it is meant to make cheaper |
| `φ̃_model` is the only criterion without `Q*` | Its constant grows with `\|S_G\|` and with `(1−γ)⁻³`, so it is vacuous on every domain run. No experiment uses it |
| **Sufficient conditions only** | The necessary conditions for bounded loss are named as future work |
| **A given, finite, fully observed state set** | Aggregation coarsens an alphabet it is handed. It does not supply the first one (`G27`) |
| **Same action set at both levels** | No action abstraction. The link to options is named as future work |
| **One MDP at a time** | Online learning of `φ̃` and transfer across related MDPs are future work (Ortner 2013; Walsh, Li & Littman 2006; neither in `raw/`) |
| Uniform `sup` bound; start-state value measured | The bound covers every ground state; the plots report one |
| Greedy, order-dependent partition | The compression reported is a lower bound on what the criterion allows |

---

## What it says for building a reasoning model

| Consequence | Detail |
|---|---|
| **What an `ε` buys, now priced** | [[wiki/concepts/causal-abstraction.md]] and [[wiki/concepts/computational-closure.md]] both list "no theorem says what approximate abstraction buys". This page has that theorem for one case: aggregation of a ground MDP, with tolerance on `Q*` or on the model, priced in value. It does not bound `d_τ` or approximate closure directly |
| **`φ̃_model` is approximate action-conditioned lumpability plus reward** **(brainstorm)** | The transition condition says: for every action, the block-summed next-cell distribution is nearly the same from every member of a cell. At `ε = 0`, with rewards equal, this is strong lumpability per action, the bisimulation case [[wiki/concepts/computational-closure.md]] files under "plan on closed levels". So Lemma 2 is the value bound that page lacks for quasi-lumpable levels, but only once a reward is fixed. The `\|S_G\|` factor comes from bounding the per-cell difference in `L∞` and then summing over cells. A total-variation tolerance on the cell distribution would remove it, as in [[wiki/entities/near-optimal-goal-representation.md]]'s Theorem 1. The source does not state that variant |
| **The criterion that compresses most is the one that needs the answer** | `Q*` similarity compresses Upworld to its rows, because it ignores every distinction the reward does not see. But it is computed from the solved task. Model similarity is task-free in its transition term and does not need the solution, and its constant is vacuous. Between these two sits the reward-free closure criterion, which needs neither a reward nor a solution ([[wiki/concepts/computational-closure.md]]) and carries no value bound. **(brainstorm)** A reasoning system that abstracts *before* it plans has the second or third criterion available, never the first. That is the order an abstraction graph's lossy edges must be built in ([[wiki/concepts/abstraction-graph.md]]) |
| **Error compounds with horizon, not with depth** **(brainstorm)** | `1/(1−γ)²` decomposes into one factor for value error and one for compounding action loss, both indexed by the effective horizon. This is a chain rule for using one abstraction repeatedly over time. It is not a rule for composing two abstractions `φ₂ ∘ φ₁`, which nothing here gives. [[wiki/concepts/abstraction-graph.md]]'s "trust along a chain" gets the temporal half and still lacks the hierarchical half |
| **Exact abstraction is empty on generic tasks** | On the Random MDP `ε = 0` merges nothing. This is the measured counterpart of "exact closure is non-generic" ([[wiki/concepts/computational-closure.md]]). The useful object is graded, and its grade is a hand-set knob |
| **`ε` is a hand-set exchange rate** **(brainstorm)** | Compression against value is tuned by one scalar with no rule for choosing it. Its best value depends on the task's policy redundancy: there is a cliff in goal-based Taxi and a slope in Random. That is `G107`'s complaint in state-space form. One global `ε` per agent would be wrong for one of the two |
| **A model-only score bounds planning loss, but does not order models** (`G62`) | `φ̃_model` is computed from rewards and transitions alone, and it upper-bounds the planner's loss. A bound of `1.5 × 10⁶ ε` (the 100-state Random MDP at `γ = 0.95`) does not order two models, so `G62`'s demand is untouched. The decision-weighted score that row proposes is the `Q*` criterion, which needs the planner's output |

---

## Open problems

- **No criterion that is both cheap and tight.** `Q*` is tight and needs the solution. The model criterion is cheap and its constant is vacuous. Nothing between them is shown here.
- **Necessary conditions.** Which aggregations lose bounded value is open; this page lists four sufficient ones.
- **Learning `φ̃` online**, from experience, while the `Q*` estimate it depends on is still being learned. The circularity is not addressed.
- **Composition.** There is no bound for a hierarchy of aggregations, and none for a state abstraction combined with options.
- **Choosing `ε`.** The trade-off curve's shape is task-dependent (cliff against slope), and nothing predicts it from the MDP.
- **Beyond MDPs.** A partially observed setting, in which `S_G` is itself inferred, is not treated. Hutter's aggregation results beyond MDPs are cited and are not in `raw/`.

---

## Connections

- **[[wiki/concepts/abstraction.md]]** — a sixth criterion for sense O2, priced in value at every state as Nachum et al.'s goal-space bound is, but over a partition of a given state set: a cell is legitimate when its members agree within `ε` on `Q*` or on the model, and the price of the coarsening is `2εη_f`.
- **[[wiki/concepts/causal-abstraction.md]]** — supplies the decision-loss theorem that page lists as missing, for a restricted case. The tolerance is on `Q*` or on rewards and transitions within a cell, not on the interventional distance `d_τ`. The model criterion is the closest analogue, with actions as the interventions and the block-summed next-cell distribution as the coarse outcome **(brainstorm)**.
- **[[wiki/concepts/computational-closure.md]]** — `φ_model` at `ε = 0` is the reward-augmented, action-conditioned form of that page's strong lumpability. Lemma 2 is therefore a value bound for approximately lumpable levels, with a constant that grows with `|S_G|` and `(1−γ)⁻³` **(brainstorm)**. The Random MDP's empty exact abstraction is a measured case of that page's "exact closure is non-generic".
- **[[wiki/entities/near-optimal-goal-representation.md]]** — the same kind of guarantee for a learned goal space: a total-variation tolerance on dynamics gives `2γR_max ε/(1−γ)²`. That is this page's `Q*` form, reached from a model-side condition without the `|S_G|` factor. Both constants are vacuous at realistic `γ`.
- **[[wiki/concepts/abstraction-graph.md]]** — the bound on value loss that page's precedent table asked for, for a lossy edge used by a planner. Error compounds over the planning horizon as `1/(1−γ)²`, which is the temporal half of its missing trust-along-a-chain rule. The only criterion available before planning is the vacuous model criterion, which says in what order lossy edges can be built **(brainstorm)**.
