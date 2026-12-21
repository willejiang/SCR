"""Post hoc v74 matched replay. Run here after checking archived weights."""
import numpy as np
from evaluate import load, make, pack, play, seeds

def audit():
    x, o, g = pack(make("test", 256, 512, 741031, "dense"), "cpu")
    saved = np.load("paired.npz")
    paths = {}
    for mode in ("normal", "nohist"):
        rows = []
        for s in seeds:
            pred, _ = play(load("history", s), x, o, mode)
            correct = (pred == g.numpy()).all(-1)
            for t in (256, 512):
                assert np.array_equal(correct[t], saved[f"history_{s}_test_dense_{mode}_{t}"])
            rows.append(correct)
        paths[mode] = np.concatenate(rows, 1)
    a, b = paths.values()
    print("step,on,off,on_only,off_only,on_entire_path,off_entire_path")
    for t in range(0, 513, 32):
        print(t, a[t].sum(), b[t].sum(), (a[t]&~b[t]).sum(), (b[t]&~a[t]).sum(),
              a[:t+1].all(0).sum(), b[:t+1].all(0).sum(), sep=",")

if __name__ == "__main__":
    audit()
