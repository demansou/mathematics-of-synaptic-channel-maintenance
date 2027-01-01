"""Synthetic calibration of within-animal dependence; not reconstructed biology."""
import itertools
import json
from pathlib import Path
import numpy as np
from scipy.stats import ttest_ind

SEED = 20261231

def exact_pvalues(y: np.ndarray, n: int) -> np.ndarray:
    """Two-sided complete randomization test on animal-level means.
    y: trials by (2*n) animal means; labels are first n vs last n.
    Assumes exchangeable animal labels under the sharp null.
    """
    assignments = list(itertools.combinations(range(2*n), n))
    weights = np.full((len(assignments), 2*n), -1.0/n)
    for k, idx in enumerate(assignments):
        weights[k, list(idx)] = 1.0/n
    observed = np.abs(y[:, :n].mean(1) - y[:, n:].mean(1))
    all_effects = np.abs(y @ weights.T)
    return np.mean(all_effects >= observed[:, None] - 1e-12, axis=1)

def trial(n=3, m=20, icc=0.0, runs=5000, seed=SEED, effect=0.0):
    if not (0 <= icc < 1):
        raise ValueError("ICC must be in [0,1)")
    rng = np.random.default_rng(seed)
    b = rng.normal(0, np.sqrt(icc), (runs, 2*n, 1))
    e = rng.normal(0, np.sqrt(1-icc), (runs, 2*n,m))
    y = b + e
    y[:, n:, :] += effect
    naive = ttest_ind(y[:, :n, :].reshape(runs,n*m), y[:, n:, :].reshape(runs,n*m),
                      equal_var=False, axis=1).pvalue
    animal = y.mean(2)
    clustered = ttest_ind(animal[:, :n],animal[:, n:],equal_var=False,axis=1).pvalue
    exact = exact_pvalues(animal,n)
    return dict(n_animals_per_group=n,n_measurements_per_animal=m,icc=icc,synthetic_runs=runs,
                true_group_effect=effect,design_effect=1+(m-1)*icc,
                naive_welch_reject=float(np.mean(naive<.05)),
                mouse_mean_welch_reject=float(np.mean(clustered<.05)),
                exact_animal_permutation_reject=float(np.mean(exact<.05)),
                min_permutation_p=float(exact.min()))

if __name__ == "__main__":
    output={"data_class":"SYNTHETIC ONLY; not measurements from Sert et al.",
            "model":"Y_gij = effect_g + animal_random_intercept_i + within_animal_error_ij",
            "seed":SEED,"alpha":0.05,
            "rows":[trial(icc=r,seed=SEED+i) for i,r in enumerate([0,.05,.1,.25,.5,.75])]}
    out=Path(__file__).with_name("results.json")
    out.write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps(output,indent=2))
