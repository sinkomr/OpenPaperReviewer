# Review of "Fermi surface topology of bilayer kagome metals AV6Sn6 (A = Sc, Y) revealed by high-field quantum oscillations up to 91 T"

| | |
|---|---|
| Paper | arXiv:2612.13681v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports tunnel-diode-oscillator quantum oscillations in YV6Sn6 to 85 T and ScV6Sn6 to 91 T, with density functional theory. The measured spectra are clear: an 8.8 kT orbit in the Y compound, a 2.7 kT orbit in the Sc compound, and several small orbits. The most serious problem is that the stated cause of the Sc compound's unusual resistivity, the density of states, is not tested by any calculation or measurement. In addition, several numbers do not follow from the paper's own plots and inputs. The large orbit covers 56% of the Brillouin zone, not 67%. Its damping curve corresponds to a mass near 3.7 free-electron masses at the stated field, not 2.8. None of the four quoted Dingle temperatures matches the slope of its plot. All of these can be recomputed from the paper itself, and the analysis should be redone before the values are used.

**In plain language.** The experiment sees the electron orbits it set out to see. Some of the headline numbers worked out from those signals do not add up, although the large orbit is still large and its electrons still heavy. The claim that one feature of the electronic structure explains how the Sc compound's resistance changes with temperature is not tested in the paper.

## 2. What the paper establishes

- A large pocket in YV6Sn6 covering more than half (56%) of the zone, with a heavy mass; the quoted 67% and 2.8 do not stand (B-03, B-04, in narrower form).
- Oscillations at 50, 166 and 8794 T in YV6Sn6 and at 31, 89 (with harmonics) and 2733 T in ScV6Sn6 (B-01, B-02, C-01). The high frequencies are visible in the raw traces.
- Light masses for the small orbits, consistent with the drawn fits (B-05).
- Charge-density-wave anomaly in the Sc compound and none in the Y compound, with refined crystal structures (A-01, A-02, A-03).
- Within DFT, a near-rigid shift with A-site ion and a Fermi level in a density-of-states minimum (F-01, F-02); ARPES in ref [37] shows a similar shift.
- A plausibility estimate on magnetic breakdown that the paper itself words cautiously (B-07, D-05), and a calculated susceptibility slope that does not depend on the van Hove features (F-04).

## 3. Main problems

### 3.1 Critical

#### I-1: No evidence that the density of states causes the resistivity behaviour (F-06)

The abstract and conclusion state that the unconventional resistivity and susceptibility of ScV6Sn6 are primarily caused by the density of states. No resistivity is calculated. Page 16 says that further studies with realistic couplings and scattering rates are required to evaluate exactly this. What the paper shows is that the density-of-states slope at the Fermi level grows from Y to Sc, which makes it a candidate. A transport calculation or a doping series that separates this slope from charge-density-wave fluctuations would decide it.

### 3.2 Major

#### I-2: The large-orbit mass of 2.8 does not follow from the plotted fit (B-03)

Page 6 defines the effective field as the harmonic mean of the window limits, 54.4 T for 40-85 T. The curve drawn in Fig. 2(c) is an exact Lifshitz-Kosevich form with 14.69 (m*/m0)/B = 1.01 per K. At 54.4 T this is m* = 3.7; it gives 2.78 only at 40.6 T, the lower edge of the window. A fit to the four plotted points gives the same 3.7. The same digitization recovers the other fundamental masses of both compounds, apart from the gamma' orbit (Section 4), within 7%. Ref [25] reports 3.3 m_e for this orbit (preprint read). The orbit is heavy, so that statement stands; the value does not. A refit with a stated field and uncertainty would settle it.

#### I-3: The orbit covers 56% of the zone, not 67% (B-04)

F = 8794 T gives 8.39e19 m^-2. With a = 5.5241 A (Table 2) the hexagonal zone area is 1.494e20 m^-2. The ratio is 0.562. The DFT orbit, 9486 T, gives 0.606. The pocket is still large, but the number should be corrected in the abstract, results and conclusion.

#### I-4: Quoted Dingle temperatures differ from the plotted slopes (D-03)

Slope = -14.69 (m*/m0) T_D for the plotted ordinate. The plots give 4.3, 5.4, 25 and 6.5 K for beta', beta, gamma' and gamma; the text quotes 3.2, 4.0, 6.0 and 15.3 K. The statement that a large orbit survives a 15 K Dingle temperature (D-04, Minor) therefore has no basis, and the 2D-enhancement argument drawn from it (B-06) is not shown.

#### I-5: Zone folding is plausible, but shown less firmly and less newly than stated (C-04, C-05, C-06)

The charge-density-wave DFT orbit (2708 T) matches 2733 T. No frequencies are listed for the hexagonal Sc compound, so the statement that only the folded cell reproduces it cannot be checked, and two other predicted large orbits are not seen. The preprint of ref [24] had already reported a 2834 +- 30 T orbit in ScV6Sn6 and assigned it to a reconstructed band. That supports the assignment and contradicts "first direct measurement". The published version of ref [24] was not opened.

#### I-6: The YV6Sn6 Berry phase uses the wrong sign of the 3D correction (E-02, E-03)

Table I lists the beta orbit as hole-like and maximal. By the rule the paper states and ref [52] derives, delta is then +1/8, and the fan intercept 0.39 gives a phase near 0.5 pi, not pi. The result stays near 0.5 pi under the other sign and indexing conventions. The conclusion's plural "low-frequency orbits" holds at most for the Sc compound's beta' orbit.

#### I-7: Dirac-point energies and the ARPES agreement (E-04, E-05)

The 82 and 99 meV values restate F and m* under an assumed ideal cone. The Y-compound orbit used is a hole pocket away from K. The Sc value is of the order of a node calculated 57 meV below the Fermi level in the preprint of ref [22]. The ARPES comparison is not shown: the preprint of ref [37] labels its Dirac points at K at about -0.29 eV (Sc) and -0.22 eV (Y), deeper in the Sc compound, the opposite order to 82 and 99 meV. Its curves also have a peak near -0.1 eV that it does not identify as a Dirac point, so the confidence on E-05 is Medium.

#### I-8: The susceptibility explanation holds only in part (F-05)

The calculated Pauli term rises with temperature, as measured for ScV6Sn6. The same calculation rises more steeply for YV6Sn6 (13% against 6%), whose magnetization falls. The paper attributes this to impurities without measuring them (F-07).

#### I-9: Agreement with DFT is uneven (D-01)

The large orbits agree to 1-8%. YVS alpha differs by a factor of 2.3 and the Sc small orbits by 31-42%. With the mass of I-2, the YVS gamma mass departs from the shifted-E_F value 2.63, though it is near the unshifted 3.47.

## 4. Minor and cosmetic points

- gamma' mass: the drawn fit gives 1.68 at the stated field, not 1.52 (C-02).
- The 178 T harmonic points give 0.34 m0, not 0.47 (C-03). The text cites Fig. S2(b) for S2(f).
- beta' Berry phase: state the TDO sign convention and uncertainty; the fan uses data above 80 T (E-01).
- beta' Dirac crossing is consistent for the Sc compound only (E-06).
- The -10 meV shift has no stated criterion and worsens alpha (D-02).
- The curvature argument for seeing gamma shows no S(kz) (B-06).
- Only small orbits approach the quantum limit (G-02).
- The LuV6Sn6 shoulder attribution could not be checked (F-03).
- Fig. 1(d) inset draws the c-axis in the plane of the hexagonal face; Fig. 1 caption calls a roughly 10% magnetoresistance negligible; XRD tables are cited as S1, S2 and labelled 1, 2.

## 6. References

Refs [17] and [22] support their use. Refs [24], [25], [52], [53] and [50] support part of it: [24] also contradicts the priority claim, [25] has a heavier mass, and [52] gives the opposite sign for hole orbits. Ref [37] does not report a Dirac point at the energies the paper compares with. Refs [14], [15], [26], [29] and [32] were not opened; the others were read as arXiv preprints.

## 7. Methods

Sound: clear raw oscillations, disclosed background handling of the upturn above 80 T, down-sweep analysis, full structural refinement, stated DFT settings. Gaps: effective field not applied as stated for the high-frequency fits; Dingle values not matching plots; no uncertainties on frequencies, masses or phases; no robustness test of background and window choices; no hexagonal-phase Sc frequencies; no sample count or data deposit.

## 8. What would settle the open questions

The first resolves the Critical finding.

1. Calculate transport for both densities of states, or withdraw the causal wording for resistivity.
2. Refit the gamma and gamma' mass amplitudes with one stated effective field, with uncertainties.
3. Correct the zone fraction.
4. Recompute the Dingle temperatures.
5. Redo the YVS beta phase with delta = +1/8 or show the pocket is electron-like.
6. List hP and hR ScV6Sn6 frequencies and discuss ref [24]; add angle dependence.
7. Deposit raw f_TDO(B) traces and FFT amplitudes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: 8.8 kT orbit in YV6Sn6 | established |
| B-03: mass 2.8 m0 | established in part |
| B-04: 67% of the zone | established in part |
| C-04: 2.7 kT from CDW folding | established in part |
| C-06: clear CDW reconstruction | established in part |
| D-01: good agreement with DFT | established in part |
| E-03: non-trivial Berry phases | established in part |
| F-01: rigid band shift (DFT) | established |
| F-02: E_F in DOS minimum (DFT) | established |
| F-05: DOS explains the susceptibility | established in part |
| F-06: DOS explains the resistivity | not established |
| G-01: measurements to 91 T | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals are hexagonal P6/mmm | 1 | Supported | none | High |
| A-02 | CDW anomaly in SVS near 90 K, none in YVS | 1 | Supported | none | High |
| A-03 | Magnetoresistance of SVS exceeds 25% | 1 | Supported | none | High |
| B-01 | Three YVS frequencies | 1 | Supported | none | High |
| B-02 | A large orbit of 8.8 kT in YVS | 2 | Supported | none | High |
| B-03 | Heavy mass of 2.8 m0 | 2 | Partially Supported | Major | High |
| B-04 | Large pocket covers ~67% of the Brillouin zone | 2 | Partially Supported | Major | High |
| B-05 | alpha and beta masses | 1 | Supported | none | High |
| B-06 | Why the large heavy orbit is seen | 2 | Unsupported | Minor | Medium |
| B-07 | Breakdown triangle orbit is about 2 kT | 1 | Supported | none | High |
| C-01 | SVS frequencies and harmonics | 1 | Supported | none | High |
| C-02 | gamma' mass 1.52 m0 | 2 | Partially Supported | Minor | Medium |
| C-03 | 2nd harmonic mass nearly doubles | 1 | Contradicted | Minor | High |
| C-04 | 2.7 kT orbit is the CDW folded surface | 2 | Partially Supported | Major | Medium |
| C-05 | First direct measurement of zone folding | 2 | Contradicted | Major | Medium |
| C-06 | Conclusion: clear CDW reconstruction in SVS | 2 | Partially Supported | Major | Medium |
| D-01 | Experiment and DFT agree well | 1 | Partially Supported | Major | High |
| D-02 | A -10 meV shift gives the best fit | 1 | Unsupported | Minor | Medium |
| D-03 | Dingle temperatures of the four orbits | 1 | Contradicted | Major | High |
| D-04 | Dingle 15 K for the large orbit is notable | 2 | Unsupported | Minor | High |
| D-05 | No magnetic breakdown orbits in SVS | 1 | Supported | none | Medium |
| E-01 | beta' of SVS has non-trivial Berry phase | 2 | Partially Supported | Minor | Medium |
| E-02 | beta of YVS has non-trivial Berry phase | 2 | Contradicted | Major | High |
| E-03 | Low-frequency orbits are topologically non-trivial | 2 | Partially Supported | Major | High |
| E-04 | Dirac energies 82 and 99 meV | 2 | Unsupported | Major | High |
| E-05 | Estimates agree with ARPES | 2 | Partially Supported | Major | Medium |
| E-06 | beta' consistent with Dirac crossing near K | 2 | Partially Supported | Minor | Medium |
| F-01 | A-site substitution is a rigid shift | 1 | Supported | none | High |
| F-02 | E_F in a DOS minimum, vHS minor | 1 | Supported | none | High |
| F-03 | vHS explain the low-T shoulder in LuV6Sn6 | 2 | Cannot Evaluate | Minor | Low |
| F-04 | chi_P slope comes mainly from the DOS drop | 1 | Supported | none | Medium |
| F-05 | SVS susceptibility is caused by DOS features | 3 | Partially Supported | Major | Medium |
| F-06 | SVS resistivity is caused by DOS features | 3 | Unsupported | Critical | High |
| F-07 | YVS susceptibility anomaly due to minority phases | 1 | Unsupported | Minor | Medium |
| G-01 | Measurements in fields up to 91 T | 1 | Supported | none | High |
| G-02 | Near the quantum limit in both compounds | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shrestha et al., arXiv:2310.00751 (ref 24) | full_text | confirmed |
| C-002 | Rosenberg et al., arXiv:2401.14699 (ref 25) | full_text | confirmed |
| C-003 | Yang et al., arXiv:2402.03765 (ref 37) | full_text | confirmed |
| C-004 | Zheng et al., arXiv:2409.05634 (ref 22) | full_text | confirmed |
| C-005 | Yi et al., arXiv:2305.04683 (ref 53) | full_text | confirmed |
| C-006 | Li et al., arXiv:1801.05709 (ref 52) | full_text | confirmed |
| C-007 | Ando, arXiv:1304.5693 (ref 50) | full_text | confirmed |
| C-008 | Arachchige et al., arXiv:2205.04582 (ref 17) | full_text | confirmed |
| C-009 | Shtefiienko et al. (ref 26) | none | unverified |
| C-010 | Mozaffari et al. (ref 14) | none | unverified |
| C-011 | Meier et al. (ref 29) | none | unverified |
| C-012 | Peshcherenko et al. (ref 32) | none | unverified |
| C-013 | Pokharel et al. (ref 15) | none | unverified |

## Appendix C: Limits of this review

- Sources were read as arXiv preprints; no published version was opened. Publisher-repository copies on par.nsf.gov were blocked by the session's network settings.
- Refs [14], [15], [26], [29] and [32] were not opened, so F-03 and the competing resistivity mechanisms are unassessed.
- Sources were not read cover to cover; the passages bearing on the claims were read.
- Curve and point values were digitized from images embedded in the PDF; raw data are not available.
- No DFT calculation was repeated.
