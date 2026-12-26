# Review of "Multi-polar Order Engineering Enables Near-ideal Efficiency in Lead-free Energy Storage Perovskite"

| | |
|---|---|
| Paper | arXiv:2612.05652, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports NaNbO3-(Ba,Ca,Sr)(Zr,Ti)O3 ceramics and, at x = 0.16, a slim loop with η ≈ 95 %, Wrec ≈ 12 J/cm³ and Eb = 729 kV/cm. Those loop and breakdown results are the solid part: the composition series improves strongly, and the plotted loop and Weibull data agree with the stated values within reading error. The explanatory claims do not follow from the data. No ionicity is quantified, the "first evidence of electron-cloud polarization" conflicts with earlier charge-density work, and the proposed dual mechanism rests on unfitted spectra. The pair of values is competitive, but neither is a record, as the paper's own comparison chart and published lead-free bulk ceramics show. For pulsed-power use, the plotted discharge data give about 40 ns (not 31 ns) at room temperature, and only a third to a half of the plotted discharge energy density in the stated specimen geometry.

**In plain language.** The team made a lead-free ceramic that stores a lot of energy and gives most of it back. The measurements showing that look reasonable, though they are from small samples near their breakdown limit. The claims about why it works, and that it beats everything else, are not shown.

## 2. What the paper establishes

- The series shows a large, monotonic improvement in breakdown field, with Weibull data for every composition (F-01, F-13; Fig. 5a), and a slim unipolar loop at x = 0.16.
- The 600 °C resistance rises by more than a decade from NN to x = 0.16, and the dominant -Z'' and M'' peaks come together (E-02, E-04).
- The O K-edge peak position is unchanged while its intensity falls (D-01).
- The stated configurational entropies and tolerance-factor range recompute (A-01, A-03).
- The simulation shows polar regions shrinking and separating with dilution (B-02), and the measured peak current varies by ±4 % about its mid-value from 25 to 150 °C (F-09).
- Methods done well: a four-composition series with NN as reference, discharge traces at several fields and temperatures, -Z'' and M'' both shown, and the low Zr in ICP-OES reported.

## 3. Main problems

### 3.1 Critical

#### I-1: The electronic mechanism is not measured (D-02, D-08; also D-05, D-09)

The abstract says XAS "quantifies" an Nb-O ionicity enhancement. Fig. 3i is three O K-edge spectra in arbitrary units with no integral, fit or ionicity value. Going from x = 0 to 0.16 replaces 16 % of Nb with Ti and Zr. All three are d⁰, but the O K edge sums over every cation the oxygen bonds to, and Zr 4d states sit higher than the main peak [C-006], so a fall of about 10 % cannot be assigned to Nb-O. The elongation "enhancing local dipoles" comes from a 0.03 Å shift of an unfitted, phase-uncorrected Fourier-transform peak. No dipole moment or switching time is measured, and the one reference cited for the dual mechanism is a review of hidden order in correlated insulators [C-007]. The ns discharge is a circuit response, about seven orders slower than electronic polarization. A simpler account, relaxor dilution of the polar phase, is not excluded. **Resolve with:** composition-corrected edge analysis, fitted EXAFS, and computed or measured dipoles.

#### I-2: "First direct evidence" of electron-cloud polarization (D-03)

XAS averaged over all oxygen sites does not image an electron cloud. Charge densities of ferroelectric PbTiO3 and BaTiO3 were obtained by synchrotron diffraction in 2001 [C-004], and 4D-STEM imaged charge density and ferroelectric polarization at a SrTiO3/BiFeO3 junction in 2019 [C-005] (both read as abstracts).

### 3.2 Major

#### I-3: The "record" claim holds only for the combination (F-02)

The paper's own Fig. 5c plots 13.8 J/cm³ (at 82.4 %) [C-010]. Lead-free bulk ceramics have been reported at 13.3 J/cm³ and 92.4 % in the paper's ref. [26] [C-002], and 16.2 J/cm³ and 92 % in January 2026 [C-003]. Lead-free multilayers reach 20.8 J/cm³ at 97.5 % [C-001]. None of these beats both 12 J/cm³ and 95 %, so the pair remains competitive; "record" for each does not stand.

#### I-4: Discharge time and discharge energy (F-06, F-08)

From Fig. 5d, ∫i²R dt for the 400 kV/cm trace reaches 90 % at 39 ns. In Fig. 5e the 25-70 °C curves are near 85 % at 31.3 ns and reach 90 % near 40 ns; only the 150 °C curve meets about 31 ns. The same traces, with 1 mm electrodes and 0.1 mm thickness, give 2.0×10⁻⁴ J / 7.85×10⁻⁵ cm³ = 2.5 J/cm³ at 400 kV/cm and about 1.8 J/cm³ at 350 kV/cm (the peak current matching Fig. 5f at 25 °C), against 5.6 J/cm³ in Fig. 5e. A discharge specimen about 0.03-0.045 mm thick, instead of the stated 0.1 mm, would reconcile them and may well be the explanation; none is stated. **Resolve with:** geometry, field, circuit and raw i(t).

#### I-5: Distortion, lattice size and the microscopy (C-03, C-04, C-05)

The abstract's homogenization rests on NN data that are only in missing supplementary figures, with no precision floor. A 0.01 nm (2.5 %) B-B contraction rests on missing Fig. S14, is unexpected given the larger average cations added, and no XRD lattice parameters are given. That +y-oriented nanoregions determine performance rests on one 2D image set of one composition.

#### I-6: EXAFS second peak assigned to Nb-Nb (D-06)

The 1.6-2.1 Å apparent-distance peak lies inside the figure's own "First shell" window, and Fig. 3k places Nb-Nb near 2.8-3.5 Å. The "reduced B-B bond distortion" drawn from it does not follow.

#### I-7: Electrical microstructure (E-03, E-05, E-06)

The x = 0.16 spectra at 600 °C are close to a single relaxation. That this raises room-temperature breakdown and gives ns discharge is not tested. Capacitances estimated from the M'' peaks (5×10⁻¹¹ to 5×10⁻¹⁰ F/cm) do not show a grain-boundary-to-grain transition. The claim to pioneer electrical-microstructure control is contradicted by ref. [26] [C-002].

#### I-8: Phase-field "design" and "confirmation" (B-01, B-04)

The model for BCS is not specified beyond a Ba1-xSrxTiO3 potential [C-012], no prediction preceding experiment is shown, and reversibility is judged by eye between states at different points of the cycle.

#### I-9: Application, comparison, sustainability and scale (F-03, F-12, G-02, G-03)

The "commercial PLZT" comparison cites laboratory ceramics [C-008]. Single measurements on about 1 mJ coupons, with no cycling or lifetime data, do not validate power-electronics use. No cost or life-cycle estimate is given. Methods list high-purity laboratory reagents, not industrial-grade feedstock.

## 4. Minor and cosmetic points

- Page 10 says distortion and bond fluctuation increase, then gives ranges that shrink fourfold from NN to x = 0.16; "reduced" is evidently meant (C-02).
- "Exploiting the electron cloud's low mass" is not tied to any measurement; the ~40 ns discharge is a circuit response (D-09).
- UF bar and "237-fold" for x = 0.16 disagree with Wrec/(1−η): 218 and about 326-fold, or η = 92.5 % (F-04).
- Loop field, frequency and repeat count are not stated; the loop field has a fitted failure probability near 43 % (F-01, F-13; Topic 1).
- "Varied < 9.3 %" is a half-range; the energy falls 17 % and the peak current 7.7 % (F-10).
- Eq. (16) lacks the √2 (A-04); Eq. (13) has the exponent's sign reversed; "Equation (3)" should be (15).
- DRT τ3 = 80.72 µs (1.97 kHz) against a -Z'' peak near 1.2 kHz; the algorithm-independence check is circular (E-01).
- "Spherical" simulation region is a single 256 × 256 layer (B-03).
- Fig. 3e,f scale bars read 0.2 nm; Fig. 4d abscissa units are wrong.
- Claims that could not be evaluated without the supplement: A-05, A-07, A-08, C-03, C-04, D-07, F-07, F-11.
- Others: A-02, A-06, B-03, B-05, C-01, C-06, D-04, E-01, F-05, G-01.
- The arXiv listing abstract omits "<" before 32 ns and the ±4 % clause.

## 6. References

[26] and [33] report what is taken from them, but [26] also undercuts the novelty and record statements. [17] matches its plotted point. [37] does not support the sentence it is attached to. [30] is a laboratory ceramic, not commercial PLZT. [32] is a potential for a different titanate. [35] supports reading O K intensity as covalency, but not assigning a change in a mixed-cation oxide to Nb-O alone. [31] could not be read; [9] could be read only as an abstract, which does not give the plotted value; [36] as an abstract.

## 7. Methods

Loops and Weibull statistics are usable but lack conditions and uncertainties (Topic 1). The discharge analysis is internally inconsistent as plotted (Topic 2). STEM and XAS lack the controls and fits their conclusions need (Topics 3, 4). Impedance trends are clear; assignments and extrapolation are not (Topic 5). The simulation cannot be reproduced from the text (Topic 6). The synthesis route is well described; no data, code or supplement is available with the preprint (Topic 7).

## 8. What would settle the open questions

The first two address the Critical findings; the third addresses the record claim.

1. Quantified O K and Ti/Nb edge analysis separating the cations, fitted EXAFS, and DFT or measured dipoles.
2. A statement of prior charge-density work and of what XAS adds, or withdrawal of "first".
3. A stated comparison class for performance, without "record" where higher values exist.
4. Raw i(t), specimen geometry, field and circuit for Fig. 5d-f.
5. Wrec and η at derated fields on several samples, plus cycling and DC-bias lifetime.
6. Supplementary material, XRD lattice parameters and multi-image STEM statistics.
7. Fitted impedance R and C versus temperature.
8. Phase-field inputs for each composition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: η = 94.5 % at x = 0.16 | established |
| F-13: Wrec = 12 J/cm³ | established |
| F-09: ±4 % peak current, 25-150 °C | established |
| F-02: record η and Wrec | established in part |
| B-01: simulation-guided design | established in part |
| B-04: simulation confirms reversibility | established in part |
| D-02: XAS quantifies ionicity | not established |
| D-03: first evidence of electron-cloud polarization | contradicted |
| C-03: STEM confirms homogenization | not established |
| D-08: dual atomic-electronic mechanism | not established |
| E-05: microstructure unification delivers response | established in part |
| F-06: 90 % discharge in 31.3 ns | established in part |
| F-03: surpasses commercial PLZT | established in part |
| F-12: validated for EV power electronics | established in part |
| G-02: no rare earths, lower cost and impact | established in part |
| G-03: industrial precursors, scalable | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Configurational entropy values | 1 | Supported |  | High |
| A-02 | Entropy not a driver | 2 | Unsupported | Minor | Medium |
| A-03 | Tolerance factor below 0.97 | 1 | Supported |  | Medium |
| A-04 | Tolerance-factor equation | 1 | Contradicted | Minor | High |
| A-05 | Grain size | 1 | Cannot Evaluate | Minor | High |
| A-06 | Grain refinement causes higher Eb | 2 | Unsupported | Minor | Medium |
| A-07 | ICP-OES stoichiometry | 1 | Cannot Evaluate | Minor | High |
| A-08 | Relaxor transition | 2 | Cannot Evaluate | Minor | High |
| B-01 | Simulation-guided design | 2 | Partially Supported | Major | Medium |
| B-02 | Simulated domain break-up | 1 | Supported |  | Medium |
| B-03 | Spherical simulation region | 1 | Contradicted | Minor | High |
| B-04 | Simulated reversibility | 2 | Partially Supported | Major | Medium |
| B-05 | Simulation matches STEM | 2 | Unsupported | Minor | Medium |
| C-01 | A-site substitution homogeneity | 1 | Partially Supported | Minor | Medium |
| C-02 | Distortion said to increase | 2 | Contradicted | Minor | High |
| C-03 | STEM confirms homogenization | 2 | Cannot Evaluate | Major | Medium |
| C-04 | B-B contraction and smaller cell | 2 | Cannot Evaluate | Major | Medium |
| C-05 | +y PNRs determine performance | 3 | Unsupported | Major | Medium |
| C-06 | Angular fluctuation gives high η | 3 | Unsupported | Minor | Medium |
| D-01 | Edge position unchanged | 1 | Supported |  | High |
| D-02 | XAS quantifies ionicity | 3 | Unsupported | Critical | High |
| D-03 | First evidence of electron-cloud polarization | 3 | Contradicted | Critical | High |
| D-04 | Previously unexplored | 3 | Unsupported | Minor | Low |
| D-05 | EXAFS elongation and dipoles | 2 | Unsupported | Major | Medium |
| D-06 | Second peak assigned to Nb-Nb | 2 | Contradicted | Major | High |
| D-07 | Wavelet intensities | 2 | Cannot Evaluate | Minor | Medium |
| D-08 | Dual enhancement mechanism | 3 | Unsupported | Critical | High |
| D-09 | Electron mass sets response | 3 | Unsupported | Minor | High |
| E-01 | DRT peaks algorithm-independent | 1 | Unsupported | Minor | Medium |
| E-02 | Resistivity rises with x | 2 | Supported |  | Medium |
| E-03 | Grain boundary to grain transition | 2 | Unsupported | Major | Medium |
| E-04 | Z'' and M'' peaks overlap | 1 | Supported |  | High |
| E-05 | Unified dynamics deliver performance | 3 | Partially Supported | Major | Medium |
| E-06 | First use of electrical microstructure | 3 | Contradicted | Major | High |
| F-01 | η = 94.5 % at x = 0.16 | 2 | Supported |  | Medium |
| F-02 | Record η and Wrec | 3 | Partially Supported | Major | Medium |
| F-03 | Surpasses commercial PLZT | 2 | Partially Supported | Major | Medium |
| F-04 | Fold improvements | 1 | Contradicted | Minor | High |
| F-05 | Leading position | 2 | Partially Supported | Minor | Medium |
| F-06 | 90 % delivery in 31.3 ns | 2 | Partially Supported | Major | Medium |
| F-07 | Superior discharge speed | 2 | Cannot Evaluate | Minor | Medium |
| F-08 | Absolute Wdis in Fig. 5e | 2 | Contradicted | Major | Medium |
| F-09 | ±4 % peak current | 2 | Supported |  | Medium |
| F-10 | Energy variation below 9.3 % | 1 | Partially Supported | Minor | High |
| F-11 | x = 0.19 deteriorates | 1 | Cannot Evaluate | Minor | High |
| F-12 | Validated for EV power electronics | 3 | Partially Supported | Major | High |
| F-13 | Wrec = 12 J/cm3 at x = 0.16 | 2 | Supported |  | Medium |
| G-01 | Lead-based dominance | 1 | Partially Supported | Minor | Low |
| G-02 | Cost and environment | 2 | Partially Supported | Major | Medium |
| G-03 | Industrial-grade precursors, scalable | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. 2024, Science | abstract | confirmed |
| C-002 | Fan et al. 2025, Nat. Commun. | full_text | confirmed |
| C-003 | Xie et al. 2026, Nat. Commun. | abstract | confirmed |
| C-004 | Kuroiwa et al. 2001, PRL | abstract | confirmed |
| C-005 | Gao et al. 2019, Nature | abstract | confirmed |
| C-006 | Frati et al. 2020, Chem. Rev. | full_text | confirmed |
| C-007 | Pourovskii et al. 2025, Nat. Rev. Mater. (preprint read) | full_text | confirmed |
| C-008 | Xu et al. 2020, J. Am. Ceram. Soc. | abstract | confirmed |
| C-009 | Liao et al. 2022, J. Eur. Ceram. Soc. | metadata | unverified |
| C-010 | Chen et al. 2023, Nano-Micro Lett. | abstract | confirmed |
| C-011 | Gao et al. 2024, Adv. Mater. | abstract | confirmed |
| C-012 | Huang et al. 2018, Appl. Phys. Lett. | abstract | confirmed |
| C-013 | Timoshenko and Roldan Cuenya 2021, Chem. Rev. | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figures S1-S24 and Tables S1-S2 were not available (no ancillary files; no published version located).
- Values read from figures carry digitisation error; the discharge and loop integrations are this review's own.
- Several sources were read only as abstracts; [31] only as a title; [37] as a preprint; [35] only in part.
- Shannon radii, the impedance capacitance criterion and microscopy practice are recalled, not checked in this run.
- No search could show that XAS had never been used on energy-storage dielectrics or had been.
- Background references were not individually checked.
