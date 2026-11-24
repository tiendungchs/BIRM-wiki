# The Utility Problem

**Learned control knowledge (macro-operators, chunks, search-control rules) has a hidden cost: at every decision the system must test whether the knowledge applies. Its net effect on problem-solving time is `savings × application frequency − match cost`. A learner that keeps everything it can justify gets slower as it learns, even when every rule it learns is correct.**

> **Provenance.** Minton 1990, *Quantitative results concerning the utility of explanation-based learning*, Artificial Intelligence 42:363–391; a revision of the AAAI-88 best paper (`raw/minton-1990-quantitative-results-utility-explanation-based-learning.md`). A measurement paper on one built system, PRODIGY, in three domains. The MAX/MORRIS macro-operator results (Minton 1985), Soar's expensive chunks (Tambe & Newell 1988) and Markovitch & Scott 1988 are **second-hand**, as the author reports them. The conversion is **lossy**. The cumulative-time curves of Figs. 2–4 are lost; their captions and the prose numbers survive. Tables 2–7 survive intact. Terminology: EBL (explanation-based learning) is the family. [[wiki/concepts/explanation-based-generalization.md]] is the one method of that family the wiki already holds; PRODIGY's explainer is EBS (explanation-based specialization).

---

## The formalism

| Object | Form | Note |
|---|---|---|
| **Utility of a rule** (§5.3) | `U = AvrSavings × ApplicFreq − AvrMatchCost` | `AvrSavings`: time saved when the rule applies, because search is cut. `ApplicFreq`: probability that the rule applies when it is tested. `AvrMatchCost`: time to test it. Every unit is CPU time |
| **Who pays** | The match cost is paid every time the rule is *tested*; the savings only when it *applies* | So a rule's cost scales with how often the decision point comes up, and its benefit with how often it fires |
| **Matching cost** (§3.1) | Matching a conjunctive description with existentially quantified variables is NP-complete. With nested quantifiers, as in PRODIGY's rule language, it is PSPACE-complete (Garey & Johnson 1979) | EBL "converts a tree search problem into a matching problem". The matching then needs search of its own: *knowledge search* |
| **Why faster hardware does not remove it** | Learned descriptions are bounded neither in number (each useful search path is a candidate) nor in size (Gomoku rules with hundreds of conjuncts) | The fix has to be not to learn overly expensive descriptions, priced "relative to its computational architecture" |
| **Optimal compression is undecidable** (§5.2) | The cheapest descriptions are `TRUE` and `FALSE`. An optimal compressor would reduce every valid formula to `TRUE`, which first-order logic does not permit | All compression is heuristic |

**Three effects of a learned macro-operator** (MAX/MORRIS on a STRIPS-like (Stanford Research Institute Problem Solver) planner, §3, second-hand):

| Effect | Sign | Size |
|---|---|---|
| **Re-ordering** ("experiential bias"): sequences that succeeded before are tried first | + | The main source of improvement |
| **Decreased path cost**: one macro step is cheaper than its primitive sequence | + | Minor. Matching a macro's preconditions costs about as much as matching its primitives in turn |
| **Increased redundancy** | − | (i) Macros duplicate part of the search space, so when no macro helps the primitives repeat the work. (ii) Macros sharing an initial subsequence test the same preconditions again and again. This is why a learner can do *worse* than a non-learner |

Hence the operating principle: **utility is highest when a small set of rules covers most problems.** MORRIS, which kept only frequently used macros and macros that escape local maxima, beat MAX, which kept all of them, over 25 examples. Korf's macro tables eliminate search on Rubik's cube, but most domains lack the properties they need.

---

## PRODIGY

| Component | Content |
|---|---|
| **Problem solver** | Means-ends analysis with conditional effects and a simple reason-maintenance system. Decision cycle: choose a node, a goal at it, an operator for the goal, bindings for the operator; apply if applicable, else subgoal on its unmatched preconditions |
| **Control rules** | Select, reject or prefer a candidate at any of the four choice points. With no rule, the solver makes a quick arbitrary choice ("casual commitment") |
| **Target concepts** (meta-level, declared) | `SUCCEEDS` → preference rules; `FAILS` (no solution consistent with the choice) → rejection rules; `SOLE-ALTERNATIVE` (all others fail) → selection rules; `GOAL-INTERFERENCE` (a condition must be re-achieved in every solution consistent with the choice) → preference rules. Each target concept carries heuristics for picking training examples from the trace ("the success of an operator is interesting only if other operators failed") |
| **1. Explain** (EBS) | Maps the trace directly into a proof, with no search, from two axiom sets: hand-crafted *architectural* axioms about the solver and *domain* axioms derived automatically from the operators and the current rules. Its weakest preconditions are the initial rule condition |
| **2. Compress** | Partial evaluation, then domain-independent logical transformations (De Morgan, raising common subexpressions, conjunct ordering), then a time-limited theorem prover over optional user-supplied simplification axioms (e.g. the robot holds at most one block). It can also merge rules from several examples (`HOLDING x` succeeds if `x` is on the table; `HOLDING y` succeeds if `y` is on a block → `HOLDING z` always succeeds) |
| **3. Evaluate utility** | *Estimate* at write time from the training example: admit the rule only if the savings it would have produced exceed its match cost. Then *validate* during later solving: match cost and application frequency are measured, savings stays the estimate. Rules with negative utility are discarded |
| **Snowballing** (footnote 6) | Every rule gets a domain axiom so that its firing can be explained. A poor rule therefore degrades the explanations produced while it is present, which yields more poor rules. Utility filtering keeps bad rules out of later proofs |

---

## Results (§6)

Three domains: blocks world; an extended STRIPS robot domain (doors, keys, pushing and carrying); machine-shop scheduling. About 100 training problems of increasing size, learning off, then 100 test problems, 80 CPU s cap each.

| Unsolved test problems (Table 2) | Blocks | STRIPS | Scheduling |
|---|---|---|---|
| Hand-coded rules | 0 | 1 | 4 |
| Learned rules | 2 | 3 | 7 |
| No control rules | 19 | 49 | 32 |

Cumulative time with learned rules was ~50–100% worse than with expert hand-coded rules in every domain, and much better than with no rules.

| Over all 100 test problems | STRIPS: nodes | STRIPS: s / node | Scheduling: nodes | Scheduling: s / node |
|---|---|---|---|---|
| Hand-coded rules | 3,992 | 0.274 | 1,970 | 0.497 |
| Learned rules | 4,038 | 0.379 | 3,029 | 0.454 |
| No control rules | 52,821 | 0.098 | 33,790 | 0.096 |

- **Rules cut nodes 11–17× and raise the cost per node 2.8–5.2×.** The search saved is paid for partly in matching.
- **The two domains fail differently.** STRIPS (and blocks): learned and hand-coded rules carry about the same knowledge (same node count), but the learned ones express it less efficiently. Scheduling: the learned rules are slightly *cheaper* per node but less general, so they focus the search less (1.5× the nodes).
- The learned rules were provably correct; the hand-coded ones contained several errors, found only by comparing solutions. Hand-coding the scheduling rules took about eight hours.

### Ablations (§6.1, §7)

| Manipulation (domain) | Result |
|---|---|
| Rules found useful, by target concept (Table 6) | `FAILS` 11 / 12 / 10, `GOAL-INTERFERENCE` 3 / 6 / 17, `SOLE-ALTERNATIVE` 4 / 6 / 4, `SUCCEEDS` 1 / 6 / 6 (blocks / STRIPS / scheduling). No single type accounts for the gain. **Rejection rules are the largest class in two domains of three** |
| Compression stages 2 and 3 off (blocks) | **Worse than no control rules.** Explanations of failure must cover *every* failed alternative, and these "tend to be pages long, and highly redundant" |
| Compression stage 3 off (blocks) | ~40% worse than full; still better than no rules |
| Utility filtering (Table 7): explained → estimated useful → validated useful | Blocks 328 → 69 → 19. STRIPS 588 → 130 → 30. Scheduling 946 → 243 → 37. **About 4–6% of explained examples become kept rules** |
| Estimate only, no empirical validation (blocks) | ~65% worse than full; still better than no rules |
| No estimate, no validation (blocks) | Performance "deteriorated so rapidly that the full test phase could not be completed" |
| Unselective macro-operators (all three) | **Slower than no control rules** in every domain |
| Selective macro-operators | Robot: slight gain. Scheduling: slight loss. Blocks: as fast as PRODIGY's EBL, with solutions **~50% longer** |

**Why the blocks-world macros were fast and bad.** The planner normally backtracks on a state-cycle (put A on B, then take it off). A macro such as `(UNSTACK x y)(PUTDOWN x)(PICKUP y)` jumps over the intermediate states where the cycle would have been detected. On `(ON A B) ∧ (ON B C)` with the wrong goal order, the macro picks B up from under A instead of backtracking to the goal-ordering decision. The 8-step plan stacks A, unstacks it, and stacks it again. "The macro-operators caused the system to trade solution quality for search time."

---

## The author's critique (§8–9)

| Component | Limitation |
|---|---|
| **Target concepts** | Too few for human-level performance. Hand-coded rules reveal missing kinds: resource bottlenecks in scheduling, actions that achieve several goals at once in planning. The system cannot modify its own target concepts or theory |
| **Theory** | Hand-engineered so that explanations come out at a useful generality. **No recursive explanations**, so PRODIGY cannot form "under" and cannot learn that if `x` is under `y`, `(CLEAR x)` should precede `(ON z y)`. Its rules are overspecific there: EBL's *generalization-to-N* problem (Shavlik & DeJong 1987, not ingested) |
| **Competing explanations** | At a leaf the explainer uses whatever reason the solver reports. If `PICKUP` fails for reason₁ and `UNSTACK` for reason₁ or reason₂, picking reason₂ gives a narrower rule (fails when reason₁ ∧ reason₂) than picking reason₁ (fails when reason₁). PRODIGY cannot compare explanations; it can only reject those of negative utility |
| **Compression** | Runs after, and independently of, explanation, so it cannot steer it. Only equivalence-preserving transforms |
| **Utility evaluation** | Savings are estimated, not measured. **Rules are evaluated one at a time**, so the best *set* is not guaranteed: a new selection rule changes the application frequency of an old rejection rule. Evaluation comes last and gives explanation and compression little guidance |
| **Methodology** | The result depends on the domain's *specification* as operators, not on the domain ("it performs well given our representation of the blocks world"). It also depends on the solver architecture. Comparing PRODIGY with Soar is "analogous to comparing optimizing compilers for two different languages" |

---

## What it gives the wiki `(brainstorm)`

Read against [[wiki/concepts/abstraction-graph.md]]. Under that page's rules PRODIGY is a reference for how the cache objective (row 11) was approximated, not a component.

| Abstraction-graph object | Utility-problem object | What it adds | Where it stops |
|---|---|---|---|
| **Cache objective** `completion frequency × stakes / memory` | `savings × ApplicFreq − match cost` | **A measured, two-sided gate.** The four gates on that page are one-sided. This one has a benefit term and a cost term in the same currency, and its ablation shows the gate is load-bearing: no gate made the test phase impossible, estimate-only was 65% worse | No stakes term. The currency is time because every learned rule is correct by construction; quality is not traded |
| **Memory denominator** | Match cost | **The cost of a lit node is paid per test, not per item held.** It grows with how often its decision point comes up and with the node's size, and it is a read cost: per-node time rose 2.8–5.2×. This is the budget table's "a read sweeps the store", measured | No storage term at all; PRODIGY never runs out of memory |
| **Derived schema lit in one shot** ([[wiki/concepts/explanation-based-generalization.md]]) | One example, one explanation, one rule | **That a derived node *can* be lit from one instance does not mean it should be.** 4–6% of explained examples survive the gate. A derived write needs a price as well as a proof | The estimate of savings uses only the writing example, so frequency is unknown at write time |
| **Frequency term** | `ApplicFreq` measured after the write | The frequency term cannot be read at write time; it has to be measured on later queries. So the write is provisional and the gate has two stages: admit on a one-example estimate, retire on measured use | — |
| **Per-node objective** | Rules evaluated one at a time | **The utility of a lit set is not the sum of its nodes' utilities.** A selection rule changes how often a rejection rule is tested. A per-node objective is not guaranteed to find the best set | The source names the problem and does not solve it |
| **Provenance** (row 9) | Snowballing: poor rules enter later proofs | A derived node's premises include earlier derived nodes, so one bad lit node contaminates the nodes derived through it. The gate has to run *before* a node may serve as a premise | [[wiki/entities/truth-maintenance-system.md]]'s retraction is the repair once one is in; PRODIGY only filters |
| **Lossy edge** | Macros that skip cycle detection | **A compiled path can hide a check the primitive path performed.** The macro was exact as a state transition and still lost the cycle test that lived on its intermediate states. This is the options page's "lossy overlay" in a planner: solutions 50% longer | Not scored as error by the utility metric, which only sees time |

**Three design claims `(brainstorm)`.**

1. **Price a node by the reads it costs, not by the space it takes.** Any store read by match against every lit node pays per lit node at every query. A brain-inspired store whose read is parallel content addressing ([[wiki/concepts/associative-memory.md]]) moves the cost from time to interference: more stored patterns raise crosstalk rather than latency. Minton's §3.1 argument then becomes a capacity argument. Untested.
2. **Rejectors carry most of the useful control knowledge.** In two of three domains the largest class of kept rules rejects a candidate. Macro-operators, which can only propose, could not encode "what not to do" (§8.1). These rejectors are computed from the same theory as the solver, so they are pruners, not independent checkers (`G68`).
3. **A common currency removes the exchange rate only while accuracy is held fixed.** Savings and match cost are both seconds, so PRODIGY needs no price on computation. The one place quality moved (macro plan length) the metric did not register it (`G107`).

---

## Open problems

- **Savings is never measured.** Measuring it needs runs with and without each rule; PRODIGY uses the one-example estimate. The author suggests random-problem measurement or an analytic savings metric.
- **Set-level utility.** Rule interactions make per-rule evaluation inexact. No method in the source or the wiki scores a set of cached nodes jointly.
- **The gate is last.** Explanation, compression and utility run in series, so the price cannot steer which explanation is built or how it is simplified.
- **Recursive explanations.** Without them, rules about "under" stay overspecific: generalization-to-N on the EBL side of `G70`.
- **The domain specification decides.** The same domain under a different operator encoding can make learning useful or useless. That is `G73`'s charge from the speed-up side: the representation is handed in and it sets the result.
- **No neural form.** Nothing in the wiki computes a per-node `savings × frequency − read cost`, and no biological store is known to retire an entry because testing it costs more than it saves.

---

## Connections

- **[[wiki/concepts/explanation-based-generalization.md]]** — the write this page prices. EBG lights a rule on every successful proof with operationality as a yes/no constraint. Minton supplies the price that constraint lacked, and measures that writing every justified rule makes the solver slower than writing none.
- **[[wiki/concepts/abstraction-graph.md]]** — a measured, two-sided approximation of that page's cache objective; its per-test match cost is that page's memory denominator measured in time, since a lit node's hold cost there is its share of every sweep. It shows a derived node's one-shot write needs a utility gate (4–6% survive), and that the objective is not additive over nodes, which that page carries as an open problem.
- **[[wiki/concepts/computational-reuse.md]]** — the cost side that page's space–time trade leaves out. A cache entry is paid for at every lookup that tests it, not only in storage. PRODIGY's admit-then-validate rule is a built answer to that page's open questions of when to cache and how long to keep an entry.
- **[[wiki/concepts/temporal-abstraction-options.md]]** — macro-operators are options in a planner, and they show the same negative transfer in two forms. Unselective macros are slower than no macros in every domain. Selective blocks-world macros skip the intermediate states where cycle detection would act, giving solutions 50% longer. Empirical utility validation is a built rule for discarding a compiled action, the mechanism that page says HRL lacks.
- **[[wiki/entities/dreamcoder.md]]** — the other built acceptance test for a learned library entry. DreamCoder admits an abstraction if it raises the posterior, a description-length price. PRODIGY admits a rule if it saves more time than its match costs, a read-cost price. Neither prices what the other does.
- **[[wiki/concepts/representational-change.md]]** — a second cost of a cached chunk, not counted in match time. A chunk from past experience can hide the components a new problem needs, and the impasse lasts until it is decomposed. Neither PRODIGY nor Soar has decomposition, and the source notes no model of it existed in 1999.

---

**Sources:** Minton 1990 (`raw/minton-1990-quantitative-results-utility-explanation-based-learning.md`).
