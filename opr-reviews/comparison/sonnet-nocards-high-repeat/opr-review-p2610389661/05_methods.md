# Phase 5: Methods deep-dive

## Topic 1: Single-crystal XRD under pressure

**What the paper does.** Synchrotron XRD (CRISTAL, 0.4175 A) on several 40 um crystals in a He-loaded DAC, 15 K, six pressures from 0.3 to 16.5 GPa; refinement in JANA2020; CIFs deposited (Methods p. 6; SI Note 1, Table S1).

**What standard practice requires.** Helium is the benchmark hydrostatic medium; extinction-rule changes are tracked with reciprocal-space maps and several intermediate pressures when a transition is to be located [C-009 for media; C-001 for earlier powder XRD with no transition].

**Assessment.** Sound for the symmetry statement at the sampled pressures (A-01, A-03, A-04) with refinement statistics and deposited CIFs. Gap: the transition is bracketed between 0.3 and 1.5 GPa only (A-02), the structural-magnetic link (A-06) uses data not shown (Fe-S-Fe angles), and Table S1 has an uncertainty inconsistency at 0.3 GPa (a to 0.013 A against V to 0.03 A^3). R values are weaker at 5.5 GPa (R = 0.074, wR = 0.195).

**Claims affected.** A-01 to A-06.

**What would close it.** XRD at 0.5 to 1.3 GPa; the table of Fe-S-Fe angles and Fe-Fe distances from the deposited CIFs.

## Topic 2: Powder neutron diffraction and the ordered moment

**What the paper does.** D1B (2 and 5.5 GPa) and D20 (7.7 and 9.9 GPa), Paris-Edinburgh press, ethanol-methanol, ground crystals; Rietveld refinement of the nuclear phase to 120 degrees, then a fixed-structure magnetic refinement of one peak (2theta < 35 degrees) with the ambient stripe model (SI Note 2).

**What standard practice requires.** A magnetic moment from powder data rests on several magnetic reflections or on a stated nuclear scale and on a measured temperature dependence of the peak; different instruments are cross-normalised [C-002, C-003 as benchmarks, both of which refined the moment from multiple reflections or compared to nuclear peaks].

**Assessment.** Gap. The moment (1.3 to 1.4 muB, error 0.2) comes from a single weak peak on two instruments; R(mag) is 46.3% at 2 GPa; the order parameter is not followed in temperature at high pressure, the ambient value in Fig. 3b has no source, there are no widths or integrated intensities, and the loss of order between 7.7 and 9.9 GPa is sampled by two points. The presence of the (1/2,1/2,1) reflection at 7.7 GPa is clear in Fig. S2.

**Claims affected.** B-01, B-02, B-03, B-06, C-06.

**What would close it.** Temperature dependence of the peak at 7.7 GPa, patterns at 8 to 9.5 GPa, a table of intensities and widths, and the ambient-pressure value measured in the same instrument.

## Topic 3: Pressure determination and cross-calibration

**What the paper does.** Ruby (5% relative) and Au for XRD; Pb EOS for neutrons; ruby for XES and transport; Daphne 7373 (transport), ethanol-methanol (neutron, XES) and He (XRD) as media.

**What standard practice requires.** Pressures from different experiments are compared after cross-calibration; Pb EOS is valid for 80 to 298 K and up to 8.9 GPa [C-010]; the hydrostatic limit of each medium is considered [C-009].

**Assessment.** Gap. Unit-cell volumes in Tables S1 and S2 imply that the neutron pressures at 5.5 and 7.7 GPa correspond to about 3.9 and 6.2 GPa on the XRD scale (07_verification.md, numbers section); the 9.9 GPa Pb point at 10 K is outside the EOS range; the media solidify below the pressures of the neutron and transport points; ruby uncertainty (0.4 GPa at 8 GPa) is not propagated into the SC window. The superconducting window lies 2 to 4 GPa below the earlier transport reports [C-001, C-005].

**Claims affected.** B-04, D-05, E-01, E-02, H-02, H-03.

**What would close it.** A common pressure standard measured in every cell and a ruby-spread table.

## Topic 4: Fe Kbeta XES and the IAD analysis

**What the paper does.** 300 K spectra in a membrane DAC (GALAXIES, 1.2 eV resolution), IAD relative to FeS2 (S = 0), error bars from photon statistics in 7050 to 7060 eV (Fig. 3, Methods p. 7).

**What standard practice requires.** IAD with a spin-zero reference is a standard route to a relative spin [C-011, C-019, C-008]; covalency and the line shape must be checked [C-007].

**Assessment.** Gap. The procedure (window, normalization, alignment) is described in the SI the main text points to, but the SI has no XES section; the reference has different Fe coordination; the S0 absolute value is not stated; the XES is at 300 K while the neutron data are at 10 to 20 K; error bars are statistical only; S/S0 at 0 GPa is 0.93 and rises to 1.0 at 1.8 GPa. The monotone decrease with pressure is clear in Fig. 3a (inset).

**Claims affected.** C-01 to C-07, F-01.

**What would close it.** The missing XES methods section, raw spectra, systematic errors, XES at 10 K.

## Topic 5: Transport evidence for superconductivity

**What the paper does.** Four-probe DC resistivity in a DAC at seven pressures (Fig. 4); Tc 'onset' at the resistive maximum; Fermi-liquid fits at two pressures (Fig. S3).

**What standard practice requires.** Zero resistance or field- and current-dependent shifts of the transition and a susceptibility or shielding measurement [C-001, benchmark P-24].

**Assessment.** Gap. The 7.5 GPa curve shows a 3% decrease after a maximum; the 8.2 GPa curve a 58% decrease that does not reach zero; there is no field, current or susceptibility data; the onset criterion is not defined; the number of crystals and the contact geometry are not given. The curves themselves are clear and the trend from insulating to metallic is well documented (D-01, D-02).

**Claims affected.** D-03, D-04, D-05, D-06, E-02, E-03.

**What would close it.** Field and current dependence, ac susceptibility, and a sample-resolved description of the transport run.

## Topic 6: Samples, replication and consistency across probes

**What the paper does.** One synthesis batch with Fe excess; crystals for XRD, XES and transport and ground powder for neutrons; no replicate runs are described.

**What standard practice requires.** Sample dependence in this compound is documented [C-001, C-015], so the paper should show the number of crystals and their characterization.

**Assessment.** Gap. The characterization is cited to the authors' own paper (reached at abstract level only, which gives TN = 95 K and a non-collinear structure for the authors' crystals, against 'TN about 120 K' in this paper). One transport pressure series in one cell is not repeated.

**Claims affected.** D-07, G-02, H-01, E-02.

**What would close it.** Replicate runs on independent crystals and the characterization of the specific crystals.

## Topic 7: Consistency between techniques

**What the paper does.** Compares ordered moment (10 to 20 K, neutrons), local moment (300 K, XES) and superconductivity (transport) as functions of nominal pressure.

**What standard practice requires.** Matched temperature, pressure scale and units across probes, or a stated correction.

**Assessment.** Gap (see Topics 2 to 4). Numbers that could be recomputed agree (Table S1 volumes, midpoints 6.5 +/- 1 and 9.0 +/- 0.8, A values, Fig. 3b readings against the text).

**Claims affected.** C-06, E-01, E-02, F-01.

**What would close it.** Same-sample, same-temperature measurements on one pressure scale.

## Topic 8: Data and code availability

**What the paper does.** CIFs at CCDC (2543119 to 2543124) and neutron data at ILL DOIs; other data 'upon reasonable request'; no code statement.

**What standard practice requires.** A repository for the data behind the main results and a procedure that can be repeated (core checklist items P-1 and P-2).

**Assessment.** Partly sound: structural and neutron data are archived. Gap: XES spectra, transport curves and the neutron analysis files are not archived and the XES method details are absent.

**Claims affected.** C-02 to C-07, D-03 to D-06.

**What would close it.** Archive the XES and transport raw data and add the XES methods section.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8; C-02 to C-07 |
| P-2 | Analysis repeatable | departs | Topics 2, 4; C-07 |
| P-3 | Uncertainty on each quantity | departs | B-02, C-03, C-05 |
| P-4 | Uncertainty carried through | departs | C-05, D-05, E-01 |
| P-5 | Calibration described | departs | Topics 3, 4; B-04, C-07 |
| P-6 | Control where effect absent | complies | FeS2 reference and non-magnetic 9.9 GPa pattern; Topic 4 |
| P-7 | Protection against expectation | not enough detail to tell | no statement |
| P-8 | Alternatives tested | departs | C-06, E-02, F-01, F-03 |
| P-9 | Processing steps described | departs | B-03, C-07; Topic 4 |
| P-10 | Raw data shown or available | departs | Topic 8; C-02 |
| P-11 | Robustness to processing | not enough detail to tell | B-01; Topic 4 |
| P-12 | Evidence in proportion (tier 3) | departs | C-06, E-02, F-01 |
| P-13 | Independent lines of evidence | departs | E-02, F-01 |
| P-14 | Conclusions match results | departs | C-05, E-03, F-07 |
| P-15 | Values beyond established limits | departs | D-05, G-02 (SC window 2 to 4 GPa below earlier reports) |
| P-16 | Same quantity, same value | departs | B-06, G-02, G-03 |
| P-17 | Numbers recomputable | complies | 07_verification.md numbers |
| P-18 | Figures show what the text says | departs | Fig. 3b versus 'plateau' and '80%'; C-05 |
| P-19 | Separate measurements, separate data | complies | Fig. 2 and Fig. S2 are the same data shown twice, declared as such in the SI |
| P-20 | Number of independent samples | departs | D-07, H-01 |
| P-21 | Effect sizes with uncertainties | departs | D-06, D-03 |
| P-22 | Analysis choices disclosed | departs | A-02, D-05, B-02 |
| P-23 | Scatter fits measurement | complies | S/S0 scatter is within the stated errors (C-02, C-04) |
| P-24 | Standard resistive evidence of SC | departs | D-03, D-04 |
| P-25 | Pressure cross-calibration | departs | B-04, H-03, E-01 |
| P-26 | XES calibration and covalency | departs | C-07, F-06 |
| P-27 | Coexistence in the same sample or volume fractions | departs | E-02, F-03 |
| P-28 | Moment from enough reflections, hydrostatic media | departs | B-01, B-02, H-03 |

## Effect on verdicts

No verdict changed in this phase: the claim verdicts in `03_scrutiny/` already contain the methods findings.
