# Review of "Low-barrier-height Hf1-xZrxO2 ferroelectric tunnel junctions with large ON-state currents"

| | |
|---|---|
| Paper | arXiv:2611.33495v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports current-voltage measurements from 2 to 400 K on W/Hf0.5Zr0.5O2/W junctions with 3.5 and 5 nm films, fits them with tunneling, thermally activated and trap terms, and concludes that the barrier is far below the band-alignment value because of a vacancy defect band, giving a route to large ON currents. The raw trends, the ferroelectric P-E and PUND data and the low-temperature hysteresis stand. The low barrier does not: the tunneling prefactor is left free at about 1e-8, and with it fixed at 1 the same data are matched by barriers of 1.2-2.6 eV. That is the single most important finding. The title's "large ON-state currents" is also at odds with the paper's own comparison table.

**In plain language.** The authors measured how much current leaks through very thin films used in a type of memory. To explain it they introduced an adjustable scale factor, a hundred million times smaller than theory expects, and then read an energy barrier from the fit. Without that freedom the barrier looks much more ordinary. The currents are also small compared with other devices the paper lists.

## 2. What the paper establishes

- Current density at 2-400 K for two thicknesses, with a second device of each showing the same features (B-01 to B-04): weak temperature dependence below 100 K, thermal activation above (D-03), steep field dependence at high field.
- Switchable polarization in the films, with P-E and PUND at 300 and 10 K giving about 15 µC/cm2 for 5 nm and 17 for 3.5 nm at 10 K (A-02, A-03), and a coercive field that rises on cooling (A-04).
- A low-temperature hysteresis whose sense is opposite to that at 400 K (C-01, C-02), and switching peaks that appear at fast sweeps (C-03).
- Simple Poole-Frenkel emission gives unphysical dielectric constants (D-01).
- The Fig. S9 barrier-lowering calculation reproduces (F-02), and the cited 0.6 eV trap level is reported correctly (E-04).
- Writing out the equations and parameters per temperature made the 2 K fits reproducible here, which is good practice.

## 3. Main problems

### 3.1 Critical

#### I-1: The low barrier is set by a free current prefactor (D-08, E-01, E-07)

Eq. 5 gives an absolute current density, but the fits multiply it by J0 = 7.7e-9 and 1.3e-8 (Table I). Height and prefactor trade against each other. With J0 = 1 and the fitted trap polynomial, the Fig. 4c points are matched within a factor 1.7 by U0 = 1.7 eV at the paper's mass of 0.25 (5 nm), and the Fig. 4d points within 1.8 by U0 = 1.2 eV at mass 0.6 (3.5 nm; at 0.25 the best, 2.6 eV, is off by up to 5). These are calculations without the image term. At the literature mass of 0.38-0.4 the best values are 1.4 eV (5 nm) and about 1.7 eV (3.5 nm), within a factor 2-3. The Arrhenius energies near 0.3 eV need no prefactor, but are barrier heights only if the activated current is over-barrier emission, which is not shown (D-04). These calculations do not show that the barrier is 1.7 eV; they show that the data do not fix it below the 1.65 eV of band alignment. Internal photoemission on TaN/HZO/TaN gives 2.1-2.9 eV [C-004], a benchmark on another electrode. A prefactor of 1e-8 might instead mean conduction through a tiny area fraction, which would change the meaning of U0; area scaling is not reported. The defect-band explanation (E-07) has no measurement in this work and depends on the low barrier. To resolve: internal photoemission on these devices, or area and thickness scaling with J0 fixed.

#### I-2: The currents are not large (F-01)

The W/HZO/W junctions have no polarization-set ON state, and carry about 1e-4 to 5e-4 A/cm2 at 2 K and about 0.01 (5 nm) to 0.15 A/cm2 (3.5 nm) at 300 K near 1 MV/cm. Table S1 lists 4e-3 to 10 A/cm2 for earlier work at that field, five of six entries being at least 13 times the better 300 K value. The 3.5 nm device reaches about 2 A/cm2 only at 400 K. The switching W/HZO/p+Si devices give at most 7.3e-2 A/cm2 at 1.7 V.

### 3.2 Major

#### I-3: Direct tunneling is not shown to dominate, and the model does not account for all observations (D-02, B-06, D-09)

In the paper's own 2 K fit, the tunneling term is under 5% of the 5 nm current up to 1.5 MV/cm; the rest is an ohmic-plus-cubic term called trap-assisted tunneling. That term barely depends on thickness. The rise of current from 2 to 80 K is 25-57%, while the fitted barrier predicts 1-6% (B-06). The model has no hysteresis (D-09).

#### I-4: Thermionic form and mass choice are assumed (D-04, D-06)

The Richardson-Dushman prefactor is cut by factors of 200 to 40,000 and competing activated mechanisms are untested. Choosing fits for a literature mass does not test U0, and ref. 46 uses 0.38, not 0.25 [C-011].

#### I-5: Support for the defect band is borrowed or selective (E-05, E-06)

The 7e19 cm^-3 vacancy density was measured in a 10 nm HZO/AlOx sample [C-002], not in films like these, and whether it exceeds the Mott threshold depends on the assumed defect radius. The agreement of a band edge with U0 uses one study's numbers, while the other cited level sits 1.05 eV above the W Fermi level [C-001].

#### I-6: Scaling plots rest on arbitrary units, and two pairs of panels repeat (B-09, B-10)

Figs. S8 and S7 overlay curves with arbitrary vertical positions. In A/cm2 the two thicknesses differ about tenfold against field at 2 K and about fiftyfold against voltage at 400 K. The curves of the 400 K and 300 K panels of Fig. S7 coincide, noise included. This duplication is confirmed by a second measurement (2026-12-24). The repeated curves match the 300 K data of Fig. 2 in shape and not the 400 K data, so the panels labelled 400 K appear to be the wrong ones, and Fig. S7 shows no 400 K data for the overlap it is cited for. The 400 K data in the main text are different curves and are not affected.

![Panels of Fig. S7 side by side and overlaid](figures/fig_s7_overlay.png)

*Left and middle: the panels labelled 400 K and 300 K. Right: one laid over the other, aligned by the axis ticks only. Ink in one panel alone would be cyan or red; only the text labels are. Adapted from supplementary Fig. S7 of Shaoqing Ding et al., arXiv:2611.33495v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); cropped, with the overlay added.*

![Points read from Fig. S7 at both labelled temperatures, and their difference](figures/fig_s7_repeated_curves.png)

*Points read from Fig. S7. Top: the curves labelled 400 K (orange) and 300 K (blue) lie on each other. Bottom: their difference; the grey band is one image pixel.*

![Shape of the Fig. S7 curves against the 300 K and 400 K data of Fig. 2](figures/fig_s7_against_fig2.png)

*Both sets of Fig. S7 curves follow the 300 K data of Fig. 2 (black), not the 400 K data (green). The curve labelled 400 K (orange) is almost entirely hidden under the one labelled 300 K (blue). Curves are shifted vertically, because Fig. S7 has no current scale.*

#### I-7: The trap account of the hysteresis is untested (C-06)

The account is qualitative, has no rate or sweep-rate test, and sits beside the statement that no charge accumulates.

#### I-8: Extrapolation and pathway (F-03, F-04)

The 1.5 nm prediction (F-03) holds only as a model output: it uses undetermined parameters at an unmade thickness. No device combines large current, high TER and temperature stability.

## 4. Minor and cosmetic points

- B-08: the fitted barriers are exceeded by qEd above 1.2-1.4 MV/cm, so the missing Fowler-Nordheim crossover does not show a trapezoidal barrier.
- C-05: the coercive-field argument conflicts with the 10 K P-E loop (crossing near -2.4 MV/cm against a ±3 MV/cm sweep); loop sense and symmetric electrodes still make switching an unlikely main cause.
- A-01: the interfacial layer is imaged; its composition is not measured.
- B-05: with the T^2 prefactor of Eq. 8 the activation energy is about 0.26 eV, not 0.32.
- D-05: parameter counts apply per temperature only.
- D-07 and Fig. 4: plotted data are 2-3 times below Figs. 2 and 3.
- Figs. 2c-f: ordinates are about 1e4 times Fig. 2a; they read as A/m2.
- C-07: Table S4 rows at 2 K conflict with Fig. 2g, h and appear interchanged, and the TER definition differs from p. 1.
- C-04: switching in slow sweeps is inferred, not read.
- E-02: the 1.65 eV value has no sourced affinity; 2.4 eV affinity would give 2.1 eV.
- E-03: the 20 nm, 0.5 eV and 0.8 eV figures could not be checked.
- F-05, F-06: single devices, no write-read or leakage-correction detail.
- Ref. 14 concerns BaTiO3; Fig. 2e, f show four fields while the text lists three.

## 6. References

Refs 29 and 37 support their use (37 only in part, for gated WO3). Ref. 54 supports the number only for a different, 10 nm stack. Ref. 46 does not support the mass comparison. Refs 47, 31 and 57 could not be checked for the quoted numbers. Ref. 14 supports in part. The internal-photoemission study [C-004] is not cited by the paper.

## 7. Methods

Current scales are inconsistent between figures; fits lack fixed prefactors, shared parameters, uncertainties and code; no area dependence, current floor or blank is reported; the interfacial layer is ignored in the field although the paper doubts it conducts at low temperature; ON/OFF states are not written; scaling plots use arbitrary units. P-E and PUND characterisation is sound. A data link is given but was not opened.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-3):

1. Internal photoemission or an equivalent band-offset measurement on these W/HZO/W stacks.
2. J against electrode area and at least three thicknesses, fitted with J0 = 1 and a joint U0-mass confidence region.
3. ON current after a defined write pulse, against the Table S1 values.
4. Vacancy quantification and gap-state spectroscopy on the 3.5 and 5 nm films.
5. Corrected units for Figs. 2c-f, the data behind Fig. 4, and Figs. S7, S8 replotted in A/cm2.
6. Write-read hysteresis and sweep-rate dependence at 2 K.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-02: direct tunneling dominates at low T | established in part |
| D-03: thermal activation takes over | established |
| D-09: model accounts for all observations | established in part |
| E-01: barrier far below band alignment | not established |
| E-07: lowering from a shallow trap band | not established |
| F-01: large ON-state currents | contradicted |
| F-04: pathway to current, TER and stability | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | interfacial layer | 1 | Partially Supported | Minor | Medium |
| A-02 | Pr of the 5 nm film | 1 | Supported | none | High |
| A-03 | Pr of the 3.5 nm film at 10 K | 1 | Supported | none | Medium |
| A-04 | coercive field rises on cooling | 1 | Supported | none | High |
| B-01 | thicker film carries less current when hot | 1 | Supported | none | High |
| B-02 | exponential rise at large field below 100 K | 1 | Supported | none | High |
| B-03 | temperature dependence | 1 | Supported | none | High |
| B-04 | seen in multiple devices | 1 | Supported | none | Medium |
| B-05 | Arrhenius activation energy | 2 | Partially Supported | Minor | High |
| B-06 | T^2 law agrees with tunneling theory | 2 | Contradicted | Major | High |
| B-07 | ohmic and cubic terms | 1 | Supported | none | High |
| B-08 | no Fowler-Nordheim crossover | 2 | Contradicted | Minor | Medium |
| B-09 | J against E overlaps at low temperature | 2 | Contradicted | Major | High |
| B-10 | curves overlap against voltage when hot | 2 | Contradicted | Major | High |
| C-01 | loop sense at 2 K | 2 | Supported | none | High |
| C-02 | loop sense reverses at 400 K | 2 | Supported | none | Medium |
| C-03 | switching at fast sweeps | 1 | Supported | none | High |
| C-04 | switching present in slow sweeps | 2 | Unsupported | Minor | Medium |
| C-05 | switching unrelated to low-T hysteresis | 2 | Partially Supported | Minor | Medium |
| C-06 | trap occupation explains the loop | 2 | Unsupported | Major | Medium |
| C-07 | TER values small | 1 | Partially Supported | Minor | High |
| D-01 | Poole-Frenkel rejected | 2 | Supported | none | Medium |
| D-02 | tunneling dominates at low temperature | 2 | Partially Supported | Major | Medium |
| D-03 | thermal activation at high temperature | 2 | Supported | none | High |
| D-04 | Richardson-Dushman for the activated channel | 2 | Unsupported | Major | Medium |
| D-05 | few parameters | 2 | Partially Supported | Minor | High |
| D-06 | mass consistent with literature | 2 | Unsupported | Major | High |
| D-07 | low-temperature fits agree | 1 | Partially Supported | Minor | Medium |
| D-08 | prefactors do not affect barrier and mass | 2 | Contradicted | Critical | High |
| D-09 | model accounts for all observations | 2 | Partially Supported | Major | High |
| E-01 | barrier far below band alignment | 3 | Unsupported | Critical | High |
| E-02 | band-alignment value | 1 | Partially Supported | Minor | Medium |
| E-03 | trap band shown by PEEM | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | defect level at 0.6 eV | 1 | Supported | none | High |
| E-05 | vacancy density in ultrathin HZO | 2 | Partially Supported | Major | High |
| E-06 | defect band edge matches U0 | 2 | Unsupported | Major | Medium |
| E-07 | lowering caused by a shallow trap band | 3 | Unsupported | Critical | High |
| F-01 | large ON-state currents | 3 | Contradicted | Critical | High |
| F-02 | three orders from barrier lowering | 1 | Supported | none | Medium |
| F-03 | 1.5 nm stays tunneling dominated to 328 K | 2 | Partially Supported | Major | Medium |
| F-04 | pathway to large current, high TER and stability | 3 | Partially Supported | Major | Medium |
| F-05 | asymmetric electrodes raise TER | 2 | Partially Supported | Minor | Medium |
| F-06 | switchable through 1e10 cycles | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Mallick et al. (doi:10.1063/5.0142789) | full_text | confirmed |
| C-002 | M. Engl et al. (doi:10.1021/acsami.5c11569) | full_text | confirmed |
| C-003 | F. J. Vega et al. (doi:10.1063/5.0252406) | abstract | confirmed |
| C-004 | J. Haglund et al. (https://www.osti.gov/pages/servlets/purl/2341812) | full_text | confirmed |
| C-005 | X. Leng et al. (doi:10.1038/s41535-017-0039-2) | full_text | confirmed |
| C-006 | S. G. Altendorf et al. (doi:10.1002/adma.201505631) | abstract | confirmed |
| C-007 | R. Stratton et al. (doi:10.1016/0022-3697(62)90165-8) | metadata | unverified |
| C-008 | J. G. Simmons et al. (doi:10.1063/1.1702682) | abstract | confirmed |
| C-009 | A. Gruverman et al. (doi:10.1021/nl901754t) | full_text | corrected |
| C-010 | J. Yoon et al. (doi:10.1063/1.5119948) | abstract | confirmed |
| C-011 | R. Fontanini et al. (doi:10.1109/ted.2022.3175684) | full_text | confirmed |
| C-012 | Y. Xiong et al. (doi:10.1063/5.0308231) | full_text | unverified |
| C-013 | V. Garcia et al. (doi:10.1038/ncomms5289) | metadata | unverified |
| C-014 | X. R. Cheng et al. (doi:10.1063/1.340072) | abstract | confirmed |

## Appendix C: Limits of this review

- Refs 47 and 31 were read as abstracts only; the published ref. 57 was not reached; Stratton (1962) and Garcia and Bibes (2014) were not opened.
- Table S1 entries were not checked against their sources.
- The data collection link was not opened; no raw data or fit code were used.
- Reviewer calculations omit the image-charge term, take m1 = m0 and T = 0 (finite T only for the T^2 check). Values read from plots carry about ±30-50% on log axes.
- The panel coincidence in Fig. S7 was found and confirmed on the embedded images, not on source data. Fig. S7 has no current scale, so its match to the 300 K data is a match in shape only.
- No search for priority of the vacancy route was exhaustive.
