"""P35 / T405 machine half: forced-action test.

One state, two actions. Action `forced_action` is executed N times under zero
reward; every agent updates on the executed action as if it had chosen it.
Then the agent is released and we read its policy log-odds
    bias(N) = [logit_0 - logit_1](after N) - [logit_0 - logit_1](N = 0)
in nats. Positive: biased toward the forced action (B-like). Zero: A-like.
Negative: biased against it (neither position predicts this).

All agents are deterministic under forced actions and zero reward, so the
policy is read exactly; no sampling, no seeds.

Usage: python3 run.py [config.json] [results.csv]
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np


def softmax(x):
    z = np.exp(x - x.max())
    return z / z.sum()


def onehot(a, k):
    v = np.zeros(k)
    v[a] = 1.0
    return v


class QLearning:
    """Bandit Q-learning (one state, terminal trials): Q(a) += alpha (r - Q(a))."""

    def __init__(self, k, alpha, beta, q0):
        self.q = np.full(k, q0)
        self.alpha, self.beta = alpha, beta

    def logits(self):
        return self.beta * self.q

    def update(self, a, r):
        self.q[a] += self.alpha * (r - self.q[a])


class ActorCritic:
    """Softmax actor on preferences p, scalar critic V; delta = r - V.
    Actor: p += alpha_p * delta * (onehot(a) - pi)."""

    def __init__(self, k, alpha_v, alpha_p, v0):
        self.k = k
        self.p = np.zeros(k)
        self.v = v0
        self.alpha_v, self.alpha_p = alpha_v, alpha_p

    def logits(self):
        return self.p.copy()

    def update(self, a, r):
        delta = r - self.v
        pi = softmax(self.p)
        self.p += self.alpha_p * delta * (onehot(a, self.k) - pi)
        self.v += self.alpha_v * delta


class Reinforce:
    """REINFORCE without baseline: p += alpha_p * r * (onehot(a) - pi)."""

    def __init__(self, k, alpha_p):
        self.k = k
        self.p = np.zeros(k)
        self.alpha_p = alpha_p

    def logits(self):
        return self.p.copy()

    def update(self, a, r):
        pi = softmax(self.p)
        self.p += self.alpha_p * r * (onehot(a, self.k) - pi)


class DefaultPolicy:
    """KL-regularised agent: pi ∝ pi0^kappa * exp(beta Q), Q bandit Q-learning.
    pi0 is a softmax over logits l, trained by cross-entropy toward a target:
      target='executed' -> one-hot executed action (the variant agreed for P35)
      target='policy'   -> the task policy pi (Distral as written: distil
                           pi0 from the task policies it prices)."""

    def __init__(self, k, alpha, beta, alpha_0, kappa, target):
        self.k = k
        self.q = np.zeros(k)
        self.l = np.zeros(k)
        self.alpha, self.beta = alpha, beta
        self.alpha_0, self.kappa, self.target = alpha_0, kappa, target

    def logits(self):
        log_pi0 = np.log(softmax(self.l))
        return self.kappa * log_pi0 + self.beta * self.q

    def update(self, a, r):
        pi0 = softmax(self.l)
        tgt = onehot(a, self.k) if self.target == "executed" else softmax(self.logits())
        self.l += self.alpha_0 * (tgt - pi0)
        self.q[a] += self.alpha * (r - self.q[a])


class Miller2019:
    """Value-free habit H + goal-directed R + contingency/habitization arbiter
    (Miller, Shenhav & Ludvig 2019, eqs. 1-9, single state, one reinforcer type,
    U = 1). Q = R in a one-state task with terminal trials."""

    def __init__(self, k, alpha_H, alpha_R, theta_h, theta_g, w_h, w_g, w_0, **_):
        self.k = k
        self.H = np.zeros(k)
        self.R = np.zeros(k)
        self.aH, self.aR = alpha_H, alpha_R
        self.th, self.tg = theta_h, theta_g
        self.wh, self.wg, self.w0 = w_h, w_g, w_0
        self.last_w = None

    def _drive(self, pi_prev):
        g = np.sqrt(np.sum(pi_prev * (self.R - np.sum(pi_prev * self.R)) ** 2))
        h = np.sqrt(np.sum((self.H - self.H.mean()) ** 2))
        w = 1.0 / (1.0 + np.exp(self.wg * g - self.wh * h + self.w0))
        self.last_w = w
        return w * self.th * self.H + (1 - w) * self.tg * self.R

    def logits(self):
        # g needs a policy; with R flat (r = 0 throughout) g = 0 for any policy,
        # so the uniform policy is used without loss.
        return self._drive(np.full(self.k, 1.0 / self.k))

    def update(self, a, r):
        self.H += self.aH * (onehot(a, self.k) - self.H)
        self.R[a] += self.aR * (r - self.R[a])


def log_odds(logits, a, b):
    return float(logits[a] - logits[b])


def run(make, N_list, k, a_forced, r):
    other = 1 - a_forced if k == 2 else (a_forced + 1) % k
    base = log_odds(make().logits(), a_forced, other)
    out = []
    for N in N_list:
        ag = make()
        for _ in range(N):
            ag.update(a_forced, r)
        out.append((N, log_odds(ag.logits(), a_forced, other) - base,
                    getattr(ag, "last_w", None)))
    return out


def main():
    here = Path(__file__).parent
    cfg = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else here / "config.json").read_text())
    dest = Path(sys.argv[2] if len(sys.argv) > 2 else here / "results.csv")
    k, a, r, Ns = cfg["n_actions"], cfg["forced_action"], cfg["reward"], cfg["N"]
    al, be = cfg["shared"]["alpha"], cfg["shared"]["beta"]
    ac, rf, dp, mi = cfg["actor_critic"], cfg["reinforce"], cfg["default_policy"], cfg["miller_2019"]

    agents = []
    for s in cfg["optimistic_start_sweep"]:
        agents.append((f"1-2 q-learning", f"Q0={s}", lambda s=s: QLearning(k, al, be, s)))
    for s in cfg["optimistic_start_sweep"]:
        agents.append(("3 actor-critic", f"V0={s}",
                       lambda s=s: ActorCritic(k, ac["alpha_v"], ac["alpha_p"], s)))
    agents.append(("4 reinforce", "no baseline", lambda: Reinforce(k, rf["alpha_p"])))
    for t in ("executed", "policy"):
        agents.append(("5 default-policy", f"distil from {t}",
                       lambda t=t: DefaultPolicy(k, al, be, dp["alpha_0"], dp["kappa"], t)))
    agents.append(("6 miller-2019", "Table 1 2AFC", lambda: Miller2019(k, **mi)))

    rows = []
    for name, var, make in agents:
        for N, bias, w in run(make, Ns, k, a, r):
            rows.append({"agent": name, "variant": var, "N": N,
                         "logit_bias": f"{bias:.6g}",
                         "arbiter_w": "" if w is None else f"{w:.6g}"})
    with dest.open("w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)

    # console summary: one line per agent/variant
    print(f"{'agent':20} {'variant':22} " + " ".join(f"{n:>7}" for n in Ns))
    for name, var, _ in agents:
        vals = [float(x["logit_bias"]) for x in rows if x["agent"] == name and x["variant"] == var]
        print(f"{name:20} {var:22} " + " ".join(f"{v:7.3f}" for v in vals))


if __name__ == "__main__":
    main()
