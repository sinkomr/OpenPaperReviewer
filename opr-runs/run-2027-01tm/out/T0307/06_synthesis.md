# Review of "Toward Tunable Magnetic Dirac Semimetals: Mn Doping of Cd3As2"

| | |
|---|---|
| Paper | arXiv:2601.18989v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE growth of Mn-doped Cd3As2 films, their structure, magnetization and magnetotransport, and offers preliminary evidence of a Mn-induced, Weyl-consistent change in electronic structure. The materials result largely holds: Mn enters the lattice without a detected second phase, and films up to about 5 % Mn keep 2 K mobilities of about 1e4 cm2/Vs or more. The claims of uniform incorporation above 15 % with high mobility go beyond the data shown. The electronic-structure evidence is weak: two FFT maxima in two films, separated by about one peak width. The quantitative support for their Mn origin does not hold, because the theory calibration for 2 % Mn is applied to a 0.5 % film without rescaling; with rescaling, the moment required at 0.5 %, if the whole splitting came from Mn, exceeds that of a Mn2+ ion.

**In plain language.** The authors managed to put manganese, a magnetic element, into thin crystals of a special semimetal while keeping electrons moving easily, which is useful. They then saw a hint that the manganese changes how the electrons behave. That hint could have other explanations, and the numbers offered to link it to manganese do not add up.

## 2. What the paper establishes

- Mn is incorporated in the films: the lattice contracts with flux and EDS shows Mn through a 5-6 % film (E-04, A-04, A-07).
- No second phase is seen by XRD, or by STEM and HAADF in the film examined (A-03, A-09); the films are smooth on (001), and (112) films are rough (A-06, A-12).
- Films up to about 5 % Mn have mobility of at least about 1e4 cm2/Vs at 2 K (C-01), with quantum oscillations in all plotted films (C-08).
- The moment per Mn at 1 T falls with Mn content, and hysteresis is open only at 15.6 % (B-02, B-03).
- A route to Mn-containing high-mobility films at a few per cent exists (E-07); the cited 72 meV calculation says what the paper says it does (D-07).

## 3. Main problems

### 3.1 Critical

No claim was rated Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The Mn origin of the splitting is not supported by the moment budget (D-06, D-04)

Supplementary Note 3 turns Zeeman energies of 22 and 29 meV into 1.8-2.4 muB per Mn by dividing by 72 meV and multiplying by 5.92 muB. The 72 meV belongs to 2 % Mn fully aligned, with 5.0 muB per ion (Ness et al., arXiv:2505.06662). Exchange splitting scales with concentration times aligned moment (Dietl and Ohno, arXiv:1307.3429). Calculation: full alignment gives about 17 meV at 0.5 % and 66 meV at 1.9 %. If the whole splitting came from Mn, as the Note assumes, the 0.5 % film would then need about 6.4 muB per Mn, above the 5 muB maximum; the 1.9 % film would need 2.2 muB, while Fig. 3b shows 0.6 +/- 0.2 muB at 1 T. The stated agreement with Fig. 3b therefore does not hold; at 1.9 % the Note's own 2.4 muB already disagrees with the plotted 0.6 muB, without any rescaling. The moment at the higher oscillation fields was not measured, which leaves room for the 1.9 % film but not the 0.5 % one. A second check (spherical-pocket estimate) finds that the two frequencies at 0.5 % hold about twice the Hall density, and their sum rule against the undoped film fails by about 45 % (the undoped film already shows a factor 1.5 against its Hall density, so the sum rule is the sharper test). To resolve: redo the conversion with concentration scaling, and measure M to the oscillation fields.

#### I-2: The second frequency is not yet shown to be robust or due to Mn (D-01, D-08)

Fig. 4e shows maxima at 12.8 and 19.3 T (0.5 %) and 12.8 and 21.3 T (1.9 %), against a single-peak width of about 7.5 T. At 0.5 % the lower maximum is about as tall as an unassigned feature at 36 T. The FFT parameters and raw oscillations are not given, and the measured 0.4 % film is absent from the panel. Undoped Cd3As2 crystals can also show two frequencies (Zhao et al., arXiv:1412.0330; higher density than here). The paper calls the signature preliminary and not definitive; what is shown is narrower still: two maxima in two films, Mn origin untested. To resolve: raw data, two-frequency fits over varied windows, replicates and angle dependence.

#### I-3: Composition above 10 % rests on the flux calibration (A-02)

No film above 6 % has a measured composition; the XRD shift per nominal per cent drops from about 0.16 to 0.03 deg between the last two steps. To resolve: RBS or EDS on the top-flux film.

#### I-4: Uniformity and high mobility are stated beyond the films examined (A-14, C-02)

Depth uniformity is shown for films near 5-6 % only, and transport stops at 8.3 %, where mobility is about 3500 cm2/Vs. The conclusion's "in excess of 15%" with retained high mobility is not shown. To resolve: profile and Hall data for the 15 % film, or restate as "up to about 5 %".

#### I-5: The role of As-rich flux has no control (A-11)

(001) orientation demonstrably gives smoother films. No Cd-rich or As/Cd series is reported; the comparison with the earlier Cd-rich work also changes buffer, thickness and system. To resolve: one Cd-rich (001) growth at the same Mn flux.

## 4. Minor and cosmetic points

- A-05: the interstitial explanation of the XRD nonlinearity is untested.
- A-08: the paper's "approximately twice that of the bulk layer": Fig. S2c gives about 2.5-3 times in atomic fraction and 3.5-5 times in Mn/(Mn+Cd); thickness is 5 nm in the text and 2-3 nm in the SI.
- A-10: the plotted channelled spectrum is at most a few per cent below the random one, against a quoted chi_min of about 80 %. Check the legend or normalisation.
- B-01, B-04, B-05: the 0.33 % moment has a 1-4 muB range; 5.92 muB is the effective moment, not the saturation moment (5 muB); the pairing picture is untested.
- C-04, C-06, C-07: mobility mechanisms are not separated from film-to-film scatter; the statement that Mn "does not add a potential that readily scatters electrons" sits against a sixfold fall.
- C-05: densities do not track the FFT frequencies across films.
- D-02, D-03, D-05: harmonics assignment untested; only the 3.1 % peak is clearly broadened; the Zeeman energies carry roughly +/-5 meV.
- D-10: the conclusion says rho_xy; the FFT is of rho_xx.
- E-01: reference [12] concerns n-type (In,Mn)As, not p-type Mn in GaAs.
- E-03: reference [19] reports 2 K mobilities of 970-3300 cm2/Vs from MBE films, not "<1000" from other methods.
- E-06: the formation energies are not shown.
- E-08: SI reference [2] reports growth at 150 C and does not support the 300 C statement.
- Table 1 and Fig. 1b differ at the top flux.

## 5. Concerns raised at intake

None; standard review. The intake question could not be asked.

## 6. References

[7] supports the 72 meV statement for 2 % Mn only. [18] and [28] support their use. [12] does not support its sentence. [19] contradicts the quoted mobility bound. SI [2] does not support its sentence. [12] was read as an abstract only; the others in full, mostly as preprints.

## 7. Methods

Standard growth, XRD, microscopy and transport, with incorporation well evidenced at a few per cent. Gaps: no in-film composition above 6 %; no magnetometry blank or M(T); FFT parameters and raw oscillations absent; one film per composition; no data statement. See `05_methods.md`.

## 8. What would settle the open questions

The first two items are the smallest set that would decide the electronic-structure question (there are no Critical findings).

1. Raw d2rho_xx/dH2 against 1/H for 0, 0.4, 0.5, 1.9 %, with two-frequency fits over varied windows and replicate films.
2. Redo SI Note 3 with concentration scaling; measure M(H) to the oscillation fields; test whether the splitting follows M and angle.
3. RBS or EDS and Hall data on the 8 % and 15 % films.
4. A Cd-rich (001) control growth.
5. Blank substrate and M(T), especially at 15.6 %.
6. ARPES, as the paper proposes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-04: Mn incorporated by MBE | established |
| A-02: compositions above 10 % | established in part |
| A-03: no secondary phases | established |
| A-14: uniform Mn distribution | established in part |
| C-01: mobility above 1e4 up to 5 % Mn | established |
| C-02: high mobility retained above 15 % | established in part |
| A-11: As-rich and (001) enable incorporation | established in part |
| D-01: second oscillation frequency emerges | established in part |
| D-08: preliminary Weyl-consistent evidence | established in part |
| E-07: a pathway to magnetic TSM films | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition from flux calibration | 1 | Supported | none | Medium |
| A-02 | More than 10 % Mn achieved | 2 | Partially Supported | Major | Medium |
| A-03 | No secondary phases | 2 | Supported | none | Medium |
| A-04 | Lattice contraction with flux | 1 | Supported | none | High |
| A-05 | Interstitials explain the nonlinearity | 2 | Unsupported | Minor | Medium |
| A-06 | Smooth films, no surface clustering | 1 | Supported | none | Medium |
| A-07 | Uniform Mn in the imaged film | 1 | Supported | none | Medium |
| A-08 | Thin Mn-rich surface layer | 1 | Partially Supported | Minor | Medium |
| A-09 | No clusters or ordering | 2 | Supported | none | Medium |
| A-10 | RBS channelling and defects | 1 | Partially Supported | Minor | Low |
| A-11 | As-rich growth and (001) are key | 2 | Partially Supported | Major | Medium |
| A-12 | (112) films are rough | 1 | Supported | none | Medium |
| A-13 | Surface layer is partly native oxide | 1 | Supported | none | Medium |
| A-14 | Uniform Mn in the films generally | 2 | Partially Supported | Major | High |
| B-01 | Dilute film near 2.5 muB per Mn | 1 | Partially Supported | Minor | Medium |
| B-02 | Moment per Mn falls with Mn content | 2 | Supported | none | Medium |
| B-03 | Hysteresis only at 15.6 % | 1 | Supported | none | High |
| B-04 | Reduced moment indicates antiparallel coupling | 2 | Partially Supported | Minor | Medium |
| B-05 | Maximal coupling at 8 %, frustration above | 2 | Unsupported | Minor | Medium |
| C-01 | Mobility above 10^4 up to 5 % Mn | 2 | Supported | none | High |
| C-02 | High mobility retained above 15 % | 2 | Partially Supported | Major | High |
| C-03 | Record 50,450 at 0.5 % | 1 | Supported | none | Medium |
| C-04 | Surfactant effect enables high mobility | 2 | Unsupported | Minor | Medium |
| C-05 | Electron density not altered | 2 | Partially Supported | Minor | Medium |
| C-06 | Mobility falls from alloy scattering | 2 | Partially Supported | Minor | Medium |
| C-07 | Mn adds little scattering | 2 | Unsupported | Minor | Medium |
| C-08 | Oscillations in all films | 1 | Supported | none | High |
| C-09 | Step-like Hall resistivity | 1 | Supported | none | Medium |
| D-01 | A second frequency appears at low Mn | 3 | Partially Supported | Major | Medium |
| D-02 | Shoulders are harmonics | 2 | Unsupported | Minor | Medium |
| D-03 | Broadening above 3.1 % | 2 | Partially Supported | Minor | Medium |
| D-04 | Aligned Mn splits Dirac points into nested surfaces | 3 | Unsupported | Major | Medium |
| D-05 | Zeeman energy from frequency ratio | 2 | Partially Supported | Minor | Medium |
| D-06 | Implied moment agrees with magnetization | 3 | Contradicted | Major | High |
| D-07 | Applied field emulates 2 % Mn | 2 | Supported | none | High |
| D-08 | Preliminary evidence for a Weyl-consistent change | 3 | Partially Supported | Major | Medium |
| D-09 | Mn clearly alters electronic properties | 1 | Supported | none | Medium |
| D-10 | Second frequency seen in rho_xy | 1 | Contradicted | Minor | High |
| E-01 | Mn is a p-type dopant in GaAs | 1 | Supported | none | High |
| E-02 | Earlier MBE attempt: Mn as surfactant | 1 | Supported | none | High |
| E-03 | Earlier films had mobility below 1000 | 1 | Contradicted | Minor | High |
| E-04 | Mn incorporated by MBE | 2 | Supported | none | High |
| E-05 | Electron density argues against many Mn_i | 2 | Supported | none | Medium |
| E-06 | Calculated formation energies | 2 | Cannot Evaluate | Minor | Low |
| E-07 | A pathway for magnetic TSM films | 2 | Supported | none | Medium |
| E-08 | SI: Mn compounds are grown at 300 C or above | 1 | Unsupported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ness et al. 2025 | full_text | confirmed |
| C-002 | Dietl and Ohno 2014 | full_text | confirmed |
| C-003 | Zhao et al. 2015 | full_text | confirmed |
| C-004 | Munekata et al. 1989 | abstract | confirmed |
| C-005 | Xiao et al. 2022 | full_text | confirmed |
| C-006 | Sadowski et al. 2001 | full_text | confirmed |
| C-007 | Leahy et al. 2024 | full_text | confirmed |
| C-008 | Wang et al. 2020 | full_text | confirmed |

## Appendix C: Limits of this review

- [12] read as abstract only. [7], [18], [28], SI [2], Zhao and Dietl read as arXiv versions.
- Other references were not opened; those without a looked-up identifier were not record-checked.
- No raw data: FFT robustness could not be tested. Values read from plots carry the stated reading uncertainty.
- The carrier-count estimates assume spherical, spin-resolved pockets and two Dirac nodes; anisotropy changes their absolute size.
- The concentration scaling assumes the linear mean-field exchange picture and the 2 % calibration of [C-001].
