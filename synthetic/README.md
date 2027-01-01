# Synthetic stress test: sampling unit matters

**Generated data only. Never a re-creation of Sert et al.'s observations or proof of their analytical choices.** Their NMJ morphology methods describe repeated junctions within mice. Here we choose a simplified balanced setting: 3 animals per group, 20 measurements per animal, no true group difference, independent normally distributed mouse and measurement errors. The correlation (ICC) is swept from 0 to 0.75. Actual within-mouse correlation is unknown.

For a mouse's mean of m observations, if each observation has variance σ² and within-mouse pairwise correlation ρ, its variance is σ²[1+(m−1)ρ]/m. This results from summing m variances and m(m−1) covariances in the variance of the sum, dividing by m². Comparing to independent observations gives the design effect 1+(m−1)ρ. This algebra is not a fitted model.

We simulate 5,000 experiments per setting. Two-sided Welch tests compare either individual junctions (incorrect unit under dependence) or animal means; a separate exact two-sided label permutation uses the six animal means and assumes exchangeability under a sharp null. With three animals per arm the 20 equal-sized allocations allow a smallest two-sided p-value of 2/20 = 0.10, because exchanging both group labels reverses the sign. That is a property of this particular exact test, NOT a bound on an ANOVA, a parametric test, or every possible design.

| Assumed ICC | Design effect | Naive junction Welch rejection | Animal mean Welch rejection |
|---:|---:|---:|---:|
| 0 | 1.00 | 4.32% | 3.40% |
| 0.05 | 1.95 | 16.24% | 3.60% |
| 0.10 | 2.90 | 25.98% | 3.60% |
| 0.25 | 5.75 | 43.42% | 3.40% |
| 0.50 | 10.50 | 58.30% | 3.24% |
| 0.75 | 15.25 | 67.14% | 3.70% |

Exact six-animal permutation produced zero rejections at 0.05 in this discrete example. The above results are seed-specific simulated rejection proportions; they are not error rates of the paper. Welch tests on small groups can be conservative.

Run with Python 3.12:

```sh
python -m pip install -r requirements-dev.txt
cd synthetic
python sampling.py
python -m unittest -v
```

The JSON records the seed and all assumptions; nothing comes from the original paper's unpublished measurements.
