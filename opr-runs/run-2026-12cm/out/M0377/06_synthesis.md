# Review of "Significant and extremely fast sodium storage in graphite-beta-alumina composites via job-sharing"

| | |
|---|---|
| Paper | arXiv:2611.38500v1 |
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

The paper reports that ball-milled and spark-plasma-sintered graphite/Na-β″-alumina composites take up sodium (up to "NaC12") with effective diffusion coefficients near 10-4 cm2/s, and attributes this to job-sharing interfacial storage. Titration and coulometry do show Na uptake by composite pellets at 300 °C. The comparison with the best hard carbon does not hold, the room-temperature diffusion coefficient is not established and the mechanism is not demonstrated: most of the 300 °C charge is passed at 0 V, the potential of sodium metal; the 25 °C data end at about NaC29, not NaC12; capacities are per gram of graphite in an electrode that is 80 wt% alumina; and the model's stated thickness-composition pairs would need one Na per carbon atom on each platelet face. Intercalation into graphite and trapped Na metal are not excluded, although the paper's own XRD and a figure caption point to both as possibilities.

**In plain language.** The authors mixed graphite with a ceramic that conducts sodium and saw the mixture absorb sodium. How much it can give back, and where the sodium sits, is not shown. Much of the measured amount could be ordinary sodium metal. The material does not match the best carbon electrodes on the figures shown.

## 2. What the paper establishes

- Pure β″-alumina takes up no measurable excess Na (A-04), and the cited graphite study gives a bulk value of order NaC130 (A-05).
- Composite pellets with 40-80 wt% β″ in contact with Na at 300 °C yield more titratable Na per carbon than unprocessed graphite powder (part of B-01).
- At 300 °C a composite cell accepts roughly 30-40 mAh per g graphite above about 10 mV (part of C-01); at 25 °C charge equal to NaC28-29 is passed (part of C-02).
- The voltage relaxation of millimetre pellets has a slow tail of a few hundred seconds or less, which at 300 °C corresponds to about 10-4 cm2/s if the diffusion length is about 3 mm (E-02). If so, it is far above published hard-carbon values (part of E-04).
- The low-charge voltage curve is compatible with an interfacial model (part of D-01, D-06). The γ slopes can be reproduced from the plots, and XRD shows both phases survive sintering.

## 3. Main problems

### 3.1 Critical

#### I-1: "Comparable with the best hard carbon" (C-03)

No hard-carbon value or source is given. The composite reaches 189 mAh/g at 300 °C and 78 mAh/g at 25 °C (Fig. 2b) per gram of graphite, or about 38 and 16 mAh per gram of composite. A hard carbon reaches 478 mAh/g reversibly [C-002]. The composite values are one-way charge, much of it at 0 V. Reversible capacity per electrode mass, with a positive voltage cut-off, would resolve this.

#### I-2: Mechanism is not demonstrated (F-01, F-02, D-06, D-04)

No experiment locates Na+ or electrons. The compositions in Table S2-1 obey x = N/2 for platelets of N layers, that is about 38 Na/nm² on each face, about six times a single-face NaC6 layer. The total charge would need sheets only a few layers thick, which is not shown, and the fits cover a few per cent of the charge. The graphite (002) line is displaced after sodiation (Fig. S4-5), and the authors' own graphite study finds intercalation at these temperatures [C-001]; Fig. S4-3's caption reports residual Na metal. Capacity scaling with measured interface area, and XRD/NMR on metal-free samples, would test the mechanism.

#### I-3: Room-temperature diffusion coefficient (E-03)

Deff at 25 °C is higher than at 300 °C. My chemical-capacitance estimate needs an ambipolar conductivity of about 1.3 × 10-2 S/cm: about 9 times the β″ ceramic's 100 °C value in Fig. S4-1 and about 70 times its value extrapolated to 25 °C (assumptions: Fig. 2g applies to that pellet, 20 wt% graphite, 2.9 g/cm3, ion-limited transport). Fast interfacial conduction could close the gap but is not measured. The length L and the formula are not given. Thickness-dependent relaxation and the composite's conductivity at 25 °C would resolve it.

### 3.2 Major

#### I-4: Capacity figures (C-01, C-02)

Table S2-1 and Fig. 2b give NaC28-29 at 25 °C, so "up to NaC12" does not apply there. Both curves in Fig. 2b reach 0 V near 30-40 mAh/g: most of the 300 °C charge, and about half of the 25 °C charge, is passed where Na metal forms. The only cycling (Fig. S4-7) corresponds to about 1-2 mAh per g graphite by my estimate from the stated mixture mass, under large contact resistance. Extraction curves would show how much is stored.

#### I-5: Graphite baseline and synergy (B-01)

No graphite is shown to have been milled and sintered like the composites, and trapped Na metal is not excluded. Table S4-1 gives graphite powder NaC50; Fig. 2a's graphite point is NaC133 (A-06).

#### I-6: Thermodynamic analysis (D-01, D-05)

The exponent 0.5 rests on a few points and is what any dissolution into Na+ and e- gives, so it is not "clear evidence" of job-sharing. At 25 °C Fig. 2g shows 0.30, not 0.5, and γ differs from the 300 °C values by 4-11 times where 1/T gives 1.9.

#### I-7: Underpotential deposition (D-07)

The upturn of F = E + 2(kT/e) ln Q at high charge is the ln Q term at E = 0: it reproduces the curve ends (0.39, 0.52, 0.22 V). It is not evidence of underpotential deposition.

#### I-8: Transport, speed comparison and permeation (E-02, E-04, E-06, F-03)

The 300 °C value lacks L, formula and a thickness test. "Faster by several orders" sets a chemical coefficient against a muon-derived self-diffusion coefficient [C-003]; a large gap is still plausible at 300 °C, but not shown like for like, nor at 25 °C. The permeation trace is near zero from the start with no blocking control; the text calls it both a lower bound and an upper limit. "Corroborated" holds only for uptake at 300 °C.

#### I-9: Practical electrode claims (G-03, G-04)

The full cell fails after about 9 cycles, capacity per electrode mass is small, and no cost analysis is given. The paper's own ref. 15 reports a long-cycling space-charge electrode (abstract read) [C-006], which also weakens "first".

## 4. Minor and cosmetic points

- A-01: no density or porosity data. A-02: visible Raman cannot exclude sp3; sodium metal has no first-order Raman mode, so the "Na peak" needs another explanation.
- A-03: the room-temperature conductivity quoted (0.003 S/cm) exceeds the figure's 100 °C value.
- A-06: the two graphite-only values differ 2.7-fold. A-07: no thickness statistics. A-08: first reaction in SI 3 is unbalanced (should be 6Na + Al2O3 → 3Na2O + 2Al).
- B-02: NaC12 is the top of the titration error bar (mean NaC17), though one coulometric run ends there. B-03: maximum is at 73 vol%, not 50%. B-04, B-05: agreement with chemical analysis is loose at 300 °C and absent at 25 °C.
- D-02: exponents near 0.5 only at 1-10 mA. D-03: Table S2-1's capacity column looks like mAh/g divided by 3.6 instead of multiplied.
- E-01: R2 > 99.99% is incompatible with the scatter in Fig. 4c. E-05, E-07, G-01, G-02, G-05: asserted or only partly tested.
- TiO2 thickness is 4 nm in Fig. 2 and 10 nm in Fig. S4-8; Fig. 4 caption panel letters are shifted; p. 6 cites "Fig. 4b" for the OCV dependence shown in 4a.

## 6. References

Read: ref. 16 (preprint), supports the bulk bound and also shows intercalation; ref. 20, a self-diffusion coefficient, not the same quantity; ref. 13 (preprint), supports the concept in another system. Abstract only: refs. 9, 12, 15, 17. Not accessible: refs. 10, 21, 22.

## 7. Methods

Titration and blank subtraction are a sensible, element-specific check, and two routes (chemical and electrochemical) were used. Gaps: no matched graphite control, no reversible capacity, no 25 °C cell description, fit windows and diffusion length unstated, no uncertainties or data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) reversible charge and discharge with a positive cut-off, per composite mass, at 25 and 300 °C; (2) identically processed graphite control plus XRD/23Na NMR on metal-free sodiated pellets; (3) relaxation time against thickness, and composite conductivity, at 25 °C.

Then: capacity against measured interface area; a blocked permeation control; the GITT schedule, masses, L, titration blank and replicates.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: significant storage although neither constituent stores | established in part |
| C-01: up to NaC12 at 300 °C | established in part |
| C-02: up to NaC12 at 25 °C | established in part |
| C-03: comparable with best hard carbon | contradicted |
| E-02: Deff about 10-4 cm2/s at 300 °C | established in part |
| E-03: Deff about 10-4 cm2/s at 25 °C | not established |
| E-04: orders of magnitude faster than hard carbon | established in part |
| F-01: job-sharing with located ions and electrons | not established |
| F-03: corroborated by several methods | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | dense, phase-pure, negligible porosity | 1 | Unsupported | Minor | Medium |
| A-02 | Raman shows only sp2 | 1 | Partially Supported | Minor | Medium |
| A-03 | conductivity of the SPS β″-alumina | 1 | Contradicted | Minor | High |
| A-04 | pure β″-alumina stores almost no Na | 1 | Supported | none | Medium |
| A-05 | bulk graphite bound of about NaC130 | 1 | Supported | none | Medium |
| A-06 | graphite powder maximum NaC50 | 2 | Partially Supported | Minor | Medium |
| A-07 | platelet microstructure | 2 | Partially Supported | Minor | Medium |
| A-08 | thermodynamics of Na on alumina | 1 | Partially Supported | Cosmetic | High |
| B-01 | composites store Na although the constituents do not | 2 | Partially Supported | Major | Medium |
| B-02 | observed values as high as NaC12 | 2 | Partially Supported | Minor | High |
| B-03 | maximum near 50 vol% | 2 | Contradicted | Minor | High |
| B-04 | electrochemical and chemical storage agree | 2 | Partially Supported | Minor | Medium |
| B-05 | room-temperature agreement with chemical analysis | 1 | Contradicted | Minor | High |
| C-01 | up to NaC12 at 300 °C | 2 | Partially Supported | Major | High |
| C-02 | up to NaC12 at 25 °C | 2 | Partially Supported | Major | High |
| C-03 | comparable with the best hard carbon | 3 | Contradicted | Critical | High |
| D-01 | exponent 0.5 and two rigid layers | 2 | Partially Supported | Major | Medium |
| D-02 | power law well fulfilled under current | 2 | Partially Supported | Minor | High |
| D-03 | γ agrees with measured capacities | 2 | Partially Supported | Minor | Medium |
| D-04 | platelet thicknesses consistent with GITT values | 2 | Contradicted | Major | High |
| D-05 | the same analysis works at 25 °C | 2 | Contradicted | Major | High |
| D-06 | the model fully explains total charge and OCV | 3 | Unsupported | Major | High |
| D-07 | tendency to underpotential deposition | 2 | Unsupported | Major | High |
| E-01 | fits with R2 > 99.99% | 1 | Contradicted | Minor | Medium |
| E-02 | effective diffusion coefficient about 1e-4 cm2/s at 300 °C | 3 | Partially Supported | Major | Medium |
| E-03 | about 1e-4 cm2/s at 25 °C | 3 | Unsupported | Critical | Medium |
| E-04 | faster than hard carbon by several orders | 3 | Partially Supported | Major | Medium |
| E-05 | supercapacitive contribution can be ignored | 2 | Unsupported | Minor | Low |
| E-06 | permeation gives a compatible bound | 2 | Unsupported | Major | Medium |
| E-07 | whiskers show interfacial transport | 2 | Unsupported | Minor | Medium |
| F-01 | job-sharing storage, Na+ in alumina and electrons in carbon | 3 | Unsupported | Critical | Medium |
| F-02 | excess must be interfacial | 2 | Unsupported | Major | Medium |
| F-03 | corroboration by several methods | 2 | Partially Supported | Major | High |
| G-01 | no passivation layer with β″-alumina | 2 | Unsupported | Minor | Low |
| G-02 | TiO2 film precludes co-intercalation | 1 | Partially Supported | Minor | Medium |
| G-03 | first practically useful job-sharing electrode | 3 | Unsupported | Major | High |
| G-04 | inexpensive alternative to hard carbon | 3 | Unsupported | Major | High |
| G-05 | much higher mass loading possible | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gan et al., graphite insertion (arXiv:2508.08806) | full_text | confirmed |
| C-002 | Kamiyama et al. 2021 | full_text | confirmed |
| C-003 | Ohishi et al. 2022 | full_text | confirmed |
| C-004 | Xiao et al. 2024 (arXiv:2303.10284) | full_text | confirmed |
| C-005 | Ledwoch et al. 2022 | metadata | unverified |
| C-006 | Zhao et al. 2024 | abstract | confirmed |
| C-007 | Chen, Fu, Maier 2016 | abstract | confirmed |
| C-008 | Maier 2013 | abstract | unverified |
| C-009 | Fu et al. 2014 | metadata | unverified |
| C-010 | Chen and Maier 2017 | abstract | unverified |
| C-011 | Koganei et al. 2014 | metadata | unverified |

## Appendix C: Limits of this review

Refs. 10, 21 and 22 were not read and refs. 9, 12, 15 and 17 only as abstracts, so the source formulae for the exponents and γ were not checked. Refs. 13 and 16 were read as preprints. Values read from plots carry the stated uncertainties; the conductivity, capacitance and cycling estimates depend on assumed density and masses that the paper does not give. Raman mode, packing-density and areal-density arguments use textbook knowledge, not an opened source. No data files are available.
