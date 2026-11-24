# Truth Maintenance System (TMS) — Doyle 1979

**A problem-solver subsystem that stores beliefs as nodes and reasons for them as *justifications*. A justification makes a node believed (`in`) when every node in its inlist is `in` and every node in its outlist is `out`. The current belief set is recomputed from the justifications, not stored: each `in` node gets one well-founded (non-circular) supporting justification. A belief resting on the *absence* of another belief is an **assumption**. Retracting one means giving a reason against it, and the assumption comes back if that reason later fails. Contradictions are handled by **dependency-directed backtracking**: trace back to the assumptions underneath, record the set as a *nogood*, and retract one of them with a reason that cites the others.**

> **Provenance.** Doyle, J. (1979), *A Truth Maintenance System*, MIT AI Lab Memo 521, June 1979; the journal version appeared in *Artificial Intelligence* (general knowledge) (`raw/doyle-1979-truth-maintenance-system.md`). Based on Doyle's 1977 MSc thesis; §§6–7 are new in the memo. OCR of an image-only scan, **lossy**: the node-table examples are partly garbled (statements such as `TIME(M) = 1000` show up as `13:88`/`1888`) and Figures 1–3 survive only as fragments. The procedures are reconstructed from the prose, which states each step. There is no benchmark and no quantitative evaluation; §9 lists the programs that used it. **Abbreviation clash:** elsewhere in the wiki "TMS" means transcranial magnetic stimulation ([[wiki/glossary.md]]). On this page it means only the truth maintenance system. Lines marked "general knowledge" are not in the source.

**Why the wiki holds it.** [[wiki/concepts/abstraction-graph.md]] named this system as the reference model for its row 9 (a provenance pointer per lit node) and for P7 (revision cost = the dependent cone), listed as a precedent not yet ingested. This page is that reference: what a provenance pointer has to be for revision to work, built and run, with the costs its author reported.

---

## Architecture

| Component | Definition | Note |
|---|---|---|
| **Node** | A potential belief, rule or procedure. The TMS stores the statement `St(N)` and **never inspects it** | Inference, representation and contradiction detection all belong to the problem solver. The TMS works on the dependency structure alone |
| **Support status** | `in` (at least one valid justification) or `out` (none). **Not** true/false | "No reason can make P out. (At most, it can make ¬P in as well.)" |
| **Negation** | `P` and `¬P` are separate nodes | Gives a four-element belief set: neither, `P` only, `¬P` only, both (Belnap). Doyle argues against three-valued true/false/unknown: "for hard problems and tough decisions, these 'transient' states can be quite long-lived" |
| **SL (support-list) justification** | `(SL inlist outlist)`, valid iff every inlist node is `in` and every outlist node is `out` | Empty/empty = **premise** (always valid). Inlist only = **monotonic deduction**. Non-empty outlist = **non-monotonic**: the inlist gives the reasons for wanting the node, and the outlist names the beliefs whose absence authorises it |
| **CP (conditional-proof) justification** | `(CP consequent inhypotheses outhypotheses)`, valid iff the consequent is `in` whenever the inhypotheses are `in` and the outhypotheses are `out` | The natural-deduction discharge step. It *subtracts* the hypotheses' dependencies, where SL *adds* them. Evaluated only opportunistically (below) |
| **Justification-set** | All justifications for a node, each one a separate reason | The node is `in` iff at least one is valid |
| **Supporting justification** | The one SL-justification, out of the set, that forms the node's **well-founded** argument | Always SL, never CP. Justifications are tried oldest first |
| **Assumption** | A node whose supporting justification has a non-empty outlist | So an assumption has a reason too: "ungrounded yet reasoned". `P ← (SL () (¬P))` is the bare assumption of `P` |
| **Contradiction node** | A node the problem solver marks as inconsistent | Being `in` triggers backtracking |
| **External / internal form** | Each justification has a problem-solver form (`Modus-Ponens A A⊃B`) and an internal SL/CP form | The TMS keeps the external form for explanations and never reads it |

### Dependency relations

| Relation | Definition | Use |
|---|---|---|
| **Antecedents** | For an `in` node: the nodes of its supporting justification. An `out` node has none | — |
| **Supporting-nodes** | For `in` nodes: the antecedents. For `out` nodes: one node per justification that invalidates it (an `out` inlist node or an `in` outlist node) | Chosen so the status cannot change unless a supporting-node changes or a new valid justification arrives |
| **Foundations** | Transitive closure of the antecedents | The nodes in the node's well-founded argument |
| **Ancestors** | Transitive closure of the supporting-nodes | Everything that could change the node's status. Can include the node itself |
| **Consequences** | Nodes that mention this node in any justification | Stored on the node |
| **Affected-consequences** | Consequences that have this node among their supporting-nodes | — |
| **Believed-consequences** | `in` consequences that have this node among their antecedents | — |
| **Repercussions** | Transitive closure of the affected-consequences | **What must be re-examined** when the node changes |
| **Believed-repercussions** | Transitive closure of the believed-consequences | **What currently rests on the node** |

### Formal summary

```
in(N)  ⟺  ∃ j ∈ J(N) : valid(j), with j's argument well-founded
valid(SL I O)  ⟺  ∀n∈I: in(n)  ∧  ∀n∈O: out(n)
assumption(N)  ⟺  outlist(supporting-justification(N)) ≠ ∅
```

---

## Mechanisms

### 1. The truth maintenance process (adding a justification)

| Step | Action |
|---|---|
| 1 | Add the justification and register the node as a consequence of every node it mentions. If the node is already `in`, or the justification is invalid, update bookkeeping and stop |
| 2 | If nothing depends on the node, mark it `in` and stop. Otherwise collect the list `L` = the node plus its **repercussions**, and record their old statuses |
| 3 | Mark every node in `L` `nil` (no well-founded support yet) |
| 4 | Propagate well-founded support: a node becomes `in` if a justification is valid on non-`nil` nodes alone, and `out` if every justification is invalid on them. Recurse into the `nil` consequences |
| 5 | **Relax circularities**: treat each remaining `nil` as `out` and evaluate the SL-justifications. If a node comes `in` while it already has affected-consequences, re-mark them and loop |
| 6 | Derive SL-equivalents of newly valid CP-justifications. Run backtracking on every contradiction that is `in`. Repeat if either step changed anything |
| 7 | Signal the problem solver about every `out→in` and `in→out` change |

**Three kinds of circularity.**

| Kind | Example | TMS behaviour |
|---|---|---|
| All members can consistently be `out` | `G ← (SL (F H) ())`, `H ← (SL (F G) ())`: two equations supporting each other | Both go `out` once their outside support fails. A simple per-justification check would wrongly keep both `in`. **This is why support must be well-founded** |
| At least one member must be `in` (even loop) | `F ← (SL () (G))`, `G ← (SL () (F))` | Either `F` in and `G` out, or the reverse: a binary choice. The relaxation picks one blindly |
| Unsatisfiable (odd loop) | `F ← (SL () (F))` | No labelling exists. **The implementation loops forever**: the check was removed for speed |

**Incrementality fails in two ways.** (i) Some satisfiable cases need a node *outside* `L` to change. For example, `F` is `in` and not in `L`, and `G ← (SL (F) (G))`. Done correctly, truth maintenance is then non-incremental. (ii) Large numbers of nodes may be examined only to be left as they were. When several consistent labellings exist, the relaxation picks one with no guidance. Doyle: "Methods for choosing between alternate revisions must have some idea of what all the alternate revisions are, and these are very hard to determine accurately."

### 2. Dependency-directed backtracking

| Step | Action |
|---|---|
| 1 | Find the **maximal assumptions** `S = {A₁…Aₙ}` in the contradiction's foundations: those that are not in the foundations of another assumption in `S` |
| 2 | Create (or reuse) a **nogood** node `NG`, meaning `¬(St(A₁) ∧ … ∧ St(Aₙ))`, justified by `(CP C S ())`. Because the CP-justification subtracts the assumptions, **`NG` stays `in` after they are retracted** |
| 3 | Pick a **culprit** `Aᵢ` and one of the `out` nodes `D_j` in its outlist (a "denial" of it). Justify `D_j ← (SL (NG, A₁…Aᵢ₋₁, Aᵢ₊₁…Aₙ) (D₁…D_{j−1}, D_{j+1}…D_k))` |
| 4 | If the contradiction is still `in`, repeat. If no assumption is left, report an unanalysable contradiction |

- **The culprit and the denial are chosen at random.** Doyle: "Blind search is inadequate for all but the simplest sorts of problems."
- **Only assumptions can be retracted.** A premise justification cannot be undone by backtracking. The problem solver must write anything it may later need to revise as an assumption.
- **Worked case.** A meeting defaults to 10:00 in room 813. A prior booking contradicts the pair, so nogood `{time, room}` is recorded and the room moves to 801. When 801 also fails, the second contradiction traces back to the time assumption alone. A one-member nogood is recorded and the time changes; the first nogood remains.

### 3. Summarising arguments (conditional proof as abstraction)

| Device | What it does |
|---|---|
| **FIS (Find Independent Support)** | From a valid CP-justification, compute the SL-justification that is equivalent *now*. It collects the nodes in the consequent's foundations that are neither the hypotheses nor their repercussions, but feed directly into the argument. Their `in` members become the inlist and their `out` members the outlist |
| **SUM justification** (proposed, not implemented) | `(SUM C IH OH)` keeps the hypotheses and cuts out the intermediate argument. "Summarizing the argument for the consequent by excising the intermediate part" |
| **Generalisation by subtraction** | An amplifier's voltage gain is computed from an assumed typical input voltage. Discharging that hypothesis leaves the gain "depending only on characteristics of the circuit, not on the particular input voltage value used in the computation" |
| **Structured descriptions** | Each role of a description gets an external node `Eᵢ` and an internal node `Iᵢ ← (SL (D Eᵢ) ())`. The result is passed out as `Eᵢ ← (SUM Iᵢ (D) ())`. The explanation of an adder's external sum then cites the description and its inputs, not the internal partial sums |

To summarise, "one must know the form of the desired summarization". Doyle's answer is to structure arguments as they are built, not to analyse them afterwards. Collapsing the national-election example into a single summary step leaves the argument empty, because every intermediate total was computed from individual ballots.

### 4. Dialectical arguments: argument steps as beliefs

A module that wants `N ← (SL I O)` instead creates `J` = "`I` and `O` SL-justify `N`" and `¬J` = "`J` is challenged". It then writes:

```
N ← (SL (J ∪ I) O)        J ← (SL () (¬J))
```

| Consequence (Doyle) | Reading |
|---|---|
| Any belief can be rejected the same way: give an unchallenged argument against one of its steps or premises | premises become assumptions too, since the premise justification is itself assumed |
| The belief system is **additive**: arguments are never discarded, all change comes from adding arguments | past debates are kept and not repeated |
| Choosing what to believe has to be explicit, because many revisions are possible | Quine's pragmatic belief revision |
| Each inference module becomes a *debater*: it argues for its conclusion and against the rivals | modularity |
| Blind backtracking becomes useless, because every node now rests on a very large number of assumptions | it needs the guided choice of §8 |

### 5. Models of other agents' beliefs

For each node `N` in agent `U`'s belief system there are two mirror nodes, `UB[N]` and `¬UB[N]`, with `¬UB[N] ← (SL () (UB[N]))` (everything in `U` is `out` until justified). Each justification `(SL I O)` of `U`'s gets a node `UB[J]`, and

```
UB[N] ← (SL ({UB[J]} ∪ {UB[M] : M ∈ I} ∪ {¬UB[M] : M ∈ O}) ())
```

Revising `U`'s system therefore runs on the modeller's own TMS. The construction repeats for every level of nesting. Doyle reads it as the `Bel(p⊃q) ⊃ (Bel p ⊃ Bel q)` schema of modal belief logics. It assumes the other agent runs "the same basic 'program' but has different data". That assumption is the basis of the "introspective" problem solver he proposes, which models others from its own self-description.

### 6. Control encoded in assumptions

| Structure | Justifications | Behaviour |
|---|---|---|
| **Default among known alternatives** `{A₁…Aₙ}` | `Aᵢ ← (SL (G) (A₁…Aᵢ₋₁, Aᵢ₊₁…Aₙ))` | `Aᵢ` is `in` until any alternative gets a valid reason. Backtracking against `Aᵢ` justifies another alternative, which in effect makes a new default from the ones left |
| **Default with an open set of alternatives** | `Aᵢ ← (SL (G) (¬Aᵢ))`; `¬Aᵢ ← (SL (A_j) ())` for each `j ≠ i` | New alternatives can be added later. If backtracking rules the default out, nothing picks a replacement: that needs an external mechanism |
| **Ordered sequence of alternatives** | `Aᵢ ← (SL (G, ¬A₁…¬Aᵢ₋₁) (¬Aᵢ))` | Alternatives are tried in order as each is denied. A rejected alternative cannot be reconsidered. Doyle gives a three-node-per-alternative variant (`PA` possible, `NSA` not selected, `ROA` ruled out) that allows it |
| **Equivalence-class representative** | `SRᵢ ← (SL (PRᵢ) (SR₁…SRᵢ₋₁))`; `Rᵢ ← (CP SRᵢ () (SR₁…SRᵢ₋₁))` | The *choice* of representative is hidden from backtracking. A contradiction blames the reasons the value was suggested for, not the selection |

Doyle's general claim: a non-monotonic justification "contributes a fragment of control information", an order in which beliefs are tried. Explicit choice rules are the other route. In a **reflexive interpreter**, the problem solver's own control state is represented among its beliefs as a task network. Making a choice is a choice task, and belief-revision rules are plans for choice tasks, indexed by state, each "a specialization of the general dependency-directed backtracking procedure". This is proposed in the source, not implemented.

---

## Key results

No quantitative results. What the source reports:

| Claim | Basis |
|---|---|
| Non-monotonic justifications deal with three problems that monotonic reasoning has: commonsense defaults, part of the frame problem (changing the current belief set non-monotonically), and control (inferences about which inferences to make) | §1.1 argument. Most of the frame problem ("laws of motion", their retrieval) is declared out of scope |
| **Reasoned retraction**: an assumption is retracted only by giving a reason, and comes back when that reason becomes invalid | definition |
| First implemented September 1976, as an extension of Stallman & Sussman's fact garbage collector in the ARS circuit-analysis program | §9 |
| Used in the circuit programs SYN and QUAL, Steele & Sussman's constraint language, and AMORD (blocks world, circuit analysis, compilers). Extensions: graded belief (Friedman; Stansfield), chronological contexts (London; Thompson), a three-valued, clause-based variant (McAllester) | §9, cited not reproduced |
| **Not keeping the records costs more than keeping them**: without derivation records a system must "continually rederiv[e] information in large searches caused by changing irrelevant assumptions", and errors in large, evolving databases cannot be corrected | §10 argument, aimed at MICRO-PLANNER and the context mechanisms of CONNIVER and QA4 |

---

## Limitations (stated by Doyle)

| Limitation | Where |
|---|---|
| Culprit and denial chosen blindly; a guided choice is needed | §4, §8 |
| Unsatisfiable circularities make it loop forever; the check was removed for speed | §3.1, §3.2 step 5 |
| Some revisions need nodes outside the repercussions, so the process is not always incremental; and many nodes can be examined only to be left unchanged | §3.2, §9 |
| Several consistent labellings may exist, and nothing chooses among them | §3.2 step 5 |
| Handling CP-justifications is "considerably more complex than one might imagine". Doyle would rather have FIS as a separate facility the user calls, since a CP-justification is usually expected to hold only where it was created | §9 |
| Belief is binary: "no non-trivial grading". Doyle suggests calling it an *opinion* revision system, after Dennett: one new item "may lead to sizable changes in the set of opinions" | §10 |
| Long-standing beliefs that humans hold "independently of their reasons" ("burn-in"), and self-justifying leaps of faith, are explicitly not modelled | §1.1 |
| The problem solver has to mark contradictions and decide which beliefs are assumptions. The TMS cannot retract premises | §4 |
| Overhead of recording every justification. Doyle's proposed fixes: summarisation, or keeping only the records from which the rest can be recomputed | §10 |

---

## Comparison to related models

| System | Where provenance lives | Revision | Graded | Nesting (beliefs about beliefs) | Page |
|---|---|---|---|---|---|
| **TMS (Doyle 1979)** | Justification-set per node, one well-founded supporting justification; recomputed, never read off a tag | Incremental relabelling over repercussions; backtracking with nogoods | No | Yes, mirror nodes on one network | this page |
| Assumption-based TMS (de Kleer 1986) | Each node labelled with the minimal assumption sets it holds under, so several contexts are held at once (general knowledge, not ingested) | No single current labelling to revise | No | — | — |
| Explicit/implicit belief logic (Levesque 1984) | None: a static belief set | None: no write, no revision | No | No (excluded) | [[wiki/concepts/explicit-implicit-belief.md]] |
| SME's belief maintenance system | Evidence pairs `(s(A), s(¬A))` propagated over match hypotheses; `NoGood` sets of conflicting matches carried upward | None: scoring only, no backtracking | Yes (Dempster–Shafer) | No | [[wiki/entities/sme.md]] |
| Self-RAG | A passage pointer plus a support grade written beside each generated segment at emission | None | 3 levels | No | [[wiki/entities/self-rag.md]] |
| LISA | None: inferred units written in the same format as stated ones; the inability to tell fact from conjecture is a stated limitation | — | — | — | [[wiki/entities/lisa.md]] |
| Human source monitoring | No tag: source attributed at read time from the record's qualities under a goal-set criterion | Criterion shifts; heuristic and systematic checks | Yes | — | [[wiki/concepts/source-monitoring.md]] |

---

## How it maps onto the abstraction graph `(brainstorm)`

Read against [[wiki/concepts/abstraction-graph.md]]. Under that page's rules this is a reference for how row 9 was approximated, not a component.

| Abstraction-graph object | TMS object | What the TMS adds | Where it stops |
|---|---|---|---|
| **Provenance** (row 9): "the derivation that lit the node" | Supporting justification, chosen from a justification-set | (i) **The pointer has to be well-founded.** If pointers are allowed to support nodes through each other, a node stays believed after its outside reason is gone. (ii) A node can hold several derivations and only one of them supports it; Doyle lists using several supporting justifications as an improvement. (iii) The reviser never reads content, so provenance is a pure graph object | Binary, no depth. The external form (which rule fired) is kept but never used |
| Terminal provenance values: observed, told, innate | Premise justification `(SL () ())`; assumptions | An assumption has a reason: it is `in` because a denial is absent. A **strong, revisable default** ([[wiki/concepts/core-knowledge.md]], `T11`) is the default-among-alternatives structure: `in` until any alternative gets a reason, and back when that reason fails | No observed/told distinction. Premises cannot be retracted, so anything innate that must stay revisable has to be written as an assumption |
| **Dependent cone** (Understanding; P7) | Believed-repercussions against repercussions | **Two cones, not one.** The believed cone is what falls. The affected cone also includes `out` nodes that may come `in`, and it is what has to be re-examined. Revision cost is the affected cone, which is larger. P7 should be stated on that cone | Neither cone is measured in a human |
| **Refutation never deletes**; a context-local fact against a schema (Context is cue) | Reasoned retraction; the dialectical store is additive | When the defeater's support goes, the retracted assumption returns automatically. The abstraction graph's context-local fact gives the same restoration when the context changes | No context: a defeater is global once it is `in` |
| **Inconsistent axiom set**: the conflict write against the weakest link of the losing derivation | Backtracking: maximal assumptions → nogood → culprit | (i) The nogood is a written fact that outlives the culprit's retraction and stops the same combination being tried again. (ii) **When the derivations share more than one member, the choice of culprit is underdetermined**, and blind choice fails on anything but simple problems; the abstraction graph's weakest-link rule (lowest completion score) is its answer | The guided choice (revision plans indexed by state) is proposed, not built |
| **Concept = named sub-derivation** (chess worked case); a cached conclusion | CP / SUM justification; FIS | **The provenance of a cached conclusion should be the summarised premises, not the whole chain.** Discharging a hypothesis is generalisation: the gain no longer depends on the test voltage. Explanation-based generalisation turns this step into a learning rule. It regresses the target through one proof and stores the result as a rule, but it drops the proof ([[wiki/concepts/explanation-based-generalization.md]]). The CP justification is the revisable support such a rule lacks | FIS output is valid "in the situation in which it is created". Doyle wants it called by the user, not maintained |
| **Strategy nodes** (What to light) | Control encoded in patterns of non-monotonic justifications; the reflexive interpreter | A precedent for strategy as ordinary beliefs about the agent's own control state, revised by the same machinery | The reflexive interpreter is unimplemented in this source |
| **Theory of mind** = a coarse model of another agent's lit set (Two graphs) | `UB[N]` mirror nodes | The nesting Levesque's logic excludes, done on one network with no new machinery, under a same-program assumption | Every inference rule inside a belief space has to assert the matching justification-belief, which is the cost of the mirroring |
| **Depth** (graded register) | — | — | The TMS has none. Doyle's "burn-in" (a long-held belief that persists independently of its reasons) is depth outliving provenance: the abstraction graph's **stale** state seen from the provenance side |

**(brainstorm) Two design claims the source supports.**

1. **Revision can be content-blind.** Every step above (relabelling, backtracking, summarisation, nesting) runs on the justification graph alone; the TMS never opens a statement. So a reviser that is *architecturally denied* the content of the nodes it revises is enough for row 9's job. This is the `L2` reading of the content-free hippocampal index, which [[wiki/concepts/abstraction-graph.md]] lists as a Correspondence miss: it records *which* modules were co-active and nothing about what they held. Untested: no neural store has been shown to compute believed-repercussions.
2. **The cost of provenance is a memory term and the cost of losing it is a compute term.** Doyle's §10 argument is the cache objective's trade applied to the pointer itself. Without records, irrelevant changes force re-derivation. This prices `G71`'s tag: it pays for itself in a store whose premises keep changing, and not in one whose premises are fixed.

---

## Open problems

- **Which culprit.** The backtracker gets a set and picks blindly. Epistemic entrenchment (Alchourrón–Gärdenfors–Makinson belief revision, general knowledge, not ingested) is the formal ordering that would supply the choice. On the abstraction graph the candidate is the depth register: retract the shallowest member.
- **Which labelling.** When several consistent labellings exist, the relaxation picks one at random. Choosing between them needs an enumeration of the alternatives, which Doyle says is very hard to get.
- **Binary status.** No grading. The graded extensions in §9 are cited, not given. A graded `in` would need a rule for composing trust along a chain, which [[wiki/concepts/abstraction-graph.md]] lists as open.
- **No learning.** The TMS revises labels. It never learns which assumptions tend to fail, and no nogood is generalised beyond its exact set.
- **No neural realisation.** `(brainstorm)` A justification network is a bipartite AND graph (justification → node) with inhibitory outlist edges and OR over justifications: a threshold network with excitatory and inhibitory inputs. Its well-founded labelling is a fixed point, which is reachable by settling only if odd inhibitory loops are absent; that is Doyle's unsatisfiable case. Untested.

---

## Connections

- **[[wiki/concepts/abstraction-graph.md]]** — the reference model for that page's row 9 and P7. It requires provenance pointers to be well-founded. It splits the dependent cone into what falls (believed-repercussions) and what must be re-examined (repercussions). It shows the inconsistent-root-set repair is underdetermined when the derivations share more than one member, and it gives the cached concept a summarised provenance through conditional proof.
- **[[wiki/concepts/explicit-implicit-belief.md]]** — the static logic this system is the dynamic counterpart of. Both refuse to equate a held belief with a truth value and keep `P` and `¬P` as separate holdings (Belnap's four values). Levesque gives the semantics of a belief set with no write; Doyle gives the write and the revision with no semantics, plus the nested belief spaces Levesque excludes.
- **[[wiki/concepts/source-monitoring.md]]** — the biological contrast: this system keeps every derivation exactly and recomputes each node's status from it, while the human reader keeps no source field and attributes provenance from the record's qualities. The two are `T418`'s Positions A and B in their purest forms.
- **[[wiki/concepts/core-knowledge.md]]** — its "strong, revisable default, not an inviolable constraint" is this system's default-among-alternatives structure. A node is `in` while no alternative has a reason, is defeated by any reason for one, and comes back when that reason fails. A premise, which cannot be retracted, is the inviolable-constraint form that page rules out.
- **[[wiki/entities/sme.md]]** — the analogy engine's scoring layer is a graded descendant of this system (evidence pairs propagated over match hypotheses). Its `NoGood` sets play the nogood's role, recording jointly inconsistent elements and carrying them upward, but SME uses them to avoid ever building an inconsistent mapping, where this system backtracks out of one.
- **[[wiki/entities/self-rag.md]]** — a learned provenance tag written once at emission and never used again, against this system's provenance, which is kept, recomputed and used to retract. The tag is what this system's records look like with the revision machinery taken out.
- **[[wiki/concepts/explanation-based-generalization.md]]** — the learning step this system's summarisation stops short of. Regressing a target through a proof is generalisation by discharging the example's specifics, as FIS discharges a hypothesis. EBG stores the result as a rule with no justification kept, so it cannot be retracted when a premise fails. Its inconsistent-theory case (a default against a computed value) is the contradiction this system's backtracking resolves.
- **[[wiki/entities/lao-star.md]]** — both exclude circular support on the derivation side: a justification network rejects non-well-founded support, and AO\* rejects a looped solution graph, where a loop is circular reasoning. LAO\* shows the exclusion is specific to problem-reduction connectors. Once a connector is a chance node, a loop is a legitimate retry.

---

**Sources:** Doyle 1979 (`raw/doyle-1979-truth-maintenance-system.md`).
