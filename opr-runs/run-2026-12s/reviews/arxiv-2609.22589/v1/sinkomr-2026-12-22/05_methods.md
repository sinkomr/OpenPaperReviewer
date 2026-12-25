# Methods deep-dive

## Topic 1: XRMS geometry and moment direction

**What the paper does.** σ-incident resonant scattering at Tb L3; a null scan at (0,0.3,5.5) with [010] in the scattering plane (Fig. 1b). Azimuths for Fig. 1a and 1c–f are not stated.

**What standard practice requires.** The amplitude depends on each moment component relative to the beam directions [C-009]; direction is fixed by the azimuth dependence, or by showing a reflection appear and vanish [C-002].

**Assessment.** Gap. The single null is uninformative as shown.

**Claims affected.** B-01, B-06.

**What would close it.** An azimuth scan with the reference vector stated.

## Topic 2: Representation analysis and structure factors

**What the paper does.** Decomposes P4/nmm, q = (0.3,0,0.5), and assigns m ∥ b to Γ2 and Γ4 (p. 4).

**What standard practice requires.** Basis vectors listed and consistent with the site symmetry [C-001].

**Assessment.** Gap: the labels contradict the decomposition (B-05). The calculated intensities themselves are reproduced by the physical model.

**Recomputation (reviewer's calculation).** I ∝ |1 ± exp(2πi(G/2 + L(1−2z)))|² × P / sin2θ, with G the integer part of H for the nearest ±k arm, z = 0.239–0.24, and P = (k̂′·m̂)² for XRMS or f(Q)²(1−(Q̂·m̂)²) for neutrons (Tb3+ dipole form factor; re-run in verification with tabulated coefficients from the periodictable library, same results), one fitted scale. a = 3.8818 Å, c = 9.8671 Å from [C-001]; wavelengths 1.649 Å and 2.359 Å.

- XRMS, L = 3.5, 4.5, 5.5 (observed 3.6, 0.67, 2.65): ++ with m ∥ a or b gives about 3.6, 0.9, 2.5 for any of the azimuths tried; +− puts the maximum at 4.5, unlike the plotted Γ2 curve (maximum at 5.5), whose basis is not given.
- Neutron rms fractional misfit: b,++ 0.17; b,+− 0.31; c,++ 0.39; a,++ 0.56 (z = 0.2394 and the cell above); with z = 0.23 b,++ gives 0.21 and reproduces the paper's model values to about 8%.

**Claims affected.** B-02, B-03, B-05, C-02, C-04.

**What would close it.** Publish basis vectors and a refinement.

## Topic 3: Neutron intensities

**What the paper does.** Four θ–2θ peaks, one model (Fig. 2).

**What standard practice requires.** Corrections, scale, R factor, alternatives compared [C-001].

**Assessment.** Gap in reporting; the data still discriminate (Topic 2).

**Claims affected.** C-02, C-04.

**What would close it.** A refinement table.

## Topic 4: Lattice parameters and fitting

**What the paper does.** Lorentzian fits of (0,0,4) and (2,0,4); ratios to undefined a0, b0 (Fig. 3).

**What standard practice requires.** A line shape that fits, point-to-point uncertainties and a control for splitting [C-002].

**Assessment.** Gap. The 300 K (0,0,4) fit visibly misses the data; the inset error bars exceed the variation; a0, b0 and the values in Å are not given; only one reflection shows splitting.

**Claims affected.** D-02, D-04, D-05, D-06.

**What would close it.** Better line shape, (2,2,L) control, values in Å.

## Topic 5: Consistency between measurements

**What the paper does.** TN from XRMS and neutrons agree (Figs. 1c, 2e); lattice data come from a different cryostat.

**What standard practice requires.** Common thermometry, or a stated offset, when onsets are compared.

**Assessment.** Sound for the two magnetic probes; gap for lattice against magnetism.

**Claims affected.** D-05, D-06.

**What would close it.** One run measuring both.

## Topic 6: Samples and availability

**What the paper does.** Growth recipe given; characterization asserted; no data statement.

**What standard practice requires.** Data for the measured batch and a data statement.

**Assessment.** Gap.

**Claims affected.** A-06.

**What would close it.** Show ρ(T), χ(T), XRD and deposit data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis available | departs | Topic 6 |
| P-2 | uncertainties and calibration | departs | C-02, D-04 |
| P-3 | controls and alternatives | departs | B-01, D-02 |
| P-4 | fitting choices and robustness | departs | Topic 4 |
| P-5 | conclusions matched to evidence | departs | F-02 to F-05 |
| P-6 | text matches figures | departs | D-05, D-09, A-03 |
| P-7 | sample number and scatter | not enough detail to tell | D-04; A-06 |
| P-8 | XRMS azimuth | departs | Topic 1 |
| P-9 | basis vectors and symmetry | departs | B-05 |
| P-10 | neutron model comparison | departs | Topic 3 |
| P-11 | intrinsic splitting | departs | D-02 |

## Effect on verdicts

The deep-dive changed no verdict. Phase 7 changed D-08 (verdict) and B-05 and D-09 (severity).
