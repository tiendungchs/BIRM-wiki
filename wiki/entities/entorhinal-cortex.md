# Entorhinal Cortex — the Store's Interface, and It Is Not a Layered Input–Output Structure

**The entorhinal cortex is the hippocampus's only major cortical gateway, split into a lateral and a medial division whose famous *what*/*where* phenotypes come mainly from which cortical areas project to them and only secondarily from differences in local circuitry — and whose laminar plan is not "superficial in, deep out" but a **deep-to-superficial loop**: layer II/III writes to the hippocampus, layer Vb receives the hippocampus's return *plus a copy of what layer II sent*, and projects that back up into layers II/III as well as out through layer Va.**

> **Provenance.** Witter, Doan, Jacobsen, Nilssen & Ohara 2017, *Architecture of the entorhinal cortex: a review of entorhinal anatomy in rodents with some comparative notes*, Front Syst Neurosci 11:46 (`raw/witter-2017-entorhinal-cortex-architecture.md`). Rodent-dominated anatomical review with comparative notes on monkey and human; the intrinsic-circuit sections rest on paired patch-clamp recordings from the authors' and others' labs, several explicitly preliminary.

Why this earns a page. The wiki cites "the entorhinal cortex" on twenty-odd pages as (i) the source of the grid code, (ii) the *what*/*where* two-stream split behind `G43`/`T47`, and (iii) the controller's read port into the episodic store ([[wiki/entities/hippocampal-prefrontal-channel.md]]). All three were held as one-line facts with no circuit under them. This is the circuit, and it changes two of the three readings: the two-stream split is a **fan-in** difference rather than two module types, and the interface is a **loop with a comparator in it** rather than a pair of one-way wires.

---

## Definition and subdivision — two divisions suffice

| Criterion | What it separates | Species |
|---|---|---|
| **Differential projection to dentate gyrus** | The classic and still-preferred defining criterion for lateral vs medial entorhinal cortex | Rodent (fails in monkey — the dentate terminal distribution gives no clean split) |
| **Topology of the projection to CA1 / subiculum** | Preserved in *every* mammal studied, primates included: **posteromedial** entorhinal → proximal CA1 (near dentate) + distal subiculum; **anterolateral** entorhinal → distal CA1 + proximal subiculum | Rat, monkey, human |
| **Presubicular input** | Terminates only in a caudal/dorsal zone = medial entorhinal cortex, in every non-primate studied and in a restricted posterior monkey zone | Rat, guinea pig, cat, monkey |
| **Cytoarchitecture** | Posteromedial: regular six layers, homogeneous (Brodmann 28b). Anterolateral: same laminar plan, markedly less regular (28a) | All studied |
| **Human connectional MRI** | Anterolateral vs posteromedial bipartition with rodent-like perirhinal/parahippocampal connectivity differences | Human |

**Naming caution the wiki should adopt.** "Lateral" and "medial" are hodological/architectural labels, **not** stereotaxic positions: in most species the lateral division sits rostrolaterally and the medial division caudomedially. Several cytoarchitectural schemes in primates find more than two subdivisions; the review's argument is that two suffice to describe the *functional* architecture.

Layer II is chemically bipartite in both divisions: **reelin**-expressing and **calbindin**-expressing principal cells. Their spatial arrangement is the part the wiki should not generalise from mouse — in mouse medial entorhinal cortex calbindin cells form clusters superficial to the reelin cells ("islands in an ocean"), but that arrangement is restricted to a limited posterior patch and is *reversed* over the larger part of entorhinal cortex, where reelin cells form the clusters (the human *verrucae* are reelin clusters).

---

## Extrinsic connectivity — the actual content of the two-stream split

| Target | Cortical inputs | Laminar termination |
|---|---|---|
| **Lateral entorhinal** | Olfactory bulb, anterior olfactory nucleus, piriform; insular; **perirhinal**; orbitofrontal (whole); parietal (moderate) | Olfactory → layer I onto layer II/III dendrites; insular/orbitofrontal anteriorly near the rhinal fissure; parietal → layers I and V |
| **Medial entorhinal** | **Postrhinal**; pre- and parasubiculum; ventral orbitofrontal only; visual (weak–moderate); parietal (moderate) | Pre-/parasubicular input reaches layer II/III dendrites **and** layer V |
| **Lateral, layer V** | Infralimbic + prelimbic (≈ equal to both divisions); **anterior cingulate** denser here | Layer V |
| **Medial, layer V** | Infralimbic + prelimbic; **retrosplenial almost exclusively here** | Layer V |

**The review's thesis, stated as a design claim:** the spatial phenotype of the medial division and the object-in-context phenotype of the lateral division "likely depend on the combinatorial effects of *small* differences in intrinsic organization and *substantial* differences in extrinsic inputs." Medial entorhinal cortex is wired to the posterior spatial-processing domain (postrhinal, retrosplenial, parietal, occipital, pre-/parasubiculum); lateral entorhinal cortex to anterior sensory, perirhinal, insular and orbitofrontal domains.

**(brainstorm) This is the cheapest possible answer to the wiki's two-stream question, and it is an architectural one.** Every wiki model that needs a *what* stream and a *where* stream instantiates two differently-designed blocks — a sensory encoder and a path integrator. The anatomy says one block type, twice, with different afferents: same six layers, same principal-cell chemistry, same three interneuron families, same laminar output rule. The machine version is a **single shared interface module replicated per content feed**, not two modules; and the prediction is that swapping the input distribution should be enough to move a copy's phenotype from grid-like to object-like, with no change of architecture, loss or update rule. Nothing in the wiki has tested that, and it is a one-afternoon experiment on any model with a structural code ([[wiki/entities/tolman-eichenbaum-machine.md]], [[wiki/entities/vector-hash.md]]). It is also the same question `T338` asks of the prefrontal relational integrator — one shared operator with routed inputs, or a tiled family wired to its own feeds — and this is the only place in the wiki where the two copies' *intrinsic circuits* have been compared rather than their activation maps. The converse warning is on the record in the same review: the *intrinsic* differences below are real, so "inputs alone" is the leading hypothesis, not the finding.

**The two streams are not equally strong, and the weaker one wins the argument.** Under a local-global cue conflict on a familiar track, superficial medial entorhinal cells follow the **global** cue set coherently while superficial lateral entorhinal cells carry only a weak spatial signal, detectable at the population level, that follows the **local** cue set (Neunuebel et al. 2013). Downstream, CA3 settles into a coherent map locked to the **local** cues at every mismatch angle — so the hippocampal attractor is placed by the afferent with the *lower* spatial information, against a conflicting afferent with higher (Neunuebel & Knierim 2014, [[wiki/concepts/pattern-separation-completion.md]]). Two mechanisms are proposed and neither is tested: hyperexcitable adult-born granule cells receive lateral- rather than medial-entorhinal input preferentially and may dominate the dentate's drive onto CA3 on entry to an environment; and an attractor needs only a small bias to place its bump, so the channel that *selects* the fixed point need carry almost no information (Zhang 1996). Independent evidence that the medial stream is not the primary spatial drive onto place cells is listed in the same source: disrupting grid cells spares much place-field tuning (Brandon et al. 2011), adult-like place fields precede well-formed grids in development (Langston et al. 2010; Wills et al. 2010), cue-card rotation can drive grids and place cells discordantly (Song et al. 2012), and inactivating the hippocampus costs medial entorhinal cells their gridness (Bonnevie et al. 2013).

**Why a builder should care.** Every model in the wiki that carries both streams reads position out of the structural one. If the *content* stream is what decides which stored state is entered and at what orientation, then the structural stream supplies coordinates *within* a state that something else selected — which makes the anchoring problem (`G39`) a question about the sensory afferent's gain, not about the positional code's accuracy.

A gradient orthogonal to the split, conserved into primates: parvalbumin expression is **high near the rhinal fissure and falls ventrally** in both divisions (and along the collateral/rhinal sulcus in monkey and human) — an inhibition gradient running along the same axis as the hippocampal long axis ([[wiki/concepts/hippocampal-long-axis.md]]).

---

## Layer II — two isolated subcircuits, both inhibition-mediated, with different interneurons

| | Medial entorhinal layer II | Lateral entorhinal layer II |
|---|---|---|
| Reelin⁺ principal cell | **Stellate** cell (multiple primary dendrites, round soma) | **Fan** cell (stellate-like, *no* basal dendritic tree) |
| Calbindin⁺ principal cell | Pyramidal cell | Pyramidal cell (plus oblique pyramidals) |
| Intermediate types | Intermediate stellate (reelin⁺), intermediate pyramidal (mixed) | Oblique pyramidal (calbindin⁺), multipolar (both markers) |
| Dominant interneuron | **Parvalbumin⁺** fast-spiking — heavy somata and neuropil | **5HT3a receptor⁺** — parvalbumin staining weak, layer IIa nearly devoid |
| Principal→principal monosynaptic excitation | **Absent** between stellates; sparse between pyramidals | Fan→fan direct communication **present but not prevalent** (preliminary) |
| Electrophysiological separability of the four types | Clean | Poor — only the reelin/calbindin split shows subtle differences |

**Projection targets are chemically typed, and one axon serves two hippocampal fields.** Reelin⁺ cells (stellate/fan) → dentate gyrus **and** CA3, with single layer II cells collateralising to both (Tamamaki & Nojyo). Calbindin⁺ cells → CA1, contralateral entorhinal cortex, olfactory bulb and piriform cortex.

**The medial layer II circuit is two non-communicating networks, each closed through a *different* inhibitory cell class:**

- stellate ↔ stellate: **no** monosynaptic link; communication is **disynaptic inhibition** through a single interneuron type, the parvalbumin⁺ fast-spiking basket cell (Couey et al. 2013; Buetfering et al.; Armstrong et al.).
- pyramidal ↔ pyramidal: also disynaptic, but through the **5HT3a/cholecystokinin** population, and pyramidals are connected to parvalbumin⁺ and somatostatin⁺ cells in *neither* direction.
- stellate ↔ pyramidal monosynaptic connectivity is minimal; the only proposed coupling is via intermediate pyramidal cells, which contact both.

**Why this matters for the grid attractor.** The wiki's continuous-attractor formalism writes `τ dz/dt = −z + f(Wz + Ba)` with `W` a recurrent interaction kernel ([[wiki/concepts/path-integration.md]]). In the tissue where grid cells are densest, the excitatory half of `W` **does not exist**: the interaction is purely inhibitory and carried by one interneuron class. A continuous attractor built from inhibition alone is a different object from the Mexican-hat networks the wiki's models use — it needs an external excitatory drive to set the activity level, and its "kernel" is a property of the interneuron's fan-in rather than of the principal cells' weights. This is `L3` realization detail, so it gets no registry row, but it is the constraint any grid-module implementation should be checked against.

**(brainstorm) Two output channels out of one layer, kept apart by giving each its own interneuron.** The reelin route (→ dentate/CA3, i.e. the pattern-separation front end) and the calbindin route (→ CA1 and back out to olfactory cortex) share a layer and do not talk. In [[wiki/concepts/inhibitory-control-of-coding.md]] the interneuron families are assigned to *coding features* of one pyramidal population (stability, generalisation, selectivity, information). Here the assignment is by **target principal-cell class**: the family is what keeps two parallel channels from merging. Those are compatible but different jobs, and a machine that copies the first (four gain channels on one population) does not get the second (channel isolation) for free — isolation needs the inhibitory pool to be *partitioned*, which a global normalisation layer cannot express.

---

## Layer III — the opposite connectivity regime, and largely unknown

- Homogeneous spiny pyramidal cells → CA1 and subiculum (the temporoammonic route), plus non-spiny pyramidals and multipolar cells.
- **Strong monosynaptic principal→principal connectivity**, "markedly different" from layer II. So the two hippocampus-projecting layers are built on opposite principles: layer II recurrently *inhibited*, layer III recurrently *excited*.
- ~40% of medial-entorhinal layer III hippocampus-projecting cells also collateralise to the **contralateral** medial entorhinal cortex, terminating in layer III (layer II's small commissural contingent instead targets contralateral layer I).
- Layer III is the **main recipient of the deep-to-superficial projection from layer Vb**.
- No morphology↔connectivity↔physiology correlations have been reported at all. The review calls layer III "terra incognita".

**One functional assignment the connectivity review does not carry** (Frankland & Bontempi 2005, `raw/frankland-2005-organization-of-recent-and-remote-memories.md`, reviewing Remondes & Schuman 2004): lesioning the temporoammonic projection leaves the hippocampus working and cuts cortical–hippocampal dialogue, and the behavioural signature is **selective for the remote memory**.

| Lesion timing | Water-maze acquisition | 1-day memory | 28-day memory |
|---|---|---|---|
| Pre-training | Normal | Normal | **Impaired** |
| 1 day post-training | — | — | **Impaired** |
| 21 days post-training | — | — | Normal |

So layer III's hippocampal output is not required to acquire or to retrieve a spatial memory at short delay — it is required, for a bounded post-encoding window, for the *cortical* copy to form ([[wiki/concepts/complementary-learning-systems.md]]). That is a systems-consolidation job for a **cortex → fast store** wire, i.e. the direction opposite to replay, and it makes layer III the one cuttable point where the two learners can be disconnected without damaging either.

---

## Layer V — the loop, and the reappraisal

Two molecularly distinct sublayers across the whole extent of both divisions: **Va** (`Etv1`⁺, large pyramidals) and **Vb** (`Ctip2`⁺, smaller, densely packed).

| Sublayer | Receives | Sends |
|---|---|---|
| **Vb** | Hippocampal output (CA1 + subiculum); axon collaterals from layer II (in medial entorhinal cortex, specifically from **reelin⁺ stellates**, not calbindin⁺ pyramidals); retrosplenial cortex (medial division) | Layer Va, **and layers II/III** |
| **Va** | Layer Vb (disynaptic hippocampal return); probably superficially-terminating inputs onto its apical tufts | **The main entorhinal output** to widespread cortex and subcortex |

So the schema is not "superficial layers in, deep layers out". It is:

```
cortex → II/III → hippocampus → Vb → Va → cortex
                     ↘ (copy)  ↗        ↘
                        Vb ────────────→ II/III   (deep-to-superficial return)
```

**(brainstorm) Layer Vb is positioned as a comparator, and this is the wiki's best biological candidate for an efference-copy circuit inside a memory system.** Two things arrive at the same layer-Vb cells: a **copy of what layer II just sent to the hippocampus**, and the **hippocampally processed version of that same input**, delivered under a topology that is strictly preserved along the transverse axis in every mammal — so the copy and the return are *addressed to the same place*. That is the wiring an architecture needs to compute "what the store did to my query", and no model in the wiki has it: [[wiki/entities/tolman-eichenbaum-machine.md]], [[wiki/entities/vector-hash.md]] and every complementary-learning-systems variant deliver the store's output to a *downstream* reader that never saw the write. Concrete machine test: in a model with a fast store, route the store's output and a copy of the write to one shared layer and train on the residual; the prediction is (i) drift correction with no separate anchoring step ([[wiki/concepts/path-integration.md]]'s memory-based anchoring, `G39`) and (ii) a natural place for a novelty/mismatch signal that currently has to be bolted on. The predictive-coding literature puts exactly this subtract-the-prediction motif in cortex ([[wiki/concepts/predictive-coding-free-energy.md]]); the claim here is that the same motif sits at the *entrance to the episodic store*, and the deep-to-superficial arm is what makes it a loop rather than a readout.

Caveats the review states itself: the layer II → layer V collateral is reported in mouse and **conflicts** with rat and monkey reports of sparse layer V collaterals from layer II stellates (species difference or older-method insensitivity, unresolved); the layer Vb → superficial projection rests partly on the authors' preliminary data; input specificity onto Va vs Vb is unknown; and no detailed comparison of layer V between the two divisions exists — medial entorhinal Va has pyramidals with extensive basal dendrites confined to the somatic layer and no such cell has been reported in the lateral division.

Layer V also contains multipolar and GABA-negative/calretinin⁺ principal cells, and the muscarinic **persistent-firing** neurons (Egorov et al. 2002) have never been matched to any of these anatomical types.

**The deep-to-superficial arm has one functional measurement, in humans, and it is a retrieval-time job** (Koster et al. 2018, `raw/koster-2018-big-loop-recurrence-hippocampal-integration-across-episodes.md`; full table on [[wiki/entities/remerge.md]]). The study uses 7 T fMRI at 0.8 mm with the entorhinal cortex cut per subject into thirds: superficial (≈ II/III) and deep (≈ V/VI), middle discarded. In paired associate inference (n = 26), the category of the absent bridge item `B` is decodable from the **superficial** layer on `A–C` trials. Trial-wise deep–superficial informational connectivity ranks with anatomically direct medial-temporal connections, not indirect ones. Across subjects it predicts superficial decoding (r = 0.41, deep r = −0.20), re-entry into dentate gyrus/CA3 rather than CA1/subiculum (r = 0.39 vs −0.21), and inference accuracy (r = 0.38). Perirhinal and parahippocampal routes are not supported. Three limits on what this adds to the anatomy. (i) A third of the cortical depth is not a lamina: "deep" pools Va and Vb, and "superficial" pools II and III, so the **Vb → II/III** arm and the **Va → cortex** arm are not separated. (ii) BOLD cannot say whether the return lands on the reelin⁺ layer II cells that project to dentate/CA3. The dentate/CA3 connectivity result is consistent with that, but it is a correlation of correlations. (iii) The comparator reading above predicts a *mismatch* signal (return minus copy of the write), while this study measures *content* being recirculated. Both are possible jobs for one wire, and neither study tests the other's.

**(brainstorm) The two readings make the loop do opposite things.** As a comparator, Vb returns what the store did *to* the query, so the store can correct or flag it. As recirculation, Vb returns the store's *answer* as the next query, so the store can chain. A machine version can carry both, by routing the residual and the reconstruction on separate channels into the input layer. It can also be tested on which of the two the loop's benefit needs: chaining should help two-hop queries and leave one-hop novelty detection unchanged, and the comparator should do the reverse.

---

## What the grid population actually looks like — measured, and it is not one population

> Gardner, Hermansen, Pachitariu, Burak, Baas, Dunn, Moser & Moser 2022 (`raw/gardner-2022-toroidal-topology-of-grid-cell-population-activity.md`). Neuropixels in layers II/III of the medial entorhinal–parasubicular region, 3 rats, 4 sessions, 7,671 units, 6 grid modules of 66–189 grid cells. Method: [[wiki/concepts/topological-latent-decoding.md]].

The wiki's strongest attractor claim lives in this tissue, and this is the primary measurement behind it.

| Finding | Number |
|---|---|
| Module population activity is a **torus** | One `H0`, two `H1`, one `H2` long bar in 6/6 modules, open field and elevated track, `p < 0.001` against a spike-roll null |
| It is the **twisted** torus | The two decoded circles meet at **60°**; rhombus sides 0.67 / 0.72 m — the hexagonal geometry is read out of the population, not inferred from single-cell rate maps |
| Individual cells occupy **one** point on it | Single-peaked toroidal rate maps for the vast majority, in every module and environment |
| The manifold survives **input withdrawal** | Torus present in 5/6 modules in REM and 4/6 in slow-wave sleep; toroidal field centres move ~30° from waking against a ~136° shuffle |
| The manifold survives **broken periodicity** | On a spoked elevated track the single-cell grid pattern loses its strict periodicity and the torus is unchanged |
| The internal coordinate **beats position** | More bits per spike, and better cross-validated Poisson-GLM deviance, for toroidal position than for the rat's physical position, in 5/6 modules |

**The architectural reading, and it is the one a builder should take: the code is rigid and the chart deforms.** Every environment-induced distortion of the grid pattern reported in this region — walls, corners, landmarks, reward sites — is a distortion of the *mapping between physical space and the torus*, because the torus itself is invariant across the same manipulations. The integrator's state space is not a thing the world edits; the anchoring correspondence is (`G39`, [[wiki/concepts/path-integration.md]]).

**And the module is a mixture of three cell types, split by timing alone.** Clustering cells on their spike-train temporal autocorrelogram — no tuning information used — yields **bursty**, **non-bursty** and **theta-modulated** classes, each spanning several modules, each with a characteristic spike width (so they plausibly differ in morphology or biophysics, though none has been matched to the cell classes above).

| Class | Composition | Manifold it carries |
|---|---|---|
| Bursty | the majority of grid cells | The torus, most strongly, in every state; in one module it is the **only** class carrying it during slow-wave sleep |
| Non-bursty | — | The torus, weakly |
| Theta-modulated | **80%** of all conjunctive grid × direction cells, 11% of pure grid cells | Cohomology on this class alone returns a **circle**, corresponding to head direction |

Two consequences for this page. The superficial-layer "grid population" is at least two codes on two manifolds sharing a tissue volume, separable by a statistic that needs neither behaviour nor tuning — which is the empirical form of the mixed-selectivity worry, and the reason a topology estimate over all grid-classified cells reports the weaker answer. And the temporal-statistics classes cut across grid spacing and orientation, so they are not modules and not scales; whatever they are, layer II's two principal-cell chemistries and layer III's homogeneous pyramidals are the obvious candidates and **no one has matched them**.

---

## The prediction that fails: input and output are not reciprocated

The strict reciprocal topology of the entorhinal ↔ CA1/subiculum network predicts that a stream that carries information *in* should be the stream that carries it back *out*. The review says plainly that this is **not supported**:

| Study | Preparation | Result |
|---|---|---|
| Boeijinga & Lopes da Silva | Cat, freely behaving, EEG | Functional separation: lateral entorhinal cortex coupled to the olfactory domain, medial entorhinal cortex coupled to the hippocampus |
| Biella & de Curtis | Guinea pig, isolated *ex vivo* brain | Olfactory stimulation → sequential activation **lateral entorhinal → hippocampus → medial entorhinal → lateral entorhinal** |

Hippocampal output driven by an input that entered through the lateral division comes back preferentially to the **medial** division. Logged as [[wiki/empirical-tensions.md]] `T340`; the evidence is two old, sparse studies and the authors call the output-pathway specificity "underexplored".

**Why a builder should care.** Every architecture in the wiki treats the store's interface as one bidirectional port: the same code that addresses the store receives its return. If the return is routed to the *other* stream, then the write encoder and the read decoder are different modules and the store's output is obliged to arrive in the structural stream's coordinate system regardless of which stream wrote it — which would make "the hippocampus indexes cortical content" and "the hippocampus hands back a *position*" the same statement.

---

## The gateway mixes the two streams before the store does

> van Strien, Cappaert & Witter 2009, *The anatomy of memory: an interactive overview of the parahippocampal–hippocampal network*, Nat Rev Neurosci 10:272–282 (`raw/vanstrien-2009-anatomy-of-memory-parahippocampal-hippocampal-network.md`). The rat tracer literature compiled into an interactive diagram of ~1,600 connections and compared with a "standard model": the subset of connections that eight recent key studies actually use. Figures and supplementary panels are missing from the clip. The diagram shows every connection at equal density, and for most of them the sign (excitatory or inhibitory) is not known. Same senior author as the Witter 2017 review above, eight years earlier.

The standard model treats the entorhinal cortex as a relay with two parallel, separate lines: perirhinal → lateral → hippocampus (non-spatial) and postrhinal → medial → hippocampus (spatial). The source gives four anatomical arguments against it.

| Argument | Wiring | Quantity / evidence |
|---|---|---|
| **The cortical inputs cross** | Postrhinal → lateral division as well as medial. Perirhinal → medial (mainly from area 36) as well as lateral | Share of total cortical input: perirhinal → lateral **15.6%**, postrhinal → lateral **4.9%**. Perirhinal → medial is equal to postrhinal → medial, **7.5%** as stated (Burwell & Amaral 1998) |
| **The two divisions are wired to each other** | Medial layers II, III, V, VI → lateral superficial layers. Lateral II, V → medial superficial. Lateral III, VI → medial superficial *and* deep | Lateral entorhinal cortex is needed for odour–place associations |
| **The layers are wired to each other** | Deep ↔ superficial | Medial-entorhinal firing is correlated across all layers during spatial tasks |
| **No laminar split into "in" and "out"** | Layers III, V, VI also project to the dentate gyrus (weaker than II). Layers II, V, VI also project to CA1/subiculum (weaker than III). CA1 and subiculum project to the **superficial** layers of both divisions as well as the deep ones | Activating the deep layers alone is enough to drive the dentate gyrus |

**What the numbers say about the medial division.** On these figures the rat medial division gets as much perirhinal input as postrhinal input. Its spatial character therefore cannot come from postrhinal dominance. It has to come from its other afferents (pre-/parasubiculum, retrosplenial and visual cortex, in the extrinsic table above). The lateral division is perirhinal-dominated by about 3:1. This is consistent with the fan-in thesis above, and makes it stricter: what defines each stream is its *private* afferents, not its share of the two shared ones.

**The authors' proposal: two association stages at two grains.** The entorhinal cortex associates information *before* the hippocampus, at a more generic level. It holds a "universal" representation, of which the grid map shared across environments is one case. The hippocampus processes the *details* of the same associations through separation and completion. The evidence offered is one human result: hippocampal activity rises when detail is recalled. **(brainstorm)** In machine terms, the store's input is already a what×where conjunction at coarse grain, and the store's job is to individuate instances of it. A model that writes raw `g` and raw `x` into the store separately does the first association in the wrong place.

**The two streams land on the same cells in the trisynaptic path, and on different cells in the direct path.**

| Target | Lateral-division terminals | Medial-division terminals | Arrangement |
|---|---|---|---|
| Dentate gyrus molecular layer | Outer third | Middle third | Same granule cells and interneurons, **different dendritic segments** |
| CA3 stratum lacunosum-moleculare | Superficial part | Deep part | Same cells, different dendritic segments |
| CA1 / subiculum | Distal CA1, proximal subiculum | Proximal CA1, distal subiculum | **Different cells**, by transverse position (table at the top of this page) |

**(brainstorm)** So the binder gets the two streams as separately addressable compartments of one cell, and the direct route keeps them on separate cells. A dendritic-compartment conjunction keeps each stream's contribution separately gateable *at the moment of binding*. An inhibitory input targeting one dendritic band can scale one stream without touching the other, and HIPP interneurons do target the perforant-path band ([[wiki/concepts/pattern-separation-completion.md]]). That is the property `G104` says no structural code in the wiki has: role and filler still separately addressable while bound. It is `L3` realization detail and gets no row of its own. `G122` logs the same table as a third arrangement on its mixed-versus-discrete fork: mixed at the cell, segregated at the dendrite.

**What this does to `T340`.** The tension asks whether the store returns its output to the stream that wrote it. On this wiring, stream-crossing needs no non-reciprocal output wire. Lateral input enters the dentate gyrus and CA3 on the same cells as medial input. Schaffer collaterals then cover the whole transverse extent of CA1 (distal CA3 → proximal CA1, proximal CA3 → distal CA1; [[wiki/entities/hippocampal-formation.md]]). Proximal CA1 projects to the medial division. So an odour that entered laterally can come back out medially over strictly reciprocal CA1/subiculum wiring. The final medial → lateral step of the Biella & de Curtis sequence also has a wire: the intrinsic medial → lateral superficial projection. Logged in the row.

---

## Limitations

- **Rodent, and largely anatomy.** Comparative claims for monkey and human rest on tracer studies in few animals plus connectional MRI; the two-division scheme is explicitly a *proposal* that two subdivisions suffice, against cytoarchitectural schemes that find more.
- **The intrinsic-circuit half is thin on one side.** Lateral entorhinal layer II microcircuitry is preliminary (fan–fan pairs, "present but not prevalent"), basket cells there are described but untyped, and layer III microcircuitry is unknown in both divisions.
- **The central thesis is not tested.** "Phenotype = big input differences + small intrinsic differences" is an inference from two comparisons run separately, not from any manipulation that swaps inputs or circuits.
- **The mouse clustering picture is unrepresentative** and the review says so — the calbindin-island arrangement holds in a restricted posterior patch of mouse medial entorhinal cortex and inverts elsewhere, so any model motivated by "islands and ocean" is motivated by a special case.
- **Connection density is not graded anywhere.** The 2009 diagram shows every connection at equal weight, and the source says density is rarely reported quantitatively in the anatomical literature. The percentages above are the exception. So "weaker" in the 2009 tables is the authors' qualitative call.
- **No functional recordings here.** Grid cells, object-vector cells and lateral-entorhinal object coding are cited, not measured; the page's circuit claims and the wiki's coding claims meet only by juxtaposition. (The coding side is now held separately from a primary — [[wiki/concepts/vector-coding.md]] — but the juxtaposition stands: nothing links the object-vector code to any cell class or laminar position described above.)

---

## Connections

- **[[wiki/concepts/path-integration.md]]** — supplies the substrate constraint the formalism omits: in the layer where grid cells are densest there is **no** monosynaptic excitation between stellate cells, so the recurrent kernel `W` of a grid attractor is realised entirely as disynaptic inhibition through one parvalbumin⁺ interneuron class, and the interaction is a property of the interneuron's fan-in rather than of principal-cell weights.
- **[[wiki/concepts/distributed-reference-frames.md]]** — the anatomy under the frame question: the wiki's *what*/*where* split is a difference in **afferents** to one repeated circuit type rather than two module designs, which pushes `T47` toward "one operator, routed inputs" and makes the frame count a question about input partitions rather than about integrators.
- **[[wiki/concepts/nonspatial-maps.md]]** — names what the non-spatial stream is wired to: the lateral division's object-in-context phenotype comes from olfactory, perirhinal, insular and orbitofrontal afferents onto a circuit architecturally near-identical to the grid-bearing one, so "maps outside space" is a claim about input distribution, not about a second mechanism.
- **[[wiki/entities/hippocampal-prefrontal-channel.md]]** — the gateway that page's top-down arm lands on, drawn at circuit level: the controller's cortical route reaches **deep** lateral-entorhinal layers, i.e. layer V, which is the loop's integrator and the origin of the store's outbound projection — so "control applied at the store's input gateway" is control applied to the layer that also holds the store's return (`G110`).
- **[[wiki/concepts/inhibitory-control-of-coding.md]]** — the same three interneuron families in a second job: there the family sets a *coding feature* of one pyramidal population, here it keeps **two parallel principal-cell channels isolated** (parvalbumin⁺ for the reelin→dentate/CA3 route, 5HT3a/cholecystokinin for the calbindin→CA1 route), which a single global normalisation pool cannot express.
- **[[wiki/concepts/pattern-separation-completion.md]]** — types the input the separator receives: the dentate/CA3 front end is fed *only* by reelin⁺ layer II cells whose local network has no recurrent excitation, and single axons deliver the same vector to both dentate gyrus and CA3.
- **[[wiki/concepts/pattern-separation-completion.md]]** — and prices the two streams against each other at the store's read: under cue conflict the coherent, strongly spatial medial input loses to the weak, barely spatial lateral input in deciding where CA3's attractor lands, so the afferent that *selects* the stored state is not the afferent that carries the most information about it (Neunuebel & Knierim 2014, `T393` on the dentate stage in between).
- **[[wiki/concepts/hippocampal-long-axis.md]]** — an inhibition gradient on the same axis: parvalbumin expression falls from the rhinal fissure ventrally in both entorhinal divisions and is conserved into monkey and human, so the long-axis gradient story has an interneuron-density term at the store's gateway as well as inside it.
- **[[wiki/entities/tolman-eichenbaum-machine.md]]** — the model this anatomy contradicts on one structural point: its `g`/`x` interface is a pair of one-way wires into and out of a store, where the tissue returns the store's output to a deep layer that also holds a **copy of the write** and projects that back up into the input layers.
- **[[wiki/entities/vector-hash.md]]** — the scaffold model's developmental ordering (layer II medial stellates mature first, then layer V, then layer II lateral) is an ordering over *these* cell classes, and this page supplies what matures: a reelin⁺ population with no recurrent excitation, then the deep-to-superficial return loop, then the object stream.
- **[[wiki/concepts/abstract-structural-codes.md]]** — where the grid code physically is, and in what circuit: layer II of the medial division, in both stellate-like and pyramidal-like cells, generated in a network whose only lateral interaction is inhibitory.
- **[[wiki/concepts/predictive-coding-free-energy.md]]** — the same subtract-the-prediction motif proposed one synapse earlier: layer Vb receives a copy of what was sent to the hippocampus alongside the hippocampus's processed return, under a preserved topology, which is the wiring a comparator needs at the *entrance to a memory store* rather than inside a sensory hierarchy.
- **[[wiki/entities/thousand-brains-theory.md]]** — the theory assigns lateral entorhinal cortex "what" and medial entorhinal grid cells "where" as two functional types; the anatomy says one repeated circuit with two afferent sets, which weakens the case for treating them as different column components and strengthens the case for one column type replicated per input.
- **[[wiki/concepts/vector-coding.md]]** — the most abundant *measured* code in the superficial medial layers this page describes (14.7% of cells, above grid cells at 11.3%), and a functional constraint on the afferent story: the code degrades in darkness, so whatever computes it needs the postrhinal/visual fan-in this page assigns to the medial division rather than the self-motion drive the grid attractor uses.
- **[[wiki/entities/state-space-composition.md]]** — assigns this region's vector-cell zoo a computational job: border-, object- and reward-vector cells are *reusable building blocks* precisely because each is a complete path-integrable map in its referent's own frame, so a hippocampal conjunction of grid × vector code specifies a whole state space that arrives with its policy already attached (Bakermans et al. 2025).
- **[[wiki/concepts/hierarchy-of-associativity.md]]** — the two association stages *upstream* of this one, in macaque: perirhinal and parahippocampal cortices each run their own dense intrinsic associational network and supply two-thirds of the cortical input here, so most cross-modal mixing is finished before the entorhinal stage — and the same deep-to-superficial return loop is reported there independently, twenty years earlier.
- **[[wiki/concepts/complementary-learning-systems.md]]** — layer III's hippocampal output is that framework's severable wire: cutting the temporoammonic path disconnects the two learners without damaging either, and the memory that fails is the remote one, which assigns "terra incognita" a systems-consolidation job running cortex → fast store.
- **[[wiki/entities/retrosplenial-cortex.md]]** — the posterior partner that helps define this page's medial division, now paged: its axons terminate almost exclusively in medial entorhinal layer V, so the frame-conversion signal enters at the interface's *output* layer rather than at layer II/III, and the connection is reciprocal (Vann et al. 2009).
- **[[wiki/entities/subiculum.md]]** — the same reciprocal topology typed by cell class rather than by tracer field: proximal subicular neurons (*Nnat*/*Chrna7*/*Nptx1*/*Robo1*) both receive from and project to the lateral division, distal ones (*Nts*/*Cdh7*/*Elf1*/*Scn4b*) to the medial division — so `T340`'s Position A survives one stage further out, still as anatomy (Kinman et al. 2026). Both halves are measured in one preparation: trans-synaptic labelling puts lateral input on 91% proximal cells and medial on 99% distal, and retrograde tracing recovers the same border for the return, with a ~200 µm transition zone — though the medial-projecting fraction (74.3%) is the least clean of seven efferent classes tested, and subicular cells collateralise, so the wire back to one division is carried by cells simultaneously writing to accumbens or retrosplenial cortex (Cembrowski et al. 2018).
- **[[wiki/entities/bb-model.md]]** — the implemented model that assigns this region the grid module and a candidate locus for object-vector cells, and whose one downstream entailment lands here: silencing its retrosplenial transform bank should leave boundary-anchored medial entorhinal responses uninstantiated, and inactivation reports them largely intact (`T383`).
- **[[wiki/concepts/attractor-identification.md]]** — where this region supplies the strongest attractor evidence in the brain, and the contrast it is carried by: a grid module's population states are a 2-torus recovered by persistent homology, and the co-modular cell–cell relationships survive environment changes, environment dimensionality, grid-rescaling deformations *and overnight sleep* — while place-cell relationships in the same recordings survive none of it, which is what rules out models deriving the grid code from place cells (Khona & Fiete 2022, `T389`).
- **[[wiki/concepts/attractor-dynamics.md]]** — where a designed dissociation puts the hippocampal formation's attractor landscape: whether CA3/CA1 switch abruptly between two maps or blend between them is set by whether *this* region's integrator was given two coordinates for the two environments or one, with feature coactivation in CA3's own collaterals producing no switching on its own (Colgin et al. 2010, `T389`, `T394`).
- **[[wiki/concepts/topological-latent-decoding.md]]** — the instrument behind this page's torus result, with its cost: ~35 simulated and ~60 recorded grid cells suffice to reveal the 2-torus, the two-dimensional route reads the toroidal coordinates straight off the barcode's cocycles instead of fitting anything, and the same method applied to the upstream heading circuit finds a purely one-dimensional ring with no toroidal component.
- **[[wiki/entities/perirhinal-cortex.md]]** — the stage upstream of the lateral division: perirhinal cortex computes item familiarity on its own, entorhinal neurons carry both familiarity and spatial information as the junction between the item and arrangement systems, and entorhinal lesions cost object recognition less, and less lastingly, than perirhinal ones (Brown & Aggleton 2001).
- **[[wiki/entities/hippocampal-formation.md]]** — the hub that places this gateway inside the formation by convention and draws its layer II/III write, layer III temporoammonic path and layer Vb return as the entry and exit edges of one circuit diagram, with the owning page named per edge.
- **[[wiki/entities/head-direction-system.md]]** — heading has two candidate routes into the store, and this page holds one of them: the presubiculum projects to medial-entorhinal layers I–III (deep presubiculum to all layers), so heading can reach the hippocampus through layer II/III as well as directly from the presubiculum. Which route dominates is decided by a lesion comparison nobody has run (van Strien et al. 2009). A third route skips the presubiculum: medial, calretinin-positive, narrow-tuned anterodorsal thalamic cells project to the deep layers of caudal medial entorhinal cortex (74% of entorhinal-projecting anterodorsal cells; Hijazi et al. 2026, mouse).
- **[[wiki/entities/remerge.md]]** — gives this page's deep-to-superficial arm a computational job: the store's output is recirculated as its next input, so retrieval can chain across separately stored episodes. In humans the absent bridge item is decoded from the superficial layers on inference trials, in proportion to deep–superficial connectivity, and that connectivity predicts inference (Koster et al. 2018).
- **[[wiki/concepts/abstraction-graph.md]]** — places this structure three times in its requirements table: the structural code at the spatial level under the relation-store / object-store requirement, and two Candidates, the conjunctive binder between structure and content and layer Vb as where the completion score forms.
