# Relational Integration

**Relational integration: forming one conclusion from several relations that must be held apart at the same time.**

> **Provenance (split, 2026-11-20).** Every section below **Evidence** was moved verbatim from [[wiki/entities/lateral-frontoparietal-network.md]], which keeps the node table, the intrinsic network and its coupling, development, evolution, comparative behaviour and the provenance note for every source. In the moved text, "this page", "above" and "below" were written for that page: a bold section name or table not found here (**The task test**, **The interposed system's wiring**, **Development**, **Evolution**, the node table) is there.

---

## Evidence

| Section | Source | Evidence type | Registry rows |
|---|---|---|---|
| **The quantitative map** | Hobeika et al. 2016 | Coordinate meta-analysis of imaging studies | `T338`, `G21` |
| **The gradient *inside* the integrator, and the response-count control** | Wendelken, Chung & Bunge 2012 | fMRI activation and β-series connectivity | `T338`, `G21`, `T289` |
| **Matrix problems are not analogies** | Hobeika et al. 2016 | Meta-analytic subtraction | `T335` |
| **Inside the matrix format: the step at two relations** | Christoff et al. 2001 | fMRI activation, duration-modelled | `T335`, `T336`, `T338` |
| **Across formats in one session** | Krawczyk 2011 | fMRI activation, two tasks in one session | `T332`, `T335`, `T330`, `T336`, `T338` |
| **The causal test** | Urbanski et al. 2016 | Lesion-symptom mapping and tract disconnection | `T336`, `T289` |
| **The 247-patient test** | Mole et al. 2025 | Graph lesion-deficit mapping | `T336`, `T335`, `T412` |
| **The dissociation that matters most** | Wendelken et al. 2008a, 2008b; five second-hand designs | fMRI activation, crossed designs | none |
| **Compare vs complete** | Wendelken et al. 2008b | fMRI activation, 2 × 2 design | `T335`, `T330`, `T338` |
| **Four-term analogies hand over the mapping** | Holyoak & Monti 2021 | Review; second-hand imaging and stimulation | `T335`, `T330` |
| **Relation codes move with the task** | Chiang et al. 2021; Wang, Hsieh & Bunge 2021; Alfred et al. 2020 (second-hand) | Multivariate pattern analysis | none |
| **Rival accounts of RLPFC** | Holyoak & Monti 2021 | Review | none |
| **Transitive inference with the premises on screen** | Wendelken & Bunge 2010 | fMRI activation and β-series connectivity | `T334`, `T338`, `T336`, `G21` |
| **The focal-lesion test of verbal transitive inference** | Waechter et al. 2013 | Focal-lesion group study | `T412`, `G73` |
| **The four subprocesses** | Parsons & Davies 2022 | Review | `T330` |
| **At the network level, the default-mode network is a cost** | Hammer et al. 2019 | Multivariate fMRI, individual differences | none |
| **What this does and does not decide for a model** | The sources above; Chau et al. 2025 | Synthesis | `G21`, `T336`, `T412`, `T289` |

---

## The quantitative map: one domain-general node with domain-oriented flanks

Hobeika et al. 2016. Cluster-forming threshold `p < 0.001` uncorrected, cluster-level `p < 0.05`, 1000 permutations; contrast maps at `p < 0.05` uncorrected, ≥100 voxels, 10,000 permutations.

| Map | Peak clusters |
|---|---|
| **Global** (analogy + matrix, 27 experiments) | Left rostral inferior frontal sulcus/gyrus **BA 10** (5192 mm³, ALE 0.034, MNI −48/44/−8, **FWE-corrected**) extending to BA 47/45/46 and left insula; right posterior IFG/MFG BA 9/44 (FWE); right insula BA 13 (FWE); bilateral MFG BA 9; medial SFG/cingulate BA 6/32; bilateral superior parietal BA 7; left inferior parietal BA 40; bilateral posterior MFG/SFS BA 6 |
| **Semantic analogy** | A **left-lateral prefrontal** network only: rostrolateral IFG/MFG BA 10/47 and BA 46 (primary), posterior IFG BA 44, SFG BA 9 and BA 8, bilateral caudate head |
| **Visuospatial analogy** | Left rostrolateral IFS/IFG BA 10/47/46 (primary), right MFG BA 9, right anterior insula, cerebellum |
| **Matrix problems** | A large **bilateral** fronto-parietal network, 8 clusters: bilateral parietal BA 7/40 and precuneus BA 7/31 (largest), bilateral posterior IFS BA 6/44/9 with right predominance, posterior SFS BA 6/8, bilateral medial PFC, right anterior insula, left cingulate BA 32 |

**The left rostrolateral region of interest.** Semantic and visuospatial analogy maps overlap in one cluster — the rostral end of the left inferior frontal sulcus, BA 10 — and it is the cluster that survives voxel-level family-wise-error correction in the global map. The **right** rostrolateral cortex is not significant in either domain map. This upgrades the page's central claim from convergence-across-terms (Neurosynth, weak) to convergence-across-experiments with a coordinate and an effect: `n = 27` studies, and the same voxels appear whether the relation is *nose:smell :: mouth:taste* or a change of shape and size.

**Domain is carried by flanking regions on a dorsoventral axis, not by the integrator.** The subtraction maps place the two content feeds on opposite sides of the shared cluster:

| Contrast | Region | Reading |
|---|---|---|
| Semantic > visuospatial | Left anterior IFG **BA 47**, *ventral and posterior* to the shared cluster; plus left rostromedial BA 10 and left IFS BA 46 | Controlled semantic retrieval and selection — the VLPFC node above ([[wiki/concepts/controlled-semantic-cognition.md]]) |
| Visuospatial > semantic | Left anterior MFG **BA 10**, *dorsal* to the shared cluster; plus bilateral posterolateral PFC, left SPL/IPL/intraparietal sulcus, right fusiform BA 37 | Spatial-relation formation, spatial attention, and visual imagery of the schema |

**Why this is the architecturally interesting half.** The integrator is *not* re-instantiated per domain; what changes is which posterior/ventral store fans into it. (The within-subject primary for this axis, Wendelken et al. 2012 below, finds the same dorsoventral ordering *inside* left RLPFC and reads it as a non-uniform cell distribution rather than a fixed shared head — `T338`.) That is `G21`'s switchable fan-in composer, measured: one fixed second-order site, content-specific afferents, and the domain difference living entirely in the afferents. The authors' own conclusion is the same — "the connectivity of this region with domain-oriented regions has a crucial role." A machine reading `(brainstorm)`: a single shared relational head over per-modality encoders should reproduce the whole pattern, and the ablation that tests it is per-domain — remove the semantic encoder and visuospatial analogy should survive, remove the head and neither should.

**The three networks the global map decomposes into.** Fronto-parietal control (DLPFC + posterior parietal), **salience** (anterior insula + posterior IFG + anterior cingulate), and **dorsal attention** (posterior SFS/frontal eye fields, premotor, SPL). The insula is bilateral and FWE-significant on the right — an unexpected node for a reasoning network, and the one this page's three-node account has no term for at all ([[wiki/entities/salience-network.md]]). Under the switching account the salience network would be what *hands control* to the fronto-parietal system and suppresses the default-mode network for the duration of the analogy, which is the mechanism behind the negative default-mode/accuracy correlation reported below. *The primary below does not support that mechanism.* Inside one analogy task, left anterior insula is **less** active at 3 cued features than at 1, and right anterior insula activity predicts *worse* accuracy at 1 feature. So the putative switch is least active at the load where default suppression is deepest and matters most (Hammer et al. 2019).

---

## The gradient *inside* the integrator, and the response-count control

> **Provenance (sixth ingest).** Wendelken, Chung & Bunge 2012, *Rostrolateral prefrontal cortex: domain-general or domain-sensitive?*, Human Brain Mapping 33(8):1952–1963, doi:10.1002/hbm.21336 (`raw/wendelken-2012-rlpfc-domain-general-or-domain-sensitive.md`). The primary for the two claims this page has been citing second-hand — the second-order > first-order contrast at identical displays, and the task-dependent RLPFC coupling that `G21`'s switchable fan-in rests on. `n = 23` healthy adults, event-related fMRI, relational matching in two content domains, plus a β-series functional-connectivity analysis seeded on the overlap cluster. It adds the within-subject version of Hobeika's dorsoventral axis and opens `T338`.

**The design fix, which is the reason this study is the primary and not one more activation report.** Earlier versions of the relational matching task asked for **one** response on first-order trials ("is there a match on the top *or* bottom pair?"), so a subject could answer without inspecting both pairs — and any second-order > first-order effect could be *number of relations processed* rather than joint consideration. Here first-order trials required **two** judgments and **two** button presses, second-order trials **one** of each:

| | First-order (SEM1 / VIS1) | Second-order (SEM2 / VIS2) |
|---|---|---|
| Relations inspected | 2 | 2 |
| Judgments / responses | **2** | **1** |
| Chance | 25% | 50% |
| Accuracy | no difference between orders (`F₁,₂₂ < 1`) | — |
| Response time | — | **slower** (`F₁,₂₂ = 12.2`, `P = 0.002`) |

So the contrast holds relation *count* fixed and runs the response count **against** the effect. It is the cleanest available test that RLPFC is driven by the need to consider two relations **jointly** rather than by considering more of them — and it explains the otherwise odd ROI result below, where inferior parietal and ventrolateral cortex go the *other* way.

**Whole brain.** Collapsed across domains, the only clusters surviving family-wise-error correction are **left RLPFC** (BA 10/11/47, MNI −42/54/−3, `T = 8.09`, 373 voxels) and **left IPS** (BA 40/7). Right RLPFC appears at 45/51/−12 but at 15 voxels. Bilateral DLPFC, dorsomedial prefrontal and bilateral SPL are present subthreshold. Anterior medial prefrontal and posterior cingulate — the default-mode nodes — **deactivate**, which is the same sign as the negative default-mode/accuracy relation reported below. Run separately, `SEM2 > SEM1` and `VIS2 > VIS1` each survive correction in left RLPFC and left IPS and nowhere else, with matching BOLD timecourses.

**The gradient.** Activation overlap between the two domains inside left RLPFC is large — semantic engagement extends well dorsal, visuospatial well ventral — but the **peaks are systematically offset**. Measured per subject, transverse to the orientation of the anterior middle frontal gyrus:

| Comparison | Effect | Where |
|---|---|---|
| Visuospatial vs semantic **integration** peak (`VIS2>VIS1` vs `SEM2>SEM1`) | `F₁,₂₁ = 9.1`, `P = 0.007`; visuospatial **dorsal** to semantic in almost every subject | left anterior MFG only |
| Same, second-order **vs baseline** | `F₁,₂₁ = 4.5`, `P < 0.05` | left anterior MFG only |
| Same, **first-order** vs baseline | `F < 1` — **no effect** | — |
| Right anterior MFG; left and right posterior MFG | no effect of domain on peak position, any contrast | — |
| Interaction `(SEM2−SEM1) > (VIS2−VIS1)` whole-brain | **no voxels anywhere** (and the equivalent-power main effect is robust, so not a power null) | — |

Three things are load-bearing there. The offset is **within-subject and within-region**, not a comparison of study coordinates as in Hobeika et al. 2016 — and it runs in the *same direction*, visuospatial dorsal, semantic ventral, which upgrades that axis from a between-study subtraction to a replicated topography. It is **specific to the second-order contrast**: first-order processing of the same stimuli in the same voxels shows no domain topography, so the gradient is a property of the integration operation, not of the stimuli entering it. And it is **specific to left anterior MFG** — the one region with the strongest integration effect is also the only one with the gradient.

**The region-of-interest ANOVA (hemisphere × integration × domain), and the two asymmetries in it.**

| Region | Integration (2nd > 1st) | Domain (VIS > SEM) | Domain × integration | Domain × hemisphere (L:SEM, R:VIS) |
|---|---|---|---|---|
| **RLPFC** | `P < .001` | — | `P = 0.02` | **—** |
| VLPFC | **first > second** (`P = 0.02`) | — | — | `P = 0.006` |
| DLPFC | — | — | `P = 0.008` | `P = 0.03` |
| SPL | `P = 0.07` | `P = 0.002` | `P = 0.07` | — |
| IPL | **first > second** | VIS > SEM | — | — |

RLPFC is the **only** region with a main effect of integration, and the parietal ROIs are the only ones with a main effect of domain — the three-node division of labour at the top of this page, measured in one design. The first asymmetry: VLPFC and DLPFC carry the familiar **left-right** verbal/non-verbal split and RLPFC does **not** — so the integrator's domain organisation is dorsoventral where its inputs' is lateralised, and the two axes are independent. The second: IPL and VLPFC are higher for *first*-order trials, which is the response-count control showing up as a sign flip and is the strongest evidence on this page that the first-order store's load variable is the number of relations *judged*, not the difficulty of the trial.

**A third difficulty reversal, free from the design.** The semantic task was harder than the visuospatial task on both measures (accuracy `F₁,₂₂ = 47.0`, RT `F₁,₂₂ = 47.1`, both `P < 0.001`) — yet the integration effect in RLPFC and DLPFC is **larger for the easier visuospatial task** (`domain × integration`, `P = 0.02` and `P = 0.008`). Difficulty and integration demand are ordered oppositely across domains here, in the same subjects, without anyone designing for it. Added as a third arm to `I36` on [[wiki/concepts/certification-instruments.md]].

**The connectivity, which is the part `G21` uses.** β-series correlation, seed = the 177-voxel intersection of the `SEM2>SEM1` and `VIS2>VIS1` clusters:

| Contrast | Coupled region | Threshold |
|---|---|---|
| Across all trials | left IPS (strongest non-frontal), lateral PFC, medial frontal gyrus, middle temporal gyrus — i.e. the fronto-parietal control network (Vincent et al. 2008) | `P < 0.001` unc. |
| `SEM2 > VIS2` | **left MTG** (−60/−30/−3, 17 voxels) and midline SFG (6/57/30, 27 voxels) | `P < 0.001` unc. |
| `VIS2 > SEM2` | right DLPFC (54/36/21, 10 voxels) — **nothing at `P < 0.001`** | `P < 0.005` unc. |

One seed, one subject group, two content domains, and the seed's partners change with the content. That is the switchable fan-in stated as a measurement rather than inferred from a meta-analysis, and it is the mechanism `T289` Position B names. Two discounts: the visuospatial arm survives only at a relaxed threshold and at 10 voxels, and the authors' own explanation for the asymmetry is that *both* tasks are visuospatial while only one is semantic — so the clean result is the semantic one. Note also that the semantic partner is **left MTG**, which [[wiki/concepts/controlled-semantic-cognition.md]] identifies as the semantic-control adapter and which this page previously recorded as absent from the relational set: it is absent from the *co-activation* map and present in the *connectivity* map, which is exactly what an adapter recruited on demand should look like.

**What the authors conclude, and why it is not what this page previously said.** Their proposal is that RLPFC neurons are domain-general **in principle** and domain-sensitive **by the provenance of their inputs** — ventral cells with privileged access to first-order semantic content in VLPFC, dorsal cells with privileged access to visuospatial content in the superior frontal sulcus and nearby DLPFC. That is a claim about the *distribution of cells inside the integrator*, and this page's Hobeika section states the flatter version — "the integrator is *not* re-instantiated per domain; what changes is which posterior store fans into it." Both cannot be fully right about the machine: one says a shared head with routed inputs, the other says a tiled family of heads each with a fixed input set. Opened as **`T338`**.

---

## Matrix problems are not analogies, at least not to this network

The sharpest result on this page for anyone scoring a machine. Holding domain constant at *visuospatial*, four-term analogy and `3×3` matrix problems dissociate:

| Direction | What comes out |
|---|---|
| **Visuospatial analogy > matrix** | The left rostrolateral cluster (BA 10, extending 9/45/46), in the same location as the analogy-general region of interest — **and one cerebellar cluster. Nothing else.** |
| **Matrix > visuospatial analogy** | Bilateral posterior/dorsolateral PFC (BA 6/44/9, right-predominant), posterior SFS (BA 6/8), medial PFC (BA 9/32), left IPL/SPL (BA 7), right precuneus (BA 7/19/31), postcentral gyrus (BA 2/3), plus a *medial* left rostral BA 10 cluster distinct from the analogy region |

So the region that is present in **every** analogy contrast and causally required for analogy is the region matrix problems do not recruit; and what matrix problems add is the attention and executive control machinery. The proposed functional split inside the left frontal pole — a **ventral** site at the end of the inferior frontal sulcus for analogy, a **medial** site at the end of the superior frontal sulcus for matrix-format relational reasoning — is the authors' own and flagged by them as weak, since the medial cluster appears only in the subtraction and not in the matrix task map itself.

**This is opened as `T335`, at `L0-INSTR`,** because it puts the wiki's whole matrix-format benchmark stack ([[wiki/entities/raven.md]], [[wiki/entities/pgm.md]], [[wiki/entities/arc-agi.md]]) on a construct that the only quantitative neural comparison says is not the analogy construct. The source names three confounds that could dissolve it, and the first is serious: **response mode is collinear with format**. All but two matrix studies used forced-choice completion, all but four analogy studies used evaluation — and Wendelken et al. 2008b already showed left rostrolateral cortex engaged by *evaluating* an analogy and not by *completing* one, with format held constant. *(Corrected from the primary: this reproduces only the **rostrolateral half** of the dissociation. Completion does not recruit medial prefrontal cortex — medial BA 10 is deactivated in every condition and merely less so under completion — and the control-network half goes the **other** way: evaluation, the analogy-typical mode, recruits right DLPFC, premotor and superior parietal cortex more than completion does, while in the meta-analysis the completion-typical matrix format is the one that recruits them. The material is verbal, not visuospatial. See **Compare vs complete** below.)* The other two: matrix items display more terms, so visuospatial load is higher; and more terms means more relations to integrate, which is the fronto-parietal control network's own load variable. **The discriminating experiment is cheap and unrun** — cross format with response mode on matched material.

> **The machine-side version is cheaper still `(brainstorm)`.** Train a solver on one format and test transfer to the other, both directions, against within-format transfer as the baseline. Under Position A the two formats are one construct and transfer should be near-free; under Position B a matrix-trained solver should be missing precisely the second-order comparison step. No wiki benchmark reports cross-format transfer, and [[wiki/entities/pgm.md]] — which declares its held-out abstractions — could run it without new items.

### Inside the matrix format: the step at two relations

Christoff et al. 2001 (primary). Format held fixed (visuospatial `3×3` matrix, forced-choice completion); only the number of relations that must be considered *simultaneously* varies. 0-relational: no change across cells. 1-relational: change along rows **or** columns. 2-relational: change along both, so the answer needs the two relations integrated (Halford's levels).

| Level | Accuracy | RT (correct, s) | Increment vs previous level |
|---|---|---|---|
| 0-relational | 99.6% | 2.78 | — |
| 1-relational | 96.7% | 4.19 | +1.41 s, −2.9 pts |
| 2-relational | 85.0% | 5.66 | +1.47 s, −11.7 pts |

**The design's lever: equal duration increments, unequal process increments.** 1 vs 0 and 2 vs 1 add the same time, but only 2 vs 1 adds integration. Primary model: each trial's canonical HRF convolved with a boxcar of that trial's RT, so a region only shows a contrast if its response exceeds what longer processing predicts.

| Contrast / analysis | Prefrontal | Elsewhere |
|---|---|---|
| 1 vs 0, RT-convolved HRF | **None**, even at `p < .01` | Two premotor clusters approaching significance |
| 2 vs 1, RT-convolved HRF | Left RLPFC (MFG BA 10, Talairach −34/50/9, PFC-mask corrected), left IFG/precentral (BA 44/6, corrected), right DLPFC (BA 46, BA 9); right RLPFC joins at `p < .01` | **Bilateral caudate head** (`Z = 4.62` left, `4.35` right); nothing posterior |
| 1 vs 0 and 2 vs 1, fixed 16 s HRF | 2 vs 1 only: left DLPFC (BA 46), left RLPFC (BA 10), bilateral IFG (BA 44/6), cingulate BA 32 | Extrastriate (BA 19), left superior parietal lobule (BA 7), right thalamus, in **both** contrasts |
| Anatomical ROI, all trials | Main effect in left BA 10–MFG (`F₂,₁₈ = 4.26`), right BA 10–MFG (`6.25`), trends in right BA 46 and BA 9; 2 > 1 = 0 in each. No effect in the other 25 PFC ROIs | — |
| Anatomical ROI, **RT-matched** (36 correct triplets, one per level, mean RT 4.05–4.07 s, counterbalanced trial history) | **Left BA 10–MFG only** keeps 2 > 1 and 2 > 0, 1 = 0. Right BA 10: 2 > 1 only. Right BA 9: none. Right BA 46: 0 > 2, the reverse of the prediction | — |

Readings, by grade:

- **Posterior activation follows duration; prefrontal activation exceeds it.** Extrastriate and superior parietal effects appear under the fixed HRF and vanish once duration is modelled, and they appear for 1 vs 0 as well as 2 vs 1. The authors read them as longer engagement of shared processes (visual inspection, attention). Caveat from the source: the method assumes BOLD is linear in duration, which fails below ~3 s, and ~35% of responses fell under 3 s.
- **A step, not a ramp.** PFC is flat from 0 to 1 relation and rises from 1 to 2. Kroger et al. 2002 (0–4 relations, second-hand above) is the parametric extension. `(brainstorm)` A per-relation cost would predict a ramp from 0 to 1, so the step is what an integration operation that switches on at width `2` predicts ([[wiki/concepts/abstraction-graph.md]], Width).
- **Hemisphere, under difficulty matching.** Only the left rostrolateral effect survives RT matching; the right DLPFC and right RLPFC effects do not, so they track difficulty as well as relations. The authors flag that RT-matched 0- and 2-relational trials are atypical of their type and that power is low (36 trials per level). This bears on `T336`, below.
- **Location: dorsal, not ventral.** The peak sits in middle frontal gyrus at `z = +9` (−31/45/10 as Wendelken et al. 2008b re-uses it). That is dorsal to the meta-analytic analogy cluster (MNI −48/44/−8) and the lesion cluster (−31/51/−3), and it is one of the seven "Raven" peaks at `z = 6–23` in **Compare vs complete**. So the integration demand in a completion-mode matrix task does recruit lateral BA 10, at the dorsal end of the gradient `T338` measures. This bears on `T335`: the matrix format has an integrator site, and a format subtraction would cancel it.
- **Striatum.** The caudate head is the one non-prefrontal structure whose response rises with relational complexity beyond duration. Dagher et al. 1999 (Tower of London) report the same pair, PFC and caudate, as the only regions tracking complexity (second-hand). The authors cite frontostriatal loops (Alexander et al. 1986) and caudate-lesion reasoning deficits (second-hand). See [[wiki/entities/basal-ganglia.md]].

`(brainstorm)` **For a model.** Equal-increment levels make a duration-residualised probe: build three item levels whose compute cost rises in equal steps (halting steps, tokens) while only the top step adds a joint constraint. Then regress each component's activity on cost and test the residual. A component that steps only at the top level is an integrator; one that follows cost is shared machinery. Exported as `I36`'s fourth arm on [[wiki/concepts/certification-instruments.md]].

### Across formats in one session: an additive caudal→rostral series

Krawczyk 2011 (primary). Same 20 subjects, same session, two tasks. Both use a true/false **verification** response, so response mode is held fixed across format.

**Task 1: visuospatial series.** Three frames left to right, four shapes per frame. One, two or three shapes change (rotation, revolution, multiplication, size increase). Judge whether every change completes across the frames. In "false" items, one changed shape reverts to its start position. 32 problems per level, 5 s per trial, block design.

| Relations | Accuracy / RT | Right-frontal regions above baseline (`p < .005` unc., ≥10 voxels, prefrontal mask) |
|---|---|---|
| 1 | Highest / fastest | Premotor cortex (PMC, MNI 40/0/66) only |
| 2 | Lower / slower (all pairwise differences significant) | PMC + dorsolateral prefrontal cortex (DLPFC, 48/32/43) + inferior frontal gyrus (IFG, 60/26/32) |
| 3 | Lowest / slowest | PMC + DLPFC + IFG + **RLPFC (42/53/21)** |

Parametric 1 → 2 → 3 increase, whole brain (FDR (false discovery rate) `p < .05`): bilateral IFG, middle frontal gyrus, cingulate sulcus, **intraparietal sulcus**, middle occipital gyrus, and left posterior orbital gyrus.

**Task 2: picture four-term analogy, read out in the four Task-1 ROIs.** `A:B` shown (4 s), then `C` (6 s, the inference phase), then a candidate `D` (4 s, response). Two controls keep `A`, `B` and `C` and change only the instruction: judge `D` against `C` on perceptual similarity, or on semantic association. Neither control needs the `A:B` relation.

| ROI | Analogy > perceptual control | Analogy > semantic control |
|---|---|---|
| RLPFC | All three phases: encoding `t₁₉ = 2.80`, inference `3.13`, response `2.92` | Marginal, each phase `p = .07` |
| IFG | Encoding `2.13`, inference `2.34`; response marginal (`2.00`) | Not reported as significant |
| DLPFC | Marginal: inference `2.03`, response `1.85` | — |
| PMC | None, any phase | None |

Behaviour runs **against** the activation: analogy items are answered faster than both controls (`F₂,₅₄ = 3.66`) and more accurately than the perceptual control (`F₂,₅₄ = 3.55`).

Readings, by grade:

- **Additive, caudal→rostral recruitment with relation count.** Regions are added as load rises and the lower ones stay active. The authors read this as a hierarchy of prefrontal regions with RLPFC on top, *against* a single integration region. Caveat: "absent at level `k`" is a per-level vs-baseline null at an uncorrected threshold. No region × level interaction is reported, and RT and accuracy are not controlled (block design). It is the same activation-ordering criterion as `T332` Position A, now on a relation-count axis instead of a policy-order axis ([[wiki/concepts/policy-abstraction-hierarchy.md]]).
- **RLPFC enters at 3 relations, not 2.** This conflicts on its face with Christoff et al. 2001's step at 2 (above). The source flags the difference itself. **Count is not width:** each changing shape here can be checked on its own, so a 3-relation item is a conjunction of three independent checks. The authors concede that a sequential strategy (check one relation, hold the result, go on) fits the data as well as integration does, and would make the manipulation a working-memory load. Christoff's 2-relational matrix cell is fixed only by both relations jointly. Two positions, no registry row:

  | | Claim | Consistent with |
  |---|---|---|
  | A | RLPFC responds to the number of held relational results once that number is large enough, whether or not they must be integrated | This task at 3; the parametric intraparietal sulcus effect (the store's count variable, node table above) |
  | B | RLPFC responds only to joint integration; Krawczyk's 3-relation items recruit it because subjects chunk or coordinate several held results | Wendelken et al. 2008a (RLPFC does not separate 7 from 4 items); Coetzee & Monti 2018 (working-memory load alone does not recruit it, second-hand) |

  `(brainstorm)` The discriminating item set is cheap: hold the count at 3 and cross *independent* changes (each shape checkable alone) with *coupled* ones (the third shape's state determined by the other two). Under A RLPFC does not move; under B it does. The same crossing runs on a model ([[wiki/concepts/abstraction-graph.md]], Width).
- **Shared ROIs across formats, at fixed response mode.** Right RLPFC and IFG, defined by a visuospatial series task, separate picture analogy from perceptual matching in the same subjects. This bears on `T335`. But the series task is a 1 × 3 progression, not a `3×3` matrix. Against the semantic control the effect is only marginal, so semantic retrieval of a relation may carry part of it.
- **No phase selectivity.** RLPFC and IFG separate analogy from the perceptual control at encoding (only `A:B` on screen), at inference and at response. The authors read this as a temporally extended role across preparation, inference and verification. Their own alternative is maintaining `A:B` in working memory, which the design cannot rule out. DLPFC is marginal and late, and the authors' discussion places it at verification only. That matches the order of Qiu et al. 2008's ERP components (rostral BA 10 at 900–1200 ms, dorsal BA 9 at 2000–2500 ms) only loosely. This bears on `T330`.
- **Right hemisphere, dorsal site.** All four ROIs are right-frontal, and the RLPFC peak sits at `z = +21`. That is dorsal, like Christoff's and the other "Raven" peaks, and contralateral to the left ventral analogy cluster (MNI −48/44/−8). This bears on `T336` and `T338`. Only right-hemisphere ROIs were carried to the analogy task, so the left homologue was never tested on it.
- **Premotor cortex is the floor.** PMC is active at 1 relation and does not separate analogy from either control at any phase. The authors read it as a general, low-order role. Its site is the 1st-order band of [[wiki/concepts/policy-abstraction-hierarchy.md]] (dorsal premotor), contralateral.

`(brainstorm)` **For a model.** Two probes. (1) **Recruitment order:** sweep relation count and record which components join and in what order. An additive series in which lower components stay active is a stack. A single component whose activity ramps is a monolith. (2) **Phase profile:** if a candidate integrator is already active while only the source pair is shown, before any target exists, it is holding or pre-computing the source relation, not mapping. The probe is free in any staged-input analogy harness.

---

## The causal test: a 0.33 cc lesion site, and what it does *not* impair

> **Provenance (fourth ingest).** Urbanski, Bréchemier, Garcin, Bendetowicz, Thiebaut de Schotten, Foulon, Rosso, Clarençon, Dupont, Pradat-Diehl, Levy & Volle 2016, *Reasoning by analogy requires the left frontal pole: lesion-deficit mapping and clinical implications*, Brain, doi:10.1093/brain/aww072 (`raw/urbanski-2016-left-frontal-pole-analogy.md`). The paper the three ingests above cite second-hand for "causally required"; same lab as Hobeika et al. 2016. `n = 27` chronic (> 2 months) single focal frontal lesions of mixed aetiology (haemorrhage, tumour excision, epilepsy surgery) against 54 age- and education-matched controls; voxel-based lesion-symptom mapping (VLSM, Brunner–Munzel, permutation family-wise-error corrected, voxels with ≥ 3 lesions only), tract-disconnection analysis, and receiver-operating-characteristic analysis. The lesion set covers 74% of the frontal lobes and nothing outside them, so parietal and temporal *necessity* is untestable in this design.

**The task is the page's `I38` and `I36` designs run as a lesion study.** A source set on the left, two target sets on the right; choose the target that matches the source **on the relation among its elements** (Analogy) or **on a perceptual attribute** (Match) — same stimuli, same format, same response mode, 11.5 s deadline. Six geometric/mathematical schemas (proportion, subtraction, addition, mirroring, symmetry, progression) applied to identity, size, number, brightness or texture, with the schema-irrelevant features varied between source and target to block perceptual matching. Crossed with whether the schema is supplied:

| | Schema stated in the instruction | Schema must be found |
|---|---|---|
| **Relational** | AnalogyApply (48 trials) | AnalogyFind (48) |
| **Perceptual** | MatchApply (28) | MatchFind (28) |

| Reading | Result |
|---|---|
| VLSM on **Analogy** accuracy | One left rostral prefrontal cluster, MNI **−31/51/−3**, `z = 3.48`, **0.33 cc**, Brodmann area 47/10, at the rostral junction of superior and middle frontal gyri extending into *pars triangularis*; two smaller clusters at −34/41/3 and orbitofrontal −30/41/−10 |
| VLSM on the **Analogy index** (`(analogy − match)/mean`) | MNI **−35/48/9**, 1.57 cc, BA 10/47/45/46 — not fully overlapping the above but sharing BA 10/47 |
| VLSM on **Match** accuracy | **No significant voxel anywhere** |
| Find index (Find − Apply) in cluster patients vs the rest | **n.s.** |
| Cross index (cross- − intra-dimensional) | **n.s.** |
| Executive battery (Frontal Assessment Battery, Stroop, lexical and semantic fluency, Mini-Mental State Examination), age, education, lesion volume, lesion delay | **n.s.** between analogy-impaired and analogy-preserved groups; semantic knowledge preserved group-wide |
| Lesions of the analogy-**preserved** patients | Overlap in **right** prefrontal cortex |

**(1) The integrator is necessary, and the specificity is a double contrast.** Cluster patients are worse than the other patients on Analogy and not on Match (significant group difference on the index), and the whole-brain map for Match is empty. Region × task, not region alone — which is what distinguishes a required component from a region that a hard task happens to load. The coordinate sits ~2 cm dorsomedial to Hobeika et al. 2016's meta-analytic analogy-general peak (−48/44/−8); both are left BA 10/47, and no result here separates them.

**(2) The site is a convergence hub, and the *number* of severed afferents is the load-bearing variable.** Disconnection of the left inferior fronto-occipital fasciculus (occipital feed), uncinate fasciculus (temporal feed), fronto-marginal tract and anterior thalamic radiation each predicted an analogy deficit; **no right-hemisphere tract did**, in either task. The graded version is the stronger result: the number of severed tracts *that connect to the VLSM cluster* correlates with analogy accuracy (`rs = −0.553`, `P = 0.003`) and with the analogy index (`rs = −0.416`), while the number of severed tracts *not* connecting to it correlates with neither — although it does correlate with lesion volume (`rs = 0.693`), which is the control that makes the first correlation mean something. The authors' reading, and it is the architecturally useful one: this small site is critical because several converging tracts must be **conjointly** cut to produce the deficit — a Geschwind-style disconnection at a fan-in point, not a locally stored function. That is `T289` Position B's *afferent diversity* mechanism with a dose-response curve attached, and it is the first one in the wiki.

**(3) The deficit is invisible to every standard executive test.** Impaired and preserved groups are indistinguishable on the whole battery including the Stroop interference effect, which also removes the inhibition account of analogy failure (Morrison et al. 2004; Krawczyk et al. 2008) — response inhibition maps to right and medial frontal cortex, not here. Second reference measurement for `I37`, and a stronger one than the first because both arms are quantitative and matched.

**(4) It breaks the Find/Apply assignment this page carries, using the same task and the same lab.** The subprocess section above assigns schema induction to inferior frontal sulcus on a Find > Apply contrast (Aichelburg et al. 2016). In the lesion data the rostrolateral patients are impaired **equally** on Find and Apply, and equally on cross- and intra-dimensional trials. So the region is required even when the schema is handed to the subject *in words* and the only remaining demand is applying it across two sets: what is lost is **relational matching/integration**, not inference, not schema induction, not remote mapping. The null is underpowered (`n = 5` contributed to the cluster) and the cross-dimensional trend runs in the expected direction, so this bounds rather than refutes.

> **The null lands on a reconciliation the wiki records as untested.** [[wiki/entities/lateral-frontal-pole.md]] carries Chau et al. 2025's proposal that Mole et al. 2025's contrary *right*-frontal analogy result is explained by that task requiring analogy **identification** rather than **application**, with only the latter needing the frontopolar transform. Urbanski is the within-study version of that manipulation and it comes back flat. Identify/apply is not Find/Apply, so this is not a refutation — but the one region × manipulation interaction available to support the reconciliation is absent, and the same study finds right-frontal lesions in the analogy-*preserved* group and no right-hemisphere tract effect.

**The clinical short version is a difference score, and that is why it beats the accuracy score.** 28 AnalogyFind + 28 MatchFind trials, ~15 min, item reliability (Spearman–Brown) 0.761. Discriminating anatomically-defined left rostrolateral damage (`y > 44`, `x < −25`; 7 of 27 patients): AnalogyFind accuracy `AUC = 0.925`, **Analogy index `AUC = 0.954`**, MatchFind accuracy `AUC = 0.707` (n.s.). At index `< −33%` (control mean − 1.5 SD): sensitivity 85.7%, specificity 90–95%. Exported as `I39` on [[wiki/concepts/certification-instruments.md]] — the contrast against a matched non-relational control is a better localiser than the relational score itself, on the same trials.

---

## The 247-patient test: a right frontal network, and no parietal necessity

Mole et al. 2025. The design answers two of this page's own open problems — the frontal-only coverage of Urbanski et al. 2016, and the absence of any causal evidence for the IPL node — and returns the opposite hemisphere for the first question and a null for the second.

**Sample and method.** 247 unilateral focal lesions (tumour or stroke), of which 176 have ≥70% of the lesion inside frontal (`n = 102`; left 47 / right 55) or posterior (`n = 74`; left 32 / right 42) territory, against 81 controls matched on age, sex, education and National Adult Reading Test score. Imaging in 237. Lesion volume does not differ between frontal and posterior or between left and right frontal groups, and does not correlate with any score. Anatomy is inferred by **graph lesion-deficit mapping**: the brain is a graph whose nodes are anatomical loci and whose edges index shared damage, deficit and nuisance structure, and a *layered* non-parametric Bayesian stochastic block model separates communities shaped by the behaviour from communities shaped by the incidental spatial structure of lesions. Reported as entropy against a null model — ART 515,399 vs 776,413 nats, DRT 476,362 vs 725,748, RAPM 451,868 vs 699,072.

**The two tasks.**

| Test | Structure | Control |
|---|---|---|
| **Analogical Reasoning Test (ART)** — explicitly *inspired by Urbanski et al. 2016* | 24 items: a source set of coloured numbers on the left, two target sets on the right; pick the target following the same abstract rule. Rules **Progression** (numerical value, colour intensity or size increases/decreases) and **Odd-one-out**; half **intra-dimensional** (rule on the same feature in source and target), half **cross-dimensional** | 12-item Perceptual Matching Baseline: same stimuli, same layout, "looks most similar" |
| **Deductive Reasoning Test (DRT)** — entirely verbal | 24 three-sentence relational syllogisms, valid/invalid balanced; **18 determinate**, **6 indeterminate** (premises fix no ordering: *Chris > Helen, Chris > Dorothy, therefore Helen > Dorothy?*) | — |

| Reading | Result |
|---|---|
| Perceptual Matching Baseline | **No group difference anywhere** (all ≥96%) |
| ART overall | Frontal 67.79 < Posterior 77.38 and controls 79.40 (both `P < 0.001`); **Right frontal 63.19 < Left frontal 73.19** (`P < 0.05`) |
| ART by rule | **Odd-one-out: right-lateralised** (R 57.25 vs L 71.29, `P < 0.01`). **Progression: frontal but not lateralised** (R 69.14 vs L 75.22, n.s.) |
| ART by feature | Colour and size right-lateralised (both `P < 0.01`); numerical value frontal but not lateralised |
| ART by dimensionality | Cross-dimensional harder than intra-dimensional in *every* group, and right frontal < left frontal on **both** (`P < 0.05`) — so the laterality is not a difficulty effect |
| DRT overall | Frontal 71.67 < controls 82.79 (`P < 0.01`); left vs right frontal **n.s.** |
| DRT by determinacy | **Indeterminate: right-lateralised** (R 48.39 vs L 65.58, `P < 0.05`; frontal 55.89 < posterior 70.56 and controls 76.06). **Determinate: frontal but not lateralised** (frontal 76.69 < controls 84.79) |
| RAPM | Frontal < posterior and controls; **right frontal < left frontal** (`P < 0.05`), replicated in the 65 newly recruited patients (right `n = 14`, 5.64 ± 2.10; left `n = 10`, 7.30 ± 2.50) |
| Inferred networks | **ART**: right middle and inferior frontal gyri, hierarchy dominated by **caudal middle frontal gyrus**. **DRT**: right frontal, more **rostral** and more distributed, inferior + superior frontal gyri. **RAPM**: a still more extensive right frontal network dominated by **superior frontal gyrus**. Only remote node in any of the three: right dorsal postcentral gyrus (ART, RAPM) |
| Same-cohort positive control | **S fluency**: left dorsal superior and middle frontal gyri. **Stroop**: extensive left frontal centred on inferior frontal gyrus. Behaviourally, left frontal patients are worse than right on both |

**(1) The laterality is the result, and the same-cohort control is what makes it hard to dismiss.** A right-lateralised finding in a lesion series is normally attributable to lesion coverage: the left effects were there and the sample could not see them. Two tasks run in the *same* patients recover strongly left-lateralised networks in the expected places, which converts an argument about sampling into a measurement. This generalises past neuroanatomy and is exported as `I40` on [[wiki/concepts/certification-instruments.md]] — an absence claim needs a positive control *in the direction being denied*, measured on the same instrument and the same population.

**(2) It contradicts this page's central coordinate head-on, and `T336` is the row.** The ART is modelled on Urbanski's task; Urbanski's 0.33 cc necessary cluster is in the **left** frontal pole, no right-hemisphere tract disconnection predicted any deficit there, and the analogy-*preserved* patients' lesions overlapped in **right** prefrontal cortex. Hobeika's meta-analytic peak is left and the right rostrolateral homologue is not significant in either content domain. The three exculpations one reaches for first are all closed by the sources: not task format (same design family), not verbal lateralisation (the right network is recovered on the *entirely verbal* DRT), not difficulty (right < left on easy and hard trials alike). What is open is method — mass-univariate VLSM at `n = 27` against stochastic block modelling at `n = 247`, never run through one pipeline — and score definition: Urbanski's localiser is the **analogy − match difference index** (`I39`), and Mole reports raw accuracy with the matched control used only as a group-level null. See `T336`.

**(3) The parietal node has causal evidence at last, and it is negative.** Posterior patients (`n = 74`, including 32 left) are unimpaired on ART and on DRT overall, and the block model gives posterior cortex a minimal contribution to all three tasks. This page assigns IPL/IPS the **first-order relation store** — the representation the frontopolar integrator is supposed to compare — on activation evidence that scales with relation count. Necessity does not follow: on this test, the store is not required for the relational decision. Two readings, and the wiki cannot choose between them yet: either the first-order representation is reconstructible elsewhere (which would make the parietal signal a readout rather than the content, [[wiki/concepts/constitutive-vs-enabling.md]]), or these two tasks hold too few relations to load it — the ART compares two sets on one rule, and `I36`'s load arm is not run here. Note this null is also a **frontal** finding in disguise: it is the same null that refutes the multiple-demand and parieto-frontal-integration accounts, which are the only two theories on this page that predicted a posterior contribution at all.

**(4) Analogy, deduction and fluid intelligence come out of one network, at three scales.** ART, DRT and RAPM all map right frontal, with the extent ordered ART (caudal, focal) ⊂ DRT (rostral, distributed) ⊂ RAPM (most extensive, superior-frontal-dominated). At the resolution of *necessity* rather than activation, the Cattell–Horn–Carroll claim that reasoning abilities are the substance of `Gf` is supported and the analogy/matrix dissociation this page reports from activation data (`T335`) is not reproduced. The two results are not formally incompatible — a shared necessary network is compatible with a dissociating activation profile, and the sources use different tasks, different formats and different evidence types — but any account of `T335` now has to explain why lesions do not separate what activation does.

**(5) The authors' proposed common process is a capacity claim, not a binding claim, and it is the page's only rival to the integrator account.** Odd-one-out and indeterminate deduction are the two right-lateralised conditions; their shared property, per the authors, is that the rule is novel and **several representations must be actively maintained in parallel** — the Odd-one-out rule has to be applied to source and target set simultaneously, and an indeterminate premise pair yields two independent relations that cannot be collapsed onto one linear ordering. Progression items and determinate syllogisms both admit a single sequential structure and are the two non-lateralised conditions. This explicitly rejects Prado et al.'s visuospatial-continuum account, which predicts the *opposite* determinacy split; it partly agrees with Goel et al.'s right-frontal-for-indeterminate claim while denying its left-frontal-for-determinate half.

> **`(brainstorm)` — why a builder should take this seriously even if `T336` resolves against Position B.** The wiki's frontopolar story is *convergence*: a small site where many afferents meet, whose damage grades with fan-in. Mole's story is *parallel occupancy*: how many novel, mutually irreducible representations can be held live at once. These make opposite architectural predictions under scaling. A convergence bottleneck degrades with the number of **sources**; a parallel-occupancy limit degrades with the number of **simultaneous incomparable structures** at fixed source count. Both are cheap to sweep separately in a model and no wiki architecture reports either. The discriminating item already exists in the task set: an indeterminate premise pair holds exactly two relations from exactly one content feed.

---

## The dissociation that matters most: relational demand is not difficulty

Second-order problems are almost always harder than first-order ones, so any second-order > first-order contrast is confounded with effort. Two designs break the confound in **opposite directions**, and RLPFC follows relations both times:

| Design | Difficulty ordering | Relational ordering | RLPFC | DLPFC |
|---|---|---|---|---|
| Working memory: hold **4 items**, **7 items**, or **4 items + 3 relations** (arrows: "Q comes before Z") — Wendelken et al. 2008a | 7 items > 4 items + 3 relations > 4 items | 4+3 relations > both item-only loads | Higher for 4 items + 3 relations than for 7 items; **does not distinguish 7 from 4** | Scales monotonically with load |
| Propositional analogy, 2 × 2: relation cue (named term vs example pair) × task (**compare** two relations vs **complete** one) — Wendelken et al. 2008b, *corrected from the primary* | Set by the **cue** factor only: example 4.8 s vs term 4.0 s; compare = complete in response time; accuracy 82–84% in all four cells (`F < 1`) | Set by the **task** factor: compare requires a relation-between-relations, complete requires transferring one relation and generating a filler | Follows the **task** factor (compare > complete) and ignores the cue factor (`F < 1`) | No effect of either factor (the functional DLPFC ROI, `F < 1`) |

**Why this is the page's most exportable content.** It is a **crossed design**: relational demand high / difficulty low, and difficulty high / relational demand low, in the same subjects with the same stimuli. *(Corrected: the second row is an **orthogonal** design rather than a reversal — difficulty and relational demand sit on different factors of one 2 × 2, so each can be read with the other held fixed; and DLPFC does not scale with difficulty there. See the section below.)* It converts "does this system integrate relations?" from an unanswerable question about an internal state into a two-cell contrast on any effort-like read-out. Recorded as `I36` on [[wiki/concepts/certification-instruments.md]].

A second consequence, for the wiki's load accounting: **items and relations are separate currencies.** Three relations over four items cost the RLPFC more than three extra items cost it, and cost the DLPFC less. [[wiki/concepts/working-memory.md]]'s capacity estimates are all in items; Halford's relational complexity ([[wiki/concepts/analogical-mapping.md]]) is in roles-to-be-integrated; this is the design that shows they dissociate in the substrate rather than only in theory.

### More matched-difficulty designs, from other labs

Second-hand (via Holyoak & Monti 2021) except the first two rows. They answer the open problem below that the crossed designs "come from one lab" (Bunge's): the rows below come from the Gabrieli/Holyoak, Krawczyk, Holyoak, Chatterjee and Monti groups.

| Design | Difficulty control | Result | Source |
|---|---|---|---|
| Matrix problems, 0/1/2 relations, **primary**: duration modelled per trial, plus a post-hoc RT- and accuracy-matched subset | 1 vs 0 and 2 vs 1 add equal RT (+1.41 s, +1.47 s); matched subset at ~4.05 s per level | PFC only for 2 vs 1; left RLPFC alone survives matching (**Inside the matrix format**) | Christoff et al. 2001 |
| Picture four-term analogy vs perceptual- and semantic-matching controls on the same `A`, `B`, `C` items, **primary** | Analogy is *faster* than both controls and more accurate than the perceptual one, so difficulty runs against relational demand | RLPFC and IFG > perceptual control at every phase; vs semantic control marginal (`p = .07`); `A:B` maintenance load uncontrolled (**Across formats in one session**) | Krawczyk 2011 |
| Matrix problems, 0–4 relations, plus a **perceptual-noise** arm with relational complexity fixed | Noise raised error rate and solution time to match the high-complexity items | Anterior left PFC follows relational complexity, not noise | Kroger et al. 2002 |
| Visuospatial analogy vs a non-analogical **subgoal-coordination** task | Matched in overall difficulty | Analogy > subgoal task in RLPFC | Watson & Chatterjee 2012 |
| Deduction: modus ponens vs modus tollens + De Morgan, linguistic complexity fixed; plus a working-memory load arm **without** inference | Working-memory demand raised alone | Left RLPFC tracks deductive complexity; WM load alone does **not** recruit it. Holds when `P, Q, R` are letters, nonsense syllables, or noun phrases about imaginary objects, faces or houses | Monti et al. 2007, 2009; Monti & Osherson 2012; Coetzee & Monti 2018 |

**For a model.** The deduction arm extends `I36` from analogy to propositional inference: a deduction-load × WM-load crossing on any effort read-out separates an integrator from a buffer. Content invariance across letters / nonsense words / noun phrases is the same cue-invariance the Wendelken 2008b comparator shows `(brainstorm: the probe is identical — swap the variable tokens, the integrator's load signal must not move)`.

---

## Compare vs complete: what the primary shows

Wendelken et al. 2008b. Cue on screen 1 s, then joined by the probe until response — so **maintenance demand is minimal**, unlike the delay design of Bunge et al. 2005. Activity modelled as a zero-duration event at the trial midpoint; a secondary model uses epochs of response-time length. ROIs are the left RLPFC peak of Bunge et al. 2005 (−45/45/6), its right mirror, and functional ROIs from all-correct-trials > baseline.

| Condition | Cue | Probe | Operation (authors' task analysis) |
|---|---|---|---|
| 1 Term Compare | "worn on" | boots : foot | Retrieve R(probe); compare with the named R |
| 2 Term Complete | "worn on" | glove | Apply the named R to the item; generate the filler |
| 3 Example Compare | shoe : foot | glove : hand | Retrieve R(A,B), retrieve R(C,D), **compare** |
| 4 Example Complete | shoe : foot | glove | Retrieve R(A,B), **transfer** it to C, **generate** D |

| Region | Task (compare vs complete) | Cue (term vs example) | Task × cue | vs fixation baseline |
|---|---|---|---|---|
| Left RLPFC (prior-study ROI) | **compare > complete**, `F₁,₁₉ = 17.5` | none, `F < 1` | none | left RLPFC (−45/42/−3) above baseline for both compare cells, neither complete cell (`p < .001` unc.) |
| Right RLPFC (mirror ROI) | **compare > complete**, `F₁,₁₉ = 47.3` | none | none | — |
| Left VLPFC (functional) | none | **term > example**, `p < .05` | none | active in all four |
| Left DLPFC (functional) | none (`F < 1`) | none | none | active in all four |
| Medial BA 10 (−6/63/9) | complete > compare, `p < .005` unc. only | — | — | **deactivated in all four** |
| Dorsal "Raven" RLPFC ROIs (41/45/6; −31/45/10) | same direction; significant only at 41/45/6 (`F₁,₁₉ = 8.5`) | — | — | parameter estimates almost uniformly **negative** |

Whole-brain compare > complete (`p < .001`): right RLPFC (45/45/−3) — left RLPFC only at `p < .005` — plus right DLPFC (BA 9), superior frontal gyrus (BA 8), supplementary motor area, bilateral premotor cortex, left superior parietal cortex. Response-time-epoch model keeps right RLPFC, supplementary motor area and right angular gyrus and drops DLPFC. Complete > compare: **nothing** at the standard threshold, in either model.

**Four second-hand claims this corrects.**

| Second-hand claim (source on this page) | Primary |
|---|---|
| Completion ≫ evaluation in difficulty; RLPFC higher for the *easier* problem (Vendetti & Bunge 2014 → `I36` arm 2) | Compare and complete do not differ in response time or accuracy. The only difficulty difference is the cue factor (example +0.8 s), and RLPFC ignores it. Orthogonality, not reversal |
| Bilateral RLPFC **and VLPFC** higher for comparison (Parsons & Davies 2022) | VLPFC has **no** task effect; its one effect is term > example. "BA 10/47" is the RLPFC peak label |
| Completion **engaged** left BA 8 and medial BA 10 (Parsons & Davies 2022; `T335`) | Complete > compare survives only at `p < .005` uncorrected, and medial BA 10 is *below* baseline in every condition — completion deactivates it less. The authors state the design is not suited to reading deactivations |
| Completion strictly adds inference to comparison, so adding a demand removed activation (Parsons & Davies 2022; `T330`) | Not under the authors' task analysis: each task has an operation the other lacks (compare has a second relation retrieval and a comparison; complete has transfer and filler generation). The contrast is between two operations, not a nested subtraction |

**What the primary adds for a model.**

- **The comparator reads a cue-invariant relation code.** No task × cue interaction anywhere: the RLPFC compare effect is the same whether the relation was handed over as a word or had to be extracted from an exemplar pair. The authors' reading: integration "operates on an internal representation of relations, and not directly on the external stimulus representations." Converges with Urbanski et al. 2016's Find = Apply lesion null (above) — the comparator does not care how the relation was obtained `(brainstorm: an L2 probe — a model's candidate comparator should be invariant to whether a relation arrives as a symbol or is inferred from a pair; one that is not is reading stimulus tokens, not relations)`.
- **Applying a relation does not need the comparator.** Relation transfer + filler generation (A : B :: C : ?) runs with RLPFC not above baseline. `(brainstorm)` The completion format is the one machine analogy benchmarks mostly use (embedding arithmetic, A : B :: C : ? cloze), so they may never exercise the component this page is about; the evaluation format (A : B :: C : D?) is the one that does.
- **RLPFC is not a buffer.** Engagement holds with the cue still on screen, so a working-memory delay is not a prerequisite.
- **Proposed signal flow** (authors, untested): items active in posterior cortex → VLPFC extracts the relations and holds links to them → RLPFC compares the VLPFC products. The anatomical premise — RLPFC "interacts primarily with other PFC subregions" (Ramnani & Owen 2004) — is macaque-derived and predates the human-only RLPFC↔IPL edge (Mars et al. 2011, below) and the posterior tracts terminating in Urbanski's cluster (above); the functional version (the comparator reads retrieved relation products, not raw content) survives either way.
- **VLPFC's cue effect runs opposite to the Find/Apply result below.** Here a *named* relation (≈ Apply) costs VLPFC more than an exemplar (≈ Find), read by the authors as name-cued retrieval of a relational concept being harder; Aichelburg et al. 2016 find inferior frontal sulcus (BA 45) higher for *Find*. Different ROIs, materials and baselines; neither is replicated (L3 localisation, no registry row).
- **Ventral verbal / dorsal visuospatial, at the between-study grade.** All four analogy peaks (this study + Bunge et al. 2005, z = −3 to −12) are ventral to all seven Raven peaks (z = 6 to 23), and the dorsal Raven ROIs are deactivated on verbal analogy. The authors flag that the two tasks differ in much more than material. This is the earliest instance of the axis Hobeika et al. 2016 and Wendelken et al. 2012 later measured (`T338`).
- **Anterior PFC is split by function, per the authors' coordinate comparison.** Subgoal processing (Braver & Bongiolatti 2002), which integrates a held item with a subtask outcome, peaks at nearly the RLPFC site; cognitive branching and prospective memory peak *anterior* to it (Gilbert et al. 2006: task coordination at the most rostral part). Mnemonic post-retrieval monitoring is recast as the same operation — compare a retrieved item with the current probe. Bears on whether [[wiki/entities/lateral-frontal-pole.md]]'s "concurrent streams" family and this page's integrator are one node.
- A computational reference, not a component: in SHRUTI (Shastri & Ajjanagadde 1993), comparison requires a dedicated circuit that brings together several relational instances (Wendelken 2003); the authors propose RLPFC as part of that comparator.

---

## Four-term analogies hand over the mapping

Holyoak & Monti 2021, footnote 1. In `A:B::C:D` the format fixes the correspondences (`A→C`, `B→D`); nothing has to be found. Validity depends only on the similarity of `R(A,B)` and `R(C,D)`. The authors therefore call the operation **relational comparison**, not mapping. Supporting datum: RLPFC responds the same when the `A:B` pair is replaced by a relation word ("detects : camera : light"; Wendelken et al. 2008b, above), so comparing relations, not mapping elements, is what engages it.

**Two positions, no registry row yet.**

| | Claim | Source |
|---|---|---|
| A | Mapping = correspondence by relational integration; RLPFC is its best neural candidate, present in every analogy contrast | Parsons & Davies 2022 (**The four subprocesses** below); Hobeika et al. 2016 |
| B | Four-term items contain no correspondence search, so their RLPFC effects are evidence about relation comparison only | Holyoak & Monti 2021 |

`(brainstorm)` Under B the wiki has no neural evidence for **correspondence-finding** at all: the operation [[wiki/entities/sme.md]] and [[wiki/entities/lisa.md]] spend their compute on (choose which element maps to which under one-to-one and structural consistency) is not exercised by `A:B::C:D` evaluation or completion, by embedding-arithmetic analogy tests, or by most matrix items. Tasks that do exercise it: story and problem analogies (Gick & Holyoak 1980, 1983) and scene analogies with a misleading object match (Richland, Morrison & Holyoak 2006). Holyoak & Monti list naturalistic analogies as an open issue for imaging. A machine benchmark that scores "analogy" on four-term items certifies a relation comparator, not a mapper.

### Semantic distance decides whether completion needs the comparator

| Condition | RLPFC | Source (via Holyoak & Monti 2021 unless primary is on this page) |
|---|---|---|
| Complete, **close** (microphone : sound :: camera : ?) | Not above baseline | Wendelken et al. 2008b (primary above) |
| Complete, **distant** (blindness : sight :: poverty : ?) | Reliably active | Green et al. 2012 |
| Evaluate, distant vs close pairs | Left frontopolar response rises **parametrically** with `A:B`–`C:D` semantic distance | Green et al. 2010 |
| Anodal tDCS to left frontopolar cortex during generation | ↑ semantic distance of generated solutions; ↑ number of valid solutions | Green et al. 2017 |
| After generating distant analogies | Transient **relational set**: a relational focus carries into the next task | Vendetti et al. 2014; Simms & Richland 2019; Andrews & Vann 2019 |

- **Authors' account of the close-completion null.** Close pairs with an easily named relation can be completed by spreading activation ("detects" + "camera" activates "light"), with no comparison step. Distant completion must be checked by comparison so that `C:D` stays similar to `A:B`. This is the System-1 relational-priming route of [[wiki/concepts/analogical-mapping.md]] taking over where it can.
- **Authors' account of the distance effect.** The relation code is distributed, so relations between similar pairs are more similar to each other, and comparison is cheaper (Chiang et al. 2021, below).
- **Localisation caveat (L3, no row).** Green's site is mediocaudal (BA 9/10 junction, superior frontal gyrus). The site in Christoff 2001, Kroger 2002, Bunge 2005, Wendelken 2008b and Cho 2010 is lateroventral (near the BA 10/47 junction). *Corrected from the primary for Christoff 2001:* its peak is middle frontal gyrus BA 10 at Talairach −34/50/9, with no BA 47 extent reported. That is dorsal to the BA 10/47 sites, consistent with the dorsal "Raven" peaks of **Compare vs complete** (see **Inside the matrix format**). The authors speculate that the mediocaudal site is tuned to semantic distance and creativity. The same mediocaudal focus is recruited by ironic-statement comprehension in children (Wang et al. 2006).
- `(brainstorm)` **Probe.** Bin any completion-format analogy score by `A:B`–`C:D` semantic distance. An associative model without a comparator should lose accuracy with distance; a comparator-equipped model should not, and should spend more compute on the distant bins. A flat curve on close-only items certifies nothing. The tDCS row says the comparator's gain also sets the **distance** of what is generated, so in a generative model it acts as a search-breadth knob, not only an accuracy term.
- **Bears on `T335`.** Response mode is not the only variable collinear with format: completion recruits RLPFC when the analogy is distant, so the Wendelken 2008b compare > complete result is conditional on close items. **Bears on `T330`.** The "mapping" window of phase-decomposed four-term designs is a comparison window.

---

## Relation codes move with the task

Second-hand (via Holyoak & Monti 2021). The first model-based multivariate results on this page.

| Study | Task | Analysis | Where the relation code is found |
|---|---|---|---|
| Chiang et al. 2021 | Verbal `A:B::C:D` evaluation; `A:B` shown alone for 2 s, then `C:D` | RSA of word-pair patterns against BART (Bayesian Analogy with Relational Transformations) relation vectors, learned by supervised training on word-embedding features (Lu et al. 2019) | `A:B` phase: several areas incl. superior parietal lobule. `C:D` phase (comparison possible): anterior lateral PFC + parietal |
| Wang, Hsieh & Bunge 2021 | "Are these words related?"; no cross-pair comparison | Relation priming (book–page speeds dog–tail, both whole–part); RSA at the level of relations | Only for **primed** pairs; in the left-lateralised temporal / parietal / frontal "conceptual hub" (Binder 2016) |
| Alfred et al. 2020 | Transitive inference on height, monetary cost, and a nonsense ordering ("vilchiness") | Shared neural spatial structure | Parietal (with anterior frontal) pattern common to physical, abstract and nonsense dimensions |

- **Reading (authors).** Undirected processing of single relations runs on the temporal conceptual hub; an explicit analogy task also engages the frontoparietal network. Ordering relations reuse the parietal spatial format whatever the dimension (Tversky 2019: "spatial thinking is the foundation of abstract thought").
- **Bears on the open problem "every assignment is univariate".** Chiang 2021 is model-based RSA, but of **relation identity**, not of a correspondence; the mapping question stays univariate.
- `(brainstorm, L2)` The relation code the comparator reads is not a fixed store entry: under a comparison demand it shows up in frontoparietal tissue that does not carry it under a relatedness judgment. Machine probe: decode relation identity from a model's store under a no-comparison task and under a comparison task. A store whose relation code is identical in both is not reproducing this result.
- Comparative relations (larger, smarter) are learnable as feature **differences** between the two terms (Lu, Chen & Holyoak 2012; Chen, Lu & Holyoak 2014, 2017; Doumas et al. 2008). L3 realization. BART now has a page: [[wiki/entities/pam.md]], where its relation vectors are the edge attributes of a graph-matching mapper (Lu, Ichien & Holyoak 2022).

---

## Rival accounts of RLPFC

Holyoak & Monti 2021's verdicts on what the region does if it is not relational integration.

| Account | Verdict | Evidence |
|---|---|---|
| General difficulty | Rejected | **More matched-difficulty designs** above; WM load alone does not recruit it (Coetzee & Monti 2018) |
| Episodic monitoring, post-retrieval evaluation, item–source relations | Absorbed: those tasks may themselves need relational integration | Ranganath et al. 2000; Westphal et al. 2016 |
| Subgoal coordination (Koechlin et al. 1999; Ramnani & Owen 2004) | Not sufficient | Analogy > subgoal task at matched difficulty (Watson & Chatterjee 2012) |
| Control of integration / segregation in WM | Consistent | Integrating verbal + spatial items > holding the same amount unintegrated (Prabhakaran et al. 2000); RLPFC activity timed to the integration of held numbers into an arithmetic problem (De Pisapia et al. 2007) |
| Manipulation (left) vs evaluation (right) of **self-generated** information (Christoff & Gabrieli 2000; Christoff et al. 2001, primary) | Proposed, untested by a crossed design | Matrix relations must be inferred from object features rather than read off the display, so integration and self-generation co-vary in the source's own task. Left RLPFC = manipulating self-generated information to abstract new information; right RLPFC = evaluating it (the right-hemisphere claim rests on a conference abstract, Christoff, Geddes & Gabrieli 2001). The stated-cue null in the next row argues against generation as the driver |
| Apex of a caudal→rostral abstraction hierarchy (Christoff & Gabrieli 2000) | Weakened | A cue to expect an **abstract** anagram solution raises RLPFC even on failed trials (Christoff et al. 2009); but a stated verb cue, which removes internal generation, leaves RLPFC unchanged (Wendelken et al. 2008b; Aichelburg et al. 2016), and abstract concepts are often relational (Goldwater & Schalk 2016) |

Anatomy cited for "wired for integration" (second-hand): BA 10 larger relative to brain in humans than apes, with more supragranular space for connections (Semendeferi et al. 2001); higher dendritic/spine complexity than primary or unimodal cortex, low at birth and protracted in development (Jacobs et al. 1997, 2001; Travis et al. 2005); connections mainly or only with supramodal areas (Ramnani & Owen 2004, macaque-derived, see **Compare vs complete**); left RLPFC grey-matter volume predicts analogy score (Aichelburg et al. 2016).

---

## Transitive inference with the premises on screen: frontal integrator, parietal and hippocampal encoders

Wendelken & Bunge 2010. Every earlier human transitive-inference imaging study used **memorised** premises (Nagode & Pardo 2002; Heckers et al. 2004; Greene et al. 2006), so their hippocampal effects mix relational memory with relational integration. Here four novel source relations between coloured balls stay on screen with one target relation, and the subject judges whether the target is valid. Each trial has a new array. Conditions are intermixed with no cue. Three of the four source relations share an item with the target, and the target never visually copies a source relation.

| Accuracy, response time | **Direct** (one source relation suffices) | **Inference** (two must be chained) |
|---|---|---|
| **General**: "basket", symmetric item–item association (equality only) | 98.5%, 3.0 s | 87.6%, 3.9 s |
| **Specific**: balance scale, ordered relation (heavier / equal), needs predicate–argument structure | 93.1%, 2.8 s | 80.1%, 4.7 s |

Swapping one ball's colour in the target turns a direct trial into an inference trial. Response-time interaction (`F = 36.5`): ordered relations cost more than symmetric ones **only on inference trials**.

| Contrast | Result |
|---|---|
| Inference > direct | **Right RLPFC** (BA 10, 33/54/6, `T = 5.37`, 28 voxels) is the top cluster; also right premotor BA 6 and medial frontal BA 8. Holds in a model with response-time-length epochs |
| Same, hippocampus | **No voxel**, even at `p < .005`. Four hippocampal ROIs (two literature spheres, anterior and posterior template halves) show no inference effect or interaction (all `p > .2`) |
| Specific > general | Bilateral **SPL** extending into IPL/precuneus (BA 7/40; largest cluster left −9/−51/60, 145 voxels), right premotor, bilateral middle occipital gyrus, thalamus, cerebellum–parahippocampal cluster. The response-time-epoch model adds left DLPFC BA 9 |
| Same, hippocampus | **Posterior** ROIs only (template `F = 4.1`, `p = .04`; sphere `F = 5.2`, `p = .02`); anterior null |
| β-series from right RLPFC, inference > baseline | RLPFC, DLPFC, VLPFC, medial frontal/anterior cingulate, SPL/IPL, occipital, thalamus |
| β-series from right RLPFC, **inference > direct** | **One cluster only: right hippocampus / parahippocampal gyrus** (27/−18/−15, relatively anterior, 11 voxels). Its own activation shows no inference or encoding effect |
| Inference > direct, split by relation type | General: bilateral RLPFC (right 30/54/6; left, more ventral, −30/48/−3). Specific: right RLPFC only, more **lateral** (45/57/9). Region × inference × relation `F = 17.6`, `p = .001` |

**What it settles or sharpens on this page.**

| Point | Consequence |
|---|---|
| **Integration and encoding dissociate in one 2 × 2** | RLPFC tracks chaining two relations and ignores their format. SPL and posterior hippocampus track ordered-vs-symmetric format and ignore chaining. This is the page's store/integrator split measured in one design rather than across studies |
| **The integrator's read is selective; the store's activity is not** | Hippocampal activation is equal on inference and direct trials, but its coupling with RLPFC is higher on inference trials. The authors' reading: RLPFC draws on hippocampal relation codes while integrating. `(brainstorm)` A per-trial read gate on a store whose own activity does not change. This is `G21`'s switchable fan-in, with the switch visible only in coupling and not in the store's activation |
| **No known wire** | Macaque anterior PFC has no known direct hippocampal projection (Petrides & Pandya 2007). Indirect relays (e.g. via DLPFC) are not distinguished by the data |
| **Relation type moves the RLPFC peak, within one content domain** | The region × inference × relation interaction is a sub-region split inside RLPFC with the domain held visuospatial. Same shape as `T338` Position B, on a different axis (symmetric vs ordered relations, not semantic vs visuospatial). Both formats arrive from the same on-screen feed, so input provenance, B's proposed mechanism, does not explain it. The authors flag it as unreplicated |
| **Laterality** | Right RLPFC for a visuospatial task, attributed by the authors to hemisphere-local inputs. Hobeika et al. 2016's visuospatial analogy map is left. This is activation, not necessity, so it does not enter `T336`'s lesion comparison |
| **Memorised premises may not need the integrator** | Memorised-premise studies report DLPFC or left inferior frontal BA 47, not RLPFC (Acuna et al. 2002; Heckers et al. 2004). The authors' speculation: repeated exposure builds a mnemonic ordering that removes the need for online integration. Same direction as the offload reading in **Development** below |

**For a model.**

- **Two transitive-inference regimes, two solvers.** Premises in working memory: a frontal integrator chains two relations at query time and the hippocampus only encodes them. Premises learned over training: a hippocampus-dependent ordering, built slowly and improved by sleep (Ellenbogen et al. 2007, second-hand). Second-hand mouse lesion data (Van der Jeugd et al. 2009): hippocampal lesion **before** training impairs later transitive inference, and lesion **after** training does not. So the store builds the ordering and is not needed to read it. Bears on `T334` and [[wiki/entities/remerge.md]]. **The trained regime's one human lesion study proposes the same split independently.** It assigns explicit (in-view) inference to dorsolateral PFC and implicit (trained) inference to vmPFC. But it cannot test the split: both control groups are at chance on the transitive items. vmPFC lesions push interior pairs below chance, and the four dorsolateral-lesion cases sit at chance (0.50), like the controls (Koscik & Tranel 2012, [[wiki/entities/medial-prefrontal-cortex.md]]). **The medial half now has a working test, in paired associate inference rather than transitive inference.** Controls infer (0.76, chance 0.33). vmPFC lesions take memorised-premise inference toward chance (0.48) with the direct pairs at ceiling, even though the structure is explained before the test (Spalding et al. 2018). So the vmPFC side of the split survives once explicit knowledge of the relation is given, which goes against Koscik & Tranel's *implicit* label. Where the premises are held is the variable that remains.
- `(brainstorm)` A transitive-inference score identifies a component only if the premise regime is stated. On-screen premises test the reader's composition operator. Trained premises test the store's write. The ablated-twin test on [[wiki/concepts/relational-reinterpretation.md]] covers only the second regime.
- `(brainstorm)` Ordered relations cost extra only when chained. So a role-filler code pays its role cost at integration, not at encoding. Probe: one model, symmetric vs ordered relations crossed with direct vs chained queries; read the interaction, not the main effects.

**Limits.**

| Limit | Consequence |
|---|---|
| `n = 16`; voxel threshold `p < .001` uncorrected, 10-voxel extent | RLPFC cluster 28 voxels; the hippocampal coupling cluster 11 voxels |
| Inference is one-step chaining of two relations | Depth scaling (three or more premises) untested |
| The hippocampal null is fMRI | Signal drop-out hits anterior medial temporal lobe hardest ([[wiki/concepts/hippocampal-long-axis.md]]), so an anterior null is weaker than the posterior effect |
| Inference trials are harder (84% vs 96%, slower) | The response-time-epoch model keeps RLPFC. Accuracy is not equated, and there is no crossed difficulty arm as in `I36` |
| β-series correlation is undirected | "RLPFC draws on hippocampus" is a direction inferred from function, not measured |

---

## The focal-lesion test of verbal transitive inference: parietal necessary, rostrolateral not

Waechter et al. 2013. The first focal-lesion study of transitive inference to target RLPFC or parietal cortex. It answers the open problem below on the parietal node's causal evidence, and the answer is the opposite of Mole et al. 2025's.

**Sample.** All male Vietnam Head Injury Study (Phase 3) veterans: penetrating head injuries ~40 years before testing, so aetiology, injury date and recovery period are shared.

| Group | `n` | Lesion | Matching |
|---|---|---|---|
| RLPFC | 5 (2 L, 2 R, 1 bilateral) | Mostly BA 10 (10–31%), some BA 9/11/12/45/47; nothing outside frontal lobe | Age, education, pre-injury Armed Forces Qualification Test, total lesion volume, Wechsler Adult Intelligence Scale (WAIS) performance/full IQ, Wechsler Memory Scale (WMS) general and working memory all n.s. Verbal IQ is higher in RLPFC patients (110 vs 95, `p < .05`) and is used as a covariate |
| Parietal | 7 (2 L, 4 R, 1 bilateral) | Mostly BA 7/40 (7–44%), some BA 1–3/39; nothing outside parietal lobe | as above |
| Controls | 6 | none | as above |

**Task.** 48 verbal "four-term with three relevant terms" problems (e.g. *Mary taller than Fiona; Mary taller than Carol; Fiona taller than Rosemary; Mary taller than Rosemary?*). The fourth term is a distractor that raises the number of candidate models. Balance: 24 valid, 12 inconsistent, 12 indeterminate; 27 **chained** (Level 1: premises in order) and 21 **scrambled** (Level 2: the spatial array must be "flipped", or two relations held at once). The Level 1/2 definition and the stimuli follow Waltz et al. 1999 (citation stripped in the clipping; identified from the description). Premises stay on screen. Self-paced, 40 s limit, and **non-responses are scored as errors**.

| Accuracy (SD) | Controls | RLPFC | Parietal |
|---|---|---|---|
| Chained | .74 (.10) | .68 (.23) | .56 (.17) |
| Scrambled | .65 (.16) | .66 (.13) | .40 (.19) |
| All | **.70** (.09) | **.67** (.18) | **.49** (.16) |
| All, one-sample `t` vs .50 *(wiki-computed from reported M/SD)* | `t(5) = 5.4`, `p = .003` | `t(4) = 2.1`, `p = .10` | `t(6) = −0.2`, `p = .87` |
| Scrambled, `t` vs .50 *(wiki-computed)* | `t(5) = 2.3`, `p = .07` | `t(4) = 2.8`, `p = .05` | `t(6) = −1.4`, `p = .21` |

| Test | Result |
|---|---|
| Group main effect | `F(2,17) = 4.21`, `p = .037`; holds with verbal IQ as covariate (`F(2,14) = 3.84`, `p = .049`) |
| Parietal vs controls | −.21, `p = .047` (Tukey HSD (honestly significant difference)) |
| Parietal vs RLPFC | −.18, `p = .058` |
| RLPFC vs controls | −.03, `p = 1.00` |
| Difficulty | trend only, `p = .068` |
| **Group × Difficulty** | **n.s.**, `F = .76`, `p = .49` |
| Response time | No group or difficulty effect overall. Correct trials only: chained **slower** than scrambled in all groups (`F = 18.9`, `p = .001`) |
| Lesion volume vs accuracy or response time | no correlation |

**What it settles or sharpens on this page.**

| Point | Consequence |
|---|---|
| **The parietal node's first positive necessity result** | BA 7/40 damage takes verbal transitive inference to chance. Working-memory scores are matched, so the authors read this as a deficit "over and above general working memory requirements". It contradicts Mole et al. 2025's posterior null on a verbal relational-syllogism task of the same family. Opened as `T412` |
| **RLPFC lesions spare the task** | Controls and RLPFC patients do not differ, on chained or scrambled items. Wendelken & Bunge 2010 put the top inference cluster in right RLPFC, also with premises on screen. That is activation and this is lesion, so the two are not in contradiction. But this is the only necessity test of the on-screen chaining operator, and it does not find it frontal |
| **Waltz et al. 1999's frontal × scrambled interaction is not reproduced** | Waltz's frontal-variant frontotemporal dementia patients failed scrambled items only. Here, with focal BA 10 lesions and similar stimuli, there is no group × difficulty interaction. The authors attribute Waltz's effect to diffuse dorsolateral and working-memory damage in dementia. *Floor caveat:* controls are only marginally above chance on scrambled items (`p = .07`). By the trained-premise rule on [[wiki/entities/medial-prefrontal-cortex.md]], the intact system must pass an item class before its loss can be scored, so the Level 2 arm cannot carry a null interaction |
| **The authors' reconciliation is a format split, not a regime split** | Verbal premises need three steps: (1) map the proposition onto a representation that exemplifies the spatial relation; (2) hold and integrate; (3) resolve. Pictorial premises (Wendelken & Bunge 2010, and a premise-integration fMRI study whose citation is stripped from the clipping) arrive already exemplified, which skips step 1. The authors place step 1 in parietal cortex (mental-model theory: reasoning by building and manipulating a spatial model) and suggest that skipping it shifts processing to PFC. This is untested: neither format nor step was manipulated |

**For a model.**

- `(brainstorm)` **A third axis for the transitive-inference score.** The two-regime bullet above splits by where the premises live (working memory vs trained store). This adds how they are **encoded**. Propositional premises need a construction step before composition; exemplified ones do not. So "transitive inference" names at least three separately damageable operations: *construct* the ordered array (parietal, on this lesion evidence), *compose* it at query time (RLPFC, on activation evidence only), and *build* it over training (hippocampus, on second-hand rodent lesion evidence). Each needs its own ablation. The construct step is `G73`'s missing representation-constructor, observed as a necessary block in tissue.
- `(brainstorm)` **One parietal patient is far below chance, which a direction-flipped reader would produce.** Patient 2341 (left BA 7/39/40) scores .229, i.e. 11 of 48 (binomial `p = .0001` against .5). On this item mix, a reader that keeps the relation but **reverses its polarity** scores exactly .25: the 24 valid items become "inconsistent" and are rejected, the 12 inconsistent ones become "valid" and are accepted, and the 12 indeterminate ones stay indeterminate and are correctly rejected. A yes-bias, a no-bias or guessing all give .50. If this holds, the lesion destroyed the mapping from word order to array direction, not the array. It is the parietal counterpart of the vmPFC below-chance reversal (Koscik & Tranel 2012, [[wiki/entities/medial-prefrontal-cortex.md]]). Confound: timeouts are scored as errors and no per-patient timeout count is given, so a patient who times out a lot also lands below chance. Machine probe: score a reasoner on a valid/inconsistent/indeterminate 2:1:1 mix and read .25 as a polarity error, not a capacity error.
- `(brainstorm)` **On correct trials, chained items are slower than scrambled ones.** A single linear-array builder whose cost grows when premises arrive out of order predicts the reverse. The item-level cause cannot be checked, because the clipping's Appendix A scrambled table is garbled.

**Limits.**

| Limit | Consequence |
|---|---|
| `n = 5 / 7 / 6`; the key contrast is `p = .047` after Tukey correction | One study at the minimum sample size for a group effect; the parietal-vs-RLPFC contrast is a trend |
| Penetrating traumatic injury ~40 years earlier | Chronic reorganisation is unknown; diffuse or contre-coup damage is argued against from computed tomography scans but cannot be excluded |
| Lobar groups are Brodmann-area-weighted, not voxel maps | Lesions extend into BA 39 and BA 1–3 (parietal) and BA 9/11/12/45/47 (frontal). "BA 10 spared the task" means "these mostly-BA 10 lesions did" |
| No same-cohort positive control for the RLPFC null | The null is an absence claim with no task on which the same RLPFC group *is* impaired (`I40`) |
| Accuracy only; timeouts count as errors | A slowing deficit and a reasoning deficit are not separated. Parietal response-time SD is 2–3× the other groups' |
| Validity type (valid / inconsistent / indeterminate) not analysed | Mole et al. 2025's only verbal laterality effect is on indeterminate items, and that comparison cannot be made here |

---

## The four subprocesses, and the assignment that has not been earned

Parsons & Davies 2022 take the decomposition every structure-mapping architecture assumes — **access → mapping → inference → schema induction** ([[wiki/entities/sme.md]], [[wiki/entities/lisa.md]], [[wiki/entities/macfac.md]], Companion) — and ask which of the four each node implements.

| Subprocess | What the architecture claims | Best neural candidate | Evidence grade |
|---|---|---|---|
| **Access** — spontaneous retrieval of a source from long-term memory | Optional; omitted entirely by four-term tasks where both analogs are on screen | VLPFC (controlled semantic retrieval) + hippocampus | **None direct.** Never investigated in fMRI. Inferred from *relational retrieval*: DLPFC, VLPFC and hippocampus all scale with the relational complexity of recognised word pairs (Giovanello & Schacter 2012), and hippocampus activates for subliminally-encoded relational inference (Reber et al. 2012, 2014) |
| **Mapping** — correspondence by relational integration | Obligatory; "mapping makes the analogy" | RLPFC | The only one with converging evidence: present in every analogy contrast (Hobeika et al. 2016), causally required (Urbanski et al. 2016 — a 0.33 cc left BA 10/47 lesion cluster, specific to Analogy over a matched perceptual Match control, see above), functionally identified as relational integration. Still only *activation*, never *representation* — no MVPA has asked whether RLPFC voxels encode a correspondence. **Contested at `L0-INSTR`:** the four-term contrasts behind this row hand the correspondences to the subject, so they measure relation comparison (Holyoak & Monti 2021; **Four-term analogies hand over the mapping**) |
| **Inference** — transfer of unmapped source propositions | Optional; downstream of mapping | Left middle frontal gyrus (BA 8) + medial frontopolar (BA 10); hippocampus | One study (Wendelken et al. 2008b), with the sign reversed (below) — *corrected:* the BA 8 / medial BA 10 effect is `p < .005` uncorrected and the medial BA 10 one is a smaller deactivation; no region is above baseline for completion beyond those active for every condition |
| **Schema induction** — the analogy itself becomes a reusable structure | LISA yes, Companion has no such stage | VLPFC/inferior frontal sulcus (BA 45) for the induction; VMPFC↔hippocampus for the store | Weakest. VMPFC is a poor analogy correlate — the network is lateral, and VMPFC codes subjective **value**, which analogy tasks never manipulate |

**The Find/Apply manipulation is the one clean handle on schema induction — and the lesion data say RLPFC is not on its far side.** Urbanski et al. 2016's rostrolateral patients are impaired equally under Find and Apply (see **The causal test** above), so the region's necessity survives handing the subject the schema in words. Whatever RLPFC re-represents, the induction demand is not what damages it.

**The Find/Apply manipulation is the one clean handle on schema induction.** Give the source analog either as an instance the rule must be extracted from (*Find*) or as the stated rule (*Apply*). Inferior frontal sulcus (BA 45) is higher for *Find*, i.e. for **rule induction when no rule is supplied** (Aichelburg et al. 2016), with RLPFC proposed to re-represent the induced rule at a higher level of abstraction. Behaviourally the two conditions dissociate by modality: verbal analogies are *slower* under Find (Wendelken et al. 2008b: example cue 4.8 s vs term cue 4.0 s, with RLPFC unmoved by the cue, `F < 1`, and VLPFC higher for the *term* cue), visuospatial ones are not (Volle et al. 2010; Aichelburg et al. 2016) — attributed to subjects accumulating the relational schema across repeated Find trials, which is [[wiki/concepts/schema-assimilation.md]] happening inside the control condition.

### Three results that break the pipeline reading

**(a) The phase with no mapping in it produces more activation than the phase with mapping in it.** Two studies split a trial into encoding / mapping-inference / response phases and found RLPFC, DLPFC *and* VLPFC more active during **encoding** (Krawczyk et al. 2010; Volle et al. 2010). Neither study had an access demand, so there was nothing to retrieve. Parsons' reading: telling a subject an analogy is coming installs a **goal state**, and the encoding window is then filled with anticipatory guesses at the missing term — many small analogies rather than a pre-analogical stage. If that is right, the phase-locked design measures the *instruction*, not the subprocess, and every stage-decomposed fMRI result in this literature inherits the confound (`L0-INSTR`).

**(b) Adding a demand *removed* activation.** Comparison (all four terms given, judge the match) vs completion (three terms, infer the fourth) — completion strictly adds inference. Completion engaged left BA 8 and medial BA 10; **bilateral RLPFC and VLPFC (BA 10/47) were higher for the easier comparison condition** (Wendelken et al. 2008b). Attributed to the absence of a concrete baseline: Krawczyk et al. 2010, with a baseline, recovers RLPFC and VLPFC for the mapping/inference phase. *(Corrected from the primary: VLPFC shows no compare/complete effect; complete > compare is `p < .005` uncorrected with medial BA 10 deactivated throughout; and the authors' own task analysis does not nest the two tasks — completion swaps the second relation retrieval and the comparison for transfer and filler generation, so "adding a demand" presupposes a subtraction the design does not make. See **Compare vs complete** above.)*

> **This is a caveat on this page's own instrument.** The second reversal in `I36` — RLPFC higher for *evaluate* than for *complete* — is this same contrast, read there as relational demand dissociating from difficulty. Parsons reads the identical result as a subtraction artefact. *Updated from the primary:* neither reading survives as stated. Not a difficulty reversal — compare and complete are matched in response time and accuracy, and difficulty sits on the cue factor RLPFC ignores (an orthogonal design, which still separates relational demand from difficulty). Not a nested subtraction — the two tasks are not nested. And against the fixation baseline RLPFC is above baseline for compare and not for complete, though that per-condition null is threshold-dependent and fixation is not the matched task baseline Parsons asks for.

**(c) The subprocesses may not be separable in principle.** Hummel & Holyoak's own statement is that "analog retrieval, mapping, inference, and schema induction, as well as rule-based reasoning, are all special cases of the same sequential, directional algorithm for mapping"; ARCS and MAC/FAC require access and mapping to run **simultaneously**, since structural, semantic and pragmatic constraints have to shape the memory search in real time. Mapping completes in hundreds of milliseconds. The one temporal decomposition that exists is an ERP study (Qiu et al. 2008): a negativity in rostral prefrontal cortex (BA 10) at **900–1200 ms** post-target aligned with completing the analogy, and a second in dorsal prefrontal cortex (BA 9) at **2000–2500 ms** read as verification of the inference. That is the wiki's only latency budget for analogy, and it is two components inside one 2.5 s window with no spatial resolution behind it. See `T330`.

### At the network level, the default-mode network is a cost, not a contributor — and the load map is not the ability map

*Rewritten from the primary* (Hammer et al. 2019). The second-hand text here said the four networks were "recovered by MVPA". They are k-means clusters over parcels that a sparse multivariate model had already selected. The second-hand sign claim survives: default-mode activation is negatively related to accuracy and executive activation positively.

| Design item | Value |
|---|---|
| Sample | `n = 229` young adults (mean age 23.4); 67 of 296 excluded for motion, image quality or response rate |
| Task | People Pieces Analogy. Two pairs of cartoon characters on four binary features (colour, width, height, gender). Judge whether the target pair's relation matches the source pair's on the **cued** features: 1 cued feature (low relational complexity) or 3 (high). Displays are identical across levels. Four-term, visuospatial, evaluation format |
| Trials | 162 in ~30 min: 60 valid + 21 invalid per level. Half the valid trials carry one mismatching **uncued** feature (interference); 20% are catch trials. Only correct valid trials are analysed, with interference and no-interference averaged |
| Model | Simple multiple kernel learning: one kernel per parcel (L2 over voxels inside it) and an L1 constraint on parcel weights (sum = 1), giving a sparse model. 241 parcels of a 400-parcel functional atlas; nested 5-fold cross-validation; 200 permutations |
| Three models | Accuracy regressed on activation, separately at 1 and at 3 features (the **ability** maps); 3-feature vs 1-feature images classified (the **load** map, a group-level effect) |
| Normalisation | Each subject's β-map is z-scored across all its voxels, so every value is relative to that image's whole-brain mean |

| Result | Value |
|---|---|
| Load cost | Accuracy lower at 3 features, `F(1,228) = 152.26`, `η² = 0.40`; across subjects the two levels correlate `r = 0.61` |
| Speed–accuracy | 1 feature: better subjects are faster (`r = −0.25`). 3 features: better subjects are slower (`r = 0.13`). The trade-off appears only under load |
| 3-feature ability model | Cross-validated `r = 0.37` (`R² = 0.137`), `p < 0.005`; 15 parcels |
| 1-feature ability model | `r = 0.21` (`R² = 0.044`), `p = 0.03`; 9 parcels |
| Load classifier | 79.5% cross-validated (78.6% / 80.3% per class), `p < 0.005`; 18 parcels. 82.1% on non-normalised β-maps |
| Networks | 29 parcels in total. k-means (`k = 4`) in a 3-D non-metric MDS of between-subject activation (71.7% of variance) gives visuospatial, executive, default and salience clusters |

**The load map and the ability map overlap only in part** (Table 1 of the source, regrouped):

| Class | Parcels |
|---|---|
| Load only, 3 > 1 | Cuneus (bilateral, right), caudate head |
| Load only, 1 > 3 | PCC, paracentral, right superior temporal gyrus, bilateral ventromedial BA 10 (default); left anterior insula, left postcentral, right middle lateral occipital (salience) |
| Load + ability at both levels | Four lingual / lingual–cuneus parcels; bilateral dorsomedial superior frontal / anterior cingulate BA 8 |
| Load + ability at 3 features | Left IFG BA 44, left SPL |
| Load + ability at 1 feature | Bilateral precuneus |
| Ability at 3 features only, positive | Left IFG BA 46, left MFG, left and right fusiform gyrus, right precuneus, left middle occipital |
| Ability at 3 features only, negative | Left ACC, left ventromedial BA 10: deeper deactivation, better accuracy |
| Ability at 1 feature only | Right IFG (+), left posterior insula (+), right anterior insula (−) |

What it adds to this page:

- **No rostrolateral parcel anywhere.** None of the 29 parcels is lateral frontopolar cortex. Yet this is a four-term visuospatial analogy in evaluation format, the task type behind the page's left rostrolateral cluster. Two readings fit. (a) Both levels are already second-order (a source relation compared to a target relation), and this page's integrator follows relational *order*, not count (Wendelken et al. 2008a, 2012). Then no load weight is predicted, though an ability weight still could be. (b) L1 sparsity keeps one parcel from a correlated set, so an absent parcel is not evidence of absence. The data do not separate the two. The 1-vs-3 manipulation varies the number of second-order comparisons, never the order.
- **The relation-count effect lands where the corrected IPL row puts it.** The two lateral nodes with both load and ability weights at 3 features are left SPL and left IFG BA 44, which the authors read as serial working memory. That fits the dorsal-parietal relation-count effect in the node table (Wendelken & Bunge 2010).
- **The strongest predictor is dorsomedial BA 8, not lateral prefrontal cortex.** It and the lingual gyrus are the two largest weights, and they are uncorrelated across subjects, so they are two independent contributors. The authors read BA 8 as evaluating the analogy's validity during response selection. `(brainstorm)` If this parcel is the pre-SMA-adjacent msPFC of **The interposed system's wiring** (coordinates lost, so unverified), the best single predictor of analogy ability is the dual-aligned bridge node at the action end.
- **Default deactivation is the cost, and its size differs between people.** Default parcels are less active at 3 features. Deeper ventromedial BA 10 / left ACC deactivation predicts better 3-feature accuracy. Between-subject negative correlations between default parcels and executive/visuospatial parcels are larger at 3 features than at 1 (text only; the matrix is lost).
- **Salience nodes fall with load.** Left anterior insula is among the most load-sensitive parcels, in the 1 > 3 direction. The authors read lower insula under load as uncoupling between the executive and default networks ([[wiki/entities/salience-network.md]]).
- **Load and ability are different maps, measured in one task.** Of the 29 parcels, 10 carry load with no ability weight, 11 carry ability with no load weight, and 8 carry both. The authors' conclusion is a **heterarchy**: analogy is not a top-of-pipeline region but several partly independent visuospatial and executive processes. Their weights differ between individuals, so two people with equal scores can rely on different subsets. `(brainstorm)` For a model: the component whose activity scales with load need not be the one whose capacity limits accuracy. Over a population of trained seeds, both maps can be computed (activation regressed on accuracy across seeds, and load decoded across conditions), and an ablation should start from the ability map. This is the within-task form of [[wiki/concepts/control-unity-and-diversity.md]]'s mean-activation vs individual-difference split.

Limits. (i) The per-image z-scoring makes every "deactivation" and every negative between-parcel correlation relative to the subject's own whole-brain mean. That is the activation-map analogue of global normalisation (`T264`). The classifier replicates on raw β-maps; the regressions are not reported raw. (ii) Between-parcel "co-activation" is a correlation of mean activations across 458 subject × level points, not within-subject coupling. (iii) Ability is accuracy on correct-trial images, with interference averaged out. (iv) One visuospatial task, one population.

The open question Parsons leaves: an analogy *with* an access demand should require internally-directed retrieval, so a task that forces spontaneous access is where default-mode and executive-control networks would have to cooperate rather than trade off — untested, and the cleanest available test of whether access is a real subprocess at all ([[wiki/entities/default-mode-network.md]]). **The cooperation regime exists outside analogy** (Spreng et al. 2010, **The task test** above): autobiographical planning engages the default network and the control network together and couples them (`z' = 1.10`), while Tower-of-London planning couples the control network to dorsal attention instead. So the trade-off Hammer measured belongs to tasks whose content is on screen. An analogy with a forced access demand is still the untested case.

---

## What this does and does not decide for a model

- **It supplies a shape, not a mechanism.** Three components — relation store, integrator, general-purpose effort tier — with a privileged edge between the first two. It says nothing about *how* the integrator integrates; LISA's synchrony ([[wiki/entities/lisa.md]]) and the vector-symbolic binders remain the only mechanistic candidates, and neither is tested against this anatomy. The synchrony version has an anatomical sketch (second-hand, via Holyoak & Monti 2021): VLPFC and DLPFC hold active the posterior neurons coding items (inferotemporal) and relations (parietal) (Wendelken et al. 2008a), with RLPFC as integration hub over multi-band coherence (Knowlton et al. 2012). Direct evidence for oscillations in reasoning is lacking. The nearest datum: prefrontal lesions, especially DLPFC, reduce task modulation of alpha-band (10–12 Hz) synchrony within the frontoparietal network, with reduced cognitive flexibility (Sadaghiani et al. 2019; [[wiki/concepts/inter-areal-synchrony.md]]).
- **It is one domain-general, working-memory-heavy system, and it is not the only relational system.** Deduction in this network dissociates from relational processing in language (Monti et al. 2007, 2009; Monti & Osherson 2012), algebra (Monti et al. 2012) and music (Chiang et al. 2018). With expertise, relational work moves from working memory into long-term knowledge (Ericsson 2014); simple metaphors are understood at low WM cost (Stamenković et al. 2019) (via Holyoak & Monti 2021). `(brainstorm)` Same direction as the offload reading in **Development**: the integrator is for novel relations, and a trained system should call it less.
- **The integrator is a small, specialised, expensive component that most inputs should not reach.** Every wiki architecture that composes runs its composition on everything. The developmental result says the mature system is the one that composes *rarely*.
- **The relational store is parietal and the integrator is frontal, and they are separately damageable.** *Only the parietal half has a lesion dissociation, and it points the other way from the integrator story:* on verbal transitive inference, BA 7/40 lesions impair and BA 10 lesions do not (Waechter et al. 2013, `T412`). This matches the four-way decomposition already read off the analogy literature ([[wiki/concepts/analogical-mapping.md]]: temporal content store, hippocampal episode store, frontopolar integrator, inferior-frontal suppressor) and adds the parietal first-order term to it.
- **`G21`'s composer now has a candidate location.** The gap asks what composes the outputs of two encapsulated modules. This page's answer: a single region whose coupling to *whichever* posterior module supplies the current relational content is itself task-dependent — one 177-voxel left-RLPFC seed couples to left middle temporal gyrus on semantic second-order trials and to right DLPFC on visuospatial ones, in the same subjects (Wendelken et al. 2012, see above). That is a composer implemented as a **switchable fan-in** rather than as a fixed wiring, which is precisely the "afferent diversity" mechanism `T289` Position B names and nowhere instantiates.

### Three mechanism readings of one tissue, and the sweep that separates them

The five ingests on this page and its sibling leave three accounts of *what the integrator does*, each with a different load-bearing variable and a different scaling prediction. None has been tested against the others, and no wiki architecture reports any of the three sweeps.

| Reading | Source | What the site does | Load-bearing variable | Degrades with | Machine ablation |
|---|---|---|---|---|---|
| **Fan-in convergence** | Urbanski et al. 2016 (this page) | One small site where several content feeds meet; the comparison happens at the meeting point | Number of distinct afferents reaching the site | The number of **sources** cut — graded by count, indifferent to which (`rs = −0.553`) | Cut inputs into a candidate composition site one at a time; the deficit must grade with the count and not with the identity of the cut |
| **Parallel occupancy** | Mole et al. 2025 (this page, `T336`) | A wide network holding several novel, mutually irreducible structures live at once | Number of simultaneous incomparable structures at fixed source count | The number of **co-active structures** — flat in source count | Hold the source count fixed and raise the number of irreducible relations a decision needs; an indeterminate premise pair holds two from one feed |
| **Multi-filter decomposition** | Chau et al. 2025 ([[wiki/entities/lateral-frontal-pole.md]], `G21`) | Project high-dimensional input onto several low-dimensional features in parallel, filter weights set top-down, an older region recombines | Number of parallel filters (heads) | The number of **heads** cut toward one — monotonic; unaffected by source count if the basis is shared | Reduce head count at fixed input; representational similarity to the reference must fall monotonically |

The three are not exclusive, and that is the point of the table `(brainstorm)`: a fan-in bottleneck with `n` heads and an exclusive output slot instantiates all three at once, so one architecture can be scored on all three predictions in one sweep — and a system that has any of the three fixed by wiring (a fan-in set by type, an occupancy of one on an exclusive bus, a single frozen codebook) has that column's sweep closed and must say so.

---

## Open problems

| Problem | Why it is open |
|---|---|
| **RLPFC has no agreed function** | The review lists prospective memory, abstract thinking, counterfactual thinking, tracking alternative outcomes, and planning as separately proposed accounts and states plainly that no consensus exists. "Comparison and/or integration of several sets of mental representations" is these authors' own candidate, not a settled result. Holyoak & Monti 2021 adjudicate five rivals (**Rival accounts of RLPFC**): difficulty and subgoal coordination fail matched controls, the rest are consistent or absorbed. Their verdicts are a review's, and no single design runs the rivals against each other |
| **Nothing separates the integrator from a general effort signal at the region level** | The two crossed designs were the only *primary* evidence on this page, from one lab. **Partly answered, second-hand:** three matched-difficulty designs from three other groups, including a WM-load-only arm in deduction (**More matched-difficulty designs**). None is read here from its primary, and none crosses relational demand with difficulty in the same subjects the way `I36` does |
| **No study has measured all four analogy subprocesses, and one of them has never been measured at all** | Access has no direct fMRI investigation in the literature (Parsons & Davies 2022); the proposed remedy is a train-then-probe design — pre-train relational categories on `A:B` pairs, then present `C:D` pairs in the scanner and ask whether the category is familiar, so access and mapping fire together against a comparison-only control |
| **Every region↔subprocess assignment here is univariate** | Activation says *how much* a region responds, not *what it represents*. MVPA and model-based fMRI (using LISA's or Companion's own predicted per-trial quantities as regressors) are both available and neither has been applied to the subprocesses — so "RLPFC is the mapping region" is currently an inference from co-occurrence. Model-based RSA now exists for **relation identity** (Chiang et al. 2021, BART vectors; **Relation codes move with the task**), not for correspondences. And the four-term format behind the mapping row contains no correspondence search (**Four-term analogies hand over the mapping**) |
| **The integrator's left lateralisation has no account** | Both semantic *and* visuospatial analogy maps are significant in left rostrolateral cortex and neither is in the right, so it is not a verbal-material effect; the meta-analysis rules out the only available explanation and offers none in its place. It also sits awkwardly with the primary sources for both the left-lateralised claim and the visuospatial half being partly the same lab, and with `T289`'s lesion evidence pointing at a right frontal network. The lesion data harden the asymmetry rather than explain it: no right-hemisphere tract disconnection predicts an analogy deficit, and the analogy-*preserved* patients' lesions overlap in right prefrontal cortex (Urbanski et al. 2016), while the authors' own candidate explanation — language — is excluded by preserved fluency in the impaired patients and by non-verbal analogies recruiting the same cluster. **Mole et al. 2025 removes the option of treating the right-frontal evidence as second-hand**: 247 patients, an analogy task built from Urbanski's, right frontal worse than left, and a same-cohort Stroop/fluency positive control showing the sample can see left effects. The asymmetry is now a contradiction with a registry row (`T336`) rather than an unexplained regularity |
| **Task-format and response-mode confounds are unresolved throughout** | `T335`: the analogy/matrix dissociation, the domain dissociation and `I36`'s second arm are all contrasts in which evaluate-vs-complete varies with the thing of interest. The meta-analysis inherits every design decision of its 27 inputs and can control none of them |
| **The parietal node's causal evidence is one positive and one null, and they disagree** | `T412`. Mole et al. 2025: 74 posterior patients, 32 of them left, unimpaired on analogy and on verbal deduction. But lesion assignment is a ≥70%-of-lesion lobar rule, no analysis targets IPL/IPS, and neither task manipulates relation *count*, the variable the parietal activation tracks. Waechter et al. 2013: 7 focal BA 7/40 patients at chance on verbal four-term transitive inference, with working memory matched. That study has a 5/7/6 design, `p = .047`, and timeouts scored as errors. Urbanski et al. 2016 tested no parietal lesions. Neither positive study separates the construction step (proposition → spatial array) from the comparison step |
| **Why a 0.33 cc site is critical at all** | Resting-state work argues that network disruption, not lesion location, explains high-level deficits; a deficit localised to a third of a cubic centimetre is the opposite result. The authors' fan-in account (several converging tracts must be cut together) predicts that any *other* site where the same tracts converge should show the same profile, and that a single-tract cut anywhere should not — neither has been tested |
| **Two lesion studies of the same task family disagree about the hemisphere, and no method controls for method** | `T336`. Voxel-based lesion-symptom mapping at `n = 27` and Bayesian stochastic block modelling at `n = 247` have never been applied to the same data. The cheapest resolution is not a new cohort: Mole collected a matched perceptual control and reports only raw accuracy, so Urbanski's difference index (`I39`) — the score that localises the left cluster best — is computable from data in hand |
| **The right-lateralised conditions are a subset, and nobody knows what defines the subset** | Odd-one-out but not Progression, indeterminate but not determinate deduction, colour and size but not numerical value. The authors' account — parallel maintenance of several novel representations — is a post-hoc reading of three splits and predicts nothing yet untested. A rule-novelty × parallel-load crossing on the same stimuli is the missing design, and it is the same shape as `I36` |
| **The claim is about second-order relations and stops there** | Third-order and deeper are never tested, so whether RLPFC is a general recursion site or a fixed-depth two-slot comparator is unaddressed — which is exactly the question `G104` and [[wiki/entities/lisa.md]]'s phase capacity raise |
| **The integrator's internal organisation is a peak-offset, and a peak is not a population** | `T338`. The dorsoventral gradient is a within-subject shift in the *location of the maximum* of a smoothed BOLD map, with large overlap on either side; it is consistent with two intermingled cell populations, with one population whose input weights vary smoothly, and with a vascular or registration gradient along the gyrus. No multivariate or cytoarchitectonic result separates them, and the offset has never been measured at a third domain to test whether the axis is *ordered* or merely two-valued |
| **How the integrator reaches the hippocampus** | RLPFC↔hippocampus coupling rises on inference trials (Wendelken & Bunge 2010), but macaque anterior PFC has no known direct hippocampal projection. The authors allow a human-only direct route, given RLPFC's expansion. Whether the read goes through DLPFC, through parietal cortex, or through a human-specific tract is untested; a directed estimate (Granger or dynamic causal modelling) on the same contrast is the missing measurement |
| **The second-order contrast still confounds one switch** | Even with relation count and response count controlled, second-order trials require comparing *feature dimensions* and moving between externally given and internally held representations — the two other functions independently attributed to this tissue (Pollmann et al. 2000; Burgess et al. 2007), and the authors concede both. A second-order trial with the dimension held constant across pairs is the missing control and is trivial to author |

---

## Connections

- **[[wiki/concepts/analogical-mapping.md]]** — the four-way functional decomposition on that page (content store, episode store, frontopolar integrator, inferior-frontal suppressor) with the missing fifth term supplied: parietal cortex holds the first-order relations that the frontopolar integrator compares, and the developmental data say the integrator's effective capacity is set by how much the parietal store can handle alone. Raising that page's relational-complexity variable from 1 to 3 cued features in a four-term analogy loads left SPL and left IFG BA 44, not rostrolateral cortex, in `n = 229` (Hammer et al. 2019). The prefrontal relational-complexity row is weakened by a non-replication: Waltz et al. 1999's frontal deficit on scrambled transitive-inference items is absent with focal BA 10 lesions and similar stimuli (Waechter et al. 2013).
- **[[wiki/concepts/working-memory.md]]** — the design that shows items and relations are separate load currencies: three relations over four items engage RLPFC more than three extra items do, and engage DLPFC less, so a capacity measured in items does not bound relational integration.
- **[[wiki/concepts/cognitive-control.md]]** — separates two things that page's bias signal conflates: DLPFC activation tracks task difficulty across paradigms (the effort tier), while RLPFC tracks relational structure independently of difficulty, so "control" and "integration" are dissociable by a crossed design rather than being one graded resource.
- **[[wiki/concepts/certification-instruments.md]]** *(second link)* — home of `I38`, the domain-crossed relational battery abstracted from this page's semantic-vs-visuospatial subtraction maps: intersect the components two content domains recruit for the same relational operation to locate the domain-general operator, difference them to locate the content feeds.
- **[[wiki/concepts/certification-instruments.md]]** — home of `I36`, the relational-demand × difficulty crossing derived from this page's two reversal designs: the cheapest way to show a system's effort read-out is driven by structure rather than by cost.
- **[[wiki/entities/lisa.md]]** — the mechanism candidate for the box this page localises: synchrony-based role-filler binding at a capacity of 2–3 propositions is what a frontopolar integrator with a two-slot second-order comparator would look like, and the anatomy neither confirms nor constrains it.
- **[[wiki/concepts/schema-assimilation.md]]** — supplies the induction half of that page's assimilation loop with a location and a manipulation: inferior frontal sulcus (BA 45) is engaged more when the rule must be extracted from an instance than when it is stated, and repeated extraction trials erase the behavioural cost, which is a schema being built inside a control condition.
- **[[wiki/entities/sme.md]]** — the architecture whose stage decomposition this page tests against brains and cannot confirm: access, mapping, inference and schema induction are separable in the code and, on the available imaging, are not separably measurable in the tissue (`T330`).
- **[[wiki/entities/raven.md]]** *(second link)* — the causal anatomy of the parent instrument: RAPM performance in 247 focal patients depends on a right frontal network dominated by superior frontal gyrus, containing the ART and DRT networks as smaller subsets, so at the resolution of necessity the matrix format and the four-term format share a substrate that activation subtraction separates (`T335`, `T336`).
- **[[wiki/entities/raven.md]]** — the benchmark this page's task-format contrast puts a construct question under (`T335`): holding the visuospatial domain fixed, matrix problems recruit the attention and fronto-parietal control networks and *not* the left rostrolateral cluster that every four-term analogy contrast shares, so a matrix score indexes visuospatial load and multi-relation bookkeeping rather than the second-order integrator.
- **[[wiki/entities/pgm.md]]** — the one matrix benchmark that could run `T335`'s discriminating machine-side test without new items: its held-out abstractions are declared over the generator, so cross-format transfer (matrix-trained → four-term analogy) can be measured against its own within-format regimes as the baseline.
- **[[wiki/entities/arc-agi.md]]** — inherits the same exposure one step further out: grid-completion items are scored as evidence about analogy-grade abstraction, and the neural comparison behind `T335` says the format sits on the control-network side of the dissociation.
- **[[wiki/concepts/certification-instruments.md]]** *(fourth link)* — supplies `I40`, the same-cohort opposite-direction positive control: this page's right-lateralised reasoning networks are credible only because Stroop and phonemic fluency, run in the same 247 patients on the same pipeline, come back left, which is what turns "we saw no left effect" from a coverage complaint into a measurement.
- **[[wiki/concepts/constitutive-vs-enabling.md]]** — the partition this page's parietal null forces: IPL activation scales with relation count and IPL damage does not impair the relational decision, which is the signature of a readout or a background condition rather than the content, and is exactly the case that page says an activation correlate cannot settle alone. The re-sorting is now contested: focal BA 7/40 lesions take verbal transitive inference to chance with working memory matched (Waechter et al. 2013), so for that task the parietal signal behaves like content again (`T412`).
- **[[wiki/concepts/reasoning.md]]** — the deduction half this page acquired without a definition to attach it to: relational syllogisms and visuospatial analogies are damaged by the same right frontal network, and *within* deduction the determinate items behave like the non-lateralised analogy items while the indeterminate ones do not — so the truth-preserving step that page says the wiki never defines is not what the anatomy separates. The one focal-lesion study of verbal relational deduction disagrees on the posterior half: BA 7/40 damage impairs four-term transitive inference and BA 10 damage does not (Waechter et al. 2013, `T412`).
- **[[wiki/concepts/perturbation-elicitability.md]]** — the pairing that separates *steerable* from *necessary*: intracranial stimulation of frontopolar cortex changes reportable content at a rate of 0%, while a 0.33 cc lesion in the same tissue abolishes analogical reasoning specifically — so a null under focal excitation is evidence about the coding scheme and none at all about whether the component is load-bearing.
- **[[wiki/concepts/certification-instruments.md]]** *(fifth link)* — supplies `I36`'s third arm, the **response-count reversal**: make the low-structure condition require *more* responses than the high-structure one, so that any component tracking output load moves against the component tracking structure. Reference measurement: two button presses on first-order trials against one on second-order, with rostrolateral cortex up and inferior parietal and ventrolateral cortex down (Wendelken et al. 2012).
- **[[wiki/concepts/sparse-expert-routing.md]]** — the machine form of `T338`'s Position B: an integrator whose sub-populations are specialised by the provenance of their afferents is a mixture of experts whose gate is wired rather than learned, and the dorsoventral peak offset is what a fixed input-locality prior looks like in a smoothed read-out.
- **[[wiki/concepts/expected-value-of-control.md]]** — splits that page's single cost term by a crossed design: dorsolateral prefrontal activation tracks task *difficulty* while rostrolateral tracks *relational structure* independently of it, so `Cost(signal)` is a scalar placed over at least two dissociable resources, and an architecture charging one effort price cannot express the easy-relational versus hard-non-relational contrast.
- **[[wiki/concepts/latent-graph-discovery.md]]** — the problem-side taxonomy this page's `T335` cannot be seen from: matrix problems and four-term analogies share a bit-vector there (edge label latent, from pairs) and dissociate on activation here, because the taxonomy has no coordinate for whether the label is a first-order relation or a relation between relations.
- **[[wiki/entities/remerge.md]]** — bounds that page's hippocampal transitive-inference solver: with the premises on screen, chaining two relations engages RLPFC and leaves hippocampal activation unchanged, so a retrieval-time settling loop in the store is at most the memorised-premise solver; and a second-hand post-training lesion that spares transitive inference says the store builds the ordering rather than computes it at test (Wendelken & Bunge 2010).
- **[[wiki/concepts/hippocampal-long-axis.md]]** — splits that page's "anterior = transitive inference" row: on-screen encoding of ordered relations loads posterior hippocampus, while the cluster more coupled to the frontal integrator on inference trials is relatively anterior and has no activation effect of its own (Wendelken & Bunge 2010).
- **[[wiki/concepts/effort-based-decision-making.md]]** — this page's crossed dissociation is the strongest objection to that page's single demand axis: cognitive effort discounting prices one resource by titrating `N`-back load, and dorsolateral-versus-rostrolateral separation says difficulty and relational structure are independently varying costs, so an elicited `SV(load)` curve leaves the relational price unmeasured and two agents with identical curves may differ entirely on what integration costs them.
- **[[wiki/concepts/problem-framing.md]]** — the authors' reading of this page's parietal lesion result is that page's first stage localised: verbal premises must be turned into an array that exemplifies the stated order before anything is composed, and that construction step, not the composition, is what BA 7/40 damage removes (Waechter et al. 2013, untested as a step manipulation).
- **[[wiki/concepts/inter-areal-synchrony.md]]** — the band rules that a synchrony account of this network's binding must satisfy: the proposed mechanism (prefrontal nodes holding posterior item/relation codes active, RLPFC integrating over multi-band coherence) is a claim about which band carries content, and that page decides what an observed fronto-parietal coherence licenses.
- **[[wiki/entities/pam.md]]** — the model whose edge code this page's one model-based relation-identity result was scored against: BART relation vectors fit the RSA (representational similarity analysis) structure of word-pair patterns during `A:B::C:D` evaluation (Chiang et al. 2021), and the same vectors, as edges of a graph matcher, carry mapping on tasks where correspondences must be found — stories, texts and cross-mapped character sets, which this page's four-term designs never pose.
- **[[wiki/concepts/policy-abstraction-hierarchy.md]]** — the same caudal→rostral recruitment order on a different axis: that page's bands are ordered by policy order (a rule naming a rule), this page's by relation count, with premotor cortex alone at one relation and dorsolateral, inferior frontal and then rostrolateral cortex added as count rises (Krawczyk 2011). Both orderings are read from activation, so both inherit `T332`'s objection that an activation gradient carries no claim of control flow.
- **[[wiki/entities/basal-ganglia.md]]** — the one subcortical partner whose response rises with relational complexity beyond what longer processing predicts: caudate head bilaterally, alongside the prefrontal integrator, on 2- vs 1-relational matrices (Christoff et al. 2001), the same PFC + caudate pair that alone tracks Tower of London complexity (Dagher et al. 1999, second-hand). `(brainstorm)` This makes the caudate–prefrontal loop a candidate gate on when the integrator is called.
- **[[wiki/entities/lateral-frontoparietal-network.md]]** — the tissue this operation is measured in, and the page these sections were split from: its rostrolateral node is the candidate integrator, its parietal node the candidate relation store, and its coupling to the default and dorsal attention networks decides which content feed the integrator reads.
- **[[wiki/entities/lateral-frontal-pole.md]]** — the same tissue as the candidate integrator, read from the decision-making literature: its multi-filter decomposition is one of this page's three mechanism readings, and its analogy lesion discrepancy is the Urbanski against Mole contradiction this page holds from both primaries (`T336`).
- **[[wiki/concepts/abstraction-graph.md]]** — this operation is what two rows of that page's requirements table ask for: alignment (which element of an instance fills which named variable) and width (several mutually irreducible structures held apart while a conclusion forms).
