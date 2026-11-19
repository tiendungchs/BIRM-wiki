# Analogical Mapping

**Given two relational structures — a base and a target — return the correspondence between their elements, then transfer the base structure the target lacks. Mapping is the operation that turns "this stored episode is similar" into "*this* element of it plays *that* role here", and it is the step every schema mechanism in the wiki assumes and none performs.**

[[wiki/concepts/subgraph-matching.md]] decides *whether* a stored structure applies; [[wiki/concepts/vector-symbolic-binding.md]] scores *how much* two structures resemble each other and explicitly stops there ("the correspondence itself is never computed, only scored"). This page holds the next operation: computing the correspondence, and using it to generate and *validate* new propositions about the target.

> **Provenance (second ingest).** Holyoak, K. J. (2012), *Analogy and relational reasoning*, in Holyoak & Morrison (eds.), *The Oxford Handbook of Thinking and Reasoning*, ch. 13 (`raw/holyoak-2012-analogy-relational-reasoning.md`). A review of the human literature — where the cost actually falls, what constrains inference, and what the prefrontal cortex contributes. Everything from it is marked in place; the section **The human process, priced** below carries the bulk.

> **Provenance.** Slipchenko & Rachkovskij, *Analogical mapping using similarity of binary distributed representations*, Int. J. Information Theories & Applications 16(3), 2009 (`raw/slipchenko-2009-analogical-mapping.md`). It also contains the wiki's most complete survey of the analogy-model landscape, reproduced in condensed form below. Some equations in the source are conversion-mangled and are restated here.

---

## The three processes, and where the cost is

| Process | Question | Cheap? | Wiki page |
|---|---|---|---|
| **Retrieval** | which stored episode is the closest analog to this one | Must be, it touches all of memory | [[wiki/entities/macfac.md]], [[wiki/concepts/vector-symbolic-binding.md]], [[wiki/concepts/subgraph-matching.md]] |
| **Mapping** | which element of the base corresponds to which element of the target | Traditionally not — this page | *here* |
| **Inference** | which base propositions transfer to the target, and are they any good | Downstream of mapping; needs an acceptance test | *here* + [[wiki/concepts/external-verification.md]] |

**The fourth process, and the reason the table has three rows.** The architectures name a fourth — **schema induction**, in which the completed analogy (source, target, and the correspondence itself) is written back to memory as a reusable structure. LISA has it, SME's family has it, the Companion architecture drops it. The wiki treats it on [[wiki/concepts/schema-assimilation.md]] rather than here. A language model drops it too, and the cost is measured: GPT-3 solves the radiation problem by analogy with the General story in context, then gives its non-analogical answer again once the context is cleared. "The system has learned nothing from processing the analogy" (Webb, Holyoak & Lu 2023, [[wiki/entities/digit-matrices.md]]).

**And the decomposition itself is contested** (Parsons & Davies 2022, [[wiki/entities/lateral-frontoparietal-network.md]]). Hummel & Holyoak's own position is that retrieval, mapping, inference and schema induction are "all special cases of the same sequential, directional algorithm" — ARCS and MAC/FAC need access and mapping to run *simultaneously*, because the constraints that pick a source have to shape the memory search while it runs. On the neural side no study has measured all four, access has never been imaged, and the two studies that split a trial into encoding and mapping phases found **more** frontoparietal activation in the phase where no mapping was required. So the row structure above is a convenience of exposition and of the wiki's build plan, not a finding — `T330`.

**Structural constraints on a legal mapping** (Markman & Gentner 2000): **parallel connectivity** — if two relations correspond, their arguments must correspond; **one-to-one** — each element maps to at most one element; **systematicity** — prefer the interpretation that preserves the largest interconnected system of higher-order relations. Analogy is not deduction: everything inference produces is a hypothesis and must be checked.

**The systematicity clause is contested for mapping** (`T416`). PAM ([[wiki/entities/pam.md]], Lu, Ichien & Holyoak 2022) holds no higher-order relation at all. It reproduces Gentner & Toupin's systematicity × compatibility effect in children from one extra keyword, and the authors re-read systematicity as text coherence among interconnected concept pairs. They concede higher-order propositions for inference and schema induction.

---

**Role-based relational reasoning** is the general capacity of which analogy is one case: *inferences about elements depend on commonalities in the roles they play, not on the elements' own features*. Something fills the role `barrier` if it blocks something else — landslide or poverty — and that binding alone licenses the inference that removing it ends the blockage. Analogy is the specific case where the source is a single case rather than a category.

---

## Stage 1 — Retrieval, where the cost actually is

The wiki's model table prices *mapping* (`n⁴`–`n!`) and treats retrieval as the cheap stage. The human data invert this:

| Measurement | Result |
|---|---|
| Tumour problem, no source analog (Gick & Holyoak 1980) | ~10% produce the convergence solution |
| Same, after studying the analogous "general" story, **no hint** | ~20% |
| Same, with the hint *"one of the stories you read earlier may help"* | **~75%** |
| Retrieval after 1–3 days: source in the **same** domain (Keane 1987) | **88%** retrieved |
| Same, source in a **remote** domain | **12%** retrieved |
| Transfer *once the source is cued*, same vs remote domain | **~86% either way** |
| Problem solved when source retrieval was cued by **relational** similarity (Gentner 2010; Gentner & Smith 2012, via Parsons & Davies 2022) | **~10%** |
| Same, when retrieval was cued by **semantic / surface** similarity | **~60%** |

The last two rows are the same claim with the sign made uncomfortable: **the cue that finds a usable source is the shallow one.** Depth of the analogy is a property of the mapping; *availability* of the analogy is a property of surface semantics, and a system that indexes memory by relational structure alone would retrieve the right kind of thing and solve fewer problems. This is the empirical basis for MAC/FAC's structure-blind first stage being a design choice rather than a concession (`T197`).

**Mapping is domain-blind; retrieval is not.** The entire distance penalty of a "far" analogy is paid at access. Holyoak's explanation is a computational asymmetry the wiki should adopt directly: in mapping, *which two things to compare has already been answered* and both sit in working memory, so relational comparison can run; in retrieval the question is open over all of long-term memory, and using relations as the cue costs working memory that is not available at that stage. Relational structure *does* influence retrieval — more so when some object similarity is also present, and more so for domain experts — but surface similarity dominates.

**One objective can carry both signs** ([[wiki/entities/pam.md]]). PAM uses its mapping log-likelihood at the best mapping as a retrieval score. Near and far sources for the radiation problem both map correctly while the near one scores higher (2.216 vs 1.665), and on Turney's 20-analog pool the score picks the intended source 17/20, losing only to nearer analogs (`T330`, `T185`).

**The hint effect reproduced in a system with no long-term store** (Webb, Holyoak & Lu 2023, [[wiki/entities/digit-matrices.md]]; qualitative, one session per condition). GPT-3 gives a non-convergence answer to the radiation problem alone and the convergence answer after the General story. With the General story placed among two distractor stories it reverts to the non-convergence answer. Adding the original study's hint makes it name the General story and give convergence. All sources are in the context window, so the failure without the hint is **selection among co-present sources**, not search over long-term memory. `(brainstorm)` Holyoak's asymmetry argument above locates the cost in an open search over all of memory. This replay suggests the hint-dependence survives when the search space is a few in-context items, as it does in Gick & Holyoak's own short-delay design.

This is the empirical case for the two-stage MAC/FAC architecture ([[wiki/entities/macfac.md]]), and simultaneously the case that **stage 1 is where the intelligence has to go**: the human system already has a working stage 2 and fails anyway.

---

## Stage 2 — Mapping

Everything below is one stage. The model landscape prices the operation, the representation and re-representation sections say what a code must supply for the operation to be cheap, and the four human results at the end say what the operation is actually constrained by — which is not only structure.

### The model landscape, priced

| Model | Representation | Mapping mechanism | Complexity | Failure noted by the source |
|---|---|---|---|---|
| **SME** (Falkenhainer et al. 1989, [[wiki/entities/sme.md]]) | Symbolic propositions | Local match enumeration → merge into globally consistent interpretations → systematicity score | `O(n²)`–`O(n!)` | No account of semantic similarity; too expensive to run per candidate, hence MAC/FAC's two stages |
| **ACME** (Holyoak & Thagard 1989) | Localist connectionist | Parallel constraint-satisfaction network, one node per candidate match, relaxation to a fixed point | `O(n⁴)` | Soft constraints let it violate one-to-one; will map structures with no semantic commonality; hand-crafted pragmatics |
| **CAB** (Larkey & Love 2003) | Localist, two directed graphs | Interactive activation among correspondence nodes | — | Localist brittleness |
| **IAM** (Keane et al. 1994) | Symbolic, incremental | Serial commitment, order-of-presentation effects | — | Fully serial → does not scale |
| **LISA** (Hummel & Holyoak 1997/2003) | Localist hierarchy + distributed semantic micro-features | Dynamic binding by **synchrony**; working-memory span = number of simultaneous phases | — | Does not scale to large analogs; vector similarity measures do not apply to a synchrony code |
| **STAR2** (Gray et al. 1997) | Tensor products | ACME-style constraint net on top | Tensor rank grows with arity | Exponential representation, used deliberately as a working-memory limit |
| **DRAMA** (Eliasmith & Thagard 2001) | HRRs | HRRs only *initialise* an ACME network | ACME's | Distributed representation is decorative; the mapping is still localist relaxation |
| **Copycat / Tabletop / AMBR** | Coalitions of micro-agents | Representation-building and mapping interleaved, context-sensitive | — | Domain-specific knowledge per micro-domain; no domain-general account |
| **This source (APNN)** | Sparse binary code-vectors | `argmax` of a **dot product** between re-representation codes | **`O(n·n′)` – `O(n²M)`**, `M` constant | See Limits |
| **PAM** (Lu, Ichien & Holyoak 2022, [[wiki/entities/pam.md]]) | Attributed graph: Word2vec concept nodes, **learned** BART relation-vector edges (540-d), pairwise only, no propositions | Graduated assignment on a quadratic-assignment posterior, soft one-to-one, bistochastic edge weighting | `O(n²n′²)` per iteration (wiki computation), 500 iterations | Nodes chosen by hand or NLP heuristics; relation vocabulary is a supervised 135-relation taxonomy; everything is forced to map |
| **visiPAM** (Webb et al. 2023, [[wiki/entities/visipam.md]]) | Attributed graph from **pixels or point clouds**: frozen iBOT / DGCNN part embeddings as nodes, hand-defined centroid-relative spatial relations as edges | PAM unchanged (`α` re-parameterised as a convex mix) | PAM's | Part locations given (2D) or `K = 8` clusters (3D); left/right part confusions; no abstention. Zero-shot 63.2% vs 46.6% for a network trained on 37,330 part-matching problems |

**Footnote on SME's price** (Gentner & Forbus 1991, [[wiki/entities/macfac.md]]): the survey's `O(n²)`–`O(n!)` conflates two steps that SME's authors separate. Match-hypothesis *generation* is `O(n²)` in the number of items in base or target; merging them into a global interpretation uses the **greedy merge** algorithm of Forbus & Oblinger 1990, quoted as roughly `O(n² log n²)` (the exponents are conversion-damaged in the source, but the stated form is logarithmic, not combinatorial). SME is therefore polynomial in practice, and the reason it is not run per memory item is the constant and the pool size, not an exponential — which is what makes a *filter* the right remedy rather than a better search. **The primary source ([[wiki/entities/sme.md]]) localises the factorial exactly**: it belongs to merge steps 2–3, step 3 is an already-optional maximality flag, and stopping after merge 1 yields the complete set of initial interpretations in `O(N²)` — so the 1990 greedy merge is a second concession, not the first. It also names the trigger: the factorial case requires a *flat* description language with heavy predicate repetition (one PHINEAS problem went 53 min → 34 s on the same content, re-described more systematically), so the complexity column above is a property of the representation rather than of the algorithm.

**What SME is allowed to call a match — tiered identicality** (Forbus, Gentner & Law 1995, [[wiki/entities/macfac.md]]). The survey rows above treat "semantic similarity" as a scalar each model sets differently; structure-mapping's position is that it is not a scalar at all, but a rule that differs by element type:

| Element type | Rule | Consequence |
|---|---|---|
| **Relations** — multi-argument predicates, plus every logical connective regardless of arity | identical, or **re-represented** until identical: decomposition into a canonical language (`bestow`/`bequeath` → `give`), or *minimal ascension* to a close common superordinate (Falkenhainer 1987) | the default is the cheapest possible test; weaker criteria are invoked only when the surrounding structure makes the match worth paying for |
| **Functions** — `HEIGHT(x)`, `PRESSURE(x)`: maps from entities to values on a dimension | may match **non-identically** when embedded in matching relational structure | this is what buys cross-dimensional mappings (`HEIGHT` ↔ `DARKNESS`; "Sally is sharper than Bill") |
| **Entities** | any pair may correspond, but only when relational structure proposes it | keeps object matching top-down rather than bottom-up over all pairs |

`HEAVIER[camel,cow]` vs `TALLER[giraffe,donkey]` fails as a relation match and succeeds once both are rewritten `GREATER[DIM(x), DIM(y)]` — **non-identity is not forbidden, it is relocated to the level where it is licensed**. Two consequences for this page:

- **Pure graph isomorphism is explicitly denied the status of analogy.** "Fred loves New York" / "General Motors sells cars" are isomorphic and not analogous; the ACME item that matches `smart/tall` to `hungry/friendly` is classified as a logic puzzle. Any matcher in the table above that scores topology alone will therefore accept comparisons humans reject — a failure mode orthogonal to the complexity column, and one the APNN route inherits, since its terminal codes are random and its similarity is all-or-none.
- **The remedy is a representation-language commitment, not a similarity table.** ACME/ARCS grade every predicate pair by a stored table or by WordNet links; the counter-argument is that WordNet is a lexicon rather than a language of thought, and that relations between *words* (synonym, antonym) are the wrong currency for operations over internal representations. Measured consequence in retrieval: stripping ARCS's WordNet similarity network — leaving identical-predicate matching only — removes most of its false positives ([[wiki/entities/macfac.md]]).

**Systematicity is scored by local message-passing, not by a global objective** (same source). Each match hypothesis gets an initial score, then scores **trickle down** the argument links, `W(MH₂) ← max{W(MH₂) + δ·W(MH₁), 1.0}` where `MH₂` matches an argument of a statement `MH₁` matches; an interpretation's structural evaluation is the sum over its correspondences. The alternative — weighting a match directly by its order — was tested and fits human soundness ratings *worse*, and is rejected as requiring a "bird's-eye view" of both structures that no local process has. This matters for any neural implementation: the systematicity preference of [[wiki/concepts/compositionality.md]] is expressible as a cascade along existing argument edges, with one free parameter.

The point of the table: every mature mapping model computes correspondence by **search or relaxation over a match hypothesis space**, and pays `n⁴`–`n!` for it. The claim under test is that a correspondence can be read off a *similarity ranking* instead, if the codes are built right — the mapping analogue of [[wiki/empirical-tensions.md]] T173.

---

### The representation: sparse binary code-vectors with a non-invertible binder

Each item `x` (object, attribute, relation) is a code-vector `X ∈ {0,1}^N` with `M = |X|` bits set, `M/N ≪ 1` — the regime of [[wiki/concepts/sparse-distributed-representations.md]]. Similarity is normalised overlap:

```
sim(X, Y) = |X ∧ Y| / |X|
```

**Binding = Context-Dependent Thinning (CDT)** (Rachkovskij & Kussul 2001). To bind `X₁ … X_S`:

```
Z    = ⋁_i X_i                              (superpose by OR)
⟨Z⟩  = Z ∧ ( ⋁_{k=1..K} Π_k(Z) )            (thin by K fixed random permutations)
```

Each `Π_k` is a fixed random permutation. `⟨Z⟩` keeps a subset of each `X_i`'s bits chosen *as a function of all of them*, which is what makes it a binding: the surviving bits of `X₁` record which other vectors it was bound with. Density is controlled by `K` (the experiments use thinning factor `|⟨Z⟩|/|Z| = 0.2`). Width never changes, so nesting is free — the same closure property circular convolution has.

A relation is role-filler structured, `R(A,B) ↦ ⟨R_a, A⟩ ∨ ⟨R_o, B⟩`, and an **episode is just the OR of its top-level relations**. Terminal code-vectors (roles, names, constants) are random and re-used identically at every occurrence.

**Three differences from HRR that matter:**

| | HRR (Plate) | APNN code-vectors (this source) |
|---|---|---|
| Vector | dense real, `N(0, 1/n)` | sparse binary, `M/N` ≈ 1–2% |
| Bind | circular convolution `⊛` | CDT: OR then permute-and-AND |
| Unbind | approximate inverse `†` (a permutation) | **none — CDT is lossy and non-invertible** |
| Similarity of a bound pair to its parts | ≈ 0 (randomizing) | **> 0 — `⟨Z⟩ ⊂ Z`, so a binding stays similar to its components** |

The last row is the design decision the whole method rests on: because thinning *preserves a subset of the constituent bits*, similarity of composite structures is directly readable without unbinding, and hierarchical similarity propagates upward through nesting for free. The price is that nothing can be decoded ([[wiki/empirical-tensions.md]] T187).

---

### Re-representation: mapping needs a code the retrieval code cannot supply

Mapping by direct similarity of the plain role-filler codes **fails**, and the source is explicit about why: an element's code contains only the codes of its *sub*-elements, whereas its correspondent is determined mostly by the relational system it sits *inside*. So the element code is rebuilt with an upward-looking half:

```
C*_x = C_x^lower ∨ C_x^higher ,     C_x^higher = ⋁_r C_r
```

where `r` ranges over the roles `x` fills in higher-level relations, recursively up to the top. `C_r` is the role code-vector itself, or the role bound with `C_x^lower`.

```
SUN* = SUN ∨ TEMPERATURE ∨ MASS ∨ ATTRACT₁ ∨ REVOLVE₁ ∨ GREATER₁
            ∨ GRAVITY₁ ∨ CAUSE₁ ∨ CAUSE₂ ∨ AND
```

Two properties follow. The code is now **episode-dependent** — the same object gets a different vector in a different relational context, which is exactly context-sensitivity, obtained by superposition rather than by a network. And the two halves are separable: `lower` carries semantics (and could be replaced by grounded rather than random terminals), `upper` carries structure. Memory stores the `lower` codes for retrieval; the `upper` half is what mapping adds.

**Mapping algorithm.**

1. For each top-level relation `t` of the target, `b′(t) = argmax_{b∈B} sim(C*_t, C*_b)`.
2. Descend under each mapped pair (parallel connectivity): score all child pairs `(t_i, b_j)` by `sim(C*, C*)`, discard everything below the random-overlap threshold, emit triples `(t, b, sim)`.
3. `b′(t) = argmax_b Σ sim(t, b)` — summing over the triples an element accumulates from the several top-level relations it participates in. One-to-one, if wanted, by greedy elimination in similarity order.

**Inference.** Copy-with-substitution-and-generation: unmapped base elements are transferred with their arguments replaced by the arguments' target correspondents, generating new entities where the target has none. Each transferred hypothesis `h` is then accepted iff

```
sim(C_h, C_target-episode)  >  sim(C_h, C_s)  for every target sub-element s under its mapping
```

i.e. **a candidate inference is accepted when it fits the whole target better than any of its parts** — a cheap, generator-independent acceptance test in the sense of [[wiki/concepts/external-verification.md]], using only the *lower* codes. Checked top-down, highest-level hypotheses first.

---

### Results

Same probe as the HRR experiments (*Spot bit Jane, causing Jane to flee from Spot*), same taxonomy under different names:

| This source | Wiki / Plate label | Episode |
|---|---|---|
| LS | LS | Fido bit John causing John to flee from Fido |
| SF (Surface Features) | SS | John fled from Fido causing Fido to bite John |
| CM (Cross-Mapped) | AN^cm | Fred bit Rover causing Rover to flee from Fred |
| AN | AN | Mort bit Felix causing Felix to flee from Mort |
| FOR (First-Order Relations) | FA | Mort fled from Felix causing Felix to bite Mort |

`N = 10⁵`, `M(object) = M(attribute) = 1000`, `M(role) = 2000` (roles given more bits to weight relations up), thinning 0.2 — parameters inherited from the *retrieval* experiments, not re-tuned for mapping.

| Code used | Correct mappings |
|---|---|
| Plain role-filler (`lower` only) | LS only; AN correct on relations but not entities; **SF, CM, FOR fail** |
| Re-representation (`lower ∨ upper`) | **all five**, with the similarity matrix's main diagonal strictly largest (e.g. Probe↔FOR: 0.81 on-diagonal vs 0.45 off for the entity pair, 0.47 vs 0.30 for the relations) |

The FOR case is the diagnostic one: the correct correspondence there is *not* obvious to a reader, and is forced by shared roles in the higher-order `cause` — which is precisely the information the `upper` half injects.

**Complex analogies** (the standard test set): Water-Flow ↔ Heat-Flow, Solar-System ↔ Atom, Old-School ↔ New-School.

- Water/Heat: correct one-to-one mappings; the target-irrelevant base elements (`clean(beaker)`, `liquid(water)`, `flat-top(water)`, the diameter comparison) score **below random overlap and simply do not map** — no explicit "ignore this" mechanism needed. The unmapped `cause(...)` passes the acceptance test and is inferred.
- Solar System/Atom: hypotheses generated and validated at several levels; three mapping *groups* emerge, of which the third (temperature-difference ↔ mass-difference) is below random overlap in combined weight and is discarded.
- Schools: all four `cause()` relations present in the base and absent in the target are transferred and accepted.

**Dimension.** Averaged over 100 random terminal-vector draws, mapping accuracy and inference recall/precision/F1 are both reliable at `N ≈ 1000–10 000` at fixed `p = M/N` — three orders of magnitude below the `10⁵` used in the main experiments, and the same band [[wiki/concepts/vector-symbolic-binding.md]] reports for HRRs.

---

### Three constraints, jointly satisfied — and one of them is not about structure

Multiconstraint theory (Holyoak & Thagard 1989): a mapping is chosen by soft constraint satisfaction over

| Constraint | Content | Where it comes from |
|---|---|---|
| **Structural** | Parallel connectivity + one-to-one + systematicity | Gentner 1983; already on this page |
| **Semantic** | Prefer mappings that place *similar* elements in correspondence | Direct similarity predicts similar causal properties, so it is evidence, not noise. Measured on natural images: dropping the object term costs 5.8–16.4 points of part-mapping accuracy, and human item-level fit falls from `r = 0.70` to 0.60 ([[wiki/entities/visipam.md]]) |
| **Pragmatic centrality** | Prefer elements that are *relevant to the reasoner's current goal* | Holyoak 1985 — and it is decisive exactly when the analogy is ambiguous |

The Gulf-War/WWII probe is the cleanest demonstration that the constraints leave real residual ambiguity: undergraduates who mapped Saddam Hussein→Hitler split into **two internally coherent, mutually incompatible** solutions (US→US with Bush→Roosevelt, or US→Britain with Bush→Churchill). A **bistable** mapping — the analogy analogue of a Necker cube, and something no `argmax` mapper can produce.

**Cross-mapping** is the hard case: when one element maps one way by role and another way by direct similarity, performance drops *below* that of analogies with less semantic overlap. Perceptually rich stimuli lower relational responding; anything that raises attention to relations (mapping three objects at once, relational language) raises it.

### Comparison manufactures the differences

Markman & Gentner's three-way split — **commonalities**, **alignable differences** (differences between *mapped* elements), **non-alignable differences** (differences involving unmapped elements) — comes with a counter-intuitive result: people list a difference faster for *hotel–motel* than for *kitten–magazine*. Alignable differences are more salient, more memorable, weigh more in similarity judgments and more in choice.

**(brainstorm) This is a free contrastive signal every wiki architecture throws away.** A mapping does not only output correspondences; it partitions the two structures into shared / aligned-but-different / unaligned. The middle class is exactly the set of *minimal contrasts* — same role, different filler — which is the supervision signal a contrastive learner has to construct by sampling ([[wiki/concepts/divergence-objectives.md]] samples negatives blind; G66 asks for a sampler that draws pairs with respect to the quantity being learned). An alignment-derived negative is guaranteed to differ in one structural place. Nobody in the wiki generates negatives this way.

### Two routes, and only one of them costs working memory

| | System 2: deliberate mapping | System 1: relational priming |
|---|---|---|
| Mechanism | Retrieve → align → CWSG | Activation of one or more relational concepts |
| Evidence | Everything above | BIRD–NEST primes BEAR–CAVE at 400 ms SOA (Spellman, Holyoak & Morrison 2001); Schunn & Dunbar 1996: subjects exposed to enzyme *inhibition* solve a molecular-genetics problem by inhibition a day later **with no awareness of the earlier problem**; Day & Goldstone 2011: strategy transfer uncorrelated with recognising the analogy |
| Cost | Heavy — working memory, prefrontal cortex | Cheap, automatic |
| Systematicity | Full correspondence | **None** — "piecemeal transfer based on activation of one or more key relational concepts" |
| Fragility | Fails under load, anxiety, frontal damage | Needed explicit instructions to attend to relations at short SOA; robust when the prime was processed deeply |

**Traditional connectionist systems, lacking variable binding, model the second route and not the first** — Holyoak's explicit concession, and a useful one: it says the wiki's distributed-similarity machinery is not failing at analogy, it is succeeding at a *different, real* analogy-adjacent mechanism, and the two are separately measurable in humans.

Bassok's **semantic alignment** is the same route made content-specific: two same-category sets (cats, dogs) align with the *addends* of addition and two functionally related sets (birds, cages) do not, and this automatically modulates activation of arithmetic facts — *without helping performance*. Structure selection driven by object type, running below the level of deliberate reasoning.

### The capacity variable is *relational complexity*, and it is prefrontal

Relational complexity = the number of relational roles that must be **integrated** for one inference (Halford). It, not item count, is the load variable.

| Manipulation | Effect | Source |
|---|---|---|
| Dual task (random digit generation) during mapping | Relational responses ↓, similarity-based responses ↑ | Waltz et al. 2000 |
| Induced anxiety (timed arithmetic beforehand) | Same shift | Tohill & Holyoak 2000 |
| Frontal-lobe damage | Marked deficit on **two-relation** Raven's-type problems; **normal** on zero- or one-relation problems | Waltz et al. 1999 |
| Anterior temporal damage | Uniform decline across all analogy conditions — loss of the *conceptual content* needed to encode the relations | Morrison et al. 2004 |
| Frontal damage + semantically related distractor (negative semantic facilitation) | **Selective** impairment relative to neutral/positive | Morrison et al. 2004; Krawczyk et al. 2008 |

**The same load gradient in a system with no prefrontal integrator** (Webb, Holyoak & Lu 2023, [[wiki/entities/digit-matrices.md]]). On a text-only Raven isomorph, GPT-3 and 40 undergraduates show the same three effects. With total rule count held fixed, each extra **unique** rule lowers the odds of solving (GPT-3 OR 0.25, humans 0.61). A progression rule (a relation) is harder than constant or distribution-of-3 rules (features of single entities): OR 0.07 vs 0.41. Spatially permuted correspondences are harder than aligned ones: OR 0.06 vs 0.52. Every effect is **steeper** in the model. `(brainstorm)` A model with no working-memory span of a few items still has difficulty set by relational complexity, so the gradient can come from the size of the rule-hypothesis space rather than from a capacity limit. The behavioural signature is therefore not evidence for a dedicated integrator on its own. The lesion rows above and the imaging dissociations below are what carry that claim.

And a **functional dissociation inside prefrontal cortex** (Cho et al. 2010; Christoff et al. 2001; Kroger et al. 2002; Bunge et al. 2005; Green et al. 2006, 2010):

| Demand | Region |
|---|---|
| Integrating **multiple relations** | **Frontopolar / rostrolateral** prefrontal cortex — still selectively active after controlling for solution time, and rising with the *semantic distance* between the A:B and C:D pairs |
| Controlling **interference** from goal-irrelevant relations | Inferior frontal gyrus |
| Storing the relations themselves | Anterior temporal cortex |
| Spatial relations | Parietal cortex |
| Episodic access to the source | Hippocampus |

**The table above is upgraded from single studies to a 27-experiment meta-analysis, and the upgrade adds one structural claim** (Hobeika et al. 2016, 506 subjects, 351 foci, activation-likelihood estimation; via [[wiki/entities/lateral-frontoparietal-network.md]]). The frontopolar integrator survives as a coordinate — left BA 10 at the rostral end of the inferior frontal sulcus, MNI −48/44/−8, family-wise-error corrected, and the *only* cluster shared by semantic and visuospatial analogy maps. The right homologue is significant in neither. The structural claim: **the integrator is domain-general and the content stores flank it on a dorsoventral axis** — semantic analogies additionally recruit BA 47 ventral and posterior to it, visuospatial analogies additionally recruit anterior middle frontal gyrus dorsal to it plus superior/inferior parietal cortex and fusiform. One comparison site; per-domain afferents. So the row "spatial relations → parietal cortex" above is not a separate mechanism for spatial analogy but the visuospatial *feed* into the same mapper, and a machine analogy system should be a single relational head over per-modality encoders rather than one mapper per content type.

**The within-subject primary for that axis says the last clause is not yet earned** (`T338`; Wendelken, Chung & Bunge 2012, `n = 23`, semantic and visuospatial relational matching in the same subjects; via [[wiki/entities/lateral-frontoparietal-network.md]]). Three results tighten the domain-general claim and one loosens it. Tightening: the whole-brain interaction for semantic-specific integration returns **no voxels anywhere** at power where the main effect is robust; left rostrolateral cortex is the only one of five regions with a main effect of integration demand; and unlike its ventrolateral and dorsolateral inputs it shows **no** left-right verbal/non-verbal split. Loosening: *inside* left rostrolateral cortex the visuospatial integration peak sits dorsal to the semantic one in almost every subject (`F₁,₂₁ = 9.1`, `P = 0.007`), and the offset is absent for first-order processing of the same stimuli — so it is a property of the integration operation. The authors read this as cells that are domain-general in principle but domain-sensitive by the **provenance of their inputs**, which is a mixture of experts with a wired gate rather than one shared head. The two readings diverge exactly where a builder cares: whether a new content domain inherits the mapper for free once its encoder is trained. The discriminating test — halve the head and score each domain separately — has never been run on either tissue or model.

**And the frontopolar row of that table is now the one entry with a necessity result behind it** (Urbanski et al. 2016, 27 focal frontal-lesion patients, voxel-based lesion-symptom mapping; via [[wiki/entities/lateral-frontoparietal-network.md]]). A **0.33 cc** cluster in left BA 10/47 (MNI −31/51/−3) predicts an analogy deficit; the same patients are normal on a perceptual-match control built from the same stimuli and format, and the whole-brain map for that control is empty. Three things the lesion data add that no activation result can. **(i)** The deficit is graded by *afferent count*: severing the left occipital (inferior fronto-occipital), temporal (uncinate), thalamic (anterior thalamic radiation) or fronto-marginal feeds each impairs analogy, and the number of severed tracts **that terminate in the cluster** predicts accuracy (`rs = −0.553`) while the number that do not predicts nothing — the integrator is a fan-in point, and its afferent diversity is the resource. **(ii)** The impairment does not respect the Find/Apply distinction: patients fail equally when the relational schema is stated for them in words, so what is lost is **relational matching/integration**, not schema induction and not remote (cross-dimensional) mapping — the two stages Stage 3 of this page and [[wiki/entities/lisa.md]] both treat as downstream. **(iii)** The deficit is orthogonal to the standard executive battery (Frontal Assessment Battery, Stroop interference, fluency, Mini-Mental State), which removes the inhibition-failure account of frontal analogy deficits and makes the suppressor and the integrator separately damageable in the tissue as well as by manipulation.

**And the same meta-analysis says the psychometric proxy is not this task** (`T335`). Holding domain constant at visuospatial, four-term analogies engage the left rostrolateral cluster and matrix problems do not; matrix problems instead engage the dorsal attention and fronto-parietal control networks bilaterally. The frontal-patient row in the table above — deficits on *two-relation Raven's-type problems* — is therefore evidence about a format the integrator is least engaged by, and the confound that could dissolve the whole dissociation (evaluate-vs-complete response mode, collinear with format across the 27 studies) has been examined only in verbal material, where it reproduces the rostrolateral half and predicts the wrong sign for the control-network half (Wendelken et al. 2008b; `T335`). **Within the matrix format the integrator does appear, at a different site** (Christoff et al. 2001, primary, `n = 10`, via [[wiki/entities/lateral-frontoparietal-network.md]]). On the same 0/1/2-relation Raven-style items as the patient row, healthy subjects show no prefrontal effect for 1 vs 0 relations and a left rostrolateral effect for 2 vs 1. That effect survives modelling each trial's duration, and it is the only prefrontal effect that survives RT- and accuracy-matching. The peak is dorsal (middle frontal gyrus, Talairach −34/50/9) to the analogy cluster. So the patient row is evidence about a dorsal integrator site that matrix width engages, not about a format with no integrator.

**And the load variable is separable from difficulty, by two designs that reverse it** (Wendelken et al. 2008a, 2008b, via [[wiki/entities/lateral-frontoparietal-network.md]]). Holding `4 items + 3 relations` engages rostrolateral prefrontal cortex more than holding `7 items`, and rostrolateral cortex does not distinguish `7` from `4` at all — while dorsolateral cortex scales with the item load. And in a 2 × 2 of relation cue (named term vs exemplar pair) × task (compare two relations vs complete one), rostrolateral cortex follows the task factor (compare > complete) and ignores the cue factor, which is the only one that moves response time; compare and complete are matched in time and accuracy (Wendelken et al. 2008b, primary — the earlier "easy comparison vs hard completion" wording here was second-hand and wrong about difficulty). So relational complexity is not a re-description of effort: one design reverses the two, the other puts them on orthogonal factors, in the same subjects. Two further results from that design: the comparison effect does not interact with how the relation was cued, so the comparator reads a cue-invariant relation code; and applying a relation to complete A : B :: C : ? does not raise rostrolateral cortex above baseline — `(brainstorm)` completion-format machine analogy tests may not exercise the comparator at all. Exported as `I36` on [[wiki/concepts/certification-instruments.md]]. The same source adds the parietal term this table omits — inferior parietal cortex represents the *first-order* relation, scales with the number of relations, and prefers specific relations over bare association (Wendelken & Bunge 2010).

**The suppressor has a mechanism claim attached, and its timing is awkward** (Knowlton, Hummel & Holyoak 2012). Cho et al. 2010's right inferior frontal gyrus signal *scales with the amount of interfering information*, and scalp EEG puts the right-prefrontal modulation at **late** stages of processing, with its magnitude interacting with the individual's working-memory capacity (Sweis et al. 2012). The model this is offered in support of ([[wiki/entities/lisa.md]]) needs the filter to act *before* admission — propositions tagged low in goal-relevance are supposed never to enter the phase set, which is what buys the signal-to-noise gain. A late, capacity-dependent modulation looks instead like **eviction of something already loaded**, which is a different operation with a different cost: pre-admission filtering is free at the bottleneck, eviction spends a slot first. Nothing in the analogy literature separates the two, and the discriminating measure is cheap — an early filter predicts no interference cost at all in reaction time once capacity is controlled, an evictor predicts a cost that grows with phase-set occupancy.

**And the necessity result does not replicate in the largest series available, on the same side of the brain** (`T336`; Mole et al. 2025, 247 unilateral focal patients, graph lesion-deficit mapping; via [[wiki/entities/lateral-frontoparietal-network.md]]). On an analogy task explicitly built from Urbanski's, **right** frontal patients are worse than left (63.19% vs 73.19%), and the inferred network is right middle and inferior frontal gyri centred on *caudal* middle frontal gyrus — the opposite hemisphere and posterior to the frontal pole. Three implications for this section's table. **(i)** The frontopolar row's necessity claim is contested rather than settled; the two studies differ in method (mass-univariate mapping at `n = 27` vs stochastic block modelling at `n = 247`) and in score (difference index vs raw accuracy) and have never been run through one pipeline. **(ii)** The "spatial relations → parietal cortex" row loses its necessity: 74 posterior patients, 32 of them left, are unimpaired, and posterior cortex contributes minimally to the inferred network — so the visuospatial feed is either reconstructible elsewhere or not loaded by a two-set comparison. **(iii)** The laterality is not uniform across items even inside the disagreeing study: an *odd-one-out* rule is right-lateralised and a *progression* rule is not. The authors' reading of the common factor is not relational integration at all but **holding several novel, mutually irreducible representations active in parallel** — a capacity claim about occupancy rather than a claim about a convergence point, and the first rival on this page to the integrator account that is stated at the same grade of evidence.

**And the table's prefrontal relational-complexity row loses its transitive-inference support, while the parietal row regains some** (`T412`; Waechter et al. 2013, via [[wiki/entities/lateral-frontoparietal-network.md]]). Waltz et al. 1999's frontal-variant dementia patients failed only the *scrambled* transitive-inference items, which need two relations held at once. With focal, mostly-BA 10 lesions (`n = 5`) and similar stimuli, there is no group effect and no group × difficulty interaction. Focal BA 7/40 lesions (`n = 7`) take the same verbal task to chance, with working memory matched. Two caveats. (i) Controls are only marginally above chance on the scrambled items (wiki-computed `p = .07`), so the null interaction is a floor result. (ii) The positive result contradicts point (ii) above, Mole's posterior null on a verbal syllogism task. Grain differs: lobar ≥70% assignment at `n = 74` vs Brodmann-weighted focal groups at `n = 7`.

**Raising relational complexity inside one analogy format does not select the frontopolar row** (Hammer et al. 2019, `n = 229`, via [[wiki/entities/lateral-frontoparietal-network.md]]). In a visuospatial four-term evaluation task, the number of cued feature relations was raised from 1 to 3 on identical displays. Accuracy falls (`η² = 0.40`), and a sparse whole-brain classifier separates the two levels at 79.5%. Its 18 parcels include left SPL and left IFG BA 44 (both also predict 3-feature accuracy), dorsomedial BA 8 and visual cortex, and **no rostrolateral parcel**. Two readings, which the data do not separate: both levels are already second-order, and the frontopolar row tracks the *order* of relations rather than their count, or the parcel was dropped by the L1 sparsity. Either way, a count manipulation in the largest sample on this page does not reproduce the table's "integrating multiple relations → frontopolar" row. The count's measured correlates are the parietal-spatial and inferior-frontal rows.

**And most of this table's frontopolar evidence comes from a format with no mapping in it** (Holyoak & Monti 2021, footnote 1; via [[wiki/entities/lateral-frontoparietal-network.md]]). An `A:B::C:D` item fixes `A→C`, `B→D`; its validity depends only on whether `R(A,B)` resembles `R(C,D)`. The authors call that **relational comparison**. Two positions follow, no registry row: Parsons & Davies 2022 assign correspondence-finding to RLPFC from these contrasts; Holyoak & Monti say the contrasts never ask for it. The page's Stage 2 machinery (one-to-one, structural consistency, CWSG over a found correspondence) has no neural evidence under the second reading. `(brainstorm)` Score a mapper on items where correspondences must be found (stories, cross-mapped scenes), or it is being scored as a comparator. Two further second-hand results from the same review: **(i)** RLPFC is engaged by *distant* completion (Green et al. 2012) but not by *close* completion (Wendelken et al. 2008b), which the authors attribute to the relational-priming route of **Two routes** above solving close items without comparison; **(ii)** cathodal tDCS to right DLPFC abolishes retrieval-induced forgetting in later analogy generation and leaves analogy performance unchanged (Valle et al. 2020), so the suppressor tier is causally separable from the comparison.

**The architectural reading.** Analogy is not one module. It is a *store of relational content* (temporal), a *store of episodes* (hippocampal), an *integrator* whose capacity is the number of simultaneously bound roles (frontopolar), and a *suppressor* of the perceptually obvious wrong answer (inferior frontal) — and the two prefrontal functions are separable by manipulation. [[wiki/entities/lisa.md]] is the model built to have exactly this shape.

---

## Stage 3 — Transfer

CWSG's stated failure mode, in Holyoak's words: without additional constraints, **any** unmapped source proposition generates a target inference, and since the source is essentially never isomorphic to a subset of the target, this produces rampant error. The constraint that works is *causal*:

- **Lassaline 1996.** Source and target animals both have an **acute sense of smell**; only the source is said to have a **weak immune system**, and the inference is that the target has one too. *Corrected via Hummel & Holyoak 2003* (`raw/hummel-2003-symbolic-connectionist-theory-relational-inference.md`): the wiki's earlier wording had the shared and inferred properties swapped. The inference is rated more probable when (i) source and target share more other attributes, (ii) a higher-order relation links the two source properties ("develops before") rather than "and", and (iii) the link is explicitly **causal**. LISA reproduces the ordering over 50 runs per condition with two mechanisms and no inference filter: causal/important propositions fire earlier and more often, and inference is licensed only once ≥ 70% of the importance-weighted target is mapped. Both inferences: 35/50 strong, 15/50 medium; no inference at all: 4, 11, 36 ([[wiki/entities/lisa.md]]).
- **Lee & Holyoak 2008.** If the source shows the effect **despite** a preventive cause, people judge the effect **more** likely in a target that lacks the preventer — *even though removing the preventer lowers overall source–target similarity*. Inference strength and analog similarity dissociate, with the sign reversed.
- **Holyoak, Lee & Lu 2010** formalise this: extend a Bayesian causal-strength model so that the source's causal network **plus** the mapping is the input to CWSG, and the output is an elaborated causal model of the target which is then queried for arbitrary inferences.

**This is the single hardest constraint this page carries on the wiki's own acceptance test.** The Slipchenko test — accept a hypothesis iff `sim(C_h, whole target) > sim(C_h, any mapped part)` — is a *coherence-with-the-target* criterion computed from the same similarity that produced the mapping. Lee & Holyoak's result is a case where the correct inference is the one that similarity argues *against*. See [[wiki/empirical-tensions.md]] T192.

The pipeline Holyoak recommends is worth stating as an architecture, because it is not the one the wiki has: **learn the source's causal structure → map → CWSG to augment the target's causal model → query the resulting model**, plus a post-analogical **adaptation** step for goal-relevant target features the source cannot predict. The transferred object is a *model*, not a set of propositions, and it is what makes an open-ended range of later inferences answerable.

**Mapping succeeds, transfer fails, when the target domain has no model** (Webb, Holyoak & Lu 2023, [[wiki/entities/digit-matrices.md]]; qualitative). Given the genie story whose solution is *pull the new bottle over with a magic staff*, GPT-3 maps old bottle↔full bowl, new bottle↔empty bowl, jewels↔gumballs, and staff↔"rope and walking cane". It then proposes a mechanically incoherent tube-and-string plan, not *pull the far bowl closer with the cane*, which children derive. The authors put the failure in physical reasoning, not in mapping. On this section's pipeline that is the expected failure: the correspondence is computed, but there is no target causal model for CWSG to elaborate.

---

## Where the capacity comes from, developmentally

Young children map by object similarity when similarity and structure conflict; reliance on relational structure grows with age (Gentner & Rattermann's **relational shift**). Two explanations, both with evidence:

- **Knowledge accretion** (Goswami): the capacity is present in infancy (some analogical ability at 1 year); what grows is knowledge of the relevant relations. Expertise predicts analogical skill even in adults.
- **Executive maturation** (Richland, Morrison & Holyoak 2006): preschoolers give fewer relational responses when *either* a similar distractor is present *or* two relations must be integrated — the two manipulations that load the maturing prefrontal cortex. By 13–14 years, relational responding is reliable even with both. Children with autism matched on executive function show comparable trends.

- **Offload** (Wendelken et al. 2011, [[wiki/entities/lateral-frontoparietal-network.md]]): neither. Across ages 6–18 the integrator's activation on second-order trials is **flat**; what falls is its activation on *first-order* trials, and structural equation modelling attributes part of that fall to cortical thinning in inferior parietal cortex. The 7–10 group engages the same regions as adults but engages them equally for first- and second-order problems. Nothing about the second-order machinery changes; the first-order store gets good enough to stop calling it.

- **Preference weighting** (Lu, Ichien & Holyoak 2022, [[wiki/entities/pam.md]]): neither knowledge nor capacity is varied. Relation knowledge and the mapping algorithm are held fixed, and only the scalar weight of object similarity against relation similarity changes (`α = 2` for ages 4–6, `α = 1` for 8–10). That reproduces Gentner & Toupin's systematicity × compatibility pattern and the larger systematicity benefit at the older age. The authors link it to accounts of learned, possibly culture-dependent, preference for relations (Richland et al. 2010; Kuwabara & Smith 2012; Carstensen et al. 2019).

See [[wiki/empirical-tensions.md]] T193. For a builder the distinction is the difference between scaling the relation vocabulary and scaling the binding budget, and the second is a *capacity* parameter no wiki architecture currently exposes. The third option (offload) changes the prescription again: raise effective relational capacity by making the first-order representation self-sufficient rather than by widening the binder, since an integrator whose *call rate* is ungated looks capacity-limited whether or not it is `(brainstorm)`. The fourth (preference weighting) needs no change of store or binder: the shift is one scalar, and nothing in PAM says what sets it `(brainstorm)`.

---

## Limits, stated or visible

- **Every analog is hand-authored.** Predicate-calculus episodes, hand-chosen roles, hand-chosen decomposition. The source spends several pages calling this the field's real bottleneck ("one of the Holy Grails of AI") and does nothing about it.
- **Terminal codes are random**, so semantic similarity is all-or-none — the very brittleness the paper criticises symbolic models for. The stated fix (grounded or corpus-derived terminals) is not run.
- **The `upper` half is order-blind.** It is a *set* of higher-level roles, so two episodes containing identical relations arranged differently can be given identical structural context. The source acknowledges this and proposes binding roles to each other instead — untested.
- **No competition, no dynamics, no alternatives.** `argmax` commits; there is no mechanism for the same element to map several ways, and no relaxation between competing correspondences (both listed as future work). SME enumerates the alternatives instead and defends doing so — including as the right handling of many-to-one cases — while conceding it is the step that costs ([[wiki/empirical-tensions.md]] T306).
- **One-to-one is enforced by greedy elimination**, not by the representation, so it inherits every ordering pathology of greedy matching.
- **The similarity threshold is a tuned constant.** Parameters (`M(role) = 2·M(object)`, thinning 0.2) were selected on the retrieval task; the mapping results at `N = 10⁵` are then reported without re-tuning, but the "three mapping groups" case shows the accept/reject boundary doing real work.
- **No certificate**, same as every approximate matcher in the wiki (G37, G17): a wrong correspondence is indistinguishable from a right one at the score level.
- **Nothing scales past toy analogs.** The `O(n²)` claim is argued, not measured; the largest tested episode has ~15 elements, and the target application (mapping knowledge-base fragments) is proposed, not run.

---

---

### Two results that should worry anyone building this

**(a) An analogical inference is not tagged as an inference.** Blanchette & Dunbar 2002: after reading a target text (marijuana legalisation) and then a source (alcohol prohibition), with *no* instruction to map and *no* statement of correspondences, subjects later "recognised" never-presented CWSG inferences as having been in the target text **50%** of the time, against a **25%** base rate — at 15 minutes and at one week, familiar and unfamiliar materials. Replicated (Perrott, Gentner & Bodenhausen 2005), foreshadowed by Schustack & Anderson 1979.

So: transfer runs spontaneously on mere juxtaposition, its products are written into the target representation, and **provenance is lost**. That is a confabulation mechanism with a measured rate, and it is the same failure a retrieval-augmented generator exhibits when a retrieved passage's content resurfaces as asserted fact. Gap **G71**. The human theory of the loss is source monitoring ([[wiki/concepts/source-monitoring.md]]): no tag is stored, provenance is attributed from the record's qualities, and generated content passes as observed when it cost few operations, carries observation-like detail and is tested by recognition. All three hold in this design. The theory predicts a lower rate under a source-oriented test, as in the eyewitness case (Lindsay & Johnson 1989), and under effortful mapping (`T418`).

**(b) A pre-existing schema silently rewrites the mapping, and can take transfer to zero.** Bassok, Wu & Olseth 1995: formally isomorphic permutation problems, differing only in whether objects were assigned to people (OP) or people to objects (PO). People interpret "assign an object to a person" through an overlearned **get** schema in which the person is the recipient — regardless of which entity the stated relation puts in which role.

| Source | Target | Transfer accuracy |
|---|---|---|
| OP | OP | **89%** |
| OP | PO | **0%** |
| PO | PO | 53% |
| PO | OP | 33% |
| PP (people to people → symmetric `pair` schema) | PP | 50% (chance) |
| PP | OP | 67% |
| PP | PO | 31% |

The PO and PP rows come from Hummel & Holyoak 2003's account of the study. Isomorphic problems, one schema, a 89-point swing. **A mechanism reproduces the two extreme cells deterministically** ([[wiki/entities/lisa.md]], ≥ 20 runs each). The `get` schema's second and third `assign-to` roles share 4 of 5 semantic features, and its `object`/`recipient` fillers are semantically far apart, so filler *type* decides the mapping and role position barely matters. The schema first augments the target with `get(secretaries, computers)` whichever way the assignment was stated. Mapping the augmented target to the source then sends computers to `n`. The error is made upstream of mapping, by an inference that is stored untagged (`G71`). The relation *as stated* was overridden by a relation the reasoner already had. This is [[wiki/architectural-gaps.md]] G23 measured: an unconditional prior with no entry test, firing on object *types*, silently re-parsing the input — and the mapping machinery downstream is working perfectly on the wrong parse (G27).

## Why this matters to the rest of the wiki

**1. It converts G37's second stage from `n!` to `n²`.** The wiki's answer to "which stored structure applies" was a cheap *score*; the expensive part was always assumed to be the alignment that follows. Here the alignment is `n·n′` dot products over sparse binary vectors, using an index (`lower` codes) that retrieval already built. The two-stage MAC/FAC architecture survives, but stage 2 stops being the bottleneck that motivated it.

**2. It gives the wiki a candidate-inference *acceptance test* that needs no external checker.** `sim(hypothesis, whole episode) > sim(hypothesis, any part)` is computed from the same representation as everything else, and it is what stops copy-with-substitution from flooding the target with junk. This is the cheapest rejector in [[wiki/concepts/external-verification.md]]'s ladder and the only one that is *internal* to a distributed memory — and correspondingly the weakest: it tests coherence with the target, not truth.

**3. Structural context can be a bag of role labels.** Plate makes role co-occurrence a surface feature by blending each filler with the *typical fillers* of its other roles, recovered by unbinding. This source makes it a surface feature by superposing the *role vectors themselves* — no unbinding, no content, no inverse operator required. On the same taxonomy, both work ([[wiki/empirical-tensions.md]] T186).

**4. (brainstorm) The `lower`/`upper` split is a two-index scheme, and only one index needs storing.** `lower` is context-free, identical for every occurrence, and is what long-term memory holds; `upper` is episode-specific and is constructed at mapping time from the retrieved episode's structure. That is an explicit division of labour between a permanent store and a working representation — the source lists "which of the two is actually stored" as an open question, and it is the same question [[wiki/concepts/working-memory.md]] and [[wiki/concepts/complementary-learning-systems.md]] ask about every fast/slow pair in the wiki.

**5. (brainstorm) Sub-random similarity as a free relevance filter.** Nothing in the algorithm decides what to ignore; elements whose best score falls below the random-overlap baseline are dropped, and in the Water-Flow case that alone removed every distractor. A calibrated null distribution is available in closed form for sparse binary codes ([[wiki/concepts/sparse-distributed-representations.md]]), so "below chance overlap ⇒ not a correspondent" is a *computable* abstention criterion — which is more than any of the wiki's approximate matchers ([[wiki/entities/neuromatch.md]], G37 (i)) currently has.

---

---

## Open problems

| Stated limitation | Wiki row |
|---|---|
| "Knowledge representations typically must be hand-coded by the modeler … an indefinite number of free parameters to facilitate data-fitting" | G4, and this page's own Limits |
| Flexible **re-representation** is needed: `lift(John, hammer)` ≡ `cause(John, rise(hammer))`; people see analogies across such forms, models cannot | G4/G27 — the chunked-predicate case of choosing a discretisation |
| The stage decomposition (retrieve→map→infer→abstract) is "oversimplified"; real use is cyclic, interactive, open-ended, with the source's representation *developed during* reasoning, and multiple or imagined sources | G5 (no joint discover-and-navigate loop); `T330` now carries the stronger form of the same complaint, with the neural evidence |
| "Typically there is no firm boundary around the information that counts as an individual analog" | G37/G27 — the same undefined-membership problem [[wiki/concepts/schema-assimilation.md]] has for "the same schema" |
| No integration with problem solving: sequencing operators, subgoals, combining rules for non-isomorphic problems are "beyond the capabilities of current computational models of analogy" | G33 |
| Perceptual encoding difficulty drives transfer difficulty (Tower-of-Hanoi isomorphs) and no analogy model accounts for it | G27 |
| A full Bayesian computational-level account is "challenging, perhaps even intractable" because relation types are indefinitely diverse; needs role-based representations integrated with probabilistic inference | G26/G11 |

---

## Connections

- **[[wiki/concepts/nonspatial-maps.md]]** — the competing explanation for the same data: a code that generalises across domains and a mapping that transfers across domains predict the same signatures, and no experiment in that table separates them.

- **[[wiki/entities/pcfg-set.md]]** — substitutivity is the minimal mapping problem — two atoms with identical roles ought to be interchangeable — and on the measure that excludes competence as an explanation (consistency restricted to *incorrect* outputs) no seq2seq architecture exceeds 0.34.
- **[[wiki/concepts/vector-symbolic-binding.md]]** — the same problem one step earlier and in the dense/invertible regime: HRR contextualization makes structure a surface feature for *ranking*, this page makes it a surface feature for *correspondence*, and the two disagree about whether the binding operator needs an inverse (T186, T187).
- **[[wiki/concepts/sparse-distributed-representations.md]]** — supplies the substrate and the null model: CDT is a binding operator built entirely from OR, AND and permutation over sparse binary codes, and the random-overlap baseline that decides "this does not map" is that page's closed-form false-match rate.
- **[[wiki/concepts/subgraph-matching.md]]** — the rival cost model for the same alignment: an order embedding answers *containment* with a learned encoder, where this answers *correspondence* with a hand-built code and no training, and both replace exponential structure search with a coordinate comparison.
- **[[wiki/concepts/external-verification.md]]** — supplies the rejector the transfer step needs: candidate inferences are generated blindly by copy-with-substitution and filtered by an acceptance test (fits the whole target better than any part) whose criterion is independent of how the candidate was produced.
- **[[wiki/entities/macfac.md]]** — the stage before this one, and the bound on it: mapping only ever runs on what a structure-blind functor-count filter passed (measured at 1.5 items per probe from a 36-item pool), so an analogy the filter never surfaces is not a mapping failure at all.
- **[[wiki/entities/macfac.md]]** *(second link, 1995)* — also the source of two rules this page's mapping step runs on: **tiered identicality** (relations identical or re-represented, functions and entities free), which is what stops a matcher from calling any isomorphism an analogy; and **trickle-down** structural evaluation, which computes the systematicity preference by local cascade along argument edges rather than by a global order weighting.
- **[[wiki/concepts/latent-graph-discovery.md]]** — the operation that makes a retrieved graph usable: retrieval returns a similar structure, mapping returns the node correspondence, and without the second the first cannot transfer anything — while the whole scheme presupposes the graph, and discovers none of it.
- **[[wiki/concepts/schema-assimilation.md]]** — the mechanism a schema needs to bind a new instance to an existing frame: mapping is what fills the schema's slots from the current situation, and copy-with-substitution is what the schema then predicts.
- **[[wiki/concepts/compositionality.md]]** — the systematicity constraint made operational: correspondence is forced to respect argument structure (parallel connectivity), which is the requirement that makes a structure's meaning a function of its parts *and their arrangement* rather than of its parts alone.
- **[[wiki/concepts/working-memory.md]]** — where the `upper` half of a re-representation would live: an episode-specific, context-dependent recode of items whose permanent codes are context-free, which is the same fast/slow division working memory imposes on content.
- **[[wiki/concepts/retrieval-capacity.md]]** — the bound this method is exploiting rather than evading: correspondence is decided by `argmax` of a bilinear score, so what makes it work is the re-encoding (the `upper` half), not the comparator.
- **[[wiki/entities/tolman-eichenbaum-machine.md]]** — the same structure/content factorisation with the opposite arrow: TEM binds a content code into a *learned* structural address, where re-representation superposes structural role labels into the content code at use time, with no learning anywhere.
- **[[wiki/entities/lisa.md]]** — the model built to the shape the human data imply: role bindings carried by synchrony, so the capacity limit *is* the number of relations that can be integrated at once, correspondence grown Hebbian rather than searched, and inhibition of the featurally-similar distractor a required step rather than an afterthought.
- **[[wiki/concepts/causal-model-building.md]]** — what analogical transfer actually moves, on the human evidence: the source's causal network is mapped and used to elaborate the target's, which is why an inference can strengthen while overall similarity falls (Lee & Holyoak 2008) and why a similarity-based acceptance test is the wrong filter (T192).
- **[[wiki/concepts/cognitive-control.md]]** — the two prefrontal contributions the mapping process needs, dissociated by manipulation: frontopolar cortex integrating multiple relations and inferior frontal gyrus suppressing goal-irrelevant ones, with frontal damage collapsing relational responses onto direct similarity exactly as a removed bias signal predicts.
- **[[wiki/entities/neuromatch.md]]** — the trained counterpart of the same abstention problem: both return a graded score with no certificate, but a sparse binary code has a computable chance baseline where a learned embedding has only a validation-set threshold.
- **[[wiki/entities/mlc.md]]** — consistency across a set of answers enforced by self-conditioning instead of by a mapper: the open-ended task is factorised as `∏ᵢ P(yᵢ | xᵢ, x_{<i}, y_{<i})`, so each answer becomes a study example for the next and mutual exclusivity emerges (99.0% unique responses vs 93.1% in people) with no correspondence network anywhere.
- **[[wiki/entities/raven.md]]** — the psychometric form of this page's problem, measured: matrix completion solved at 73–89% i.i.d. drops to 44–68% when the same relation is re-carried by a different attribute, which is mapping failing on exactly the transfer this page calls load-bearing.
- **[[wiki/entities/pgm.md]]** — matrix completion solved by exhaustive pairwise comparison and nothing else: an MLP over all panel pairs, summed, with no alignment, no one-to-one constraint and no candidate structure, beats a ResNet by 20 points — and then fails precisely where structure-mapping theory predicts a non-mapper would, on carrying a familiar relation to unfamiliar objects and attributes (Barrett et al. 2018).
- **[[wiki/entities/math-perturb.md]]** — the near-miss measured at scale: a retrieval stage recovers the original problem from its method-invalidating perturbation with MRR 0.986, so retrieval by similarity provably cannot reject the wrong source and the rejection has to happen at mapping time — which is the stage no language model runs as a separate step.
- **[[wiki/concepts/emergent-modularity.md]]** — a wiring account of analogy rather than a matching-algorithm one: Sherwood et al. 2008 treat "light as a wave" as the direct consequence of one sequencing operator acquiring arguments from multiple semantic domains via an expanded arcuate fasciculus, which predicts analogical ability should scale with the number of distinct representational sources routed into a shared composition site.
- **[[wiki/concepts/relational-reinterpretation.md]]** — the comparative argument that this operation, and not similarity judgement, is the discontinuity: relational match-to-sample is deflated as a *non*-precursor for analogy (its relations are symmetric and feature-based, and it reduces to an entropy chunk plus a conditional discrimination), so the one unreplicated nonhuman analogy result turns out to track the *number* of featural changes rather than their kind.
- **[[wiki/entities/sme.md]]** — the primary source for this page's first table row, and it changes the row: the `O(n!)` belongs to a single *optional* maximality merge (stop after merge 1 and the complete set of initial interpretations costs `O(N²)`), the exponent is triggered by flat descriptions rather than by size, and gmap *construction* is provably independent of the evidence weights — so the discrete half and the scored half of mapping factor, which no neural candidate on this page preserves.
- **[[wiki/concepts/reasoning.md]]** — Holyoak's role-based criterion filed as the one definition that constrains the *representation* rather than naming an operation, and the reason it is the sharpest of the seven: its central step is the mapping this page records as assumed everywhere and performed nowhere.
- **[[wiki/entities/lateral-frontoparietal-network.md]]** — supplies the fifth term missing from this page's functional decomposition and one instrument: parietal cortex holds the *first-order* relations that the frontopolar integrator compares, and the developmental series says the relational shift is the integrator being *freed* — activation on second-order trials is flat with age while activation on first-order trials falls, mediated by parietal cortical thinning — which is a third mechanism for `T193` alongside knowledge accretion and executive maturation (Vendetti & Bunge 2014). A 1-vs-3 relation-count manipulation in a four-term analogy (`n = 229`) selects that page's parietal and inferior-frontal nodes and no rostrolateral parcel, so this page's relational-complexity variable is a count the integrator may not track (Hammer et al. 2019).
- **[[wiki/entities/lateral-frontoparietal-network.md]]** *(sixth link, Waechter et al. 2013)* — the focal-lesion test of this page's two-relation load claim on transitive inference: BA 10 lesions leave scrambled items intact, so the prefrontal row's transitive-inference support does not survive focal damage, and BA 7/40 lesions take the verbal task to chance, against Mole's posterior null (`T412`).
- **[[wiki/entities/lateral-frontoparietal-network.md]]** *(fifth link, Mole et al. 2025)* — the contradiction to the entry below it, at ten times the sample: 247 focal patients on an analogy task built from Urbanski's put the deficit in a **right** frontal network centred on caudal middle frontal gyrus, leave posterior patients unimpaired, and recover left-lateralised networks for Stroop and fluency in the same cohort — so this page's integrator has two rival locations (`T336`) and its parietal feed has a causal null.
- **[[wiki/entities/lateral-frontoparietal-network.md]]** *(fourth link, Urbanski et al. 2016)* — turns this page's frontopolar integrator from an activation correlate into a required component, and prices it: a 0.33 cc left BA 10/47 lesion impairs analogy and not a matched perceptual match, the deficit scales with how many of the cluster's own afferent tracts were cut, and it is present even when the relational schema is supplied in words — so the integrator's job is the comparison, not the induction.
- **[[wiki/entities/lateral-frontoparietal-network.md]]** *(third link, Hobeika et al. 2016)* — turns this page's prefrontal dissociation table from single studies into a 27-experiment coordinate map, and adds the geometry: one domain-general integrator (left BA 10, rostral inferior frontal sulcus) with semantic and visuospatial content feeds flanking it ventrally and dorsally, so mapping is one head over per-modality encoders rather than one mapper per content type — and matrix-format problems, this page's psychometric proxy, do not recruit that integrator at all (`T335`).
- **[[wiki/entities/lateral-frontoparietal-network.md]]** *(second link, Parsons & Davies 2022)* — adds the node that decides *what content* the integrator operates on (ventrolateral prefrontal cortex: anterior retrieves semantic knowledge, posterior selects among it, and it tracks the associative strength of a verbal analogy while the frontopolar integrator tracks integration demand in the same trials), and then withdraws the page's stage decomposition: no imaging study has measured all four subprocesses, access has never been imaged, and the phase where no mapping is required out-activates the phase where it is (`T330`).
- **[[wiki/entities/lateral-frontal-pole.md]]** *(Chau et al. 2025)* — the causal-lesion status of this page's frontopolar integrator, and the challenge to it: 27 focal frontal patients put analogy in the left frontal pole (Urbanski et al. 2016), 247 patients put analogy impairment in a frontal network *posterior* to it (Mole et al. 2025), with *identifying* an analogy versus *applying* one the proposed reconciliation — which Urbanski's own supplied-versus-derived-schema null does not support, and which in any case addresses the rostro-caudal half and not the laterality half (`T336`). It also offers a non-relational reading of the same region's job — decompose high-dimensional input into several low-dimensional features — which would make relational integration a special case of projection onto a learned basis rather than a primitive.
- **[[wiki/concepts/relational-bottleneck.md]]** — the open conjecture that would place this page's mechanism downstream of an architectural constraint: because a relational bottleneck re-represents its inputs as patterns of similarity (inner products), it may bias a network toward *learning to implement* structure-mapping rather than having the mapping algorithm authored — stated by Webb et al. 2024 as a link to be established, not one demonstrated.
- **[[wiki/concepts/displacement-codes.md]]** — the cheapest possible structure-mapping substrate, available only because the relation code is metric: if "B relative to A" is a modular vector, then "A is to B as C is to D" is a comparison of two such vectors rather than a graph match — which would move this page's core operation from search to a distance, and is untested because the cell class is a prediction with no recordings (Hawkins et al. 2019).
- **[[wiki/entities/self-rag.md]]** — a generation-time counter to this page's provenance loss. Each generated segment carries a pointer to its passage and a support grade. Among correct answers, the share not found in the retrieved text falls from 15–20% (instruction-tuned baselines) to 2%. The tag certifies overlap with the passage, not truth: a passage about a different book is tagged `fully supported`. The tag is also never stored with the content or tested after a delay (`G71`).
- **[[wiki/concepts/simplicity-principle.md]]** — a third similarity notion beside feature overlap and structural alignment: similarity as a decreasing function of the complexity of the simplest transformation turning one representation into the other (Hahn et al. 2002, via Chater & Vitányi 2003), reported to fit data that spatial and feature accounts miss. It scores the edit between two structures rather than the correspondence this page computes.
- **[[wiki/entities/pam.md]]** — the first row of this page's model table whose relational edges are computed rather than authored: multiconstraint mapping as graduated-assignment graph matching over learned pairwise relation vectors, with the retrieval score read off the same objective and the systematicity clause of this page's structural constraints contested (`T416`).
- **[[wiki/entities/remerge.md]]** — states the fast store's boundary for this page's problem: recurrent similarity over episodic traces links items only through shared input features, so it cannot transfer between perceptually unrelated domains with isomorphic structure. Its authors hand that case to slowly learned cortical codes of shared relational structure, which is this page's mapping step as a precondition the hippocampus cannot supply.
- **[[wiki/entities/digit-matrices.md]]** — this page's human signatures reproduced by a model with none of its machinery. GPT-3 has no explicit mapper, integrator or episodic store, yet shows the unique-relation load gradient, the relation-over-feature and alignment effects, and hint-dependent use of an in-context source. It maps a gumball analogy correctly and cannot transfer it. This separates the signatures from the mechanisms this page attaches to them.
- **[[wiki/entities/visipam.md]]** — this page's mapping stage run on perception rather than on authored analogs: PAM over frozen-encoder part embeddings and spatial-relation edges maps object parts zero-shot across categories, measures the semantic constraint's contribution on pixels, and keeps the hand-chosen node set as the remaining authored input.
- **[[wiki/concepts/source-monitoring.md]]** — the human theory of this page's provenance loss: source is attributed at read time from the record's qualities, and generated content passes as observed when its generation was cheap, when it carries observation-like detail, and when the test is old/new recognition. Blanchette & Dunbar's design meets all three; a source-oriented test removes the eyewitness version of the error (`T418`).
