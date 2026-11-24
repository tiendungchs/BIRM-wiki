# Causal Model Building

**Learning is the construction of a model that resembles, at an abstract level, the process that actually generated the data — as opposed to fitting a rule that predicts the data (Lake et al. 2017).**

This is the wiki's sharpest statement of what a "graph" is *for*. Pattern recognition treats prediction as primary; model building treats explanation as primary, and prediction as one query among many. In the core framing ([[wiki/concepts/latent-graph-discovery.md]]) the distinction is whether the recovered edges correspond to the environment's generative steps or merely to correlations sufficient for the training objective — which is exactly the difference between an intended edge and a shortcut ([[wiki/concepts/shortcut-learning.md]]).

> **Provenance.** Lake, Ullman, Tenenbaum & Gershman 2017 (`raw/lake-2017-machines-learn-think-like-people.md`). Causality is one of three ingredients of rapid model building there, with [[wiki/concepts/compositionality.md]] and learning-to-learn ([[wiki/concepts/meta-learning.md]]).

---

## The causality spectrum

Not every generative model is causal. A generative model assigns a probability distribution over data; a **causal** model's generative steps resemble the steps by which the data were actually produced.

| Position | Example | What it buys |
|---|---|---|
| Discriminative | Convolutional classifier: `P(y\|X)` | Nothing beyond the trained query |
| Generative, non-causal | Deep belief network, variational autoencoder — compelling digits by steps bearing "little resemblance to the actual process of writing" | Sampling, density; no purchase on new tasks |
| Generative, weakly causal | DRAW: recurrent generation through an *attentional window*, "only a crude approximation to the true causal process of drawing with a pen"; generalizes from one example but "too broadly, in ways that are not especially human-like" | Partial one-shot transfer |
| **Causal** | Bayesian Program Learning: a concept *is* a motor program — an abstract causal description of how to produce examples ([[wiki/entities/bayesian-program-learning.md]]) | Classification, generation, parsing, and generation of *new concepts*, from one example |

### The ladder underneath the spectrum

The causality literature prices the same spectrum by *which queries each level answers*, which is a sharper instrument than "degree of resemblance" (Schölkopf et al. 2021, adapting Peters et al. 2017):

| Model level | Predict i.i.d. | Predict under intervention / shift | Answer counterfactuals | Physical insight | **Learnable from data** |
|---|---|---|---|---|---|
| Mechanistic / physical (coupled ODEs) | yes | yes | yes | yes | ? |
| Structural causal model | yes | yes | yes | ? | ? |
| Causal graphical model | yes | yes | **no** | ? | ? |
| Statistical | yes | **no** | **no** | no | **yes** |

Two readings this page needs. (1) **The last column is the whole problem.** Exactly one row is reliably learnable from observational data, and it is the row that answers only one query — so every step up the ladder is paid for with assumptions or with data of a different type, never with more of the same data. For a set of coupled ODEs `dx/dt = f(x)` written with the derivative alone on the left, the causal structure can be *read off* (which entries of `x(t)` determine which entries of `x(t+dt)`), but "a differential equation usually requires an intelligent human to come up with it" — which is the search-space argument below, arrived at from the modelling side.

(2) **The causal-graphical / SCM boundary is the counterfactual, and the thing that separates them is the noise.** A causal graphical model is a distribution plus a graph whose edges are causal; intervening means disconnecting a node from its parents, fixing its value, and ancestrally sampling its children — that is enough for interventional queries and *not* for counterfactual ones. An SCM adds the structural assignments and a distribution over the `Uᵢ`, and a counterfactual requires **fixing the values of the noise variables** to what they were in the actual case. Many different `(f, U)` pairs represent the same conditional, so the SCM carries strictly more than the graph plus the distribution. This is the same requirement [[wiki/concepts/counterfactual-probing.md]] states as an execution trace, in the vocabulary of structural equations rather than of programs, and it says exactly what a wiki architecture must retain to be askable a counterfactual: not the graph, not the marginals, but **the per-instance noise draws**.

**The transferable claim:** causality is a matter of degree and it is *paid for with training data of the right type*. The deep models above were trained without access to causal data (how characters are actually produced) and without any incentive to recover the true process — so the failure is attributed to the supervision signal, not to the architecture class. That is the training-data lever of [[wiki/concepts/shortcut-learning.md]], applied to the generative process rather than to the input distribution.

---

### The counter-position: do *not* model the generative process

LeCun 2022 argues the opposite of this page's premise, and the argument is not about causality but about what a model is allowed to *ignore* ([[wiki/entities/h-jepa.md]], [[wiki/empirical-tensions.md]] T18):

- A generative model must account for every detail of its output. Carpet texture, leaves in wind and ripples on a pond are not predictable at any useful horizon, and a generative model can only handle them by pushing them into a latent variable — it cannot **discard** them, because it has no abstract representation of `y` to discard them from.
- A joint-embedding predictive architecture predicts the *representation* of `y`, so its encoder may drop unpredictable detail outright. "Generative latent-variable models are not capable of eliminating irrelevant details."
- The recommendation is therefore explicit: **advocate against generative architectures** for world models.

**Where the two positions actually collide.** They agree that prediction-of-everything is the wrong objective. They disagree about whether the surviving model must be *invertible into the generative process*: this page's richness criterion (parse, generate, create) requires an inverse that a non-generative energy function does not provide, since a JEPA "cannot easily be used to predict `y` from `x`". So the non-generative route buys abstraction at the cost of four of the six richness queries — which is either a fatal loss of the evaluation protocol or a demonstration that the protocol was over-specified, and nothing in either source decides which.

### Which data mode establishes causality

The source's five modes of information gathering (full table on [[wiki/entities/h-jepa.md]]) put a sharper edge on this page's "causal data may be unavailable" problem. Passive observation and active foveation yield correlational structure; active egomotion yields viewpoint structure. Only two modes yield causal structure, and one of them is free:

- **Passive agency** — watching *another* agent act — supports inference of the causal effects of actions with no action of one's own. This is the cheap channel, and it is the same one Bayesian inverse planning exploits. What it buys is now measured: 8 observed trajectories are enough to fix another agent's goal preferences and rationality to the point of predicting its next trial ([[wiki/entities/hbtom.md]]) — though only where the observer's *own* model of the environment's dynamics is already correct, which is precisely what passive agency does not supply.
- **Active agency** — acting oneself — is the only mode that supports causal models of one's *own* effects, and it is where the exploration/exploitation problem enters.

**What a counterfactual requires, stated precisely.** Interventional and counterfactual queries are not the same query, and the difference is a step the wiki was not carrying: a counterfactual is evaluated by (1) conditioning every random choice on what actually happened, (2) intervening mid-execution, (3) re-evaluating downstream — so what it needs is an **execution trace**, not a distribution (Goodman, Gerstenberg & Tenenbaum 2024, following Pearl 2000). Judgements of actual causation then track the probability that the candidate cause was *necessary*. This is a stronger reason to prefer this page's causal parameterisation than the fidelity argument: a model with no record of the steps that produced a sample cannot be asked the question at all, however accurate its marginals.

**A third channel: interventions performed on the model rather than on the world.** Once a generative model exists, a counterfactual can be *stated to it* instead of executed — clamp one variable, sample the rest, and read the dependency structure off the response ([[wiki/concepts/counterfactual-probing.md]]). This does not manufacture causal data out of nothing: the model was fitted to passive video and inherits whatever the passive channel could identify. What it changes is who pays for the intervention. Grouping pixels by co-response to an imagined force recovers object boundaries that beat a *supervised* segmenter, plus the support hierarchy and a rigid/deformable distinction, from a model with no object variable and no interaction data ([[wiki/entities/spelkenet.md]]). The catch is exactly the one this page's fidelity criterion predicts: **nothing checks the counterfactual**. It is scored against human judgements of what would move, never against a real poke, so a systematic error shared by the model and the annotator is invisible.

The stated open question is the split: how much of a world model is reachable without agency at all. That is the quantitative form of this page's causal-data problem, and one half of it now has an answer in a restricted setting: **a state-only predictor identifies the behaviour-policy-averaged future and provably not the effect of alternative actions**, so the passive channel's ceiling is a policy-contaminated transition operator rather than a weak causal model. Worse, *acting is not sufficient either* — what the identifiability condition asks for is conditional action variation given the state (`ρ_tr > 0`), so an agent whose actions are a deterministic function of its state collects data with the same ceiling as a passive observer, and the counterfactual error of the model it learns is amplified by `1/ρ_tr` at unchanged on-policy loss (Zhang et al. 2026, [[wiki/concepts/learned-world-models.md]]). **(brainstorm)** This makes "causal data" a measurable property of a dataset for the first time in the wiki, and the measure is a conditional variance, not a label: causality is bought by *variation the state does not predict*, whatever produced it.

---

## Analysis-by-synthesis

Perception as inversion of a generative process (Bever & Poeppel 2010; Neisser 1966; Eden 1962; Halle & Stevens 1962). The canonical cases:

| Case | Inverted process | Payoff |
|---|---|---|
| Speech | Vocal-tract movements — the motor theory (Liberman et al. 1967) | Explains acoustic variability and blending of cues across adjacent phonemes, which a direct acoustic classifier must absorb as noise |
| Characters | Pen strokes, sub-strokes, relations | One-shot classification at human level; parses match human parses |
| Scenes / games | The game engine that produces the frames | Inference = explaining pixels as objects and their interactions (agent steps on floe ⇒ floe deactivates) |

**Inversion need not be literal.** Causality "does not have to be a literal inversion of the actual generative mechanisms" — the character model treats concepts as motor programs, not as configurations of specific muscles. The requirement is abstract-level correspondence, which is what makes the criterion usable for a machine that does not share the generator's hardware.

---

## Causality as the glue

Why some features stick to a concept and others wash away, even when equally applicable (Murphy & Medin 1985):

| Phenomenon | Explanation |
|---|---|
| "Flammable" attaches to wood, not to money, though true of both | Causal role derived from the *function* of the object |
| "Can fly", "has wings", "has feathers" co-occur; other equally frequent triples do not | A deeper common cause binds them |
| The causal network among a category's features changes how people categorize new examples (Rehder 2003; Rehder & Hastie 2001) | The category is the causal structure, not the feature list |
| How you *learn to write* a novel character changes later perception and categorization of it (Freyd 1983, 1987) | The acquired generative process is part of the recovered concept |

The last row is the strongest of these for a machine: it is behavioural evidence that the representation retains the *production* process rather than the product, and it is directly testable in a model (train two systems on identical images with different stroke-order supervision; the representations should differ).

---

## The richness criterion

A concept is not a classifier. On the source's account, acquiring a concept delivers a bundle of abilities "for free", and they "hang together" (Solomon, Medin & Lynch 1999; Markman & Ross 2003):

| Query | Character version | Frostbite version |
|---|---|---|
| Classify | Recognize new instances from one example | Recognize game objects |
| Generate | Draw new examples | Play |
| Parse | Decompose into parts and relations | Segment the screen into objects and interactions |
| Create | Generate *new concepts* in the style of an alphabet | Invent game variants |
| Explain / communicate | Say what the concept is | Teach a friend to play |
| Re-goal | — | Play for any of ~11 arbitrary new goals (lowest score, closest to 300 without going over, touch every floe once, die as fast as possible) with little or no retraining |

**This is an evaluation protocol, and the wiki needs one** (gap G17). It certifies structure *without* a distribution shift: hold the model fixed, issue queries it was not trained on, and count which ones it answers. A shortcut rule is by construction a mapping to one output type, so it fails every row but the first. Its weakness is the mirror of its strength — it detects the *absence* of a model but a system trained multi-task on all six queries could pass without any of them coming "for free".

---

## Quantitative evidence for the model-building gap

| Comparison | Number |
|---|---|
| DQN on Frostbite vs. professional gamer | 200M frames ≈ **924 hours** of game time (plus ~8× experience replay) for <10% of human score; the human had ~2 hours. The primary source states the same budget as "50 million frames ≈ 38 days" — agent steps at frame-skip 4 rather than emulator frames, so the two figures agree — and adds that the professional tester's 2 h was *practice*, on the same emulator with audio disabled ([[wiki/entities/dqn.md]], Mnih et al. 2015). Improved variants reach 83% and 96%, still after hundreds of hours; at 2 hours they are near random play (~1.5%) |
| Humans on Frostbite | Better-than-chance within minutes; two of the authors matched or beat the professional's score after **15–20 minutes**, having watched ~2 minutes of expert play on video |
| Transfer (Actor-mimic) | Pre-train on 13 games (~4M frames each ≈ 18.5 h/game); new games then reach in 1–2M frames what took 4–5M — still orders of magnitude above human |
| AlphaGo vs. Lee Sedol | 28.4M expert positions + ~100M self-play games, vs. ~**50,000** games in Lee's lifetime |
| AlphaZero, primary-sourced | **44M** self-play games in chess (9 h), 24M in shogi (12 h), 21M in Go (34 h), on 5,000 TPUs, from random initialisation with only the rules given — one instance trained per game. What generalises across the three domains is the *algorithm and its hyperparameters*, never a trained agent, so the Go-variants re-goaling argument in the row above is untouched ([[wiki/entities/alphazero.md]], Silver et al. 2017) |
| One-shot characters | People classify a novel character from **one** example; deep convolutional classifiers pre-trained on 5 alphabets have ~5× the human error rate (23% vs 4%), ~2–3× after 30 alphabets |

**The rebuttal, and the reply.** Objection: the comparison is unfair because humans arrive with vast prior experience. Reply: agreed — and that *is* the claim. "People never start completely from scratch, and that is the secret to their success." The research question is then not "why is the network slow" but **"what form does prior knowledge take, and how is it constructed?"** — which is the wiki's meta-graph question with the sample-efficiency argument attached.

---

## Why not just scale

The source's argument against expecting causal structure to emerge from more data and compute, stated as a claim about *search space* rather than about capacity:

- Evolution can build the ingredients, by massively parallel stochastic hill-climbing over millions of years with innumerable dead ends — so their existence is not mysterious.
- But that search explores **structural variations in architecture**, and "gradient-based learning in weight space is not prepared to do" that.
- Architecture innovation is currently performed by *researchers*, not algorithms: "exploration and creative innovation in the space of network architectures have not yet been made algorithmic."
- If it were made algorithmic (genetic programming, structure search), its dynamics "may look much more like the slow random hill-climbing of evolution than the smooth, methodical progress of stochastic gradient descent."

Recorded as gap G29. Note this is the wiki's third distinct argument that the target cannot be reached by optimizing a fixed model: the identifiability argument ([[wiki/concepts/shortcut-learning.md]] — the intended rule is not a function of the data), the compressibility argument ([[wiki/concepts/universal-induction.md]] — the shortest program need not expose structure), and now the search-space argument.

---

## Open problems

- **No procedure grades causal fidelity.** The "causality spectrum" is stated with examples at each end and no measure in between, so "model A is more causal than model B" is currently a judgement call. The ladder above converts it into a *query checklist* (does the model answer interventional queries? counterfactual ones?) but not into a scalar, and the checklist can be passed by a model whose variables are wrong.
- **A third definition of causal, orthogonal to both.** [[wiki/concepts/independent-causal-mechanisms.md]] scores a model neither by resemblance to the generative steps nor by invariance across environments, but by whether its factors can be *changed independently* — and its Sparse Mechanism Shift corollary is the only one of the three that can be evaluated on unlabelled non-stationary data.
- **Causal data may be unavailable.** The character result depends on stroke-order data. For most domains the generative trace is not observable, and nothing says how much causal structure survives when only the products are seen.
- **Discriminative causal-direction learning does not scale to hierarchies.** Data-driven causal-direction classifiers (Lopez-Paz et al. 2015) outperform prior methods on pairwise tasks, but "it is unclear how to apply the approach to inferring rich hierarchies of latent causal variables" — which is the only case the wiki cares about.
- **Nothing composes the built model with a new objective.** Every evaluation here re-queries the model under the task it was built for; `G28` asks for the other operation — hand a learned environment model an arbitrary new reward and get a policy without re-training — and no result on this page performs it.
- **Explanation vs. compression.** Model building is defined against prediction, but a model that explains is also one that compresses; nothing here separates the two, and [[wiki/concepts/universal-induction.md]] says the shortest program need not be the causal one (gap G26).
- **The rival definition needs no generative process at all.** Arjovsky et al. 2019 identify causation with *invariance across environments*: a predictor is invariant over all environments iff it attains optimal worst-case risk iff it uses only the direct causal parents of the target ([[wiki/concepts/environment-invariance.md]]). This reaches laws no structural equation model states comfortably (`PV = nRT`, `F = Gm₁m₂/r²` — *what causes what?*), and it needs no causal training data, only an environment partition. It is the wiki's cheapest answer to the "causal data may be unavailable" row above, and it buys none of the richness criterion's queries — an invariant predictor still cannot parse, generate or create new concepts ([[wiki/empirical-tensions.md]] T297 turns on whether ordinary supervised learning even has an unstable conditional to fix).
- **The richness criterion may be gameable.** Multi-task training on all six queries would pass the protocol without any of the abilities being consequences of a single underlying model.

---

## Connections

- **[[wiki/entities/alphazero.md]]** — the primary source for this page's game-playing sample-efficiency numbers, and the sharpest statement of what they do and do not price: superhuman play in three domains from the rules alone, with the causal model of the environment *given* rather than built.

- **[[wiki/concepts/latent-graph-discovery.md]]** — states what the discovered edges are supposed to *be*: steps of the generative process rather than sufficient predictors, which is the difference between an intended edge and a spurious one.
- **[[wiki/concepts/compositionality.md]]** — the paired ingredient: composition supplies the parts and causality supplies the coherence that makes an arrangement legal rather than merely possible.
- **[[wiki/concepts/shortcut-learning.md]]** — the same distinction from the failure side: a shortcut is a non-causal generative story that fits; this page adds that the fix is partly a *training-data* lever, since the models criticized were never given causal data or an incentive to recover the process.
- **[[wiki/entities/bayesian-program-learning.md]]** — the worked causal model: concepts as motor programs, evaluated by the richness criterion rather than by classification accuracy alone.
- **[[wiki/concepts/simulation-based-planning.md]]** — a causal model of a domain is precisely the environment model a planner rolls out, and the re-goaling row of the richness criterion is the flexibility only model-based control supplies.
- **[[wiki/concepts/amortized-inference.md]]** — the cost side: causal models are expensive to invert, and amortization is the proposed route to using one in real time.
- **[[wiki/concepts/core-knowledge.md]]** — intuitive physics and intuitive psychology are the two earliest causal models, and the source treats extending them into other domains as the primary job of learning.
- **[[wiki/concepts/universal-induction.md]]** — the formal counterweight: the provably sufficient bias selects the *shortest* program, not the causally faithful one, so simplicity and causal fidelity can come apart.
- **[[wiki/concepts/meta-learning.md]]** — learning-to-learn is claimed to transfer well only over causal, compositional representations, which makes causal structure a precondition for the transfer meta-learning is supposed to deliver rather than an independent ingredient.
- **[[wiki/concepts/predictive-coding-free-energy.md]]** — the rival account of the same target: a generative model inverted continuously by residual minimisation, where "causal" is not a separate criterion but a consequence of predicting one's own sensorimotor consequences.
- **[[wiki/entities/h-jepa.md]]** — the direct rival: it argues *against* generative world models precisely because they cannot discard unpredictable detail, which trades this page's richness queries for the ability to abstract (T18), and its five data-gathering modes say which kinds of experience can establish causal structure at all.
- **[[wiki/concepts/neuroscience-ai-transfer.md]]** — supplies the reverse constraint on that channel: cognitive plausibility as the surer foundation, with biological plausibility claims judged too under-determined to rule mechanisms in or out.
- **[[wiki/entities/hbtom.md]]** — the passive-agency channel quantified: inverting a planner over another agent's trajectories recovers its utilities without acting, and the model's own hand-written dynamics show what that channel does *not* deliver.
- **[[wiki/concepts/affordance-grounded-symbols.md]]** — the cheapest source of the causal training data this page says fidelity has to be paid for: an effect predictor's inputs *are* interventions, so grouping situations by intervention response yields categories carved causally rather than perceptually (Taniguchi et al. 2023).
- **[[wiki/concepts/learned-world-models.md]]** — this page's criterion failing at scale, with a mechanism: learned world models track correlation (brake lights precede deceleration) and break on counterfactuals, and the reason a reconstruction-trained latent drops causally relevant detail is that pixel area, not task relevance, sets the loss weighting — small objects vanish (Long et al. 2025).
- **[[wiki/concepts/learned-world-models.md]]** — and the formal ceiling on the passive channel: state-only prediction identifies the policy-averaged future and not the response to alternative actions, so this page's "causal data may be unavailable" problem reduces, in the controlled-world-model setting, to one measurable number — the conditional variance of the action given the state (Zhang et al. 2026).
- **[[wiki/entities/kan-ode.md]]** — the grey-box case: freezing the known part of a mechanism (`∂u/∂t = D∂²u/∂x² + KAN(u,θ)`) forces the learned module to be the residual and shrinks it enough to be read out as an equation, so *partial* prior structure buys interpretability that neither a black box nor a fully specified model gives. It is also the boundary of the setting — an autonomous ODE with no action input cannot answer an interventional query at all, which is this page's passive-observer limit in its purest form (Koenig et al. 2024).
- **[[wiki/concepts/language-of-thought.md]]** — supplies the operational definition of the counterfactual query this page's models are supposed to answer (condition the trace → intervene → re-execute), and hence the requirement that the causal model be a *sampler with a trace* rather than a distribution.
- **[[wiki/concepts/counterfactual-probing.md]]** — the cheapest source of interventional structure in the wiki, and the one that does not need an agent: clamp a variable in a trained generative model, marginalise over its imagined outcomes, and cluster the co-response — with the caveat this page's criterion demands, that the counterfactual is never validated against the world.
- **[[wiki/entities/spelkenet.md]]** — the worked case, and evidence that the criterion pays in a downstream task rather than only in principle: swapping appearance-defined masks for intervention-defined ones raises edit adherence by 0.08–0.14 across four unrelated editing pipelines, so the *ontology* was the limiting factor, not the generator.
- **[[wiki/concepts/program-induction.md]]** — why that family chooses the program form: parameterising a concept by its production process makes appearance-only rules inexpressible, which is this page's fidelity criterion bought with causal data.
- **[[wiki/entities/ltc.md]]** — an architecture with the right form and no interventional evidence: Eq. 1 is a diagonal nonlinear relative of the bilinear Dynamic Causal Model (`dx/dt = (A + I(t)B)x + C·I(t)`) that neuroimaging fits to infer effective connectivity, so its state matrix is input-modulated in exactly the way causal inference there assumes — and the paper runs no intervention, leaving the resemblance as motivation for future work rather than as a causal claim.
- **[[wiki/entities/cfc.md]]** — where the Dynamic Causal Model correspondence is admitted to be a property of the *differential operator* rather than of the architecture family: the same group states that "inferring causality from ODE-based networks might be more straightforward than a closed-form solution", so the resemblance is an argument for keeping the solver, and a sigmoid-gated interpolation between flow endpoints inherits neither the operator nor the invertibility that lets an ODE be run backwards.
- **[[wiki/entities/autotom.md]]** — model building where the object built is a causal graph over another agent's mental variables and the build step is driven by the *uncertainty of the question* rather than by fit to data: variables are added only while they sharpen the queried posterior, so the model is grown to answerability and then stopped.
- **[[wiki/concepts/analogical-mapping.md]]** — names the transport that moves a causal model between situations, and the constraint that keeps it honest: copy-with-substitution generates a target proposition for *every* unmapped source proposition unless the source's cause–effect structure gates it, and inference strength then dissociates from analog similarity — an effect surviving a preventive cause in the source raises its probability in a target that lacks the preventer (Lee & Holyoak 2008; Holyoak 2012).
- **[[wiki/concepts/certification-instruments.md]]** — this page's richness protocol is instrument `I3` there — one representation answering classify / generate / parse / create-new-concepts / explain — filed with its defeater (`C4`: multi-task training on the query set games it, and nothing certifies the abilities come from one model).
- **[[wiki/concepts/effective-connectivity.md]]** — what the neuroimaging literature does with the bilinear equation cited above: inverts it (and its neural-mass successors) against fMRI to recover directed, signed couplings, selects between candidate graphs by model evidence, and then uses the fitted model to search for a stimulation that moves the system between states — an interventional use of a fitted causal model, without an interventional identification.
- **[[wiki/concepts/emergent-modularity.md]]** — the comparative negative this page has to absorb: chimpanzees choose tools by superficial contact rather than force transfer across pulling, pushing and poking tasks, no better than monkeys, so the great-ape advantage in wild tool use is dexterity plus social learning and **not** a causal-model advantage — behavioural tool competence is not evidence that an agent holds a causal model.
- **[[wiki/concepts/relational-reinterpretation.md]]** — splits a construct this page treats as one thing: causes that are *temporarily hidden* are learnable across many taxa, causes that are *in principle unobservable* (gravity, support, mental states) are claimed human-only — and the trap-tube series is the measurement, where the one successful capuchin kept avoiding the trap after it was rotated into causal irrelevance.
- **[[wiki/concepts/environment-invariance.md]]** — the rival criterion for what makes a model causal: stability of the conditional across interventions rather than resemblance of its steps to the generative process, which is cheaper (no stroke-order data, only an environment partition) and strictly weaker (no parse, no generation, no new concepts).
- **[[wiki/entities/dqn.md]]** — the primary source for this page's sample-efficiency row, and its strongest case that scale is not the missing ingredient: 460× the human's exposure, one network per game, and the games left unsolved are the ones needing a causal model rather than the ones needing more frames.
- **[[wiki/entities/sme.md]]** — the wiki's one worked case of a causal model *built* rather than augmented by analogy: PHINEAS had no theory of heat flow, so the transferred qualitative process model is entirely candidate inferences, with the unmatched conducting medium retained as a skolem entity for later resolution.
- **[[wiki/concepts/independent-causal-mechanisms.md]]** — the third rival criterion, and the one that prices this page's ladder: not resemblance and not invariance but *autonomy* of the factors, with the noise-fixing requirement that makes a structural causal model — rather than a causal graph — the minimum object a counterfactual can be asked of.
- **[[wiki/concepts/abstraction-graph.md]]** — **(brainstorm)** this page's richness protocol as the behavioural face of understanding defined on a knowledge graph: one axiom set answering classify, generate and explain is one small, general set of schemas with high coverage of the domain, and a shortcut rule is a lit fact with no derivation behind it.
- **[[wiki/concepts/causal-abstraction.md]]** — relates two structural causal models of one system at different granularities: a coarse model is valid when every allowed intervention commutes with the state map, and approximately valid to within a stated distance, which is the condition under which this page's interventional queries can be asked at the coarse level.
