# Representational Change

**An impasse (persistent failure with no next move) is broken by changing the problem representation, not by searching harder inside it. There are two separately measurable change operators. Constraint relaxation widens the set of states that count as a solution. Chunk decomposition refines the parse of the input. Each is applied narrowest-first (constraints of small scope, loose chunks), is triggered by failure rather than chosen, and once applied persists and transfers to every problem where the same constraint or chunk applies, whatever the surface similarity.**

> **Provenance.** Knoblich, Ohlsson, Haider & Rhenius 1999, *Constraint relaxation and chunk decomposition in insight problem solving*, Journal of Experimental Psychology: Learning, Memory, and Cognition 25(6):1534–1555 (`raw/knoblich-1999-constraint-relaxation-chunk-decomposition-insight.md`). Behavioural, four experiments (N = 20, 38, 78, 34), one task domain (matchstick arithmetic). No computational model; the theory is Ohlsson 1992b's, as the authors state it. The conversion is **lossy**. The cumulative-solution figures (Figs. 2–9) are lost, and their captions and the prose numbers survive. The problem tables (Tables 1, 4, 6) have garbled Roman numerals, so individual items are not carried. Timing tables 2, 3, 5, 8, 9, 11 and 12 were rebuilt from scattered cells and checked against the prose. The Experiment 2 prose contains two direction typos ("Type A … slower than … Type B"; "Type A … less often than … Type D"). The direction of the stated prediction and the medians are read as correct.

---

## The theory

| Object | Definition | Difficulty ordering | Transfer prediction |
|---|---|---|---|
| **Initial representation** | Past experience activates knowledge elements (constraints, chunks, operators, schemas) that implicitly define the solution space. If none of them helps, the space holds no solution: an **impasse** | — | — |
| **Constraint** | Knowledge of what does and does not count as a solution (a door must not be damaged while opening it) | Probability of relaxation ∝ 1 / **scope**. Scope = how much of the representation changes if the constraint goes. In a parse tree, scope is the height of the node the constraint applies at. Relaxing few, narrow constraints is easier than relaxing many or wide ones | Once relaxed, stays relaxed: initial differences vanish on a second encounter |
| **Chunk** | A perceptual pattern over recurring features, applied automatically | Probability of decomposition ∝ 1 / **tightness**. **Loose**: components are themselves chunks (chess position → pieces; `VII` → `V`, `I`, `I`). **Tight**: components are not meaningful (`V` → two slanted sticks; Miller's binary `111₂` recoded as `7`) | Once decomposed, stays decomposed |
| **Trigger** | Neither operator is deliberate or voluntary. Each is "one of the mind's responses to persistent failure" | Revision is ordered (local before global, cf. Chi 1992, Vosniadou 1994, Rokeach 1970), never all at once, which would produce "kaleidoscopic confusion" | — |
| **Resolution** | If the revised space contains a short solution, execution is swift: the exploration → impasse → insight → execution sequence | — | — |

**Matchstick arithmetic.** A false Roman-numeral equation made of sticks; move exactly one stick to make it true. Every problem is a single move, so difficulty is only the difficulty of *thinking of* the move. Arithmetic knowledge, if obeyed, makes every problem unsolvable.

| Level of the parse | Constraint applying there | Chunk class |
|---|---|---|
| Numeral (`I`, `IV`, `VII`) | **Value**: a numeral changes only with a compensating change elsewhere | Composite numerals loose. `I`, `V`, `X` and `−` tight |
| Functional term (`III + II`) | **Operator**: `+`, `−`, `=` cannot be arbitrarily added, removed or changed | `+` and `=` intermediate: decomposable into meaningful sticks, never usually decomposed |
| Whole equation | **Tautology**: an equation has the form `X = f(Y, Z)`, never `X = X = X` | — |

| Type | Example → solution | Constraints relaxed | Chunks decomposed | Predicted rank |
|---|---|---|---|---|
| **A** | `VI = VII + I` → `VII = VI + I` | value | loose | easiest |
| **B** | `I = II + II` → `I = III − II` | value + operator | loose + intermediate | > A |
| **C** | `III = III + III` → `III = III = III` | operator + tautology | intermediate | > B |
| **D** | `XI = III + III` → `VI = III + III` | value | **tight** (`X` → `V`) | > A; vs B/C unpredicted (no interval scale) |

A → B → C is a ladder of widening constraint scope. A vs D isolates chunk tightness with the constraint held fixed.

---

## Results

**Block-1 median solution times in seconds (unsolved counted as the 300 s limit).**

| Experiment | N | A | B | C | D | Ordering |
|---|---|---|---|---|---|---|
| 1A (Hamburg) | 20 | 40 | 155 | 300 | 140 | A < B < C, A < D; all p < .05 |
| 1B (Munich, two new item sets) | 38 | 43 | 126 | 300 | 104 | Same; no version effect |
| 2 (Chicago, less familiar with Roman numerals: 561 vs 457 ms per training trial) | 78 | 61 | 95 | 300 | 300 | Same |

- **Solution frequency gives the same order** in every experiment, at every 1-minute interval of the cumulative curves. The non-significant frequency contrasts are A vs B in 1B (p = .12) and 2 (p = .14), D transfer in 1A (p = .13) and B transfer in 2 (p = .14). The authors put them down to ceiling (Type A 96%, Type B 90% solved in Exp 2) and small N. The times are significant in each case. On A vs D in 1A the source contradicts itself: the results report p < .05 and the General Discussion and Table 13 call it non-significant.
- **D ≈ B** in difficulty, measured.
- **The predicted order was never violated** across experiments or measures.

**Transfer (second block of matched problems).**

| Measure | Result |
|---|---|
| Difficulty levels out | Exp 1A Block-2 medians A 33, B 38, C 10, D 42 s, no significant differences. Exp 2 solution 66% → 96% |
| Transfer ∝ initial difficulty | Significant problem type × block interaction in every experiment. Type A shows no frequency transfer (p = .80, .89) |
| **Surface similarity does not drive it** (Exp 2) | Four groups: same problems, same numerals in a new order, same order with new numerals, both different. Solution %: 96 / 99 / 95 / 95. Main effect of similarity F(3, 74) = 0.34, p = .79. Same-same vs different-different: no difference for any type |
| Residual similarity effect | Times only, and only for the hardest types: C p < .05, D p = .08. Even the least similar C and D were faster than the most similar A and B |
| Unpredicted reversal | Exp 2 Block 2: C (8 s) and D (18 s) faster than A (45 s). The theory predicts levelling, not reversal; the authors' explanations are ad hoc (all numerals identical in D items) |

**Dissociation (Exp 3).** The tautological form is the reverse move: start from `VI = III = III`, solve to `VI = III + III`. A constraint account predicts that the tautology-first version of C is easy and relaxes the constraint for regular C. A chunk account predicts that the form does not matter for D.

| | A | C | D |
|---|---|---|---|
| Block-1 solved, regular-first / tautology-first | 94 / 97% | **61 / 100%** (χ² = 12.59, p < .001) | 61 / 69% (n.s.) |
| Regular problem median, regular-first (Block 1) / tautology-first (Block 2) | 32 / 37 s | **175 / 11 s** | 193 / 46 s |
| Tautological problem median, first encounter / after regular | 79 / 12 s | 27 / 18 s (n.s.) | 106 / 21 s |

- **One example of the forbidden form relaxes the constraint.** Seeing a valid tautology made regular C the fastest type. Solving regular C first did not speed tautological C. The transfer is one-directional.
- **The form leaves chunk difficulty alone.** D is equally hard in both forms and transfers both ways.
- **The goal's form is itself a constraint.** Tautological A was slower than regular A (79 vs 32 s, p = .09), because solvers first try to turn the equal sign back into an operator, i.e. to restore the regular form. Prior regular-A experience removed this (12 s).

---

## Rival accounts the authors reject

| Account | What it gets right | Why it fails here |
|---|---|---|
| Gestalt reorganisation (Köhler, Wertheimer) | Insight is restructuring | Underspecified: says nothing about why C and D take longer than A |
| Variation and selection (Campbell 1960; generate-and-test; trial and error) | Solvers do generate moves until one works | Without an order over moves, no difficulty differences and no differential transfer |
| Gradual transformation (Weisberg) | Extended creative work | Solutions take seconds to minutes and are not revised products |
| Functional fixedness (Duncker 1945) | Familiar function blocks the use needed | Every problem uses matches, so no differences; explains the impasse but not how it is resolved |
| Mental ruts / Einstellung (Luchins 1942; Smith 1995) | Repeated wrong paths gain activation | Predicts escape only after a pause or a new stimulus. Neither happened: the display never changed and there was no break |
| Remote associations; differential recall of procedures | — | Needs auxiliary assumptions about why the needed association or procedure is remote. Students have no prior matchstick hierarchy, and sliding or rotating an object is not rare |
| Identical elements (Thorndike 1903; Singley & Anderson 1989) | Transfer as shared elements | Exp 2: transfer is indexed by constraint and chunk, not by surface overlap |

---

## Limitations

| Limitation | Source | Consequence for a builder |
|---|---|---|
| **No independent evidence that knowledge is held as constraints** | Authors | What was tested is the matchstick form of the hypothesis, not the general one. The chunk claims are on firmer ground: training explicitly taught `VII` ⊃ `I` |
| **Scope and tightness are assigned by the authors' analysis**, three levels each | This page | The ordering variable is not measured independently of the difficulty it predicts. A learned representation would have to compute scope itself |
| **No interval scale** | Authors | The trade-off between relaxing a constraint and decomposing a chunk is unpriced (D ≈ B was found, not predicted) |
| **One domain, one move per problem** | This page | The within-frame search space is a handful of moves, so persistent failure is close to exhaustion of the frame. Nothing here says how the trigger behaves when the in-frame space is large |
| **"There are no models of chunk decomposition"** | Authors | Chunk *formation* is modelled (Anderson 1993; Rosenbloom, Laird & Newell 1989); its inverse has no mechanism in 1999, nor in the wiki |
| **Behavioural only** | This page | No substrate. The trigger, the ordering and the persistent write are unlocated |
| **Lossy clip** | This page | Item-level data and the cumulative curves cannot be checked |

---

## Design reading (brainstorm)

Read against [[wiki/concepts/problem-framing.md]] and [[wiki/concepts/abstraction-graph.md]]. Matchstick arithmetic is a reference for one measured case, not a component.

| Wiki object | Knoblich object | What it adds | Where it stops |
|---|---|---|---|
| **Framing** ([[wiki/concepts/problem-framing.md]]) | Initial representation retrieved by reminding | A framing has **at least two separately revisable parts**: a set of constraints on what counts as a solution, and a parse of the input. Exp 3 dissociates them | Both start from a *retrieved* frame (arithmetic). Nothing is constructed from nothing (`G73`) |
| **"No criterion decides that a framing is wrong"** | Persistent failure | **The human has no framing-error detector either.** The trigger is failure, and the ambiguity between "wrong frame" and "unlucky search" is resolved by a fixed revision order, not by a test | Works when failure is near-exhaustion of a small space. The large-space case is still open (`G74`, `G17`) |
| **P7: revision resistance grows with the dependent cone** | Relaxation probability ∝ 1 / scope, scope = how much of the representation is affected | **P7's ordering measured in a framing.** Value < operator < tautology in every experiment, both measures | Scope is the authors' parse-tree height, not a counted cone, and difficulty is time-to-think, not a resistance read off a belief |
| **Success criterion** (`G72`) | Constraints, including the form of the goal state | **What counts as success is an imported, revisable prior**, loosened under failure. A single valid instance of the forbidden form relaxes it in one shot, one-directionally | The objective (a true equation) is still given. Only its admissible forms are revised |
| **Parse** (`G75`) | Chunk decomposition, loose before tight | **A parse-revision schedule, ordered by whether a chunk's components are themselves meaningful** | The tightness classes are hand-assigned. No mechanism decomposes |
| **"It all clicks"** | Insight = relaxation or decomposition, then a short search | **The click is a deletion, not an addition.** Removing one constraint unblocks every derivation it blocked, so one edit lights many derivations, the compression account's shape. But the edit removes a node from the active set rather than connecting a new one | Abruptness is asserted from the paradigm, not measured within a trial |
| **Transfer** | One exposure, persistent, surface-independent | The revision is written to the **frame**, not to the instance. Transfer is indexed by the revised element (`G14`'s instance → meta write, done in one shot by a failure) | No decay measured; both blocks were in one session |

**Three design claims `(brainstorm)`.**

1. **Attach a scope to every frame element, and revise smallest-scope first on failure.** In abstraction-graph terms, the scope of a constraint is the size of the cone it bounds. A controller that relaxes in increasing cone size reproduces the A < B < C order and is the cheapest revision policy. A solver that holds its constraints implicitly in a hand-set search space (every architecture in [[wiki/concepts/problem-framing.md]]'s table) has nothing to relax.
2. **The cost of a re-parse is set by whether the code kept the constituents addressable.** A loose chunk is a binding whose parts stay readable. A tight chunk is Halford's chunking ([[wiki/concepts/relational-reinterpretation.md]]): the components are gone and must be rebuilt with no prior meaning. That is an argument for structural codes that keep role and filler separately readable while bound (`G104`). Re-parsing such a code is a read; re-parsing a fused code is a new perception.
3. **Revision is a one-shot write at the frame level, and a counterexample is enough to make it.** Exp 3 says one observed solution of a forbidden form relaxes the constraint. A machine analogue: when an accepted solution violates a held constraint, delete the constraint at the meta level, not just for this task. This is the opposite of [[wiki/concepts/sampling-hypothesis-generation.md]]'s confident incumbent, where a probable start suppresses alternatives inside a fixed support.

---

## Open problems

- **What computes scope?** The ordering is the theory's predictive core, and it is assigned by hand. A model that derives scope from its own representation (cone size, parse-tree height, number of dependent states) and reproduces A < B < C has not been built.
- **What triggers an impasse?** "Persistent failure" has no duration, no count and no signal. Its interaction with search-space size is untested.
- **No model of chunk decomposition**, in 1999 or in the wiki. Chunk formation has several (Soar; ACT-R, Adaptive Control of Thought–Rational; [[wiki/concepts/explanation-based-generalization.md]]).
- **The exchange rate between the two operators** (D ≈ B) is unpredicted.
- **The reversal** (C and D fastest after transfer) is unexplained by the theory.
- **Persistence and decay.** Transfer was measured within one session. How long a relaxed constraint stays relaxed, and whether it reasserts itself in the original domain (arithmetic), is unmeasured.

---

## Connections

- **[[wiki/concepts/problem-framing.md]]** — the human measurement of revising a held framing. It splits the framing into a constraint set and a parse, revises each in a fixed order on failure, and shows that the "no criterion decides that a framing is wrong" problem is solved in people by an order of revision, not by a detector.
- **[[wiki/concepts/abstraction-graph.md]]** — the precedent for "It all clicks" and for P7. Relaxation resistance falls with the scope of the constraint, which is P7's dependent-cone ordering measured in a framing. On that page a constraint is a strategy node ("solutions of this kind are not expanded"), relaxation is the conflict write against it when a solution of the forbidden form is observed, so a fast-store fact is added and no schema is, and chunk decomposition is its Unplaced individuator's work.
- **[[wiki/concepts/relational-reinterpretation.md]]** — the tight chunk is that page's chunking (a relation collapsed into a unit that loses its components). Knoblich measures the cost of undoing it. A loose chunk keeps its constituents addressable and is decomposed first.
- **[[wiki/concepts/sampling-hypothesis-generation.md]]** — the contrast case for an impasse. A Metropolis–Hastings chain started at the framing-prompted hypothesis explores only inside a fixed support. Relaxation changes the support itself, which no start point or chain length can do.
- **[[wiki/concepts/utility-problem.md]]** — the other cost of a cached chunk. Minton prices a learned rule by its match time. Knoblich shows a chunk from past experience can also hide the components a new problem needs, and the remedy, decomposition, exists in neither PRODIGY nor Soar.
- **[[wiki/concepts/satisficing.md]]** — the same failure-driven loosening on a scalar instead of a structure. Simon's aspiration level falls when solutions are hard to find. Knoblich's constraints are relaxed one at a time, in order of scope, until the space contains a solution.

---

**Sources:** Knoblich, Ohlsson, Haider & Rhenius 1999 (`raw/knoblich-1999-constraint-relaxation-chunk-decomposition-insight.md`).
