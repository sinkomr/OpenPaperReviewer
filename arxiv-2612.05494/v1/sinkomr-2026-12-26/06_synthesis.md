# Review of "Superconductivity in reduced-thickness V3Si films on silicon-on-insulator substrates"

| | |
|---|---|
| Paper | arXiv:2612.05494v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reacts vanadium with 8 and 18 nm silicon layers on SOI and reports V3Si-containing films with Tc of 11-13 K, Hc2(0) of 18-20 T, a switching current density of at least 4 × 10^5 A/cm² at 7 K, and strong type-II behaviour. The superconducting transitions and the type-II classification hold. The critical-field value, the current-density bound and, for the thicker film, the thickness are weaker than written. The most important reason is internal: the field sweeps show finite zero-field resistance at temperatures where the R(T) curves show zero, and the line used to extrapolate Hc2 does not reach zero at the stated Tc.

**In plain language.** The films do superconduct at about 12 kelvin. How strong a magnetic field and how much current they can take is less certain than the paper says. Some of its own graphs disagree with one another and should be rechecked.

## 2. What the paper establishes

- The thin Si layer reacts down to the buried oxide, giving a silicide on insulator under a V layer (A-01), and the silicide is a mixture, not pure V3Si, which the paper says plainly (A-03).
- Both films superconduct with sharp resistive transitions, midpoints 11.5 and 12.5 K (B-01, B-03). Of the candidate phases only V3Si superconducts there (B-08).
- A possible rise of Tc with thickness and defect-related lower Tc are offered with suitable hedging (B-05, B-09); Tc sits within or just below the solid-phase literature (B-07).
- Strong scattering (C-07) and type-II behaviour (C-08) are robust to the assumed parameters.
- The source for the 50 nm comparison film is quoted correctly (E-01); no systematic earlier study was found (E-02); the CMOS thermal-budget limitation is stated (E-05).
- Method done well: before and after TEM, EDS depth profiles, explicit treatment of the V shunt, switching data at many temperatures, and Jsw presented as a bound.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Hc2(T) data do not support the quoted Hc2(0) (C-01, C-03, C-04)

At zero field Fig. 3a shows about 1.1 Ω at 10 K and Fig. 3b about 0.75 Ω at 10.5 K, where Fig. 2b shows zero resistance (for Sample B up to about 12 K).

![R(T) of both samples beside R(H) of Sample B](figures/rt_vs_rh.png)

*What to look at. Left: Fig. 2b, R is zero at 10.5 K for Sample B. Right: Fig. 3b, the red 10.5 K trace does not reach zero at H = 0. From Figs. 2b and 3b of Heredia et al., arXiv:2612.05494v1; cropped and placed side by side.*

Eq. (1) needs the slope at Tc, but the points lie at 0.67-0.84 Tc. Straight lines through them reach zero near 10.8 and 11.4 K, not 11.9 and 12.7 K (11.3 and 11.9 K even with every point at the top of its error bar). The WHH curve built from the paper's own Tc and Hc2(0) gives 4.1 T at 10 K for Sample A against a plotted 1.7 ± 1.2 T, and 4.8 T at 10.5 K for Sample B against 1.75 ± 1.2 T. The ± 0.7 and ± 1.7 T cover only the assumed resistivity. Fig. 4, which shows zero voltage at 10 K in both samples, sides with Fig. 2b. The data show Hc2 of about 6 T at 8-9 K; Hc2(0) is of order 10-20 T. The statement that high Hc2 is retained against the 20 T of Zhang et al., who fitted next to Tc [C-001], inherits this; what does compare well is the slope, about 2.2 T/K in both. Resolution: R(T) and R(H) in one cooldown, data up to Tc, higher field, stated field orientation.

#### I-2: Paramagnetic pair breaking is dismissed without grounds (C-02)

Hc2/HP ≈ 0.83 means a Maki parameter of about 1.2. With no spin-orbit scattering, the standard form Hc2 = Horb/√(1+α²) [C-004] gives about 12-13 T, not 18-20 T. Spin-orbit scattering or strong coupling could reduce the suppression, but neither is argued. Orlando et al. state that electron-phonon corrections bear on the paramagnetic limit in V3Si (abstract only) [C-003], which may weaken it; even a limit 1.4 times higher (illustrative) would leave about 14-15 T. Resolution: present Eq. (1) as an orbital estimate, or fit with α and λso.

#### I-3: The lower bound on Jsw has two open loopholes (D-01, D-02)

The V layer (150-250 nm) is argued to carry no current because the silicide shorts it, but that does not exclude proximity-induced supercurrent in V; Zhang et al. allow for exactly this in the same stack [C-001]. The bound also needs t to be an upper bound, which I-5 questions for Sample B (about 3 × 10^5 A/cm² with 46 nm). The strip width is not stated. Resolution: remove the V, pattern bars of measured width.

#### I-4: Sample B's I-V curves do not match its resistance (D-03)

Fig. 4b gives about 14 Ω in the normal branch; Figs. 2b and 3b give 7.8 Ω. Sample A agrees across all three. Self-heating is an unlikely explanation: A dissipates similar power with no rise, and B's slope barely changes as the power grows sixfold. A different probe spacing would not alter Jsw; a different device width or a current-axis error would.

![Sample B I-V beside R(T)](figures/iv_vs_rt_b.png)

*What to look at. Left: Fig. 4b, 2.85 V at 0.2 A. Right: Fig. 2b, 7.8 Ω for Sample B, which would give about 1.6 V. From Figs. 4b and 2b of Heredia et al., arXiv:2612.05494v1; cropped and placed side by side.*

#### I-5: Thickness values differ between TEM and EDS (A-04)

Against the scale bars, the "V + Si" bands in Fig. 1b and f are about 26 and 46 nm; the quoted EDS values are 22 and 37 nm. The Si supply limits the V3Si-equivalent thickness to about 21 and 47 nm, so 22 nm is a safe upper bound for Sample A, while for B it rests on the EDS profile. The dashed lines may be only guides. Resolution: state the criterion and spread.

#### I-6: Retention of performance is shown for Tc only (E-04)

Tc is retained to within 1-2 K. Hc2 and Jsw rest on I-1 to I-4. No thicker film was made with the same process, and Sample B uses 18 nm of Si against 20 nm in the comparison work.

## 4. Minor and cosmetic points

- A-02: (210) line near 43.5° where a = 4.724 Å gives about 42.8° (Cu Kα assumed) [C-006]; the V(110) reflection of the overlayer, which Zhang et al. see near 42° [C-001], is not discussed.
- A-05, A-07: texture selection and "not a scaled copy" are not shown by a missing weak peak and a cross-laboratory width.
- A-06, C-05, C-06: crystallite size, ξ and dimensionality are order-of-magnitude.
- B-02, B-04: depend on the absent supplement.
- B-06: Ref. 18's text gives 13.75 K at onset and about 13 K for another film, but not 13.4 K [C-001].
- D-04, E-03: the 7 × 10^5 A/cm² figure and "among the smallest" could not be checked.
- Cosmetic: the Tmid values are cited as "Fig. 2(a)" but are in Fig. 2(b) (p. 3); Fig. 4d divides by Tmid, not the extracted Tc; a YBa2Cu3O7 paper is cited for a textbook formula.

## 6. References

Ref. 18 (read in full) supports the 50 nm film and 20 T, and gives a different Tc than quoted. Ref. 27 (abstract) supports the statement on secondary phases. Refs. 8 and 24 could be read only as abstracts, which do not contain the values cited. Ref. 36's abstract gives a method, not a V3Si penetration depth. The records found by title search match; no retraction was reported.

## 7. Methods

- Growth and imaging: sound route; thickness criterion needed.
- XRD: mixed phase openly stated; indexing and instrument incomplete.
- V overlayer: acknowledged for resistance; not for supercurrent.
- Hc2: fit range, temperature consistency, paramagnetic term and orientation are gaps.
- Jsw: many temperatures; geometry and device count lacking.
- Availability: supplement not posted; data on request.

## 8. What would settle the open questions

1. R(T) and R(H) of both films in one cooldown, with current and thermometer stated (I-1).
2. An explanation of the Fig. 4b resistance (I-4).
3. Hc2 up to Tc and down to low temperature, with orientation and a WHH fit including α and λso (I-1, I-2).
4. V removed, bars patterned, Ic re-measured (I-3).
5. Thickness at several locations (I-5).
6. A same-process series including 20 nm Si (I-6).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: ∼22 and 37 nm upper bounds | established in part |
| B-03: Tc ∼ 11-13 K | established |
| C-01: Hc2(0) ∼ 18-20 T | established in part |
| C-08: deep type-II | established |
| D-02: Jsw ≥ 4 × 10^5 A/cm² at 7 K | established in part |
| E-04: performance retained at reduced thickness | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Si consumed | 1 | Supported | none | High |
| A-02 | three phases | 2 | Partially Supported | Minor | Medium |
| A-03 | multiphase | 1 | Supported | none | High |
| A-04 | thicknesses | 1 | Partially Supported | Major | Medium |
| A-05 | texture | 2 | Unsupported | Minor | Medium |
| A-06 | 7 nm crystallites | 1 | Partially Supported | Minor | Medium |
| A-07 | not scaled copy | 2 | Unsupported | Minor | Medium |
| B-01 | midpoints | 1 | Supported | none | High |
| B-02 | corrected Tc | 1 | Cannot Evaluate | Minor | High |
| B-03 | Tc 11-13 K | 2 | Supported | none | High |
| B-04 | 730 °C optimum | 1 | Cannot Evaluate | Minor | High |
| B-05 | thickness trend | 2 | Supported | none | Medium |
| B-06 | Ref. 18 Tc | 1 | Partially Supported | Minor | Medium |
| B-07 | literature range | 1 | Supported | none | Medium |
| B-08 | V3Si origin | 1 | Supported | none | High |
| B-09 | reasons for lower Tc | 1 | Supported | none | Medium |
| C-01 | Hc2(0) | 2 | Partially Supported | Major | High |
| C-02 | orbital breaking | 2 | Unsupported | Major | Medium |
| C-03 | R(H) method | 1 | Partially Supported | Major | High |
| C-04 | high Hc2 retained | 2 | Partially Supported | Major | Medium |
| C-05 | ξGL | 1 | Partially Supported | Minor | High |
| C-06 | 3D | 1 | Partially Supported | Minor | Medium |
| C-07 | dirty limit | 1 | Supported | none | Medium |
| C-08 | type-II | 1 | Supported | none | Medium |
| D-01 | V carries nothing | 2 | Partially Supported | Major | Medium |
| D-02 | Jsw bound | 2 | Partially Supported | Major | Medium |
| D-03 | I-V curves | 1 | Partially Supported | Major | High |
| D-04 | 7e5 comparison | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | Zhang thickness | 1 | Supported | none | High |
| E-02 | not established before | 1 | Supported | none | Low |
| E-03 | among smallest | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | performance retained | 2 | Partially Supported | Major | Medium |
| E-05 | CMOS budget | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. 2021 | full_text | confirmed |
| C-002 | Nava et al. 1986 | abstract | confirmed |
| C-003 | Orlando et al. 1979 | abstract | corrected |
| C-004 | arXiv:1103.3582 (LiFeAs Hc2) | full_text | confirmed |
| C-006 | arXiv:2309.11055 (V3Si lattice constant) | full_text | confirmed |
| C-008 | Gessesew et al. 2025 | full_text | confirmed |
| C-009 | Tu et al. 1973 | abstract | confirmed |
| C-010 | Manzo-Perez et al. 2025 | abstract | confirmed |
| C-011 | Oya et al. 1982 | abstract | confirmed |
| C-012 | Kogan et al. 2020 | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplementary Material was not available.
- Zhang et al. figure images, and full texts of Refs. 8, 24, 27, were not reached; values resting on them are marked above.
- Numbers read from figures carry the reading uncertainties given in the extraction. Cu Kα is assumed for the XRD comparison.
- Ref. 7's record was not checked.
