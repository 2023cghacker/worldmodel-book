"""Fit a tiny controlled world model and evaluate matched open/closed-loop trials."""
import json
from itertools import product
from math import sqrt
from pathlib import Path
from random import Random
from statistics import mean


def step(state, action, model):
    x, v = state
    velocity = model[0] * v + model[1] * action
    return x + velocity, velocity


def train(seed, coverage):
    rng = Random(seed)
    vv = va = aa = vy = ay = 0.0
    for _ in range(64):
        x, v = 0.0, rng.uniform(-1, 1)
        for _ in range(12):
            a = rng.choice([-1, 0, 1]) if coverage else 0
            x, y = step((x, v), a, (0.8, 0.2))
            y += rng.gauss(0, 0.03)
            vv += v * v
            va += v * a
            aa += a * a
            vy += v * y
            ay += a * y
            v = y
    if aa == 0:
        return vy / vv, 0.0
    det = vv * aa - va * va
    return (vy * aa - ay * va) / det, (ay * vv - vy * va) / det


def rollout(state, actions, model):
    for action in actions:
        state = step(state, action, model)
    return state


def plan(state, model, target):
    def cost(actions):
        x, v = rollout(state, actions, model)
        return (x - target) ** 2 + v ** 2 + 0.005 * sum(abs(a) for a in actions)
    return min(product((0, -1, 1), repeat=4), key=cost)[0]


def evaluate(seed, model, drag):
    rng = Random(1000 + seed)
    errors, hits = [], []
    for _ in range(32):
        start = rng.uniform(-1, 1), rng.uniform(-0.3, 0.3)
        target = rng.choice([-2, 2])
        actions = rng.choices([-1, 0, 1], k=8)
        plant = (drag, 0.2)
        errors.append((rollout(start, actions, plant)[0] - rollout(start, actions, model)[0]) ** 2)
        state = start
        for _ in range(12):
            state = step(state, plan(state, model, target), plant)
        hits.append(abs(state[0] - target) <= 0.15 and abs(state[1]) <= 0.1)
    return dict(seed=seed, model=model, drag=drag, squared_errors=errors, hits=hits)


if __name__ == '__main__':
    results = []
    for coverage in [True, False]:
        for drag in [0.8, 0.95]:
            runs = [evaluate(seed, train(seed, coverage), drag) for seed in range(5)]
            rmse = sqrt(mean(e for run in runs for e in run['squared_errors']))
            hits = sum(sum(run['hits']) for run in runs)
            results.append(dict(coverage=coverage, drag=drag, rmse=rmse, hits=hits, runs=runs))
            print(coverage, drag, round(rmse, 4), hits, [sum(run['hits']) for run in runs])
    Path(__file__).with_name('cart.json').write_text(json.dumps(results, indent=2), 'utf8')
