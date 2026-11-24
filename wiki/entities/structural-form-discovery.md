# Structural Form Discovery — Kemp & Tenenbaum 2008

**A hierarchical Bayesian model that infers two things from data about a fixed set of entities: the *form* `F` of the structure organising them (partition, chain, order, ring, hierarchy, tree, grid, cylinder) and the *instance* `S` of that form, a graph whose nodes are clusters of entities. Each form is written as a node-replacement graph grammar. The model scores `P(S, F | D) ∝ P(D | S) P(S | F) P(F)` and runs one greedy search per form. It is the wiki's first model in which the topology *family* of the latent graph is itself the latent variable, chosen by data from a space of grammars.**

> **Provenance.** Kemp, C. & Tenenbaum, J. B. (2008), *The discovery of structural form*, PNAS 105(31):10687–10692 (`raw/kemp-2008-discovery-of-structural-form.md`). Web clip of the main text. **Partly lossy.** Eq. 1 is an image. It is reconstructed above from Fig. 1B's caption ("maximize `P(S, F | D) ∝ …`") and the prose that defines each factor. Figs. 1–5 are images, and only their captions survive. The SI (Supporting Information) Appendix is **not** in the clip. It holds the compatibility definition, the covariance construction behind `P(D | S)`, the search details, the synthetic-data recoveries, the developmental simulations and the metagrammar. The reference list is empty, so every psychology claim below is the authors' and second-hand.

**Why the wiki holds it.** [[wiki/concepts/latent-graph-discovery.md]] treats the topology as a component of the latent graph, and its taxonomy has no bit for the topology's *kind*. [[wiki/concepts/abstraction-graph.md]] lists this paper as a precedent for "understanding = a small deep `R` deriving `D`". The model makes "which kind of graph" a scored latent variable one level above "which graph". That is the meta-graph / instance-graph split with a third tier on top, run on real data. It is a reference for how form choice was approximated, not a component.

---

## Architecture

| Level | Object | Definition in the source |
|---|---|---|
| **Form `F`** | A graph grammar | A node-replacement grammar with one context-free production. The production replaces a parent node with two children and says how the children connect to each other and to the parent's neighbours. Seed: one node (the ring's seed has a self-link). Six forms come from one production each: partition, chain, order, ring, hierarchy, tree. Grids and cylinders come from "combining these basic forms or by using more complex productions" |
| **Prior `P(F)`** | Uniform | Over the forms considered |
| **Structure `S`** | A cluster graph | An instance of a form. Its nodes are *clusters* of entities. In a hierarchy, entities may sit at internal nodes. In a tree, they sit only at leaves |
| **Prior `P(S \| F)`** | `∝ θ^k` if `S` is compatible with `F`, else 0 | `k` = number of clusters, and `θ` sets the per-cluster penalty, fixed across all experiments. The normaliser depends on how many structures are compatible with `F` |
| **Likelihood `P(D \| S)`, features** | Smoothness over the graph | Features are treated as continuous and generated independently from a multivariate Gaussian with one dimension per node of `S`. The covariance makes nearby nodes take similar values (construction in the SI, not clipped) |
| **Likelihood `P(D \| S)`, similarity** | Covariance only | `P(D \| S)` depends on `D` only through the number of features and their covariance. So a similarity matrix, read as a covariance, can be fitted with no feature observed |
| **Likelihood `P(D \| S)`, relations** | Edges where counts are large | `D(i, j)` = how often the relation was observed from `i` to `j`. `P(D \| S)` is high when the large entries fall on edges of `S`. A binary-relation variant exists. The form set is doubled twice, once for self-links (the relation holds within a cluster) and once for undirected edges |
| **Search** | Greedy, one run per form | Start with every entity in one cluster. At each step, split a cluster with the form's production, then improve the score with moves that shift one entity between clusters or swap two clusters. Stop when the score stops improving. Return the best `(F, S)` across the forms |

**The Occam term is in the normaliser, not in a length.** Every chain `S_c` is also a grid. But more grids than chains are compatible with a given number of entities, so `P(S_c | F = chain) > P(S_c | F = grid)`, and hence `P(S_c, chain | D) > P(S_c, grid | D)` for *any* `D`. A grid wins only when the best grid is substantially better than the best chain. A form pays for the size of its family, not for the length of the instance. Because every hypothesis is a graph of a named form, whatever wins is a navigable structure by construction. That is `G26`'s eighth candidate; it is still a log-posterior, so it stays inside description length.

**Joint, not marginal.** The authors note they could maximise `P(F | D)`. They maximise `P(S, F | D)` instead, because they also want the best structure. So the selected form is the form of the single best structure, not the form with the most posterior mass.

---

## Key results

| Data | Kind | Entities | Form chosen | What the structure recovers |
|---|---|---|---|---|
| Synthetic (SI) | features | five generating graphs | the true form, every case | — (SI, not clipped) |
| Animal species × biological and ecological properties | features | 33 species × 106 features | **tree** | Subtrees at several resolutions: mammals, primates, rodents, birds, insects, flying insects |
| United States Supreme Court votes | features | 13 judges × 1,596 cases | **chain** | Liberal (Marshall, Brennan) to conservative (Thomas, Scalia). Consistent with the unidimensional account of political belief, against higher-dimensional and clustered accounts |
| Similarity of pure-wavelength hues | similarity | 14 hues | **ring** | Newton's colour circle |
| Faces as pixel vectors, varying in masculinity and race | similarity | — | **grid** | The two dimensions |
| Distances between world cities | similarity | 35 cities | **cylinder** | Chain ≈ latitude, ring ≈ longitude |
| Interactions in a troop of sooty mangabeys | relation | — | **order** | The dominance hierarchy primatologists inferred. The sorted matrix is mostly above the diagonal |
| Interactions in George W. Bush's first-term administration | relation | 13 members | **undirected hierarchy** | Close to an organisational chart built from immediate superiors |
| Friendships among prison inmates | relation | — | **partition** (cliques) | The sorted matrix is mostly on the diagonal |
| Armshell trade among New Guinea communities | relation | 20 communities | **ring** | The Kula ring (Malinowski). Positions roughly match geography |

**A developmental shift falls out of the data count (Fig. 5).** On the animal data, with the entity set fixed:

| Features observed per species | Form chosen |
|---|---|
| 5 | partition |
| 5 → 20 | qualitative shift from partition to tree |
| > 20 | a tree that keeps growing. Canines split from the other land carnivores. Songbirds, flying birds and walking birds separate, as do flying and walking insects |

The authors line this up with two developmental claims, both second-hand here. Children first map one label to one non-overlapping cluster and recognise label hierarchies later. Their comparative inferences respect transitivity only by about age 7. The model moves from a simpler form to a more complex one as data accumulate, with no change of mechanism.

**The authors' position on where structure comes from.** Nativism holds that domain-specific constraints exist and are innate (Chomsky is quoted). Empiricism uses one generic representation class for every task, so it needs unrealistic amounts of data. The third view offered here: domain-specific structural constraints are *acquired* by domain-general probabilistic inference over a space of forms. "Structural forms for some cognitive domains may be known innately, but many appear to be genuine discoveries."

---

## Limitations

| Limitation | Where it shows | Consequence for the wiki |
|---|---|---|
| **The form space is enumerated by hand** | The eight forms of Fig. 2, doubled twice for relational data. A metagrammar that generates all of Fig. 2A is in the SI, not run. A "Universal Structure Grammar" is named as the goal | Forms are selected, not constructed. The top tier is a menu |
| **One form per dataset** | The search returns one `(F, S)` | A node set that carries two structures at once (a transition graph plus a taxonomy over the same objects, [[wiki/concepts/cognitive-map.md]]) is forced into one form or averaged |
| **The entities are given** | `D` is indexed by a fixed entity set. Only the clusters are discovered | The node-set bit is half-solved: clusters are carved over given atoms (`G27`, [[wiki/gaps/g027.md]]) |
| **Static, passive data** | Feature matrices, similarity matrices, relation counts. No sequence, no action, no query | No navigation, no observation aliasing, no edge driver. Discovery is fully separated from use |
| **Pairwise relations only** | Relational `D` is a square matrix | A relation among three or more entities is not representable (`G105`) |
| **Greedy search, fixed `θ`** | Split, then local moves. `θ` fixed for every experiment | No guarantee that the best structure per form is found. Any form-selection error inherits that search error |
| **No computational cost reported** | — | A design cannot be priced from the source |

---

## Comparison to related models

| Model | What is latent | Where the structure prior lives | Search | Data |
|---|---|---|---|---|
| **Structural form discovery** (this page) | Form `F` *and* cluster graph `S` | A grammar per form; Occam by the normaliser over compatible structures | Greedy split + local moves, per form | Features, similarity, pairwise relations |
| [[wiki/entities/bayesian-program-learning.md]] | A program per concept over a shared library | The library and its relations, authored | Inference over programs from one example | Images of characters |
| [[wiki/entities/dreamcoder.md]] | Programs and the library itself | A library grown by compression over refactorings | Enumeration ranked by a recognition network | Program-synthesis tasks |
| [[wiki/entities/tolman-eichenbaum-machine.md]] | Position in a structure shared across environments, bound to content | Weights trained across many worlds | Gradient descent on next-observation prediction | Action–observation sequences |
| [[wiki/entities/cscg.md]] | A de-aliased state graph | A frozen clone pool per observation | Expectation-maximisation | Action–observation sequences |
| [[wiki/entities/coin-model.md]] | Which discrete context is live | A sticky hierarchical Dirichlet process | Particle filtering | Sensorimotor errors |
| [[wiki/entities/stochastic-theory-search.md]] | A set of Horn-clause laws and the extensions of its core predicates | A grammar of laws with authored templates; sparsity on the core facts | Annealed Metropolis–Hastings over grammar edits, Gibbs over extensions | Relational facts over a fixed object set |
| [[wiki/entities/bayesian-hypergraph-reconstruction.md]] | Which groups underlie an observed pairwise graph | A parsimony prior over clique covers | Metropolis–Hastings on hyperedges | One pairwise graph |

The row that separates this page: every other model fixes its structure family in the architecture (a library, a clone pool, a context set, a hypergraph). Here the family is a variable with a posterior.

---

## Design reading (brainstorm)

- **Form is the family value of the edge-existence bit, made latent.** In the taxonomy of [[wiki/concepts/latent-graph-discovery.md]], a cell is *family* when its value is a function of the input under a map fixed before the instance arrives. A form is exactly such a map, from entities to allowed edge sets. This model infers that map from the data instead of receiving it. So the bit-vector needs a fourth provenance between *family* and *latent*: a family whose identity is latent and is chosen from a known menu. The taxonomy's "Topology" row in the formalisation table has no bit. This is the first source that would give it one.
- **Three tiers, run.** `F → S → D` is the core framing's meta-graph / instance-graph split with one tier above the meta-graph. `G9` asks for the generator of `p(T)` to be discovered. Here the top tier is *selected* by Bayesian inference from hand-written grammars, which is one step short of discovered and one step past the meta-grammar of [[wiki/entities/mlc.md]], which is sampled, never inferred.
- **The graph sits in the covariance's inverse, not in the covariance.** `P(D | S)` sees the data only through their covariance, and the structure that explains the covariance is sparse. That is the generative-model exit from the estimator ladder of [[wiki/concepts/latent-graph-discovery.md]]: a similarity matrix is a path-summing operator, and thresholding it recovers the transitive closure. Fitting a sparse graph whose *generated* covariance matches the similarity recovers the edges. The SI's construction is not clipped, so the exact form (a graph-Laplacian precision) is not verified here.
- **Form choice is framing by selection.** `G73` ([[wiki/gaps/g073.md]]) separates constructing a representation from the weaker demand of *selecting* among frames already held. This model meets the weaker demand for the structural frame of an entity set: tree, space, ring, clusters or order, chosen per dataset. The construction half is the metagrammar, which is not run.
- **A criterion for how tightly to specify a family (`T350`).** `T350`'s Position B lacks a rule for how tight the family should be. Its looser-family group learned worse than naive controls. The normaliser here is such a rule: a looser form, with more compatible structures, is charged for its size and wins only by a margin. The data here are not motor data, so this is a candidate, not evidence.
- **More data, richer form: a staircase, not a click.** The partition → tree shift is a model-selection crossover between two forms whose scores move at different rates with feature count. It needs no compression event and no change of learner. That makes it a concrete case for the model-class account of "it all clicks" on [[wiki/concepts/abstraction-graph.md]], against the compression event.

---

## Connections

- **[[wiki/concepts/latent-graph-discovery.md]]** — makes the topology's *kind* a latent variable above edge existence: a form is a map from entities to allowed edge sets, the family value of the edge-existence bit, here inferred rather than given; its product forms (grid, cylinder) recover two axes from jointly observed data, not from marginals learned apart (Park et al. 2021).
- **[[wiki/concepts/abstraction-graph.md]]** — the precedent for scoring an axiom set: a form is a one-production `R` whose coverage is `P(D | S)` and whose size is priced by the normaliser over compatible structures; it selects `R` from a menu, so it scores framing but does not construct it.
- **[[wiki/concepts/simplicity-principle.md]]** — Bayesian Occam without a code length: a chain beats the grid that contains it because the grid form has more compatible structures, so the simplicity preference acts on the form's family size rather than on the instance's description.
- **[[wiki/concepts/inductive-bias.md]]** — each form is a hypothesis space `H` and the grammar set is the hyper-bias Baxter takes as given; the choice of `H` is made from one dataset's features rather than from an environment of `n` tasks.
- **[[wiki/concepts/structural-learning.md]]** — the same word for a different object: there the structure is a continuous control subspace supplied by the experimenter, here a discrete cluster graph whose form is selected from data — the discovery step that page's open problems say is missing, in a non-motor domain.
- **[[wiki/concepts/cognitive-map.md]]** — selects the map's topology where GCQ installs one (a torus, on datasets chosen to be products of cycles): ring, grid and cylinder are scored against tree, order and clusters. It returns one form per entity set, so the page's open problem of several maps over one item set (Zheng et al. 2024) is outside it.
- **[[wiki/entities/bayesian-program-learning.md]]** — the other Tenenbaum-group hierarchical Bayesian model in the wiki: there the structure family (a library of parts and relations) is authored and the program is inferred, here the family itself has a posterior.
- **[[wiki/entities/dreamcoder.md]]** — the library-growing alternative to a fixed menu of forms: compression over refactorings constructs new primitives, which is the construction step this model leaves to an unrun metagrammar.
- **[[wiki/entities/coin-model.md]]** — fixes its structure family to discrete exchangeable contexts; the partition form here is that family as one option among eight, chosen only when no ordered or nested form scores better.
- **[[wiki/entities/bayesian-hypergraph-reconstruction.md]]** — the same parsimony-prior search pattern one level up: cliques sampled under a size penalty over an observed graph, against cluster graphs searched under `θ^k` over observed features.
- **[[wiki/entities/latent-cause-model.md]]** — cites this model for why structure priors are needed, against connectionist models that encode every structure in their weights; its Chinese Restaurant Process is the partition form taken as given, with the number of clusters inferred and no other form considered.
- **[[wiki/entities/stochastic-theory-search.md]]** — the construction step this model leaves to an unrun metagrammar, taken one level up: a multi-law theory is built by stochastic edits under a grammar of laws rather than chosen from a menu of forms. Its law templates play the role of the forms here, a prior over the shape of a rule instead of the shape of a graph.
