# Head-Direction System — An Integrator Whose Velocity Input Is Not a Sensor Reading

**The chain of brainstem, hypothalamic, thalamic and parahippocampal populations that holds one allocentric heading variable as a single activity bump on a ring: vestibular nuclei → nucleus prepositus / supragenual nucleus → dorsal tegmental nucleus ↔ lateral mammillary nucleus → anterodorsal thalamus → postsubiculum → retrosplenial and entorhinal cortex. The signal has two parts: a direction integrated from self-motion, and an anchor that fixes its reference frame. The textbook input is vestibular angular velocity, but the first central vestibular stage cancels ~70% of the signal whenever the movement is self-generated. So whatever drives the ring during active behaviour is not a plain sensor reading.**

> **Provenance.** Cullen & Taube 2017, *Our sense of direction: progress, controversies and challenges*, Nat. Neurosci. 20(11) (`raw/cullen-2017-our-sense-of-direction-progress-controversies-challenges.md`). This is a Perspective, not new data. It joins two literatures that rarely cite each other: monkey vestibular-nucleus single units recorded during active versus passive motion (Cullen), and rat head-direction lesion and recording studies (Taube). Box 1 and Figures 1–3 are images or missing from the clip. Taube is an author on most of the rat lesion results the wiki already cites on [[wiki/entities/mammillary-bodies.md]] and [[wiki/entities/anterior-thalamic-nuclei.md]] (Stackman & Taube; Golob & Taube; Goodridge & Taube), so this source does not check those pages independently.
>
> **Second source.** Shinder & Taube 2014, *Resolving the active versus passive conundrum for head direction cells*, Neuroscience 270:123–138 (`raw/shinder-2014-resolving-active-versus-passive-conundrum-head-direction-cells.md`). A review written three years earlier that states the same conundrum from the rat side. It adds the stage-by-stage angular-head-velocity record, the only active-versus-passive data from the integrator's input stage (dorsal tegmental nucleus), velocity storage, and four candidate resolutions. Same lab as the first source (Taube), so it is not an independent check; several of its dorsal-tegmental results are the lab's unpublished preliminary data. Figures are images in the clip.
>
> **Third source.** Shinder & Taube 2014, *Self-motion improves head direction cell tuning*, J. Neurophysiol. 111(12):2479–2492 (`raw/shinder-2014-self-motion-improves-head-direction-cell-tuning.md`), cited below as **2014b**. Primary data: 55 `AD` heading cells, 9 head-fixed, body-restrained rats, held still after passive rotation. Same lab again (Taube), so not independent.
>
> **Fourth source.** Dale & Cullen 2017, *The ventral posterior lateral thalamus preferentially encodes externally applied versus active movement*, Cereb. Cortex 29(1):305–318 (`raw/dale-2017-ventral-posterior-lateral-thalamus-encodes-externally-applied-vs-active-movement.md`). Primary data: 42 vestibular neurons in the ventral posterior lateral thalamus (`VPL`) of 2 macaques. It covers the **posterior** pathway, not the heading chain. Cullen lab, so it does not check the monkey vestibular-nucleus results in Cullen & Taube 2017 independently. Equations and figures are images in the clip.
>
> **Fifth source.** Dugué, Tihy, Gourévitch & Léna 2017, *Cerebellar re-encoding of self-generated head movements*, eLife 6:e26179 (`raw/dugue-2017-cerebellar-re-encoding-self-generated-head-movements.md`). Primary data: 86 units in caudal cerebellar vermis (lobules IX–X, nodulus/uvula) of 16 freely moving rats, with a head-mounted inertial sensor. Independent of the Taube and Cullen labs (Léna lab, Paris). It records the cerebellar stage on the heading input path, not heading cells. Figures and videos are images in the clip.
>
> **Sixth source.** Pak, Aarse, Zhu, Noel, Carrillo Segura, Fenton & Angelaki 2026, *Active locomotion predictively rescues head direction attractor dynamics in head-fixed mice*, bioRxiv 10.64898/2026.01.12.698940 v1, preprint, not peer-reviewed (`raw/pak-2026-active-locomotion-rescues-head-direction-attractor-dynamics-head-fixed-mice.md`). Primary data: Neuropixels 2.0 in anterodorsal thalamus, 9 mice, 359 heading cells (11–40 simultaneous). Independent of the Taube and Cullen labs (Angelaki lab). Equations are images in the clip; 2 figure images are placeholders, captions present.
>
> **Seventh source.** Hijazi, Jiang, Wülfing, Quach, LaChance, Hasselmo & Viney 2026, *Diversity and sensorimotor specialization of head direction cells in the mouse thalamus*, Curr. Biol. (`raw/hijazi-2026-diversity-sensorimotor-specialization-head-direction-cells-mouse-thalamus.md`). Primary data: 120 `AD` heading cells from head-fixed mice on a running disc, rotated passively by hand. Glass-electrode recording plus juxtacellular labelling (43 cells recovered), slice patch-clamp (34 cells) and viral tracing; 66 mice in total. Independent of the Taube, Cullen and Angelaki labs (Viney lab, with Hasselmo). Figures and the supplementary tables are images or attachments in the clip; the text carries the statistics.

Why this earns a page. "Head direction" appears on ~45 wiki pages. The circuit is covered node by node: the fly ring ([[wiki/entities/fly-central-complex.md]]), the mammillary generator ([[wiki/entities/mammillary-bodies.md]]), the thalamic manifold ([[wiki/entities/anterior-thalamic-nuclei.md]]) and the cortical stabiliser ([[wiki/entities/retrosplenial-cortex.md]]). No page covers the system end to end, and none asks what rides its input wire. This source does both. The second question is `T408`.

---

## The chain

| Stage | Cells | Role | Key evidence |
|---|---|---|---|
| Vestibular labyrinth | Semicircular canals: 3-D rotational velocity. Otoliths: 3-D linear acceleration, gravity included | Sensor | Bilateral labyrinth lesions abolish anterodorsal heading. Canal occlusion, canal inactivation and horizontal-canal-deficient mice all abolish heading in anterodorsal thalamus or postsubiculum |
| Vestibular nuclei | `VO` (vestibular-only), `VOR` (vestibulo-ocular reflex: position-vestibular-pause `PVP` and floccular-target `FTN` neurons) | First central stage, multimodal: head, body and gaze motor commands, neck proprioception and visual input converge here | See the conundrum below |
| Nucleus prepositus (`NPH`), supragenual nucleus (`SGN`) | Angular-head-velocity (`AHV`) cells. In the monkey, most `NPH` cells respond only to eye movement; ~20% respond to eye and vestibular input | Relay to the attractor; `NPH` is also the oculomotor integrator | Lesions here leave the heading signal **drifting** rather than abolished (lesion logic below) |
| Dorsal tegmental nucleus (`DTN`) ↔ lateral mammillary nucleus (`LMN`) | `AHV`, heading, head pitch | **Hypothesised ring-attractor site**, because the two nuclei are reciprocally connected. The source cites a dissent (Peyrache et al.) without stating it | [[wiki/entities/mammillary-bodies.md]] |
| Anterodorsal thalamus (`AD`) | ~50% "classic" heading cells in rodent, high signal-to-noise | Rostral relay; one-variable population at the covariance level. Split into at least two output streams by cell type (Hijazi et al. 2026, below) | [[wiki/entities/anterior-thalamic-nuclei.md]] |
| Postsubiculum (~25% heading cells), parasubiculum, retrosplenial, entorhinal and medial precentral cortex, striatum | Heading cells in every one of them. Peak rates range from a few to >100 spikes/s and tuning widths vary, with no known functional role for either. In `AD`, rate and width go with cell type and target (below), but the role is still unmeasured | Consumers | — |
| Landmark entry | Visual cortex → dorsal presubiculum (less → retrosplenial) → **top-down to `LMN`** | Anchoring | The visual correction enters at the cortical end and descends to the attractor |

Heading cells respond to landmarks and to the gravity axis, **not** to the geomagnetic field.

**Two routes from the presubiculum into the store** (van Strien et al. 2009, rat tracer compilation, [[wiki/entities/hippocampal-formation.md]]). (i) **Direct:** all presubicular and parasubicular layers project to the dentate gyrus, CA3, CA1 and the subiculum. (ii) **Via the entorhinal cortex:** superficial presubiculum → medial-entorhinal layers I–III, deep presubiculum → all medial layers, then layer II/III → hippocampus ([[wiki/entities/entorhinal-cortex.md]]). Heading from the mammillary bodies is needed for place- and grid-cell function. Presubicular heading is important but not indispensable for CA1 place fields (Calton et al. 2003). **A third route skips the presubiculum:** medial, calretinin-positive `AD` cells project to the deep layers of caudal medial entorhinal cortex (Hijazi et al. 2026, below), so the entorhinal cortex also receives heading straight from the thalamus. The decisive comparison has not been run. First, check whether presubicular lesions change medial-entorhinal spatial firing. If they do not, the direct route dominates. If they do, compare CA1 after presubicular, selective medial-entorhinal (Brun et al. 2008) and combined lesions. Because of the direct route, the authors predict that presubicular lesions also change dentate, CA3 and subicular firing. For a builder, the open question is whether heading reaches the store **raw**, or only **after it has been bound to position** by the grid layer.

---

## Two components, and the lesion logic that locates the attractor

The source splits the signal into **(i) the directional signal**, which in theory integrates self-motion, and **(ii) its anchoring to a source**, which fixes the reference frame. The two can be lesioned separately, and that is how the attractor is located:

| Lesion site relative to the attractor | Predicted downstream signal |
|---|---|
| Inside the attractor, or downstream of it | Directional firing disrupted or lost |
| Upstream (afferent) | Recurrent connections intact, but external input can no longer drive or reset the bump. The bump **drifts around the ring**: the network is "untethered" |

`NPH` and `SGN` lesions give the untethered pattern. So the attractor sits downstream of them, consistent with `DTN` ↔ `LMN`.

**The same lesion logic run on the rest of the chain** (Jankowski et al. 2013, review; Taube-lab and Clark & Taube results):

| Lesion | Effect | Reading |
|---|---|---|
| `DTN` or `LMN` (bilateral) | `AD` heading abolished | Generator below `AD` |
| `AD` | Heading abolished in postsubiculum, parasubiculum and superficial medial entorhinal cortex | Ascending dependence |
| Postsubiculum | Subcortical heading intact | No descending dependence for the *direction* |
| Postsubiculum or retrosplenial cortex | `AD` cells lose **landmark control** of their tuning | The *anchor* is cortical and descends |
| Medial entorhinal cortex | `AD` tuning only mildly affected; no clear loss of landmark processing or angular path integration | Top of the hierarchy, a consumer |
| Lateral dorsal thalamus | Postsubicular heading barely affected | `AD`, not lateral dorsal thalamus, feeds the postsubiculum |
| Vestibular hair cells (neurotoxic) | `AD` directional tuning lost for ≥3 months. A new class of **non-directional bursting cells** appears. Vision, touch and smell do not compensate | The velocity source is not substitutable |
| Otoconia-deficient *tilted* mice | Directional cells present but **unstable across sessions**: tuning holds within one session and is lost between sessions | Otolith (gravity) input is needed for the anchor to persist across sessions, not for the direction itself |
| `AD` (effect on hippocampus) | Place fields survive but are degraded and **more directional** (Calton 2003) | The store keeps its map but loses part of its heading-invariance |

The table splits the two components by lesion site: direction ascends from the brainstem, anchor descends from cortex.

**(brainstorm) An ablation instrument for trained networks.** "Drift versus loss" tells *severed input* apart from *destroyed integrator* without reading any weights. Ablate the inputs to a recurrent module in a trained model. If the state persists but random-walks, the module is the integrator and the ablated block was its velocity source. If the state collapses, the integrator is at or below the cut. The test is cheap, and it would make the attractor criteria on [[wiki/concepts/attractor-identification.md]] usable on models. No machine study in the wiki runs it.

---

## The conundrum: the sensor that drives the integrator cancels self-motion

| Measurement | Result |
|---|---|
| Vestibular nerve (eighth-nerve afferents), monkey | **Identical** for active and passive rotation and translation, and independent of gaze |
| `VO` neurons, head-unrestrained monkeys (several species) and mice | Responses **~70% attenuated** during active head movement, for rotation and for translation |
| Condition for the cancellation | It occurs **only when neck-proprioceptor activation matches the motor-generated expectation**. It is cerebellum-dependent and happens at the first central synapse |
| Recalibration | A constant resistive torque halves head motion. Vestibular-nucleus neurons at first respond as if the movement were passive. Cancellation returns over **~40–50 head movements**, on the same time course as behavioural learning: a fast forward-model update |
| `PVP` neurons | Suppressed by an inhibitory gaze command during every saccade and smooth pursuit |
| `FTN` neurons | Carry gaze-related as well as vestibular signals |
| Otolith input to the vestibular nuclei | Also strongly attenuated during voluntary changes of head position |

**The source's conclusion.** During voluntary behaviour, none of the three monkey vestibular-nucleus output classes carries purely vestibular information. `VO` is attenuated, and `PVP`/`FTN` carry gaze. Yet heading needs the vestibular system:

| Heading-cell result | Implication |
|---|---|
| Tuning is retained under passive rotation, where only vestibular cues are present | Vestibular input alone can drive the ring |
| Rats moved by cart to a novel room: preferred directions are **unstable**. Rats that walk there: **stable** | A normal vestibular signal is not sufficient. Proprioception or efference copy is needed to carry orientation into a new environment |
| Active-versus-passive heading differences are mixed: attenuated when passive in towel-restrained rats; similar in head-fixed `AD` | Unresolved |
| Numbers, `AD` (Jankowski et al. 2013): tight trunk restraint, head free → near-complete suppression when passive (Taube 1995; Knierim 1995). Unrestrained passive → peak rate −27%, tuning kept (Zugaro 2001). Loose restraint → −23% (Bassett 2005). Trunk and head fixed → **no** reduction, also in the dark (Shinder & Taube 2011) | The size of the effect follows the restraint, not the active/passive contrast. Restraint is a confound, and in the head-fixed case vision, motor and proprioceptive input are not needed for tuning |
| Head-fixed controls (Shinder & Taube 2011a, via Shinder & Taube 2014): `AD` cells' angular-head-velocity sensitivity is also unchanged under head-fixed restraint, so a different velocity distribution does not explain the hand-held drops. Naive and acclimated rats do not differ, so stress does not either. Preliminary: head-fixed `DTN` heading cells are also unattenuated | Why hand-held restraint lowers firing remains unexplained |

**What the cancellation is keyed to** (Shinder & Taube 2014). Monkey `VO` suppression is near-complete in ~75% of cells; the other ~25% are attenuated by only 20–75% (McCrea et al. 1999). Suppression occurs only when the neck turns the head on the body. A monkey that steers its chair by hand, turning head and body together with no neck rotation, shows none (Roy & Cullen 2001). So the cancelling signal is the efference copy of the **neck** motor command, not a higher-order plan of head-in-space motion. In mice, ~70% of `VO` cells are bimodal vestibular–neck cells. During active rotation their neck sensitivity is unchanged and their vestibular sensitivity drops, so they encode **head-on-body** rotation (Medrea & Cullen 2013). Heading cells code head-in-world direction independent of neck angle, so this signal is the wrong variable for the integrator.

**Two candidate answers, neither tested.** (i) Mouse `VO` neurons, unlike monkey ones, carry a **static neck-position** signal that is unchanged between active and passive motion. (ii) The residual ~30% is **up-weighted** in the active condition and/or combined with proprioceptive and efference signals inside the heading network, so the input is decoded according to context. The source asks which circuit would do this and has no answer. Registered as `T408`. Shinder & Taube 2014 lists four candidates (table below); (i) is weakened by the head-on-body result above.

---

## The velocity wire, stage by stage (Shinder & Taube 2014)

| Stage | Angular-head-velocity (`AHV`) cells | Other content | Note |
|---|---|---|---|
| Medial vestibular nucleus | `PVP`, `VO`, eye-head (`EH`) classes, all modulated by passive rotation in darkness | `PVP`/`EH` vestibular modulation suppressed during gaze shifts until the eye is stable in space; `VO` suppressed for the whole movement | Some cells gravity-referenced (Yakusheva et al. 2007); site of velocity storage |
| `NPH` | Monkey: position and burst-position cells (eye only) plus eye-head cells, one turn direction only; ~half of those insensitive to eye position (effectively `NPH` `VO`). Rodent: 30% eye-head. At fixed rotation frequency, 7/10 cells *decrease* firing with head velocity, 2/10 increase | Eye velocity, visual motion, neck proprioception | Only 6.6% show velocity storage; output to abducens is inhibitory. Lesion: fewer `AD` heading cells, preferred directions unstable in darkness |
| `PGRNd` | Cat: 37% orienting eye–neck cells, active gaze shifts only, no vestibular sensitivity; 14.7% of the rest vestibular under passive rotation. Rat (unpublished): asymmetric `AHV` cells | Head, eye, neck rotation | Projects to `NPH` and `SGN`; could impose or cancel active-motion suppression there. Frontal eye fields also project to both |
| `SGN` | **No published recordings.** Unpublished: many asymmetric `AHV` cells | — | Lesion disrupts `AD` heading; partial sparing → fewer heading cells, unstable preferred directions |
| `DTN` | ~75% of cells. Bassett & Taube 2001: majority symmetric (all positive slope), ~36% asymmetric, 9/11 asymmetric favour contralateral turns. Sharp et al. 2001b: 35/35 asymmetric, ipsilateral bias | **Multimodal**: `AHV` cells also carry pitch, translation or heading | Integrator's input stage |
| `LMN` | ~44% of cells. **Symmetric**: insensitive to turn direction; half increase and half decrease firing with speed | **Unimodal**: little pitch or heading convergence on `AHV` cells. Head-pitch cells all peak at nose-up −90° | Heading cells here and in `AD` are mildly `AHV`-modulated |

**Reading the progression.** Ascending, the code goes from one-direction, multimodal cells to direction-insensitive, single-variable cells. The source proposes a circuit for the switch: inhibitory, contralaterally biased `NPH` eye-head output converging with excitatory, ipsilaterally biased `SGN` output, which crosses to the contralateral `DTN`. Untested.

**(brainstorm) The ring's input arrives as sign and magnitude on separate cells.** A symmetric `LMN` `AHV` cell carries `|ω|`, which cannot be integrated into a heading. The sign has to come from the asymmetric `DTN` cells. So the top velocity stage looks like a polar split of the input, `ω = sign × |ω|`, and the unsigned half would act as a gain on the bump shift, not as a drive. No model in the wiki splits its velocity input this way. The copy-and-offset shift mechanism drives opposing copies differentially with one signed velocity ([[wiki/concepts/path-integration.md]]).

**An instrument confound across the table.** The brainstem stages were characterised with passive sinusoidal rotation, one frequency and amplitude at a time. `DTN` and `LMN` were recorded in freely moving rats. Natural head movements couple frequency to amplitude (at 10°/s, a 0.1 Hz sinusoid gives 6.3°/s² of acceleration, a 2 Hz one 125.7°/s²), and the vestibular system does not sum mixed frequencies linearly (Massot et al. 2012). So stage-to-stage comparisons of tuning are not like for like. **(brainstorm)** The machine version is an `L0-INSTR` hazard: a module characterised with factorial parametric probes is mispredicted on natural input where those parameters co-vary ([[wiki/concepts/representation-probing.md]]).

### Active versus passive at the integrator's input stage

| Study | `DTN` result |
|---|---|
| Sharp et al. 2001b, hand-held restraint, 12 asymmetric `AHV` cells | 8 **lost** `AHV` sensitivity when passive; 4 kept it (2 unchanged; 2 reversed their preferred turn direction or lost it later in the session); none increased. Rats often struggled, so the passive condition was not clean |
| Taube lab, full head-and-body restraint, unpublished | Replicates the common response, plus cells with weak `AHV` tuning when active and **strong** tuning when passive (Fig. 2G), and one cell whose asymmetry reversed (Fig. 2E) |

A relayed `VO` signal predicts *stronger* `AHV` firing under passive rotation. Most `DTN` cells show the opposite. So the input stage changes with the condition, in both directions across cells, while `AD` heading under head-fixed passive rotation does not. Whatever resolves the conundrum sits between `DTN` input and `AD` output, or in a population sum that hides the per-cell changes. Evidence weak: one hand-held study plus unpublished data.

### Four candidate resolutions (non-exclusive)

| # | Mechanism | Machine form | Relation to `T408` |
|---|---|---|---|
| 1 | **Distributed sum.** The ascending signal sums several cell types and nuclei (`VO`, eye-head, eye–neck; `NPH`, `SGN`, `PGRNd`), some non-vestibular (proprioception, efference copy), each encoding a component of head motion; `DTN` as the summation site | `a_t = Σ_k w_k s_k` with fixed weights | Position B, sum form |
| 2 | **Spared subpopulation.** The `VO` cells attenuated only 20–75% feed the heading path | `a_t` = the non-cancelling minority of the sensor channel | Position A |
| 3 | **Gated switch.** `VO` input drives the ring under passive motion, another source (`PGRNd`, cerebellum) under active motion; efference copy does not encode motion, it selects the source | `a_t = g·s_passive + (1−g)·s_active`, `g` from efference | A third form, not stated by either position |
| 4 | **Compensation.** The ring receives the altered input and reinterprets it per condition from visual, motor and proprioceptive context | `a_t = D(s_t; c_t)`, a context-conditioned decoder | Position B, decoding form (Cullen & Taube's (ii)) |

The authors favour 2 and 1 together. Their argument for vestibular primacy: passive head-fixed tuning is intact with motor and proprioceptive input absent, and vestibular lesions abolish heading under active motion, so non-vestibular cues cannot replace the vestibular signal. They frame the conundrum as one case of a general problem: one head movement is coded differently by sensory neurons depending on behavioural context, and heading must come out the same.

**(brainstorm) Telling 3 from 1 and 4.** Use a movement that is partly self-generated, such as an active head turn during imposed body rotation. A switch (3) assigns the whole movement to one channel, so heading errors are all-or-none per condition. A sum (1) or decoder (4) gives errors that scale with the self-generated fraction. The chair-steering result (head and body turned together, no neck motion, no cancellation) shows the gate signal is the neck command alone, which is the variable to manipulate.

### Velocity storage: the input is already an estimate

The canal signal is brief. Brainstem **velocity storage** extends it in time. Velocity storage is read as a by-product of an internal model that resolves ambiguous vestibular input using the prior estimate of orientation and motion, referenced to gravity through cerebellar nodulus and uvula (Laurens & Angelaki 2011). Cutting the commissure between the vestibular nuclei, which disrupts velocity storage, makes heading-cell preferred directions **drift continuously in the direction of movement**. Drift onset is abrupt and usually follows low-frequency, long-duration head turns. So the ring receives the velocity-storage-extended signal. Only 6.6% of `NPH` cells show velocity storage, so the extension is computed in the vestibular nuclei, before `NPH`/`SGN`.

**(brainstorm) A second sense in which `a_t` is not a sensor reading.** Separate from `T408`'s cancellation, and present under passive motion too: the integrator's input passes through a state estimator that compensates the sensor's high-pass dynamics with a prior. Removing the estimator under-signals slow rotation, and an integrator fed by it drifts. A machine integrator fed by a high-pass sensor needs this filter in front, or slow motion is lost.

---

## With no motion: the direction is held, the contrast is not (Shinder & Taube 2014b)

The ring is supposed to hold its state with zero velocity input. Test: rotate a head-fixed, body-restrained rat back and forth by hand for ~30 s, then stop it facing the cell's preferred direction, or 90° counter-clockwise from it, and hold it still for 30 s. A ~100° cue card stays visible throughout, in a 76-cm cylinder. Recordings are from `AD`.

**Tuning while moving** (40 cells, each recorded in all three conditions):

| Condition | Peak (spikes/s) | Background (spikes/s) | Firing range | Rayleigh `r` |
|---|---|---|---|---|
| Active foraging | 56.0 ± 4.8 | 1.1 ± 0.2 | 117.7° | 0.80 |
| Passive rotation (head-fixed) | 55.3 ± 3.6 | 1.8 ± 0.3 | 132.4° | 0.76 |
| Passive rotation within the braking protocol | 67.0 ± 3.9 | 0.7 ± 0.1 | 123.7° | 0.84 |

**After the brake** (% of the cell's peak firing rate under passive rotation):

| Epoch | Stopped facing the preferred direction (22 cells) | Stopped 90° away (19 other cells) |
|---|---|---|
| 100 ms before the brake | 92.0 | 3.6 |
| First 100 ms after | 87.1 (n.s.) | 1.4 (n.s.) |
| 0–1 s | 74.4 (`p` = 0.03) | 3.7 |
| Slope, 0–4 s | **−10.7 %/s** | **+3.2 %/s** |
| Plateau, 5–29 s | **42.4** (cells range ~10–70) | **14.0** = 9.5 spikes/s = **~7× background** (cells range 1–33%) |
| Slope, last ~25 s | −0.11 %/s (flat) | −0.03 %/s (flat) |

**Static placement** at 8 directions 45° apart, 30 s each, which isolates direction from braking:

| Between placements | At the preferred direction | 90° away |
|---|---|---|
| ~1 s, 45° step (30 cells) | 51.0% of passive peak (49.6% of active peak) | 11.8%; ≥90° directions average ~3× passive background, ~5.7× active background |
| 30 s of back-and-forth rotation (18 new cells) | 69.0% | 18.2%; ~9× passive background |

| Property | Result |
|---|---|
| Onset | Nothing changes for ~100 ms; contrast then relaxes over **~4 s** to a stable plateau |
| Preferred direction | Kept. First and last placements at 0° agree (`r` = 0.82, slope 0.89); no peak appears at 45° or 315° |
| Plateau fluctuations | Aperiodic: interpeak intervals match a shuffle. Fewer peaks off-direction than on-direction. They vary from trial to trial within a cell |
| Plateau level | Weakly predicted by the pre-brake rate (`r` = 0.45–0.53, against 0.77 for 100 ms before vs after the brake). Unchanged by 5 months of protocol experience (0.47 / 0.44 / 0.42, `p` = 0.89) |
| 30 s of rotation between placements | Raises firing in **every** direction. A positive offset that leaves the peak-to-background separation unchanged. Origin unknown |
| Earlier adaptation result | Taube & Muller 1998, freely moving rats, 0.33–2 s epochs: ~11% `AD` adaptation, none in postsubiculum, not replicated in a second data set. 2014b: the window was too short to see a ~4-s process |

**What the authors rule out.** The preferred direction is not drifting or shifting. A slow drift would end at background, but the plateau sits ~35× above background. A fast drift would give periodic bursts, equally often on and off the preferred direction; the bursts are aperiodic and rarer off it. A jump to a new direction would leave off-field rates at zero, contradict the visible cue card, and show a shifted peak in the 45° steps. Post-rotatory vestibular firing is also excluded, because it needs sustained rotation in one direction. The account left: **the observed rate is intrinsic recurrent feedback plus angular-velocity input.** Remove the input and the rate falls to what the recurrence sustains alone. Cells differ in how much their inhibition relaxes, which explains the spread of plateau levels. One alternative from the introduction is that the tonic firing of `DTN` angular-velocity cells at rest (5–20 spikes/s) holds the state. That drive should be present at rest here too, yet contrast still falls, so at most it sustains the plateau.

**Reconciles an earlier line.** "Heading firing stays constant in motionless rats" (Shinder & Taube 2011b, under *Head or gaze?* below) is true of the plateau only, after a ~4-s settle and at about half the contrast.

**The authors' behavioural reading.** Lower contrast means each spike says less about heading. Human VR without self-motion gives orientation errors and less efficient search (Chance 1998; Klatzky 1998; Ruddle & Lessels 2006). With optic flow alone, turns, distance reproduction and triangle completion are all worse than with self-motion cues (Riecke 2002). Hippocampal place cells, by contrast, work in VR without self-motion (Harvey 2009). The authors suggest the heading system supplies the **orientation invariance** of spatial memory, so a view learned while motionless transfers less well to other orientations. Not tested here.

**(brainstorm) The zero-input persistence test has two read-outs, and this system passes only one.** Zero the velocity input of a ring attractor and ask two things: does the bump stay where it was (position), and does it stay as sharp (contrast)? In the measured system the position is held and the contrast relaxes to about half, on a ~4-s time constant. A ring whose height is set by the recurrence alone would keep both. So the velocity channel carries a contrast-maintaining **gain** as well as the shift. The symmetric `LMN` speed cells above, which carry `|ω|`, are a candidate carrier. But half of them *decrease* firing with speed, so the sign of their gain effect is not given. This is a machine instrument point ([[wiki/concepts/attractor-identification.md]], C3): "the state survives zeroed input" must report both numbers.

**(brainstorm) Bump contrast is not posterior precision.** If bump height encoded certainty, it should *fall* during motion, when integration error accumulates, and hold at rest, when nothing is being integrated. The measurement goes the other way: contrast is high while moving and low while still. A model that reads its ring's peak-to-background ratio as confidence would therefore be miscalibrated by motion state. This is an `L0-INSTR` hazard for any probe that equates activity amplitude with certainty ([[wiki/concepts/representation-probing.md]]).

**(brainstorm) Landmark and contrast travel on separate channels.** The cue card was in view throughout and the preferred direction did not move, so the visual anchor kept *where* the bump sat. It did not keep *how sharp* the bump was. Anchoring (component ii above) fixes position only. Sharpness depends on the self-motion channel.

---

## Head-fixed and still: the ring loses its shape, and movement restores it before it starts (Pak et al. 2026)

The same contrast loss in a second species, a second lab and a population read-out. Mice forage in four conditions, and the same cells are tracked across them:

| Condition | Head-on-body motion | Vestibular rotation | Abbreviation |
|---|---|---|---|
| Real arena, light / dark | Free | Full | RL / RD |
| Real arena, head fixed to a wheeled carriage | None (pitch, roll, yaw) | Yaw, from whole-body turning | RL-Hfix |
| 2-D virtual reality on a ball, head on a yaw bearing | Yaw only; pitch and roll fixed | Yaw | VR-YawFree |
| Same, bearing clamped | None | **None**: a turn is made by running obliquely on the ball, which rotates the scene | VR-YawFix |

Read-outs: pairwise Kendall `τ` between heading cells (20-ms bins); Isomap embedding (5-D) plus persistent homology, with the ring scored by the length of the `H1` bar; an **off-manifold index** = fraction of samples whose radius from the manifold centre falls below a threshold (0 = on the ring, 1 = at the centre).

### Single cells pass, the population fails

| Comparison | Single-cell tuning | Population |
|---|---|---|
| RL → VR-YawFree | 84% of cells stay heading cells (RL → RD: 89%). Peak rate (`p` = 0.02) and Rayleigh length (`p` = 0.006) **higher** in VR | Pairwise `τ` weaker than RL (`p` = 0.008) and RD (`p` = 0.01); RL vs RD n.s. Pairs **remap**: strongly correlated pairs become weak or anti-correlated (`p` = 1.1e-6). `H1` bar absent; off-manifold index higher (`p` = 0.009) |
| RL → RL-Hfix (real room, no VR) | Still-state peak rate not different from RL; running sharpens tuning only with the head restrained (Fig. S4) | Same pattern: weaker `τ` (`p` = 0.008), remapping (`p` = 1e-4), off-manifold index higher (`p` = 0.0002). So the cause is head fixation, not the virtual world |
| VR-YawFree → VR-YawFix | Tuning lost (peak `p` = 3e-9; Rayleigh `p` = 9e-26) | No ring in either state (5 sessions, Fig. S6) |

### The failure is confined to immobility

| Test | VR-YawFree | RL-Hfix | RL (head free) |
|---|---|---|---|
| `H1` length, stationary vs running | Shorter when still (`p` = 0.002, n = 15 sessions) | Shorter (`p` = 0.01) | n.s. (`p` = 0.13–0.45) |
| Decoding error, stationary vs running | Larger (`p` = 6e-5) | Larger, n.s. (`p` = 0.057) | n.s. |
| Pairwise `τ` | Reduced only when still (`p` = 2.4e-4); while running equal to RL (`p` = 0.21) | Reduced when still vs running and vs RL still (`p` = 0.007 each) | Stable |
| Off-manifold index vs `Δτ` (run − still), per session | Correlated (`p` = 0.03) | `r` = 0.70 (`p` = 0.04) | `r` = 0.11, n.s. |
| Mean heading-cell rate | Unchanged | Unchanged | — |

**What moves the population off the ring** (220 stationary epochs). As the manifold radius falls, cells preferring the current heading (±45°) fire less and the other cells fire more (radius–gain correlation, preferred vs non-preferred, `p` = 2e-23; RL-Hfix `p` = 3e-10). That is the 2014b signature (peak down, background up), seen here as the population state moving to the ring's centre.

### What rescues it

| Epoch (thresholds 4 cm/s, 20°/s) | Ring |
|---|---|
| Still | Off-ring |
| Rotation only (heading changes) | Restored (VR `p` = 0.004; RL-Hfix `p` = 0.003) |
| **Running without rotation (heading constant)** | Restored (VR `p` = 0.002; RL-Hfix `p` = 2e-5). The authors call it further from the still state than rotation-only, on the two `p`-values alone |
| Running + rotation | Reference (most ring-like) |

- Across a 4 × 4 grid of speed and angular-velocity thresholds, the ring tracks **linear speed** more than angular velocity.
- **Timing.** On 25 still-to-run transitions with heading held (azimuth circular standard deviation < 2° for 1.5 s), the manifold radius rises **~550 ms before running starts** (cross-correlation lag). The transitions were selected for an off-ring start (radius < 0.3) and a significant cross-correlation.
- **The rescue needs a vestibular channel.** In VR-YawFix running does not restore the ring.

**The authors' account.** (i) Head fixation removes pitch and roll, so the network loses a gravity anchor (otolith-impaired animals have unstable heading; tilt tuning exists). (ii) An efference copy of the coming locomotor command, or a prediction of its reafference, stabilises the ring. Motor signals are "stabilizing inputs", not drivers. (iii) A ring model (100 heading cells, 101 velocity cells, Gaussian recurrence, global inhibition, landmark input) reproduces the still-state effects when the recurrent weights are **shuffled and excitation raised** during stillness. The discussion calls this "weakening" the recurrence. The switch is imposed by hand, so the model shows that a recurrence change is sufficient; it says nothing about what drives it.

**What this changes on this page.**

| Earlier reading | After Pak et al. 2026 |
|---|---|
| 2014b: contrast falls when the velocity input is removed | Replicated in head-fixed mice. Not seen in head-free mice that stop running, but RL still epochs were split by linear speed only, so head turns at rest are not excluded |
| (brainstorm, 2014b section) The velocity channel carries the contrast gain; symmetric `LMN` `\|ω\|` cells are a candidate carrier | Running with **no rotation** restores contrast, better than rotation does. So the gain carrier is not, or not only, angular velocity. A locomotor-state signal is enough |
| Restraint confound (table above): the effect follows the restraint | Refined: under head fixation it follows **restraint × stillness**. Head-fixed recordings taken during motion (Shinder & Taube 2011's passive rotation, all running epochs here) see a normal ring |
| Fly and human-fMRI compasses are measured in mismatched setups | A direct mammalian measurement of what head fixation does: the single-cell read-out passes and the population ring fails at rest |

**Weak points.** Preprint. Arousal is not excluded: there is no pupil or neuromodulatory measure, and the ~550-ms lead fits a preparatory-state ramp as well as an efference copy. The Results text says the Isomap input includes non-heading cells, the Methods say heading cells only. VR-YawFix is 5 sessions in two VR worlds. Rotation-only rescue is shown for **active** yaw only. Imposed rotation was not tested, so the experiment does not separate self-generated from imposed motion.

**(brainstorm) The ring has a gain input separate from its velocity input, and the gain input is prospective.** Write the update as `z_t = f(g_t · W z_{t−1} + B a_t + I_t)`, with `a_t` the angular velocity, `I_t` the landmark, and `g_t` a recurrent gain. The data constrain `g_t`. It is high when the head is free, whatever the locomotor state. Under head fixation it is high only when the animal moves or is about to. It is set by linear locomotion as well as rotation, and it rises ~0.5 s before movement. So `g_t` is not a function of `a_t`. A machine reading: an integrator's recurrence can be sharpened by the policy's **pending** action, before any self-motion arrives to integrate. That makes the policy a reader-and-writer of the integrator's gain at `L2`, a wire no model in the wiki has. The data do not say whether `g_t` is one scalar (as in the model's global excitation) or acts on the recurrence per pair, which the pairwise remapping suggests.

**(brainstorm) Two sufficient sources for one stabiliser.** Head-free animals keep the ring at rest; head-fixed ones need movement. So something present only with the head free (graviceptive tilt, head-on-body proprioception, small head movements) and the motor/preparatory signal can each hold `g_t` up, and the ring fails only when both are absent. Same shape as the anchor-plus-velocity redundancy in the lesion table: one target, two inputs, either one enough.

---

## One relay, several streams: cell types in the anterodorsal nucleus (Hijazi et al. 2026)

The authors count a "cell type" only when firing, axonal projection and neurochemistry all agree. They record a single cell, label it, then recover its marker and axon.

### Two populations, sorted by calretinin

About 30% of `AD` cells are calretinin-positive (`CR+`; 122 ± 23 of 472 ± 103 nuclei, 3 mice; 13/42 labelled heading cells). They form a medial band next to the stria medullaris. Calretinin-negative (`CR−`) cells dominate laterally.

| | `CR+` (medial) | `CR−` (lateral) | Test |
|---|---|---|---|
| Peak rate in vivo | 7.0 [3.6–16.8] Hz, n = 8 | 28.7 [9.8–50.9] Hz, n = 25 | `p` = 0.031 |
| Tuning width | 57.9 ± 11.5° | 129.6 ± 14.6° | `p` = 0.012 |
| Spikes per rebound burst (100-ms hyperpolarisation, slice) | 0.2 ± 0.2, n = 5 | 2.0 ± 0.4, n = 13 | `p` = 0.010 |
| Spike width; maximum firing rate (slice) | 0.70 ms; 96 Hz | 0.53 ms; 130 Hz | `p` = 0.029; 0.038 |
| Resting potential, sag, input resistance, threshold, rheobase | Not different | | |
| Light-responsive among labelled cells | 1 of 7 | 6 of 7 | — |
| Main target | **Deep layers of caudal medial entorhinal cortex.** 74% of retrogradely labelled entorhinal-projecting `AD` cells are `CR+` (81/109, 3 mice). Their axons run ventrally, away from the thalamic reticular nucleus | **Retrosplenial cortex and postsubiculum.** Only 7.5% of retrosplenial-projecting cells are `CR+`. Axon runs through the thalamic reticular nucleus, internal capsule, dorsomedial striatum and cingulum. Terminals in granular retrosplenial layers 1–3 and deep postsubiculum | Tracing + single-axon reconstruction |
| Thalamic reticular nucleus collaterals | None seen | Yes. One cell: 5 collaterals at two sites, 109 large terminals, vGLUT1⁺ and vGLUT2⁺ | — |

Molecular breakdown with the `AD` marker C1ql2: C1ql2⁺/`CR−` 59%, C1ql2⁻/`CR+` 12%, C1ql2⁺/`CR+` 23%, C1ql2⁻/`CR−` 5%. The C1ql2⁻ cells sit dorsomedially. This matches the medial/lateral output split of Hintiryan et al. 2025 (cited).

**Two finer subtypes, few cells each:**

| Subtype | n | Properties |
|---|---|---|
| `CR−` with striatal collaterals | 3 | Branches in the dorsomedial striatum; one contacts cholinergic interneurons. Continues to retrosplenial cortex and postsubiculum. The authors take these to be the source of striatal heading signals, which anterior thalamic lesions abolish (Mehlman et al. 2019, cited) |
| "Tortuosa" cells | 2 | Dorsomedial, `CR+`/C1ql2⁻, twisted dendrites, bursting in the preferred direction. One has a 1 Hz peak and a 7.8° width. Descending axon along the stria medullaris, **no thalamic reticular collaterals**, last seen heading posteriorly in endopiriform cortex. The deep-entorhinal target is inferred from the bulk tracing, not traced in these two cells |

### Event responses inside the receptive field

| Stimulus | Result |
|---|---|
| Light pulse, an LED strip in front of the mouse (egocentric) | 34/46 cells and units responsive. Three clusters (principal components + k-means, silhouette 0.47): ON inhibition / OFF excitation, sustained ON excitation / OFF inhibition, transient ON excitation. ON excitation is faster than OFF excitation (64.7 ± 8.8 vs 128.5 ± 20.3 ms) and larger (10 vs 6 Hz). Simultaneously recorded units respond differently. One cell responds the same inside and outside its preferred direction |
| Click from a fixed room location (allocentric) | 14/26 excited in the preferred direction (latency 15 ms, +23.6 Hz), 5 of them for ≥ 0.5 s; 1 cell suppressed; 8 unresponsive. **The sound-responsive cells do not respond outside their preferred direction.** Responses occur on trials with and without a neck-muscle twitch. Other cells respond only on twitch trials, some up and some down |
| Spontaneous running on the disc | 11/16 cells fire at high rates while running (movement-ON); 5/16 stop firing while running (movement-OFF) |
| More than one modality | 13/22 cells tested. Signs can differ within one cell: SH50-01 is excited by sound and suppressed by light |

**The authors' reading.** On top of their vestibular drive, `AD` heading cells signal salient, arousal- and attention-related sensorimotor events within their receptive field. They propose the light input comes directly from the retina or from the pretectum (latencies similar to lateral geniculate cells), and that the speed signal is inherited from the lateral mammillary, dorsal tegmental and interpeduncular nuclei. They also propose that the `CR+` cells belong to a midline thalamic stream that responds to arousal.

### What this changes on this page

| Earlier reading | After Hijazi et al. 2026 |
|---|---|
| Chain table: rates and widths vary, with no known role | In `AD` they go with cell type and target. Narrow-tuned, low-rate `CR+` cells → medial entorhinal cortex. Broad-tuned, high-rate `CR−` cells → retrosplenial cortex and postsubiculum. What either property is *for* is still unmeasured |
| `AD` "codes heading and nothing else" (Chaudhuri et al. 2019, [[wiki/entities/anterior-thalamic-nuclei.md]]) | Holds for the covariance of free foraging, which had no controlled events. A rare, event-locked transient adds little to foraging covariance, so the two results measure different things and do not contradict. The cells are not single-cargo spike by spike |
| Pak et al. 2026: is `g_t` one scalar or per-pair? | Running raises some cells and silences others (11 vs 5 of 16). One global multiplicative gain cannot do both, so the data favour per-cell or per-pair action **(brainstorm)**. Caveat: the text does not say whether these cells were in their preferred direction, and heading was not held during running |
| `T408` check at ingest: does "movement" separate self-generated from imposed motion? | No. All rotation was imposed by hand, and "movement" means self-generated **linear** running on the disc. Imposed versus self-generated is confounded with rotation versus running, as in Pak et al. 2026, and the velocity input was never perturbed. Nothing for `T408`'s `Closes when` |

**Weak points.**
- **Preparation.** The rotation is very slow (mean 0.67°/s, manual), and periods below 0.1°/s are dropped. Tuning curves pool running and rest epochs. Under head fixation the population is off-ring at rest (Pak et al. 2026, above), so the `CR+`/`CR−` tuning numbers come from a mixed state that may be partly degraded. The authors call their values broadly similar to freely moving recordings, but no freely moving comparison of the two types is made.
- **Sampling.** The experimenter found cells by ear, which biases the sample toward heading cells.
- **Small numbers.** The calretinin comparison is 8 vs 25 cells, the striatal subtype 3 cells, the tortuosa type 2. The light clusters rest on 34 responders.
- **Mixed cohort.** 5 cells come from mice injected with a mutant-tau virus that did not express in `AD`.
- **Gating tested for sound only.** The preferred-direction gating was tested only for sound. One light-responsive cell responds the same outside its preferred direction.

**(brainstorm) The ring as an event tagger.** A click excites only the cells that are inside their preferred direction. Those are the cells currently carrying the bump, so the response is roughly `r_i(t) = f_i(θ_t)·(1 + s(t))`: a salience term that multiplies the active units only. A downstream reader then receives "event at heading `θ`" with no separate binding step. The event is written onto the integrator's output at the bump's current position. It is a third kind of input, distinct from the velocity input (which moves the bump) and from Pak's `g_t` (which reshapes the whole ring). The source reports rates only, so whether the bump also moves at the event is unknown. A machine version is an integrator whose output units are multiplied by a salience signal, so each event leaves the module already bound to the current state. No model in the wiki does this.

**(brainstorm) One heading, broadcast at two resolutions.** The grid layer (medial entorhinal cortex) receives the narrow-tuned stream. The landmark-anchoring readers (retrosplenial cortex, postsubiculum) receive the broad-tuned stream. An `L1` reading: the integrator's output is copied to each reader at the resolution that reader needs. A sharp code suits a reader that binds heading to position. A broad code suits a reader that compares heading with visual evidence, because overlapping tuning keeps the mismatch signal graded over larger errors. Only the broad stream sends collaterals into the thalamic reticular nucleus, the inhibitory shell that gates thalamocortical relay. So an `L2` reading: only one reader's copy of heading can be gated by attention, and the grid layer's copy is architecturally out of the shell's reach. Untested. The widths were measured under head fixation.

---

## Head or gaze?

- `NPH` is the oculomotor integrator, its lesion disrupts heading, and it targets regions projecting multisynaptically to presubiculum. So the ascending signal may carry **eye-in-head position** as well as head direction.
- **No rodent study has recorded heading cells while tracking the eyes.** Whether a rodent "head-direction" cell codes head or gaze is open.
- Shared wiring (Shinder & Taube 2014): transneuronal tracing from the medial rectus eye muscle labels `NPH`, medial vestibular nucleus, `DTN` and `LMN` (Graf et al. 2002). The heading path shares circuitry with the oculomotor one, so eye signals must be removed somewhere on the way up. The source nominates `SGN`, which is not reported as labelled. Indirect evidence against a gaze code: heading firing stays constant in motionless rats, when occasional eye movements would be expected (Shinder & Taube 2011b). This holds for the plateau only, reached after a ~4-s settle at about half the contrast (2014b, above). Eyes were not tracked. Eye-head neurons code the same head turn differently when the vestibulo-ocular reflex is suppressed, so the source concludes no single cell type codes `AHV` consistently and the ring reads a population sum.
- Primate data point both ways:

| Primate finding | Frame |
|---|---|
| Spatial-view cells, mostly in hippocampus: fire when a region of the environment is in view (Rolls) | View |
| Entorhinal cells in head-fixed monkeys fire by saccade direction | **Egocentric** |
| Allocentric heading cells in presubiculum, entorhinal cortex and anterior thalamus, independent of eye position | Allocentric, but **~5%** of cells, against 50% (`AD`) and 25% (postsubiculum) in rodents |

**(brainstorm) The variable an integrator holds is defined by what enters it.** If the velocity wire carries eye plus head velocity, the ring integrates gaze, whatever the recording design names it. This is an `L0-INSTR` hazard for every machine probe that labels a latent by the variable the experimenter controlled ([[wiki/concepts/representation-probing.md]]).

---

## The reference frame in three dimensions: one axis is anchored by gravity

| Species / test | Result |
|---|---|
| Bats | 3-D tuning, kept when the animal is inverted |
| Rats, vertical plane | Directional tuning present |
| Rats, inverted | Tuning **lost** |
| Proposed explanations | Locomotion-plane frame (a wall is an extension of the floor). Mosaic hypothesis: one rule for yaw, one for rotation of the dorsal–ventral axis about gravity. **Neither explains the loss under inversion** |
| Shinder & Taube: head-fixed rats placed passively in all three rotational planes | Responses largely explained by orientation **relative to the gravity axis** |
| Otolith disruption | Impairs heading cells |
| Monkey anterior thalamus | Cells tuned to pitch and roll relative to gravity |
| `DTN`/`LMN` `AHV` (Shinder & Taube 2014) | Tested only for yaw in the horizontal plane. If the input is gravity-referenced, a head→gravity frame transform must happen at or before `DTN`. Candidates: gravity-referenced medial vestibular cells fed by cerebellar nodulus and uvula; velocity→orientation integration in `NPH`/`SGN`. Untested. The cerebellar candidate is now recorded (Dugué et al. 2017, below); its use by the heading chain is not |
| Cerebellar plasticity mutant (Rochefort et al. 2011) | Mice lacking protein-kinase-C-dependent parallel-fibre–Purkinje plasticity have impaired place cells **only when they must rely on self-motion** |

**(brainstorm) The cheapest anchor in the wiki.** One axis of the frame is fixed by a sensor reading of a physical constant. Nothing has to be learned and nothing searched. Read against `G39`: part of the symmetry group is removed before any landmark is consulted. Rotation in 3-D reduces to rotation about a known axis. Abstract structures have no such constant.

### The head→gravity transform, recorded in the cerebellum (Dugué et al. 2017)

The problem it addresses: the canals report rotation in head coordinates, and heading needs azimuth change. The same canal signal maps to different azimuth changes depending on tilt. A rotation about the interaural axis changes azimuth in **opposite** directions with the left ear down and with the right ear down.

**Preparation.** Rats foraged freely in a 120 × 60 cm arena, in darkness and in light (5 min each). A head-mounted 9-axis inertial sensor sampled at 250 Hz reads what the labyrinth reads: angular velocity `Ω` and acceleration `A`. An orientation filter (Madgwick et al. 2011: integrate the gyroscope, correct its drift with the accelerometer) splits `A` into gravity `A^G` (constant norm 1 g, direction = head tilt) and a non-gravitational part `A^nG`. Tetrodes in lobules IX–X recorded 86 units: 90% putative Purkinje cells, 5% Golgi cells, 5% mossy fibres.

| Finding | Number |
|---|---|
| Below 2 Hz, the acceleration signal is gravity | `A^G` = **99%** of acceleration power < 2 Hz, 9% in 2–20 Hz. `A^G` autocorrelates over < 5 s, `Ω` over < 0.2 s. `A^nG` tracks rotation-induced tangential acceleration, so natural rat behaviour contains little pure translation |
| Best predictor of firing = rotation **and** tilt | Model-free resampling `R²` = 0.17 ± 0.13 for `Ω + A^G`. Any single parameter is lower (`p` < 0.005, n = 86). `A^G` always beats `A^nG` (`p` < 8e-9) |
| Pure classes are a minority | 6 rotation-only units (4 Purkinje, 2 mossy fibre), preferred axes clustered on the canal axes, lag ≈ 0 (0.5 ± 21.8 ms). 12 tilt-only units (8 Purkinje, 3 Golgi, 1 mossy fibre). Together ~20% of units, and 6/8 granular-layer units |
| Most units: rotation tuning that **depends on tilt** | Stability index of the preferred rotation axis across opposite tilts: 0.36–0.41 (n = 60) vs 0.73–0.88 for rotation-only units (`p` ≤ 0.0027). In example cells, yaw sensitivity grows or **reverses sign** between nose-up and nose-down |
| The nonlinearity is a tilt-conditioned linear map | A linear model refitted per tilt bin (`FR = C + ω_opt(ĝ)·ω`) predicts as well as the model-free estimate (`p` = 0.24, n = 86). One global linear model over `Ω`, `Ω̇`, `A^G`, `Ȧ^G` always predicts worse |
| Some cells code rotation **about gravity-fixed axes** | Preferred axes computed in a gravity-aligned frame stay collinear across tilts while head-frame axes do not, in some cells. The reverse holds in others. The population is a **continuum** from head-frame to earth-frame; the extremes are all Purkinje cells. Earth-frame preferred axes do not cluster |
| Sensory, not motor | Peak rotational sensitivity at positive lags (firing follows the movement). Mixed units 29.8 ± 142.4 ms, n.s. against rotation-only |
| Vision does not matter | Light vs dark: no change in cross-condition prediction (`p` = 0.87, n = 23) |
| **Active ≠ passive** | Passive whole-body rotation on a hand-held platform: firing predicted from the active session differs from firing predicted from the passive one (`p` = 0.0021, n = 17). Confounded: passive motion had more low frequencies and a smaller tilt range |
| Population, not single-cell, code | Purkinje firing fluctuates strongly at rest (interspike-interval coefficient of variation 0.95). Neighbouring units correlate more in their movement-explained firing (`R` = 0.31) than in raw firing (`R` = 0.14), so they share receptive fields (one microzone) |

**The authors' account of the downstream use** (after Yakusheva et al. 2008). Purkinje cells are inhibitory and project to the vestibular nuclei. Earth-referenced Purkinje cells could **subtract the tilt-changing component** of rotation from the canal input there. What remains is the earth-horizontal component, the input azimuthal heading needs. They propose the local circuit too: unipolar brush cells smooth otolith input over hundreds of ms (a gravity proxy), and granule cells receiving rotation and gravity mossy fibres act as coincidence detectors. The climbing-fibre teacher comes from the inferior olive's β-nucleus, which is driven by rotation and low-pass otolith signals and is itself under Purkinje influence. So the teaching signal is partly produced by the cells it trains.

**What it does and does not settle.** The cerebellar candidate in the table above now has a recording: a gravity-referenced representation of head rotation exists directly upstream of the vestibular nuclei, in freely moving rats. Nobody has shown that the vestibular nuclei perform the subtraction, or that the heading chain reads its result.

**(brainstorm) The integrator's input is bilinear in two sensor estimates.** Azimuth change is rotation about gravity: `a_t = ĝ_t · ω_t`, with `ω_t` the head-frame angular velocity (fast, canals) and `ĝ_t` the gravity direction in head coordinates (slow, low-passed otoliths). A unit with the measured form `FR = C + ω_opt(ĝ)·ω` and `ω_opt ∝ ĝ` computes exactly this term, so the earth-frame Purkinje cells have the tuning the input requires. This is an `L2` fact for a machine heading module on a body that tilts. A 1-D ring fed head-frame yaw integrates the wrong quantity whenever the head is not level. It needs a second, slow input channel and a multiplicative stage before integration. The two inputs are separated **by timescale**: one channel carries both gravity and linear acceleration, and a low-pass filter recovers the parameter. No second integrator is needed.

**(brainstorm) The frame transform sits on the same input path as the reafference cancellation.** Both are cerebellum-dependent and both are placed at the vestibular nuclei, in front of the integrator. The transform's own cells also code active and passive motion differently. So `T408`'s question, what rides the wire, has two layers: which part of the motion is kept (cancellation) and which frame it is in (gravity). A machine version needs both stages, and the order between them is unmeasured.

---

## Immersive and imagined frames

The forward model that decides what counts as self-generated is recalibrated within tens of movements. Any setup that changes the relation between motor command and sensory feedback therefore changes what the heading network is fed:

| Setup | Mismatch |
|---|---|
| Virtual reality | Visual flow says the subject moves. Vestibular and proprioceptive feedback say it does not |
| Head-fixed or head-restrained | Expected and actual vestibular and proprioceptive feedback disagree |
| Human fMRI navigation | Supine, head fixed, watching a monitor: **no** active vestibular, motor-efference or proprioceptive signal |
| Held motionless (rat, head-fixed; Shinder & Taube 2014b) | Heading kept, contrast about halved within ~4 s with a landmark in view. Every motionless setup above (fMRI included) would read the ring in this reduced state |
| Head-fixed mouse, still vs running (Pak et al. 2026) | Single cells stay tuned; the population leaves the ring at rest and returns ~550 ms before running. A head-fixed population result depends on the locomotor state of the epochs analysed |

**The source's untested prediction.** If the forward model adapts to the immersive setup, heading cells may encode heading **in the reality the subject is immersed in** (a VR world, a dream) rather than in the physical room. That would contradict the assumption that the system holds a fixed real-world heading.

| Related evidence | Detail |
|---|---|
| Place cells in rat VR | Robust in one lab, where rats were harnessed but free to rotate head and body, so canals and neck proprioceptors were active; heading and grid cells were present too. Absent or reduced in labs using head- or body-fixed rats. All studies used rats, so species does not explain it. The source's reading: robust place firing needs vestibular and proprioceptive input |
| Spatial tasks without heading | Rats can perform spatial tasks with a non-functional heading system. Different spatial tasks recruit different computations |
| Grid cells | Need intact heading input and theta, and need **active movement**. Peripheral vestibular damage disrupts hippocampal and medial entorhinal theta as well as heading, so the vestibular system plausibly sits upstream of the grid code twice. Not tested directly |
| Two frames at once (Jacob et al. 2017, rat retrosplenial cortex) | Some heading cells follow the **global** environment, some the **local** one. A third type, found only in dysgranular retrosplenial cortex, has **two preferred directions** and codes both frames simultaneously ([[wiki/entities/retrosplenial-cortex.md]], `G43`) |
| Local-global cue conflict (double rotation, anterior thalamus; Yoganarasimha et al. 2006, via Knierim & Neunuebel 2016) | Heading cells follow the **global** (most peripheral) cues, and every simultaneously recorded set (2–7 cells) rotates by the same amount, as a ring attractor predicts. Medial entorhinal cortex rotates with them. CA3 completes to the **local** frame instead, and proximal CA1 carries both. So under conflict the store does **not** take its orientation from this ring, which is consistent with heading being delivered to the store rather than computed by it, and with the anchor coming from the content stream (`G39`; [[wiki/concepts/pattern-separation-completion.md]]) |
| Sleep (Peyrache et al.) | Heading cells keep their pairwise correlation structure, and waking activity is replayed at ~10× speed. Heading activity is not always tied to real-world events. Peyrache et al. 2015 is the data set Chaudhuri et al. 2019 re-analysed to find the 8× non-REM sweeps on [[wiki/entities/anterior-thalamic-nuclei.md]] |
| Open questions the source poses | Avatar in a video game: does heading follow the game frame or the room? Imagined navigation from home: imagined frame or real one? Do all heading areas switch frames together, or does the population split? |

---

## Two ascending vestibular pathways

| | **Anterior** | **Posterior** |
|---|---|---|
| Route | Vestibular nuclei → `NPH`/`SGN` → `DTN` ↔ `LMN` → `AD` → retrosplenial cortex directly, and → pre-/parasubiculum → entorhinal cortex | Vestibular nuclei → ventral posterior (lateral) thalamus → somatosensory cortex and parieto-insular vestibular cortex |
| Carries | A static **sense of direction**: a held state | Perceived **self-motion**: a rate, whether relative to the world or to a screen |
| Studied | Extensively | Little. One active-versus-passive single-unit study in the thalamus (Dale & Cullen 2017, below) |
| Active-versus-passive record | Mixed and restraint-confounded (table above) | **~80% cancelled** in the thalamus |
| Where the two merge | **Unknown** | |

**(brainstorm) One sensor, two readers: a state and its derivative on separate wires.** In machine terms this is an `L1` split: the integrator and the motion percept are separate blocks. The `VO`-to-thalamus signal that reaches perception is the exafference-dominated one (now measured, below). If heading is built from that same attenuated signal, the integrator also needs the efference/proprioceptive estimate that perception discards. The two pathways would then differ in *which half of the motion* they are allowed to see.

### The posterior route, measured (Dale & Cullen 2017)

Macaques in darkness. 42 `VPL` neurons, chosen for responding to whole-body yaw rotation and not to eye movements or visual stimuli. For each cell the paper fits sensitivity to head velocity and acceleration and compares matched passive and active trajectories.

| Cell class | Share | Passive sensitivity, sinusoid 40°/s ((spk/s)/(°/s)) |
|---|---|---|
| Vestibular-only (`VO`-like) | 17/42 (~40%) | 0.63 ± 0.38 |
| Vestibular + neck proprioceptive (`V + N`) | 25/42 (~60%) | vestibular 0.49 ± 0.17; neck 0.36 ± 0.15, opposite phase |

| Test | Result | Reading |
|---|---|---|
| Active vs passive, fast rotation (gaze shifts, ~180°/s) | Sensitivity down **83 ± 15%** (`VO`, n = 14) and **74 ± 19%** (`V + N`, n = 22). Every cell reduced | The thalamic relay to cortex drops most of the self-generated signal |
| Active vs passive, slow rotation (pursuit, ~40°/s) | Down **92 ± 17%** / **93 ± 13%** | Same low floor at both speeds |
| Active vs passive, translation (otolith input, n = 7) | Down **83 ± 17%** | Not specific to the canals |
| Passive whole-body rotation during an active head turn | Sensitivity to the passive component 0.39 ± 0.16, against 0.35 ± 0.12 for the same rotation alone (n.s.). Active component 0.02 ± 0.02. Total head-in-space velocity mispredicts the firing | **Subtractive, per component**: the self-generated part is removed and the external part passes at full gain. A global gain change would scale both |
| Passive vestibular + neck stimulation together | `V + N` response = vector sum of the two single-modality responses (n = 22, n.s.). `VO`: same as vestibular alone | Combining the two senses is linear; it does not cause the suppression |
| Attempted head turn with the head blocked (neck torque 2.9 ± 1.1 N·m) | Firing unchanged from baseline, both directions | **No negative image.** A motor command with no matching movement cancels nothing |
| Passive speed dependence | Sensitivity ~130% (`VO`) and ~70% (`V + N`) higher at 40°/s than at 180°/s | Passive coding is compressive in speed |

**The authors' account.** The cancellation is computed before the thalamus. A comparator (they propose cerebellar cortex) matches the motor-based prediction against neck-proprioceptive feedback. On a match it inhibits the vestibular nuclei and rostral fastigial nucleus, which project to `VPL`. Across stages the passive selectivity increases: afferents show no attenuation, then vestibular nuclei, then rostral fastigial nucleus, then `VPL` (their Fig. 7B, values from earlier papers). Efference copy acting directly on `VPL` is ruled out by the blocked-head test. Electric fish do it differently: a cerebellum-like electrosensory stage forms a negative image of the predicted reafference whether or not the discharge happens (Bell 1981). In the primate vestibular system, the cancellation is **gated by the behaviour actually happening**.

**What the cortex receives.** Thalamic input to parieto-insular vestibular cortex and ventral intraparietal cortex mostly carries externally caused motion. Their Fig. 7A note: to estimate *active* self-motion, cortex must combine several modalities. One `PIVC` study found no active/passive difference (Shinder & Newlands 2014, possibly confounded by object-relative coding). One `VIP` study found active responses diminished (Klam & Graf 2006).

**Contrary report.** In squirrel monkeys, Marlinski & McCrea 2008b found equal `VPL` responses under active and passive motion. Dale & Cullen's objections: that study did not quantify active sensitivity and did not control for vision.

**(brainstorm) The perception reader is architecturally denied the self-generated half.** This is an `L2` fact. The block that reports perceived self-motion is never given the self-generated component at its input. Only the external residual is. So any reader that needs *total* motion must rebuild it from elsewhere, and this is now measured for one of the two readers. That is `T408`'s Position B problem appearing in the pathway where it can be checked. The heading route has not been measured. Its answer is either the same rebuild, or a tap that sits upstream of the cancellation.

**(brainstorm) Under a match-gated comparator, a prediction cannot substitute for feedback.** The output `sensed − â_t` subtracts the prediction only when proprioception confirms the movement. A command with no movement leaves the output untouched, and a movement with no command (passive) passes through. In machine terms, a reafference filter whose subtraction depends on a confirmation channel does not hallucinate motion when an action is blocked. A purely command-driven filter would output a spurious `−â_t` there. **Test for `T408`:** an attempted head turn under restraint. If heading cells shift, the integrator adds an ungated `â_t(efference)`. If they hold, the prediction is gated like `VPL`'s cancellation.

---

## How it maps to model components

| Element | Model reading |
|---|---|
| `DTN` ↔ `LMN` ring with `AHV` input | `z_t = f(W z_{t−1} + B a_t)` on a 1-D ring ([[wiki/concepts/path-integration.md]]) |
| `VO` cancellation | The first stage emits `sensed − predicted(efference)`: exafference. So `a_t` is **not** the sensor reading |
| Cancellation only when proprioception matches expectation | The comparator is gated by a second sensory channel. A command alone does not cancel anything |
| Recalibration in ~40–50 movements | A fast, cerebellum-dependent forward model that decides *what counts as self-generated* ([[wiki/entities/cerebellum.md]], `G92`) |
| Drift-versus-loss lesion logic | An ablation test for locating an integrator in a trained network (above) |
| Gravity-referenced axis | A sensor-delivered anchor that removes part of the symmetry group (`G39`) |
| VR / head-fixed mismatch | What the integrator counts as motion depends on the setup. A change in body dynamics recalibrates the integrator's input before it can affect the integrator |
| Thalamic `VPL` cancellation (Dale & Cullen 2017) | The perception reader's input is `sensed − â_t` per component, gated by proprioceptive confirmation; a blocked command gives no `−â_t` |
| Tilt-dependent Purkinje rotation tuning (Dugué et al. 2017) | The input is frame-transformed before integration: `a_t = ĝ_t · ω_t`, a product of a fast and a slow sensor estimate, carried by a population whose units are linear in `ω` with a `ĝ`-dependent axis (brainstorm) |
| Contrast loss when motionless (2014b) | The velocity channel sets bump **gain** as well as bump shift: `a_t = 0` keeps position and lowers peak-to-background ratio (brainstorm) |
| Off-ring at head-fixed rest, rescued before running (Pak et al. 2026) | A recurrent gain `g_t` separate from `a_t`, raised by linear locomotion or its preparation as well as by rotation, and held up anyway when the head is free (brainstorm) |
| `AD` split by calretinin into a narrow, low-rate stream → medial entorhinal cortex and a broad, high-rate stream → retrosplenial cortex/postsubiculum with reticular collaterals (Hijazi et al. 2026) | One integrator state, copied to readers at different resolutions; only one copy passes the attention-gating shell (brainstorm) |
| Click responses only inside the preferred direction (Hijazi et al. 2026) | A salience term multiplying the active output units, `f_i(θ_t)·(1 + s(t))`, which tags an event with the current heading (brainstorm) |

**(brainstorm) Put the forward model on the integrator's input path, not beside it.** Suppose the integrator needs total head motion and the sensor stage passes on only the unpredicted part. Then the input has to be rebuilt as `a_t = â_t(efference, proprioception) + e_t`: the forward model's prediction plus the exafferent residual. Three consequences follow. (i) A forward-model miscalibration becomes **integrator drift**. (ii) A sustained miscalibration, as in VR, is a sustained bias. (iii) The prediction: heading should drift, or follow the wrong gain, during the ~40–50 movements after a change in body dynamics. That is the window in which vestibular-nucleus neurons treat self-motion as passive. Untested. The fly compass is the cleanest machine template the wiki has ([[wiki/entities/fly-central-complex.md]]), and it was measured head-fixed in closed-loop VR, the setup this source flags as mismatched.

**(brainstorm) `G92`'s boundary statistic, computed per variable at the first synapse.** `G92` asks for the agent/world boundary to be *derived* as the variables that the agent's efference copy explains. `VO` neurons already compute it for head motion: they pass on the exafferent part, gate the cancellation on proprioceptive confirmation, and recalibrate the partition within ~50 movements when the body changes. This is not the general mechanism `G92` needs, since the variable (head motion) and the efference channel are fixed by wiring. It is the wiki's first measured instance of the boundary as a comparator output with a recalibration time constant.

---

## Limitations

- **Perspective, not data.** Box 1 (glossary of path integration, forward model, optic flow, idiothetic/allothetic) and the figures are missing from the clip.
- **Not independent of the wiki's Papez pages.** Taube co-authored most of the rat heading lesion results already cited there.
- **Species split.** The active/passive vestibular data are mainly monkey and the heading data mainly rat. The conundrum spans the two, and the one cross-species difference reported (mouse `VO` neck-position signal) points to an answer that does not hold in monkeys.
- **The attractor's site is a hypothesis** based on lesion-pattern logic and reciprocal wiring. No connectivity measurement is reported.
- **No eye tracking in any rodent heading study**, so the variable's name is an assumption.
- **The VR prediction is stated and not tested.** No heading recording is reported under a manipulated forward model.
- **The integrator's input stage is barely measured.** `DTN` active-versus-passive data are one hand-held study (12 cells) plus unpublished head-fixed recordings; the two `DTN` tuning surveys disagree on symmetric cells; `SGN` has never been recorded.
- **The motionless result is one preparation.** All 2014b data are head-fixed and body-restrained, from female rats and `AD` only, with manual rotation. The braking on-direction and off-direction groups are different cells, and "away" was tested only at 90° counter-clockwise. Other restraint methods change heading firing on their own (restraint confound above).
- **The posterior-route data are one lab and one species.** `VPL`: 2 macaques, Cullen lab; the stage-by-stage selectivity ladder is assembled from the same lab's earlier papers; the cortical consequences rest on one study per area; no optic flow was tested; a squirrel-monkey study reports the opposite.
- **The cerebellar transform is one recording site with no output measured.** Dugué et al. 2017 sampled <25% of lobules IX–X, recorded no output target, could separate complex spikes only in a few recordings, and could not analyse translation (too little in natural behaviour). The active/passive comparison is 17 units with mismatched kinematics, and the authors list the kinematic mismatch as an alternative explanation.
- **The head-fixation result is one preprint.** Pak et al. 2026: arousal not excluded, the 550-ms lead rests on 25 selected transitions, the ring model's still-state switch is imposed by hand, and imposed rotation was not tested.
- **The cell-type split rests on few labelled cells in one preparation.** Hijazi et al. 2026: 8 `CR+` vs 25 `CR−` cells compared, tortuosa n = 2. Tuning was measured under very slow manual rotation, with running and rest pooled. Sound was the only modality tested for preferred-direction gating.
- **Velocity storage evidence is one manipulation** (commissural section), reported second-hand in Shinder & Taube 2014 without the study named.

---

## Connections

- **[[wiki/concepts/path-integration.md]]** — this system is the mammalian heading instance of that page's update rule, and it challenges the rule's input term: `a_t` is labelled self-motion, but the measured first central stage passes on only the unpredicted part of self-generated motion, so the integrator's velocity must be rebuilt from efference and proprioception (`T408`).
- **[[wiki/entities/mammillary-bodies.md]]** — holds the hypothesised attractor: `DTN` ↔ `LMN` is where the ring is placed, because lesions upstream (`NPH`/`SGN`) leave the bump drifting while lesions at or below it abolish directional firing. Visual correction descends to `LMN` from dorsal presubiculum.
- **[[wiki/entities/anterior-thalamic-nuclei.md]]** — `AD` is the chain's high-signal-to-noise relay (~50% heading cells), and it is the head of the anterior vestibulothalamic pathway, the "sense of direction" route that this source contrasts with the posterior, self-motion-perception route. It is also where the chain's output splits by cell type: a medial calretinin-positive, narrow-tuned stream to entorhinal cortex and a lateral calretinin-negative, broad-tuned stream to retrosplenial cortex and postsubiculum (Hijazi et al. 2026).
- **[[wiki/entities/retrosplenial-cortex.md]]** — supplies the system's one measured case of two frames held at once: global-tied, local-tied and dual-preferred-direction heading cells (the last only in dysgranular cortex), the basis the source offers for keeping several spatial representations concurrently. Its granular layers 1–3 receive the broad-tuned, calretinin-negative `AD` stream, the one with thalamic reticular collaterals (Hijazi et al. 2026).
- **[[wiki/entities/fly-central-complex.md]]** — the insect ring this system is compared with. That page's cue-conflict data were measured head-fixed in closed-loop VR, the setup this source says changes what a heading network is fed.
- **[[wiki/entities/cerebellum.md]]** — the cancellation of self-generated vestibular input is cerebellum-dependent and recalibrates in ~40–50 movements, so the forward model that page describes for limb control sits on the heading integrator's input path. Nodulus and uvula also reference velocity storage to gravity, a second cerebellar estimator on the same wire (Shinder & Taube 2014). Their Purkinje cells are recorded doing the head→gravity transform the input needs: rotation tuning conditioned on tilt, a subset in earth-fixed axes (Dugué et al. 2017).
- **[[wiki/concepts/prediction-error-neurons.md]]** — a subcortical, first-synapse version of that page's comparator: vestibular-only neurons pass on sensed minus predicted motion, gated by a proprioceptive match, one synapse from the sensor rather than in cortical layer 2/3.
- **[[wiki/entities/hippocampal-diencephalic-cingulate-network.md]]** — the circuit this chain runs through, with its theta twin one nucleus over at every level (ventral tegmental nucleus of Gudden → medial mammillary → `AV`). The two merge in `AV`'s head-direction-by-theta cells (Jankowski et al. 2013).
- **[[wiki/concepts/reference-frame-transformation.md]]** — the system's velocity input needs its own frame transform, head-referenced rotation to rotation about gravity, before `DTN`; the parameter (the gravity axis) is a low-passed sensor estimate, not an integrated variable, and the cerebellar population recorded doing it is a basis-function continuum rather than a gated bank (Dugué et al. 2017).
- **[[wiki/concepts/hexadirectional-signal.md]]** — the human instrument is run supine and head-fixed in front of a monitor, the setup in which this system's vestibular, proprioceptive and efference inputs are all absent or mismatched.
- **[[wiki/concepts/attractor-identification.md]]** — this system is that page's strongest scoreboard row, and two results qualify its invariance criterion: with the velocity input removed in waking, the ring keeps its position but loses about half its contrast within ~4 s (2014b), and under head fixation the ring and its pairwise structure fail at rest while single-cell tuning passes (Pak et al. 2026), so the test must report position and contrast separately and split epochs by locomotor state.
- **[[wiki/concepts/representation-probing.md]]** — supplies an `L0-INSTR` case for that page: cerebellar firing that one global linear regression on rotation and tilt under-predicts is fully predicted by linear fits refitted per tilt bin, so a code linear within each context reads as weak or non-linear to a context-blind probe (Dugué et al. 2017).
- **[[wiki/entities/entorhinal-cortex.md]]** — the indirect of the two routes by which heading reaches the store: the presubiculum terminates in medial-entorhinal layers I–III (and, from its deep layers, in all layers), so heading can arrive already bound to the grid layer instead of raw from the presubiculum's direct projection to every hippocampal field. Its deep caudal layers also take heading straight from the thalamus, from the narrow-tuned, calretinin-positive `AD` stream (Hijazi et al. 2026).
- **[[wiki/entities/hippocampal-formation.md]]** — the hub that places this page's postsubicular stage inside the formation's subicular complex and lists heading as a variable generated below the store and delivered to it.
- **[[wiki/concepts/pattern-separation-completion.md]]** — the store whose completion overrides this page's ring under conflict: heading cells and medial entorhinal cortex rotate coherently with global cues while CA3 settles on the local frame, so a coherent heading attractor is a weaker anchor for the hippocampal map than the weak lateral-entorhinal content input (Knierim & Neunuebel 2016).
