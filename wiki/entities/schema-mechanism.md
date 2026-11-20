# Schema Mechanism — Drescher 1987

**A constructivist learner whose unit of knowledge is a three-part schema `(context, action, result)` asserting that taking the action when the context holds makes the result *more likely* than not taking it. A per-schema reliability statistic decides which schemas may enter a plan. Three construction operators grow the store from bare per-action schemas: *marginal attribution* (spin off a copy with one item added to the result or the context, chosen by per-item contingency statistics), *composite actions* (a newly achievable result becomes the goal state of a new action), and *synthetic items* (a new state variable that reifies whatever hidden condition makes an unreliable but locally consistent schema succeed).**

> **Provenance.** Drescher, G. L. (1987), *A Mechanism for Early Piagetian Learning*, AAAI-87 (Proceedings of the Sixth National Conference on Artificial Intelligence), Cognitive Modeling track, pp. 290–294 (`raw/drescher-1987-mechanism-early-piagetian-learning.md`). Summarises Drescher's 1985 MIT MSc thesis and MIT AI Memo 890 (1986); the book-length treatment (1991) cited on [[wiki/concepts/abstraction-graph.md]]'s Precedents table is not in `raw/`. `pymupdf4llm` conversion, **lossy**: the first column of p. 290 is missing (abstract, introduction, the definition of items and of schema components), so the text starts mid-definition. Section headers are OCR-garbled. The third state-maintenance clue for synthetic items is displaced into the scenario section. The section introducing marginal attribution is split across columns. Everything below is reconstructed from the surviving prose. **Implementation status:** the program MARCSYST (Marginal Attribution and Representation Construction System) implements spinoff schemas only. **Composite actions and synthetic items are designed, not run.**

**Why the wiki holds it.** [[wiki/concepts/abstraction-graph.md]] listed it as the precedent for row 5's precondition check and a reliability per schema. It is also the earliest design in the wiki that **mints a new state variable from the agent's own failure statistics** (`G69`) and that **proposes subgoals from newly reliable results** (`G33`). It is a reference for how a row was approximated, not a component.

---

## Architecture

| Component | Definition | Note |
|---|---|---|
| **Item** | A binary state element, On or Off. *Primitive* items are wired to sensors; *synthetic* items are built (below) | The central system sees peripheral outputs only as uninterpreted tokens ("gensyms") |
| **Schema** | `(context, action, result)`; context and result are possibly empty sets of items or negated items | Asserts `P(result \| context, action) > P(result \| context, ¬action)`. **Not a rule to act**: it says what would happen, not what to do |
| **Context** | Items that must hold for the assertion | **Not a precondition for taking the action**: one action is taken in many contexts with different expected results |
| **Reliable schema** | One whose action makes the result *likely*, not just more likely; reliability is tracked empirically per schema | Only reliable schemas enter plans. Unreliable ones are stepping stones |
| **Extended result** | One slot per item in the database (primitive and synthetic): does this item turn On (Off) more often right after the schema activates than when it does not? | A significant difference spawns a spinoff with the item (or its negation) added to the result |
| **Extended context** | One slot per item: is the schema significantly more reliable when this item is On (Off)? | A significant difference spawns a spinoff with the item (or its negation) added to the context |
| **Spinoff schema** | A copy with one item added | **The parent is never changed** |
| **Initial store** | One bare schema per primitive action, empty context and result | "Assert nothing"; points of departure |
| **Activation** | Schemas whose context holds compete to have their action taken, partly by leading to a goal; a schema can suppress its action when it predicts an undesirable result | Criteria for activation and valuation are omitted from this paper |
| **Implicit chain** | The result of each schema includes the context of the next | Found by a parallel architecture, not by sequential search |
| **Goals** | Built-in (eating), curiosity-based (heuristic usefulness and interestingness of the mechanism's own constructs), and instrumental (states valued for facilitating other valued states) | — |
| **Composite action** | An action whose **goal state** is a set of items; when initiated it coordinates successive activation of schemas that chain to the goal from the current state | Those schemas need not compete for activation individually |
| **Synthetic item** | A new item created for an unreliable but **locally consistent** host schema; it designates "whatever unknown condition in the world governs the schema's success or failure" | While On, the host schema is regarded as reliable |

**Why three parts, not two.** For execution alone, context and action could collapse into the left-hand side of a production rule. Marginal attribution cannot run on a two-part rule, because it treats the three parts differently: the result is found by comparing action against no action, and the context by comparing reliability with and without an item.

---

## The three construction operators

### Marginal attribution — find the result first, then the context

| Step | Statistic | Output |
|---|---|---|
| 1. Result discovery | Per item: `P(item turns On \| schema just activated)` vs `P(item turns On \| not activated)` | Spinoff with the item in its result. The result may be *arbitrarily unlikely*; it need only be significantly more likely than without the action |
| 2. Context discovery | Per item, on the spinoff: reliability when the item is On (Off) vs overall | Spinoff with the item in its context |
| 3. Alternate | Steps 1 and 2 repeat on each new spinoff | A reliable schema is typically reached through a series of intermediate unreliable ones |

**Worked case (glance-left).** Glancing left reliably turns On the visual-field-centre item, provided an object was just left of centre. Until that condition is found the result follows the action only rarely. The same action has other results in other contexts; the same result is often caused by other glance actions, hand actions or external events; and many coincidental transitions accompany the action. The result is still more likely with glance-left than without it, provided images spend more time roughly stationary in the visual field than moving. So the bare glance-left schema finds visual-field-centre as a tentative result. Its spinoff's extended context finds left-of-centre as the reliability condition, and a second spinoff is reliable.

**Why not search for reliable (context, result) pairs directly.** Reliable schemas usually need conjunctive contexts and multi-item results (to chain into multi-item contexts). With `m` actions and `n` items each either On, Off or absent in context and result, there are `m · 3^{2n}` expressible schemas. Capping context and result at five items each still leaves about `m(2n)^{10}`. With thousands or millions of items and actions, exhaustive search is out.

**Why not partition the items a priori.** Hand actions have proprioceptive, tactile and visual results, so neither inter- nor intra-modal pairs can be excluded. Constructed items and actions are not known in advance, so relevance among them cannot be constrained in advance either. Drescher's answer: exhaustive cross-connectivity between every schema and every item. Its cost, `O(schemas × items)` statistics, is "a bargain compared to the size of the space being searched".

Extensions in the 1985 thesis and 1986 memo (not in this paper) add sensitivity to certain kinds of context conditions, reduce the proliferation of effectively redundant spinoffs, and suppress otherwise-reliable schemas when an overriding exceptional condition holds.

### Composite actions — a reliable result becomes something to do

| Property | Statement |
|---|---|
| Trigger | Any conjunction of items that appears **for the first time in a reliable schema's result** is a candidate goal state for a new composite action |
| Bootstrapping | Each new composite action gets a bare schema (empty context and result), exactly as each primitive action does, so marginal attribution then finds *its* results |
| Abstraction | `lightswitch-on` is represented as an action, not as the motor sequence that produced it. Effects discovered for it generalise automatically to every other motor implementation of the same goal state |
| **Credit by goal state, not by execution** | The composite action counts as *taken whenever its goal state is satisfied, even by external events*. So the mechanism learns the effects of external events, not only of its own acts |

### Synthetic items — reify a hidden condition

**Trigger.** An unreliable host schema that is **locally consistent**: if it succeeds, it is likely to succeed again if activated in the next little while. Local consistency implies the governing condition changes state slowly.

**Worked case.** The hand moves away from an object in front of the body, with the eye turned elsewhere. The object has no manifestation in any primitive item, so the mechanism cannot represent that it is still there. A schema "reach directly in front → touch something" is unreliable (it works only when an object is there) but locally consistent (objects stay put). A synthetic item is built for it and designates *a palpable object directly in front of the body*.

**State maintenance — three clues, which bootstrap one another:**

| Clue | Rule |
|---|---|
| Host-schema outcome | Success → On; failure → Off. The item reverts to Off after the empirically established expected duration of the host schema's local consistency |
| Correlated items | The host schema's extended context looks for items whose On or Off state implies the synthetic item's state; a strong correlate thereafter sets it |
| Predicted by a reliable schema | If the item (or its negation) is in the result of a reliable schema, the item is turned On (Off) when that schema completes |

"The crucial step is the first one": minting an item for an unknown condition is what lets the mechanism start learning about it. The more clues accumulate, the more often the item is set correctly, and the more chances there are to find further correlates.

---

## The hypothetical developmental scenario

Detailed in the 1985 and 1986 reports; summarised here. **Not run** beyond its first stage.

| Stage | What gets built | Piagetian reading |
|---|---|---|
| Spatial substrate | Three schema networks: visual-field adjacency (item → adjacent item under an incremental glance), visual-proprioceptive positions under glance actions, haptic-proprioceptive positions under hand actions | — |
| Early intermodal coordination | Hand–body contact from proprioceptive starts; visual effects of moving a seen hand; tactile contact when the hand is seen just left of an object and moves left | Earliest visual–tactile coordination |
| Foveation and positional actions | Visual-field chains foveate a peripheral object; proprioceptive chains reach any glance or hand position. Each proprioceptive item is then an achievable result, hence the goal of a *positional* composite action | — |
| Hand into view; reach to seen object | Positional hand actions chain to "see the hand"; schemas near a seen object chain to touching it; reverse chains shift gaze to what the hand touches | Extended visual–tactile coordination |
| Objects at positions | Synthetic items for palpable objects and visible objects at each body-relative position | Object permanence, modality-specific |
| Cross-modal object | Each visual-object item's maintenance comes to read the palpable-object item at the same position, and vice versa | Unified object |
| Hidden objects | Synthetic items whose host schema recovers the object by displacing an obstacle | Search for hidden objects |

**The developmental claim.** The central system is a *tabula rasa*. Drescher does not deny extensive innate domain-specific competence in **peripheral** modules; he claims that competence is not available to the central system, which must reconstruct it in its own representation as the first step to surpassing it. The paper places the mechanism, like a four-month-old in Piaget's account, as oblivious to reaching for an unperceived object. That timing is set by Piaget's search measures. [[wiki/concepts/core-knowledge.md]] carries the looking-time evidence for persistence and continuity by ~2 months. The two positions differ on whether permanence is learned centrally or installed, which is `T12`.

---

## Key results

| Result | Value |
|---|---|
| Run length | ~20,000 simulated seconds per typical run |
| What emerges | Schemas forming much of the visual-field network, both proprioceptive networks, and many hand–eye and hand–body coordination schemas; "quite preliminary, on the right track" |
| Scaling | After several hundred schemas the Lisp Machine version slows to several real-time seconds per simulated second; a move to a massively parallel machine is planned |
| Not tested | Composite actions, synthetic items, the object-concept stages, any quantitative comparison |

---

## Limitations

- **The two operators that matter most were not run.** Every claim about new actions and new state variables is a design claim.
- **No statistics are given.** "Significantly more likely" and "locally consistent" have no stated test, threshold or window in this paper.
- **Marginal attribution adds one item at a time** **(brainstorm)**. A context item is found only if it raises reliability *on its own*. A condition that matters only jointly with a second item (an exclusive-or of two items) raises neither marginal and is never added. The 1985–86 extensions for "certain kinds of context conditions" may address this; this paper does not say. This is the pairwise-estimation limit of `G105` in a 1987 design.
- **Memory is `schemas × items`**, and the run slowed at several hundred schemas.
- **Binary items, discrete time, one body, one microworld.** A 2-D world with 25 visual regions, 25 glance orientations, 25 hand positions and ten primitive actions.
- **Activation, valuation and the curiosity goals are not specified here.**
- **The trigger for a synthetic item assumes the hidden condition is slow.** A fast-changing hidden cause produces no local consistency and no item.

---

## Comparison

| Model | Unit | How a new structure is admitted | New state variable? | Credit for an abstract action |
|---|---|---|---|---|
| **Schema mechanism** (this page) | `(context, action, result)` + reliability | Contingency statistics per item, one item per spinoff; parent kept | Yes, by local consistency of an unreliable schema (designed) | Whenever the goal state holds, by any cause |
| Production rule | `(condition ∧ action) → effect` | — | No | — |
| [[wiki/concepts/explanation-based-generalization.md]] | Rule from one proof | Proof from a domain theory; no statistics | No | — |
| [[wiki/concepts/temporal-abstraction-options.md]] | `⟨I, π_o, β⟩` | Discovery families in that page's table | No | Only when executed |
| [[wiki/concepts/predictive-state-representations.md]] | Core-test predictions `p(Q \| h)` | Rank of the system-dynamics matrix | The state *is* test predictions | — |
| [[wiki/entities/hidden-state-inference-remapping.md]] | Latent context under a Chinese Restaurant Process prior | Posterior over a new vs existing cause | Yes, when observations are unexplained (Bayesian) | — |
| [[wiki/entities/cscg.md]] | Clones of an observation in a hidden Markov model | Expectation-maximisation over a fixed clone pool | Pre-allocated, not minted | — |

---

## Design reading

All **(brainstorm)**.

| Wiki row / gap | What the schema mechanism supplies | What it lacks |
|---|---|---|
| Abstraction graph, Node: "a head with an optional precondition" | A built three-part node in which the precondition qualifies the *result's likelihood*, not the action's admissibility | Free variables: every item is ground, so a schema is a fact-level node and nothing ranges over individuals |
| Row 5, precondition check at the cue's grain | Context matched against current item states | Pattern completion from partial content; the check is exact set membership |
| Depth, "moves on error" | Reliability per schema, gating which schemas may plan. A running success rate moved by every activation is error-driven in the delta-rule sense: an outcome the rate already predicts barely moves it | The update rule is not given in this paper |
| Context is cue; refutation never deletes | The spinoff leaves the parent intact, so a context that fails creates a narrower schema beside the old one rather than editing it | No fast/slow store split: one store at one rate |
| `G69`, variables on demand | A state variable minted by the agent's own statistics, outside any declared set and outside a Bayesian formalism; its value cached and maintained by three clues | Not implemented; mints a *condition*, not an individual, so two objects at one position are one item |
| `G33`, subgoal decomposition | A subgoal proposal rule: a conjunction is a candidate goal the moment it first appears in a reliable schema's result. It needs no reward, no bottleneck statistic and no corpus | Not implemented; it proposes every newly achievable state, with nothing to select among them |
| [[wiki/concepts/predictive-state-representations.md]] | A synthetic item is a one-test predictive state, binarised: its value is the predicted success of one action–result test, set by that test's outcome and decaying over its consistency window. The design predates Littman, Sutton & Singh 2001 by 14 years | Linear dimension and core-test choice: one item per host schema, with no basis and no rank |
| `G2`, de-aliasing | Two histories with identical primitive items differ once a synthetic item for the hidden object is On | Only for conditions slow enough to be locally consistent |

---

## Connections

- **[[wiki/concepts/abstraction-graph.md]]** — the precedent that page named for row 5: a three-part schema whose context is checked against current state, with a reliability per schema gating use. It is also a built instance of that page's "refutation never deletes", since a failing context spawns a narrower copy and leaves the parent intact. Its nodes are ground, so it reaches none of that page's free-variable rows.
- **[[wiki/concepts/predictive-state-representations.md]]** — a synthetic item is a binarised one-test predictive state: a hidden condition defined only by the predicted success of one action–result test. The schema mechanism builds one such coordinate per locally consistent schema, where a PSR fits a basis of core tests by rank.
- **[[wiki/concepts/temporal-abstraction-options.md]]** — a composite action is a goal-state option whose policy is a chain of reliable schemas, and its trigger (a newly achievable result) is a discovery family that table lacks. Crediting it whenever its goal state holds, by any cause, is a rule the options framework does not have.
- **[[wiki/concepts/core-knowledge.md]]** — the opposite developmental claim on the same object concept: a tabula-rasa central system rebuilding object permanence from sensorimotor schemas, with innate competence granted to peripheral modules but denied to the central system. This is a B-side precedent in `T12`.
- **[[wiki/concepts/explanation-based-generalization.md]]** — the two 1980s routes to a new rule, opposite on evidence. EBG lights a rule from one example and a proof, and needs a domain theory. Marginal attribution lights a schema from contingency statistics over many activations, and needs none.
- **[[wiki/entities/hidden-state-inference-remapping.md]]** — two triggers for minting a hidden state. There a new latent cause is posited when the observations are better explained by one, under a Chinese Restaurant Process prior. Here a synthetic item is minted when an unreliable schema is locally consistent, with no prior and no likelihood.
- **[[wiki/concepts/latent-graph-discovery.md]]** — an early end-to-end attempt at that page's problem from an agent's own actions: action-labelled edges (schemas) found by contingency, and hidden nodes (synthetic items) added when observed nodes cannot explain an edge's reliability.
- **[[wiki/entities/stochastic-theory-search.md]]** — the opposite trigger for a new concept: a synthetic item is minted when a schema's own failure statistics call for a hidden condition, while a blank predicate there is minted inside a randomly proposed law and kept only if the theory's score rises. There the concept is defined by the law that uses it; here the item is defined by the schema that needs it.

---

**Sources:** Drescher 1987 (`raw/drescher-1987-mechanism-early-piagetian-learning.md`).
