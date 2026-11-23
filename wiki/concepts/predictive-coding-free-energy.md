# Predictive Coding and Free-Energy-Based Inference

**One update rule for perception, learning, action and thought: maintain a generative model, propagate only the residual between top-down prediction and bottom-up signal, and minimise that residual by changing activity (fast), weights (slow), or the world itself (action).**

The wiki's core framing names *free-energy attractor dynamics* as one of the rival one-problem reductions to latent graph discovery ([[wiki/concepts/latent-graph-discovery.md]]). This page is that rival stated in full. Its main source (Butz 2016) argues the reduction **does not work on its own**: free-energy minimisation is a learning principle with no preference over *which* structures develop, so it must be supplemented with **structural priors** that force distinct encoding types into existence. That claim is the page's load-bearing content.

---

## The update

Strict hierarchy of layers `S_i`, with `S_0 = X` the sensory layer, activity `y^{S_i}`, forward weights `W^{S_i}`:

```
y^{S_i} ← (1 − α − β)·y^{S_i}  +  γ·W^{S_i}·e^{S_{i−1}}  +  β·(W^{S_{i+1}})^T·y^{S_{i+1}}      (1)
e^{S_{i−1}} = y^{S_{i−1}} − (W^{S_i})^T·y^{S_i}                                                (2)
```

- `y` = the **currently active** predictive encodings; `W` = the set of encodings that are *possible* at all. Activity is the instance; weights are the model.
- Two adaptation timescales fall out of one objective: fast error-minimisation over `y`, slow error-minimisation over `W`. This is the wiki's fast **M** / slow **W** split derived from an inference principle rather than from interference ([[wiki/concepts/complementary-learning-systems.md]]) or sample complexity.

**α, β, γ are precision gates, not constants.** Setting them by relative precision (inverse variance) makes one equation cover four regimes:

| Setting | Regime | Use |
|---|---|---|
| `α = β = γ = 0` | maintenance under no evidence | holding a state across a gap — working memory as a limit case |
| `β > 0` | predictive-coding update | ordinary top-down constraint |
| `β < 0` | biased competition | top-down disambiguation of ambiguous input (Kanizsa illusory contours) |
| `γ ↑` | bottom-up error correction | high sensory precision dominates |
| `γ → 0`, `β ≪ 0` | **decoupling from sensation** | imagination, planning, mental simulation |

The last row is the operational point: **the same circuit becomes a simulator by turning two scalars**, with no separate imagination machinery. See [[wiki/concepts/simulation-based-planning.md]].

**Run the same circuit supervised and it becomes backpropagation.** Predictive coding was formulated for unsupervised learning (Rao & Ballard 1999), but clamping *both* the input and the output layer turns it into a credit-assignment algorithm: the error nodes can no longer relax to zero, and the values they settle on are the backpropagated `δ_l` of Equation 1.5, to a close approximation (Whittington & Bogacz 2017, 2019). Three consequences the wiki should carry:

| | Statement |
|---|---|
| **Autonomy** | The dynamics and the plasticity rule are the *same* whether or not a target is supplied. With the output unclamped the errors go to zero, so the Hebbian update is zero — no phase signal, no wake/sleep switch, no supervisor telling the circuit which mode it is in |
| **Cost** | Information must pass *through* an error node at every hop, so a prediction in an `L`-layer network costs `2L−1` synaptic delays against `L−1` for a feedforward net. Fast to train, permanently slow to run |
| **Anatomical debt** | Each error node needs a one-to-one connection to its value node, which cortex does not show. Recasting the error into the **apical dendrite** of the value neuron itself (the dendritic-error model) removes the extra cell but re-incurs the same one-to-one debt on pyramidal→interneuron connections |

**Weight transport is plausibly self-cancelling here.** Predictive coding inherits the transport problem in a narrowed form: the top-down prediction synapse `i → k` and the bottom-up synapse carrying `ε_k` back to `i` are physically distinct, yet the derivation uses one weight for both, and matching them would need instantaneous communication between two synapses. But both obey the *same* update — error at one end times activity at the other, differing only in which cell is pre- and which post-synaptic — so two independently updated reciprocal synapses drift toward the same value with nothing transported between them (talk-nd-brain-learning-algorithm, **(tentative)**). With the nonlinearity restored the two updates are no longer identical and only *approximate* symmetry emerges, which the literature reports as sufficient. This is a mechanism the wiki did not carry: symmetry as a **fixed point of the local rule itself**, rather than transported (backpropagation), learned toward a fixed random target (eHebb), or partially assumed (sign-symmetry) — see [[wiki/concepts/biologically-plausible-credit-assignment.md]].

**A claimed continual-learning advantage, unmeasured.** Backpropagation moves every weight to serve one global output loss, which is the setting in which previously learned structure gets overwritten; predictive coding's weights each respond only to a residual local to their own layer, and are argued on that basis to preserve existing structure better (talk-nd-brain-learning-algorithm, **(tentative)**). No benchmark accompanies the claim, and it is in tension with the fact that a *clamped* predictive-coding network approximates the same global gradient — if the approximation is close, the forgetting behaviour should be close too **(brainstorm)**. See [[wiki/concepts/continual-learning.md]].

**The anatomical debt may be avoidable rather than relocatable.** Activation Relaxation reaches the same backpropagated `δ_l` with a **single** cell type and a plain MLP connectivity graph, by relaxing the value units themselves onto the gradients (`dx^l/dt = −x^l + x^{l+1}·∂x̄^{l+1}/∂x̄^l`) instead of routing information through error nodes — which also removes the `2L−1` inference-latency cost, since the forward path is a plain feedforward sweep (Millidge et al. 2020). The price is that the value units are then time-shared between representing activity and representing gradient, so a phase signal returns. If cortex really has no cortex-wide population of prediction-error neurons (Walsh et al. 2020), this is the version of the argument predictive coding has to answer. See [[wiki/concepts/biologically-plausible-credit-assignment.md]].

The dendritic row matters because it means "predictive coding" and "dendritic error learning" are not competing hypotheses: substituting `ε_l = y_l − W_{l−1}y_{l−1}` into the value-node dynamics *is* the pyramidal-neuron equation, with the error node's inhibition reappearing as a within-layer interneuron. See [[wiki/concepts/biologically-plausible-credit-assignment.md]].

**Equation (1) assumes the hierarchy is a chain, and cortex's top level is not in it.** `y^{S_i}` couples only to `S_{i−1}` and `S_{i+1}`; every layer is both a consumer and a supplier for its immediate neighbours, and a top-level revision reaches the sensory layer only after `L−1` relays. Satpute et al. 2026 (`raw/satpute-2026-dmn-hierarchical-generative-model.md`, via [[wiki/entities/default-mode-network.md]]) argue the highest cortical system does the opposite on both sides: it **receives selectively** — proportionally more from high-level association cortex than from sensory areas — and **projects diffusely to many levels and laminar types at once**. Three consequences for this page:

| | Chain (equation 1) | Broadcast apex |
|---|---|---|
| Cost of a global model revision | `L−1` relays, during which intermediate levels compute on a repudiated prior | one act |
| Where the compression is enforced | at every hop, uniformly | asymmetrically — on the *upward* path only; the downward path is deliberately wide |
| Control variable available | precision gates `α, β, γ` set the **strength** of the update, per level, independently | additionally a **scope**: how many levels a revision is permitted to reach, gated by whether the immediate past still predicts the input |

The scope variable is the one this page has no expression for. `γ → 0, β ≪ 0` decouples a level from sensation — a *depth-wise local* operation — but nothing in the formalism says "revise all levels now, sourcing the replacement from stored priors rather than from the input", which is what the source assigns to the default mode network at event boundaries ([[wiki/concepts/event-segmentation.md]]). Logged as [[wiki/empirical-tensions.md]] T259; the architecture is treated at [[wiki/concepts/broadcast-hierarchy.md]].

**And the target is not reconstruction.** The same source states plainly that cortical abstraction is **lossy by design**: the generative model does not reproduce expected sensory input in its original form but generates metabolically efficient approximations *sufficient for guiding action*. Every implementation on this page scores itself by the residual `e^{S_{i−1}}` going to zero. If the biological objective is sufficiency-for-action at minimum cost, the residual has a floor that is not noise, and driving it below that floor is spending energy on detail the policy will not use.


---

## The origin: the residual *is* the extra-classical surround (Rao & Ballard 1999)

> `raw/rao-1999-predictive-coding-visual-cortex.md` — Rao & Ballard, *Nature Neuroscience* 2(1):79–87, 1999. The primary this page has so far cited only through Friston 2009 and Whittington & Bogacz. Its contribution is not the update rule (which it inherits from Kalman filtering, Rao & Ballard 1997) but the **one falsifiable physiological consequence** the rule has: a class of receptive-field effects nobody had connected to prediction falls out of it with no free parameters.

### The scheme, in the notation it was written in

```
I      = f(U r) + n                       level 0 ← level 1 : image from causes           (1,2)
r      = f(U^h r^h) + n^td                level 1 ← level 2 : causes from higher causes   (3)
E      = ‖I − f(Ur)‖²/σ²  +  ‖r − r^td‖²/σ²_td  +  g(r) + h(U)                            (4,5)
ṙ  ∝  (∂f/∂x)ᵀ Uᵀ (I − f(Ur))  +  (r^td − r)/σ²_td  −  g′(r)                              (7)
U̇  ∝  (∂f/∂x)ᵀ (I − f(Ur)) rᵀ  −  h′(U)                                                   (9)
```

| Feature | Statement |
|---|---|
| **Two residuals per level, not one** | a level is driven by a *bottom-up* residual `I − f(Ur)` (in the level below's coordinates) **and** a *top-down* residual `r^td − r` (in its own). Equation (1) of this page compresses both into `e`; the simulation kept them on separate cell populations — 32 error-detecting neurons carrying `r − r^td` upward, 256 feedback neurons carrying `Ur` downward |
| **Weighting is by inverse noise variance** | `σ²` vs `σ²_td` — the precision gates `α, β, γ` above, present in the original as variances of the two noise processes rather than as free scalars |
| **The learning rule is Hebbian with the *error* postsynaptic** | `ΔU ∝ (residual)·rᵀ`: presynaptic activity is the representation, postsynaptic is the residual. Local at every level; the top-down prediction never appears in it and influences `U` only through `r` |
| **The objective is code length** | `E` is a negative log posterior, and the authors read it as **minimum description length** — accurate *and* cheap to encode. See [[wiki/concepts/prediction-compression-equivalence.md]] |
| **Receptive-field growth is derived, not stipulated** | one level-2 module predicts several level-1 modules, so effective field size multiplies up the hierarchy; the only assumption is that a dendritic arbor spans a finite patch |

Level-1 basis vectors trained on natural images came out as oriented edges/bars (Gabor-like); level-2 vectors as combinations of them. Localisation required *either* a Gaussian dendritic window *or* a sparse kurtotic prior on `r` — and the physiological results below hold under **both** priors, so they are a consequence of the residual, not of sparseness.

### End-stopping as a positive prediction error, with no fitted parameter

A short bar inside a level-1 field drives the error units hard; extend the same bar past the field and they fall silent. The mechanism is entirely in the training distribution: **in natural images a bar is almost never local**, so the flanking context predicts the centre and the residual vanishes. The authors measured the statistic the argument needs — image autocorrelation along the locally dominant orientation stays high out to **±50 pixels**, against a much faster fall-off in the orthogonal direction, replicated at three image scales and absent in white noise.

| Result | Number |
|---|---|
| Model length-tuning curves vs. cat striate layer 2/3 | close match, and **parameter-free** — the curve is set by natural-image statistics, not fitted to the physiology |
| Error units end-stopped (>50% inhibition), feedback intact | **28 / 32** |
| Same units after cutting level-2 → level-1 feedback | **5 / 32** (82% reduction); the survivors were those whose field orientation was misaligned with the test bar |
| Iso-oriented surround grating | −85.3% response |
| Cross-oriented surround grating | **+19.1%** — orientation contrast *raises* the residual, so facilitation and suppression are one mechanism at two signs |
| Orientation-contrast vs. homogeneous texture, tonic phase | +93.5%, developing over time as in alert macaque V1 |

Corroborating physiology cited by the paper: inactivating higher visual areas disinhibits surround responses in lower areas (anaesthetised monkey); removing areas 17/18 feedback to cat LGN strongly reduces end-inhibition; and extra-classical effects in alert monkey V1 L2/3 appear only **80–100 ms** after stimulus onset — a latency consistent with a cortico-cortical loop rather than with feedforward wiring.

**Why this matters beyond vision.** It is the wiki's cleanest case of a **context effect that is a property of the training distribution rather than of the architecture**. The same network trained on a corpus without long-range oriented correlations would show no end-stopping. Read as a design rule: in a residual architecture, *which* contexts a unit is silent for is a read-out of what its generative model has learned to be predictable — so a suppression map is a free probe of the learned prior, and stimuli constructed to **violate** the training statistics are the sharpest drive available. The authors state this as a prediction: L2/3 cells should respond most vigorously to input whose statistics deviate drastically from natural images.

### The feedback route is not identified by the dynamics

In the linear case (`f(x) = x`) equation (7) can be rewritten with `W = UᵀU` so that the residual descent becomes **recurrent lateral inhibition among the `r` units of one level**:

```
ṙ  ∝  Uᵀ I  −  W r  +  (r^td − r)/σ²_td  −  g′(r)          (8)
```

Some of what equation (1) attributes to descending feedback is therefore reproducible by within-level horizontal connections computing the same quantity, and the paper further notes that repeated subtraction of neighbours' activity approximates **divisive normalization** ([[wiki/concepts/inhibitory-control-of-coding.md]]) — a third wiring for the same arithmetic. This is an identifiability limit of a different kind from [[wiki/concepts/objective-identifiability.md]]'s: there the objective is not recoverable from the representation; here the **route** is not recoverable from the dynamics, even with the objective fixed. Logged as [[wiki/empirical-tensions.md]] **T343**, and it is a third structural consideration for **T259** — a level able to substitute its own lateral connections for the level above's feedback is not straightforwardly a link in a chain of command.

### Two error populations, proposed in 1999 on a different argument

Because the residual is signed and the early visual pathway already splits sign across ON-centre and OFF-centre cells, the authors propose **two distinct cortical populations, one for positive and one for negative prediction error** — the decomposition [[wiki/concepts/prediction-error-neurons.md]] carries from Keller & Mrsic-Flogel 2018 and [[wiki/empirical-tensions.md]] **T341** records. The premises are independent: 1999 argues from *sign representation plus an anatomical precedent*, 2018 from a *firing-rate budget*. Position B of T341 therefore does not stand or fall with the rate-budget premise alone.

### The generalisation claim, and its reach

The paper's closing list of loci where a response looks like a residual — all offered as suggestions, none demonstrated here: MT surround suppression by matching motion direction (predicting that inactivating MST should reduce it); inferotemporal cells firing to a *non-match* against an item held in memory ([[wiki/concepts/memory-read-and-erase.md]]); cerebellum-like structures in electric fish subtracting a corollary-discharge-based sensory expectation ([[wiki/entities/cerebellum.md]]); and midbrain dopamine reward prediction error ([[wiki/concepts/reward-prediction-error.md]]). The claim that predictive coding is *the* canonical cortical computation is 1999 vintage and still rests on the same evidence base that [[wiki/concepts/prediction-error-neurons.md]]'s falsification test 3 was written to supply.

**Limits.** Three levels, static images only (the temporal extension `r(t+1) = f(V r(t))` is written down and not run); linear generative model for the end-stopping simulations; the physiological comparison is to published tuning curves rather than to a held-out recording; and the model has no account of *why* the level-2 field is the size it is, which is what sets the spatial scale of the whole effect.
---

## The precision ratio selects the objective — backpropagation is one setting of one scalar

> `raw/whittington-2017-predictive-coding-approximates-backprop.md` — Whittington & Bogacz, *Neural Computation* 29(5):1229–62, 2017. The primary result the wiki has so far carried only through the 2019 review. Its contribution beyond "predictive coding ≈ backpropagation" is that the approximation is **controlled by the variance parameters `Σ^(l)` of the generative model**, and that varying them sweeps the network through a family of different objectives, of which backpropagation is one endpoint.

**The setup.** A layered generative model, input clamped at the *top* (`l = l_max`), output at the bottom (`l = 0`) — inverted relative to Rao & Ballard, because in a supervised biological setting the input arrives at one sensory cortex and the target at another, and this network is the associative→output-modality half of that arc.

```
x^(l) ~ N(μ^(l), Σ^(l)),   μ_i^(l) = Σ_j θ_ij^(l+1) f(x_j^(l+1))         generative model
ε_i^(l) = (x_i^(l) − μ_i^(l)) / Σ_i^(l)                                   error node        (2.17)
ẋ_i^(l) = −ε_i^(l) + f′(x_i^(l)) Σ_k ε_k^(l−1) θ_ki^(l)                   value node        (2.18)
Δθ_ij^(l) ∝ ε_i^(l−1) f(x_j^(l))                                          Hebbian, at equilibrium (2.19)
```

Setting `ẋ = 0` in (2.18) gives `ε_i^(l) = f′(x_i^(l)) Σ_k ε_k^(l−1) θ_ki^(l)` — **algebraically identical to the backpropagation recursion for `δ`**, when all `Σ^(l) = 1`. The two rules therefore differ in exactly one place: backpropagation's `δ` is evaluated at the *feedforward* activity, predictive coding's `ε` at the *relaxed* activity with the output clamped.

**Three conditions under which they coincide** — worth separating, because only the third is a design knob:

| # | Condition | Why |
|---|---|---|
| 1 | The network already predicts the training outputs exactly | Then `F` reaches its maximum 0 during relaxation, so `x*^(l) = y^(l)` for all `l` and the two updates are *identical* — and both are zero. **The perfect-prediction weights are a shared fixed point**, so the two algorithms cannot diverge at convergence, only en route |
| 2 | Predictions are close to the targets | Clamping the output perturbs the other layers only slightly; the gradient directions stay within a small angle. Measured on a 1-1-1 network: the angle between the two weight-change directions shrinks toward 0 near the objective's maximum |
| 3 | **`Σ^(0) → ∞`** (output-layer variance dominates), learning rate rescaled by the same constant | Clamping a high-variance node barely moves anything upstream, so `x*^(l) → y^(l)` for `l > 0` *regardless of accuracy*. This is the only route to asymptotic equivalence that does not depend on already having learned |

**MNIST, 784-600-600-10, sigmoid, Adam, batch 20, only 20 inference steps (deliberately not converged):** predictive coding with `Σ^(0) = 1` and with `Σ^(0)` large both track the artificial neural network's learning curve; all three reach 0.00% training error and 1.7–1.8% validation error. The approximation is not a handicap at this scale, and it does not require relaxation to convergence.

**What the knob actually buys.** Put both modalities at the bottom (`s^in` at one level-0 arm, `s^out` at the other, a shared unconstrained apex) and the variance ratio picks out a different estimator entirely:

| Precision setting | The network learns | Standard algorithm it reproduces |
|---|---|---|
| `Σ^out ≫ Σ^in` | Predict output from input | **Backpropagation** (linear case: forward regression) |
| `Σ^out ≈ Σ^in` | The direction of maximum variance in the joint data | **First principal component** |
| `Σ^in ≫ Σ^out` | Predict input from output | **Inverse regression** |

Each is best in its own direction and the *equal-precision* setting is second-best in both. Since the apex is unconstrained at test time, one trained network is run in either direction by clamping either arm and letting the other relax — **no separate inverse model, no decoder, the same weights** (§3.3).

**(brainstorm)** This is the sharpest instance in the wiki of an objective being *set by a parameter of the architecture rather than chosen by the designer*. The wiki's G30 asks for a quantity that can be ascended to produce a structural code; here a per-layer scalar — one that is itself learnable in the full framework, and physiologically maps to synaptic gain / neuromodulatory precision — moves the system continuously between a discriminative objective, a generative-variance objective, and its own inverse. A model that could *set* its precisions per layer per task would be selecting its own objective at runtime, which is what [[wiki/concepts/meta-learning.md]] needs and [[wiki/concepts/objective-identifiability.md]] says an observer cannot recover from the representation.

**The paper's own argument that cortex does *not* implement backpropagation.** Not from implausible machinery — from the *probabilistic model backpropagation implicitly assumes*:

| Assumption forced by the backpropagation limit | What real tasks look like |
|---|---|
| All variability enters at the **output layer** (`Σ^(0) ≫ Σ^(l>0)`) | Variability enters at every level — stroke angle and stroke length as much as pixel colour |
| The latent structure is a **chain**: `l_max → … → 0` | The letter is a *common cause* of both the seen shape and the heard sound; the natural graph is a tree with two arms, not a chain |

Both point the same way: the useful regime is the one with **no variance parameter dominating**, i.e. the regime that is *not* backpropagation. The wiki should stop treating backpropagation-approximation as the target for these models and treat it as one calibration.

**The convergence limit is anti-biological, and this is a real cost.** Condition 3 works by driving the error nodes' activity toward zero. A spiking neuron cannot reliably encode a vanishing-magnitude error, so the parameter regime in which the equivalence proof holds is the regime in which the circuit stops being implementable. The proof is a statement about the algorithm, not an argument for the biology — and the MNIST curves show the biologically usable setting (`Σ^(0) = 1`) loses nothing anyway.

**Autonomy, and where it is still short.** No phase signal is needed because the update rule is zero when the target is absent: with the output free, the errors relax to 0 and (2.19) gives `Δθ = 0`. The network can even decide *when* to update — weights change once activity has settled. But a synapse can only detect that *its own two* neurons have settled, not that the network has; whether that local convergence test suffices is untested. A bias unit is a node with constant output `1` **and no error node attached**, so it never contributes a residual.

**Remaining anatomical debts, stated by the authors.** (i) One-to-one value↔error pairing has no cortical evidence; whether distributed pairing works is untested. (ii) Symmetric `θ` for prediction and error return — asserted unnecessary in later work, not shown here. (iii) Error nodes take both signs, which requires reading zero as a *baseline firing rate*, hence high mean rates — true of interneurons, not of pyramidal cells. (iv) The nonlinearity needs extra machinery: an inhibitory interneuron computing `f(x)` on the top-down path (which also fixes the sign, since real inter-areal projections are excitatory) plus a multiplicative `f′(x)` gate on the bottom-up path, i.e. a modulatory rather than driving synapse ([[wiki/concepts/dendritic-computation.md]]).

---

## Scaling: nudge the output, do not clamp it (Kerjan et al. 2026)

> `raw/kerjan-2026-predictive-coding-imagenet-eqprop.md` — Kerjan, Scellier & Høier, 2026. The first predictive-coding network trained on full-size ImageNet (1.28M images, 224×224, 1000 classes): a 10-layer convolutional net at **13.23% top-5 error against a 12.20% backpropagation baseline**. Prior predictive-coding results stopped at Tiny ImageNet (13× fewer images, 12× smaller, 5× fewer classes).

The standard training algorithm on this page **clamps** the output units to the target. That is a design choice, and it is the wrong one at scale.

| Perturbation | Rule | Property |
|---|---|---|
| **Clamping** (Whittington & Bogacz 2017; O'Reilly 1996) | `h_out^β = (1−β)h_out⁰ + βy` | Defines **no cost function**. The resulting weight update is the gradient of *no objective*, even as `β → 0` |
| **Nudging** ([[wiki/concepts/equilibrium-propagation.md]]) | Add `βC(h_L, y)` to the energy: `F = E_PCN + βC` | `C` is free. The update is `(1/β)·∂F/∂θ` at the nudged state, and → `∇_θC` as `β → 0` |

The two are indistinguishable on CIFAR-100 and separate sharply on ImageNet 32×32, where cross-entropy-nudging beats both clamping and mean-squared-error-nudging. **The margin is bought by the freedom to pick `C`**, not by the perturbation mechanics: on that dataset, cross-entropy against mean-squared error moves top-5 error 55.9 → 36.6, while the choice of learning algorithm (equilibrium propagation vs. backpropagation) moves it by ~0.1. So the clamping formulation's defect is that it *has no `C` to choose*. See [[wiki/concepts/energy-based-models.md]] for the full result.

**Two mechanisms this page should carry.**

1. **The nudged relaxation is prediction-plus-error with no learning rate.** Projected gradient descent on `F_PCN = ½Σ‖ε_k‖² + βC` with step size `α = 1` cancels the `h_k` terms exactly, leaving `h_k ← ReLU(f_k(θ_k, h_{k−1}) + ∂ε²_{k+1}/∂h_k)` — bottom-up prediction plus top-down error, the canonical message-passing form of this page, obtained as an update rule rather than assumed. Layers must be traversed **asynchronously** (even indices, then odd; synchronous updates diverge), which makes teaching signals travel **two layers per iteration**, and the required iteration count is therefore the depth of the network: `K ≈ L`.

2. **Inhibitory bottom-up drive should veto top-down error.** Plain projected gradient descent has a defect in one quadrant: a unit whose bottom-up input is inhibitory (`a_k < 0`) *ignores* that inhibition whenever the top-down error is positive, so top-down signal alone can drive it active. The fix ('mod-PGD') is to project the **pre-activation** rather than the rectified prediction, `h_k ← ReLU(a_k + ∂ε²_{k+1}/∂h_k)`, which lets negative bottom-up drive act as an inhibitory buffer — a bottom-up-suppressed unit stays silent unless top-down evidence is strong enough to overcome it. This is the difference between training and diverging to NaN on CIFAR-10 at `K = 5`. **(brainstorm)** It is a precision-weighting rule found empirically: the same "how far may top-down override bottom-up" quantity this page parameterises as `Σ`, implemented as an asymmetric projection instead of a variance.

**Two claims of this page that the result revises.** (i) `∂F_PCN/∂θ` **vanishes at the free equilibrium**, so a nudged-phase-only update is exact in the same limit — a genuinely single-phase, single-equilibrium algorithm, which halves the compute (10 vs. 18 days on one A100) and removes the free/nudged comparison altogether. (ii) The nudged state is **not a minimum** of `F`: equilibration ends at higher total energy than the free state (`ΔF > 0`), so the relaxation is fixed-point iteration onto a *critical point*, and "settling to lower free energy" is the wrong picture for the phase that carries the teaching signal.

**Not yet a biological or hardware claim.** The authors are explicit that it is unknown whether `F_PCN` and this relaxation can be realised in physical dynamics, and equilibrium propagation cost ~12× backpropagation's wall-clock here. The demonstrated result is that the *algorithm* scales — that the ceiling reported for this family was a property of the energy functions people used, not of local error-driven learning.

---

## Hierarchical dynamical models: the generative model is a cascade of attractors

> `raw/friston-2009-predictive-coding-free-energy.md` — Friston & Kiebel, *Phil. Trans. R. Soc. B* 364:1211–21, 2009. The version of this page's scheme in which the *thing being inferred is a trajectory*, not a static cause.

**The model.** Each level `i` emits a cause downward and carries hidden states that link time, all in generalised coordinates of motion (`x̃ = (x, x′, x″, …)`):

```
v^(i−1) = g(x^(i), v^(i)) + z^(i)        ← output of level i is the input of level i−1
x′^(i)  = f(x^(i), v^(i)) + w^(i)        ← hidden states carry memory
```

| Object | Role |
|---|---|
| **causes `v`** | link **levels** — the vertical, structural direction |
| **hidden states `x`** | link **time** — the horizontal, dynamical direction; never observed directly |
| **generalised coordinates** | the derivatives are represented explicitly, so a *trajectory* is a point and prediction over time needs no rollout |
| **empirical priors** | the Gaussian density at level `i` is simultaneously a likelihood for level `i` and a prior for level `i+1` — the hierarchy *is* the prior, nothing is stipulated at the top except at the last level |

Inversion is gradient ascent on the internal energy **in a frame of reference that moves along the trajectory** (`μ̃̇ = Dμ̃ + ∂U/∂μ̃`): the conditional mean chases a moving target, and at the stationary solution *the path of the mean becomes the mean of the path*. This is what lets a fixed-point-style relaxation track a dynamical world.

**The message passing (the two-population claim).** Rewriting the ascent in terms of precision-weighted prediction errors `ξ` splits the network into exactly two populations:

| Population | Encodes | Receives from | Anatomy claimed |
|---|---|---|---|
| **state units** | conditional mean `μ̃^(i)` | error units at its **own** level and the level **below** | deep pyramidal cells (source of backward connections) |
| **error units** | `ξ^(i) = Π^(i)(μ̃^(i) − prediction)` | state units at its **own** level and the level **above** | superficial pyramidal cells (source of forward connections, and the main generators of local field potentials / event-related potentials) |

Only two things ever cross a level boundary: **prediction error going up, predictions coming down** — inference at level `i` needs `ξ^(i)` and `ξ^(i+1)` and nothing else. Two asymmetries follow and are the paper's anatomical evidence: the motion of a state unit is a *linear* mixture of bottom-up error (so forward drive is obligatory and does not depend on other forward inputs), whereas predictions enter through the nonlinear `f, g` (so backward connections are modulatory) — matching the observed driving/modulatory split and the slower time constants of feedback. See [[wiki/concepts/canonical-cortical-microcircuit.md]].

**One error unit or two, and a spike count that does not fall.** Both claims above are contested by the cortical cell-class literature (Keller & Mrsic-Flogel 2018, [[wiki/concepts/prediction-error-neurons.md]]):

- **`ξ` is signed, and cortex may not be able to carry a signed residual on one population.** L2/3 principal cells have baseline rates too low for a rate *decrease* to encode "less input than predicted", so the error computation may need two oppositely wired circuits — bottom-up excitation vs top-down inhibition for the positive error, top-down excitation vs bottom-up inhibition for the negative one — with opposite effects on the receiving state units. [[wiki/empirical-tensions.md]] **T341**. A machine network using one signed unit is making an unstated assumption about baseline activity.
- **The efficiency justification does not survive counting.** For every bottom-up spike cancelled there must be a top-down spike carrying the prediction that cancelled it, so total spikes are roughly unchanged and predictive coding is *not* cheaper per bit of transmitted information. The architecture's actual payoff is that the state estimate is updated by top-down as well as bottom-up input, and can therefore be run with `γ → 0` as a simulation — which is the same switch this page derives below, arrived at as the *reason for the architecture* rather than as a mode.
- **The strict hierarchy of equation (1) is an assumption about cortex, not a finding.** Any two areas with a learned transformation between their coordinate systems can exchange predictions and errors in *both* directions, whether or not either is above the other; a variant with predictions ascending and errors descending is a live alternative. [[wiki/empirical-tensions.md]] **T259**, **T341**.

**Hierarchically coupled attractors.** The load-bearing move: `f` at each level is an attractor flow, and the states of the level above enter as its **control parameters**, reshaping its manifold (demonstrated with two coupled Lorenz systems driving a synthetic syrinx; the higher one an order of magnitude slower, its Rayleigh/Prandtl values switching the lower through fixed-point → quasi-periodic → chaotic regimes).

| Claim | Statement |
|---|---|
| **Manifold = *what*, state = *where*** | the shape of the low-level manifold says which sequence is being expressed; the neuronal activity says where on that sequence the percept currently is |
| **Categories are coordinates** | every point in the higher state space names a manifold, i.e. a category of sequence — so perceptual categorisation is *locating a point*, not selecting a label |
| **Sequences of sequences, by induction** | a level's states are control parameters for the level below, so the construction recurses to arbitrary depth with one mechanism |
| **Slow-above, fast-below is derived** | a higher attractor prescribes the manifold the lower states flow over, so its own state must change slowly — the timescale hierarchy is a consequence of the coupling, not an assumption |
| **Categorisation is a trajectory → point map** | with the second-level dynamics suppressed and flat priors on its causes, three songs are separated after ≈600 ms (about two chirps) with conditional densities that barely overlap (≈100% precision) and 90% intervals containing the true control parameters |

**Structural vs dynamical priors, dissociated by lesion** (simulated, on the same model):

| Cut | Removes | Effect on recognition |
|---|---|---|
| top-down connections from second-level hidden states to their causes | **structural** priors (the manifold-shaping input) | degraded, prediction error inflated — the *milder* of the two |
| self-connections among state units (the coupling between orders of motion) | **dynamical** priors (the generalised-coordinate constraint) | **worse**: frequency tracking survives but the stream is no longer *segmented* — sequential structure is lost entirely |

That the intrinsic, within-level constraint matters more than the top-down one is the result to carry ([[wiki/empirical-tensions.md]] T117): in this scheme most of the work of perceiving a sequence is done by priors on *motion*, not by the hierarchy. It also names a mechanism for segmentation that [[wiki/concepts/event-segmentation.md]] does not have — boundaries fall out of the dynamical prior rather than out of a change detector.

**Omission responses.** Terminating the song early produces (i) a burst of precision-weighted prediction error at the moment of termination, comparable in size to the error evoked by a *missed* stimulus, generated with no sensory input at all, and (ii) a transient **percept with no stimulus**, correctly timed to the omitted chirp, slightly off in frequency. A model that predicts trajectories is therefore falsifiable by omission paradigms, and the wiki's cheapest behavioural test of whether a system's predictions are dynamical rather than reactive.

**(brainstorm) Where a manifold comes from (G47).** [[wiki/concepts/attractor-dynamics.md]] records that every continuous attractor in the wiki has its topology installed by the designer and nothing notices if it is wrong. This scheme supplies the one alternative present in the wiki: **the manifold is set at run time, by the level above, as a small vector of control parameters**, and is itself inferred from data. It does not close G47 — `f`, `g` and the number of levels are still hand-built here and the parameters `θ` are assumed known — but it changes the shape of the question from "learn a topology" to "learn a *parameterisation* of topologies plus an inference over its coordinates", which is a far smaller object and is exactly the amortised form of a category.

**Limits of the demonstration.** Two hand-specified Lorenz attractors; `θ` (the parameters) assumed known, so nothing is *learned* — only states are inferred; Laplace and Gaussian assumptions throughout; three songs; the recognition takes ≈600 ms of simulated relaxation, and one chirp is misperceived because the dynamical prior overrides weak evidence — the same de-noising that makes it work makes it hallucinate.

---

## The laminar implementation, and why forward messages must be faster than backward ones

> `raw/bastos-2012-canonical-microcircuits.md` — Bastos et al., *Neuron* 76:695–711, 2012. Takes Eq. (1) above and assigns each of its terms to a measured cell population; the full assignment table and its falsifiable anatomical prediction live on [[wiki/concepts/canonical-cortical-microcircuit.md]].

The two-population claim (state units deep, error units superficial) is refined into **four quantities plus a precision**: expectations on causes and states go to supragranular excitatory and inhibitory interneurons, errors on causes and states to L4 spiny stellates and L4 interneurons, forward-broadcast error to L2/3 pyramids, predictions to L5/6 pyramids, and **precision `Π` to the gain of the L2/3 pyramidal cell**. The typing rule: *causes are excitatory (they cross levels), states are inhibitory (a graphical model confines them to a node)*.

**A frequency signature falls straight out of the update equation.** Taking the Fourier transform of `μ̇ = … + ξ`, the contribution of angular frequency `ω` in the error units to the expectations they drive is attenuated in proportion to `ω`:

```
|μ(ω)|  ∝  |ξ(ω)| / ω        (approximately, from the first equality of Eq. 1)
```

| Step | Consequence |
|---|---|
| Expectations **accumulate** prediction error | Integration is a low-pass filter — high frequencies are lost going superficial → deep |
| Errors are **nonlinear** functions of expectations (`f`, `g`) | Nonlinearity *creates* high frequencies going deep → superficial (squaring a sine doubles its frequency: beta → gamma) |
| Net | **Prediction errors must express higher frequencies than the predictions that accumulate them** |

This is derived, not fitted, and it matches the measurements: superficial layers are gamma-dominated and deep layers alpha/beta-dominated (Roopun et al. 2006; Maier et al. 2010; Buffalo et al. 2011; Livingstone 1996 — 50% of L2/3 cells oscillating at gamma vs. <20% in L4C and infragranular), the two compartments are coherent within and weakly coherent across (Maier et al. 2010), and feedforward inter-areal influence is carried at higher frequencies than feedback (Bosman et al. 2012). Predictive coding says nothing about *why* gamma and beta specifically — only that the ratio must run in this direction.

**The direct test, and it half-passes.** Bastos et al. 2015 correlate the Granger-influence asymmetry of 28 macaque visual area pairs against those pathways' anatomical SLN, per frequency, and read the direction assignment off the resulting correlation spectrum (`raw/bastos-2015-feedforward-feedback-frequency-channels.md`, [[wiki/concepts/inter-areal-synchrony.md]]). Feedback is carried at **beta, 14–18 Hz** and feedforward at **gamma, 60–80 Hz** — the derivation's prediction, measured on the anatomy rather than inferred from a cognitive contrast. But feedforward is *also* carried at **theta, ~4 Hz**, well below the feedback band, and nothing in the integration argument predicts a slow forward channel. The ordering claim (`error faster than the estimate that absorbs it`) therefore holds between beta and gamma and fails at theta; what survives unqualified is the weaker claim that direction is carried by fixed, separate channels. The authors' escape is that theta feedforward is microsaccadic — a resampling of the retina at 4 Hz, i.e. a new input volley rather than a cortical message — and their conditional-Granger analysis finds the theta influence to be network-mediated where gamma and beta are direct. Logged as [[wiki/empirical-tensions.md]] **T379**.

**Why a builder should care.** It is the wiki's one case where a **spectral measurement reads off the direction of a message** without tracing an axon: measure the high/low power ratio of two populations and the integrator is the low one. Applied to a recurrent machine model with no laminar labels, the same statistic would say which units hold state and which hold residual — a probe for gap G17-style questions that needs no access to weights. See [[wiki/concepts/inter-areal-synchrony.md]].

**Precision as gain, and the attention sign flip.** Placing `Π` on the superficial pyramidal cell's postsynaptic sensitivity makes attention and prediction *separable and opposed* controls on the same signal: an unattended unpredicted stimulus raises the BOLD response, an attended one lowers it (Kok et al. 2011). A subtraction-only account cannot produce the flip; a gain-on-the-residual account predicts it. This is the concrete cash value of the `α, β, γ` precision gates above — they are not scalars in a schematic, they are the synaptic gain of one identified cell class.

---

## Three structural priors (the paper's central proposal)

Free-energy minimisation is indifferent to what kind of encoding forms. Butz 2016 proposes that development must be biased — genetically — toward exactly three encoding types, from which all others compose:

| Encoding type | Predicts | Anatomy claimed | Graph element |
|---|---|---|---|
| **Top-down** | item-specific sensory signals / feature constellations, generalising over space | ventral stream, inferior temporal cortex, fusiform face area; position- and format-invariant identity cells | **node content `x`**, at multiple abstraction levels |
| **Spatial** | mappings of one predictive encoding onto another, posture-dependently, across frames of reference | dorsal stream, posterior parietal cortex; visuo-tactile body-centred frames | **relations between nodes** — a learned change-of-basis, i.e. the `g` side |
| **Temporal** | change in causes, positions, orientations given **forces** | sensorimotor loops generalised to *sensoriforce* encodings | **edges** — labelled by the force that produces the transition |

Two consequences the wiki should carry:

- **Edges are labelled by force, not by action.** Generalising sensorimotor → *sensoriforce* prediction detaches the edge label from the agent's own motor system: the same edge fires whether the agent, another agent, or physics supplied the force. This is exactly the wiki's *edge driver* distinction (controllable vs. exogenous) obtained as a **generalisation of one encoding** rather than as two separate mechanisms.
- **Modularity is derived, not assumed.** The paper's proposition 3 is that modularity develops *because* flexibly relating encodings across space and time requires separable parts. The wiki's standing modular stance ([[wiki/concepts/attention.md]]) gets a functional justification here rather than an anatomical one.

**This is a direct candidate answer to gap G16** (which lever buys graph-structured solutions): the architecture lever, spent on *three typed prediction channels* rather than on one homogeneous predictor. It is a proposal, not a result — no implementation exists.

---

## Why this objective and not another — the existence argument

> `raw/friston-2009-free-energy-principle-rough-guide.md` — Friston, *Trends in Cognitive Sciences* 13(7):293–301, 2009. Supplies the step this page's update rule assumes: `H(Y) = lim_{T→∞}(1/T)∫ −ln p(y(t)|m) dt` under ergodicity, so an agent that persists in a small repertoire of states is an agent minimising time-averaged surprise; surprise is not evaluable (it needs the world's hidden states) but `F = surprise + D_KL(q‖p(θ|y))` is, being a function of sensory input and brain states alone. **Bayesian perception is therefore derived rather than hypothesised**, and since `F = complexity − accuracy` and action can only touch accuracy, action must resample the world until the data match the representation. The full derivation, the three-way partition of represented quantities (states/parameters/precisions), and the code taxonomy live on [[wiki/concepts/precision-weighting.md]].

---

## Active inference: where goals come from

| Component | Statement |
|---|---|
| **Homeostasis as free energy** | divergence between desired and current internal (Hullian, bodily) state *is* free energy demanding minimisation |
| **Goal-directed action** | minimise that divergence by acting — temporal predictive encodings are run **inversely** to recover the forces, then the motor commands, that produce the desired change |
| **Epistemic action** | minimise uncertainty about state estimates, so that goals are reached *with high certainty* — curiosity as variance reduction |
| **Arbitration** | the agent must continuously trade epistemic against goal-directed action; the trade is made by the same free-energy quantity |
| **Attention = action minus execution** | abstract from motor commands to *forces* and behavioural control becomes attentional control; run it on internal encodings and it becomes **thought** |

The last row is the paper's strongest architectural claim: **thinking is action on internal predictive encodings**, produced by the same machinery, motivated by the same homeostatic drive. It supplies a candidate for gap G15 (no control policy over simulation) — rollouts are initiated by homeostatic imbalance and steered by the epistemic/goal trade-off — while leaving *depth* and *stopping* unaddressed.

**The arbitration row is not a trade-off that has to be tuned.** Written over state-action occupancies `μ_t(s,a) = ρ_t(s)π_t(a|s)`, the expected free energy of an imagined future is `⟨ℓ, μ⟩ + Φ(μ)`: the pragmatic, ambiguity and recognition terms are *linear* in the occupancy (an ordinary reward in a latent MDP) and the epistemic term is a *single* convex nonlinearity, the negative state-marginal entropy `−Σ_t H(ρ_t)` (Milosevic et al. 2026). Three consequences for this page. (i) Everything separating active inference from reinforcement learning is that one term — delete it and the objective *is* reward maximisation. (ii) The epistemic/goal balance carries no free coefficient: it is fixed by the objective's geometry, not chosen. (iii) The whole loop above — VFE fits `m`, EFE optimises `π`, deploy, refit — is a **performative** fixed-point problem, because the model is refit to data the policy itself induced; a stable pair provably exists, and whether the loop reaches it turns on state coverage, which the epistemic drive encourages but does not guarantee. See [[wiki/concepts/expected-free-energy.md]].

---

## One model or two: the entangled policy (Taniguchi et al. 2023)

> `raw/taniguchi-2023-world-models-predictive-coding-robotics.md` — a survey bridging machine world models and predictive-coding robotics. Its sharpest contribution to this page is a design question the two literatures answer differently without noticing.

| | Machine world models | Predictive-coding neurorobotics |
|---|---|---|
| What is learned | `p(z′\|z,a)`, `p(x\|z)` — and a *separate* `π(a\|z)` or cost | one joint model over sensation **and** action |
| How an action is produced | optimise or sample from the policy given the model | **inference on the same model** — the action is a latent whose posterior is what the residual descent produces |
| Claimed payoff | task-agnostic representation; a new objective composes at query time (gap G28) | the successes reported across the Tani lineage — multi-timescale hierarchical recurrent nets, precision-weighted error minimisation, robot manipulation, imitation, navigation |

The entangling is deliberate, and this page's own machinery is the reason: if attention is *action abstracted from execution* and thought is action on internal encodings, then perception, control and imagination are already the same update, and factoring a policy back out of it is an extra assumption rather than a simplification. The affordance literature argues the same from the representation side — an action possibility is a property of the agent–environment pair, so an object's code already contains what can be done to it ([[wiki/concepts/affordance-grounded-symbols.md]]).

**What this costs the wiki.** Gap G28 asks for a transitions/preferences factorization and treats its absence as a defect. If entangling is what makes robot-scale learning work, that gap is a *trade* rather than a bug: immediate re-goaling has to be bought back by some other mechanism, and no source in the wiki has priced it. Logged as [[wiki/empirical-tensions.md]] T142.

**The survey's second concession, and it cuts the other way.** Two features of biological inference it names as absent from machine implementations of this page's equations: **spontaneous dynamics** (brain information processing runs on ongoing activity that no predictive-coding network in the wiki has) and **specialised inductive biases per region** — the cortical principal gradient from unimodal to heteromodal areas recapitulating a hierarchical generative model, and the what/where split read as a **factorization of the generative model** rather than as a processing convenience. The second is the more useful reading: it says a large world model should be factored by *which statistical regularity each part is tuned to* (fast vs slow scene dynamics, one's own body, other agents, extended events), which is a design rule the wiki's single-hierarchy account does not supply.

---

## The cognitive processing loop

Generalised from the **modular modality frame** architecture (a probabilistic body-image model that represents an arm in many limb-centred low-dimensional frames rather than one high-dimensional one — modularity *for scalability*):

1. **Temporal prediction** → prior state estimate, with a precision loss (uncertainty grows).
2. **Sensory fusion** → local posterior; bottom-up errors pass upward; per-modality plausibility estimated by cross-checking against spatial predictive encodings.
3. **Mutual consistency relaxation** → *global posterior*: pairwise adjustment of active encodings until residual error is approximately minimised.

Step 3 is the expensive one and is explicitly acknowledged as intractable in general — the system is "a highly modular, distributed restricted Boltzmann machine", so the global attractor is approximated by local interactive adjustment, never computed.

**Relation to gap G5 (no joint discover-and-navigate loop):** this loop *is* joint at the activity level — the state estimate is revised while acting, with no discovery-then-use phase. It is **not** joint at the structure level: `W` still adapts slowly and offline relative to behaviour. So the loop closes the instance half of G5 and leaves the meta half open.

---

## Concepts as attractors

| Claim | Content |
|---|---|
| **A concept is a free-energy minimum** | a distributed set of simultaneously active predictive encodings that mutually predict each other without significant contradiction. "Ball" = roundness template (top-down) + size/volume/default-location (spatial) + rolling/bouncing under force (temporal) |
| **Uncertainty is the residual** | the error remaining after activity relaxation quantifies believed uncertainty about the concept — a free confidence estimate, not a separate head |
| **Composition = joint attractor** | "a ball lies in a bowl" is one attractor over both concept sets, related in a relative spatial frame; the two temporal interaction predictions *cancel*, which is what "lies stably" means |
| **Composition is gated by consistency** | "a bowl lies in a ball" is hard to imagine because a ball affords no interior — the composition has no low-energy state. Semantic anomaly = failure to find a minimum |
| **Symbol-like behaviour without symbols** | rule- and symbol-like structure is carried by distributed attractors; the proposal is explicitly positioned as *grounding* SOAR/ACT-R-style production rules rather than replacing them |
| **Thought = attractor succession** | pursuing an idea is exploring concepts and compositions by event-schema-driven activity change over time ([[wiki/concepts/event-segmentation.md]]) |

**The first empirical test of this claim at brain scale** (Englert et al. 2026, [[wiki/entities/fcann.md]]). The free-energy learning rule `ΔJ_ij ∝ σ_iσ_j − L(·)σ_j` predicts a *geometric* signature — the attractors it writes are approximately orthogonal, so they coincide with the eigenvectors of the coupling matrix. Reading the human functional connectome (`J = −Σ⁻¹`) as coupling weights and relaxing, the resulting attractors do align with those eigenvectors, converge ~9× faster than degree-preserving permutations of the same connectome, and explain more held-out variance than principal components fitted to the activity itself. Three things this adds to the page. (i) "Concepts are free-energy minima" acquires a testable consequence that is not about behaviour: it constrains the *weights*. (ii) The inverse temperature `β` is the **precision of the prior**, with `β → ∞` a binary Hopfield net that ignores its input entirely — the same precision-gating logic as `α, β, γ` above, applied to the landscape rather than to a layer. (iii) The intractable global relaxation of step 3 is here run to convergence in ~380 iterations on 122 coarse-grained units, which is what "approximate by coarse-graining rather than by locality" looks like in practice.

**Why this matters for gap G21/G22.** The wiki's composition gap asks how outputs of separate modules are joined, and why only a handful of the astronomically many possible compositions are ever built. This page supplies a mechanism for both halves at once: **join by mutual constraint satisfaction, select by energy**. Compositions that fail to reach a minimum are never built, so the combinatorial explosion is pruned by the physics of the representation rather than by a corpus or a teacher. Two costs: the relaxation is intractable in general (approximated locally), and nothing here shows that *low energy* and *correct* coincide — an attractor is a consistency criterion, not a truth criterion.

**(brainstorm)** Read against [[wiki/concepts/latent-graph-discovery.md]], this is not a rival to navigation but a *substrate* for it: an attractor is a node, the relaxation is the node's identity check, and an event schema is an edge with typed endpoints. The reduction that survives both readings is "navigation over a graph whose nodes are implicitly defined as energy minima" — which buys de-aliasing (two identical observations at different graph positions relax to different attractors if their context differs, gap G2) at the cost of nodes being defined only up to the relaxation's convergence.

---

## A prior that evidence, action and knowledge all fail to revise (tentative)

> `raw/talk-nd-free-energy-principle.txt` — a conceptual explainer with no formalism; every claim in this section is **(tentative)**. Its content restates the generative/recognition pair and the `F = complexity − accuracy` trade already on this page. What it adds is one worked *counterexample* to the loop's usual reading, the **hollow-mask illusion**: a mask rotated to show its concave side is still perceived as convex.

| Element | Content |
|---|---|
| The two candidate explanations | (i) a concave face under ordinary illumination; (ii) a convex face under unusual illumination |
| The arbitration | the face-is-convex prior is precise enough that mis-explaining the shading is the *cheaper* accuracy cost — so `F` is lower for (ii), and (ii) is what is perceived |
| The part that is load-bearing | **knowing the mask is hollow does not change the percept.** A correct, high-confidence belief held at the reportable level never revises the level below |
| The offered reason | the prior sits in evolutionarily older visual circuitry that the analytic level cannot write to |

**Why this is a constraint on Eq. (1) and not just a curiosity.** The update has a top-down term `β·(W^{S_{i+1}})^T·y^{S_{i+1}}` whose weight is a precision gate. Impenetrability says that for this layer pair, the gate is effectively pinned at zero *for the reportable level's message* — or, equivalently, that the face prior's precision is not among the quantities the system infers. Either reading contradicts the wiki's Friston 2009 line that precisions are represented and updated by the same rule as states and parameters ([[wiki/concepts/precision-weighting.md]]); logged as [[wiki/empirical-tensions.md]] T128.

It also sharpens the picture the illusion is usually used to support. The mask is normally cited as evidence that top-down prediction dominates bottom-up evidence — but the *dominant* top-down signal here is not the agent's best current belief. It is a fixed one. So "top-down wins" and "the highest level wins" are different claims, and the illusion separates them.

**(brainstorm)** The deployable version is a **precision floor on a designated subset of priors** — an architectural way to install core knowledge without hand-writing content ([[wiki/concepts/core-knowledge.md]]): pick a small set of latents, clamp their prior precision above what evidence can move, and the resulting system gets the benefits the wiki wants from installed structure (fast disambiguation of occluded and ambiguous input, refusal of physically absurd parses) *and* the failure mode that certifies it is doing that job — a systematic, unrevisable illusion. The illusion is not a defect to be engineered out; it is the observable signature that the floor exists. A model with no such failure has no installed prior, only a strong regularizer.

## Open problems

- **Is the locality advantage real or rhetorical?** Local residual descent is claimed to resist catastrophic forgetting and to be more parallelisable and sometimes more efficient than backpropagation (talk-nd-brain-learning-algorithm, **(tentative)**), but the same framework's headline result is that clamped predictive coding *approximates backpropagation* — the two claims are only compatible if the approximation is loose in a specific, unquantified way.
- **No implementation.** The paper is an integrative sketch; no system implements the three-channel prior, the event abstraction, and active inference together. Every claim below the equations is unverified.
- **The structural priors are stipulated.** Why *these three* channels and not four or two is argued functionally, not derived from free energy — which concedes that the principle underdetermines the architecture.
- **Event-boundary detection is not derived from the principle.** Butz 2016 states outright that deriving segmentation from free energy "remains a future challenge"; the working proposals are multiplicative gates and explicit change monitors ([[wiki/concepts/event-segmentation.md]]).
- **The global attractor is intractable.** Local relaxation approximates it with no guarantee, so "concepts are free-energy minima" is a definition the system can never verify it has met.
- **The precision hierarchy is not uniform, and nothing says which gates are frozen.** If some priors are cognitively impenetrable (hollow mask, `talk-nd-free-energy-principle`, **(tentative)**) while others revise readily, then the free-energy account is silent on the partition — which prior is a constant and which is inferred is exactly the choice the principle was supposed to remove.
- **Social and linguistic dimensions are excluded by the author.** Other agents are treated as items; intentionality, and any account of how language shapes the encodings, are left out — the same boundary that T8 sits on.
- **The data problem.** Developmental-scale, self-motivated sensorimotor experience is not obtainable from robots (days at best); the proposed substitute is game-engine virtual reality. Whether structure learned in a simulator is the structure the theory is about is untested.

---

## Connections

- **[[wiki/concepts/counterstream-organization.md]]** — removes one of the anatomical arguments for this framework's up/down asymmetry: quantitative dual-tracer tracing shows topographic precision, divergence and axonal bifurcation index the supragranular/infragranular compartment rather than the direction of the pathway, so "feedforward is topographic and driving, feedback is diffuse and modulatory" holds only for the long-range pathways that originate exclusively from layer 3B and layer 6, and not for the 75% of corticocortical neurons that are short-to-medium range.
- **[[wiki/entities/m2-auditory-cortex-filter.md]]** — a measured descending term in a functional form this formalism's implementations rarely offer: neither a scalar gain nor a full content prediction, but an **addressed gain** — a movement-gated notch at one point on the tonotopic axis, whose width is inherited from the tuning of the interneurons that deliver it. It also supplies the acquisition schedule the update rule is silent about: 5–9 days for an arbitrary contingency, and nothing at all unless the sensory rate is a function of the movement's magnitude.
- **[[wiki/entities/affordance-active-inference-model.md]]** — this scheme reused unmodified with the whole content in the generative model: nested winnerless competition as the prior, reflex arcs as the action channel, and `Π` placed regionally — which turns an abstract update rule into a behaving agent whose lesions have syndromes.
- **[[wiki/concepts/epistemic-value.md]]** — the other half of the alternation, and where the distinction this page maintains gets broken: every epistemic quantity there is defined over a distribution that variational fitting produced, and every deep implementation surveyed substitutes a factor of the *generative* model for the variational one inside the expectation, which silently severs the epistemic term from the free-energy bound it is supposed to descend.

- **[[wiki/concepts/continual-learning.md]]** — the claimed payoff of locality: weights driven by a layer-local residual rather than by one global output loss are argued to overwrite prior structure less, an unmeasured claim sitting alongside this page's backpropagation-approximation result.
- **[[wiki/concepts/latent-graph-discovery.md]]** — the named rival reduction, stated in full; its three predictive-encoding types map onto node content, inter-node relations and edges, and its activity/weight split is the fast-**M**/slow-**W** split derived from inference.
- **[[wiki/concepts/event-segmentation.md]]** — the abstraction layer built on top of this substrate: events are *sets* of active predictive encodings, boundaries are significant changes in that set — and the lesion result above says the segmentation actually comes from the *dynamical* prior (coupling between orders of motion), since cutting it destroys sequential structure while leaving frequency tracking intact (Friston & Kiebel 2009).
- **[[wiki/concepts/affordance-grounded-symbols.md]]** — the same residual objective with the target moved from sensation to *the effect of an action*, which turns prediction error into a category-carving signal: situations whose consequences the agent cannot separate collapse to one discrete code (Taniguchi et al. 2023).
- **[[wiki/concepts/simulation-based-planning.md]]** — supplies the switch that turns perception into simulation (`γ → 0`, strongly negative `β`) and the homeostatic drive that initiates a rollout.
- **[[wiki/concepts/complementary-learning-systems.md]]** — reaches the same two-timescale split from a different premise: here it is activity-vs-weight adaptation under one objective, there it is interference between a sparse store and a distributed one.
- **[[wiki/concepts/abstract-structural-codes.md]]** — spatial predictive encodings are a second, learned candidate for `g`: content-invariant frame-of-reference mappings acquired from multimodal correlation, where grid codes are periodic and given.
- **[[wiki/concepts/attention.md]]** — attention here is *action abstracted from execution*: the same active-inference machinery pointed at internal encodings, which is what makes thought and behaviour one mechanism.
- **[[wiki/concepts/working-memory.md]]** — `α = β = γ = 0` is maintenance in the absence of evidence, i.e. active maintenance recovered as a limiting case of the inference update rather than as a dedicated store.
- **[[wiki/concepts/biologically-plausible-credit-assignment.md]]** — predictive coding is the local rule this page runs on; the error `e` is computed within a layer, so no weight transport is needed — and clamping the output layer turns the same circuit into a close approximation of backpropagation, at a cost of `2L−1` synaptic delays per forward pass and a one-to-one error↔value wiring the cortex does not show (Whittington & Bogacz 2019). The 2017 primary result sharpens the relation: the equivalence is *exact* when the output-layer variance dominates, at the price of driving error activity to zero, so the family contains backpropagation as a boundary case rather than aiming at it (T119).
- **[[wiki/concepts/core-knowledge.md]]** — the direct rival on origins: this page derives "innate" conceptual primitives from very early sensorimotor prediction (tension T12), while supplying the same *kind* of thing — a small set of installed structural biases.
- **[[wiki/concepts/synaptic-plasticity.md]]** — the slow half of the update (`W` adaptation to minimise residual error) is a local, error-driven write rule, and the precision gates are a metaplasticity-like control over how much it writes.
- **[[wiki/concepts/shortcut-learning.md]]** — the three typed prediction channels are an architecture-lever bet against shortcuts: a spatial or temporal channel cannot express a purely appearance-based rule.
- **[[wiki/concepts/causal-model-building.md]]** — the rival route to the same target: there, causal fidelity is an explicit criterion on the generative model and is paid for with causal training data; here it is meant to fall out of predicting one's own sensorimotor consequences, with no separate criterion.
- **[[wiki/concepts/compositionality.md]]** — supplies the one mechanised candidate for the coherence that compositionality lacks: a composition is an attractor, so arrangements with no low-energy state are never formed.
- **[[wiki/concepts/amortized-inference.md]]** — the competing account of fast inference: compile the posterior into a feed-forward recognition network, versus converge to it by recurrent relaxation — caching against convergence.
- **[[wiki/concepts/energy-based-models.md]]** — the near-identical formalism from the machine-learning side: same scalar minimised over activity at inference and over weights at learning, but the energy is explicitly *not* a log-probability and representational collapse is the central obstacle — a threat that does not arise here because a residual against present sensory input cannot go flat.
- **[[wiki/entities/h-jepa.md]]** — the engineered counterpart of this page: an abstraction hierarchy trained by prediction, decoupled from sensation for planning, with a differentiable cost supplying the homeostatic drive; it derives the same abstraction levels this page stipulates as three typed channels.
- **[[wiki/concepts/three-component-framework.md]]** — supplies the slot-by-slot reading of this architecture: description length is its objective function, local residual descent its learning rule, the typed hierarchy its architecture — the wiki's one proposal that fills all three slots at once.
- **[[wiki/concepts/thermodynamic-bounded-rationality.md]]** — places this page's free energy inside a wider variational principle, `max E[U] − (1/β)KL(p‖p₀)`. Surprise minimisation is one choice of potential, and restricting the recognition density to a model class is what makes the inference bounded. Variational Bayes is then bounded rationality applied to belief (Ortega & Braun 2013).
- **[[wiki/concepts/divergence-objectives.md]]** — types the residual: `e` is surprisal, its minimisation is cross-entropy against sensation, and the variational bound optimises the *reverse* (mode-seeking) direction, which is the information-theoretic reason relaxation lands in one attractor instead of averaging several.
- **[[wiki/concepts/contextual-inference.md]]** — the same residual-driven update with the residual *routed*: prediction error is distributed across a discrete set of context models in proportion to their responsibility, instead of being absorbed by a single model (Heald et al. 2021).
- **[[wiki/concepts/offline-replay.md]]** — generative-model sampling with sensory input clamped off: the same forward pass this page uses for imagination, run offline for a learning rather than a control purpose.
- **[[wiki/concepts/distributed-reference-frames.md]]** — the same commitment to reference-frame transformation as a core cortical operation, reached from the grid-cell side: a universal egocentric→allocentric conversion predicted across all sensory cortices, with posterior parietal cortex as the candidate site this page had already named.
- **[[wiki/entities/spiking-tem.md]]** — an explicit predictive population in a trained circuit: MEC III is trained to predict MEC II one step ahead, and its spatial tuning is only measurable against the *future* position (gridness low at the current position, significantly higher one step ahead), which is what a prediction-carrying layer should look like in recordings.
- **[[wiki/entities/adaptive-cann.md]]** — prediction-ahead with no prediction: a constant anticipation time `t_ant ≈ (A_uτ_v/α)(m − τ/τ_v)`, independent of input speed, emerges from the competition between an intrinsic drift and an external drive, so lead time is set by a gain rather than by a generative model or a prediction error.
- **[[wiki/entities/fcann.md]]** — the first empirical test of a *geometric* prediction of free-energy minimisation: if attractors are learned priors written by the contrastive rule `ΔJ_ij ∝ σ_iσ_j − L(·)σ_j`, they must come out approximately orthogonal, and in human functional connectomes they do — with stochastic relaxation read as posterior sampling and the inverse temperature `β` as the precision of the prior.
- **[[wiki/entities/boltzmann-machine.md]]** — names the substrate this page invokes ("a highly modular, distributed restricted Boltzmann machine") and its escape from the intractable global attractor: in a ratio between two states differing in one unit the partition function cancels, so local interactive adjustment samples a globally normalised distribution without ever evaluating `Z`.
- **[[wiki/concepts/dendritic-computation.md]]** — a candidate physical substrate for the prediction channel: a distal NMDA spike depolarizes the cell for 50–200 ms without firing it, so a detection is a prediction held over a behavioural interval on an anatomically separate pathway from the feedforward drive carrying the evidence.
- **[[wiki/concepts/canonical-cortical-microcircuit.md]]** — the laminar substrate the hierarchy assumes: feedforward projections originate in layer 2/3 and terminate in layer 4 above, feedback originates in layers 5/6 and terminates outside layer 4 (mostly layer 1, on distal apical tufts) — and the superficial-layer-neuron percentage makes hierarchical *depth* a measured continuous quantity rather than a stipulated layer index (Douglas & Martin 2004) — and the laminar assignment runs the other way too: superficial pyramidal cells are the error units (only prediction error goes up) and deep pyramidal cells the state units (only predictions come down), which makes local field potentials a direct read-out of prediction error (Friston & Kiebel 2009). — and holds the full cell-class assignment of this page's equation terms, together with the two intrinsic connections predictive coding requires that the measured microcircuit does not yet report (a falsifiable anatomical prediction) and the rival explore/commit reading of the same layers (T118).
- **[[wiki/entities/thousand-brains-theory.md]]** — shares this page's premise that cortex is a predictive modeller and denies that the model is singular: prediction is generated by each column from its own next movement inside its own reference frame, not by a top-down residual descending a hierarchy.
- **[[wiki/concepts/attractor-dynamics.md]]** — settling to a joint minimum with two fragments held active is the composition-by-constraint-satisfaction mechanism proposed for G21; and the hierarchical-dynamical version above supplies the wiki's one run-time source of a manifold, with the level above delivering the control parameters that reshape the level below's attractor (Friston & Kiebel 2009).
- **[[wiki/concepts/generalization-optimized-consolidation.md]]** — an internally generated error signal driving long-term learning: the slow learner descends the mismatch between its own forward pass and a target reactivated from the fast store, so consolidation is prediction-error learning against a replayed model rather than against the world.
- **[[wiki/concepts/inter-areal-synchrony.md]]** — where the derived frequency asymmetry becomes a measurement protocol, and where it is tested: band-limited coupling types an inter-module link, the high/low power ratio of two populations says which one is integrating the other's residual, and correlating per-frequency Granger asymmetry against anatomical SLN confirms beta-feedback / gamma-feedforward while adding a theta feedforward channel the integration argument does not predict (T379).
- **[[wiki/concepts/objective-identifiability.md]]** — the precision parameters `Σ^(l)` make that page's many-to-one direction a continuum rather than a list: backpropagation, the first principal component and inverse regression are one architecture and one Hebbian rule at three variance ratios, so no representation identifies the objective, but measuring the ratio would (Whittington & Bogacz 2017).
- **[[wiki/concepts/expected-free-energy.md]]** — and the exact relation between the two halves: the planning objective is this page's variational free energy plus four conditional-entropy corrections (one for the policy, one for the dynamics, two for the observation model), so what makes a method "active inference" rather than planning-as-inference is entirely the correction term, and it can be read off any implementation's loss (Nuijten et al. 2026).
- **[[wiki/concepts/expected-free-energy.md]]** — the other half of the same loop, and the half this page only sketches: the variational free energy above fits `m = (p,ν)` to data, while EFE optimises the policy against that frozen model in imagination — and once written over state-action occupancies it is a linear latent-MDP reward plus a single convex term, so "goals come from homeostatic divergence" acquires an optimisation class, a `O(1/K)` algorithm, and a named failure mode (performativity) (Milosevic et al. 2026).
- **[[wiki/concepts/precision-weighting.md]]** — unpacks the `α, β, γ` gates into a represented quantity with its own substrate and timescale: precision is the third thing a brain encodes (gain), it minimises the path-integral rather than `F` itself so it *must* run slower than the activity it scales, and once inferred it does the work of attention, incentive salience, value and learning rate at once (Friston 2009).
- **[[wiki/entities/deep-active-inference-agent.md]]** — this page's objective built one network at a time and shown to work in isolation: a variational autoencoder (VFE against a fixed isotropic prior) and a deep hidden Markov model (VFE against a learned action-conditioned prior) both minimise free energy and predict the environment well while taking random actions — perception succeeds exactly where control is absent (Champion et al. 2023).
- **[[wiki/concepts/equilibrium-propagation.md]]** — the rule that this page's energy rescues: `E_PCN` puts the free equilibrium at the unique global minimum reached in one forward pass, collapsing the relaxation cost that had confined the method to MNIST, and mod-PGD's inhibitory buffer is this page's `Σ` knob rediscovered as a projection rule.
- **[[wiki/concepts/language-of-thought.md]]** — the rival this page's compose-by-relaxation proposal is aimed at: mutual constraint satisfaction gives composition with no shared symbolic format and no binding operation, at the price that a low-energy configuration is consistent rather than true.
- **[[wiki/concepts/violation-of-expectation.md]]** — the behavioural read-out of this page's central quantity: surprise as prediction error at one level of an abstraction hierarchy, used to rank two futures of one past, with a video model's error trace standing in for infant looking time.
- **[[wiki/entities/ms-ssm.md]]** — the same slow-above/fast-below timescale hierarchy from the opposite direction: this page *derives* it from the coupling (a higher attractor prescribes the manifold the lower states flow over, so it must change slowly), while MS-SSM *installs* it as a prior on the eigenvalue distribution — coarse bands initialised near `|λ| = 1`, fine bands near 0 — and prices it at 5.5 points of ListOps against an unstratified initialisation; its stated motivation is `(tentative)` evidence for hierarchical predictive coding across cortical timescales in human language processing (Caucheteux et al. 2023, cited secondhand).
- **[[wiki/entities/conceptor.md]]** — the architecture's shape without its mathematics: a three-layer hierarchy passing *hypotheses* down (a conceptor is a prior on which subspace the layer below should occupy) and progressively de-noised signal up, with a trust scalar on each link setting the mixing rate — built from linear algebra on state correlation matrices, with no generative model, no residual and no free energy, and beating a parameter-matched linear filter at SNR = 0.5 (Jaeger 2014).
- **[[wiki/concepts/default-self-model.md]]** — the framework applied to the self as generated object: positive illusions as an unattenuated prior in a default social-cognition generative model, with a specific region proposed as the correction term.
- **[[wiki/concepts/broadcast-hierarchy.md]]** — the challenge to equation (1)'s coupling assumption: an apex that receives selectively from high-level areas and projects diffusely to many levels and laminar types at once makes a global model revision cost one hop instead of `L`, and adds an update *scope* variable this page's precision gates cannot express.
- **[[wiki/entities/global-neuronal-workspace.md]]** — the review's own functional reading of a broadcast: workspace neurons hold a compressed high-level model, top-down signals are its predictions and bottom-up signals amplify or contradict them — with the local/global oddball dissociation as evidence that only the *global* prediction error requires a conscious model (the auditory mismatch negativity survives coma, sleep and inattention; the P3 to a global sequence violation does not).
- **[[wiki/entities/integrated-world-modeling-theory.md]]** — the folding construction: a disentangled variational autoencoder folded at its bottleneck so encoder level `k` aligns with decoder level `k` *is* a predictive-coding hierarchy, which makes this page a wiring pattern over a standard architecture rather than a separate model class — with the hedge that descending slow-band input may gate ascending errors rather than explain them away.
- **[[wiki/concepts/loopy-belief-propagation.md]]** — what happens *between* hierarchies where this page describes what happens within one: several folded hierarchies wired at their bottlenecks form a graph with cycles, and iterating messages across it is a turbo-code rather than a deeper stack of the same residual.
- **[[wiki/entities/ventral-visual-stream.md]]** — the rival account of the same anatomy, and the cleanest statement of what would separate them: the feedforward null covers foveal, uncluttered, unoccluded, uncued input under 200 ms and explicitly cedes rivalry, clutter, search and cross-fixation memory to feedback, so the dispute is over where in that space the first pass stops sufficing ([[wiki/empirical-tensions.md]] T278).
- **[[wiki/concepts/neuromodulatory-metaparameters.md]]** — a use for the residual that is neither a weight update nor a precision term: in the two-modulator conceptual model, a predictive module's mismatch signal triggers a noradrenaline-like transient that raises gain and plasticity network-wide, so prediction error is consumed as a *reconfiguration trigger* — the earliest available detector of a contingency change, firing before the value estimate has moved (Mei et al. 2025).
- **[[wiki/entities/cpc.md]]** — the machine method that takes this page's name and drops its mechanism: no residual is ever computed in observation space, the prediction is scored by discriminating the true future latent from random ones, and the paper cites Rao & Ballard and Friston as motivation only.
- **[[wiki/concepts/reasoning.md]]** — the rival reduction in which reasoning stops being a separately-defined operation at all, since one minimised quantity governs perception, action and inference together.
- **[[wiki/entities/entorhinal-cortex.md]]** — the same subtract-the-prediction motif proposed at the entrance to a *memory store* rather than inside a sensory hierarchy: entorhinal layer Vb receives a copy of what layer II sent to the hippocampus alongside the hippocampus's processed return of that same input, under a transverse topology preserved across mammals, which is the wiring a comparator needs (Witter et al. 2017).
- **[[wiki/concepts/prediction-error-neurons.md]]** — the cell-class layer this formalism needs and does not specify, and the three corrections it returns: the single signed `ξ` may have to split into two oppositely wired circuits under cortex's low baseline rate (**T341**), the spike-efficiency justification fails a counting argument, and the strict level-to-level coupling is optional once any two areas hold a learned transformation between their coordinate systems.
- **[[wiki/entities/early-visual-system.md]]** — the one physiological consequence of this page's rule that costs no free parameter: end-stopping and extra-classical surround suppression fall out of a residual hierarchy trained on natural images, and are therefore a read-out of the *training distribution* rather than of the architecture — which also supplies that page's unexplained "lateral or feedback" contextual suppression with a normative account and a proof that response data cannot settle the route (Rao & Ballard 1999, T343).
- **[[wiki/concepts/prediction-compression-equivalence.md]]** — the original objective of this page's scheme stated as code length: Rao & Ballard's `E` is read as minimum description length, so the earliest biological predictive-coding model already filled the objective slot with description length rather than with reconstruction error.
- **[[wiki/concepts/inhibitory-control-of-coding.md]]** — the third wiring for the same arithmetic: repeated subtraction of neighbouring activity under the lateral rewrite `W = UᵀU` approximates divisive normalization, so normalization, horizontal inhibition and descending prediction are one quantity computed on three routes (T343).
- **[[wiki/entities/a24b-m2-v1-projection.md]]** — turns the descending term from a postulate into a measured projection, and prices it: the prediction path into mouse V1 has roughly twice the cell count of the thalamic input and contacts >73% of neurons in layers 1, 2/3 and 6 while touching no layer-4 cell, so `top-down` cannot be realised as a scalar gain or a low-rank modulation; and its amplitude tracks the *predicted change* given the current image rather than the action alone, which is the state-dependence the equations imply and most implementations drop.
- **[[wiki/entities/visual-predictive-coder.md]]** — the derivation this page never gives for *why* the generative model's hidden state should be position: expand the next-observation posterior over latent coordinates and the three factors are encoder, transition operator and decoder, so an implicit spatial frame is the sufficient statistic of the history for the future rather than a stipulated content of the model (Gornet & Thomson 2024).
- **[[wiki/concepts/homeostatic-need-signal.md]]** — the interoceptive half of this page's scheme, measured rather than postulated: a need population carries a set-point deviation from which a *learned* prediction of relief is subtracted, so the trace falls at a food-predicting cue before any nutrient and is retracted when the cue is disconfirmed — and it is the reduction of that interoceptive error, not its level, that conditions preference for exteroceptive cues.
- **[[wiki/concepts/apical-amplification.md]]** — a physical delivery mechanism for the descending term with its sign reversed: feedback arriving on the apical tuft multiplies the receiving cell's feedforward transfer function (threshold halved, gain raised) instead of being subtracted from it, which needs no learned inhibitory converter and makes a well-predicted input the *loudest* thing on the ascending wire (`T374`, Larkum 2013).
- **[[wiki/entities/dendritic-integration-theory.md]]** — states the cost this framework must pay at the cell: the layer-5 pyramid intrinsically amplifies a match between the descending and ascending streams, so a predictive-coding reading of the same compartments has to buy the sign flip with an added learned inhibitory circuit — treated there as a constraint neurobiology imposes rather than a free modelling choice (`T374`).
- **[[wiki/entities/retrosplenial-cortex.md]]** — a named cortical node for the descending term, with the direction of influence shown to be learned: mouse primary visual neurons track stimulus properties before learning and become more strongly driven by top-down retrosplenial modulation after it, and the region's lesion deficit appears exactly when a learned prediction is violated by distal cues misaligned against local structure (Alexander et al. 2023).
- **[[wiki/concepts/reference-frame-transformation.md]]** — a generative model obtained without training a decoder: reading a frame-conversion interface top-down renders the store's contents into sensory populations on the *same* weights used for inference, with the bottom-up/top-down gain pair as the precision term deciding which direction currently wins ([[wiki/entities/bb-model.md]]).
- **[[wiki/concepts/realised-information-gain.md]]** — the two-policy corollary of this page's framework, measured: faced with input inconsistent with the model, a prediction-error minimiser can update or disregard, and 8-month-olds take the second option monotonically in surprise (`e^{|β|} = 2.44` on the look-away hazard) while a belief-update term in the same regression pulls the other way (`7.02`). So **disengagement is a predicted behaviour of a prediction-error-minimising system**, not a failure of curiosity — and the precision that would decide between the two policies is exactly what neither source measures (Poli et al. 2020).
- **[[wiki/concepts/abstraction-graph.md]]** — **(brainstorm)** a Candidate under row 8 of that page's requirements table: its conflict write, in which the side of a contradiction with the lower composed trust is written against, read as precision-weighted prediction error with precision taken as basin depth; what it would need to show is the loser's update scaling with the winner's depth.
