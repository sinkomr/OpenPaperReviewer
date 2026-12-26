# 05 Methods deep-dive

## Topic 1: Sample characterization

**What the paper does.** Powder XRD of "the synthesized sample" against a calculated dodecagonal profile (Fig. 1, Supplement), optical and SEM images, EDS on a representative grain (26 % Nb).

**What standard practice requires.** Phase, composition and single-grain character shown for the specimen measured (unverified judgement).

**Assessment.** Gap. The powder pattern and calculation are well documented, with profile parameters and Table S1 given. No diffraction or composition of the transport grain.

**Claims affected.** A-01, A-02.

**What would close it.** Single-grain diffraction and EDS on the measured crystal.

## Topic 2: Resistive critical fields and angle dependence

**What the paper does.** Four-probe R(H) at 26 angles, three criteria, plus an extrapolated set (Fig. 3); current perpendicular to H; temperature spread stated.

**What standard practice requires.** Criteria stated, several criteria compared, angle step fine near the cusp (unverified judgement).

**Assessment.** Sound for the measured fields: dense sampling near 90°, raw curves shown, three criteria, extrapolation disclosed. Gap: no residuals, no uncertainty on θ, no values at 36-79° for the extrapolated set.

**Claims affected.** B-01 to B-03 (supported), C-02.

**What would close it.** Residual comparison and intermediate angles.

## Topic 3: Surface-superconductivity identification

**What the paper does.** Angle-shape fit and current dependence.

**What standard practice requires.** A change of the surface or geometry that changes the signal (judgement; [19] quotes a copper-coated control from older work [C-006]); side faces considered, as they are in [19] and [24] [C-006][C-009]; heating excluded at higher current.

**Assessment.** Gap. No surface control; side faces not considered; 50 µA heating not addressed although 5 µA was chosen to avoid heating. A refit (claim C-02) shows the angle shape does not discriminate between Eqs. 2 and 3.

**Claims affected.** C-02, C-04, C-06, C-07, C-09.

**What would close it.** Surface-coating or reshaping experiment; I-V curves.

## Topic 4: H_c2(T) fits

**What the paper does.** WHH (Eq. 4) with α = 0 and a distributed-diffusivity model (Eqs. 5-6).

**What standard practice requires.** Fit inputs (slope, range, λ_SO) stated, parameters with uncertainties, competing models compared (unverified judgement).

**Assessment.** The data are dense (16 and 15 temperatures) and the excess over the orbital curve is robust. Gaps: slope and range unstated; Eq. 5 misprinted; w at its bound; no two-band comparison.

**Claims affected.** D-04, E-01, E-03, E-04.

**What would close it.** Stated fit procedure and a model comparison.

## Topic 5: Availability and uncertainties

**What the paper does.** No data or code statement; no uncertainty on any fitted value; one grain.

**What standard practice requires.** Data available or a statement; uncertainties on extracted values (C-UNCERTAINTY card).

**Assessment.** Gap. Conclusions are mostly shape statements that do not depend on small errors.

**Claims affected.** D-01, D-02, E-02.

**What would close it.** Release R(H,T,θ) data; quote uncertainties.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and supplement availability | departs (no data statement) | Topic 5 |
| P-2 | uncertainties and fit procedure | departs | Topics 4, 5; D-04 |
| P-3 | controls for interpretation | departs | Topic 3; C-07 |
| P-4 | processing disclosed, effect shown | complies on disclosure; effect not quantified | C-02 |
| P-5 | evidence proportional to claim | departs in places | C-07, E-03, E-04 |
| P-6 | internal agreement of values | departs (Eq. 5; ratio 1.33 vs 1.38) | E-01, C-09 |
| P-7 | number of samples, replication | departs (one grain) | Topic 5 |
| P-8 | surface or geometry control | departs | Topic 3; C-04, C-06 |
| P-9 | quantified angle-model preference | departs (supplied by this review) | B-01, B-02, C-02 |
| P-10 | H_c3/H_c2 within theory | departs | C-09 |
| P-11 | self-heating excluded | departs | C-03 |
| P-12 | competing models, parameter range | departs | E-03 |
| P-13 | measured specimen characterized | departs | Topic 1; A-01 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 later changed some; see 07_verification.md.)
