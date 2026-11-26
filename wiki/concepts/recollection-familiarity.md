# Recollection and Familiarity — Two Signals Behind One Recognition Judgement, and Whether They Need Two Modules

**A recognition judgement ("have I seen this before?") can rest on two signals. *Familiarity* is a fast scalar computed from the item alone. *Recollection* is a slower retrieval of the item's context: where, when, and with what. Aggleton & Brown 1999 assign the two signals to two parallel temporal–thalamic systems: perirhinal cortex → mediodorsal thalamus for familiarity, and hippocampus → fornix → mammillary bodies → anterior thalamic nuclei for recollection. On this account, damage to the episodic store costs recollection and spares familiarity. Whether the two signals come from two modules or from one store read two ways is contested (`T407`).**

> **Provenance.** Aggleton & Brown 1999, *Episodic memory, amnesia, and the hippocampal–anterior thalamic axis*, Behav. Brain Sci. 22(3):425–489 (`raw/aggleton-1999-episodic-memory-amnesia-hippocampal-anterior-thalamic-axis.md`). Target article, 27 open peer commentaries and the authors' response. Converted from PDF (`LOSSY`). Table 1 (the rat lesion matrix) lost its tick/cross symbols, so the double-dissociation rows below come from the prose. Figures are captions only. Commentary claims are attributed to the commentator by name. The thalamic half of the model is on [[wiki/entities/anterior-thalamic-nuclei.md]] and [[wiki/entities/mediodorsal-thalamus.md]].
>
> **Second source.** Fortin, Wright & Eichenbaum 2004, *Recollection-like memory retrieval in rats is dependent on the hippocampus*, Nature 431:188–191 (`raw/fortin-2004-recollection-like-memory-retrieval-rats-hippocampus.md`). Author manuscript from PubMed Central. The Supplementary Information (fit procedure, raw hit and false-alarm tables) is not in the clip. Eichenbaum lab, which belongs to the dual-process camp. See the rat ROC section below.
>
> **Third source.** Sauvage, Fortin, Owens, Yonelinas & Eichenbaum 2008, *Recognition memory: opposite effects of hippocampal damage on recollection and familiarity*, Nat. Neurosci. 11(1):16–18 (`raw/sauvage-2008-recognition-memory-opposite-effects-hippocampal-damage-recollection-familiarity.md`). Author manuscript from PubMed Central, brief communication. Supplementary Methods and Supplementary Fig. 1 (the regressions) are links only. Same lab and lesion method as Fortin et al. 2004, with Yonelinas. See the associative-recognition section below.
>
> **Fourth source.** Kirwan, Wixted & Squire 2010, *A demonstration that the hippocampus supports both recollection and familiarity*, PNAS 107(1):344–348 (`raw/kirwan-2010-hippocampus-supports-both-recollection-familiarity.md`). PubMed Central full text. Supplementary Information (correction formula, model fits, patient magnetic resonance images) is a link only. Squire/Wixted lab, Position A's camp in `T407`, so not independent of that position. See the human butcher-on-the-bus section below.
>
> **Fifth source.** Wixted & Squire 2008, *Constructing receiver operating characteristics (ROCs) with experimental animals: Cautionary notes*, Learn. Mem. 15(9):687–690 (`raw/wixted-2008-constructing-rocs-experimental-animals-cautionary-notes.md`). Journal full text, commentary. In-text citations are stripped in the clip (author names and years missing), so cited studies are described, not named. Squire/Wixted lab, Position A's camp. See the method section below.
>
> **Sixth source.** Eichenbaum, Sauvage, Fortin & Yonelinas 2008, *ROCs in rats? Response to Wixted and Squire*, Learn. Mem. 15(9):691–693 (`raw/eichenbaum-2008-rocs-in-rats-response-wixted-squire.md`). Journal full text, reply. In-text citations stripped as in the critique. Figure 1 is a thumbnail link only. The authors of both rat studies, Position B's camp. See the method section below.

Why this earns a page. The wiki uses the recollection/familiarity split in at least six places and never states it. [[wiki/entities/esbn.md]] gets it from ablating one scalar. [[wiki/entities/bb-model.md]] gets it from a Papez lesion. [[wiki/concepts/key-value-memory.md]] reads familiarity as a key match. [[wiki/entities/posterior-cingulate-cortex.md]] assigns it to a subregion, and [[wiki/entities/hippocampal-prefrontal-channel.md]] says prefrontal damage spares it. This is the source that put the split on anatomy, and the debate that followed shows which parts are measured.

---

## Formalisms

| Object | Statement | Source of the form |
|---|---|---|
| Dual-process signal detection | `P("old" \| studied) = R + (1 − R)·P(f > c)`, `P("old" \| new) = P(f₀ > c)`; `R` is a threshold recollection probability, and `f`, `f₀` are equal-variance Gaussian familiarity values separated by `d′`. On the receiver-operating-characteristic (ROC) curve, `R` sets the y-intercept and `d′` sets the curvature | Yonelinas 1994; used in the Yonelinas et al. commentary. The equation is the standard form and is **not printed in the source** |
| Unequal-variance signal detection (the single-process rival) | `f₀ ~ N(0, 1)` for new items, `f ~ N(d′, V_old)` for old items, with `V_old > 1`. The z-transformed ROC is a line with slope `1/√V_old < 1`. Asymmetry then comes from the extra variance of old items, with no threshold term | Macmillan & Creelman 1991, as used by Fortin et al. 2004. Only `V_old > V_new = 1` is printed in the source. The slope relation is standard |
| Remember/know correction | "Know" responses are only possible when recollection fails, so `F = P(K) / (1 − P(R))`. Raw know rates underestimate familiarity | The constraint is stated in the source (Yonelinas et al.; authors' response). The correction formula is standard |
| Criterion-shift ROC validity | Points from separate bias conditions trace one ROC only if sensitivity is equal across conditions and only the criterion `c` moves. Not testable from the points without assuming a model (both sides agree). Payoff points are statistically independent, unlike the cumulative points of a rating ROC | Wixted & Squire 2008; Eichenbaum et al. 2008 (method section below) |
| z-ROC shape test | Unequal variance predicts a **linear** z-ROC. A threshold term (`R` > 0) bends it into a **U**. A significant quadratic term in z-space rejects unequal variance directly. A non-significant curvature in probability space is only a null for linearity. Curvilinear-in-probability and U-shaped-in-z can both hold at once (`R` > 0 and `d′` > 0) | Argument from Eichenbaum et al. 2008. The shape relations are standard |
| Cue direction | Recall = retrieve an item from a context cue. Recognition = retrieve the context from an item cue | Hasselmo & Wyble 1997 model, cited by Mayes et al. A "biochemical lesion" in that model disrupts recall and spares recognition, with no familiarity term at all |

---

## The two systems

| | **Familiarity ("knowing")** | **Recollection ("remembering")** |
|---|---|---|
| Anatomy (A&B) | Perirhinal cortex → magnocellular mediodorsal thalamus (inferior thalamic peduncle, not the fornix) → medial/orbital prefrontal cortex | Hippocampus/subiculum → fornix → mammillary bodies + anterior thalamic nuclei → cingulate, prefrontal cortex. Return to the temporal lobe via the cingulum |
| Cue | The item alone | The item plus its spatial/temporal context |
| Process | Automatic | Effortful |
| Retrieval onset | ~100 ms **earlier** (Hintzman response-signal intercepts) | Later |
| Neural latency | Repetition decrement at 70–80 ms in inferotemporal cortex (Miller et al. 1993, cited by Hintzman) | 140–260 ms in hippocampus (Rolls et al. 1993, cited by Hintzman) |
| Best task | Item recognition, especially two-alternative forced choice | Free recall, associative recognition, source and order judgements |
| Lesion that removes it | Perirhinal cortex (object recognition) | Hippocampus, fornix, mammillary bodies, anterior thalamic nuclei (allocentric spatial memory, object-in-place, recall) |

Most amnesias damage **both** systems, which is why recall and recognition usually fall together. A&B's claim is that the two can come apart, not that they usually do.

---

## The perirhinal familiarity code

Brown's recordings in monkey (and rat) perirhinal cortex, as summarised in the target article.

| Property | Value |
|---|---|
| Sign | A **decrement**: the response to a repeated stimulus falls. Monkey cells that *increase* on repetition occur less often than chance |
| Learning | **One trial** is enough |
| Persistence | Often survives 24 h, or hundreds of intervening stimuli |
| Specificity | Stimulus-specific. A cell that has habituated to one stimulus still responds strongly to a novel one |
| Fraction | ~20–25% of visually responsive perirhinal neurons. The rest code physical properties and do not change with repetition |
| Cell types | *Recency* cells (seen recently, regardless of how often), *familiarity* cells (seen often, regardless of how recently), *novelty* cells (first presentations only) |
| Where else | Area TE and entorhinal cortex. Medial-dorsal and paraventricular thalamic neurons also decrement, in small numbers (Fahy et al. 1993) |
| Where not | Rare in monkey and rat hippocampus. Rat c-*fos* confirms this |
| Endogenous | Present under passive viewing, and for stimulus types the animal was never trained on |

**The readout is relational.** Changing and unchanging cells are intermingled, so comparing the two gives a prior-occurrence signal that controls for stimulus drive. Population measures can therefore separate recency from familiarity.

**Eacott's dissent.** Perirhinal lesions spare small-stimulus-set match-to-sample and impair learning with many or confusable stimuli. Her reading is that perirhinal cortex *identifies objects uniquely*, and the novelty response is a by-product of building a new representation. A&B reply that mediodorsal lesions show the same set-size effect and cannot be perceptual.

---

## What the hippocampus signals: arrangement novelty, not item novelty

| Result | Reading |
|---|---|
| Rat c-*fos*, novel vs familiar objects, within-subject paired viewing: perirhinal cortex, TE and ventral lateral geniculate rise; **hippocampus does not** (Zhu et al. 1996) | Item novelty does not engage the store |
| Novel vs familiar **context**: hippocampus (CA1–4) shows a fourfold increase relative to perirhinal cortex (Zhu et al. 1997) | Context novelty does |
| Novel **rearrangement** of familiar objects: postrhinal cortex and CA1 rise, dentate gyrus and subiculum *fall* (Wan et al. 1999) | The store responds to a new configuration of known parts. Its subfields respond with opposite signs |
| Hippocampal lesions spare orienting and habituation to novel stimuli, and abolish orienting when familiar cross-modal pairs are **re-paired** (Honey et al. 1998) | Lesion version of the same result: novelty detection survives, mismatch detection does not |
| Fornix lesions impair place discrimination only when the places share elements in rearranged positions (Gaffan & Harrison 1989). Object-in-place learning needs the fornix, mammillary bodies and anterior thalamic nuclei; cingulate ablation is mild (Parker & Gaffan 1997) | The "snapshot" of a scene's arrangement is what the circuit stores |
| Large featureless test boxes make rat recognition hippocampus-dependent. Small boxes, encoded as objects, do not (Cassaday & Rawlins 1995, 1997) | Whether a stimulus is an *object* or an *array* decides which system handles it |
| Mayes et al.'s selective-hippocampal patient: normal item recognition; impaired object–location, temporal-order and face–voice recognition | The split runs between item and association, not between recognition and recall |
| Item recognition rests mainly on familiarity, associative recognition on recollection (Yonelinas 1997 ROC) | The same split, measured in healthy subjects |
| Fornix transection and perirhinal + entorhinal ablation each abolish transitive inference (`B–D`) on a five-term odour series. The deficit is total and equal for the two lesions, and the premise pairs survive both (Dusek & Eichenbaum 1997). The source sets this against the recognition literature it cites: rhinal damage impairs simple recognition, fornix damage does not | Relational expression needs the hippocampus with *both* its cortical and its subcortical connections. Recognition needs only the rhinal cortex. The fornix lesion also cut the septal cholinergic input (verified by lost hippocampal acetylcholinesterase staining), so "subcortical connection" includes a modulatory input as well as the output route. Item value survives both lesions ([[wiki/empirical-tensions.md]] T411) |

---

## The double dissociation

| Lesion (rat unless noted) | Allocentric spatial memory (T-maze alternation, radial maze, delayed non-match to position, water maze) | Object recognition (spontaneous, delayed non-match to sample) |
|---|---|---|
| Hippocampus, fornix, anterior thalamic nuclei | Impaired (largest) | Spared |
| Mammillary bodies, cingulum bundle | Impaired (smaller) | Spared |
| Same four sites, **egocentric** constant-turn task | Spared | — |
| Perirhinal cortex | Spared (Ennaceur et al.; contested by Bilkey: deficits at delays > 1 min, radial and water maze) | Impaired |
| Perirhinal + postrhinal + TE together | Spared, including radial maze with arm rotation and a 30-min delay. Some spatial tasks are **enhanced** (Bussey et al. 1999) | Impaired |
| Monkey fornix vs perirhinal (Gaffan 1994a) | Fornix: severe spatial reversal deficit. Perirhinal: none | Perirhinal: severe scene-recognition deficit. Fornix: mild |

Mumby's commentary adds a **within-subject** version (Glenn & Mumby 1996). The same rats were tested on both tasks, with the same delays and trial-unique stimuli. Hippocampal lesions impaired delayed match to place and spared object non-match; perirhinal lesions did the reverse.

---

## The hippocampal half in rats, measured with an ROC (Fortin, Wright & Eichenbaum 2004)

The matrix above scores each task as pass or fail. Fortin et al. instead estimate recollection and familiarity separately, in rats, before and after a hippocampal lesion, using the shape of the ROC.

**Design.**

| Element | Value |
|---|---|
| Task | Odour-list recognition. Rats sample 10 household scents in sand-filled cups. After a 30-min delay they get 20 test odours (10 old, 10 new) in random order. Non-match rule: dig for cereal if the odour is new; if it is old, refrain and go to an empty cup at the back of the cage |
| Bias manipulation | 5 criterion levels, one per session, set by test-cup height (4 / 6.5 / 8.5 cm, the effort cost of a "new" response) and by the payoff for each correct answer (¼ to 3 cereal pieces, "new" vs "old"). The first 4 test odours of a session let the rat settle its criterion; the other 16 are scored |
| ROC | One point per bias level. These are **criterion shifts across sessions, not confidence ratings**. Least-squares dual-process fit (Yonelinas's algorithm). `R` is the y-intercept. Familiarity is `d′` converted to a probability |
| Subjects | 12 rats, split into two groups matched on preoperative `R` and familiarity: 6 hippocampal, 6 sham |
| Lesion | Radiofrequency, 12 bilateral sites. Loss of 32–61% of hippocampal volume (mean 42%). **Subiculum**, perirhinal, postrhinal and entorhinal cortex spared. Slight damage to overlying cortex in some rats, to the optic tract in 2 and to the medial geniculate in 1 |
| Sessions | 20 before surgery and 20 after (4 per bias level), then 20 more for the controls at a 75-min delay |

**Results.**

| Group | Correct | `R` (intercept) | z-ROC slope | Curvilinear | Unequal-variance fit |
|---|---|---|---|---|---|
| Intact, before surgery (n = 12) | — | 0.40 | < 1 (`t₁₁` = −3.17) | Yes (`F` = 30.6) | `V_old` = 1.27, `d′` = 1.76 |
| Sham, 30 min | 73% | > 0 (`t₅` = 3.37) | < 1 | Yes | `V_old` = 1.33, `d′` = 1.63 |
| Hippocampal, 30 min | 66% (`t₁₀` = −2.39) | **0**: not different from 0 (`t₅` = 1.70), lower than sham (`t₁₀` = 2.13) | **= 1** (`t₅` = 0.10) | Yes (`F` = 155.5) | `V_old` = 0.97 (= `V_new`), `d′` = 1.01 |
| Sham, 75 min | 64% | > 0 (`t₅` = 2.13) | < 1 (`t₅` = −4.49) | **Less**: linear R² rises from 0.86 to 0.99 | — |

- **Familiarity unchanged by the lesion.** Estimates do not differ between groups (`t₁₀` = 0.65) and stay above 0 in both.
- **Hits fall and false alarms do not** (false alarms `F₁,₁₀` = 0.13). Take the sham ROC and remove its recollection term algebraically ("con F"). The lesioned rats' hits match that curve at every bias level.
- **No criterion shift.** Rats responded to the test cup on 46% of trials (sham) and 50% (lesion).

**What each control rules out.**

| Alternative reading | Control | Outcome |
|---|---|---|
| The lesion only weakens memory, and any weaker ROC moves toward the diagonal | Controls at a 75-min delay, with accuracy pushed **below** the lesioned group (64% vs 66%) | Weakened controls lose **curvature**, so familiarity drops, and keep the **intercept**, so recollection stays. That is the opposite of the lesion pattern. Curvature is higher in the lesioned group at 30 min than in controls at 75 min (`t₁₀` = 2.71) |
| The lesion shifts the criterion | Overall response rate | Unchanged |
| The result is an artefact of the dual-process model | Unequal-variance fit (Formalisms) | The lesion removes the extra variance of old items and leaves a one-parameter equal-variance detector. The conclusion is the same in the rival model's terms |

Two further readings in the source:

- **Familiarity forgets faster than recollection.** The ROC straightens between 30 and 75 min, matching human short-interval forgetting (Hockley 1992; Yonelinas & Levy 2002, cited).
- **Why hippocampal recognition deficits look "modest and variable".** These are the monkey and rat delayed non-match results that Position A relies on (`T407`). A severe, selective loss of recollection added to intact familiarity gives a small overall deficit. Different tasks lean on the two processes to different degrees.

**Against `T407`'s `Closes when`.**

| Requirement | Fortin et al. 2004 |
|---|---|
| Lesion confined to the hippocampal formation, subiculum included | Hippocampus only. Subiculum spared. Partial (mean 42%) |
| Histologically verified, no ischaemia | Met (radiofrequency, reconstructed sections) |
| Item **and** associative recognition in the same subjects | Item recognition only |
| Bias-corrected estimates | The ROC comes from criterion shifts induced by payoff and effort across sessions. Wixted & Squire 2008 (method section below): not shown, since accuracy constancy across the payoff/effort levels was never tested. Eichenbaum et al. 2008: per-level `d′` varies no more than in a human rating ROC, and the same levels give both shapes. Neither proposed independent test run. **Disputed, not met** |
| Outcome shape | Position B's: familiarity at control level, recollection to zero |

**(brainstorm) The strength-matched control is the instrument machine ablations lack.** An ablation that lowers accuracy and changes the shape of a hit/false-alarm curve may only be weakening the model generically. Fortin's fix carries over directly:

1. Weaken the intact model by another route (retrieval noise, added load, a longer interference interval) until its accuracy is at or below the ablated model's.
2. Sweep the decision threshold for both models and compare curve shapes.
3. Credit the ablation with removing a specific component only if the shapes differ.

Neither of the wiki's machine dissociations has this control:

- [[wiki/entities/esbn.md]]'s confidence-scalar ablation splits tasks into ones it breaks and ones it leaves untouched. Nobody has checked whether a weakening matched for accuracy would break the same tasks.
- The two-budget protocol on [[wiki/entities/perirhinal-cortex.md]] compares an ablated model only against an intact one.

**(brainstorm) A payoff-swept ROC needs no confidence output.** An agent with no confidence report can still yield an ROC. Vary the reward ratio and action cost across episodes and read off one hit/false-alarm pair per level. This is the same machinery as the bias levels here, so it inherits the same validity condition: sensitivity must not change with the payoff. The method section below gives the machine check.

---

## The hippocampal half on associative recognition (Sauvage et al. 2008)

Fortin et al. 2004 tested single items. Sauvage et al. test pairs, in a design where the two processes **compete**: a lesion can then push them in opposite directions instead of both down.

**Design.**

| Element | Value |
|---|---|
| Stimulus | A household odour (lemon, thyme, cumin) mixed into a digging medium (wood chips, beads, sand) in a cup |
| Session | 10 odour–medium pairs sampled. After a 30-min delay, 20 test pairs one at a time: 10 old and 10 **rearranged** (same odours and media, new pairings). Non-match rule: old → refrain and collect the reward at an alternate cup (hit); new → dig in the target cup |
| Why element familiarity is useless | Every odour and medium at test was sampled, so only the pairing separates old from new. The exception: if the rat **unitizes** a pair into one configuration ("lemon-scented wood chips"), familiarity can judge the pair as a single item |
| Bias manipulation | 5 levels, one per session, from target-cup size × reward ratio, 5 repetitions per level. Same family as Fortin et al. 2004: criterion shifts across sessions, not confidence ratings |
| Subjects | 7 sham, 8 hippocampal |
| Lesion | Radiofrequency, 12 bilateral sites, 38 ± 5% of hippocampus lost. Slight medial geniculate damage in 2 rats. Subiculum and rhinal cortex status not given in the clip |
| Analysis | Dual-process fit (`Ro`, `d′`), unequal-variance fit, and model-free linear vs quadratic regression on the ROC |

**Results.**

| | Sham | Hippocampal | Test |
|---|---|---|---|
| `Ro` (intercept) | 0.49 | 0.17 | `t₁₃` = 4.47, P = 0.003 |
| `d′` (familiarity) | **0.0** | **0.55** | post hoc P = 0.027 |
| Group × index interaction | — | — | `F₁,₂₆` = 25.92, P = 0.001 |
| ROC, probability space | Linear (quadratic term adds nothing: `t₆` = 1.36, P = 0.225) | Curvilinear (`t₇` = 3.05, P = 0.019) | Intercept lower in lesion group under linear and quadratic fits (all P < 0.040) |
| z-ROC | Curved (quadratic `t₆` = 3.79, P = 0.009) | Linear (`t₇` = 1.39, P = 0.209) | — |
| Correct, all bias levels | 68 ± 2% | 62 ± 1% | `t₁₃` = 1.14, P = 0.28 (as reported) |
| Fit, χ²[4] (P < 0.05 needs ≥ 9.49) | Dual-process 0.19, unequal-variance 0.29 | Dual-process 0.34, unequal-variance 0.44 | — |

- **Opposite directions.** The lesion lowers recollection and raises familiarity.
- **The rival model is not rejected on fit.** Unequal variance fits both groups acceptably and also detects a lesion deficit (`t₁₃` = 3.01, P = 0.010); dual-process is only "slightly better". The authors' case against it rests on shape: a linear probability-space ROC, and curvature and intercept moving in opposite directions, which a single strength variable cannot produce.
- **Authors' reading: compensatory unitization.** With the hippocampus damaged and perirhinal cortex intact, rats fuse the elements of each pair and judge the fused pair by familiarity. **Not shown in this experiment** (conceded). Second-hand support from the source: hippocampal damage makes rats unitize juxtaposed odour pairs, after which they fail to identify single odours drawn from different pairs (Eichenbaum 1994). In monkeys, hippocampus-limited damage *facilitates* explicit configural learning and perirhinal damage severely impairs it (Saksida et al. 2007).

**Checks on the reading.**

| Issue | Status |
|---|---|
| Accuracy test vs the reported means | 68 ± 2% vs 62 ± 1% (s.e.m., n = 7 and 8) gives `t` ≈ 6 / √(2² + 1²) ≈ 2.7 (P ≈ 0.02), not the reported `t₁₃` = 1.14. Either the error terms are not s.e.m. or the test is misreported. The "same accuracy, different strategy" claim rests on this number |
| Linearity of the control ROC | A null quadratic term at n = 7 (P = 0.225), backed by a significant z-ROC curvature (P = 0.009) |
| Bias correction | Same criterion-shift ROC as Fortin et al. 2004, so the same critique applies (Wixted & Squire 2008, method section below). Their review puts linear associative ROCs as unusual in humans. The reply counts U-shaped associative z-ROCs as the majority (59 conditions, 17 studies). Disputed (method section below) |
| Unitization | Inferred from the shape, not measured. No test of single-element memory after the lesion |

**Against `T407`'s `Closes when`.**

| Requirement | Sauvage et al. 2008 |
|---|---|
| Lesion confined to the hippocampal formation, subiculum included | Partial (38%). Subiculum not reported in the clip. Medial geniculate nicked in 2 rats |
| Histologically verified, no ischaemia | Met (radiofrequency, reconstructed extent) |
| Item **and** associative recognition in the same subjects | Associative only. Fortin et al. 2004 supply item recognition with the same lab and lesion method, but in **different rats** |
| Bias-corrected estimates | Disputed, not met, as for Fortin et al. 2004 |
| Outcome shape | Neither position as the row states them. A predicts familiarity falls with recollection; it **rises**. B predicts familiarity at control level; it rises from zero. A rise needs a familiarity source outside the hippocampus, so the result is against A and consistent with B plus a strategy shift |

**What this changes on this page.**

- **Mumby's objection is now measured** (Open problems): rats solve the task with whichever process the lesion leaves. Here the task, delay and stimuli are the same, accuracy is reported as the same, and the process differs. An accuracy score cannot see the switch.
- **The high-reuse brainstorm gets a rat measurement** (How it maps): when every element is familiar, intact rats draw nothing from familiarity (`d′` = 0).

**(brainstorm) Unitization turns an edge problem into a node problem.** In [[wiki/concepts/latent-graph-discovery.md]] terms, a rearranged pair is an unseen edge between seen nodes, and the item gate is blind to it (`T407`, Where it bites). Unitizing allocates a conjunctive node for the pair, and the item gate can then judge the pair as a seen or unseen node. So the gate's blindness to arrangements is a property of the encoder's chunking, not of the gate, and slow conjunctive learning can buy it back (cortex learns conjunctions when task contingencies force them, [[wiki/concepts/complementary-learning-systems.md]] §2). Two costs:

1. One node per pair, so the code grows with pairs, not elements.
2. A unitized pair stops being decomposable. Eichenbaum 1994's lesioned rats could not pick single odours out of their pairs.

Machine reading: a model whose relational store is ablated may keep its accuracy by chunking arrangements into item codes, and the failure then shows only on recombination transfer.

**(brainstorm) Opposite-direction moves are a stronger ablation signature than a strength-matched control.** Fortin's control needs a second, weakened model. Sauvage's design needs none. Make the two components compete (rearranged pairs make element-level match worthless unless pairs are chunked). A component-specific ablation then shows one curve parameter falling and the other rising at similar accuracy, which no single strength variable can do. Machine version: ablate the relational store, test on a recombination task where item-level match carries no information, sweep the threshold, and fit intercept and curvature. A rise in curvature flags a switch to a chunked item code. This only works if accuracy really is matched (checks above).

---

## The hippocampal half in humans: the butcher-on-the-bus test (Kirwan, Wixted & Squire 2010)

**The prediction.** If a hippocampal lesion removes recollection and spares familiarity, items that are strongly familiar should keep their high-confidence "old" rating and lose their source. So patients should show **more** high-confidence recognition without source than controls. This is the "butcher-on-the-bus" state (Mandler 1980: sure you know the man, cannot say from where). The test needs no ROC model.

**Design.**

| Element | Value |
|---|---|
| Groups | **H-25**: 5 hippocampal patients. **C-25**: 7 controls, same study conditions. **C-100**: 9 controls with a 4× longer list studied once, to match the patients' overall memory strength |
| Study | Adjective plus an indoor/outdoor cue (1 s each), 4 s to imagine a scene of that kind, then a rating of image quality. H-25 and C-25 study 25 words 3 times. C-100 studies 100 words once. Instructions: remember the words, not the cue |
| Test | 1–2 min later. Old/new on a 6-point confidence scale (1 = sure new … 6 = sure old). For items called old, a source judgement (indoor/outdoor), also on 6 points |
| Butcher-on-the-bus index | % of targets rated Old-6 with low source confidence. Second version: % of targets rated Old-6 without source recollection, after correcting source accuracy for the 50% guess rate (assumes recollection is all-or-none) |
| Lesion | Bilateral, MRI volumetry only, no histology. Hippocampal volume −33% to −49%, read as near-complete neuron loss from the histology of 2 other patients with ~40% reductions. Thought to include CA fields, dentate gyrus and subicular complex. Parahippocampal gyrus within 2 standard deviations of controls (−8% to +17%). Causes: ischaemia (kidney failure, toxic shock), unknown, drug overdose with respiratory failure (2), cardiac arrest |

**Results.**

| Measure | H-25 | C-100 | C-25 |
|---|---|---|---|
| Item `d′`, source accuracy | Impaired | Impaired, ≈ H-25 | Best (P < 0.05 vs both) |
| Old-6 targets that are correct | 0.84 | 0.91 | 0.99 |
| Foils rated Old-6 (criterion) | 0.10 ± 0.06 | — | 0.01 ± 0.01 |
| Targets rated 4–5 (weak "old") | 42.0 ± 11.7% | — | 6.3 ± 1.7% |
| Old-6 + high source confidence | Lower than C-25 | ≈ H-25 | Highest |
| **Old-6 + low source confidence (butcher-on-the-bus)** | **Not higher**: no group difference, numerically lowest with C-100 | — | Numerically highest |
| Old-6 + corrected source failure | No group difference, numerically lower than C-25 | — | Numerically highest |
| ROC fit, χ²(3): unequal variance vs dual process | 6.49 vs 6.60 | 12.84 vs 27.69 | 7.14 vs 8.34 |
| Dual-process `R` | Lowest | > H-25 (P < 0.05) | > both |
| Dual-process familiarity `d′` | < C-25 | < C-25 | Highest |

- **The criterion bias works against the authors.** Patients use a laxer Old-6 criterion (10× the false alarms). That lets weaker targets into Old-6, which should *inflate* their butcher-on-the-bus rate. It still does not rise.
- **Unequal-variance reading.** The lesion, and the long list, lower both the mean and the variance of target strength. If target strength is a sum of recollection and familiarity, both fell.
- **Authors' conclusion.** Hippocampal damage lowers familiarity as well as recollection. Their clinical impression agrees: these patients are not often in a state of full familiarity without the where or when.

**What this adds to the remember/know debate.** Instructions say "know" means sure it is old, with no source. Yet subjects mostly give "know" at low-to-medium confidence (Dunn 2004; Wixted & Stretch 2004, cited). The patients' 42% vs 6.3% of weak "old" ratings gives the same reading: a raised "know" rate in amnesia means more weak memories, not intact familiarity. This weakens the raw know-rate evidence in the Contested points table and in Yonelinas et al.'s re-analysis. It does not touch Eldridge et al.'s fMRI result on [[wiki/entities/perirhinal-cortex.md]].

**Checks on the reading.**

| Issue | Status |
|---|---|
| Against the dual-process fit itself | At matched item `d′` and source accuracy, patients have **less** `R` than the strength-matched controls (P < 0.05). Familiarity `d′` is not reported as different between them. On the authors' own second model, then, the lesion costs recollection more than a generic weakening does. That is Yonelinas et al.'s "both, recollection disproportionately", and the authors do not discuss it |
| Strength-matched control | C-100 looks like the patients on every butcher-on-the-bus measure. In rats, Fortin et al. 2004's matched control diverged from the lesion. Here, on the model-free measures, it does not |
| Null result | The core claim is a non-difference at n = 5 / 7 / 9. The direction (numerically lower in patients) is what carries it, not a test of equivalence |
| What "source" covers | One binary attribute (indoor/outdoor imagery), tested 1–2 min after study. Low source confidence does not rule out recollecting other details. The dual-process `R` does include them, and it also falls |
| Lesion | Hypoxic/ischaemic, MRI only. This is the pathology Position B blames for hidden extra-hippocampal damage (`T407`) |

**Rat ROCs, as the authors read them.** Fortin et al. 2004 and Sauvage et al. 2008 mean either that rats differ from humans here, or that the criterion-shift ROC violates the assumptions of ROC analysis (Wixted & Squire 2008, method section below).

**Against `T407`'s `Closes when`.**

| Requirement | Kirwan et al. 2010 |
|---|---|
| Lesion confined to the hippocampal formation, subiculum included | Subicular complex thought to be included. Parahippocampal volume normal. Extra-hippocampal damage below MRI resolution is not excluded |
| Histologically verified, no ischaemia | **Not met.** MRI only. All causes are hypoxic/ischaemic or unknown |
| Item **and** associative recognition in the same subjects | Item recognition plus source (context) memory in the same subjects. Source is a context judgement, not old vs rearranged pairs |
| Bias-corrected estimates | Confidence-rating ROC, the standard human method. Plus a model-free index whose known bias goes against the conclusion |
| Outcome shape | Position A's: familiarity falls with recollection. The qualifier is the dual-process check above: `R` falls more than a strength-matched weakening predicts |

**(brainstorm) The butcher-on-the-bus rate is an ablation readout that needs no curve fit.** For a model with a store and an item gate: ablate the store, then count the items rated "old" with top confidence whose bound attribute is read at chance. A separate gate (Position B) predicts that this count **rises** after the ablation. A gate that is the store's own key match ([[wiki/concepts/key-value-memory.md]]) predicts that it stays the same or falls. Two controls carry over from this paper:

1. A strength-matched arm (a larger study set, as C-100 has).
2. A record of the high-confidence false-alarm rate. A laxer threshold inflates the count, so a null at a laxer threshold is the stronger null.

It complements Sauvage's opposite-direction signature: that one needs a task on which the two components compete, this one needs only one bound attribute per item.

---

## The method question: is a payoff-shifted ROC bias-corrected? (Wixted & Squire 2008; Eichenbaum et al. 2008)

Critique of the odour procedure behind Fortin et al. 2004 and Sauvage et al. 2008, from Position A's lab (`T407`), then the reply from the authors of both studies (Eichenbaum, Sauvage, Fortin & Yonelinas 2008, subsection below).

**The validity condition.** An ROC built from separate bias conditions is valid only if sensitivity (e.g. `d′`) is the **same at every bias level**, so that only the criterion moves. Whether it is cannot be read from the hit/false-alarm pairs without assuming a model. Memory, modulated by bias, and a non-memory factor (motivation, attention) give the same points. Testing it needs an assay independent of the ROC.

**Why the rat ROCs draw suspicion: base rates.**

| Claim | Source's evidence |
|---|---|
| Linear old/new ROCs are near-absent | From 1958 to 2007, across words, pictures, faces; young, old and amnesic subjects; rats, pigeons and humans; and delay, study-time and list-length manipulations: none until the odour procedure |
| Weak memory gives a **symmetric curvilinear** ROC, however strength is lowered | Every other study of retention interval finds a curvilinear ROC at long delays. Fortin's controls instead **straightened** at 75 min. The symmetric curvilinear shape is what Fortin's *lesioned* rats showed at 30 min |
| Associative ROCs are curvilinear | A review of 13 associative-recognition studies fits curvilinear better than linear, plus 6 new ROCs, all curvilinear. The 2 labs whose early reports suggested linear associative ROCs have since reported 15 more, all curvilinear. So Sauvage's linear control ROC is "less exceptional" than Fortin's, but still unusual |
| The rival model has no process estimates | Unequal-variance signal detection accepts that two processes contribute. It cannot separate them from an ROC: it returns strength and variance, and strength is a joint function of both. It cannot produce a linear ROC |

**Variables that changed with bias level in the odour procedure.**

| Variable | How it varied | Prior evidence that it moves accuracy, not only bias | Caveat (source's own) |
|---|---|---|---|
| Differential outcomes | Correct "old" and correct "new" paid different amounts (e.g. 3 pieces in a shallow cup vs ¼ piece in a deep cup) | Differential outcomes effect: delayed matching-to-sample improves when each sample predicts its own reward, including unequal reward **probabilities** (1.0 vs 0.2). One study finds a gain even when the outcome is not predictable at sample time | The classic effect needs the outcome to be predictable at sample. In the odour procedure the bias condition is revealed only after the list |
| Reward accessibility (effort) | The 2 most liberal conditions put the "new" reward at the bottom of a deep cup | Making an animal work harder for reward changes accuracy. Proposed route: a deep cup lowers the rat's willingness to sample the test odour carefully, so it goes to the easier cup | In both rat studies, the controls' 2 deep-cup points lie **closer to the chance diagonal** than the other 3. Eyeballed from the figures; no test reported |
| Total reward per session | Food earned for correct answers was much higher in some conditions | A signalled large reward raises delayed matching accuracy over a small one (motivation at test) | — |

General caveat from the source: those studies use a few stimuli repeated over many sessions, whereas the odour task uses a new 10-odour list per session, so none of them shows which variable acted here. The claim is only that unequated variables known to move accuracy elsewhere were not held constant across bias levels. The same requirement applies to human bias-manipulated ROCs.

**The inference runs both ways (patient Jon).** A bilateral hippocampal patient tested on pictures gave the first linear old/new ROC in the human literature. Read with the rats' dual-process model, that means recollection-only responding: the hippocampal lesion removed **familiarity** and spared recollection, the opposite of Fortin and Sauvage. That study's authors read the linear ROC as an idiosyncratic strategy for weak memory, i.e. an artefact. Wixted & Squire propose the same reading for the rat ROCs. Jon is one of the three developmental cases of Vargha-Khadem et al. 1997 (Clinical anchors; identification is general knowledge, not in the clip).

**Two proposed tests.**

1. **Base-rate bias.** Equal reward for correct "old" and "new"; move the criterion by test composition instead (80% old / 20% new for a liberal criterion, the reverse for a conservative one). If the ROC is still linear, it reflects memory, though the rat/human difference stays unexplained.
2. **Accuracy check inside the existing procedure.** Hold the bias fixed and vary only one factor. Both cups deep vs both shallow; both rewards small vs both large. If accuracy changes, that factor must be equated across bias levels before an ROC is built.

**Checks on the critique.**

| Issue | Status |
|---|---|
| Evidence that accuracy varied | None measured. The deep-cup observation is visual; the mechanisms come from other procedures, which the source concedes are dissimilar |
| Same procedure, both shapes | Under the same five bias conditions, Fortin's controls gave a curvilinear ROC at 30 min and a linear one at 75 min, and Sauvage's lesioned rats a curvilinear one (sections above). A confound fixed to the bias levels would have to interact with delay and lesion to produce this. The critique does not address it. The reply makes this its main argument (subsection below) |
| Base-rate claims | From the critics' camp. Citations are stripped in the clip, so the counts (13 + 6, 15) cannot be traced here |
| Reach | Only the payoff/effort ROCs (Fortin, Sauvage). The confidence ROCs of Kirwan et al. 2010 and of Bowles et al. 2007 ([[wiki/entities/perirhinal-cortex.md]]) are outside it, although the base-rate argument (linear ROCs are rare and suspect) also bears on NB's straightened ROC |

### The reply (Eichenbaum, Sauvage, Fortin & Yonelinas 2008)

Authors' framing: unequal variance cannot produce a linear ROC, so its proponents must find an artefact. The authors fit both models, and dual process fit better in both studies.

**Point by point.**

| Critique | Reply | Reply's evidence |
|---|---|---|
| Linear ROCs are near-absent | The count uses probability-space linearity, which rests on failing to find curvature (a null). The direct test is a significant **U-shape in z-space** (Formalisms) | Associative recognition review: 59 conditions from 17 studies, a large majority U-shaped in z-space (word pairs, location, list membership). Linear ROCs also reported in humans at long delays. Citations stripped |
| Payoff bias manipulation is unusual and suspect | Standard since early signal detection; visual detection with payoffs gave curvilinear ROCs | Review quote: payoff points are statistically independent, so a separate-session procedure suits testing theoretical assumptions; ratings are preferred only for efficiency |
| Valid only if `d′` is equal at every bias level | Per-level `d′` needs a model, and the requirement holds only inside unequal variance: circular | Computed per-level `d′` under unequal variance anyway. Five "variation scores" per ROC (per-level `d′` − overall `d′`), compared by unpaired *t*-tests with the critics' own 1-h human control ROC: all P > 0.05 |
| — (percent correct) | Percent correct varies along any **asymmetric** ROC at constant sensitivity, so equal percent correct is not required | Rat ranges 8–13 points, linear and curvilinear ROCs alike. A human 1-h ROC from Wixted's lab: 69–85% (16 points) |
| Differential outcomes effect | Not applicable | The effect needs hundreds of repetitions of fixed stimulus–response–reward combinations. Here each sample is shown once and rewarded equally, and the differential reward comes only **after** the single test response. In the study cited for "not predictable at sample", the "sample" is the first element of a pair whose full pairing is consistently rewarded |
| — (direction) | The effect predicts the opposite of the data | Percent correct is **lower** at bias level 1 (most differential reward, right side of the ROC) than at level 5 (equal reward, left side) |
| Payoff, effort, total reward | None explains the shapes | Identical contingencies give curvilinear (controls, items, 30 min) and linear (controls, items, 75 min; controls, pairs) ROCs. Shape follows memory demand (delay, items vs pairs), as dual process predicts |
| Base-rate test; fixed-cup / fixed-reward accuracy test | Not run. The authors "appreciate" the suggestion and cite precedent for payoffs instead | — |

**Checks on the reply.**

| Issue | Status |
|---|---|
| Circularity | Concedes what the critique already said: sensitivity constancy is not testable from the points without a model. The critique's remedy was an **independent assay** (the two tests). The reply runs neither |
| Variation-score test | In a rating ROC all points come from the same trials, so sensitivity is equal across criteria by construction, and per-level `d′` scatter there is model misfit plus noise. The test asks whether the rat scatter exceeds that floor. It is a null at n = 6 / 7–8 rats per group against a different species and method, not an equivalence test, and it does not single out the 2 deep-cup levels |
| Percent-correct range | Tu quoque. By the reply's own argument percent correct is not a constancy measure, so a smaller range shows nothing about sensitivity |
| Bias level 1's lower accuracy | Level 1 is the most differential payoff, which the critique pairs with the deep "new" cup at the liberal end (method section above). Lower accuracy there is what ROC asymmetry predicts, and also what the critique's **effort** mechanism predicts. It refutes the differential outcomes effect only |
| Differential outcomes effect | Settled for this procedure. The critique's own caveat already conceded that the outcome is not predictable at sample |
| Same contingencies, both shapes | The strongest point. A confound fixed to the bias levels cannot alone set the shape. A confound whose effect grows as memory weakens also fails, by the wiki's comparison (not the reply's): lesioned rats at 66% gave a curvilinear ROC and 75-min controls at 64% a linear one under identical contingencies |
| Base-rate disputes | Both sides cite reviews whose citations are stripped. The associative counts can both hold: curvilinear in probability space (critique) and U-shaped in z-space (reply) are compatible under dual process (Formalisms). The long-delay claims conflict directly: curvilinear "in every other study" (critique) vs linear in humans (reply), untraceable here |

**Against `T407`'s `Closes when`.** The bias-corrected clause stays **disputed, not met** for both rat studies. The exchange ends with the critique's confounds unshown and the reply's defences indirect: a null `d′`-scatter comparison and the same-contingency shape change. Neither independent test has been run.

**(brainstorm) The two camps measure different shape statistics, so a machine ROC should report both.** Report probability-space curvature (with its confidence interval, not only a null) **and** the z-space quadratic term. A U-shape in z rejects a single Gaussian strength readout. Curvature in probability space rejects a pure threshold readout. A model with both a graded match and a thresholded retrieval should show both; an ablation of either component should remove exactly one.

**(brainstorm) A payoff sweep on an agent can change how much evidence it gathers.** The deep-cup mechanism is an information-sampling one: when one response is costly, the animal samples the stimulus less carefully. An RL agent with a learned sampling policy (recurrent steps, glimpses, retrieval calls) can do the same, so its sensitivity can drift with the payoff. Rules for a machine ROC:

| Readout available | Bias sweep | Confound present? |
|---|---|---|
| Exposed scalar (match score, logit) | Move the threshold on the scalar after the fact | No. One forward pass per item; sensitivity is fixed by construction |
| Policy only, fixed compute | Sweep payoff or base rate across episodes | Possible if each payoff level is trained in, since the encoder can then differ per level. Freeze the encoder, or sweep base rate |
| Policy with adaptive compute or sampling | Sweep **base rate** at equal payoff (test 1), and log compute or samples per bias level | Yes for payoff sweeps. Compute or samples that change with bias level mean sensitivity changed |

The logged-compute check is the machine form of Wixted & Squire's independent assay: it measures the non-memory factor directly, which the rat procedure could not.

---

## Clinical anchors

| Case or group | Pattern |
|---|---|
| 112 amnesics in 11 aetiologies on Warrington's Recognition Memory Test (Aggleton & Shaw 1996) | Three groups scored at age norms: hypoxic hippocampal, fornix, and selective diencephalic |
| Colloid-cyst surgery, 10 patients (authors' response) | Only the 3 with **bilateral** fornix interruption had severe new-learning deficits. Their recognition was disproportionately spared |
| The same 3, Recognition Memory Test given twice in a row | The fornix deficit **grows** on the second pass, when every stimulus is familiar |
| Mammillary-region case BJ (Dusoir et al. 1990) | Permanent recall deficit; normal delayed match-to-sample on abstract patterns, where other amnesics with matched recall scores failed. Further detail (Vann & Aggleton 2004): immediate recall often normal, delayed recall impaired (Wechsler Delayed Memory Index 56), recognition within normal limits on many tests, retrograde memory largely intact, impaired at detecting moved items in a picture |
| Mammillary-region tumours (Vann & Aggleton 2004, reviewing; Kapur et al. 1998) | Delayed recall worst; recall worse than recognition; **source and context judgements impaired**. Two cases with mammillary bodies obliterated and little thalamic damage: mild to moderate recall deficits, recognition largely intact, "not amnesia" |
| Anterior thalamic infarct (Schnider et al. 1996) | Recognition marred by false positives; normal with nonsense words and designs, where context cannot help |
| Three developmental hippocampal cases (Vargha-Khadem et al. 1997) | Episodic amnesia with relatively preserved recognition and near-normal semantic learning |
| Patient Jon, one of those three (Wixted & Squire 2008, citing an ROC study; method section above) | The first linear old/new ROC in the human literature, for pictures. Read with the dual-process model, recollection-only responding, i.e. familiarity lost after a hippocampal lesion. Its own authors read it as a weak-memory strategy artefact |
| Five hypoxic/ischaemic hippocampal patients, MRI-only lesion estimate (Kirwan et al. 2010; section above) | High-confidence recognition without source is **not** more common than in controls. Familiarity and recollection both fall. On the dual-process fit, recollection falls more than in strength-matched controls |
| Patient EP (Hamann & Squire 1997) | Chance recognition with intact priming. Familiarity is therefore not priming |
| Thalamic infarct at the internal medullary lamina, sparing mediodorsal, anterior nuclei and mammillothalamic tract (Witter & Van der Werf) | The reverse: impaired face recognition, spared visual association learning |
| Patient NB: left anterior temporal resection taking part of perirhinal and entorhinal cortex, hippocampus spared (Bowles et al. 2007; detail on [[wiki/entities/perirhinal-cortex.md]]) | The cortical reverse case. Familiarity impaired, recollection normal or above, overall recognition normal, across remember/know, ROC and a 400 vs 2,000 ms response deadline. Her ROC turns more linear, the shape a threshold-only recollection predicts |

---

## Contested points

| Claim | Challenger | Evidence | A&B's reply |
|---|---|---|---|
| Hippocampal damage spares item recognition | Zola & Squire | 6 of 7 monkey studies with lesions limited to the hippocampus find recognition deficits. CA1-only patients RB and GD are impaired. Severity grows with the number of medial-temporal structures damaged | Ischaemia brings hidden pathology (the ischaemic group's published 10-min score is 61%, not 68.1%). Neurotoxic lesions show no deficit at 40 min (Murray & Mishkin 1998). Amnesics are impaired at 40 s, and no monkey hippocampectomy reproduces that |
| Remember and know are independent | Knowlton | Over one week, 29% of items move from remember to know and 10% the other way. Her conclusion: know is redundant with remember | Know is mathematically constrained by remember, so conversion rates cannot test independence |
| Recognition has two processes | Pickering | In 6 yes/no studies, a familiarity-only model fits ROCs better than a dual-process model, and neither fits acceptably. Two-alternative forced-choice data fit worse | Unresolved; more studies needed |
| Amnesia spares familiarity | Yonelinas et al. | Re-analysis with bias correction (remember/know, process dissociation, ROC) converges: amnesics lose both, and recollection disproportionately | Consistent with the model, since most amnesics have both systems damaged |
| The split is by **attribute**, not process | Kesner; Knowlton; Mumby | The hippocampus does familiarity and recollection for space, perirhinal cortex does both for objects | Combined perirhinal + postrhinal lesions spare spatial memory although that cortex receives spatial input. Cytoarchitecture differs: convergent columns in ventral temporal cortex, divergence in the hippocampus. Later (Bowles et al. 2007): with content fixed (words) and process varied, a perirhinal/entorhinal resection separates familiarity from recollection, which an attribute split does not predict |
| The thalamic leg is the mediodorsal nucleus | Witter & Van der Werf; Mair et al.; Parker | Perirhinal → mediodorsal fibres are sparse. Perirhinal cortex projects massively to midline/intralaminar nuclei. Mediodorsal deficits look prefrontal | Partly conceded: prefrontal interactions "may prove to be partly at the expense of" the perirhinal–mediodorsal link |
| Familiarity is fluency (priming) | Mayes et al. | Parsimony | Rejected. Hintzman: changing study modality leaves the recognition intercept unchanged, so exact perceptual repetition is not what recognition reads |

---

## How it maps to model components

| Signal | Machine reading |
|---|---|
| Perirhinal repetition decrement | A **one-shot, item-level novelty scalar** computed on the encoder's own representation, with no binding. It persists across hundreds of intervening items and is specific to each item |
| Hippocampal arrangement response | A **mismatch signal on associations**: known parts in an unexpected configuration |
| Recollection | An associative read of the store that returns the item's bindings (context, location, order) |
| Familiarity's earlier onset | A cheap gate available before any value is read, the role [[wiki/concepts/key-value-memory.md]] assigns to key matching |

**(brainstorm) Node novelty and edge novelty are two different update triggers, and every machine novelty signal merges them.** In [[wiki/concepts/latent-graph-discovery.md]] terms, perirhinal cortex reports an **unseen node** and the hippocampus reports an **unseen arrangement of seen nodes**. Each calls for a different write: allocate a node, or revise an edge. A system with one novelty signal (prediction error, count-based curiosity, a reconstruction loss) cannot tell "a new thing" from "familiar things in a new configuration". The c-*fos*, Honey and Cassaday results say the brain keeps the two on separate populations and lesions them separately. The buildable version is two detectors: a per-item habituation trace on the encoder's output, and a mismatch on the store's predicted bindings. Their disagreement then chooses the write. Nothing in the wiki builds either one as a routing signal.

**(brainstorm) Familiarity fails in high-reuse regimes, which is where reasoning tasks live.** The fornix group's deficit grew when the Recognition Memory Test was repeated and every stimulus became familiar. Owen & Butler's fornix-lesioned monkeys were likewise worse with repeated stimuli. Once all candidates are familiar, familiarity carries no information, and only recollection (which context this item was in) can discriminate. Abstract-reasoning benchmarks draw on small, heavily reused vocabularies (the same colours, shapes and tokens in every problem). A model that answers "did this occur?" by a match score will therefore saturate exactly there. Its retrieval needs a context-bound read, not a stronger match. Rat measurement (Sauvage et al. 2008, above): on rearranged pairs of familiar elements, intact rats' familiarity estimate is `d′` = 0. The one escape is unitizing each arrangement into a new item, which hippocampal-lesioned rats appear to take.

**(brainstorm) The two signals arrive in the order a controller needs them.** Familiarity becomes available ~100 ms before contextual detail. That is the timing for a "should I retrieve?" gate ahead of an expensive retrieval. Under Position B of `T407`, the gate is computed by a module *outside* the store, so it survives the store's failure and could supervise it. Under Position A, it is the store's own key match and fails with it.

---

## Open problems

- **No recording separates the two streams' cargo.** The decomposition rests on lesion double dissociations and on c-*fos*, a coarse activity marker. Bures & Fenton argue the c-*fos* decrement could be habituation, not recognition.
- **Recognition in animals cannot be assigned to a process.** Mumby: rats may solve delayed non-match to sample by whichever strategy their lesion leaves. A&B concede that no independent test shows when an animal is using recollection. Fortin et al. 2004 (section above) are a first attempt: an ROC with an intercept in rats, which a hippocampal lesion removes. Whether criterion shifts induced by payoff license the process reading is contested: Wixted & Squire 2008 name three unequated variables (differential payoff, effort, total reward) and two tests, neither run (method section below). The reply (Eichenbaum et al. 2008) disposes of the differential outcomes effect and shows the same bias levels giving both shapes, but runs neither test. Sauvage et al. 2008 turn Mumby's objection into a result: on associative recognition, lesioned rats reach similar reported accuracy by familiarity where controls use recollection. The accuracy test does not reproduce from the reported means (section above). Kirwan et al. 2010 add the species question: the same lesion question in humans, measured with confidence ROCs, gives Position A's shape. Either rats differ, or the criterion-shift ROC is not valid.
- **Unitization is inferred, never measured.** The compensatory-chunking reading of Sauvage et al. 2008 needs a test of single-element memory in the same lesioned rats. A unitized code predicts that it fails.
- **Episodic memory has no rat assay.** Clayton & Dickinson 1998's what–where–when test exists for scrub jays only. Rat "recollection" results are spatial or scene results, and Burwell & Eichenbaum, Bures & Fenton, and Whishaw all object to treating space as a proxy for episodes.
- **The human perirhinal boundary is uncertain** (Graham & Hodges), so human perirhinal cases cannot yet test the familiarity half. Bowles et al. 2007 use a volumetric protocol and find one case. The resection is partial and unilateral and also takes amygdala, temporal pole and entorhinal cortex, so it cannot say which of perirhinal or entorhinal cortex carries the signal.
- **The thalamic leg of familiarity is unassigned**: mediodorsal, midline/intralaminar, or mediodorsal acting through prefrontal cortex.

---

## Connections

- **[[wiki/entities/anterior-thalamic-nuclei.md]]** — the thalamic node of the recollection system. A&B's 1999 reformulation put these nuclei at the core of anterograde amnesia, and their lesions reproduce the hippocampal profile: allocentric spatial and object-in-place deficits with object recognition spared.
- **[[wiki/entities/mediodorsal-thalamus.md]]** — the proposed thalamic node of the familiarity system. Its neurons decrement on repetition and its lesions impair recognition for large stimulus sets as perirhinal lesions do, but the perirhinal input is sparse, and A&B partly concede that its role runs through prefrontal cortex.
- **[[wiki/entities/hippocampal-diencephalic-cingulate-network.md]]** — the anatomy of the recollection system traced edge by edge. The 1999 "extended hippocampal system" is this network's fornix-borne diencephalic route, picked out because it carries the store's output to the diencephalon.
- **[[wiki/concepts/key-value-memory.md]]** — the computational reading of familiarity as a key match that completes before any value is read. Hintzman's ~100 ms earlier recognition intercept is the timing evidence for it. `T407` asks whether that key belongs to the store or to a separate cortical module. Kirwan et al. 2010's patients lose the match along with the store, which is the in-store reading's prediction.
- **[[wiki/entities/esbn.md]]** — the same split produced by ablating one scalar: without the per-row confidence, tasks that need *how well* a memory matched fail and tasks that need *which* row matched survive. That is the familiarity/recollection pattern inside one store, which is Position A's shape.
- **[[wiki/entities/bb-model.md]]** — the recollection half run as a model: removing the head-direction input to its frame-conversion bank abolishes recollection and leaves perirhinal recognition intact, which is the 1999 prediction for a Papez-circuit lesion.
- **[[wiki/concepts/complementary-learning-systems.md]]** — the two-store account this page splits further. CLS's fast store does recollection, but A&B put familiarity in a third place: neither the fast store nor the slow neocortical learner, but a perirhinal item code learned in one trial. Sauvage et al. 2008 add a route between them: without the hippocampus, cortex appears to unitize element pairs so that the item code can judge arrangements, which is CLS's slow conjunctive learning used as a fallback.
- **[[wiki/concepts/hippocampal-indexing-theory.md]]** — its behavioural ledger has the same dissociation in rat form: hippocampal damage leaves novelty preference intact and removes object–context and object–location binding. An index that holds no content matches recollection's job and leaves familiarity to cortex.
- **[[wiki/entities/nucleus-reuniens.md]]** — a candidate thalamic node for familiarity. Witter & Van der Werf report that perirhinal cortex projects massively to reuniens and the central medial nucleus and only sparsely to mediodorsal, and they report a familiarity deficit from a midline/intralaminar infarct.
- **[[wiki/entities/posterior-cingulate-cortex.md]]** — places the split on cortex: the dorsal subregion supports item recognition and familiarity, the ventral one autobiographical recall and recollection, so the two signals stay separate past the thalamus.
- **[[wiki/entities/hippocampal-prefrontal-channel.md]]** — the prefrontal side of the split: prefrontal damage spares familiarity-based recognition and impairs recollection-based retrieval. A&B add that prefrontal cortex receives both signals and that its role in recognition is likely underestimated.
- **[[wiki/entities/mammillary-bodies.md]]** — the recollection route's one-way stage. The human cases with damage centred there (B.J., N.A., tumours) lose delayed recall and source/context judgements and keep recognition and pre-injury memory: the dual-process prediction for this route. They cannot say which of the two mammillary systems carries the recall deficit.
- **[[wiki/concepts/latent-graph-discovery.md]]** — the node/edge reading: perirhinal cortex flags unseen items (nodes), and the hippocampus flags familiar items in an unseen arrangement (edges). These are two different triggers for revising a discovered graph, and machine novelty signals do not separate them.
- **[[wiki/entities/perirhinal-cortex.md]]** — the familiarity module specified on its own: one-trial, >24 h, ~75 ms decrement in ~25% of anterior inferior temporal neurons and <~1% of hippocampal ones, plus the 2001 additions this page lacks — the c-*fos* single-item vs arrangement double dissociation and Eldridge et al.'s fMRI result that a "know" response is not a weaker hippocampal "remember" (Brown & Aggleton 2001). It is also the candidate unitizer behind Sauvage et al. 2008's familiarity rise after hippocampal damage.
- **[[wiki/entities/hippocampal-formation.md]]** — the hub that assigns this page's recollection route to the formation's diencephalic exit and its familiarity route to outside the structure (`T407`), in one table of operations per stage.
- **[[wiki/concepts/source-monitoring.md]]** — the elaboration this page's dual-process form needs according to Johnson et al. 1993: recollection is graded, not the threshold `R` of the formalism table, and it includes interpreting what is retrieved. Source judgements need more differentiated information than old/new and arrive later in a response-signal design, consistent with familiarity's earlier onset here, and recognition can be near perfect with source at chance.
