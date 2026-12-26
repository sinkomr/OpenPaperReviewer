# Methods deep-dive

## Topic 1: 17O site assignment and simulation

**What the paper does.** Separates three lines by pulse conditions and simulates quadrupole patterns (Fig. 1, Table I).

**What standard practice requires.** Fits with stated parameters and uncertainties.

**Assessment.** Sound in identifying the lines; gap in the fit detail (broadenings, high-frequency excess, intensity corrections).

**Claims affected.** A-02, A-03, A-04.

**What would close it.** Residual plots and relaxation-corrected intensities.

## Topic 2: Knight shift as a measure of susceptibility

**What the paper does.** Reads K at one temperature above TSDW and compares sites and compounds (Sec. B).

**What standard practice requires.** K–χ analysis separating coupling, spin susceptibility and offset, as in ref. 25 [C-004].

**Assessment.** Gap. No hyperfine coupling, no K(T) above TSDW, orbital term borrowed.

**Claims affected.** B-02, B-03, B-05, B-06, B-07, B-09.

**What would close it.** K(T) and χ(T) on the same sample, or calculated hyperfine tensors.

## Topic 3: Fields at O and La for the candidate structures

**What the paper does.** Symmetry arguments for the planar sites, dipolar numbers for La(1), no calculation at O(1) (Secs. C, D).

**Check made for this review (calculation).** Point dipoles, B = (µ0/4π)[3(m·r̂)r̂ − m]/r³, summed over one bilayer out to 25 in-plane spacings; a_t = 3.83 Å, Ni at z = ±1.98 Å, O(1) and La(1) at z = 0; M = 0.5 µB along a; single spin-spinless stripe q = (π/2, π/2). Transferred fields, neighbouring bilayers and bond bending are neglected.

| Stacking | La(1) | O(1) |
|---|---|---|
| antiparallel | 0 | 0 |
| parallel (FM) | 54 mT on half | 98 mT on half |
| slipped | 27 mT on all | 49 mT on all |
| canted component along b, per unit sin θ | 65 mT on half | 145 mT on half, 0 on half |
| canted component along c, per unit sin θ | 10 mT on half | 243 mT on half, 0 on half |

With b-axis canting, 11 mT at La(1) needs sin θ = 0.17 (θ ≈ 9.8°), giving 25 mT at half the O(1) sites. A canting sign alternating with the tilt pattern leaves the same zeros. A large-tiny stripe gives the second half a field proportional to the tiny moment. Sensitivity: the zeros follow from symmetry; magnitudes scale with M.

**Assessment.** The exclusions of parallel and slipped stacking are sound. The canted scenario is not: half the O(1) sites should stay narrow, and its La(1) field should switch on at TA.

**Claims affected.** C-07, D-05, D-06, D-07, D-08.

**What would close it.** Simulated spectra of each candidate at O(1) and La(1).

## Topic 4: Intensities and line loss

**What the paper does.** Assigns intensity weights by hand (Fig. 2c) and reads a line loss as broadening (Sec. D).

**What standard practice requires.** Unverified judgement: T2-corrected integrated intensity to separate broadening from wipe-out.

**Assessment.** Gap. The O(2) weights are half the site count, and the fate of the O(1) weight is not shown.

**Claims affected.** C-04, D-01, D-03.

**What would close it.** Integrated, relaxation-corrected intensity against temperature.

## Topic 5: Sample

**What the paper does.** One polycrystalline sample, checked by an unshown NQR spectrum (Sec. 2).

**What standard practice requires.** δ, phase purity and enrichment after exchange.

**Assessment.** Gap. Ref. 16 finds vacancy-related La sites in the parent material [C-002]; inner-apical vacancies bear directly on O(1) and on singlets.

**Claims affected.** A-01.

**What would close it.** Diffraction, thermogravimetry and La(2)-NQR after the anneal.

## Topic 6: Availability and uncertainties

**What the paper does.** No data statement; no uncertainties on K, νQ, Hint or intensities.

**What standard practice requires.** Stated uncertainties and accessible data.

**Assessment.** Gap, mostly not decisive. The plotted spectra are vector data points, which allowed widths to be re-read for this review.

**Claims affected.** B-01, C-02, D-04.

**What would close it.** Deposited spectra and fit parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and method availability | departs | Topic 6 |
| P-2 | uncertainties | departs | Topic 6 |
| P-3 | frequency reference | complies | claim B-01 |
| P-4 | control comparisons | departs | claim B-03; 160 K spectra serve for order |
| P-5 | alternatives tested | departs | claims B-05, D-03 |
| P-6 | processing described | departs | Topics 1, 4 |
| P-7 | robustness to pulse conditions | not enough detail to tell | claim D-01 |
| P-8 | conclusions match results | departs | claims B-06, E-05 |
| P-9 | independent evidence | complies for stripe order; departs for singlet and canting | claims C-05, D-07 |
| P-10 | consistency | departs | claims C-04, D-09 |
| P-11 | number of samples | complies | 00_extraction.md |
| P-12 | coupling versus susceptibility | departs | Topic 2 |
| P-13 | fields at every site | departs | Topic 3 |
| P-14 | broadening versus wipe-out | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
