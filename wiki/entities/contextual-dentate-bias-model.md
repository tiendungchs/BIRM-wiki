# Contextual Dentate Bias Model — Pilly, Howard & Bhattacharyya 2018

**A rate-coded entorhinal–hippocampal model in which the controller's only write is a suppressive, stimulus-independent bias on which *ensemble* of dentate granule cells may fire in the current context. Removing that bias, as a stand-in for prefrontal inactivation, makes previously learned associations from other contexts intrude through shared cues. The model reproduces the impairments in rat odour-discrimination data and one paradoxical facilitation. It needs a store pre-filled with conflicting memories to do so.**

> **Provenance.** Pilly, P. K., Howard, M. D. & Bhattacharyya, R. (2018), *Modeling Contextual Modulation of Memory Associations in the Hippocampus*, Front. Hum. Neurosci. 12:442, doi:10.3389/fnhum.2018.00442 (`raw/pilly-2018-modeling-contextual-modulation-memory-associations-hippocampus.md`). Web clip: figures lost (every plotted curve, the circuit diagram and the per-condition recall images), equations partly garbled. The fits are to Navawongse & Eichenbaum 2013 and Peters, David, Marcus & Smith 2013 (both cited, neither ingested). The authors (HRL Laboratories) hold a pending patent on "a contextually biased memory system".

**Why the wiki holds it.** It is the first implemented system on the task named by `G110`'s `Closes when`: context-cued retrieval in which the distractors are associations that were correct in another context. In it the controller's only write is suppression on the module that feeds the store. It is also the computational reading of the Navawongse & Eichenbaum 2013 inactivation result that [[wiki/entities/hippocampal-prefrontal-channel.md]] carries. Abstraction-graph rows approximated ([[wiki/concepts/abstraction-graph.md]]): **row 11** (a separation stage before completion), and **row 5**'s Candidate "context in the cue as the gate". The model argues that context is not in the cue at all (`T419`).

---

## Architecture

Builds on Ketz, Morkonda & O'Reilly 2013 in the *emergent* simulator (Leabra point neurons).

| Component | Form |
|---|---|
| **Layers** | ECin (superficial lateral entorhinal cortex, layers II/III) → DG, CA3, CA1; CA3 → CA1; CA1 → ECout (deep lateral entorhinal cortex, layers V/VI) → ECin. Upstream cortical groups `X`, `Y`, `R` (two odour cues, the rewarded odour) clamped to ECin |
| **Context ensembles** | DG split into **four disjoint pools** (DGa–DGd), one per context, assigned by hand |
| **The control signal** | Maximal inhibitory conductance `ḡ_i` = **1** for the current context's DG pool and **5** for the other three. "Prefrontal inactivation" = `ḡ_i` = 1 for all four pools. Nothing else in the model is touched |
| **Sparsity** (`k`-winners-take-all, kWTA) | LEC 25%, **DG 1%**, CA3/CA1 2.5% |
| **Unit** | Shunting membrane equation (Eq. 2); output `y = χ/(1+χ)`, `χ = Υ[V_m − θ]₊`; `g_i` set per layer so that only the top `k` cells fire (Eq. 5) |
| **Learning** | `Δw = ε[k_hebb·Δw_hebb + (1 − k_hebb)·Δw_err]`, `Δw_hebb = y⁺(x⁺ − w)`, `Δw_err = x⁺y⁺ − x⁻y⁻` (contrastive Hebbian), `ε` = 0.01, soft bounds [0, 1] |
| **Theta schedule per trial** | First half of the *minus* phase (30 steps): trisynaptic path off, CA1 auto-encodes ECin. Second half (30): monosynaptic path off, CA3 completes and drives ECout, giving the recall. *Plus* phase (30): ECout clamped to the true pattern. Weights update at the end of the plus phase ([[wiki/concepts/encoding-retrieval-alternation.md]]) |
| **Inputs** | Each odour is a random binary pattern on a 6×4 grid with 6 bits on |
| **Read-out** | ECout's `R` field against the target: `P = 100·(1−E)¹⁰ / (0.5¹⁰ + (1−E)¹⁰)`, `E` = root-mean-squared error. Printed as `min(50%, ·)`. The text says chance is 50%, so `max` is meant |

| Projection | Connectivity | `k_hebb` | Weight scale (absolute, relative) |
|---|---|---|---|
| ECin → DG, ECin → CA3 (perforant path) | `p` = 25% | 1 | (1, 1) |
| ECin → CA1 | `p` = 25% | 0.05 | (1, 1) |
| **DG → CA3 (mossy fibres)** | `p` = 4% | 1 | **(10, 3.5)**: the strongest input to CA3 |
| CA3 → CA1 (Schaffer) | full | 1 | (5, 1) |
| CA1 → ECout | full | 0.05 | (1, 2) |
| ECout → ECin | one-to-one | 0.05 | (1, 1) |

Three changes from Ketz 2013: the hippocampal pathways are **purely Hebbian** (`k_hebb` = 1) and only the entorhinal–CA1 loop is error-driven; CA1 has no per-stream slots; the ECout → CA1 back-projection is removed.

**Lifetime pre-training.** Before each experiment, every simulated rat learns two *interfering* lists in contexts `C` and `D`, each sharing one odour per problem with the experimental lists. The protocol says 10 blocks each; § 3 says five.

---

## Key results

Simulated rats, `N` = 10 per group. "Muscimol" = all DG pools released.

| Experiment (rat data fitted) | Manipulation | Model result |
|---|---|---|
| Navawongse & Eichenbaum 2013 | Opposite rewards for the same odour pair in contexts `A` and `B`; test with bias removed | Near-perfect control discrimination; impaired without bias (`t(9)` = 33.52). **The recalled pattern is one context's answer or the other's, chosen at random, and never a blend** |
| Peters 2013 Exp 1A | 8 problems learned concurrently in one context; bias removed for training blocks 1–3 | Slower acquisition (`F(1,54)` = 119.64), no block interaction (`F` = 0.56). Removing the bias in trained controls impairs recall (`F(1,54)` = 654.09); recall recovers when the bias returns |
| Peters 2013 Exp 1B | Problems learned one at a time to criterion | More trials to criterion (`t(18)` = −3.85, `p` = .0012), lower accuracy (`t(18)` = 2.52, `p` = .022), difficulty × inactivation (`F(1,36)` = 21.03) |
| Peters 2013 Exp 2 | Conflicting List 2 (one odour kept, its reward reversed), in the same or a new context, 2×2 | Inactivation `F(1,110)` = 303.76; inactivation × context `F(1,110)` = 22.29. With the bias, a new context helps (`F(1,54)` = 32.28); without it, no benefit (`F(1,54)` = 0.62, `p` = .44). Interference index higher without bias (`t(18)` = 5.99). Perseverative > non-perseverative errors (`F(1,36)` = 7.79); the ratio is unchanged by inactivation (`F` = 0.16) |
| Peters 2013 Exp 3 | Bias removed only while List 1 is learned (blocks 1–3); List 2 then learned in the same context with the bias on | List 1 slower at first (`F(1,54)` = 186.28), equal by block 5 (`p` = .17). **List 2 learned faster by the group that learned List 1 without the bias** (`F(1,54)` = 21.18) |

**Mechanism of the impairment.** Without the bias every DG pool responds partially to the cue. Each pool drives, through its tuned mossy fibres, the CA3 attractor it supported in its own context. CA3 falls into a different basin from trial to trial, so the Schaffer weights see an inconsistent pattern and learn slowly. At recall, the competing basins and the already-tuned CA3 → CA1 → ECout weights corrupt the read-out.

**Mechanism of the facilitation.** A List 1 trace written with all pools open has its CA3 engram tied to granule cells spread across all four pools. With the bias back on, only one pool can support completion of that engram, so List 1 intrudes less on List 2. **The mask in force at write time sets how strongly a trace can later be completed under any one mask.**

### Predictions

| Prediction | Model number |
|---|---|
| **Without pre-training, the inactivation effect largely disappears**: no acquisition difference in Exp 1A (`F(1,54)` = 0.15), and the recall drop falls from 30.45% to 3.36% | Rats raised in one environment should be insensitive to prefrontal inactivation |
| The Exp 3 facilitation survives without pre-training (`F(1,54)` = 28.39) | Its interference is created inside the experiment |
| Denser DG shrinks the facilitation (`k` = 10%: `F` = 17.89; `k` = 25%: `F` = 6.11; baseline 1%); List 1 acquisition is unchanged | — |
| More active DG cells (immediate-early-gene count) under prefrontal inactivation | Untested |
| A mossy-fibre lesion abolishes every contextual effect above | Untested |

---

## The argument against context-as-input

Complementary-learning-systems hippocampal models (O'Reilly & Rudy 2001; O'Reilly et al. 2014) feed context through entorhinal cortex as one more feature conjoined with the items, so the DG code is joint over the two. Pilly et al. argue that such models **cannot produce contextual clustering in DG**: near-identical items in two contexts would recruit heavily overlapping DG ensembles. Measured overlap of DG ensembles across two contexts is about **1%**, against about **30% in CA1** (Thompson & Best 1989; Ramirez et al. 2013). A *task* change inside one environment also recruits a new DG ensemble (Chawla 2005; Satvat 2011; Schmidt 2012). The argument is verbal: no context-as-input variant is simulated (`T419`).

Prior model: Doboli, Minai & Best 2000 ("latent attractors"). Hilar cells pre-wired per context excite their own granule cells and inhibit the others', and an external excitatory kick selects the ensemble. It was never tested on interference. Local circuit candidate: granule-cell ↔ HIPP (HIlar Perforant-Path-associated) interneuron loop for contextual ensembles (Raza et al. 2017).

## Where the bias could come from

| Route | Status in the source |
|---|---|
| Direct prefrontal → DG | **None identified** |
| Prefrontal → supramammillary nucleus (SuM) → DG | Candidate. SuM projects strongly to DG, can gate intra-hippocampal flow and modulate excitability (Vertes & McKenna 2000; Nakanishi 2001). Problem stated by the authors: a small nucleus cannot plausibly address many context-specific ensembles |
| Tonic inhibition of granule cells | α5-containing GABA_A receptors reduce interference between overlapping memories (Engin et al. 2015), so the actuator exists. The controller does not |
| Source error **(tentative)** | The paper cites Xu & Südhof 2013 for SuM and memory specificity. The wiki files that study under nucleus reuniens ([[wiki/entities/nucleus-reuniens.md]]), which matches the published circuit |

Of Depue 2012's three accounts of prefrontal retrieval suppression (direct inhibition of engrams, inhibition of the hippocampal output, attentional competition), the authors place theirs closest to **direct inhibition**.

---

## Limitations

| Limit | Consequence |
|---|---|
| **The context label is given** | Four pools are hand-assigned and the controller is a lookup: `ḡ_i` ∈ {1, 5} indexed by a known context. Nothing infers context, and nothing creates a pool for a new context. Adult neurogenesis is offered as the creation mechanism, as speculation |
| **Pools are disjoint by construction** | The 1% cross-context overlap is built in, not produced. The model cannot test its own argument against context-as-input |
| **No arms against rival control placements** | No query-conditioning variant (context as an ECin feature) and no output-filtering variant are simulated, so `G110`'s comparison is not run |
| **No space** | It cannot test the factorised lesion signature it is meant to explain: in Navawongse & Eichenbaum 2013 CA1 cells lose object selectivity and keep spatial specificity ([[wiki/entities/hippocampal-prefrontal-channel.md]]). Only behaviour is fitted |
| **Fit is qualitative** | Signs and main effects match. Residual differences (Day 1 of Exp 1A, trials to criterion in Exp 1B) are attributed to codes, parameters and random connectivity, not swept |
| **Interference is engineered** | The effect sizes depend on a pre-training regime chosen to overlap the experimental lists by one odour. A 30.45 → 3.36% collapse without it means the headline is a property of the stored library more than of the circuit |
| Small sample, odd statistics | `N` = 10 simulated rats per cell; several `p` values reported as `0` |

---

## Comparison to related models

| | This model | [[wiki/entities/context-modular-memory-network.md]] | [[wiki/entities/latent-cause-model.md]] | vmPFC → MEC → CA1 ([[wiki/concepts/memory-allocation-excitability.md]]) | [[wiki/entities/bb-model.md]] |
|---|---|---|---|---|---|
| What context selects | Which DG pool may fire | Which neurons/synapses of one Hopfield net are live | Which latent cause a trial joins | How much a new CA1 ensemble may overlap an old one | Encode vs retrieve direction of a converter |
| Where the control lands | Separator feeding the store (DG → CA3) | Inside the store | In the inference, no circuit | Entorhinal gateway → CA1 interneurons | Interface between two stores |
| Polarity | Suppressive only | Binary mask | None | Bidirectional | Gain on both directions |
| Context source | Given | Given | Inferred (CRP) | Measured in vmPFC (similarity × lag) | Given |
| Fitted to | Rat behaviour (2 studies, 5 experiments) | None | Rat conditioning (renewal, latent inhibition) | Mouse imaging + causal manipulation | Rat/human spatial data |
| Failure without the control | Cross-context intrusion through shared cues | All stored contexts compete | `α = 0`: phases merge | Overlap shifts both ways | — |

---

## Design reading (brainstorm)

- **A controller can be content-blind and still select content.** The bias names a *pool*, not a pattern, and holds `log₂(contexts)` bits. Which association comes back is decided by the cue completing through the one unmasked pool. This is the cheapest controller-to-store write in the wiki: no query vector, no key, no read-out filter.
- **Write-time masking is not reversible at read time.** Exp 3 says a trace written under one mask cannot later be retrieved at full strength under a different one. A machine store that masks at write must store the mask with the trace, or accept that unmasked writes come out weak and generic. The authors connect this to transfer: weak prefrontal–hippocampal coupling generalises across contexts and strong coupling makes memories specific (van Kesteren 2012; Gerraty 2014, cited). Mask strength is then a specificity/transfer knob (`G38`).
- **Benchmark the controller only against a full library.** The controller's measured value nearly vanishes when the store holds nothing that conflicts with the task. A context-control ablation run on a fresh model measures nothing. Any `G110` comparison must pre-fill the store with associations that were correct elsewhere.
- **A blended separator does not give a blended store.** With all pools partly active, the read-out is still one stored answer, not a mixture, because CA3 settles into one basin. A near-criterion failure-mode test of the dentate's shape (`T393`) must therefore be read *at* the dentate. Downstream of CA3 both shapes look like a step.
- **The mossy-fibre weight is what makes the mask decisive.** Context selection works only because the DG → CA3 input outweighs ECin → CA3 and the recurrents (10 × 3.5 against 1 × 1). In a machine version the separator's vote must dominate the store's direct input, or the mask is overridden by the cue.

---

## Connections

- **[[wiki/entities/hippocampal-prefrontal-channel.md]]** — this model is the computational reading of that page's Navawongse & Eichenbaum 2013 inactivation result: the controller's write is a suppressive bias on the store's input stage, and removing it produces confident intrusion of the other context's association. The model places the gateway at the dentate, where that page's anatomy places it at perirhinal and lateral entorhinal cortex.
- **[[wiki/concepts/pattern-separation-completion.md]]** — adds a controller to that page's table that sets *which* separator units are eligible rather than how strongly they separate. Separation across contexts comes from the mask; separation within a context comes from the 1% `k`-winners-take-all sparsity.
- **[[wiki/entities/context-modular-memory-network.md]]** — the same neuron-gating-per-context mechanism, set at learning and reinstated at recall. This model puts it on a separator upstream of the attractor rather than inside it, and measures what that page's model leaves out: a trace written without its mask cannot later be read at full strength under one mask.
- **[[wiki/concepts/memory-allocation-excitability.md]]** — a third allocation prior beside temporal proximity (the CREB tag) and cortical similarity × lag (vmPFC → MEC): a context index that sets granule-cell excitability by inhibitory conductance, with no comparison and no decay.
- **[[wiki/concepts/encoding-retrieval-alternation.md]]** — this model runs on that page's theta schedule (minus-phase recall, plus-phase clamp, Ketz et al. 2013). It also shows the schedule needs error-driven learning only on the entorhinal–CA1 loop: every hippocampal pathway here is purely Hebbian.
- **[[wiki/entities/latent-cause-model.md]]** — both models explain context-dependent interference. There, context is a feature the inference conditions on and allocation is a cause assignment. Here, context is a mask imposed by a controller and allocation is which DG pool is free, which is `T419`'s split.
- **[[wiki/entities/medial-prefrontal-cortex.md]]** — the region whose inactivation this model stubs as a two-valued conductance. That page's tier split leaves the source open: the dorsal-tier anterior cingulate projection ends in CA1/CA3, downstream of the dentate stage this model needs to reach.
- **[[wiki/entities/hippocampal-formation.md]]** — files this model's bias as a control on the dentate stage in that page's control table, with no identified anatomical route.
- **[[wiki/entities/nucleus-reuniens.md]]** — the study the paper cites for supramammillary memory specificity (Xu & Südhof 2013) is filed there as a reuniens result. So the indirect prefrontal → DG route the model needs has no measured support in the wiki.
- **[[wiki/entities/bb-model.md]]** — the other implemented system with control on an interface rather than a module: content-blind and supplied from outside in both. There it sets the direction of conversion between two stores; here it suppresses part of a separator in front of one store.
