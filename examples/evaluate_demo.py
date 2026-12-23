"""Score the precomputed CF-CCR prediction on a synthetic cube."""

from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1]


def load_example():
    """Return corresponding source, target and predicted positions."""
    with np.load(ROOT / "data" / "labels.npz", allow_pickle=False) as data:
        source = data["source_markers"]
        target = data["target_markers"]
        pose = data["pose"]
    displacement = np.load(ROOT / "data" / "displacement.npy", allow_pickle=False)

    # Each target corresponds to one vertex. All positions share one frame.
    if not np.array_equal(pose, np.eye(4)):
        raise ValueError("This example requires an identity pose.")
    for name, values in [("source", source), ("target", target),
                         ("displacement", displacement)]:
        if values.shape != (729, 3) or not np.isfinite(values).all():
            raise ValueError(f"Expected 729 finite 3D vectors in {name}.")
    return source, target, source + displacement


def errors(positions, target):
    """Euclidean distance for each pair of corresponding 3D points."""
    return np.linalg.norm(positions - target, axis=1)


def summary(distances):
    """Mean and linearly interpolated 95th percentile over all points."""
    return distances.mean(), np.percentile(distances, 95, method="linear")


def main():
    source, target, predicted = load_example()
    print(f"Synthetic cube | {len(target)} targets | synthetic coordinate units")
    print(f"{'Positions':<24}{'Mean TRE':>13}{'P95 TRE':>13}")
    for label, points in [("Initial", source), ("CF-CCR (precomputed)", predicted)]:
        mean, p95 = summary(errors(points, target))
        print(f"{label:<24}{mean:>13.7f}{p95:>13.7f}")


if __name__ == "__main__":
    main()
