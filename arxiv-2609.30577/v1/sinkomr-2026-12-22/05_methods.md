# Phase 5: Methods deep-dive

## Topic 1: Reconstruction of the lattice model

**What the paper does.** Eqs. 1-6 define the compatibility coefficients; r_h and r are not printed.

**What standard practice requires.** Parameters sufficient to reproduce computed spectra (P-2).

**Assessment.** Gap, but recoverable. Solving Eq. 2 for the two bulk bar lengths of Table S1 gives r = 3.97 cm, r_h = 7.17 cm (ratio 1.80); the rounded values below are used, and 1.80 moves band edges and wall states by 3 rad/s or less. Bar lengths from Eq. 2 with r_h = 7.0 cm, r = 4.0 cm (r_h/r = 1.75) give 6.07 and 4.43 cm (Table S1: 6.10, 4.40) and wall bars 3.88 and 6.90 cm (Table S1: 3.75, 7.00). These values were chosen by the review and are not stated by the paper. Method: δ = ∂L/∂φ by finite differences of L^2 = (r_h/2)^2 + 2r^2[1 + cos(θu+θl)] ± r_h r (sin θu − sin θl); ω^2 = (k/m) λ(C^T C)/r^2 with equal masses and rotor inertia m r^2. One scale factor sqrt(k/m) = 140 s^-1 was fitted to the four band edges read from Fig. 2G.

Results:

| Quantity | Recomputed | Paper |
|---|---|---|
| Band edges, θ = π/3, δθ = 0.3 (rad/s) | 92.0, 125.2, 161.7, 182.6 | about 88, 127, 161, 184 (Fig. 2G) |
| w boundary | 0.143π | ±π/7 (Fig. 3) |
| Wall state, 39-node free chain (rad/s) | 138.6-138.9 | about 140 (Fig. 2H) |
| n boundary near π/2 at δθ = 0.05, 0.3, 0.6, 0.9 | 0.490π, 0.447π, 0.407π, 0.378π | Fig. S15A shows one near 0.45π at δθ = 0.3; text says none |

Wall placement. A single sign change of δθ along 39 alternating nodes leaves one wall bar with equal angles: either 6.9 cm or 3.9 cm. With the 6.9 cm bar the only interface state in the gap is at 138.9 rad/s. With the 3.9 cm bar there are two, at 138.6 and 158.0 rad/s. Free ends also give in-gap states at 135 or 153 rad/s, depending on the chain's first node. Fig. 2A and the inset of Fig. 6C appear to draw the short (3.9 cm) bar at the wall, but Fig. 2H shows only one interface state, near 140. Table S1 lists both bar types in the "interface region" and the paper does not say how they are arranged.

**Claims affected.** A-04, B-01, B-05, B-07, E-06.

**What would close it.** Print r_h, r, k, m and the node-by-node angles, or release the code.

## Topic 2: Frequency scale and model stiffness

**What the paper does.** Compares computed branches with data (Fig. 6E) without stating k^b.

**What standard practice requires.** Model inputs stated with their origin (P-4) [C-007].

**Assessment.** Gap. Order of magnitude from Table S1: k = E w t / L = 750e6 Pa × 0.0157 m × 0.00318 m / 0.061 m = 6.1e5 N/m. The computed frequency scale needs k = m (140 s^-1)^2 = 0.040 kg × 1.96e4 s^-2 = 7.8e2 N/m. Ratio about 780. With the nominal value the bands would lie a factor of about 28 higher, in the kHz range. The estimate assumes the reconstruction of Topic 1; joint clearance, screw compliance or out-of-plane bending may well set the effective stiffness, which the paper does not discuss.

**Claims affected.** E-02, E-03.

**What would close it.** A measured effective bond stiffness.

## Topic 3: Vibrometry and dispersion processing

**What the paper does.** Burst chirp 20-50 Hz, 2.8 s of a 4 s window, 2D-DFT, amplitude normalized to the maximum (p. 18).

**What standard practice requires.** Drive spectrum covering the targeted modes, stated processing, raw data for key results (P-7, P-8, P-15) [C-004].

**Assessment.** Gap. Conversions: 20 Hz = 125.7 rad/s; 88 rad/s = 14.0 Hz; 99 rad/s = 15.8 Hz. Frequency resolution is 1/4 s = 0.25 Hz = 1.6 rad/s, which would resolve the 21 rad/s offset between 139 and 160 rad/s. The two spectra of Fig. 6D are each normalized to 1, so their amplitudes cannot be compared. Fig. 6F is a smooth grayscale strip with no amplitude per node and no stated interpolation. Number of averages and repeats not stated. Sound: a full-chain scan with a space-time transform is an appropriate method, and the frequency resolution is adequate.

**Claims affected.** E-02, E-04, E-05, E-06, E-07.

**What would close it.** Drive spectrum, per-node complex amplitudes and raw time series.

## Topic 4: Controls and the zero-mode test

**What the paper does.** One specimen, one wall; hand actuation for the floppy mode.

**What standard practice requires.** A control where the effect is absent (P-5); a measurement that separates a topological end mode from the mechanism that constraint counting guarantees (P-18) [C-003].

**Assessment.** Gap. No δθ = 0 chain, no wall-free chain, no force data, video not available. The specimen is described as suspended free-free; Fig. 6A-C shows it lying along a flat bench top, and how it is supported is not described. Sound: bar widths were scaled with length (E-01), nodal mass was weighed and partitioned, and both ends were tried by hand.

**Claims affected.** E-03, E-04, E-08, E-09.

**What would close it.** Control specimen, support description, force-displacement data.

## Topic 5: Availability

**What the paper does.** The data, code and materials heading is empty.

**Assessment.** Gap (P-1).

**Claims affected.** A-05, E-08.

**What would close it.** Repository with data, code and Video S1.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Reproducible analysis | departs | Topics 1, 5; A-05 |
| P-3 | Uncertainties on headline values | departs | E-02; Topic 3 |
| P-4 | Model inputs calibrated | departs | Topic 2 |
| P-5 | Control specimen | departs | E-03; Topic 4 |
| P-6 | Alternatives tested | departs | E-04, E-06 |
| P-7 | Processing described | departs | Topic 3 |
| P-8 | Unprocessed data | departs | Topic 3 |
| P-9 | Tier-3 evidence | departs | C-02, C-03 |
| P-10 | Conclusions match results | departs | E-09, E-10, F-03 |
| P-11 | Same specimen and values | complies | 19 cells, 39 nodes, 160.1 rad/s consistent where given |
| P-12 | Numbers recompute | departs | E-07; E-01 complies; RMSE percentages consistent |
| P-13 | Figures and equations match text | departs | A-04, B-04, D-04, D-06 |
| P-14 | Repeats stated | departs | Topic 3 |
| P-15 | Drive band covers modes | departs | E-07 |
| P-16 | Gap state identified | departs | E-06; E-05 |
| P-17 | Invariant tied to protecting symmetry | departs | B-03 |
| P-18 | Zero mode versus counting | not enough detail to tell | E-08 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
