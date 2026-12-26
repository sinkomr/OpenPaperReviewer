# Reference [41]: Boynewicz, Thumann, Raizen (the earlier study that supplies the data)

**Why it is on the reading list.** High priority in Phase 1: data, calibration and method.

## 1. Record

Record check: matches by authors; the arXiv title is "Observation of Super-ballistic Brownian Motion in Liquid", the paper prints "... dynamics in liquid" and no identifier.
Notices on the source: none found.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2508.05031v3.
Version read: arXiv:2508.05031v3; no published version known.

## 3. What the source reports

- System: barium-titanate sphere (4200 ± 200 kg/m³, 6.8 ± 0.2 µm diameter) in acetone (0.32 mPa s, 790 kg/m³, 293 K), counter-propagating trap, 78 ± 4 µN/m.
- Method: 200 MS/s record averaged to 750 ns; six traces of 111,848 samples; Tikhonov inversion of the detector high-pass filter; calibration by fitting the equilibrium MSD; eighth-order finite-difference velocity; velocity SNR 12 dB.
- Regime: conditioning on velocity within 1 % of its standard deviation.
- Main results: short-time t^5/2 scaling and velocity-conditioned mean trajectories and fluctuations.
- Limitations stated: first data point set by the conditioned velocity and laser noise.

Supporting quotation: "With an eighth order finite difference, we estimate the velocity of the particle close to its true instantaneous velocity." (main text)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. III | experiment, calibration, analysis | D-01, D-02, D-03 |
| Sec. III, Eq. 25 | the conditioned mean trajectory | C-02 |
| Sec. III | velocity standard deviation 98 % of theory | E-01 |

## 5. Alignment

Same system and record. Differences: Eq. S12 there has +γx(0)B, while Eq. 25 here has -γB. Both have +γ√τf D, which in the root convention that makes B the Green function should be negative. The source gives 98 % once as a standard deviation and once as a variance. The source used a 1 % window, this paper "0.1Δv".

## 6. Citation verdict

Supports in part: it supplies data and method, but its expression for the propagator differs in sign from Eq. 25.

## 7. Consequence

C-02 (Contradicted, Minor).

Citation id in the citations table: C-001
