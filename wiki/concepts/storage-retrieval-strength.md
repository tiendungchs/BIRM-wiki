# Storage Strength and Retrieval Strength

**Every item in long-term memory carries two strengths. Storage strength `S` is how well learned the item is: it only accumulates and never acts on performance directly. Retrieval strength `R` is the item's current accessibility to a cue: it alone sets recall, and it is lost when other items in the same cued set are studied or retrieved. Forgetting is loss of `R` with `S` intact. Retrieval is itself a write, larger than a study trial and larger the harder the retrieval (Bjork & Bjork 1992, the "new theory of disuse"). Estes's 1955 stimulus-fluctuation theory gets most of the same phenomenology from one association per element, read through a drifting sample of the available context.**

> **Provenance.** Bjork & Bjork 1992, *A new theory of disuse and an old theory of stimulus fluctuation*, in Healy, Kosslyn & Shiffrin (eds), *From Learning Processes to Cognitive Processes: Essays in Honor of William K. Estes*, Vol. 2, pp. 35–67, Erlbaum (`raw/bjork-1992-new-theory-of-disuse-stimulus-fluctuation.md`). A book chapter, qualitative throughout. The formal model is promised as "a set of interdependent linear difference equations" and not given. **LOSSY**: an OCR of an image-only scan, with Figures 2.1 and 2.2 unreadable, so every number below is from the text. All evidence is cited second-hand except one unpublished experiment, which reports no statistics.

---

## The five assumptions, as a sign table

| # | Assumption | Formal content |
|---|---|---|
| 1 | Two strengths per item | `P(recall_i ∣ cue)` depends on `R_i` and on the `R` of the other items in the cue's set. `S_i` is latent and has no direct effect |
| 2 | `S` only accumulates | `ΔS > 0` per study or test and is never lost, so `Σ S` is unbounded. `∂ΔS/∂S < 0`, and `∂ΔS/∂R < 0`: high retrieval strength retards storage growth |
| 3 | `R` is capped, in two ways | **Global**: gains in `R` are offset by losses summed across other items, a dynamic equilibrium. **Cue-specific**: recall needs discrimination (relative `R`) and then reconstruction (absolute `R`), as below |
| 4 | Study and retrieval raise both, retrieval more | `ΔR⁺`: `∂/∂R < 0`, `∂/∂S > 0`. For both `ΔS` and `ΔR⁺`, a successful retrieval gives more than a study trial |
| 5 | Other items' study or retrieval lowers `R` | `ΔR⁻`: `∂/∂R > 0`, `∂/∂S < 0` |

```
P(recall_i ∣ cue) = P(discriminate_i) · P(reconstruct_i)
P(discriminate_i) = f( R_i / Σ_{j ∈ C(cue)} R_j )      relative, within the cued set C
P(reconstruct_i)  = g( R_i )                           absolute
```

- The gain and the loss of `R` are both negatively accelerated, and `S` speeds the gain and slows the loss.
- Competition runs within the set a cue defines, which is grouped by semantic or episodic similarity.
- The two-step read is the sampling-plus-recovery read of Search of Associative Memory (Raaijmakers & Shiffrin 1981).
- The two corners: high `S` with low `R` is a home phone number held for 5 years, 20 years ago. Low `S` with high `R` is a hotel room number on day 3 of a stay.
- Precedents named by the source: habit strength against momentary reaction potential (Hull 1943), habit strength against response strength (Estes 1955), reflex reserve against reflex strength (Skinner 1938).

---

## Evidence

| Phenomenon | Design | Result | Account |
|---|---|---|---|
| Retrieval writes, both signs, at list level | Bjork & Geiselman 1978 Exp. 3: two lists of 12 pairs, each followed by an immediate free-recall test or by reasoning problems; final free recall of both | Recency aside, each list is recalled better if it was tested and worse if the *other* list was tested (values in the lost figure) | assumptions 4 and 5 |
| The same, pair by pair | Richardson-Klavehn 1988 Exp. 3: an AB–AC design, 40 pairs per list, 3 study passes each, 10 pairs per list tested on day 1; List 1 cued recall at 24 h | **63%** when neither response was tested, **84%** when the List 1 response was tested, **49%** when the List 2 response was tested | the same |
| **Retrieval-induced forgetting** is cue-specific | Anderson & Bjork 1990: 8 categories × 6 exemplars. 3 exemplars of 4 categories each practised 3× from category + stem (`TREE Ma__`) on an expanding schedule. Final category-cued recall | practised items **.73**, items of unpractised categories **.49**, unpractised items of practised categories **.37** | competition inside the cued set. A spreading-activation network predicts the opposite sign for the practised category's other items. There is no no-practice control, so whether the unpractised categories also fell is untested |
| Regression and spontaneous recovery | AB–AC paradigm over retention intervals (Briggs 1954; Koppenaal 1963; Postman, Stark & Fraser 1968) | Retroactive interference falls and proactive interference rises with delay. List 1 responses rise in absolute terms on first-response and all-responses recall tests | List 2's higher `R` is lost faster (negative acceleration). If `S₁ > S₂` (e.g. List 1 rehearsed during List 2), the `R` curves cross |
| Recency → primacy with delay | Multi-list free recall at the end of a session against 24 h (Bjork & Whitten 1974) or 1 week (Bower & Reitman 1972). Wright et al. 1985: a 4-item serial-probe recognition task in pigeons, monkeys and humans | List recency at once, primacy later. Across species: recency at 0 s, primacy at 10 s / 30 s / 100 s (pigeon / monkey / human), U-shaped between, and an absolute *rise* on item 1 with delay | early items get more `S` from cumulative rehearsal |
| Overlearning and repeated learning | Ebbinghaus 1885; Krueger 1929 | Trials past perfect performance slow later forgetting | performance is capped at 100% while `S` keeps accruing and slows the loss of `R`. Woodworth & Schlosberg 1954 gave the same reading (trace against "readiness") |
| Spacing × retention interval | Glenberg 1979; Glenberg & Lehmann 1980; Peterson, Hillner & Saltzman 1962 | Massed study is better at short retention, spaced study at long | spacing gives more `S`, massing more initial `R` |
| Jost's law (1897) | Two associations of equal strength and different age | Further study helps the older one more | equal `R` at different ages needs higher `S` for the older one, and `ΔR⁺` rises with `S` |
| Updating against intuition | Bjork, unpublished: 60 subjects, a continuous paired-associate deck of 88 cards at 10 s each. AB then AC with 0/3/9 cards between, tested after 3/9 more | Recall of C **falls**, and omissions rise, as AB–AC spacing grows. B intrusions do not fall with the AB→test interval, while recall of once-presented AB controls does | fluctuation (below): elements conditioned to B that are unavailable during AC escape being re-conditioned to C, then drift back |

**The adaptive argument** (the source's, in the spirit of Anderson's 1989 rational analysis).

| Property | Why the source calls it adaptive |
|---|---|
| `R` tracks recent use | Items retrieved lately are the ones relevant to current goals, and so to the near future |
| `R` lost, `S` kept | A non-retrievable item does not interfere (no old address intruding on the current one), is relearned faster, and may still be recognised. This beats overwriting, which leaves no trace |
| Retrieval is cue-dependent | Returning to an old context reinstates its memories, at the moment that context makes them relevant again |
| Old representations recover | Stopping a new procedure often means the old one is relevant again |
| Retrieval capacity is the binding limit | Storage is effectively unlimited, so something must filter access to the subset currently relevant. `R` is that filter. "Memory as a box" is wrong for storage and partly right for retrieval |

---

## Estes 1955: the one-register version

Estes's assumptions: a situation defines a population of stimulus elements, a random sample of which acts on each trial. Conditioning touches only the sampled elements. Each element is conditioned to exactly one response class. Elements **fluctuate** at random between an available and an unavailable set.

```
habit strength    H = conditioned elements (available + unavailable) / all elements
response strength ρ = conditioned elements in the available set / available elements
P(response)       = E[conditioned fraction of the sample] = ρ
```

| Result | Mechanism |
|---|---|
| Forgetting and spontaneous recovery are one dynamic | After training, the available set is conditioned and the unavailable set mostly not, so mixing gives forgetting toward the asymptote `H`. After extinguishing a fully trained animal the reverse holds, and mixing gives recovery toward `H` |
| Repeated sessions slow forgetting (and repeated extinction slows recovery) | The intervals let unconditioned elements into the available set, so more of the population is conditioned |
| Spacing | More fluctuation between trials raises the growth of `H` and lowers the early growth of `ρ`. So massed training is faster early and spaced training better later, spaced conditioning resists extinction, and the spacing benefit grows with the retention interval |
| Melton's 1967 paradox ("forgetting helps memory") | The turnover between presentations is what maximises the second presentation's effect |

Descendants named by the source: Bower 1972's encoding variability (context selects which encodings of a nominal cue are active, and an encoding may carry several responses); Mensink & Raaijmakers 1988, who put contextual fluctuation into Search of Associative Memory (the source credits the interference fits to the fluctuation, not to that framework); Glenberg 1979 on spacing; Izawa 1971 and Whitten & Bjork 1977 on test effects.

---

## Fluctuation against disuse

| Property | Fluctuation (Estes 1955) | Disuse (Bjork & Bjork 1992) | Repair inside fluctuation |
|---|---|---|---|
| A response with no feedback | changes nothing | a potent write, to the item and against its competitors | Izawa 1971: a test perturbs the fluctuation. Whitten & Bjork 1977: a successful recall slows the fluctuation of that retrieval route. Re-conditioning the sampled elements to the response given would predict **hypermnesia** across repeated unreinforced tests, which is the exception, not the rule (Erdelyi & Becker 1974; Roediger & Challis 1989) |
| Asymptote of forgetting | `H` | 0 | close to 0 if little fluctuates during training and the unavailable set is much larger than the available one (the usual fitted values) |
| Retrieval cap across cues | none: a non-overlapping situation is untouched | yes | — |
| Read rule | the proportion of the sample | discriminate (relative `R`), then reconstruct (absolute `R`) | — |
| Is the slow strength lost? | yes: counter-conditioning overwrites an element. After repeated spaced extinction `H → 0`, and relearning is as slow as original learning | never: relearning is faster than original learning | Bower 1972: several responses per encoding, so an item gains without costing others. Then response probabilities can sum above 1, and a selection rule has to be added for each paradigm |
| Zero-sum within a cue | yes: `H` summed over one situation's responses is capped | no: `S` is untouched by other items | the same |
| What the strength belongs to | the association between a response and the sampled stimuli; intact without intervening experience *in that situation* | the item (how primed it is); lost through intervening activity *in any setting* | none: conceptual |
| What is sampled | stimuli impinging on the organism | memory contents, after the cue restricts the search to an associated set | — |

---

## The abstraction graph's depth merger `(brainstorm)`

[[wiki/concepts/abstraction-graph.md]] keeps one register per store (depth), read both as the fraction of content a cue must supply and as trust, and lists the two strengths as the case the merger must cover. Each phenomenon checked against one register + context in the cue + relative completion:

| Phenomenon | Covered by one register? |
|---|---|
| High `S`, low `R` (the old phone number) | Yes. A deep node whose write context does not overlap the present cue loses the relative completion to a rival deep in the present context |
| Low `S`, high `R` (the hotel room) | Yes. A shallow fast-store fact, its whole context in the cue, with no rival |
| Storage growth retarded by high `R` | Yes. This is the abstraction graph's "every read writes, by its shortfall": an easy read writes little |
| Relearning savings | Yes, because refutation never deletes there. Estes's failure case (an overwritten element) does not arise |
| A retrieval cap | Partly. The normalisation (shallowest basins fall below noise) is on the read side, as here. Whether it is per cue set or global is not stated |
| Retrieval-induced forgetting | Only if the write at a read is signed against rivals in the cue set. The page says suppression is "what the write does with context" and does not say a read writes |
| The testing effect, and overlearning past ceiling | Only if the error that moves depth is the read's own completion shortfall, since a correct unfed read has no mismatch with any observation (`T417`) |

**The reading.** Estes shows that two strengths do not force two registers in one store. One association per element, read through the current context sample, gives both `H` and `ρ`, so the merger survives if context in the cue drifts. What still argues for a second register is the test effect, which Estes's model fails without patches, and the source's conceptual point that `R` belongs to the item and falls with intervening activity anywhere. Whether two strengths sit in one store or across the fast and slow stores is a question the chapter does not ask (`T392`).

**A sign against recall gating.** In Bjork's theory high `R` *retards* growth of `S`. In [[wiki/concepts/recall-gated-consolidation.md]] high fast-store recall *licenses* the slow write. With `S` as the slow store and `R` as fast recall the signs are opposite. That page's band-pass variant (intermediate recall writes most) is the one that matches a "difficult but successful" retrieval. No experiment here separates the two.

**Proper against apparent learning, 66 years early.** [[wiki/concepts/contextual-inference.md]]'s split is `H` against `ρ`: apparent learning moves `ρ` (which context elements are live) with `H` fixed. Both accounts put spontaneous recovery in context with no memory change. The difference is the context process: COIN infers it as a posterior, Estes samples it at random.

---

## Limitations

- A chapter: qualitative assumptions, no equations, no fits. Functional forms are "negatively accelerated" only, so whether recovery is absolute or merely relative turns on parameters the source does not state.
- Recognition is not modelled. It is "presumably" sensitive to `S`.
- The regression evidence is partly anecdotal (athletes, military personnel, a returning parent overestimating a child's growth).
- The retrieval-induced-forgetting design has no no-practice baseline.
- The one first-hand experiment is unpublished and reports no statistics.

---

## Connections

- **[[wiki/concepts/abstraction-graph.md]]** — the two strengths are the case that page's one-register depth must cover: Estes's derivation of both strengths from one association per element, read through drifting context, is why the merger can survive, and the testing effect is where it may not (`T417`).
- **[[wiki/concepts/key-value-memory.md]]** — the behavioural theory behind that page's first claim (storage indelible, retrieval interference binding): storage strength is never lost, and retrieval-induced forgetting shows the interference is set by reads within a cue set, not by new storage.
- **[[wiki/entities/temporal-context-model.md]]** — Estes's random element fluctuation is the ancestor of that model's drifting context, by way of Bower 1972 and Mensink & Raaijmakers 1988. The difference is that drift there moves only with events, where Estes's fluctuation runs with time.
- **[[wiki/concepts/recall-gated-consolidation.md]]** — the opposite sign on the slow write: high retrieval strength retards storage growth here and licenses the slow write there; that page's band-pass gate is the variant that matches "difficult but successful". Estes's fluctuation is a third account of spacing beside that page's two.
- **[[wiki/concepts/contextual-inference.md]]** — habit strength against response strength is proper against apparent learning, and both accounts explain spontaneous recovery by context with no memory change; COIN infers the context where Estes samples it at random.
- **[[wiki/entities/latent-cause-model.md]]** — explains renewal by context with no memory change, as this page does, but treats trials as exchangeable given their causes; it therefore cannot produce spontaneous recovery, which this page's drifting context sample produces from elapsed time alone.
