# Phase 5: Methods deep-dive

## Topic 1: Identification of superconducting and superconducting-like states

**What the paper does.** R(T), dV/dI against current and B⊥, V ∝ I³ for BKT, line cuts; states that saturate at finite resistance are labelled SC-like (SCL) (pp. 5–8; Figs. 2–4; ED Figs. 2, 4–6, 8, 9).

**What standard practice requires.** A resistance that reaches zero within noise, critical current and B⊥ suppression; a finite-resistance state is treated separately, since its V–I behaviour does not follow the standard BKT form [C-008].

**Assessment.** Sound for the 2+5 states that reach zero (A4, B3 and parts of others) and in the open use of an SCL label. Gap: most states keep a finite resistance, BKT temperatures are quoted for some of them (110 mK for SCL1 of 2+4_1, 60 mK for 2+6 with a base value near 30 Ω), and no interference measurement is shown.

**Claims affected.** C-02, C-03, C-05, C-09, E-01.

**What would close it.** Lower electron temperature, or Josephson-interference tests; residual resistance for every state in one table.

## Topic 2: Contacts, inhomogeneity and reproducibility

**What the paper does.** Four contact configurations on 2+5 at one D (ED Fig. 10); one device per (n, θ).

**What standard practice requires.** The same quantity on several segments, with residuals compared after normalization.

**Assessment.** Gap: in ED Fig. 10e residuals of adjacent pairs differ by factors of two or more, and two of the configurations show only weak features. No configuration data for 2+4 or 2+6.

**Claims affected.** E-05, B-05, C-12.

**What would close it.** A segment-by-segment table of normal and residual resistance.

## Topic 3: In-plane field, alignment and pairing inference

**What the paper does.** Vector magnet; Bz compensation of a misalignment "typically less than 1%"; Pauli estimate 1.25 kBTc/μB.

**What standard practice requires.** A stated compensation procedure with residual error; a Pauli estimate with its assumptions, and consideration of other causes of violation [C-006].

**Assessment.** The Pauli violation is large (3 to 6 times at 1–2 T), far above what the g-factor or the Tc spread changes. Gaps: compensation not documented; orbital depairing not estimated; other causes of violation not discussed; the spin polarization of the parent state not measured.

**Claims affected.** A-04, D-02, D-04, D-05, D-06.

**What would close it.** Quantum oscillations or compressibility against B∥; the compensation record.

## Topic 4: Temperature calibration

**What the paper does.** Base temperature "about 20 mK"; ED Fig. 5 mentions an "estimated minimum electron temperature" near 40 mK.

**What standard practice requires.** A stated electron temperature where T-dependence is fitted.

**Assessment.** Gap: GL fits and R(T) use points down to 10–20 mK; if electrons saturate near 40 mK, the lowest points and saturation behaviour carry that uncertainty.

**Claims affected.** E-01, E-05.

**What would close it.** The thermometry used and the saturation temperature.

## Topic 5: Chern insulator identification

**What the paper does.** Hysteresis, (anti)symmetrized maps, Středa fans (Fig. 1, ED Figs. 1, 3).

**What standard practice requires.** Zero-field quantization with small ρxx and a matching slope, as in [C-001] and [C-002].

**Assessment.** Sound for C = 3 (2+4_2) and C = 4 (2+4_1, 2+5). The C = 7/3 state at 1 T has large ρxx and needs a finite B⊥ for quantization. 2+6 has an unquantized anomalous Hall response.

**Claims affected.** B-01 to B-07, C-02.

**What would close it.** Raw (unsymmetrized) traces for the headline loops.

## Topic 6: Fits and derived quantities

**What the paper does.** B⊥c at 70 % of RN from LOESS-smoothed traces, 65–75 % as error bar; linear GL fit; ξ against inter-carrier distance.

**What standard practice requires.** Fit inputs and uncertainties tabulated; smoothing parameters stated.

**Assessment.** The threshold variation is a good check. Gaps: LOESS span and RN definition not given; Fig. 5c disagrees with Fig. 5b for SC B3; the "two orders of magnitude" ratio is not in Fig. 5c. Error bars cover the threshold only.

**Claims affected.** E-02, E-03, E-04.

**What would close it.** A table of Tc, B⊥c(0), ξ, n and threshold for each state.

## Topic 7: Model

**What the paper does.** Single-particle continuum model of two ABC stacks, bands for 2+4 at two angles and two ΔU.

**What standard practice requires.** Parameters and sign conventions that reproduce the quoted Chern numbers, checked here with a gauge-invariant lattice method [C-012].

**Assessment.** Parameters are listed, which allowed a rebuild. The quoted C = 3 and 4 follow at ΔU = +14 meV, not −14 meV. C also varies with ΔU at fixed angle (1.2°: 4 at 8–11 meV, 3 at 14 meV). No Hartree–Fock treatment; no band calculation for n = 5, 6 or for the hole-side SC.

**Claims affected.** A-01, B-05, D-08.

**What would close it.** Released code; a C(θ, ΔU) map.

## Topic 8: Availability

**What the paper does.** Data "within the main text, figures and Supplementary Information, or ... upon request"; source data "provided with this paper"; code upon request.

**What standard practice requires.** Data for main results deposited with an identifier.

**Assessment.** Gap: Supplementary Figs. 1, 3, 4, 5 and source data are not on arXiv; nothing is in a repository.

**Claims affected.** C-01, C-05.

**What would close it.** Post the supplement and source data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis or code described | departs | Topics 3, 6, 8 |
| P-3 | Same samples and values | departs | C-02, C-06, E-02 |
| P-4 | Derived numbers follow | departs | E-03, D-04, A-01 |
| P-5 | Figures match text | departs | E-02, C-06; units below |
| P-6 | Separate data are separate | complies | B-01 |
| P-7 | Control where effect absent | not enough detail to tell | D-09, B-05 |
| P-8 | Guard against selection | not enough detail to tell | states are chosen by eye; Topic 2 |
| P-9 | Alternatives measured | departs | C-05, E-05, D-06 |
| P-10 | Evidence proportional | departs | D-06, C-02, F-03 |
| P-11 | Independent lines of evidence | departs | D-06 |
| P-12 | Abstract matches results | departs | C-02, B-05 |
| P-13 | Beyond established limits | complies | D-03 |
| P-14 | Processing described | departs | Topic 6 |
| P-15 | Unprocessed data shown | departs | Fig. 5a shows points; Hall traces only processed |
| P-16 | Robust to processing | complies | Topic 6, threshold range |
| P-17 | Uncertainties quoted | departs | Topic 6; A-03, C-09, E-01 |
| P-18 | Devices per claim | departs | B-05, C-12 |
| P-19 | SC against finite resistance | complies | labelled SCL; Topic 1 |
| P-20 | BKT only with a zero-resistance state | departs | Topic 1 |
| P-21 | Pairing alternatives | departs | Topic 3 |
| P-22 | Chern number established | complies | Topic 5 |
| P-23 | Model reproducible | departs | Topic 7 |

Unit and labelling points found: ED Fig. 2m axis printed kΩ for values that are Ω; ED Fig. 2n–p colour bars labelled ρxx for dV/dI maps; Fig. 5a legend "K" for mK; Fig. 5c abscissa "cm^-2" for 10^12 cm^-2; ED Fig. 8 caption D/ε0 = −3.39 V/nm for −0.339; p. 5 cites "Fig. 2e" for the C = 4 loop of 2+5 (Fig. 1h).

## Effect on verdicts

No verdict changed.
