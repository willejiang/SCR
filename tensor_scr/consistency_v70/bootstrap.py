"""Paired scenario-level bootstrap for 3 training seeds x N independent scenarios.

a and b are binary matrices of shape (3, N): three training seeds (rows)
by N independent scenarios (columns). Scenarios are paired across arms.
Per-scenario seed averages are computed first, then scenarios are resampled
with replacement 5000 times in chunks. delta is mean_a - mean_b.
"""

import numpy as np

_BOOTSTRAP_REPS = 5000
_BOOTSTRAP_BLOCK_SIZE = 256
_CONFIDENCE = 0.95


def _as_binary_float_matrix(x, name):
    arr = np.asarray(x)
    if arr.ndim != 2:
        raise ValueError(f"{name} must be a 2-D matrix of shape (3, N)")
    if arr.shape[0] != 3:
        raise ValueError(f"{name} must have exactly 3 rows (training seeds)")
    if arr.shape[1] == 0:
        raise ValueError(f"{name} must not be empty")
    if np.iscomplexobj(arr) or not (
        np.issubdtype(arr.dtype, np.number)
        or np.issubdtype(arr.dtype, np.bool_)
    ):
        raise ValueError(f"{name} must contain only real 0/1 values")
    if not np.all((arr == 0) | (arr == 1)):
        raise ValueError(f"{name} must contain only 0/1 values")
    return arr.astype(np.float64, copy=False)


def paired(a, b, seed=6801):
    aa = np.asarray(a)
    bb = np.asarray(b)
    if aa.shape != bb.shape:
        raise ValueError("a and b must have the same shape")

    a_f = _as_binary_float_matrix(aa, "a")
    b_f = _as_binary_float_matrix(bb, "b")

    a_scenario = a_f.mean(axis=0)
    b_scenario = b_f.mean(axis=0)
    diff_scenario = a_scenario - b_scenario
    n_scenarios = diff_scenario.shape[0]

    mean_a = float(a_scenario.mean())
    mean_b = float(b_scenario.mean())
    delta = float(mean_a - mean_b)
    by_seed = [
        float(a_f[s].mean() - b_f[s].mean())
        for s in range(3)
    ]

    rng = np.random.default_rng(seed)
    boot = np.empty(_BOOTSTRAP_REPS, dtype=np.float64)
    start = 0
    while start < _BOOTSTRAP_REPS:
        size = min(_BOOTSTRAP_BLOCK_SIZE, _BOOTSTRAP_REPS - start)
        indices = rng.integers(0, n_scenarios, size=(size, n_scenarios))
        boot[start:start + size] = diff_scenario[indices].mean(axis=1)
        start += size

    alpha = 1.0 - _CONFIDENCE
    lo, hi = np.quantile(boot, [alpha / 2.0, 1.0 - alpha / 2.0])

    return {
        "mean_a": mean_a,
        "mean_b": mean_b,
        "delta": delta,
        "lo": float(lo),
        "hi": float(hi),
        "by_seed": by_seed,
    }


def selftest():
    a = np.array(
        [
            [0, 1, 1, 0, 1],
            [1, 1, 0, 0, 1],
            [0, 0, 1, 1, 1],
        ],
        dtype=np.uint8,
    )

    # Equal arms.
    eq = paired(a, a)
    assert eq["mean_a"] == eq["mean_b"]
    assert eq["delta"] == 0.0
    assert eq["lo"] == 0.0
    assert eq["hi"] == 0.0
    assert len(eq["by_seed"]) == 3
    assert all(v == 0.0 for v in eq["by_seed"])

    # Opposite arms.
    b = 1 - a
    opp = paired(a, b)
    assert np.isclose(opp["mean_a"] + opp["mean_b"], 1.0)
    assert np.isclose(opp["delta"], 2.0 * opp["mean_a"] - 1.0)
    assert np.isclose(opp["delta"], opp["mean_a"] - opp["mean_b"])
    assert opp["lo"] <= opp["delta"] <= opp["hi"]
    assert np.allclose(
        opp["by_seed"],
        [2.0 * float(a[s].mean()) - 1.0 for s in range(3)],
    )

    swapped = paired(b, a)
    assert np.isclose(swapped["delta"], -opp["delta"])
    assert np.isclose(swapped["lo"], -opp["hi"])
    assert np.isclose(swapped["hi"], -opp["lo"])

    # Singleton scenario.
    single_a = np.array([[1], [0], [1]], dtype=np.uint8)
    single_b = np.array([[0], [0], [1]], dtype=np.uint8)
    one = paired(single_a, single_b)
    assert np.isclose(one["mean_a"], 2.0 / 3.0)
    assert np.isclose(one["mean_b"], 1.0 / 3.0)
    assert np.isclose(one["delta"], 1.0 / 3.0)
    assert np.isclose(one["lo"], one["delta"])
    assert np.isclose(one["hi"], one["delta"])
    assert np.allclose(one["by_seed"], [1.0, 0.0, 0.0])

    # Invalid inputs.
    def raises_value_error(fn):
        try:
            fn()
        except ValueError:
            return True
        return False

    assert raises_value_error(lambda: paired(a, b[:, :-1]))
    assert raises_value_error(
        lambda: paired(
            np.empty((3, 0), dtype=np.uint8),
            np.empty((3, 0), dtype=np.uint8),
        )
    )
    bad = a.copy()
    bad[0, 0] = 2
    assert raises_value_error(lambda: paired(bad, b))

    print("selftest passed: equal, opposite, singleton, input validation")
    return True
