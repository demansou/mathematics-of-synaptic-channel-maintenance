# Conditional mathematics of postsynaptic sodium-channel maintenance

## Evidence boundary

Sert et al., *Journal of Physiology* 602, 1127–1145 (2024),
[DOI 10.1113/JP285894](https://doi.org/10.1113/JP285894), report lower
junctional Nav1.4 and AnkG immunofluorescence with age in muscle-specific
β1-spectrin conditional knockouts (Figure 6), without a significant
reduction in the corresponding whole-muscle immunoblots. The authors
report that muscle morphology and functional outcomes tested did not
show corresponding deterioration (Figure 5). The paper interprets these
findings as support for a maintenance role in the localized channel /
ankyrin complex. They are population measurements at sampled ages, not
longitudinal observation of individual junctions. The intensity protocol
normalizes to α-bungarotoxin (α-BTX) fluorescence, not an absolute count of
sodium channels. See [author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC10942750/).
The 2025 [correspondence](https://pmc.ncbi.nlm.nih.gov/articles/PMC12599393/)
also cautions against unqualified transfer to human spectrin biology.
This independent mathematical extension does not assess misconduct,
establish an animal-to-human mechanism, or prescribe treatment.

## 1. A bound on where the protein went

Define total quantity T, junctional quantity J, and all other quantity X
in **compatible calibrated abundance units**. Let r = J/A be the
observed ratio for a positive normalization denominator A. This supposes
linear assays and compatible scaling across tissue samples. A real
immunoblot and an averaged ratio over images do not automatically satisfy
this assumption, nor is absence of statistical significance proof of
unchanged total.

Then J = rA and X = T − rA. Suppose the ratio decreases r₁ < r₀ with
r₁ > 0. The exact condition for absolute junctional loss is

  J₁ < J₀  iff  A₁ < r₀A₀/r₁.

If T₁ = T₀, then X₁ − X₀ = J₀ − J₁. More generally, if total abundance
falls by no more than ε, i.e. T₁ ≥ T₀ − ε, then

  X₁ − X₀ ≥ J₀ − J₁ − ε.

Thus absolute redistribution follows only if junctional loss exceeds
a justified bound on whole-muscle loss. This is stronger than interpreting
a nonsignificant total comparison as equality; an equivalence interval
and a calibrated abundance measure are needed.

**Counterexample (fully synthetic, not paper data).** The same observations
r₀=1, r₁=1/2, T₀=T₁=2 admit two histories:

| History | A₀→A₁ | J₀→J₁ | X₀→X₁ |
|---|---|---|---|
| Fixed denominator | 1→1 | 1→1/2 | 1→3/2 |
| Changing denominator | 1→2 | 1→1 | 1→1 |

Exact ratio and total observations therefore need not identify
redistribution. This example does not suggest that the paper's
denominator actually doubled. To distinguish the histories, measure
or bound denominator changes; establish calibration, cell composition,
junction count and observation weights; quantify total and local
abundance on comparable scales with uncertainty.

## 2. A falsifiable constant-retention model for ages 1, 2 and 6 months

In a minimal discrete retention hypothesis, let J_t be a consistently
measured local pool at age t months. Assume

  J_(t+1) = q J_t + (1−q)L,   0 < q < 1,

where q is the retained fraction and L is the fixed asymptotic level.
Under these assumptions, J_t = L + (J₁−L) q^(t−1). This is a scalar
phenomenological model, not a validated molecular transport equation.

For a declining trajectory, define D₁=J₁−J₂>0 and D₄=J₂−J₆.
Canceling the unknown initial level and asymptote gives

  D₄ / D₁ = f(q) = q + q² + q³ + q⁴.

The polynomial f is strictly increasing on the nonnegative reals:
for q>p≥0, f(q)−f(p) equals (q−p) times
1+q+p+q²+qp+p²+q³+q²p+qp²+p³ > 0.
Its values at 0 and 1 are 0 and 4 respectively. Hence a ratio of
declines outside (0,4) excludes this simple strict-decay model. A ratio
inside (0,4) gives a unique q by continuity and monotonicity. Then

  L = (J₂−qJ₁)/(1−q).

Require L≥0 for a physical nonnegative asymptotic pool; for positive
J₁ this is equivalent to q≤J₂/J₁. Zero first decline is a separate
degenerate case; a later nonzero decline contradicts constant retention,
while two zero declines leave q unidentified. Cross-sectional group
means cannot determine single-junction kinetics. Three exact points are
only a calibration opportunity, not independent validation. Carry
uncertainty through the ratio, avoid interpreting a near-zero D₁,
and use a preregistered fourth age or independent direct turnover measure
to test the extrapolated trajectory. The model does not distinguish
influx, efflux, compensation or true abundance changes.

Synthetic demonstration: take J₁=1, L=1/4, q=1/2. Then
J₂=5/8 and J₆=35/128, giving D₄/D₁=15/16. This is exactly f(1/2).
The hypothetical J₃ prediction is 7/16. These values are mathematical
fixtures only, not extracted from Figure 6.

## 3. Functional reserve is not identified by a threshold endpoint

In a deliberately simple threshold model, an output is maintained if
the calibrated local pool J remains above a required level h.
For synthetic normalized values J₀=1, J₁=3/5 and h=1/2, both outputs
pass although the pool has fallen 40%. Thus even perfect equality of
binary endpoint outcomes cannot exclude a physiologically important
loss of reserve. The magnitude and threshold here are illustrations,
not estimates from Sert et al. Actual motor performance and CMAP
are graded, depend on multiple compartments and mechanisms, and are
not simply binary readouts of Nav1.4. A quantitative fatigue/challenge
response with channel abundance and known thresholds could address
this limitation; existing observations do not identify h.

## Proof audit

See [Spectrin.lean](../lean/Spectrin.lean) for exact real-arithmetic
proofs of the ratio bound, balance identity, variable-total lower bound,
normalization counterexample, decline-ratio identity, strict monotonicity,
uniqueness and range, and threshold counterexample. Existence via
continuity and biological model adequacy are not formalized. No biological
assumptions are inferred by a theorem prover.
