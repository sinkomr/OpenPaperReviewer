# Phase 5: Methods deep-dive

## Topic 1: Hall decomposition

**What the paper does.** Fits ρyx/M against H/M at 3–5 T and subtracts R0H + RS·4πM down to zero field (p.8, Fig. 3b).

**What standard practice requires.** The subtraction is valid only if the anomalous term is a fixed multiple of M in every state crossed; where it is not, a false topological signal can result [C-002].

**Assessment.** Gap. Compensation data on Cr-doped TbMn6Sn6 show an anomalous Hall effect that does not follow net M [C-001]. The paper's own 50 K values give a much larger ρyx/M than at 180 K. No uncertainties, demagnetization treatment, symmetrization or field history are given. Sound: the fit window lies above saturation at 170–190 K, and the residual there is flat at zero, as a fit with two parameters should leave it only if the slope is also right.

**Claims affected.** D-01, D-03, D-04, D-09, D-10, E-01, E-04.

**What would close it.** A sublattice-resolved anomalous term; a test of proportionality where chirality is excluded; ρT over a range of fit windows with error bars.

## Topic 2: Nernst measurement and its decomposition

**What the paper does.** Custom puck, type-E thermocouples, Keithley 2182A; same three-term fit (pp. 4, 10; Fig. 4).

**What standard practice requires.** The anomalous Nernst and Hall conductivities are linked by a Mott relation involving an energy derivative, not a shared proportionality to M [C-014].

**Assessment.** Gap. Syx at 5 T differs between Fig. 2b and Figs. 4a,b by about 1 µV/K at 180 K, more than twice ST. The thermocouples are called calibrated; no gradient value or calibration detail is given. The printed Mott relation omits the Sxx term. Sound: the field sweeps are shown raw, with low noise.

**Claims affected.** C-05, D-08, D-09, D-10.

**What would close it.** Reconcile the two datasets; report ΔT, thermometer calibration and symmetrization; decompose the measured tensors.

## Topic 3: Neutron diffraction

**What the paper does.** WAND² maps and order parameters, FullProf refinement (p.5, Fig. 5).

**What standard practice requires.** Long-period textures need small-angle or high-resolution measurements; WAND² is a medium-resolution wide-angle instrument [C-013].

**Assessment.** Sound for the zero-field order parameters and the existence of the reorientation window. Gap for excluding noncoplanar textures: the estimate in B-07 puts the relevant period near 27 nm (Δq ≈ 0.02 Å⁻¹). Moments, fit quality and a two-phase model are not in the main text. A 200 K structure is shown without a listed data set.

**Claims affected.** B-01, B-03, B-05, B-06, B-07.

**What would close it.** SANS or Lorentz TEM on this crystal; refinement tables; a coexistence model.

## Topic 4: Consistency between techniques

**What the paper does.** Relates magnetization, MR, Hall, Nernst and neutron data on one crystal.

**What standard practice requires.** Matching temperatures and fields, one value per quantity.

**Assessment.** Sound: transition temperatures agree between Figs. 1 and 5, and MR steps (Fig. 2c,d) match M(H) (Fig. 1c). Gap: Figs. 2b against 4 (Nernst); text against Figs. 2b and 3 (ρyx maximum, THE window); panel 1d cited for 1c.

**Claims affected.** C-02, C-04, C-05, D-06.

**What would close it.** Correct the text and reconcile the Nernst data.

## Topic 5: Sample, supplement and availability

**What the paper does.** One crystal for all measurements; EDX in Table S1 (pp. 4–5). No data or code statement.

**What standard practice requires.** Composition with uncertainty, sample dimensions, accessible supplement and data.

**Assessment.** Gap: supplement not available with the arXiv version; no dimensions; no data statement. Using one crystal throughout is a sound choice for a composition-sensitive system, though it leaves reproducibility across crystals untested.

**Claims affected.** A-01, B-03, B-06, C-03, D-02.

**What would close it.** Attach the supplement to the preprint and deposit the field sweeps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 5 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 1 |
| P-3 | Uncertainties on headline numbers | departs | D-04, D-09 |
| P-4 | Thermal calibration | not enough detail to tell | Topic 2 |
| P-5 | Absence where effect should vanish | departs | D-06, E-01, E-03 |
| P-6 | Alternatives tested | departs | D-10, E-04 |
| P-7 | Robust to processing | not enough detail to tell | D-02 |
| P-8 | Raw data shown | complies | Figs. 3a, 4a |
| P-9 | Independent support | departs | D-03, D-10 |
| P-10 | Conclusions match results | departs | E-01, E-05 |
| P-11 | Values against earlier ones | complies | D-05, C-06 |
| P-12 | Same values everywhere | departs | C-04, C-05, D-06, B-05 |
| P-13 | Figures match text and units | departs | C-02, D-04 |
| P-14 | Separate data in separate panels | complies | Figs. 1–4 |
| P-15 | Crystals and repeatability | departs | Topic 5 |
| P-16 | Scatter fits noise | not enough detail to tell | D-11, C-01 |
| P-17 | AHE ∝ M shown | departs | Topic 1 |
| P-18 | M and ρ matched | not enough detail to tell | Topic 1 |
| P-19 | Nernst basis with both terms | departs | D-08, Topic 2 |
| P-20 | Neutron sensitivity to textures | departs | B-07 |
| P-21 | Moments, fit quality, coexistence | not enough detail to tell | B-01, B-03 |

## Effect on verdicts

No verdict changed.
