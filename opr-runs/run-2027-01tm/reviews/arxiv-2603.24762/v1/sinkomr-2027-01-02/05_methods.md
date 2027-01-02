# Methods deep-dive

## Topic 1: Samples, reproducibility and controls

**What the paper does.** CVT crystals, x = 0.1-0.35 (p. 4); states that repeated measurements were made (p. 5); pristine values come from ref. [54].

**What standard practice requires.** Several crystals per composition with their spread, and an x = 0 control from the same campaign.

**Assessment.** Gap. No spread is shown. The same composition differs by about a factor of two between figures, and reported GdPS crystals span 31-208 mΩ cm at 2 K [C-001]. Air sensitivity of Se-rich crystals is stated, which is a useful disclosure.

**Claims affected.** A-03, B-02, B-05, C-04, D-05, E-02.

**What would close it.** A per-crystal table, including x = 0.

## Topic 2: Structure and composition

**What the paper does.** Single-crystal XRD (Table 1), powder XRD and EDS (supplement).

**What standard practice requires.** R factors, occupancies, uncertainties and deposited structure files.

**Assessment.** Partly sound. The coordinates give a clear chain-to-dimer difference (recomputed, A-05). Gap: no refinement statistics; the third composition label in Table 1 reads x = 0.65; S and Se occupancies are absent.

**Claims affected.** A-02, A-04.

**What would close it.** CIF files and measured EDS values.

## Topic 3: Magnetotransport and the gap

**What the paper does.** ρ(T) to 9 T, ρ(H) to 31 T, normalised MR.

**What standard practice requires.** An activation or hopping analysis, or a spectroscopic gap, before a gap change is claimed; Hall data for carrier density; ρ(T) at the fields where a transition is discussed.

**Assessment.** The raw ρ curves are shown, which is sound and lets a reader check the trends. Gap: no gap, Hall or high-field ρ(T) data. Apparent 50-300 K slopes (25 meV at x = 0.25, 20 meV at x = 0.35) do not order with x.

**Claims affected.** B-03, B-05, C-03, C-04, C-07, C-08.

**What would close it.** Hall effect, gap measurement, ρ(T) at 20-30 T.

## Topic 4: Magnetometry and demagnetization

**What the paper does.** χ(T), M(H) and M(θ) per gram; no crystal dimensions.

**What standard practice requires.** Correction or bound of shape demagnetization before assigning anisotropy of a few per cent to composition [C-001; C-012, not opened].

**Assessment.** Gap. A thin plate gives M_ab/M_c up to 1 + 4πχv, about 1.09-1.14 here, and saturation-field differences up to 4πMs ≈ 1.3 T. Both are comparable to the effects reported, although x = 0.25 exceeds both bounds. The absolute magnetization also differs between compositions by up to about 50-60%.

**Claims affected.** D-05, E-02, E-05, E-09, E-10, E-11.

**What would close it.** Dimensions, masses, corrected data on matched shapes.

## Topic 5: Data processing

**What the paper does.** MR normalised to zero field; M(θ) normalised to M(0°); anisotropy index (max - min)/average of MR.

**What standard practice requires.** Processing that does not hide the effect tested.

**Assessment.** The normalisations are stated. Gap: MR is bounded at -1, so orientation differences of a factor of two in ρ at high MR change it by about 0.01. Low-x "isotropy" depends on this. The polarization-field criterion is not stated.

**Claims affected.** E-03, E-07, E-09.

**What would close it.** ρ_ab/ρ_c versus field; stated criterion.

## Topic 6: Uncertainty, statistics and availability

**What the paper does.** No uncertainties on TN, fields, ratios or anisotropy; no data statement.

**What standard practice requires.** Uncertainties on compared values [C-016, not opened]; data availability [C-017, not opened].

**Assessment.** Gap. Most trends are large compared with reading error, but TN steps and field differences are not.

**Claims affected.** D-03, E-09.

**What would close it.** Uncertainties and deposited curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | E-08, E-09 |
| P-3 | Same samples everywhere | departs | A-02; Topic 2 |
| P-4 | Numbers recomputable | departs | B-03, C-01, E-09 |
| P-5 | Figures match text | departs | B-03, D-02, E-03 |
| P-6 | Separate panels differ | complies | Figs. 2, 4, 5 show distinct data |
| P-7 | Same-batch control | departs | Topic 1 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 1 |
| P-9 | Alternatives tested | departs | Topics 3, 4 |
| P-10 | Evidence proportionate | departs | C-04, E-11 |
| P-11 | Independent lines | departs | B-05 |
| P-12 | Conclusions matched | departs | C-03 |
| P-13 | Values beyond limits | complies | no value exceeds 7 μB per Gd |
| P-14 | Processing described | complies | Topic 5; fields excepted under P-2 |
| P-15 | Unprocessed data | complies | Figs. 4, 5 show ρ; M(θ) raw not shown |
| P-16 | Robust to processing | departs | E-03; Topic 5 |
| P-17 | Number of crystals | departs | Topic 1 |
| P-18 | Effect sizes with uncertainty | departs | Topic 6 |
| P-19 | Selection disclosed | departs | Topic 1 |
| P-20 | Scatter plausible | complies | dense traces with visible noise at high ρ |
| P-21 | Uncertainties stated | departs | Topic 6 |
| P-22 | Uncertainties propagated | departs | Topic 6 |
| P-23 | Calibration described | not enough detail to tell | Topic 4 |
| P-24 | Gap extracted | departs | B-05 |
| P-25 | WAL regime | departs | C-08 |
| P-26 | Demagnetization bounded | departs | Topic 4 |
| P-27 | R factors, occupancy | departs | Topic 2 |
| P-28 | Per-Gd consistency | departs | D-05 |

## Effect on verdicts

No verdict changed.
