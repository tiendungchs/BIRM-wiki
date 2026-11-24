# Explicit and Implicit Belief — Logical Omniscience and its Tractable Cure

**An agent's *implicit* beliefs are everything that follows from what it holds, closed under classical implication. Its *explicit* beliefs are what it actually holds, closed only under tautological entailment from relevance logic. Explicit belief is not closed under implication, so it escapes logical omniscience. It can be inconsistent without every sentence being believed. And for a knowledge base (KB) and a query in conjunctive normal form (CNF), checking explicit belief takes time `O(mn)`, while checking implicit belief is co-NP-complete. Querying what an agent holds is cheap. Querying what it is committed to is intractable.**

> **Provenance.** Levesque 1984, *A logic of implicit and explicit belief*, AAAI-84 Proceedings, pp. 198–202 (`raw/levesque-1984-logic-implicit-explicit-belief.md`). A formal note: a semantics, a proof theory, three theorems (proofs deferred to a technical report), and a section arguing for the computational payoff. Written within the KRYPTON knowledge-representation project. The clip is a lossy PDF conversion. **The first page is missing**: the introduction, §1 and the start of §2, including Levesque's own statement of the problem. The text begins mid-way through his critique of the syntactic approach. The two-column layout is interleaved and the symbols are garbled (`B`, `L`, `∨`, `∧`, `¬`, `⊃`, `≡`). The ten axioms are reconstructed from the prose, which names each property and numbers double negation as axiom 8. The source has no experiment and makes no neural or cognitive claim. Lines marked "general knowledge" or "derived here" are not in the source.

---

## The problem: two wrong grains

| Approach | Belief is | Grain | Failure |
|---|---|---|---|
| **Possible worlds** (Hintikka 1962, Kripke frames) | the set of worlds accessible from the actual one | **too coarse**: two belief sets that imply the same sentences cannot be told apart | **Logical omniscience**: every tautology and every consequence of a belief is believed |
| **Syntactic** (Eberle 1974; Moore & Hendrix 1979; Konolige, with an incomplete set of deduction rules) | an explicit set of sentences inside the semantic structure | **too fine**: any two sets of sentences are distinct belief sets | `B(α ∨ β)` without `B(β ∨ α)` is satisfiable: the order of disjuncts becomes meaningful. Repairs ("a set holding `α ∨ β` must hold `β ∨ α`") are ad hoc, and there is no principled place to stop |
| **Levesque 1984** | a set of *situations* | in between: what must be believed follows from a notion of truth, not from a list of restrictions on sentence sets | — |

---

## Formalism

**Language `L`.** Propositional atoms `P`, connectives `∨`, `∧`, `¬`, and two unary operators: `B` (explicit belief) and `L` (implicit belief). Only `B`- and `L`-free sentences may occur inside `B` or `L`, so there is **no nesting and no metaknowledge**. Levesque defers that case, noting that even whether `B(Lα ⊃ α)` should be valid is unclear.

**Model structure `(S, 𝓑, T, F)`.**

| Component | Meaning |
|---|---|
| `S` | the set of all situations: partial possible worlds (after Barwise & Perry 1983, "but not too closely") |
| `𝓑 ⊆ S` | the situations that could be the actual one, according to what is believed |
| `T(p), F(p) ⊆ S` | the situations that support the truth of atom `p`, and those that support its falsity. The two are **independent**: a situation may support neither (silent on `p`) or both (**incoherent**) |
| `W(s)` | the possible worlds compatible with `s`: situations in exactly one of `T(p)` and `F(p)` for every `p`, and agreeing with `s` wherever `s` takes a side. Incoherent situations have no compatible world |

**Support relations** `⊨_T` (supports truth) and `⊨_F` (supports falsity). For atoms they read `T` and `F`. For the connectives they follow the usual clauses, swapping `T` and `F` under negation. The belief operators:

| Operator | Truth at `s` | Reading |
|---|---|---|
| `Bα` | every situation in `𝓑` supports the truth of `α` | explicit: true in every situation the agent's beliefs allow, where most sentences have no truth value |
| `Lα` | every *world* in `W(𝓑)` makes `α` true | implicit: the classical possible-worlds operator, with the worlds built out of the believed situations |

Each `T`/`F` pair is Belnap's four-valued logic (true, false, both, neither). That correspondence is how Theorem 1 is proved.

### Satisfiable sets: what explicit belief is free of

| Set | Shows |
|---|---|
| `{Bp, B(p ⊃ q), ¬Bq}` | beliefs are not closed under implication |
| `{¬B(p ∨ ¬p)}` | a tautology need not be believed |
| `{Bp, ¬B(p ∧ (q ∨ ¬q))}` | a logical equivalent of a belief need not be believed |
| `{Bp, B¬p, ¬Bq}` | beliefs can be inconsistent without every sentence being believed |

### Proof theory

| # | Axiom | For |
|---|---|---|
| 1 | `Lα`, for `α` a tautology | implicit |
| 2 | `Bα ⊃ Lα` | every explicit belief is implicit |
| 3 | `Lα ∧ L(α ⊃ β) ⊃ Lβ` | implicit closure under implication |
| 4 | `B(α ∧ β) ≡ B(β ∧ α)`; `B(α ∨ β) ≡ B(β ∨ α)` | commutativity |
| 5 | the same for `α ∧ (β ∧ γ)` and `α ∨ (β ∨ γ)` | associativity |
| 6 | `B(α ∧ (β ∨ γ)) ≡ B((α ∧ β) ∨ (α ∧ γ))`, and its dual | distributivity |
| 7 | `B¬(α ∨ β) ≡ B(¬α ∧ ¬β)`, and its dual | De Morgan |
| 8 | `B¬¬α ≡ Bα` | double negation |
| 9 | `Bα ∧ Bβ ≡ B(α ∧ β)` | conjunction |
| 10 | `Bα ∨ Bβ ⊃ B(α ∨ β)` | disjunction |

Modus ponens is the only inference rule. Levesque reads axioms 4–9 as **constraints on the individuation of beliefs, not as inferences**: `α ∨ β` and `β ∨ α` are "two lexical notations for the same belief". Axiom 10 is the exception.

| Result | Statement |
|---|---|
| **Theorem 1** | `⊨ Bα ⊃ Bβ` iff `α` entails `β` in relevance logic (Anderson & Belnap 1975). `L` contains relevance logic as a fragment, while `⊃` and the other connectives keep their classical meaning |
| **Theorem 2** | The axioms above are sound and complete for the semantics |
| **Theorem 3** | For a propositional KB and query `α`, both in CNF: deciding whether the KB *implies* `α` is co-NP-complete (the complement class of NP-complete problems). Deciding whether the KB *entails* `α` takes `O(mn)`, with `m = \|KB\|` and `n = \|α\|` |
| **Corollary 4** | In the worst case, `⊨ B(KB) ⊃ Lα` is very hard and `⊨ B(KB) ⊃ Bα` is relatively easy. At a fixed query size, computing what the KB explicitly believes grows at worst linearly with the KB. Computing its implications grows faster than any polynomial unless P = NP |
| **Known defect** | A sentence that is necessarily true but not logically valid is still implicitly believed, a problem Levesque says is general to possible-world semantics. It vanishes on *expansive* structures, where every set of atoms is exactly what some world supports. Validity and satisfiability are unchanged by restricting to them, and implicit belief becomes exactly logical consequence |

**What the `O(mn)` check is** (general knowledge, not in this paper). A CNF KB tautologically entails a CNF query iff every clause of the query contains some clause of the KB as a subset. The check is clause-by-clause containment against the store, with no chaining.

---

## The payoff Levesque claims

1. **Reasoning about other agents without assuming they are omniscient.** A speech-act planner (Perrault & Cohen 1979) holds a theory in `L` of another agent's beliefs. It can plan to *remind* that agent of something believed only implicitly, or walk it through an argument one implication at a time.
2. **A tractable knowledge-representation service.** The knowledge-representation system (KRYPTON) answers what is *explicitly* believed. When a question cannot be answered directly, the robot calling it **decides whether to work out the implications**. It can seek new facts, or abandon the question when it gets too expensive ("bring the umbrella just to be safe"). Deriving is then planned like any other activity, not hidden in a subroutine call.
3. **Against untuned theorem proving.** Encoding `L` into first-order logic and running resolution would throw away the gap that Theorem 3 measures.

Open, per Levesque: whether either advantage survives quantifiers and metaknowledge.

---

## What it gives the wiki `(brainstorm)`

| Wiki object | What the logic supplies | Where it stops |
|---|---|---|
| Lit set against derivation graph; the derived state *derivable-but-unlit* ([[wiki/concepts/abstraction-graph.md]]) | A formal semantics for the split. `B` is the lit set and `L` is its closure. `{Bp, B(p ⊃ q), ¬Bq}` is the derivable-but-unlit state, shown to be consistent | The page's derivation graph is the closure of the *world's* axioms. `L` is the closure of the *agent's* beliefs, so `L` is the part of the derivation graph reachable from the lit set. `B` is binary: no depth, no confidence, no grain |
| The completion read against derivation (rows 5 and 4–6 of that page's requirements table) | The split is a complexity theorem. A read of the store is a linear containment check, while derivation is co-NP-complete. That gives the cache/deriver decomposition ([[wiki/concepts/amortized-inference.md]]) a worst-case justification that does not depend on the query distribution | Propositional only. A schema with free variables is outside `L`. The linear bound assumes the store is held in CNF, and converting an arbitrary KB to CNF can grow it exponentially (general knowledge). So the cheap read is a *format* requirement on the store |
| Node identity: when two notations are one node | Axioms 4–8 are an individuation criterion: these rewrites never create a new node. A store keyed on unordered content gets commutativity and associativity for free | Distributivity and De Morgan are not free for a content-addressed store. Either the store canonicalises (CNF), or two notations of one belief complete as different nodes |
| An inconsistent axiom set ([[wiki/concepts/abstraction-graph.md]], Understanding) | `{Bp, B¬p, ¬Bq}`: explicit belief is paraconsistent, so a lit contradiction stays local | **Derived here**: if every situation in `𝓑` is incoherent, `W(𝓑) = ∅`, so `Lα` holds for every `α`. The closure explodes and the lit set does not. Only bounded derivation keeps a contradiction local |
| Partial perception ([[wiki/concepts/abstraction-graph.md]], Limits) | A situation is a sliver of the world: it supports some sentences, denies others and is silent on the rest | Situations are given in the model. Nothing builds one from an observation |
| Stopping at the budget (row 4's controller; `G15`, `G107`) | Derivation as a planned, abandonable act: answer from the store, then derive, look, or give up, depending on cost | No policy and no exchange rate are given. The robot "can decide" |
| Theory of mind as a coarse model of another agent's lit set ([[wiki/concepts/abstraction-graph.md]], Two graphs) | The other agent is modelled as a theory in `L`. "Reminding" lights a node in the other agent that is derivable but unlit there | No nesting: what I believe about what you believe is outside the language |
| Strategy nodes: nodes whose subject is the agent's own graph ([[wiki/concepts/abstraction-graph.md]], Reasoning) | — | The logic excludes exactly this. Metaknowledge is the case Levesque leaves open |
| Deduction, which [[wiki/concepts/reasoning.md]]'s census does not define | Two truth-preserving relations with a complexity gap between them: classical implication (`L`) and tautological entailment (`B`) | Neither is an inductive or abductive selection, so the census's seven definitions are untouched |

**The same move as Plotkin 1970.** [[wiki/concepts/least-general-generalization.md]] orders clauses by subsumption rather than implication because implication was possibly undecidable. Levesque bounds belief by entailment rather than implication because implication is intractable. Both replace implication by a weaker relation that a store can decide, which suggests a rule: the relations a bounded agent computes *over its store* are the decidable fragments, and implication is reached only by derivation.

---

## Open problems

- **No quantifiers.** Whether a tractable explicit-belief relation exists for a first-order store (schemas with free variables) is open in the source. That is the case [[wiki/concepts/abstraction-graph.md]] needs.
- **No metaknowledge.** Nesting `B` and `L` is excluded, so no belief about one's own or another's explicit beliefs is expressible. A justification network handles nesting with mirror nodes ("U believes N") on the modeller's own network, under the assumption that the other agent runs the same program on different data (Doyle 1979, [[wiki/entities/truth-maintenance-system.md]]).
- **No write.** The logic says what is explicitly believed, not how a derived sentence becomes explicit, or how a belief leaves when its reason goes (that revision is [[wiki/entities/truth-maintenance-system.md]]). Nothing caches a derivation's result into `𝓑`, which is the cache objective's job.
- **Binary belief.** Every explicit belief is equally held. The depth and confidence registers have no counterpart.
- **No neural realization.** `(brainstorm)` The containment check is a natural target for a content-addressed store: a query clause completes if some stored clause is a sub-pattern of it. That is pattern completion from a superset cue, the reverse of the usual partial cue. Untested.

---

## Connections

- **[[wiki/concepts/abstraction-graph.md]]** — gives that page's lit set against derivation graph a semantics: explicit belief is the lit set, implicit belief is its closure, and derivable-but-unlit is a satisfiable state. It turns the completion-read/derivation split into a complexity theorem, linear against co-NP-complete. It shows that a lit contradiction stays local while the closure explodes.
- **[[wiki/concepts/amortized-inference.md]]** — a worst-case reason for that page's cache/deriver split, independent of any query distribution: answering from what is held is linear in the store, while answering from what follows is co-NP-complete. The fallback to the expensive path is the planned act Levesque describes, with no rule given for when to take it.
- **[[wiki/concepts/reasoning.md]]** — supplies two truth-preserving relations, classical implication and tautological entailment, for that census's missing deduction. They are separated by tractability rather than by validity, so the census's seven inductive and abductive definitions are unchanged.
- **[[wiki/concepts/explanation-based-generalization.md]]** — a learning step that moves a sentence from implicit to explicit belief. The domain theory's closure is implicit belief. EBG picks one consequence, selected by an example and stated in operational terms, and stores it, so a later query is a linear lookup instead of a co-NP-complete derivation. It adds nothing outside the closure.
- **[[wiki/concepts/least-general-generalization.md]]** — the same move one level over: Plotkin orders clauses by subsumption because implication may be undecidable, and Levesque bounds belief by entailment because implication is intractable. In both, the store's relation is a decidable fragment of implication.
- **[[wiki/entities/truth-maintenance-system.md]]** — the dynamic counterpart of this static logic. Both refuse to equate holding a belief with a truth value and hold `P` and `¬P` separately (Belnap's four values). Doyle supplies the write, the revision and the nested belief spaces this logic lacks, but with no semantics and no complexity bound.
