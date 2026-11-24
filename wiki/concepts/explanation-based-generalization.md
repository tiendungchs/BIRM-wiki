# Explanation-Based Generalization (EBG)

**Explanation-based generalization (EBG) builds a justified general rule from one positive example in two steps. *Explain*: use a domain theory to prove that the example satisfies a goal concept, with every branch of the proof ending in an operational predicate. *Generalize*: regress the goal concept back through the general rules of that proof, keeping only the bindings and disjuncts this proof used, to get the weakest conditions under which the same proof goes through. The output is a *sufficient*, not a necessary, definition of the goal concept, written in operational terms. It is deduction: nothing is learned outside the deductive closure of the domain theory. What is learned is a cheaper-to-use form of something already implied.**

> **Provenance.** Mitchell, Keller & Kedar-Cabelli 1986, *Explanation-based generalization: A unifying view*, Machine Learning 1:47–80 (`raw/mitchell-1986-explanation-based-generalization-unifying-view.md`). A framework paper with no experiment and no quantitative result. Its three worked cases recast earlier systems (Borgida et al. 1985; Winston et al. 1983; Mitchell, Utgoff & Banerji 1983). Everything said about other systems (LEX2, STABB, ANALOGY, Soar, METALEX, UNIMEM, DeJong's schema learner, the STRIPS-like learners) is **second-hand**, as the authors report it. The conversion is **lossy**. Figures 1–4 (the explanation trees) are lost. The LEX generalization formula on p. 64 is blank. Logical symbols are garbled throughout (`∧` printed as `A`, `→` as `-»`, `⟺` as `»`). The derivations below are rebuilt from the prose, which states each regression step. Terminology: EBG is this paper's method. Explanation-based learning (EBL) is the wider family (DeJong & Mooney 1986, not ingested), and the wiki already uses that name on [[wiki/entities/lisa.md]].

---

## The problem

| Input (Table 1) | Definition | SAFE-TO-STACK case (Table 2, after Borgida et al. 1985) |
|---|---|---|
| **Goal concept** | A definition of the concept to be learned that *fails* the operationality criterion | `SAFE-TO-STACK(x,y) ⟺ ¬FRAGILE(y) ∨ LIGHTER(x,y)` |
| **Training example** | One positive example, written as ground literals | `ON(OBJ1,OBJ2)`, `ISA(OBJ1,BOX)`, `ISA(OBJ2,ENDTABLE)`, `COLOR(OBJ1,RED)`, `COLOR(OBJ2,BLUE)`, `VOLUME(OBJ1,1)`, `DENSITY(OBJ1,0.1)`, owners, … |
| **Domain theory** | Rules and facts that can explain why the example belongs to the concept | `VOLUME(p,v) ∧ DENSITY(p,d) → WEIGHT(p,v·d)`; `WEIGHT(p₁,w₁) ∧ WEIGHT(p₂,w₂) ∧ LESS(w₁,w₂) → LIGHTER(p₁,p₂)`; `ISA(p,ENDTABLE) → WEIGHT(p,5)` (a default); `LESS(0.1,5)` |
| **Operationality criterion** | A predicate over concept definitions: the form the output must take | Only the predicates used to describe examples, plus easily evaluated ones (`LESS`) |
| **Output** | A generalization of the example that is a sufficient definition of the goal concept and passes the criterion | `VOLUME(x,v) ∧ DENSITY(x,d) ∧ LESS(v·d,5) ∧ ISA(y,ENDTABLE) → SAFE-TO-STACK(x,y)` |

**The operationality criterion is what makes this learning.** Without it, the goal concept is already a correct output "and there would be nothing to learn". The term comes from Mostow 1981: a procedure is operational for an agent and a task if the agent can apply it to solve the task. Concepts are learned "not … as theoretical entities, but rather as practical entities to be used by a particular agent for a particular task."

---

## The method

| Step | Operation | Detail |
|---|---|---|
| **1. Explain** | Prove that the example satisfies the goal concept, using the domain theory | Each branch must end in an operational expression. The leaves are the **relevant features**: `VOLUME(OBJ1,1)`, `DENSITY(OBJ1,0.1)`, `ISA(OBJ2,ENDTABLE)`. Colour and owner never enter the proof. The **explanation structure** is the proof tree with each instantiated rule replaced by its general rule |
| **2. Generalize** | Regress the goal concept through the explanation structure. The conjunction of the regressed leaf expressions is the output | Regressing a formula `F` through a rule `R` gives the weakest conditions under which `R` infers `F` (goal regression: Waldinger 1977, Nilsson 1980; it is related to Dijkstra's weakest preconditions). EBG modifies it in two ways: (i) only the variable bindings used in *this* explanation are considered; (ii) for a disjunctive rule, only the disjunct the example satisfied is kept. So the result is sufficient rather than necessary-and-sufficient |

**One regression step.** Unify each conjunct with a rule's consequent and apply the substitution that is consistent with the example to that rule's antecedent. A conjunct that matches no consequent is carried over unchanged, with the substitutions collected so far applied to it. Substitutions from earlier steps must be applied before the next step; the paper credits DeJong 1986 for this correction.

| # | Regressed through | Result |
|---|---|---|
| 0 | — | `SAFE-TO-STACK(x,y)` |
| 1 | `LIGHTER(p₁,p₂) → SAFE-TO-STACK(p₁,p₂)`, the disjunct the example satisfied | `LIGHTER(x,y)` |
| 2 | the `LIGHTER` rule | `WEIGHT(x,w₁) ∧ WEIGHT(y,w₂) ∧ LESS(w₁,w₂)` |
| 3 | the `WEIGHT` rule (density × volume) for `x`, the end-table default for `y`. No rule concludes `LESS`, so it is carried over with `{x/p₁, v₁·d₁/w₁, y/p₂, 5/w₂}` applied | `VOLUME(x,v₁) ∧ DENSITY(x,d₁) ∧ LESS(v₁·d₁, 5) ∧ ISA(y,ENDTABLE)` |

### Three properties (§2.3)

| Property | Statement |
|---|---|
| **The proof picks the relevant features** | A single example is enough to separate relevant feature values from irrelevant ones. Step 2 then sets the constraint on the relevant values |
| **A complex feature costs no search** | `LESS(v₁·d₁, 5)` comes straight out of the proof. A similarity-based learner whose focusing heuristic prefers less complex features would first have to consider "vast numbers of syntactically simpler, irrelevant features" (why not that the two owners are of different sex?) |
| **The output is a specialization of the goal concept** | It covers only the examples this explanation covers, and the sufficient-only regression narrows it further. The authors give this as the reason to develop methods that use several examples |

**Replacing constants with variables is not enough.** In the CUP case regression comes down to replacing `OBJ1` with `x`. Earlier systems (Mitchell 1983's LEX2) assumed this always works. SAFE-TO-STACK shows that it does not. Regression composes terms from different parts of the proof (`v₁·d₁`) and keeps constants where no generalization is valid (`5`).

---

## Instantiations

| Case | Goal concept | Domain theory | Operationality | Output and lesson |
|---|---|---|---|---|
| **CUP** (after Winston et al. 1983's ANALOGY) | `CUP(x) ⟺ LIFTABLE(x) ∧ STABLE(x) ∧ OPEN-VESSEL(x)`: a functional definition | Three rules from structural features to the functional properties | Structural features that a vision system can recognize | `PART-OF(x,x_c) ∧ ISA(x_c,CONCAVITY) ∧ IS(x_c,UPWARD-POINTING) ∧ PART-OF(x,x_b) ∧ ISA(x_b,BOTTOM) ∧ IS(x_b,FLAT) ∧ PART-OF(x,x_h) ∧ ISA(x_h,HANDLE) ∧ IS(x,LIGHT) → CUP(x)` |
| **Search heuristic** (after LEX2; Mitchell, Utgoff & Banerji 1983) | `USEFUL-OP3(x) ⟺ ¬SOLVED(x) ∧ SOLVABLE(OP3(x))`, where `OP3` moves a constant out of an integrand | Domain-independent: `SOLVABLE(x) ⟺ ∃op SOLVED(op(x)) ∨ SOLVABLE(op(x))`. Domain-specific: `MATCHES` rules for `SOLVED` (no integral sign). Bridge: `MATCHES(op(x), y) ⟺ MATCHES(x, REGRESS(y, op))` | Easily computable features in LEX's generalization language | An operational precondition on the integrand. The formula is lost in the clip; the stated constraint is that the state must match `<any-fn> ∫ r₁·x^r₂ dx` with `r₂ ≠ −1`. Training example: `∫ 7x² dx` |
| **Wealth-acquisition schema** (DeJong 1981, 1983; appendix) | Action sequences that take actor `x` from not wealthy to wealthy | Rules about human goals, plans and exchanges | Usefulness for future story understanding | A KIDNAPPING schema with three roles (wants money; has money; is valued by the one with money). That the victim wore blue jeans is dropped. The explanation is the parser's *inference justification network* of data-dependency links. Whether that system regresses its goal concept "is unclear" |

**What LEX adds.**

- **Two different regressions.** Constraints on a state are regressed through *operators*, inside the explanation, by the `REGRESS` rule. The goal concept is regressed through *domain-theory rules*, in step 2.
- **The proof splits into a domain-independent part and a domain-dependent part** at the point where the solution path ends. Above it is knowledge about search (`SOLVABLE`); below it, knowledge about calculus. To learn heuristics in a new domain, replace only the lower part. To learn a different kind of heuristic in the same domain, change only the goal concept (for example to `MIN-COST-SOLN(SOLUTION-PATH(OP3, s))`).
- **STRIPS-like learners** (Fikes, Hart & Nilsson 1972; Utgoff 1984; Minton 1984; Mahadevan 1985) build only the lower part. They regress a solution property `P` through the operator sequence and never represent the goal concept, which is fixed and implicit. Minton's Go-Moku learner regresses "five X's in a row" through the winning sequence and gets "three X's, a blank on one side and two blanks on the other". Kibler & Porter 1985 name two conditions for regression to succeed: the operators must be invertible, and the representation language must be able to express what regression produces.
- **New vocabulary from the proof.** Utgoff's STABB names the constraints found by regression as new terms of LEX's language. One of them is the odd integers, defined as "the set of real numbers, x, such that subtracting 1 then dividing by 2 produces an integer".
- **Cost of evaluation constrains the output** (footnote 9). If the learned definition were allowed to contain hard-to-compute features such as `SOLVABLE`, the heuristic "would be so expensive to evaluate that its use would degrade, rather than improve, the problem solver's performance".

**What decides DeJong's level of generalization.** The schemata KIDNAPPING, BARGAINING-FOR-MONEY and BARGAINING-FOR-WEALTH all explain the story. DeJong chooses among them by three criteria: (1) whether the schema will be useful again, or summarizes an event unlikely to recur; (2) whether its preconditions are commonly achievable; (3) whether it achieves personal goals more efficiently than existing schemata. The authors read these as the operationality criterion for story understanding.

---

## Three readings (§4.1)

| Reading | Claim | Consequence the authors draw |
|---|---|---|
| **Theory-guided generalization of an example** | Interpret the example as a member of the goal concept, using the theory | How far an example generalizes depends on how general the domain-theory rules are. The system learns better to the extent that it learns new domain-theory rules |
| **Example-guided operationalization of the goal concept** | Re-express the goal concept in operational terms, with the theory as the means. In principle no example is needed: Mostow 1983's FOO and Keller 1983 operationalize without examples | **Examples focus the learner on the environment.** Operationalizing CUP without examples "amounts to … *designing* all possible classes of cups", most of which the vision system will never see |
| **Reformulating, operationalizing, deducing what is already known** | No knowledge that is new in principle | Still not trivial: once the rules of chess are known, the optimal strategy follows deductively from them. The limitation is that EBG depends entirely on its domain theory |

---

## Imperfect theories (§4.2.1)

| Problem | Example | Direction the source gives |
|---|---|---|
| **Incomplete** | Stock market and weather; no theory proves why a stock doubled | A *plausible* explanation from qualitative cause–effect links can still guide generalization: "cash on hand" is plausibly relevant, "the middle initial of the company president" is not |
| **Intractable** | Quantum physics for SAFE-TO-STACK; the rules of chess for why "pawn to king four" is good | Humans build "more abstract, tractable theories that are approximations to the underlying intractable theory", such as "there is no threat to the king if it is surrounded by many friendly pieces" (Tadepalli 1985). Left open: how to construct such theories, and how to "judge when they can safely be applied" |
| **Inconsistent** | SAFE-TO-STACK's default end-table weight against the weight computed from density and volume | One example can get inconsistent explanations. Two examples explained under different defaults give generalizations that are hard to merge |

**An extensional theory cannot do step 2.** Winston's ANALOGY explains by analogy to stored precedents annotated with causal links: a brick's flat bottom "causes" it to be stable, and a suitcase's handle makes it liftable. That theory is given by examples rather than by rules, so it supports a plausible explanation but not a proof. The program generalizes anyway. It implicitly assumes that every causal link `feature(OBJ1) → property(OBJ1)` is backed by a rule `∀x feature(x) → property(x)`.

---

## Combining with similarity-based generalization (§4.2.2)

| Method | Order | Is the result justified? |
|---|---|---|
| UNIMEM (Lebowitz 1985) | Similarity-based generalizations from many noisy examples first (midwestern members of Congress vote for farm subsidies), then explanation-based verification | Only the generalizations the theory can explain are kept |
| EBG per example, then a version space (Mitchell 1984) | Each EBG output is a generalized positive example and generalizes the specific boundary `S`. Explaining why a negative example fails gives a generalized negative that specializes the general boundary `G` | **No.** The method still makes inductive leaps licensed only by its generalization language, but it converges faster |
| Purpose-directed analogy (Kedar-Cabelli 1984, 1985) | Explain a second example by analogy with the first one's explanation, then merge the two explanations. Shared parts stay. Parts that differ become a disjunction (has a handle ∨ conical, as two ways to be graspable) or are replaced by the nearest common subexpression (`GRASPABLE`) | **Yes**, by the merged explanation. `GRASPABLE` gives a more general but less operational definition, so this method introduces disjunctions only where they are needed |

---

## Where the inputs come from (§4.2.3–4.2.4)

EBG takes four inputs from outside. The authors ask: "Is it possible to build a system that automatically formulates its own generalization tasks and these inputs?"

| System (second-hand) | What it formulates |
|---|---|
| **Soar** (Laird, Rosenbloom & Newell 1984, 1986) | Every subgoal it solves becomes a generalization task: infer the general conditions under which this solution can be reused. Solved by *implicit generalization* (chunking) |
| **Contextual learning** (Keller 1983, 1985, 1986) | Derives `USEFUL-OP3` from a top-level goal of making the problem solver more efficient. That goal leads to adding a filter that prunes search moves; the filter is defined by "useful"; and "useful" is then operationalized |
| **Kedar-Cabelli 1985** (proposed) | Derives the goal concept from an agent's purpose. Plan the actions that achieve the purpose (pour, grasp, lift, drink); the artifact's functional definition is the set of preconditions of the actions it takes part in. A different purpose (an ornament) gives a different definition |
| **METALEX** (Keller 1986) | Operationality becomes a *degree*, measured by running the problem solver against a performance objective ("minimize problem solving time"). Approximating transforms that do not preserve truth are allowed, and are judged by how much they help the objective |

---

## What it gives the wiki `(brainstorm)`

Read against [[wiki/concepts/abstraction-graph.md]]. Under that page's rules this is a reference for how a write was approximated, not a component.

| Abstraction-graph object | EBG object | What EBG adds | Where it stops |
|---|---|---|---|
| **Derivable-but-unlit → lit** ([[wiki/concepts/explicit-implicit-belief.md]]: explicit belief against its closure) | "Reformulate/deduce what the learner already knows implicitly" | **The write operation that lights a node of the closure**: one example, one proof, one regression. The new node is exact, and its provenance is the proof | It caches the leaves → goal rule. The intermediate lemmas (`LIGHTER`, `WEIGHT`) are domain-theory nodes it does not create |
| **Plasticity falls out of the node kind**; P4 (a schema with `k` free variables needs many instances) | A schema with four free variables from one example | P4 and the plasticity paragraph hold for **induced** schemas. A schema **derived exactly** from lit schemas can be lit in one shot, because the evidence is the proof and not the number of instances. Humans do this only with the background knowledge plus an instruction to use it, and they improve with a second example (Ahn et al. 1992, via [[wiki/entities/lisa.md]]) | The one-shot write is only as sound as the theory |
| **Every read writes, by its shortfall** (`T417`) | A rule is written on every *successful* proof; no mismatch is observed | A built system in which a correct derivation, with no feedback beyond the positive label, writes. Under `T417`'s graded Position A, the "shortfall" is the length of the chain that one completion could not cover | It writes unconditionally. Nothing measures whether the rule pays. When something does, about 4–6% of explained examples survive (Minton 1990, [[wiki/concepts/utility-problem.md]]) |
| **Cache objective** `completion frequency × stakes / memory` (What gets lit) | Example-guided operationalization; the operationality criterion | **The example is the frequency term.** It picks which of the derivable nodes to light, which avoids "designing all possible cups". **Operationality is the read-cost term**, enforced as a constraint: footnote 9 says a cached definition that is expensive to evaluate slows the system. METALEX turns the constraint into a degree measured against performance | Binary, with no price on it; EBG's output is never scored. The price is `savings × application frequency − match cost` ([[wiki/concepts/utility-problem.md]]) |
| **Generality axis** | The output specializes the goal concept | **A cached node is less general and cheaper than the goal it serves.** So generality and read cost are separate quantities, and the cache lights specializations | — |
| **Fidelity**: exact edges against lossy edges with `ε` | EBG covers exact edges only | The intractable-theory problem asks, in 1986, for both open problems of the lossy edge: build the approximate theory, and estimate when it is safe to apply (its `ε`) | — |
| **Provenance** (row 9) | "The explanation structure serves as a justification"; DeJong's data-dependency links | A cached rule whose provenance is the proof that produced it | Neither the rule nor its proof is kept as a revisable support. [[wiki/entities/truth-maintenance-system.md]]'s conditional-proof (CP) and summarisation (SUM) justifications are what a cached rule needs to stay revisable |
| **Inconsistent axiom set** (Understanding) | Inconsistent theory: the default rule against the computed rule | The same structure found from the learning side: two proofs from one theory reach incompatible bindings | No repair is given |

**Two design claims `(brainstorm)`.**

1. **Two routes write a schema, and they route error differently.** *Derived* (EBG): one shot, exact, sound relative to the theory. A counterexample to a derived rule is a counterexample to one of its premises, so the error has to travel back along the proof to the domain theory. *Induced* (anti-unification, [[wiki/concepts/least-general-generalization.md]]; the slow-rate write): many instances, and the error lands on the schema itself. An agent that writes both needs the provenance pointer (row 9) to tell them apart. This gives `G71`'s tag a use: it decides where an error is written.
2. **Regression is a backward pass over a proof.** Each step maps a constraint on a conclusion to the weakest constraint on its premises. The relevant features are the leaves that the backward pass reaches. Read that way, EBG is credit assignment over a derivation graph rather than over a weight graph, and it needs no second example because the derivation graph, unlike the weights, already holds the rules. Untested; no neural form is in the wiki.

---

## Open problems

- **Imperfect theories are the normal case.** All three kinds (incomplete, intractable, inconsistent) are left open, and the source says most real-world tasks have them.
- **One example undergeneralizes.** The output is a specialization of the goal concept. Of the three ways to combine examples, only purpose-directed analogy stays justified.
- **Nothing prices the learned rule.** Every proof adds a rule, and operationality is a yes/no predicate. Footnote 9 shows that an unpriced rule can slow the system down. Minton 1990 measures this: unselective macro-operator learning is slower than no learning in all three PRODIGY domains, and without a utility estimate performance collapses ([[wiki/concepts/utility-problem.md]]).
- **The inputs are handed in.** Goal concept, domain theory and operationality criterion all come from outside. That is `G73`'s charge (every architecture is handed its problem representation), stated in 1986. EBG computes *relevance* inside a frame it is given.
- **Regression needs invertible operators** and a representation language that can express what regression produces (Kibler & Porter 1985). No learned representation in the wiki is known to meet either condition.
- **No neural realization.** No page in the wiki computes a weakest precondition or regresses a constraint through a stored derivation.

---

## Connections

- **[[wiki/concepts/abstraction-graph.md]]** — the write operation that page's "concept = named sub-derivation" lacked: one example, one proof, one regression lights an exact node in one shot, written on that page into the fast store with a shallow basin and provenance at the proof, the second named exception to its store mapping. That qualifies the page's claim that a schema with free variables needs many instances, to induced schemas only. It also makes the example the frequency term of the cache objective and operationality its read-cost term, the memory denominator under that page's Budgets.
- **[[wiki/concepts/explicit-implicit-belief.md]]** — EBG is the learning step between that page's two closures. The domain theory's implicit beliefs are its closure under implication. EBG makes one of them explicit, chosen by an example, and so turns a co-NP-complete question about what follows into a linear lookup of what is held.
- **[[wiki/entities/truth-maintenance-system.md]]** — the revision machinery a cached EBG rule lacks. The TMS's conditional-proof justification and its summarisation device are generalisation by discharging hypotheses, the same move as regression, and they keep the summarised premises as revisable support. EBG stores the rule and drops the proof. EBG's inconsistent-theory problem (a default rule against a computed one) is the case the TMS's backtracking handles.
- **[[wiki/concepts/least-general-generalization.md]]** — the opposite extreme of the same output. Anti-unification generalizes from several examples with no background knowledge, and keeps every shared accident. EBG generalizes from one example with all of its background knowledge, and keeps only what the proof uses. The version-space combination here puts EBG's outputs in as the generalized positives that a specific-to-general boundary needs.
- **[[wiki/concepts/computational-reuse.md]]** — EBG is bottom-up memoization over a proof. A sub-derivation is cached as one rule, and the operationality criterion is that page's requirement that an entry be cheaper to use than to recompute. Soar's chunking, which that page lists as compiled productions, is the case that formulates its own EBG tasks.
- **[[wiki/concepts/amortized-inference.md]]** — the symbolic, exact counterpart of a recognition network. Both compile slow inference into a fast mapping. EBG's compiled rule is sound wherever the theory is and covers only the examples its proof covers, while an amortiser generalizes by interpolation and fails off its training distribution without a signal.
- **[[wiki/concepts/inductive-bias.md]]** — the paper's dividing line between two kinds of learner. A similarity-based learner needs an inductive bias (a restricted `H`) to make its leap. EBG replaces the bias with a domain theory and needs no leap. That moves the cost from `H`'s capacity to the theory's coverage, and the combined methods pay both.
- **[[wiki/entities/lisa.md]]** — the rival account of the same human data. Ahn et al. 1992 argue there that explanation-based learning is structure mapping between an instance and loose background schemas, not a separate mechanism. Winston's ANALOGY, explaining by annotated precedents, is the 1986 form of that position: step 1 without step 2.
- **[[wiki/entities/dreamcoder.md]]** — the inductive counterpart of library growth. DreamCoder abstracts a primitive from refactorings shared across many solved programs and keeps it only if it raises the posterior. EBG compiles one proof into a rule and has no acceptance test. DreamCoder has the utility check that EBG lacks.
- **[[wiki/entities/schema-mechanism.md]]** — the empirical route to a new rule in the same decade: a schema is lit from contingency statistics over many activations, one item per spinoff, with no domain theory. EBG lights a rule from one example and a proof, and needs the theory.
- **[[wiki/concepts/utility-problem.md]]** — the price this page's write lacks. PRODIGY runs an EBL (explanation-based learning) explainer, then compresses the rule and admits it only if `savings × application frequency − match cost > 0`, estimated from the example and validated on later problems. Without that gate, writing every justified rule makes the solver slower than writing none.

---

**Sources:** Mitchell, Keller & Kedar-Cabelli 1986 (`raw/mitchell-1986-explanation-based-generalization-unifying-view.md`); Minton 1990 (`raw/minton-1990-quantitative-results-utility-explanation-based-learning.md`).
