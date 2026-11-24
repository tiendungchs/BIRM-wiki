# LAO* — Hansen & Zilberstein 2001

**A heuristic search algorithm that finds solutions containing loops. It generalises AO\*: forward expansion of the best partial solution graph from a start state, guided by an admissible heuristic, alternates with a cost revision step. In AO\* that step is backward induction, which assumes an acyclic solution. LAO\* replaces it with policy iteration or value iteration over the expanded state's ancestors. The result solves indefinite-horizon Markov decision processes optimally for one start state without evaluating every state. The "L" stands for loop.**

> **Provenance.** Hansen, E. A. & Zilberstein, S. (2001), *LAO\*: A heuristic search algorithm that finds solutions with loops*, Artificial Intelligence 129:35–62 (`raw/hansen-2001-lao-star-heuristic-search-solutions-with-loops.md`). Conference precursor: Hansen & Zilberstein 1998, AAAI-98 (not in `raw/`), which carries the discounted-horizon proofs. `pymupdf4llm` conversion, **lossy**. Every displayed equation is broken into fragments. Eqs. 1–13 below are reconstructed from those fragments and the standard forms the prose names. Fig. 1 (the OR/AND node and `k`-connector notation), Fig. 2 (the gridworld trace) and Fig. 3 (the RTDP convergence curve) are images with no data. Their captions and the surrounding prose survive. Tables 1–8 survive as text.

**Why the wiki holds it.** [[wiki/concepts/abstraction-graph.md]] names "an AND-OR controller" as row 4 of its requirements table. Its Precedents table lists AND-OR graphs and AO\* as the precedent for that row. This source restates AO\* in full and says what its two halves do. It shows where the acyclicity assumption sits and what changes when solutions may loop. It is a reference for how row 4 was approximated, not a component.

---

## Setting

| Object | Definition |
|---|---|
| **Stochastic shortest-path problem** | A Markov decision process (MDP) with states `S`, actions `A(i)`, transitions `p_ij(a)`, costs `c_i(a) > 0` outside a set of absorbing terminal (goal) states `T`, where cost is 0. Objective: reach `T` at minimum expected cost. The number of steps cannot be bounded: an **indefinite horizon** |
| **Proper policy** | `π : S → A` that reaches `T` with probability 1 from every state. Assumed: at least one exists, and every improper policy has infinite cost from some state |
| **Evaluation function** (Eq. 1) | `f^π(i) = 0` on `T`; else `c_i(π(i)) + Σ_j p_ij(π(i)) f^π(j)` |
| **Bellman optimality** (Eq. 2) | `f*(i) = min_a [c_i(a) + Σ_j p_ij(a) f*(j)]`, 0 on `T` |
| **AND/OR graph as hypergraph** | A **`k`-connector** joins a state to `k` successors. Two readings: in *problem reduction*, the transformation of a problem into `k` subproblems; in *planning under uncertainty*, an action with `k` possible outcomes, one probability per successor. In decision-analysis terms an OR node is a choice node and an AND node a chance node |
| **Solution graph** | Contains the start state. Every non-goal state in it has exactly one outgoing connector, whose successors are all in it. In AO\*, every directed path ends at a goal. **LAO\* drops the last clause:** a path may loop back to a state already in the graph |

**Where a loop is legitimate.** In theorem proving a loop is circular reasoning. In problem reduction it is a failed reduction to primitive subproblems. In an MDP it is "repeat the action until it succeeds": a stationary policy branches because the stochastic outcome sets the next action, and loops because a state can be revisited.

---

## Algorithm

**Three graphs.** The *implicit graph* is every state, given only as a start state plus a successor function. The *explicit graph* `G′` is the states the search has generated. The *solution graph* is the states reachable from the start under the current best actions. The objective is an optimal solution graph from as small an explicit graph as possible.

**Table 5 — LAO\*:**

1. `G′ = {s}`.
2. While the best solution graph has a nonterminal tip state:
   - (a) **Expand** some nonterminal tip `n` of the best partial solution graph. Each new state gets `f := 0` if a goal, else `f := h(i)`.
   - (b) **Revise.** Let `Z` = `n` plus its ancestors in `G′` *along marked action arcs* (only states from which `n` is reachable under current best actions). Run policy iteration or value iteration on `Z`. Mark the best action per state.
3. **Convergence test.** With policy iteration, go to 4. Otherwise run value iteration on the best solution graph's states until (i) the error bound is `< ε` → go to 4, or (ii) the best solution graph gains an unexpanded tip → go to 2.
4. Return an optimal (or `ε`-optimal) solution graph.

Forward search for the fringe stops at a goal, at an unexpanded tip, **or at a loop back to an expanded state of the best partial solution**.

**The AO\* reading the generalisation rests on.** AO\* (Table 4) is the same loop with step 2(b) replaced by a single backup per state of `Z`, ordered so that no descendant of a state is still in `Z`. That order exists only on an acyclic graph.

| Half | Technique | Prunes |
|---|---|---|
| Forward expansion | **Branch-and-bound.** A connector whose lower bound exceeds the upper bound reached through another connector cannot be optimal, so the subgraph below it is never generated | **States** (pruning by bounds) |
| Cost revision | **Dynamic programming.** By Bellman's principle, an optimal solution through a state contains that state's optimal solution | **Solutions, not states** (pruning by dominance). Backward induction is linear in the number of states though solution graphs are exponential in it |

LAO\* keeps the first half and swaps the second for an indefinite-horizon dynamic programming algorithm. Policy iteration gives exact costs in finitely many iterations. Value iteration converges only asymptotically but is cheaper on large problems (policy evaluation is cubic in states, value iteration quadratic).

**Fringe choice.** Correctness holds whichever nonterminal tip is expanded. Efficiency does not. Suggested selectors: the tip most likely to be reached from the start, or the tip with least estimated cost.

**Revising less.** Updating only ancestors that are in the *best partial solution graph*, not the whole explicit graph, preserves convergence. A state left un-updated keeps an admissible cost lower than its updated value, so it is more likely to enter the best partial solution, and is updated if it does.

---

## Guarantees

| Result | Statement |
|---|---|
| **Theorem 1** (policy iteration revision) | With admissible `h` (`h ≤ f*`): `f(i) ≤ f*(i)` for every state after each step; `f = f*` on the best solution graph at termination; finite termination on a finite state set |
| **Theorem 2** (value iteration revision) | `f ≤ f*` throughout; `f` within `ε` of `f*` on the best solution graph after finitely many iterations |
| **Error bound** | Lower bound: `f(s)`, admissible. Upper bound: `f^π(s) + φ^π(s)·r`, where `φ^π(s)` is the mean first-passage time to a goal (Eq. 6, `φ^π(i) = 1 + Σ_j p_ij(π(i)) φ^π(j)`) and `r` the Bellman residual. **Both `r` and `φ` are computed over the solution graph's states only**, because every other explicit-graph cost is already admissible. Dynamic programming's bound is the maximum over *all* states |
| **Theorem 3** (heuristic accuracy) | If `h₁ ≤ h₂ ≤ f*`, the **worst-case** set of states expanded under `h₂` is a subset of that under `h₁`. A\*'s stronger result, that the *actual* expanded set shrinks, does not hold for AO\* or LAO\*, because fringe choice is nondeterministic. Proved only for exact cost revision; with approximate value iteration the effect is "not as clear" |

The worst-case set `W` contains `s` plus every nonterminal tip `i` of a partial solution graph `p` with `f^p(s) ≤ f*(s)` whose nontip states are all in `W`.

---

## Extensions

| Extension | Statement |
|---|---|
| **Pathmax** | Consistency generalised to stochastic transitions: `h(i) ≤ c_i(a) + Σ_j p_ij(a) h(j)`. For an admissible but inconsistent `h`, update by `f(i) := max(f(i), min_a [c_i(a) + Σ_j p_ij(a) f(j)])` (Eq. 10), so costs rise monotonically and fewer states are expanded |
| **`f = g + h` decomposition** | Per state, `g` is the cost computed explicitly so far and `h` the part still only estimated. After choosing `a`: `g(i) := c_i(a) + Σ_j p_ij(a) g(j)`, `h(i) := Σ_j p_ij(a) h(j)` (Eqs. 12–13). At convergence `h = 0` and `f = g` on the solution |
| **Weighted heuristic** | `f(i) = (1 − w)g(i) + w·h(i)`, `0.5 ≤ w ≤ 1` (Pohl 1973). For A\*, solutions are at most a factor `w/(1 − w)` worse than optimal. The weight can change mid-search because it acts on the decomposition, and it is set by hand (`G107`). Ishida & Shimbo's version for LRTA\* (Learning Real-Time A\*) multiplies the initial `h`, so it cannot |
| **Infinite horizon** | Discount `β < 1` or average cost per transition, by swapping in the matching policy or value iteration variant. Claimed straightforward; the discounted proofs are in the 1998 paper |

---

## Key results

All on a 300 MHz UltraSparc II, with the efficient version below.

**Race track** (Barto et al. 1995): location plus two-dimensional velocity, nine acceleration actions, each failing with some probability. Hitting the boundary returns the car to the start. 21,371 states, of which an optimal policy from the start visits 2,248.

| Algorithm | Quality | States evaluated | Time |
|---|---|---|---|
| Policy iteration | optimal | 21,371 | > 10 min |
| Value iteration | optimal | 21,371 | 15.7 s |
| LAO\*, zero heuristic | optimal | 18,195 | 10.7 s |
| LAO\*, shortest-path heuristic | optimal | 14,252 | 4.7 s |
| LAO\*, `w = 0.6` | optimal | 8,951 | 3.1 s |
| LAO\*, `w = 0.67` | +4% | 4,508 | 1.8 s |

**Against RTDP (Real-Time Dynamic Programming)**, same heuristic, start value initialised to 21.0. RTDP improves the solution faster, because its trials follow high-probability paths. LAO\* reaches `ε = 10⁻⁶` in ~4.5 s. RTDP has not come within 0.001 of that value after more than 3 minutes, because it rarely updates states on very low-probability paths, so their values propagate slowly. The authors suggest a combined strategy: search high-probability paths first, then search systematically near convergence.

**Supply chain**: state `(ordAmt, ordTime, invProd, invPart, demand, price)`, stochastic demand, discount 0.95, 36,000 states, 27 actions. An optimal policy visits 680 states. LAO\* finds it by expanding 14,229 states in 48 s; value iteration takes 238 s. Across parameter variants LAO\* consistently beats value iteration. From any start, the optimal policy enters a steady state covering < 2% of the state space.

**Implementation is the cost.** Run time is states evaluated × evaluations per state. A naive version, expanding one tip and then running several value iteration sweeps, evaluated many states "tens of thousands of times". What fixed it:

- Expand the whole fringe before revising (best on the race track; not claimed general).
- Cap value iteration sweeps per revision and the number of ancestors revised.
- **Table 7:** a depth-first traversal of the best partial solution graph that expands unexpanded states and backs up each state in postorder. Same convergence test. The authors call it **focused value iteration**: value iteration restricted to the best (partial) solution graph, which grows each pass until it is complete and optimal.

---

## Limitations

| Limitation | Source of it |
|---|---|
| The model `p_ij(a)`, `c_i(a)` and the admissible `h` are given | Offline planner over a known, fully observed, tabular MDP; the shortest-path heuristic is computed from the goals by hand |
| Pays only where an optimal policy from the start visits a fraction of the state space | Stated by the authors; no test identifies such problems |
| **Successor-set overlap** decides it, tentatively | If different actions in one state reach mostly different successors, a policy can constrain the reachable set. If each action has, with small probability, the effect of any other, every policy visits every state and the advantage is gone |
| Better heuristic ≠ fewer expansions | Theorem 3 is worst-case only, and only for exact revision |
| Two test problems | "Further work is needed to fully evaluate LAO\*" |
| Offline | RTDP and the envelope method of Dean et al. 1995 interleave search with execution; LAO\* does not. Under time pressure it can still return a partial policy over the states most likely reached |

---

## Comparison

| Method | Solution form | Uses start state + heuristic | States evaluated | Convergence test |
|---|---|---|---|---|
| A\* | path | yes | fewest among optimal algorithms with the same heuristic, under conditions (Dechter & Pearl 1985) | goal popped |
| AO\* | acyclic graph | yes | subset; worst case shrinks with better `h` (Chakrabarti et al. 1988) | best solution graph has no nonterminal tip |
| **LAO\*** (this page) | cyclic graph (policy) | yes | subset | same, plus an error bound over solution-graph states when revision is approximate |
| Policy / value iteration | policy for every state | no | all | bound over all states |
| RTDP (Barto et al. 1995) | partial policy from greedy trials | yes | subset | none given in the original; the bound here can be adapted |
| Envelope method (Dean et al. 1995) | partial policy on a growing subset | yes | subset | assumes optimality requires the whole space |
| Monte Carlo tree search, [[wiki/entities/alphazero.md]] | per-move visit distribution | learned prior | sampled tree | none; fixed simulation count |
| Metalevel MDP over expansions, [[wiki/concepts/resource-rationality.md]] (Callaway et al. 2022) | best plan at stop | partially revealed tree | chosen by the optimal metalevel policy at cost `λ` per node | stop is an action of the metalevel policy |

---

## Design reading

All **(brainstorm)**.

**Row 4 of the abstraction graph, mapped onto AO\*.**

| AO\* / LAO\* | Abstraction graph ([[wiki/concepts/abstraction-graph.md]]) |
|---|---|
| Implicit graph | Derivation graph, held in full only by the generator-agent |
| Explicit graph | Nodes the controller has expanded for this query |
| Solution graph | The returned derivation, an AND-tree rooted at the target |
| Goal state, `f = 0` | A lit premise: expansion stops there |
| Nonterminal tip with `h(i)` | An unlit premise, with an estimate of the cost to derive it |
| Marked action | The chosen OR alternative |
| Revision over ancestors along marked arcs | The change routed back along the current derivation only |
| Stop: best solution graph has no nonterminal tip | "Stop at lit premises" |

| Row 4 as written | What AO\* adds | Consequence for the page |
|---|---|---|
| "choose the derivation to expand" | **Re-choice.** After an expansion raises a cost, the marked OR alternative can switch at any ancestor, so the best partial derivation is recomputed every step | Row 4 needs revision along the current derivation, not only a forward choice |
| (no cost estimate) | **An admissible `h` at every unlit tip.** The optimality theorems and the worst-case dominance result depend on it | Nothing on the page supplies `h`. Depth is a completion confidence, not a cost to derive. Without an `h` the controller has no guarantee, only the budget stop |
| "or at the budget" | AO\* has no budget stop: it runs to a complete solution. The bounded forms here are the weight `w` and the `ε` test | The budget stop is the page's own addition; this source neither supports nor tests it |

**Two readings of the AND connector, one controller.** The derivation side reads a connector as problem reduction: all `k` premises are needed. A loop there is circular reasoning, which is the well-foundedness constraint [[wiki/entities/truth-maintenance-system.md]] puts on provenance. The world side reads it as a chance node: one of `k` outcomes happens, weighted by `p_ij`. A loop there is a legitimate retry. Swapping `Σ` over premises for `E` over outcomes, and backward induction for policy or value iteration, moves the same expand-then-revise controller from deriving to planning. So row 4 can be one component on both sides, provided it keeps derivations acyclic and allows loops in action plans.

**A loop without a loop construct (`G70`).** A plan stored as a state→action map over revisitable states holds "repeat until it succeeds" with a trip count set by the world at run time. Its text has no loop construct, because the loop is in the state graph. A plan stored as a sequence can only unroll. This is a planner over a given model, not an inducer, so it does not touch `G70`'s discovery half.

**Frequency-weighted ordering cannot certify.** RTDP's trial-based backups follow the current policy's high-probability paths, the ordering that the `Need` term of [[wiki/concepts/replay-prioritisation.md]] formalises. The race-track result prices it: fast early improvement, no convergence to 0.001 in three minutes, because low-probability values are rarely backed up. Certified optimality needs the rare branches (`G15`: the stop rule is certified on an exact model, with `ε` hand-set and the branch choice left free). That is the same reason the cache objective of [[wiki/concepts/abstraction-graph.md]] keeps stakes as its own term beside frequency.

**A graph-shape criterion for focused search.** Low successor-set overlap across actions is read off the transition graph and says whether start-focused search beats evaluating every state. It is a different decision from [[wiki/concepts/simulation-based-planning.md]]'s fan-out criterion (cache or search) and is untested beyond the race-track thought experiment.

---

## Connections

- **[[wiki/concepts/abstraction-graph.md]]** — the reference algorithm for that page's row 4 (an AND-OR controller): expand a tip of the best partial derivation, revise costs back along the current derivation, stop when no unexpanded tip remains. It adds re-choice, which the row lacks; the admissible cost estimate per unlit premise that page declines, supplying a learned, inadmissible strategy node and giving up the optimality theorems, since its agent is optimal in expectation and not in the worst case. It shows that a loop is circular reasoning on the derivation side and a legitimate retry on the action side.
- **[[wiki/concepts/simulation-based-planning.md]]** — an exact-model planner that page's machine table lacks: start-focused search with a certified stop, an error bound computed over the solution graph only, against need-ordered RTDP trials that improve faster and do not converge.
- **[[wiki/concepts/computational-reuse.md]]** — AO\* splits that page's dynamic programming in two: pruning by dominance (Bellman's principle, which saves enumerating solutions) and pruning by bounds (an admissible heuristic, which saves generating states). Bottom-up caching alone does the first and evaluates every state.
- **[[wiki/concepts/resource-rationality.md]]** — LAO\* leaves the fringe choice free for correctness and shows that efficiency depends on it. Callaway et al.'s metalevel MDP makes that choice an optimised action priced at `λ` per expansion, and finds that the optimal order changes with where reward variance sits.
- **[[wiki/concepts/replay-prioritisation.md]]** — RTDP is the need-dominated backup ordering run to convergence, and the race track prices it: fast early improvement, then slow propagation of low-probability values. That is the cost of a frequency-only priority at the tail.
- **[[wiki/entities/truth-maintenance-system.md]]** — both exclude circular support on the derivation side, a non-well-founded justification there and a looped solution graph in AO\*. LAO\* shows the exclusion is specific to problem-reduction connectors and lifts once a connector is a chance node.

---

**Sources:** Hansen & Zilberstein 2001 (`raw/hansen-2001-lao-star-heuristic-search-solutions-with-loops.md`).
