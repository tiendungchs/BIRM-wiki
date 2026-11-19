# Source Monitoring — Provenance as an Attribution Made at Read Time

**Source monitoring is the set of processes that attribute a memory, a piece of knowledge or a belief to its origin: perceived or imagined, said or only thought, told by A or by B. The source-monitoring framework's central claim is that no tag specifying the source is retrieved. The reader evaluates the activated record's qualities instead: perceptual detail, spatial and temporal context, semantic detail, affect, and the record of the cognitive operations that produced it. A fast heuristic check and a slower systematic one make the attribution, each under criteria set by current goals (Johnson, Hashtroudi & Lindsay 1993). Provenance is therefore graded, criterion-dependent and lost in predictable ways.**

> **Provenance.** Johnson, Hashtroudi & Lindsay 1993, *Source monitoring*, Psychological Bulletin 114(1):3–28 (`raw/johnson-1993-source-monitoring.md`). A review and framework. Every result is a citation to a primary study, and the review gives few numbers. **LOSSY**: an OCR of an image-only scan. Figure 1 (activation differentiating over time; the differentiation each task needs) survives only as its caption and axis labels. The parent framework, reality monitoring (Johnson & Raye 1981), is not in `raw/`. [[wiki/concepts/abstraction-graph.md]] listed this source as its provenance row's biological candidate before it was ingested.

---

## The framework

**Three discriminations.** The classification is the source's, and it says the list is "not intended to be final or exhaustive".

| Discrimination | Between | Example | Cue that usually separates them |
|---|---|---|---|
| **Reality monitoring** | internally generated and externally derived | what I thought against what I heard | cognitive operations (more for generated), perceptual detail (more for perceived) |
| **External source monitoring** | two external sources | A said it, or B did | perceptual (voice), context |
| **Internal source monitoring** | two internal sources | what I said against what I only thought; did against imagined doing | motor and kinaesthetic, perceptual. Cognitive operations are similar for both, so they are a weak cue |

Reality monitoring has two definitions, and the source has used both: self against other as origin, or private (imagined, inferred) against public.

**Five memory characteristics.** Records established when the memory was formed. The source calls them analytically useful "fuzzy set" categories.

| Characteristic | Content | Typical of |
|---|---|---|
| Perceptual | sound, colour, other sensory detail | perceived events |
| Contextual | spatial and temporal | perceived events |
| Semantic | meaningful detail | perceived events |
| Affective | emotional reactions (added to the model later) | perceived events |
| **Cognitive operations** | records of organising, elaborating, retrieving, identifying | **generated** events |

**The attribution.** The equations below restate the source's verbal criteria; the source gives no formula.

```
heuristic:   source(m) = s   if  Σ_k w_k · c_k(m)  crosses θ_s        ("perceptual detail > X → perceived")
             or  s = argmax_s  match( c(m), schema_s )                  ("the voice matches my idea of Sam's")
systematic:  retrieve related records, discover relations;
             reject the attribution if  inconsistency(m, known) > κ    ("does this seem plausible?")
accuracy  =  f( amount of c(m),  uniqueness of c across sources,  efficacy of the checks and of w, θ, κ )
```

| Property | Statement |
|---|---|
| Two checks | Heuristic: fast, usually non-deliberate, the default. Systematic: slower, deliberate, more easily disrupted. The source places them closest to Chaiken et al. 1989's heuristic/systematic contrast in persuasion |
| They check each other | A systematic check can reject a vivid memory as implausible. A heuristic check can reject a plausible one for lack of sensory detail |
| Criteria are set | Weights on dimensions, confidence per level of the weighted evidence, and the overt response mapped to each level. Example: more perceptual detail is required to accept a memory as a recent event than as a long-ago one |
| Criteria follow goals | "More careful" (testifying in court against chatting at a party) means both checks run and the criteria tighten |
| Source is graded | Specified to differing degrees: Mary told me, when and where → someone told me recently → only that the person is familiar |
| It depends on the write | Anything that stops the event being contextualised at encoding (stress, divided attention, an overheard remark at a party) leaves little source information, while the idea may still come to mind easily or feel familiar |
| It depends on the read | Time pressure, stress, distraction and alcohol at test limit the checks, the systematic one most |

**The rejected alternative.** Kunzendorf 1985–86 explained hypnotic hallucinations by a suspended reality "monitor", a device that reads an unambiguous "tag" marking a sensation as an image or a percept. Johnson et al. assume instead that several qualities of the activated record are evaluated, and that the decision is not "reading out" a single index.

---

## Differentiation over time

Figure 1 (caption only). Activation becomes more differentiated over milliseconds to seconds, settling into groupings that correspond to the memory characteristics. Each task needs a different amount: priming < old/new recognition < source monitoring.

- Differentiation is not strength. A manipulation can raise undifferentiated activation without raising differentiation.
- Characteristics revive at different rates.
- Conscious remembering goes with high differentiation, which gives a memory its event-like quality.
- Specificity (priming is better when the modality is the same) is a separate concept from differentiation.

**The time-course result** (Johnson, Kounios & Reeder 1992, a conference paper). Response-signal speed–accuracy trade-off, signals 300–1,500 ms after a test word; perceived, imagined or new pictures.

| Finding | Reading |
|---|---|
| Above-chance source judgement needs more time than old/new recognition | source needs more differentiated information |
| Imagined items are sourced **before** perceived items | the cognitive-operations record revives faster than perceptual detail, in this design |

**Against dual-process recognition models.** Those models feed heuristic recognition only undifferentiated familiarity, and treat recollection as an all-or-none search. Johnson et al. say both components must be elaborated: recollection comes in degrees and varies in phenomenal quality, and "recollection" covers interpretation of what is retrieved as well as retrieval. Jacoby's fluency account is compatible with the framework but narrower: fluency is one undifferentiated input. Source and recognition decisions are one family of processes that read different points of the revival functions, so their correlation varies across situations (Craik 1989).

---

## Evidence

**Memory characteristics set the confusions.**

| Manipulation | Design | Result |
|---|---|---|
| Real against imagined autobiographical events | Johnson, Foley, Suengas & Raye 1988: ratings; a second group says how they know an event was real | Real events rated with clearer time and place and more perceptual detail. Subjects cite that detail as their evidence ("I can remember what the dentist's office looked like") |
| Fewer operations | Finke, Johnson & Shyi 1988: complete half a form in imagination. Vertical-axis symmetry is rated easier to complete | More perceived/imagined confusion for the vertical forms |
| Fewer operations | Johnson et al. 1981; Rabinowitz 1989: generate category instances | Generated **low-frequency** instances are sourced better than high-frequency ones |
| Perceptual similarity | Johnson, Foley & Leach 1988: imagine saying words; a confederate says others | Good discrimination. Told to imagine hearing the words **in the confederate's voice**: much worse |
| Semantic similarity | Lindsay et al. 1991 | Two speakers describing the same events are confused more than two describing different events |
| Asymmetry | Belli, Lindsay, Gales & McCarthy 1992 | Read in a text → "seen in the event" is far more common than the reverse. Reading evokes imagery; viewing does not evoke imagined reading |

**The decision is a decision.**

| Result | Source |
|---|---|
| The more often an item was generated, the more often it is judged seen. A bounded 0–10 judgement scale reduces the confusion: a stricter criterion gates out inappropriate memories | Raye, Johnson & Taylor 1980 |
| Falsely recognised new items are attributed to another's action, not one's own ("it-had-to-be-you") | Johnson & Raye 1981 |
| Source accuracy rises with probe-to-signal time, with cues at test, and with full rather than divided attention at test | Johnson, Kounios & Reeder 1992; Johnson, Kahan & Raye 1984; Jacoby 1991 and others |
| Recognition near perfect with source at chance | Kahan & Johnson 1990 |
| Manipulations that improve recognition can impair source monitoring | Lindsay & Johnson 1991 |

**The test sets the criterion.**

| Paradigm | Result | Reading |
|---|---|---|
| Eyewitness misinformation, yes/no recognition against a source test (Lindsay & Johnson 1989; Zaragoza & Koshmider 1989) | The usual suggestibility effect under yes/no. **No suggestibility effect** under the source test: suggested details attributed to the narrative | a mostly old/new test induces a familiarity criterion, and the source information is ignored, not missing |
| The same with an exclusion instruction: anything in the narrative is wrong (Lindsay 1990) | Easy condition (suggestion 2 days after the event, minutes before the test, in different conditions): no intrusions. Difficult condition (minutes after the event, similar conditions, 2 days before the test): frequent reports of the suggested details | misattribution survives a stringent criterion when the sources are similar and the test is late |
| False fame (Jacoby, Kelley, Brown & Jasechko 1989): read non-famous names, then judge fame, told the read names are non-famous | Immediate test: read names called famous *less* than new non-famous names. Delayed test: *more* | familiarity kept, source lost with delay |
| The same, with earlier names in the test list | Famous/non-famous discrimination improves | subjects tighten the criterion when they expect confusion |
| The same, divided attention at study (Jacoby, Woloshyn & Kelley 1989) | Recognition falls; the fame error from recent exposure does not, even with the exclusion instruction | the record that would correct familiarity was never written |
| Fluency (Jacoby & Whitehouse 1989; Kelley & Jacoby 1993) | A flashed preview makes a probe more likely to be called old. Prior exposure to anagram solutions makes subjects underestimate the anagrams' difficulty for others | processing ease is attributed to whatever the current question asks about |
| Modality (Kelley, Jacoby & Hollingshead 1989) | Items identified perceptually are called "read" whether read, heard or new. Elaborating read and heard items with opposite valence removes most of the bias | with a better basis available, the reader drops fluency |

**Errors that pass as knowledge.**

| Phenomenon | Result | Framework's account |
|---|---|---|
| **Cryptomnesia** (Brown & Murphy 1989): groups take turns generating category exemplars | Most subjects repeat others' items, and later claim others' items as their own. They plagiarise more from those just **before** them in the order, and more on high-frequency exemplars | the turn before one's own is processed least; a covertly generated item said by another first is a "thought and heard" against "thought and said" case; high-frequency items carry few operations |
| **Fiction as fact** (Potts, St. John & Kirson 1989): a passage about a fictional bird, labelled real or fictional | Labelled real: faster verification out of the story context. Labelled fictional: faster in it | "real" is integrated with general knowledge; "fiction" is compartmentalised, i.e. source information is kept |
| The same (Gerrig & Prentice 1990): false facts in a story, then opinions | Opinions shift; subjects who found the story **less interesting** shift **more** | compartmentalising takes reflective effort |

---

## Disruption

**Selective deficits.** Poor performance on one discrimination does not imply poor performance on another. The pattern says which characteristic a group fails to encode, revive or weight.

| Group | Impaired | Spared | Inferred cue |
|---|---|---|---|
| Older adults (Hashtroudi et al. 1989) | internal (said / imagined saying), external (two speakers) | reality monitoring (self / other) | perceptual detail. Operations still separate self from other |
| Older adults (Hashtroudi et al. 1990; Ferguson et al. 1992) | recall of perceptual and spatial detail; reality monitoring at 3 weeks. Two-female-speaker discrimination | the age deficit vanishes for a female and a male speaker. Distinct seats help young subjects only | perceptual encoding; multiple cues |
| 6-year-olds (Foley & Johnson 1985; Foley et al. 1983) | internal: did against imagined doing, said against thought | self / other; two confederates | age differences grow with source similarity (Lindsay et al. 1991, at 8 years) |
| Thought-disordered manics (Harvey 1985) | external | internal | — |
| Amnesics (Schacter, Harbluk & McLachlan 1984) | whether a trivia fact was learned in the session or outside it ("source amnesia") | the fact, cued | — |
| Amnesics, `n = 5` against 5 controls (Johnson, Hirst et al. 1992, in preparation) | external more than reality monitoring; within reality monitoring, especially the items they generated | — | the reflective record more than the perceptual one |
| Frontal-lobe patients (Janowsky, Shimamura & Squire 1989) | source of trivia facts | **the facts** | — |
| Frontal patients, Korsakoff, Parkinson's disease, multiple sclerosis (Milner 1971; Shimamura et al. 1990; Squire 1982) | temporal order | item recognition, cued recall | — |
| Older adults (Craik, Morris, Morris & Loewen 1990) | source score correlates with the Wisconsin Card Sorting Test and verbal fluency | — | frontal function |

**Confabulation as two checks failing separately.**

| Lesion | Duration | What passes | Which check failed |
|---|---|---|---|
| Anterior cingulectomy (Whitty & Lewin 1957, 1960) | days | Vivid imaginations reported as real, then caught: "I have been having tea with my wife … Oh, I haven't really" | heuristic: the imagination is too vivid. The systematic check is intact, and late |
| Basal forebrain (Damasio et al. 1985) | weeks to months | — | — |
| Frontal lobes (Stuss et al. 1978; five patients) | months to years | Implausible claims: shot and killed in the war, then brought back to life | systematic: the plausibility check is lost |

**Delusions** on the same factors: imagined sensory content (another's voice), thoughts that arrive unbidden and so carry few operations, elaborate connections among events taken as supporting memories, and lax criteria. Hallucinations are analysed the same way.

---

## Where the brain does it

| Region | Contribution | Example |
|---|---|---|
| Temporal / diencephalic | consolidating perceptual and spatial detail by reactivating records | within-event: "there is a moon in the memory, so it was night" |
| Frontal | discovering relations, strategic retrieval, setting criteria | across events: "it was Wednesday", "it was after X" |

- **Neither region is a source module.** The processes that build source information build content memory too: better organisation of a list raises item recall and list attribution together. Frontal patients' content recall fails on multitrial free recall, which needs organisation, though it looks intact on single-trial tests.
- **Content and context are not separable a priori.** Which is core and which incidental varies with the person's active goals (footnote 5).
- **A methodological point.** Equating patients and controls on recognition and then finding a disproportionate source deficit shows only that some process or type of information weighs more in one task. It localises nothing.
- Combined medial-temporal and frontal damage leaves almost no source-specifying information.

**MEM (Multiple-Entry, Modular memory).** Sixteen component processes in four subsystems. Memory is the record of their operation.

| Subsystem | Kind | Components |
|---|---|---|
| P-1 | perceptual | locating, resolving, extracting, tracking |
| P-2 | perceptual, on more complex data structures | placing, identifying, examining, structuring |
| R-1 | reflective | reactivating, refreshing, shifting, noting |
| R-2 | reflective, more controlled | retrieving, rehearsing, initiating, discovering |

- The two reflective subsystems mirror each other: refreshing/rehearsing prolong activation, shifting/initiating change it, reactivating/retrieving return to earlier objects, noting/discovering create relations (noting finds direct overlaps such as dog and cat → animal; discovering finds relations that depend on other relations, as in analogy).
- R-1 and R-2 each have executive control and draw on learned **agendas** (recipes of component processes).
- They run as cooperating processes, so two agendas can run at once: R-1 assesses the record's qualities while R-2 retrieves information to check plausibility. Each evaluates the other's outcomes. R-2 can be disrupted (divided attention, some frontal patients) without disorganising thought.
- R-1 and R-2 are prototypes in a family, not a heuristic/systematic or automatic/controlled dichotomy.

---

## How it maps to model components `(brainstorm)`

| Framework element | Machine reading |
|---|---|
| No tag; attribution from qualities | Provenance is a classifier over what the write left, not a field. What a store must keep is the **process record** of the write, not a label |
| Cognitive operations | The derivation that produced the content. [[wiki/concepts/abstraction-graph.md]] defines a node's provenance as exactly this, and stores it as a register (`T418`) |
| Fewer operations, more confusion | A generated node whose derivation was cheap (fluent, automatic, unbidden) carries least evidence of having been generated. The most probable completions are the least marked |
| Perceptual similarity raises confusion | A generator that renders observation-like detail into its own products removes the cue that separates them from observations |
| Test orientation removes suggestibility | The source information can be present and unread. A read scored by match ignores it; a source-oriented read uses it. Asking the provenance question is a read-time switch |
| Source needs more differentiation, later | A provenance read is a second, slower read. Under a time budget it is the first thing dropped |
| Heuristic and systematic checks correct each other | Two rejectors over one store. The systematic one checks a candidate against held knowledge, which is an internal rejector and so not the independent one `G68` asks for |
| Cingulectomy against frontal confabulation | The two checks lesion separately: a too-vivid candidate passing the first, an implausible one passing the second |

**(brainstorm) Three conditions for a generated inference to pass as observed, each with a machine analogue.** (i) A cheap derivation: few operations recorded. (ii) Observation-like detail on the product. (iii) A reader using a familiarity criterion. [[wiki/concepts/analogical-mapping.md]]'s 50% false recognition of copy-with-substitution inferences meets all three: the inference is spontaneous, written into the target text's representation, and tested by recognition (`G71`). The framework predicts the rate falls under a source-oriented test, and falls further if mapping is made effortful.

**(brainstorm) The failure modes a language model shares.** Cryptomnesia is regurgitation produced as original. Fiction as fact is a training document with its source discarded. False fame is fluency read as knowledge. Each is a source-monitoring failure with a measured human determinant.

---

## Open problems

- **No formal model.** Batchelder & Riefer 1990's multinomial processing models are cited and not given. The attribution above is a restatement.
- **The characteristics are rated, not measured.** No study here gives the amount of each characteristic per memory independently of the judgement it is meant to explain.
- **Tag against attribution is argued, not tested.** No design here holds the qualities fixed across sources and asks whether source survives (`T418`).
- **The brain mapping is from lesion case reports.** Korsakoff patients have mixed pathology, and the frontal correlations are not always found (Kopelman 1989; Shimamura et al. 1990).
- **The amnesia comparison is preliminary**: five patients, in preparation.

---

## Connections

- **[[wiki/concepts/abstraction-graph.md]]** — the biological candidate for that page's provenance row (9), and a challenge to its form: the page stores provenance as a register returned with the node, while this framework finds no tag and attributes source from the record's qualities, the derivation record among them (`T418`).
- **[[wiki/concepts/recollection-familiarity.md]]** — the dual-process account this framework says must be elaborated: recollection is graded rather than a threshold, source needs more differentiated information than old/new and arrives later in a response-signal design, and recognition can be near perfect with source at chance.
- **[[wiki/concepts/analogical-mapping.md]]** — the measured provenance loss on that page (50% false recognition of untagged inferences) is a reality-monitoring failure, and this framework gives its determinants: cheap generation, observation-like detail and a recognition test, each of which the source shows can move the rate.
- **[[wiki/entities/self-rag.md]]** — the machine instance of a provenance tag emitted at generation: a field written beside each segment, which is `T418`'s Position A, and a support grade that checks overlap with the passage, the heuristic check without a systematic one.
- **[[wiki/entities/hippocampal-prefrontal-channel.md]]** — the prefrontal half of this page's division of labour: frontal damage removes the source of a fact and spares the fact, and the frontal contribution is criteria, strategic retrieval and discovering relations across events, while temporal and diencephalic regions consolidate within-event detail.
- **[[wiki/entities/truth-maintenance-system.md]]** — the machine extreme of `T418`'s Position A: every node keeps its justifications exactly and its status is recomputed from them, so it never makes the reality-monitoring errors this framework measures. Its record per justification is the cost a store must pay to keep provenance exact instead of attributing it.
- **[[wiki/concepts/retrieval-mediated-learning.md]]** — Shohamy & Wagner's generalisers answering a never-presented pair as if trained is a reality-monitoring failure at write time: an association generated during encoding with few operations, later read as experienced.
