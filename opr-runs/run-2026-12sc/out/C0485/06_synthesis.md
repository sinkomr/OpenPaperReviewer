# Review of "Decoupling Josephson Coupling and Supercurrent Nonreciprocity in Twisted NbSe2/NbSe2 van der Waals Junctions"

| | |
|---|---|
| Paper | arXiv:2607.06304v2 |
| Notices on the paper | none found on arXiv; a published version (Nano Letters, doi:10.1021/acs.nanolett.6c03685, 23 October 2026) exists, with no correction found [C-010] |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport in stacked NbSe2/NbSe2 junctions at several twist angles and concludes that twist controls the Josephson coupling but not the supercurrent diode effect, which it assigns mainly to interface disorder. The measurements show a junction near 30° whose zero-voltage current is about fifty times smaller than the others', efficiencies of about 1% or less at 0.07 T in the strongly coupled junctions, and large, irregular efficiencies in one weak and one unbaked junction. The attribution to disorder is not established: disorder is not measured in the weak junction D, the only one of A to F near 30°, and its efficiency takes opposite signs at the same nominal field in two figures. It is also not shown that the roughly 1 mA currents of the other junctions are Josephson currents of the twisted interface.

**In plain language.** The authors stacked two thin superconducting crystals at different rotation angles and measured how much current crosses without resistance, and whether it differs between the two directions. One device at about 30° carries far less current than the rest. The evidence that any one-way behaviour comes from a dirty interface rather than from the angle, or from measurement noise, rests on two devices and does not separate these.

The finding to check first: all four junctions in Fig. 1c, including the weak one while it is already resistive, show switching jumps at about the same current of 1.1 to 1.4 mA.

![Current-voltage curves of Junctions A to D at 2 K](figures/fig1c.png)

*What to look at: the gold curve (Junction D, quoted critical current about 22 µA) has hysteretic plateaus near ±1.2 mA, where A to C switch. From Fig. 1c of Lee et al., arXiv:2607.06304v2; cropped and rescaled.*

## 2. What the paper establishes

- Stacked NbSe2 junctions were made in a glovebox with continuous-looking interfaces (A-04; A-03 in part).
- The AB reference value and the Josephson-energy orders of magnitude recompute (B-05, B-09).
- Junction A's dV/dI map is symmetric in current and field, its η stays within about 1% to 3 T (C-01, C-06), and the boundaries of A to C do not visibly change with field angle (C-10).
- D's field response is stronger and irregular (C-04, C-08); all boundaries shrink monotonically with temperature (D-01); A to C show η near zero with temperature at 0.07 T (D-04).
- The unbaked junction R has a sharply structured field dependence (F-03), and non-uniform current flow can in principle mimic a diode (F-05).

Plotting η against field strength, field angle and temperature is good practice and is what lets a reader assess the small-signal claims.

## 3. Main problems

### 3.1 Critical

#### I-1: Disorder as the dominant origin of the diode response is not established (F-07, F-06, C-05, C-09, D-03, F-01, F-02)

The case rests on D and R. Of Junctions A to F only D is near 30°, so angle, weak coupling and any disorder cannot be separated, and no measurement shows D to be more disordered: its TEM panel looks like the others. D's η at 0.07 T and 2 K is about +7% in Fig. 5b and -7.6% in Fig. 6f, (neither states the field direction), and changes sign between 10° steps in Fig. 3e. Noise on a 22 µA current could look like this; the error bars in Fig. 2e are smaller than the scatter but are not explained. Fig. 1d also shows an undiscussed asymmetry of about 8% at 2 K with no field stated. R is a single unbaked device with no matched control, stated angle, resistance or images, and the bakeout is not described; its plotted maximum is about 25% ("approaching 30%"). The authors could reply that §3.6 places R in the same near-30° regime as D, so that R against D isolates the bakeout. That is one device against one, with R's angle unreported, and it does not show that disorder outranks twist in D. Monotonic temperature dependence (D-03) does not identify a mechanism, and D's normalised Ic(T) does not resemble the others (D-02). Ren et al. report, for the same material, that twist angle controls the diode efficiency and enhances it near 30° [C-002] (abstract only); the paper cites that work without discussing the conflict. Resolution: baked and unbaked series at 0° and 30° with several devices each and switching-current statistics.

### 3.2 Major

#### I-2: The strong-coupling currents are not shown to be those of the twisted interface (E-01, E-02, E-04, B-06, B-07, C-03)

Three observations point the same way. D, while resistive, still shows hysteretic jumps at about ±1.2 mA (Fig. 1c). A to C show no Fraunhofer minima up to 3 T: for a width of about 4 µm the first zero is expected between about 10 mT and 0.8 T, depending on the effective magnetic thickness (0.6 to 55 nm). IcRn of 5.9 to 6.4 mV exceeds not only the Ambegaokar-Baratoff value but the ballistic short-junction maximum πΔ/e = 3.5 to 4.1 mV [C-009] for the paper's own gap. A current limited by a flake section, contact or lead would explain all three; this is a hypothesis, which a flake critical-current measurement would test. Farrar et al. made that check with extra voltage probes [C-001]; none is reported here. What survives: D's zero-voltage current is far below the others', and if A to C are limited elsewhere their interface currents are at least that large. The specific Vc values, the maxima at 0°/60° and the |cos 3θ| curve do not follow. The curve also misses points (45°: 4.6 against 5.9 mV), and a six-fold s-wave gap cannot give a zero at 30°; a |cos 3θ| zero needs a sign-changing gap.

#### I-3: The nonreciprocity of the strongly coupled junctions is measurable, and the tests for twist independence are weak (C-02, C-12, E-05, E-06)

Fig. 2e shows Junction B's η running smoothly from -6.5% at -3 T to +8.4% at +3 T, odd in field; Fig. 3e shows Junction A's η following a smooth ±1% sinusoid in field angle. The paper notes that B's η increases slightly at high field (§3.2) and that A's is finite but extremely small (§3.3), yet concludes η is near zero in all cases. Both are parity signatures that others use to identify intrinsic magnetochiral diode effects [C-006]; a field tilt or self-field could also produce them, and the paper tests neither. The angular null for B at 0.07 T cannot probe a field-linear effect, which would be only about 0.2% there. Twist independence therefore stands only as: at 0.07 T, about 1% or less in the five junctions with IcRn of 4 to 6 mV (E and F taken from Fig. 5). The one junction with a large change in coupling is also the one with a large change in η, so "decoupling" holds only over a narrow range of coupling.

#### I-4: The twist angles cannot be verified (A-02)

Fig. 1b shows only layer fringes, which do not fix in-plane orientation. The analysis is said to be in the Supporting Information, which was not available. Nominal and estimated angles differ by up to about 7°.

#### I-5: The reinterpretation of other reports is not carried out (F-08)

No published result is reanalysed, and the cited reports with other mechanisms (cuprate time-reversal breaking [C-015]; twist control in NbSe2 [C-002]) and a field-free NbSe2 diode [C-005] are not confronted. A caution to exclude disorder and noise artefacts is reasonable.

## 4. Minor and cosmetic points

- The statement that field orientation induces no measurable nonreciprocity does not hold strictly for A, which shows a ±1% sinusoid (C-11); §3.3 already calls A's η finite but extremely small.
- β for Junction A recomputes to 23, not 7.1; the underdamped conclusion is unaffected (B-02). C = 0.25 pF implies εr = 1.
- D's β = 0.14, IcRn = 0.26 mV and Fig. 5a's 0.17 mV cannot be reconciled from the stated inputs (B-03, B-08).
- The text's IcRn range 4.6 to 6.2 mV differs from Fig. 5a's 5.9 to 6.4 mV (B-06). Ic of A appears as 1.12, 1.17, about 1.25 and about 1.35 mA (B-01).
- D's Ic(T) falls much faster than A to C (D-02); D's η(T) is within its scatter (D-05, D-06); the hysteresis-heating trend is not quantified (B-04).
- Field angle is γ in the figures and θ in §2; the Supporting Information link is a placeholder ("doi/XXX").
- "Below 8%" is marginally exceeded by B (C-07); 60° periodicity in field angle is not an established expectation (C-13).
- R's twist angle and temperature data are not given (F-04); the stacking angle is set only approximately (A-01).
- Reference 12 could not be found as listed (E-03); reference 17's first author is Cheng, not Chen, with pages 5316-5324 [C-013]; reference 11's pages are 7701-7709 [C-014]. Crossref also lists a correction to reference 22 [C-016]; its content was not read.

## 6. References

- Farrar et al. [C-001] supports a twist dependence of NbSe2 junction behaviour, with the momentum-space explanation offered as a hypothesis.
- Ren et al. [C-002] (abstract) reports the opposite of twist-independent diode efficiency.
- Reference 12 is not findable as listed; Klemm et al. [C-004] treats the theory and Li et al. [C-003] found no twist dependence in a cuprate (both abstracts).
- Ma et al. [C-005] (abstract) and Kim et al. [C-006] report diode effects in vdW junctions; Kim et al.'s parity criteria are used above.
- Zhao et al. [C-007] shows in-plane interference in an NbS2 junction. Yabuki et al. [C-011] (abstract) made NbSe2 junctions without heat treatment.
- Beenakker and van Houten [C-009] and Ambegaokar and Baratoff [C-008] (abstracts) give the limits used.
- Villani et al. [C-012] shows disorder can cause a diode effect in graphene junctions. Zhao et al. [C-015] (abstract) is on cuprates.

## 7. Methods

Transport lacks a check that the measured current is the junction's, and interference is not resolved. Diode metrology lacks a stated sweep protocol, repeats and parity or tilt tests, though plotting three dependences is sound. There is one junction per condition and no matched control for degradation. Interfaces shown in TEM are continuous; the angle analysis is unavailable. AB and Josephson-energy numbers recompute; β does not; no raw data are deposited.

## 8. What would settle the open questions

1. Flake and lead critical currents, and Rn and area, for every junction (smallest set for I-2).
2. Switching-current histograms of Ic+ and |Ic-| at ±B in D and R; several baked and unbaked junctions at 0° and 30° (smallest set for the Critical finding).
3. Fine-step Ic(B) to show Fraunhofer interference.
4. Field-strength, angle and tilt dependence of η in A and B at 2 to 3 T.
5. Diffraction evidence for each twist angle and composition profiles across interfaces.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: TEM determines twist angle | not established |
| E-01: Coupling depends on twist | established in part |
| E-05: Efficiency small and twist independent | established in part |
| E-06: Coupling and nonreciprocity decoupled | established in part |
| F-02: Efficiencies approaching 30% | established in part |
| F-06: Enhanced responses only in disordered weak junctions | established in part |
| F-07: Disorder is the dominant origin | not established |
| F-08: Benchmark for reported diode effects | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Controlled alignment | 1 | Partially Supported | Minor | High |
| A-02 | TEM determines twist angle | 1 | Cannot Evaluate | Major | Medium |
| A-03 | Clean interfaces | 1 | Partially Supported | Minor | Medium |
| A-04 | Normal state and transition | 1 | Supported |  | Medium |
| B-01 | Junction A: Ic and hysteresis | 1 | Partially Supported | Minor | High |
| B-02 | McCumber parameter of A | 1 | Contradicted | Minor | High |
| B-03 | Junction D overdamped | 1 | Unsupported | Minor | Medium |
| B-04 | Heating and hysteresis | 1 | Unsupported | Minor | Medium |
| B-05 | AB reference value | 1 | Supported |  | High |
| B-06 | IcRn of A to C | 2 | Partially Supported | Major | High |
| B-07 | Attribution to ballistic transparency | 2 | Contradicted | Major | Medium |
| B-08 | Junction D weakly coupled | 1 | Partially Supported | Minor | High |
| B-09 | Josephson energy ratios | 1 | Supported |  | High |
| C-01 | Junction A field map symmetric | 1 | Supported |  | High |
| C-02 | No measurable JDE in B and C | 2 | Contradicted | Major | High |
| C-03 | Envelope of the field dependence | 2 | Partially Supported | Major | Medium |
| C-04 | Junction D field response | 1 | Supported |  | Medium |
| C-05 | Cause of D's field response | 2 | Unsupported | Major | High |
| C-06 | Junction A efficiency negligible | 1 | Supported |  | Medium |
| C-07 | B and C below 8% | 1 | Partially Supported | Minor | High |
| C-08 | Junction D irregular efficiency | 1 | Supported |  | High |
| C-09 | Irregularity implies extrinsic diode effect | 2 | Unsupported | Major | Medium |
| C-10 | Phase boundaries independent of field angle | 1 | Supported |  | High |
| C-11 | No field-orientation-induced nonreciprocity | 2 | Partially Supported | Minor | High |
| C-12 | Absence of intrinsic JDE from 0.07 T data | 2 | Partially Supported | Major | High |
| C-13 | No symmetry in D's angular dependence | 1 | Partially Supported | Minor | Medium |
| D-01 | Boundaries shrink with temperature | 1 | Supported |  | High |
| D-02 | D resembles strong junctions in T | 1 | Contradicted | Minor | High |
| D-03 | Common mechanism, interfacial difference | 2 | Unsupported | Major | High |
| D-04 | A to C efficiency near zero with T | 1 | Supported |  | High |
| D-05 | D efficiency follows switching current | 2 | Unsupported | Minor | High |
| D-06 | No anomalous T dependence | 2 | Unsupported | Minor | Medium |
| E-01 | Coupling depends on twist | 2 | Partially Supported | Major | Medium |
| E-02 | |cos 3θ| form | 2 | Unsupported | Major | High |
| E-03 | Twist-junction framework | 1 | Partially Supported | Minor | Medium |
| E-04 | Trend confirms momentum-space control | 2 | Unsupported | Major | Medium |
| E-05 | Efficiency small and twist independent | 2 | Partially Supported | Major | High |
| E-06 | Coupling and nonreciprocity decoupled | 2 | Partially Supported | Major | Medium |
| F-01 | Omitting bakeout enhances the response | 2 | Partially Supported | Major | High |
| F-02 | Efficiencies approaching 30% | 2 | Partially Supported | Major | High |
| F-03 | Irregular Ic(B) in degraded junction | 1 | Supported |  | High |
| F-04 | No accompanying twist change or new state | 1 | Cannot Evaluate | Minor | High |
| F-05 | Current non-uniformity mimics diode | 1 | Supported |  | Medium |
| F-06 | Enhanced responses only in disordered weak junctions | 2 | Partially Supported | Major | Medium |
| F-07 | Disorder is the dominant origin | 2 | Unsupported | Critical | Medium |
| F-08 | Benchmark for reported diode effects | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Farrar et al. 2021 | full text (preprint) | confirmed |
| C-002 | Ren et al. 2026 | abstract | confirmed |
| C-003 | Li et al. 1999 | abstract | confirmed |
| C-004 | Klemm et al. 1998 | abstract | confirmed |
| C-005 | Ma et al. 2025 | abstract | confirmed |
| C-006 | Kim et al. 2024 | full text (preprint) | confirmed |
| C-007 | Zhao et al. 2022 | full text (preprint) | confirmed |
| C-008 | Ambegaokar and Baratoff 1963 | abstract | confirmed |
| C-009 | Beenakker and van Houten 1991 | abstract | confirmed |
| C-010 | Published version of this paper | full text | confirmed |
| C-011 | Yabuki et al. 2016 | abstract | confirmed |
| C-012 | Villani et al. 2026 | full text | confirmed |
| C-013 | Cheng et al. 2022 (ref 17) | abstract | confirmed |
| C-014 | Gasparutti et al. 2020 (ref 11) | abstract | confirmed |
| C-015 | Zhao et al. 2023 | abstract | confirmed |
| C-016 | Correction to ref 22 | metadata | unverified |

## Appendix C: Limits of this review

- The Supporting Information was not available (arXiv v2 has no ancillary files; the publisher is refused by the network settings, PubMed Central served a browser check, and Europe PMC's supplementary service failed). Junctions E and F, the TEM twist analysis and anything else there were not assessed.
- The review is of arXiv v2. The published version adds text, a Fig. 6 panel, SI sections and a further ~30° junction [C-010]; verdicts do not take those additions into account. Its main text was read only to note differences.
- Ren, Ma, Yabuki, Li, Klemm, Beenakker, Ambegaokar-Baratoff, Zhao (2023), Cheng and Gasparutti were read as abstracts only. The correction to reference 22 appears only as a bibliographic record.
- Values were read from plots with the uncertainties stated; raw data were not available. The Fraunhofer estimate assumes a roughly square junction and uniform current.
