# Methods deep-dive

## Topic 1: Probe, sampling and projection
**What the paper does.** 9 keV zone-plate focus, 51 × 58 nm; 70 nm steps; three reflections at incidence 36.7° and "~90°" (pp. 4–7).
**What standard practice requires.** Resolution stated per direction from probe, step, footprint and beam inclination; typical SXDM resolution is 200–800 nm [C-001]; inclination averages laterally [C-002].
**Assessment.** Sound: small probe, ptychographic characterisation, continuous scanning. Gap: 65 nm is not reachable with a 70 nm step; (-2 4 12) at about 95° projects about 0.5 µm across the walls (derivation in A-03).
**Claims affected.** A-02, A-03, C-01.
**What would close it.** Measured edge response per reflection; state the diffractometer geometry.

## Topic 2: Three-reflection strain reconstruction
**What the paper does.** Gaussian fits of 1D projections, Eqs. (1)–(3), alignment on wall diffuse scattering, angular correction forcing average hexagonal symmetry, matrix-average reference, polar decomposition (pp. 7–9).
**What standard practice requires.** Matched coordinates [C-002], a noise floor, stated corrections.
**Assessment.** Sound: the algebra is correct, three non-coplanar reflections determine the full tensor, and the reference is internal. Gap: no uncertainties, registration accuracy or correction magnitudes; the average-symmetry correction also fixes some average strain and shear by assumption; a single-Gaussian fit may fail where the beam straddles a wall.
**Claims affected.** A-04, A-05, A-07, C-01.
**What would close it.** Release raw data and code settings; show patterns and fits across a wall; repeat maps.

## Topic 3: Radiation effects and measurement order
**What the paper does.** About 11 h of 5D scanning; before and after (3 0 12) overview maps (pp. 13–14).
**What standard practice requires.** Show the sample is stable over the series, or bound the change (judgement, no verified benchmark).
**Assessment.** Sound: the before/after comparison with unexposed stripes is an effective control and the paper reports the change. Gap: the change (about 2×10⁻⁵) is as large as the reported strains and is not carried into Figs. 2 and 3.
**Claims affected.** A-07, B-01, C-01, C-04.
**What would close it.** Low-dose series, interleaved reflections, dose dependence.

## Topic 4: Mechanical and physical consistency
**What the paper does.** Interprets components one at a time (pp. 9–13).
**What standard practice requires.** Compare with compatibility or a forward elastic-piezoelectric model (judgement and textbook elasticity).
**Assessment.** Gap: the εyy step is inadmissible; the ωzx ramp is not domain-specific; the field formula omits the reversal factor of 2 and clamping. The paper mentions finite-element work that was not supplied.
**Claims affected.** B-02, B-03, B-08, D-01, D-04.
**What would close it.** Coupled finite-element model compared component by component.

## Topic 5: Replication, uncertainty and availability
**What the paper does.** One crystal, one domain, two walls, one series; no error bars; no data statement.
**Assessment.** Gap: conclusions about walls in the material, and in ferroelectrics generally, rest on two walls.
**Claims affected.** C-03, C-04, C-05, F-03.
**What would close it.** Several walls and crystals, uncertainties, data deposit.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties stated and propagated | departs | A-04, D-01 |
| P-3 | Control measurements | departs | E-01, B-08 |
| P-4 | Alternatives tested | departs | C-01, C-04 |
| P-5 | Corrections and alignment described | not enough detail to tell | A-05, Topic 2 |
| P-6 | Conclusions match results | departs | C-05 |
| P-7 | Text, figures, units agree | departs | B-05, B-09 |
| P-8 | Replication | departs | Topic 5 |
| P-9 | Resolution consistent with geometry | departs | A-02 |
| P-10 | Beam inclination accounted for | departs | A-03 |
| P-11 | Registration accuracy | not enough detail to tell | A-05 |
| P-12 | Sample stable over series | departs | Topic 3 |
| P-13 | Strains mechanically admissible | departs | B-03 |

## Effect on verdicts
No verdict changed.
