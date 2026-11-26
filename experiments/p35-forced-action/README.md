# P35 — forced-action test (`T405`, machine half)

Sorts agent formalisations by what their habit-like store holds: does executing an action under zero reward bias later choice toward it?

- **Row:** `T405` design (i), machine version ([[wiki/tensions/t405.md]]). Results are filed on [[wiki/concepts/value-free-habit.md]].
- **Scope:** a test of architectures, not of the brain. It cannot move `T405`'s status.

## Protocol

| Item | Value |
|---|---|
| Task | one state, two actions, terminal trials |
| Forced phase | action `a₁` executed `N` times, reward 0; each agent updates on the executed action |
| `N` | 0, 1, 2, 5, 10, 20, 50, 100, 200, 500 |
| Read-out | `bias(N) = [ℓ(a₁) − ℓ(a₂)]_N − [ℓ(a₁) − ℓ(a₂)]_0` in nats, `ℓ` = policy logits on release |
| Shared rates | `α` = 0.1, softmax inverse temperature `β` = 5 |
| Optimistic-start sweep | `Q₀`, `V₀` ∈ {0, 0.5, 1} |
| Miller et al. 2019 settings | Table 1, two-alternative column: `α_H` = 10⁻³, `α_R` = 10⁻², `θ_h` = `θ_g` = 5, `w_h` = `w_g` = 5, `w_0` = 1 |

**Deviations from the agreed plan.**

- **No seeds.** Under forced actions and zero reward every agent is deterministic, the Miller arbiter included, so the policy is read exactly. The plan's 20 seeds would give 20 identical rows.
- **Agent 5 has two variants.** [[wiki/concepts/default-policy-regularization.md]] distils `π₀` from the *task policies* (Distral as written). The agreed variant distils it from *executed actions*. Both are run.

Run with `python3 -I run.py` (numpy only). It writes `results.csv` and prints the table below.

## Results

`bias(N)`, nats:

| Agent | Variant | 1 | 10 | 50 | 100 | 500 | Side |
|---|---|---|---|---|---|---|---|
| 1 Q-learning | `Q₀` = 0 | 0 | 0 | 0 | 0 | 0 | A |
| 2 Q-learning, optimistic | `Q₀` = 0.5 / 1 | −0.25 / −0.50 | −1.63 / −3.26 | −2.49 / −4.97 | −2.50 / −5.00 | −2.50 / −5.00 | neither: against, saturating at `−β·Q₀` |
| 3 Actor–critic | `V₀` = 0 | 0 | 0 | 0 | 0 | 0 | A |
| 3 Actor–critic | `V₀` = 0.5 / 1 | −0.05 / −0.10 | −0.35 / −0.75 | −0.56 / −1.25 | −0.56 / −1.26 | −0.56 / −1.26 | neither: against, saturating |
| 4 REINFORCE, no baseline | — | 0 | 0 | 0 | 0 | 0 | A |
| 5 Default policy | `π₀` from executed actions | 0.10 | 0.81 | 2.19 | 2.91 | 4.57 | B: grows without bound (`log π₀` ratio) |
| 5 Default policy | `π₀` from task policy | 0 | 0 | 0 | 0 | 0 | A: `π₀` distils itself, fixed point at uniform |
| 6 Miller et al. 2019 | Table 1 | 0.001 | 0.014 | 0.074 | 0.162 | 1.174 | B: accelerating |

Agent 6's arbiter weight on the habit side `w` rises from 0.27 (N = 0) to 0.60 (N = 500). Under zero reward the contingency `g` is 0 throughout, so `w` is driven by habitization `h` alone. The bias is then `w·θ_h·(H₁ − H₂)` with both factors growing, hence superlinear in `N`.

## Reading

- **What decides the sign is the update target, not the presence of a value.** Every store whose target is an outcome term (`r − Q`, `r − V`, `r·∇log π`) gives zero bias, or a negative bias when it starts above zero. Every store whose target is the executed action (`𝐚 − H`, `𝐚 − π₀`) gives a positive bias.
- **"No bias" for A needs a zero start.** Optimistic or baselined value learners are biased *against* repetition, which neither position names. The test has three outcomes, not two: zero (outcome target, zero start), negative (outcome target, start above the outcome) and positive (action target). Only the positive one identifies B.
- **A Distral-type default policy is B-type only if it distils what was executed.** Distilled from the task policy, as [[wiki/concepts/default-policy-regularization.md]] states it, forced actions never reach `π₀`, so it returns A's null although it holds no value. This qualifies [[wiki/concepts/value-free-habit.md]]'s brainstorm that `H` "is the Distral default policy with the price removed".
