# Phase 5: Methods deep-dive

## Topic 1: Separating bias dependence from energy dependence

**What the paper does.** Writes I(V,Q) as an integral over a tip spectrum m_t(ω,V), sets the sample polarization constant, assumes m_t = V X(ω) + m0 and reads X from d(I/V)/dV (Eqs. 6–8, 18–20; Figs. 2d, 3).

**What standard practice requires.** In spin-polarized STM the bias dependence of magnetic contrast follows from the energy dependence of tip and sample spin-resolved densities of states, and can reverse with static moments [C-016, C-017].

**Assessment.** Gap. One function of V cannot determine a function of ω and V. A V-independent M(ω) = dI/dV at Q reproduces the data identically (derivation, claim C-02). Figs. 3b–d are the ansatz evaluated, not measurements.

**Claims affected.** A-02, C-01, C-02, C-03, C-05, C-06, F-01.

**What would close it.** I(V,Q) at several gaps at fixed bias (a field-induced term scales with V/d); independent measurement of the sample's energy-resolved polarization; tip characterisation in a field.

## Topic 2: Line-cut Fourier analysis

**What the paper does.** 1D FFT of one newly acquired 100 Å dI/dV line cut; odd and even combinations; phase referencing (Eq. 10); interpolation to I(V,Q).

**What standard practice requires.** Stated window, normalisation, interpolation, noise floor and repetition across cuts (P-13, P-15, P-16; reviewer's judgement).

**Assessment.** Gap. No noise floor, error bar or second cut is shown; Fig. 2a has other structure at comparable or greater intensity than at Q_afm; Im I(V,Q) is comparable to Re I (Fig. 2d), although a modulation locked to the substrate order should keep one spatial phase, up to a sign; this is not discussed. Eq. 10 as printed multiplies |z(q,E)| of one polarity by a cosine, so it is not symmetric in E. Sound: the Fourier peak at Q_afm at 2 mV is clear (Fig. 2e).

**Claims affected.** A-03, A-04, C-07, C-10.

**What would close it.** Several cuts or 2D maps, noise estimate from neighbouring q, raw odd and even data, the code.

## Topic 3: Moment calibration and field estimate

**What the paper does.** Ratio of Te-normalised contrasts for SmB6 and Cr tips times a bulk Cr moment; Eq. 3 with E = V/d_eff.

**What standard practice requires.** A calibration whose assumptions are tested and whose constants are sourced; uncertainty propagation (P-20, P-25, P-26).

**Assessment.** Gap. The Cr constant is several times too large [C-002]; contrast is taken as proportional to moment; Te corrugation is taken as tip independent; no screening; no uncertainties. Sound: the arithmetic of Eq. 3 reproduces.

**Claims affected.** B-01 to B-07, E-07.

**What would close it.** A stated apex moment or, better, a spin-polarization ratio; gap measurement; electrostatics of the apex.

## Topic 4: Controls, selection and replication

**What the paper does.** Cr tip on the same substrate and temperature series (both from [19]); tips that stop reversing are treated as Fe-contaminated and excluded.

**What standard practice requires.** Outcome-independent exclusion rules with counts; stated number of independent tips (P-7, P-16, P-18).

**Assessment.** Sound: the Cr control and the temperature series with recovery and other tips [C-001] locate the effect in the SmB6 tip channel. Gap: exclusion by outcome; no counts for the new data; tip magnetic state never probed; the Sm-cluster alternative that [19] raised (and argued against from the bias reversal) is not discussed.

**Claims affected.** A-05, C-05, D-01, D-05, D-07.

**What would close it.** All tips reported, independent contamination marker, field training and thermal cycling with absolute contrast sign.

## Topic 5: Availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited data and analysis code (C-AVAILABILITY). The source paper [19] states that its data were deposited [C-001].

**Assessment.** Gap for the new line cut and the inversion code.

**Claims affected.** C-02, C-07, C-08.

**What would close it.** Deposit the line cut and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Values agree across paper | departs | B-04, C-04, C-09 |
| P-3 | Derived numbers recomputable | departs | B-01, B-05, C-04 |
| P-4 | Figures match text | departs | C-04 |
| P-5 | Reused panels labelled | complies | D-02, A-01 |
| P-6 | Control with effect absent | complies | D-01, A-05 |
| P-7 | Protection against expectation | departs | D-07 |
| P-8 | Alternatives tested by measurement | departs | C-05, D-05 |
| P-9 | Evidence matches tier-3 claims | departs | F-01 |
| P-10 | Independent lines of evidence | departs | F-01, Topic 1 |
| P-11 | Conclusions matched to results | departs | C-03, F-02 |
| P-12 | Values within established limits | departs | B-02 |
| P-13 | Processing steps described | departs | Topic 2 |
| P-14 | Unprocessed data shown | complies | Fig. 1h; C-10 |
| P-15 | Robust to processing choices | not enough detail to tell | Topic 2 |
| P-16 | Number of tips and cuts stated | departs | Topic 4 |
| P-17 | Effect sizes with uncertainties | departs | Topics 2, 3 |
| P-18 | Exclusion rules and counts | departs | D-07 |
| P-19 | Scatter consistent with noise | not enough detail to tell | D-02, Topic 2 |
| P-20 | Calibration described and propagated | departs | Topic 3 |
| P-21 | Bias versus energy dependence separated | departs | Topic 1 |
| P-22 | Set-point effects handled | not enough detail to tell | A-01; stabilisation given for Fig. 1h only |
| P-23 | Tip magnetic state characterised | departs | Topic 4, C-05 |
| P-24 | Inversion unique | departs | C-02 |
| P-25 | Reference momentum tip-independent | departs | B-01 |
| P-26 | Screening and gap in field estimate | departs | B-06, E-07 |
| P-27 | Quantised θ applied to measured quantity | departs | E-06 |

## Effect on verdicts

No verdict changed.
