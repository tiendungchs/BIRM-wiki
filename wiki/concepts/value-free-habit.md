# Value-Free Habit (the Law of Exercise)

**A habit is a stimulus–response (S–R) strength that grows with how often an action was *taken* in a state, with no reward term anywhere in its update: `H(s,·) ← H(s,·) + α_H(a_t − H(s,·))`. It is a running average of the executed policy. Value enters only upstream, through whichever controller chose the actions that got repeated.**

> **Provenance.** Miller, Shenhav & Ludvig 2019, *Habits without values*, Psychol Rev 126(2):292–311 (`raw/miller-2019-habits-without-values.md`). A theory paper with simulations. Every behavioural and neural datum in it is cited second-hand. The rat bandit data are "in prep". Nothing is fitted quantitatively; all agreement is qualitative.

Why this earns a page: the wiki's working definition of habit is **model-free reinforcement learning (RL)** — a cached value that wins an arbitration ([[wiki/concepts/amortized-inference.md]], [[wiki/entities/basal-ganglia.md]]). Robinson & Berridge ([[wiki/concepts/incentive-salience.md]], `G121`) criticise that definition as *negative*: it says only what a habit lacks. This page records the positive definition, from a habit-theory source in its own words: a habit is a stored action frequency, and it is not a value (`T405`).

---

## The model

Three modules. Single-state form is below; Appendix A of the source gives the multi-state form.

| Module | State | Update | Reads outcome? |
|---|---|---|---|
| **Habitual controller** | `H(s,a)`, starts at 0 | `H(s_t,·) ← H(s_t,·) + α_H(𝐚_t − H(s_t,·))`, where `𝐚_t` is one-hot on the action taken | **No** |
| **Goal-directed controller** (model-based) | `R(s,a,m)` = expected magnitude of reinforcer *type* `m`; `T(s,a,s′)` | `R ← R + α_R(r_t(m) − R)`; `T ← T + α_T(𝐬_{t+1} − T)`; `Q(s,a) = Σ_m U(m)R(s,a,m) + γ Σ_{s′} T(s,a,s′) max_{a′} Q(s′,a′)` | Yes. It keeps reinforcers separate by type, with **no common currency**. Devaluation is a direct edit to `U(m)` |
| **Arbiter** | `w ∈ (0,1)` | see below | Through `g` only |

**Arbitration:**

```
g = sqrt( Σ_a π(a) (R(a) − Σ_a′ π(a′)R(a′))² )     action–outcome contingency: policy-weighted standard deviation of expected outcome
h = sqrt( Σ_a (H(a) − mean_a H)² )                  habitization: spread of habit strengths
w = 1 / (1 + exp(w_g·g − w_h·h + w_0))              weight on the habit controller
D(a) = w·θ_h·H(a) + (1 − w)·θ_g·Q(a)                drive
π(a) ∝ exp(D(a))
```

- The push–pull is **contingency against concentration**. High `g` favours goal-directed control. A peaked `H` favours habit. The arbiter weighs the *environment's* contingency against the *agent's own* action history, which differs from arbitration by uncertainty (Daw et al. 2005) or by speed (Keramati et al. 2011).
- `g` reads **means only**. "1 pellet for sure" against "2 pellets with p = 0.5" scores `g = 0`. The arbiter cannot see risk or variance.
- `H` is a function of `π`'s history alone. Habits form out of goal-directed choices: first the controller picks, then repetition builds `H`, then `h` rises, then `w` rises.

**Free-operant extension.** The action is a press rate `a ∈ [0,150]` per minute. `R` is fitted on a 4-term polynomial basis and `H` on 30 Gaussian radial basis functions. An action-density prior `m(a) = e^{−a/5}` enters as `π(a) ∝ exp(m(a)·D(a))`, so a random agent presses slowly. Effort is a reinforcer with negative utility, quadratic in rate.

---

## What it reproduces

| Phenomenon | Setup | Result | Mechanism in the model |
|---|---|---|---|
| Habits form from goal-directed behaviour | Reversal: A pays 0.5, B pays 0; swapped after 1000 trials | `Q` flips soon after reversal. `H` keeps favouring A until B has been *chosen* consistently. Choice follows `H` long after `Q` has flipped | `H` tracks choices, not payoffs |
| **Overtraining abolishes omission sensitivity** | Press pays pellet p = .25 (or .5), withhold pays leisure 0.1. Then pressing *prevents* the pellet. Training length varied 100–2000 trials | Short training: pressing drops. Long training: pressing persists | Same handover as devaluation |
| **Overtraining abolishes devaluation sensitivity** | Same training, then `U(pellet) = 0`, then extinction test | Persistence grows with training length | Same handover |
| **Interval schedules habitize faster than ratio schedules** — the source's claim to the first computational account | VI6 (variable-interval, baited every 6 s on average) against VR10 (variable-ratio, 10% per press), quadratic effort | VI: moderate rate, early habit. VR: high rate, late habit | On VI, pellet rate is sublinear in press rate, so the slope is flat, so `g` is low and the habit side wins early. On VR the slope is linear, so `g` stays high |
| **Lesion double dissociation** | "Dorsomedial striatum lesion": `θ_g` 20 → 2, `w_g` 6 → 0. "Dorsolateral striatum lesion": `θ_h`, `w_h` → 0. Limited (5k) or extended (15k) training on VR | Goal-directed lesion: low rate, insensitive to omission and devaluation. Habit lesion: high rate, sensitive to both. Intact: sensitive after limited training, insensitive after extended | Matches Yin et al. 2004/2005/2006 rat lesions qualitatively |
| **Choice perseveration** | Drifting two-armed bandit (Gaussian random walk, standard deviation 0.15), 10k trials, 50 agents. Analysed by lagged logistic regression: `logit P_t = Σ_τ β_a(τ)a_{t−τ} + β_r(τ)r_{t−τ} + β_x(τ)a_{t−τ}r_{t−τ} + β_o` | Rats show both a reward-seeking term (`β_x`) and a choice-repetition term (`β_a`). The model reproduces both. A model-based + model-free mixture over a wider parameter range reproduces the reward term only | `β_a > 0` is `H` |

**Why the omission row is the discriminating one.** Model-free RL explains devaluation-insensitivity cheaply: its cached value is in a common currency with no outcome identity, so editing `U(m)` cannot reach it. Omission is different. Once pressing *prevents* reward, the cached value of pressing falls under any model-free update. So model-free RL predicts omission-*sensitive* habits. The only rescue the authors know of is an extra mechanism: a learning rate that decays in stable environments (Dayan, Kakade & Montague 2000). The value-free controller explains both insensitivities with one mechanism, because `H` never reads the outcome.

---

## The realignment it proposes

| Dichotomy | Neural separation? | Evidence the source cites |
|---|---|---|
| Goal-directed vs habitual | **Clean double dissociations** | Goal-directed: prelimbic cortex, dorsomedial striatum, mediodorsal thalamus, basolateral amygdala, orbitofrontal cortex (vmPFC and dorsolateral prefrontal cortex in humans). Habitual: infralimbic cortex, dorsolateral striatum. Activity: orbitofrontal/dorsomedial striatum up under goal-directed control, dorsolateral striatum up under habitual (Gremel & Costa 2013); human putamen tracks habit development (Tricomi et al. 2009) |
| Model-based vs model-free | **None found** | Regions carrying model-free signals also carry model-based ones: ventral striatum, vmPFC, midbrain dopamine (Daw et al. 2011; Wimmer et al. 2012). Dopamine carries inferred values (Bromberg-Martin et al. 2010), counterfactual outcomes (Kishida et al. 2016) and sensory-preconditioning errors (Sadacca et al. 2016). Parkinson's patients show impaired model-based choice *and* more perseveration, both relieved by dopamine replacement |

Proposal:

1. **Divorce.** Habits are value-free S–R links strengthened by repetition, outside RL entirely. Value-free does not mean value-*insensitive*. Value can modulate how *fast* a habit is written (e.g. through vigour), but once the habit exists it does not drive it.
2. **Union.** Model-free and model-based RL are two ends of one goal-directed continuum, ordered by how much information the choice uses (recent rewards, then stimulus–stimulus relations, then a full state model). This removes the need for a common-currency cache, which the source says has weak neural evidence (Morrison & Nicola 2014; O'Doherty 2014; Schoenbaum et al. 2011). The model itself stays agnostic on whether model-free RL exists at all.

**Weaker predictions from the union.** Every region with a model-free prediction error should also carry a model-based one. A model-free valuation lesion should always affect model-based behaviour. The reverse need not hold, because model-based control adds hippocampal and prefrontal machinery.

**Predictions from the divorce.**

- Dorsolateral-striatum activity should rise with the number of repetitions, and lesions there should reduce value-free perseveration (`β_a`).
- **Repetition alone should build a habit.** Actions elicited by microstimulation in a context, with no reinforcement, should be facilitated later in that context. Still not run. Greenstreet et al. 2025 stimulate the value-free teaching signal at choice time, but inside a rewarded task. Moustgaard & Hau 2009 force T-maze choices with both arms baited, but every forced trial is rewarded (see "Forced repetition in an animal" below).
- Obsessive–compulsive and tic disorders need not involve faulty valuation.

---

## The update term, measured

> Greenstreet et al. 2025, Nature (`raw/greenstreet-2025-dopaminergic-action-prediction-errors-value-free-teaching-signal.md`). Mouse auditory two-alternative choice; tests this source as its ref. 4. Full treatment in [[wiki/concepts/action-prediction-error.md]].

The bracket in `H`'s update, `(𝐚_t − H)`, is an **action prediction error (APE)**, and dopamine in the tail of the striatum (TS) carries one:

| This page's claim | Status after Greenstreet et al. |
|---|---|
| The habit store's update reads no outcome | **Measured for TS.** TS dopamine is unchanged by larger reward, by omission and by a shift in predicted value. VS dopamine changes strongly under all three |
| `H` tracks executed actions | TS dopamine falls over learning, is smaller after the same sound→action pairing on the previous trial, and rises when a novel cue precedes a familiar action |
| Repetition writes the store | Stimulating TS dopamine at choice time builds a contralateral bias over the session, with no bias on the stimulated trial itself. A larger endogenous TS response predicts repeating the choice (`β_a > 0`) |
| Habits form out of goal-directed choices | A value-free controller alone cannot learn. With an actor–critic it learns faster, and TS takes over expert performance only once choices are consistent (TS silencing has no effect early and an effect after ~65% correct) |
| Address: dorsolateral striatum | **Extended.** The measured value-free store is TS, the auditory-recipient posterior striatum. The source *proposes* DLS movement-related dopamine is also APE (untested) |
| Arbitration by contingency against concentration (`w`) | **Not used.** The source's model sums the two controllers' outputs. Control passes because the reward-trained actor's weights decay when the reward error is small |
| The omission and devaluation wedge | **Not tested.** No omission or devaluation test is run, so this source cannot decide `T405` on the evidence this page calls decisive |

It also bears on limitation 1 below. One mechanism appears at two timescales: a trial-lag repetition effect (the endogenous TS response predicts the next choice) and a slow takeover over thousands of trials. The source attributes both to one store. Its own simulations still set the store's rate per experiment: `ε` = 0.01 for most, 0.001 for the predicted-value experiment "to mimic how a value-free controller should update slowly". So it does not settle whether one rate serves both timescales.

---

## The forced-action test, run on machines

> `experiments/p35-forced-action/` (P35, 2026-11-26): `T405` design (i), machine version. One state, two actions; `a₁` executed `N` times under zero reward, then the agent is released. Read-out: change in the policy's log-odds for `a₁` (nats). Shared `α` = 0.1, `β` = 5; Miller et al. settings from the source's Table 1, two-alternative column. A test of architectures, not of the brain: it does not move `T405`.

| Agent | Update target | `bias(N)` at N = 10 / 100 / 500 | Side |
|---|---|---|---|
| Q-learning, `Q₀` = 0 | `r − Q` | 0 / 0 / 0 | A |
| Q-learning, `Q₀` = 1 | `r − Q` | −3.26 / −5.00 / −5.00 | neither: against, saturating at `−β·Q₀` |
| Actor–critic, `V₀` = 0 | `r − V` | 0 / 0 / 0 | A |
| Actor–critic, `V₀` = 1 | `r − V` | −0.75 / −1.26 / −1.26 | neither: against, saturating |
| REINFORCE, no baseline | `r·∇log π` | 0 / 0 / 0 | A |
| Default policy, `π₀` distilled from executed actions | `𝐚 − π₀` | 0.81 / 2.91 / 4.57 | B, unbounded |
| Default policy, `π₀` distilled from the task policy (Distral as written) | `π − π₀` | 0 / 0 / 0 | A's null, with no value stored |
| This page's model (`H` + `R` + arbiter) | `𝐚 − H` | 0.014 / 0.162 / 1.174 | B, accelerating: `g` = 0 throughout, so `w` rises with `h` alone (0.27 → 0.60) |

- **The sign follows the update target, not whether a value is stored.** Outcome targets give zero, or a negative bias from a start above the outcome. Executed-action targets give a positive bias. The test has three outcomes; only a positive bias identifies B.
- **The Distral brainstorm below holds for one distillation target only.** `H` equals a default policy distilled from *executed actions*. Distilled from the task policy, as [[wiki/concepts/default-policy-regularization.md]] states it, forced actions never reach `π₀`.

---

## Forced repetition in an animal: the reinforced version

> Moustgaard & Hau 2009, *Induction of habits in rats by a forced-choice procedure in T-maze and the effect of pre-test free exploration*, Behav. Processes 82(1):104–107 (`raw/moustgaard-2009-induction-habits-rats-forced-choice-t-maze.md`). Short report: 16 male Wistar rats, 8 per group, Mann–Whitney tests on 5-trial blocks. The source defines a habit by free-choice persistence ("cemented responses"), not by devaluation. It predates Miller et al.

**Design.** The forced arm is the same arm for each rat across training, counterbalanced across rats.

| Phase | Arms baited | Access | Outcome |
|---|---|---|---|
| Habituation, 2 × 30 min | Both | Both | Free eating at both ends |
| Forced trials: 1, then 200 (the source's count) | Both | The other arm is blocked by a box the colour of the maze; food smell passes it | Eat at the open arm (8 s in session 1, 6 s afterwards) |
| Free-choice challenge, 20 trials, after 1 and after 200 forced trials | Both | Both | The same eating time after every response |
| Exploration group only: 3 min just before each challenge | **Neither** | Both | No food anywhere |

**The wave's check: were the forced trials unreinforced or reward-matched?** They were neither in design (i)'s sense. Every forced trial was rewarded on the forced arm. Reward was matched only in what each arm *held*: both arms were always baited and both paid the same at test. After habituation the rats never reached the blocked arm, so they never sampled its outcome.

**Results.** The standard group is the one with no exploration period. The comparison is the 200-trial challenge against the 1-trial challenge.

| Read-out | Result |
|---|---|
| Visits to the newly opened arm | Down in every block (`p` < .001 over all 20 trials) |
| Spatial alternation | Down in trials 6–20; **unchanged in trials 1–5** |
| Position bias | Up over all 20 trials and in trials 6–10 only |
| Switching arm on the first free trial | 8/8 rats after 1 forced trial; 3/8 after 200 |
| "Automatic" habit (no visits at all to the other arm) | 0/8 rats |
| Course within the challenge | More rigid in the last 10 trials than in the first 10 |
| Exploration group | Mean visits to the opened arm unchanged; the spread grows. 3/8 rats choose the previously blocked arm on 95–100% of trials (an "anti-habit") and 3/8 keep the habit (0–15%) |

- **The authors' reading.** Lower alternation is necessary for a position habit but does not explain it, because lower alternation does not by itself favour either arm. Exploration and alternation compete with the habit most strongly in the first trials of the challenge.
- **The authors' candidate causes for the anti-habit.** (a) Training induces a general position bias that can land on either side. (b) Finding the habitual arm empty during exploration triggers a response reversal. (c) Rats repeat their first choice after exploration; most rats that flipped chose the opened arm on that first trial.

**Against `T405` design (i).**

| Design (i) requires | This study |
|---|---|
| Responses elicited without reinforcement | Elicited by a block, and reinforced on every trial |
| Outcomes equalised across actions | At test, yes. In training, the alternative's outcome is never sampled |
| A bias that grows with `N` | Only two levels (1 and 200). At `N` = 1, naive spontaneous alternation dominates (8/8 rats switch) |
| A bias that survives devaluation and omission | Not tested. The exploration period is an unplanned, uncontrolled omission probe, and 3/8 rats reversed after it |

- **The bias-building result favours B, with one confound.** After habituation both cached values sit near the same `r`. Rewarded forced trials cannot raise `Q(forced)` above `r`. So a pure cache predicts no bias **unless `Q(blocked)` fell**, either because rats oriented to the block and found no food (the source does not report this) or because the habituation prior was below `r`. Miller et al.'s model predicts the bias directly: `R` is matched across arms, so the goal-directed side is indifferent and `H` builds.
- **The anti-habit decides nothing about the store.** Both positions' full models carry an outcome-reading controller. With the habitual arm found empty and the other arm valued from habituation, `R` (B's goal-directed side) or `Q` (A's cache) switches the choice, and the reward then found on the other arm keeps it there. What the result does show is that 200 forced trials leave at least 3/8 rats short of the handover to habit (`w` still low). Under both models omission-insensitivity is predicted only past that handover.
- **(brainstorm) The free-choice read-out sums three outcome-free terms.** `logit P(a) ≈ θ_h·H(a) − κ·[a = a_{t−1}] + ν·novelty(a)`. Spontaneous alternation is a choice-history kernel of the *opposite* sign to `β_a` and with a short time constant. Training leaves it intact in trials 1–5 and suppresses it afterwards. This adds a third timescale to limitation 1, which already notes that the operant and bandit fits set `α_H` ~10⁵ apart. A store holding only `H` cannot produce the naive rats' 8/8 switch. Consequence for design (i) in animals: fit the lag kernels, or score only from trial 6 on.
- **(brainstorm) Repairs that would turn this paradigm into design (i).** (a) Block access before the choice point, or record attempts at the block. This removes the `Q(blocked)` route. (b) Use ≥4 levels of `N`. A cache's bias saturates within ~`1/α` trials, while `H`'s bias keeps growing. (c) End with an omission test. Machine analogue: P35 with the forced action rewarded at `r` = `Q₀` = 1. A pure cache then gives exactly 0, with no negative bias from an optimistic start, while executed-action stores stay positive.

---

## Placement among the wiki's habit accounts

| Account | What a habit is | Written by | Why it resists devaluation | Why it resists omission |
|---|---|---|---|---|
| Model-free RL (Daw, Niv & Dayan 2005; [[wiki/concepts/amortized-inference.md]]) | Cached common-currency value | Reward-prediction error | No outcome identity in the cache | Needs a decaying learning rate |
| Uncertainty arbitration (same) | Whichever cache wins the variance comparison | Same | Tree search's computational noise exceeds cache variance | Same problem |
| Action chunks (Dezfouli & Balleine 2012) | Open-loop action sequence, launched under goal-directed control | Speed–accuracy cost–benefit | Runs to completion without checking | Same |
| Cortico-cortical Hebbian shortcut (Ashby et al. 2007; O'Reilly & Frank 2006; [[wiki/entities/basal-ganglia.md]] SPEED) | Cortical S–R link trained by consistent basal-ganglia firing | Hebbian co-activity | Bypasses the valuing module | Same |
| Default-policy regularization ([[wiki/concepts/default-policy-regularization.md]]) | `π₀` distilled from task policies | Distillation under a `KL` price | Deviation from `π₀` is costly | Same |
| Stale cache (Dasgupta & Gershman 2021; [[wiki/concepts/computational-reuse.md]]) | A cached value whose backup has not yet run while other entries have been updated | Budget-limited, prioritised temporal-difference or Dyna backups | The backup has not reached that entry yet | Same as model-free RL until the backup runs; predicts **repair with rest, time or incentive** |
| Incentive sensitization ([[wiki/concepts/incentive-salience.md]]) | Not a habit: a cue-bound motivational gain | Mesolimbic transients | The gain is bound to the cue, not the outcome | Not addressed |
| **Value-free (this page)** | Action frequency per state | **Execution alone** | `H` never reads the outcome | `H` never reads the outcome |

**(brainstorm) `H` is the Distral default policy with the price removed.** `H(s,·)` is an exponential moving average of one-hot executed actions, i.e. a behaviour-cloned estimate of `π(·|s)` with time constant `1/α_H`. Default-policy regularization distils `π₀` from task policies and *charges* for departing from it with `KL`. Miller et al. distil the same object from executed actions and *add* it to the logits, gated by the arbiter. So the two accounts differ in one place: whether the default enters as a prior with a price (`log π₀` inside a `KL`) or as an additive drive whose weight a contingency signal switches. That can be tested by ablation in one agent.

**(brainstorm) For plan amortization, this changes the training target.** If the habit store is value-free, compiling a planner into a habit is **behaviour cloning of what the planner did**, not Dyna-style value learning from simulated rollouts. It needs no reward, and it needs the planner to have *run*. That favours distil-the-actions designs (a Mode-2 → Mode-1 action loss, [[wiki/concepts/amortized-inference.md]]) over cache-the-values designs.

---

## Limitations

| Limit | Consequence |
|---|---|
| **`α_H` spans five orders of magnitude across simulations**: 10⁻⁵ (operant), 10⁻³ (forced choice), 0.5–0.7 (bandit) | The trial-lag perseveration kernel and the thousands-of-trials overtraining habit are fitted by the *same equation* at time constants ~10⁵ apart. Nothing shows they are one mechanism. Two stores at two rates fit the data equally well |
| **The bandit comparison is not a fair ablation** | The model-based + model-free (MB/MF) comparison agent has no perseveration kernel. Standard MB/MF formalisations include one (Lau & Glimcher 2005; Daw et al. 2011), as the source concedes. In a one-state bandit the MB and MF update equations are identical (B1 vs B2), so the red scatter is "no choice term", not "model-free instead of value-free" |
| **The VI/VR result comes from the arbiter, not from value-freedom** | `g` is low on interval schedules whatever the habit store holds. **(brainstorm)** A model-free cache under the same contingency arbiter should reproduce the schedule effect too. Untested |
| "Lesions" are parameter reductions | `θ_g`, `w_g` or `θ_h`, `w_h` are turned down, not modules removed. A graded knob, and it is hand-picked per simulation |
| Parameters hand-set, not fitted; animal data qualitative or unpublished | Figure agreement is shape-level. No likelihood comparison between accounts |
| All simulations are single-state | The multi-state equations are written down but never run. How `H` generalises across states (e.g. action sequences, where the source suggests proprioceptive feedback from the last action becomes the next stimulus) is untested |
| Incentive salience is not addressed | The model has no cue-keyed gain, so it does not separate its account from the one `G121` raises |

---

## Open problems

- **Is perseveration the same thing as a habit?** The mechanism is shared, but the time constants are not (limitation 1). The discriminating experiment: does a dorsolateral-striatum lesion that abolishes overtraining habits also remove the per-trial `β_a` kernel?
- **Repetition-only habit induction** (microstimulation, or instructed forced choice with outcomes equalised) is the direct test of the divorce. It also discriminates against incentive salience, which has no reason to grow from unrewarded repetition (`G121`, `T405`). The teaching signal to stimulate is now identified (TS dopamine, [[wiki/concepts/action-prediction-error.md]]), which makes the test cheaper: stimulate at choice time in a session with outcomes equalised, then test free choice. The reinforced forced T-maze (Moustgaard & Hau 2009) is the nearest behavioural run. It needs three repairs: no access to the blocked arm, more levels of `N`, and an omission test.
- **What sets `α_H`, and is it modulated by value?** The source allows value to scale habit *writing*. If it does, the empirical boundary between "value-free" and "value-cached" becomes a question of which term the modulation enters.
- **The union claim is a prediction, not a result.** "No region has a model-free error without a model-based one" is a universal negative. It is also consistent with [[wiki/concepts/amortized-inference.md]]'s reading (Mishchanchuk et al. 2024) that the model-free update runs over a model-based state estimate.

---

## Connections

- **[[wiki/concepts/amortized-inference.md]]** — contests that page's "habitization is the shift to model-free control" row. Here the habit store holds no value, so what gets compiled from the planner is the executed action distribution, not a value table. The omission result is the behavioural wedge: a cached value should learn omission, but habits do not (`T405`).
- **[[wiki/entities/basal-ganglia.md]]** — reinterprets that page's Daw et al. 2005 address. Dorsolateral striatum stays the habit site, but what it stores is action frequency rather than cached value. The model reproduces the dorsomedial/dorsolateral lesion double dissociation with the habit side value-free. The cortical Hebbian models on that page (SPEED) are the closest prior mechanism. The difference is the teacher: those models pair the Hebbian shortcut with a model-free teacher, this one with a model-based teacher.
- **[[wiki/concepts/default-policy-regularization.md]]** — the same distilled default policy, entering behaviour differently. There, `π₀` is distilled from task policies and departure from it is priced by `KL`. Here, `H` is distilled from executed actions and added to the drive under a contingency-gated weight. The two disagree on whether habits come from *pricing* or from *repetition*.
- **[[wiki/concepts/incentive-salience.md]]** — the account `G121` opposes to S–R habit, now faced with a positive S–R definition. The two predict opposite results for unrewarded repetition: it builds `H` but gives the mesolimbic gain nothing to attach to.
- **[[wiki/concepts/reward-prediction-error.md]]** — the source's case against a purely model-free dopamine system (inferred values, counterfactual outcomes, sensory-preconditioning errors) is the same record that page uses against reading 1. Here it is used for a different conclusion: the habit system does not need dopamine's error at run time at all.
- **[[wiki/concepts/computational-reuse.md]]** — the rival reading of the same devaluation data. There a habit is a value-cache entry not yet updated under a limited backup budget, and the cited record has humans updating more with more time, resources, incentive or rest. `H` reads only executed actions, so offline simulation cannot repair it. Rest-dependent repair is therefore a wedge for `T405` besides omission, though rest may also work through the goal-directed side.
- **[[wiki/concepts/action-prediction-error.md]]** — the measured carrier of this page's update term. TS dopamine encodes `a − A(s)`, is unmodulated by outcome or predicted value, and causally biases state→action choice. In a dual-controller model it copies a reward-trained actor's choices into a store that takes over expert performance. It runs no omission or devaluation test, so it supports this page's update rule without deciding `T405`.
- **[[wiki/concepts/abstraction-graph.md]]** — **(brainstorm)** the row that breaks a permanence ladder: a habit is cheap to read and stale, so that page holds access cost and precision as two attributes rather than one, and this page's execution-frequency update is the reward-free gate on the frequency side of its cache objective.
