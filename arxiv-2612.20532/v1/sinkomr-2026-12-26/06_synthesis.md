# Review of "Disorder-Driven Conduction and Negative Thermoresistive Behaviour of Manganese-Substituted Brownmillerite: Structural, Topographical, Electrical and Optical Properties"

| | |
|---|---|
| Paper | arXiv:2612.20532v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium. Web-fetch sub-agents: claude-haiku-5-5, medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports one Mn-substituted KBiFe2O5 ceramic and characterizes it by diffraction, microscopy, XPS, reflectance and impedance spectroscopy. The measurements show a mostly brownmillerite-like powder, visible-light absorption, a dielectric response that grows strongly above about 350 °C, and a 1 kHz impedance that falls between 300 and 500 °C. Several of the headline derived results do not follow from those data: the electrical band gaps are too small by the factor ln 10, the peak TCR is twice the value in the paper's own sensitivity plot, the "average number of charges" is set by the measurement's frequency window, and the effects attributed to Mn have no unsubstituted comparison and, for the dual gap, are reported for the host compound itself.

**In plain language.** The authors made a ceramic and measured how it conducts electricity and absorbs light. Its electrical resistance does drop when it is heated from 300 to 500 °C. But some headline numbers were calculated in a way that gives the wrong value, and the paper cannot show that adding manganese caused anything, because the same material without manganese was not measured.

## 2. What the paper establishes

- A powder of nominal composition KBiFe1.9Mn0.1O5 was prepared (A-01, in part), with most XRD reflections accounted for by a cell of about the stated size (A-02, in part).
- The ceramic has large grains of a few micrometres (B-01, in part).
- An absorption edge extrapolating to about 1.95 eV, with sub-gap absorption below it (C-03, in part). Fe binding energy is consistent with published KBiFe2O5 (C-01, in part).
- Strong low-frequency dispersion of εr and tanδ, readable in a Maxwell-Wagner picture (D-02), and relaxation peaks that move to higher frequency from 400 to 500 °C (E-06).
- A DC activation energy near 0.6 eV over 473–673 K (D-06, in part); TF and NF are self-consistent with the stated VRH formulas (D-09, in part).
- Resistance falls from 300 to 500 °C (NTC), seen in 1 kHz Z′ and in the DC and low-frequency conductivity (F-01). β and Sf follow from those points, and β agrees with Ea/kB from the DC data (F-03).
- Above about 150 °C the AC exponent behaves qualitatively as QMT and then CBH would (D-05, in part).

## 3. Main problems

### 3.1 Critical

#### I-1: Electrical band gaps lack a factor of ln 10, and are then described as a temperature effect (D-07, D-08)

Fig. 5d is labelled slope = −Eg/2kB, which holds for ln σ. The drawn fit lines give Eg = 1.39 eV at 1 kHz and 0.53 eV at 1 MHz with ln σ, and 0.604 and 0.232 eV with log10 σ. The second pair is the paper's 0.612 and 0.232 eV. Even corrected, these are apparent activation energies of AC conductivity: a band gap cannot depend on probe frequency. The conclusion then says the gap "narrows" over a temperature range, but the two numbers belong to two frequencies (Sec. 3.6, Fig. 5e). To resolve: recompute, and report activation energies from DC conductivity.

#### I-2: Peak TCR of −3.33 %/K (F-02)

TCR and the sensitivity factor α are the same quantity. Fig. 7b gives −1.65 %/K at 673 K and Fig. 7c −3.33 %/K. The latter is a secant slope over 100 K divided by the middle resistance, (33 − 268 kΩ)/(100 K × 72 kΩ). The logarithmic difference on the same points is 2.1 %/K; the steepest 50 K interval is 2.6 %/K. To resolve: finely stepped R(T) and d ln R/dT.

#### I-3: The "average number of charges" measures the frequency window (E-01, E-02)

ANC = ΔZ′/(Δf·Z0) is (1 − Z′high/Z′low)/Δf. With Δf = 999 kHz this is 1.001×10⁻⁶ s times a factor between 0.974 and 0.999, which matches the whole plotted range of Fig. 6.1a. It is not a count of charges and does not give a trapped-charge density. The "critical" 423 K is a very small dip in its derivative. To resolve: an independent trap or transition measurement, or removal of both statements.

#### I-4: Effects attributed to Mn have no control (C-04, C-05)

No unsubstituted sample was measured. Sec. 3.4 itself says the dual gap was reported for KBiFe2O5 and "is also seen" in Mn-KBFO; the cited source's abstract reports 1.69 and 2.17 eV in KBFO without substitution [C-002]. The 1.95 eV edge is above published undoped values of 1.59 eV [C-001] and 1.67 eV [C-003], so narrowing cannot be read from these numbers. To resolve: an x = 0 sample processed and measured identically.

### 3.2 Major

#### I-5: Three conduction mechanisms (D-05)

The assignment rests on the shape of n(T), with no model fitted. The near-constant and falling ranges above 150 °C agree qualitatively with QMT and CBH. The range labelled OLPT shows n rising steeply from 0.22 to 0.92, while that model is usually summarized as n falling to a minimum and then rising [C-004]. The same temperature range contains a loss feature that disappears on heating, and a step near 245 °C is not discussed. To resolve: reproducible heating and cooling data, then model fits to σ(ω,T).

#### I-6: Structure identification (A-02)

c is 5.59 Å in the abstract and 5.69 Å in Table 1; the volume 265.32 Å³ is a·b·c without sin β (264.53 Å³); no space group is given; peaks near 27.8° and 33.1° are not fitted; XRD was on calcined powder, not the sintered pellet. The room-temperature cell of KBiFe2O5 has been reported as orthorhombic with b near 11.82 Å, turning monoclinic above about 848 K [C-001]; the paper compares with neither. To resolve: Rietveld refinement with a stated space group.

#### I-7: Temperature-dependent Ea and hopping length (D-10, D-11)

Table 2 is a formula evaluated from one TF (Sec. 3.6 says it comes from Eqs. 9 and 10, but the abstract calls the values extracted), extended beyond the fitted 473–673 K range, so the rise of Ea with temperature is assumed rather than observed, and NF and TF were not extracted at each temperature. The hop lengths do not follow from Eq. 10 as printed, which gives 49 to 39 Å, not 35.34 to 27.71 Å.

#### I-8: Equivalent circuit (E-03)

No element values or fit quality are reported, so the separation of grain and grain-boundary contributions cannot be judged.

#### I-9: Thermistor suitability (F-04)

The "resistance" in Fig. 7a is Z′ at 1 kHz (its five values are the 1 kHz points of Fig. 6a), and the same quantity rises from 63 kΩ at 200 °C to 525 kΩ at 300 °C. Above 300 °C the fall is corroborated by the DC and low-frequency conductivity. No cooling run, cycling, ageing or second pellet is shown, and the peak TCR is overstated (I-2). What stands: an NTC material between 300 and 500 °C whose suitability as a thermistor is still to be tested.

## 4. Minor and cosmetic points

- G(r) in Fig. 2b has structure about 0.4 Å apart, which Cu Kα data to 2θ = 80° (Qmax 5.24 Å⁻¹, resolution about 0.6 Å) cannot give; it should be documented or removed (A-04, contradicted; no conclusion rests on it).
- Fig. 4a and 4c disagree at 25 °C (about 1200 against 480 at 1 kHz); the maximum εr is about 5500, not ≥6000 (D-01).
- The roughness filters are inverted (λs 2.5 µm, λc 0.8 µm) and SEM heights are uncalibrated (B-02); the grain histogram has about 15 counts (B-01).
- M′ does not tend to zero at 1 kHz between about 100 and 250 °C (E-04); Z″ and M″ peaks differ by a factor of about 2 (E-05).
- Oxygen-vacancy origin of the low-temperature loss and relaxor-like behaviour are not shown (D-03, D-04).
- The XRD shows unfitted peaks, and Sec. 3.3 itself mentions a minor impurity phase; "successful phase formation" holds only for the majority phase, on calcined powder (A-03).
- Fig. 7a does not say it is 1 kHz data (F-01); β is quoted to six digits with no uncertainty, and "stability factor" is a resistance ratio, not a test of stability (F-03).
- Mn valence and charge balance are not established (C-01, C-02); no photoresponse supports the sensor suggestion (F-05).
- "Fig. 5.1(a)" is cited but absent (D-09); Fig. 6c is labelled as normalized but is not; Fig. 1 writes x = 0.05 where Eq. 1 gives x = 0.1; section 3.6 and equation 11 are each numbered twice.
- Judging from its title, reference [12] concerns CaAl0.5Fe0.5O2.5+δ, not the Sr2Fe2O5+δ it is cited for (not opened) [C-007].

## 6. References

Su et al. ([43], abstract only) report a dual gap in KBiFe2O5 itself, which supports the paper's statement in Sec. 3.4 and undercuts the attribution to Mn. Vavilapalli et al. ([35]) support a KBiFe2O5 gap near 1.6–1.7 eV. The sources for the OLPT assignment ([50]) and the ANC equation ([59]) could not be read. A correction notice is on record for Zhang et al. (doi:10.1038/srep01723); its content could not be read. Zhang et al. (2013), on the structure of the host compound, is not cited by the paper and would be a natural comparison.

## 7. Methods

Sound: the composition and firing route are stated; dielectric, conductivity and modulus values agree in scale at high temperature; Arrhenius and VRH parameters reproduce from the stated points; β and Sf arithmetic holds. Gaps: no control sample, composition or density check; G(r) beyond the data; inverted roughness filters; unexplained step and low-temperature transient in the impedance data; no fit-parameter tables; thermistor quantities from 1 kHz impedance; data only on request.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. Recalculate Eg with ln σ (or withdraw it), TCR as d ln R/dT, and drop or replace ANC and TANC. No new data needed.
2. Make and measure an unsubstituted sample identically (reflectance, XRD, impedance).
3. Heating and cooling impedance runs, with DC R(T), on more than one pellet; then fit conduction models.
4. Rietveld refinement of the sintered pellet with space group and secondary phases.
5. Tables of fit parameters; thermistor cycling and ageing; data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: monoclinic cell parameters | established in part |
| C-04: Mn substitution produces a dual gap | contradicted |
| C-05: gap narrows from Mn3+/Mn2+ | not established |
| D-05: three conduction mechanisms | established in part |
| D-07: electrical gaps 0.612 and 0.232 eV | contradicted |
| D-08: gap narrows with temperature | contradicted |
| D-10: Ea, NF, TF at each temperature | established in part |
| E-01: ANC shows fewer trapped carriers | not established |
| E-02: 423 K mechanism switch | not established |
| F-01: NTC behaviour | established |
| F-02: TCR −3.329 %/K | contradicted |
| F-03: β and Sf | established |
| F-04: strong NTC candidate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition | 1 | Partially Supported | Minor | High |
| A-02 | Monoclinic cell | 2 | Partially Supported | Major | Medium |
| A-03 | Phase formation | 2 | Partially Supported | Minor | Medium |
| A-04 | Pair distribution function | 2 | Contradicted | Minor | High |
| B-01 | Grain size and anisotropy | 1 | Partially Supported | Minor | Medium |
| B-02 | ISO 25178 roughness | 1 | Unsupported | Minor | High |
| C-01 | Fe and Mn valence | 1 | Partially Supported | Minor | Low |
| C-02 | Charge balance | 2 | Unsupported | Minor | Medium |
| C-03 | Two optical gaps | 2 | Partially Supported | Minor | Medium |
| C-04 | Mn substitution produces dual gap | 3 | Contradicted | Critical | Medium |
| C-05 | Mn valence narrows the gap | 2 | Unsupported | Critical | High |
| D-01 | Permittivity magnitude | 1 | Contradicted | Minor | High |
| D-02 | Maxwell-Wagner description | 1 | Supported | none | Medium |
| D-03 | Low-temperature loss | 2 | Unsupported | Minor | Low |
| D-04 | Relaxor-like behaviour | 2 | Unsupported | Minor | Medium |
| D-05 | Three conduction mechanisms | 2 | Partially Supported | Major | Medium |
| D-06 | DC activation energy | 1 | Partially Supported | Minor | Medium |
| D-07 | Electrical band gap values | 2 | Contradicted | Critical | High |
| D-08 | Gap narrows with temperature | 2 | Contradicted | Critical | High |
| D-09 | TF and NF | 2 | Partially Supported | Minor | Medium |
| D-10 | Values at each temperature | 2 | Partially Supported | Major | High |
| D-11 | Hopping distance | 2 | Contradicted | Major | High |
| E-01 | ANC and trapped carriers | 2 | Unsupported | Critical | High |
| E-02 | TANC as critical point | 2 | Unsupported | Critical | Medium |
| E-03 | Equivalent circuit | 2 | Cannot Evaluate | Major | High |
| E-04 | Real modulus at low frequency | 1 | Contradicted | Minor | High |
| E-05 | Z″ and M″ peaks | 2 | Partially Supported | Minor | High |
| E-06 | Thermally activated relaxation | 1 | Supported | none | High |
| F-01 | NTC behaviour 300–500 °C | 2 | Supported | none | Medium |
| F-02 | Peak TCR | 2 | Contradicted | Critical | High |
| F-03 | β and stability factor | 1 | Supported | none | Medium |
| F-04 | Strong NTC candidate | 2 | Partially Supported | Major | Medium |
| F-05 | Optoelectronic sensors | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Sci. Rep. 3, 1265 (2013) | full_text | confirmed |
| C-002 | Su et al., NPG Asia Materials (2026) | abstract | confirmed |
| C-003 | Vavilapalli et al., Sci. Rep. 12, 5111 (2022) | full_text | confirmed |
| C-004 | Ghanta et al., arXiv:2510.25325 | full_text | confirmed |
| C-005 | Megdiche et al., J. Alloys Compd. 584, 209 (2014) | metadata | unverified |
| C-006 | Hanen et al., J. Mater. Sci. Mater. Electron. 31, 16830 (2020) | metadata | unverified |
| C-007 | Waerenborgh et al., Mater. Lett. 57, 4388 (2003) | metadata | unverified |

## Appendix C: Limits of this review

- Su et al. was read as abstract only (publisher returned HTTP 503); [12], [50] and [59] were reached as records only.
- The correction to Zhang et al. (doi:10.1038/srep01723) could not be opened; what it changes is unknown.
- Zhang et al. and Vavilapalli et al. were read through a page fetch whose later part was only summarized; the quoted passages are from the verbatim part.
- The expected ordering of Mn2+ and Mn3+ binding energies (C-01) is recollection and was not verified; no verdict above Minor rests on it.
- Most paper references were not checked against their records or opened.
- Values read from plots carry the uncertainty of rendering at 300 dpi; no raw data are available.
