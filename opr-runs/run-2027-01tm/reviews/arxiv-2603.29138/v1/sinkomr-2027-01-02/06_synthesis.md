# Review of "Robust Flat Magnetoresistivity in D0₃-Fe₃Ga Driven by Chiral Anomaly"

| | |
|---|---|
| Paper | arXiv:2603.29138, version 1 (41 pages, Supplementary Information included) |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports chemical-vapour-transport crystals of D0₃-Fe₃Ga and argues that the Fermi level sits on flat-band-derived Weyl points, giving a large anomalous Hall conductivity (AHC), chiral-anomaly magnetoresistance (MR) that stays flat to 33 T, planar Hall and planar MR signals, and non-Fermi-liquid resistivity. The measurements show a large AHC (about 1100–1400 S/cm), positive transverse and negative longitudinal MR of similar size, nearly field-independent resistivity at particular field angles to 33 T, and two-fold planar oscillations. The Weyl-point and chiral-anomaly interpretation is not established. The most basic reason is that the calculation producing Weyl points at the Fermi level uses a lattice constant of 6.13 Å, while the paper's own diffraction patterns indicate about 5.85 Å along the {220} directions, where the paper's own strain scan shows a gap. In addition, the paper's calculated AHC(E) curve cannot reproduce the measured temperature dependence, the flat MR follows from cancellation of two opposite MRs whatever their origin, and the non-Fermi-liquid exponent is fitted to a change comparable to the noise.

**In plain language.** The crystals carry a strong "sideways" electrical signal from their magnetism, and for some magnet directions the resistance barely changes even in very strong fields. The paper explains this with an exotic kind of electron state. The evidence given does not show that these states are present where they would matter, and ordinary magnetic-metal behaviour has not been ruled out.

## 2. What the paper establishes

- The specimen stays magnetised above 800 K (A-05), its composition is near 3:1 (A-06), and the magnetisation saturates cleanly (A-07).
- For a 6.13 Å cell, the calculation gives a narrow AHC peak of about 2100 S/cm, about 4 meV wide (B-02). This is a statement about that cell, not about the measured crystals.
- The MR is quadratic and then linear up to 33 T above the saturation field (C-06). Transverse and longitudinal MR have opposite signs and similar size at low temperature (D-01).
- At particular field angles the resistivity stays constant to about 0.1 % up to 33 T (D-03).
- Weak (anti)localisation is an unlikely source of the large-field MR (D-07).
- The planar MR phase shifts by π/2 at 300 K (E-03).

Methods done well: field sweeps to 33 T at many angles; a second specimen that reproduces the AHC (about 1300 S/cm) and the MR signs; a stated crystal-selection rule; a dense 200³ mesh with Wannier interpolation for the Berry curvature; an attempt at a current-jetting test.

## 3. Main problems

### 3.1 Critical

#### I-1: The Weyl points depend on a lattice constant the data do not support (A-02, B-01)

*Established fact (from the sources).* Sakai et al. report a = 5.80 Å for Fe₃Ga from Rietveld refinement of X-ray data (C-001). The paper quotes 6.13 Å, 5.7 % larger, with no calibration or uncertainty.

*Calculation (this review).* Using the 5.00 nm⁻¹ scale bars of the embedded images and a = √8/g₂₂₀:

| Pattern | Reflection | Resulting a |
|---|---|---|
| Fig. 1c, six spots (bar 205.3 px, mean 199.0 px) | {220} | 5.84 Å |
| Fig. S1 (bar 196.5 px, 188.6 and 191.1 px) | (2-20) | 5.86 Å |
| Fig. S1, other axis (about 257 px), read as 004 | 004 | 6.12 Å |

Spot reading is good to about 0.5 % (bar taken between tick centres); absolute camera-length calibration is typically a few percent and is not stated, so electron diffraction alone cannot establish a 5 % expansion either way. For a cubic crystal |004|/|2-20| = 1.414, but the pattern gives 1.35, so one axis is distorted or the indexing differs. The six equal spots of Fig. 1c exclude a tetragonal cell with a = 5.85 Å and c = 6.13 Å.

The paper's own strain scan (Fig. S15b) shows a gap of roughly 33 meV at 5.80 Å and about 22–28 meV at 5.83–5.89 Å, closing only near 6.00 Å; Fig. S14 states that at 5.8 Å the Weyl points lie 0.9 eV below the Fermi level. The Wilson loops and Fermi arcs therefore describe an expanded cell. Also, the text places the crossings on L–W while Figs. S12–S13 draw them on W–Γ–W′, and the bands in Fig. S12a disperse by more than 0.2 eV, so "nearly flat" is not evident there.

**Would resolve it:** refined single-crystal X-ray cell parameters (a single-crystal diffractometer is named in Methods) and the calculation repeated at that cell. A measured a near 6.1 Å would reverse this finding.

#### I-2: The Fermi level is fitted, and the calculated AHC does not follow the measurement (B-04, B-05)

In Fig. S13a the line labelled 11 meV is drawn at about 14.2 meV. Digitised, the curve gives about 200 S/cm at 11 meV and 1400 S/cm only at the drawn line, about 14.2 meV. The stated Fermi level therefore does not reproduce the measured 1400 S/cm. Correcting the label would not help: a Fermi level chosen from the measured AHC cannot then count as agreement with it.

*Calculation.* The intrinsic AHC at temperature T is σ(T) = ∫ σ(E) (−∂f/∂E) dE, the expression of SI S1. Assumptions: rigid bands, chemical potential and magnetisation fixed below 300 K.

| T (K) | Calculated, E_F = 11 meV (S/cm) | Calculated, E_F = 14.2 meV (S/cm) | Measured (S/cm) |
|---|---|---|---|
| 2 | 200 | 1400 | about 1400 |
| 50 | 460 | 570 | — |
| 100 | 310 | 330 | about 1300 |
| 300 | 170 | 160 | about 1150 |

At 300 K, k_BT ≈ 26 meV, about six times the 4.4 meV peak width, so the result at 300 K hardly depends on E_F: no value from −40 to +60 meV gives more than about 170 S/cm. The measured value differs by about a factor of seven. Shifting bands or magnetisation with temperature would have to keep a 4 meV peak pinned to E_F to within a few meV, which is not shown.

![Calculated anomalous Hall conductivity against energy, and its thermal average against temperature, compared with measurement](figures/ahc_vs_T.png)

*Left: the narrow peak, with the stated and the drawn Fermi level. Right: thermal averages for three Fermi levels; above about 50 K all lie far below the measured points. Redrawn by this review from values digitised from Fig. S13a and Fig. 2b of Wang et al., arXiv:2603.29138; the thermal average is this review's calculation.*

**Would resolve it:** an independent E_F (photoemission, quantum oscillations, specific heat) and σ(T) from a calculation at the verified cell that follows the data.

#### I-3: The negative MR and the flat MR are not shown to come from a chiral anomaly (D-02, D-04, D-06, D-08)

*Derivation.* If Δρ(B,θ) = a(B) cos²θ + b(B) sin²θ with a > 0 and b < 0, then Δρ = 0 at tan²θ = a/(−b) for any origin of a and b. With a ≈ +0.18 and b ≈ −0.27 µΩ cm at 33 T (Fig. 3a), θ ≈ 39°, near the observed 45°. The two-term form is only approximate (the 30° and 60° curves deviate from it), but some angle with zero change must exist between 0° and 90° by continuity. The curve stays flat while a and b scale alike with field, which two near-linear terms do.

The negative longitudinal MR does not behave distinctively like an anomaly:

- It is close to linear, not B² as the text says: the drop is about 0.075, 0.165 and 0.265 µΩ cm at 10, 20 and 33 T (±0.01). The 33 T/10 T ratio is 3.5; linear predicts 3.3 and B² predicts 10.9.
- It starts from a cusp at B = 0, whereas the weak-field anomaly conductivity grows as B² (C-002).
- It is larger at 100 K (−2.4 % at 9 T) than at 2 K (−0.7 %) and is still present at 300 K, where the paper assigns the response to anisotropic MR.
- At 100–300 K, suppression of magnon scattering is an ordinary source of negative MR in ferromagnets, and the paper does not test for it. The expression of Raquet et al., as stated in C-004 (the original was not opened), holds for T_c/5 to T_c/2; at 1.8 K magnons are largely frozen out, so it does not explain the low-temperature term.

The squeeze test makes current jetting unlikely (see D-05 in section 4) but does not identify the source. At 2 K the longitudinal MR is negative while the transverse MR is positive, as an anomaly would give, but that sign pattern alone does not identify one. The "most robust to date" comparison (D-08) tabulates negative-MR field ranges, not flat MR, and presumes the Weyl origin.

*Hypothesis.* Orbital positive transverse MR plus a negative MR from magnetic or chemical disorder (with magnons adding at high temperature), cancelling at an intermediate angle. It assumes both vary smoothly with angle. It would be falsified by a negative MR that is quadratic at low field, narrow in angle, and tracks the Fermi level, and that is absent in a non-Weyl ferromagnetic reference of similar disorder.

**Would resolve it:** that control or a Fermi-level-shifted series, with fitted field exponents and angular widths.

#### I-4: The non-Fermi-liquid exponent is not constrained (F-01, F-02)

The fit of ρ₀ + ATⁿ covers 60 mK to 4 K in a 3 T field. With A = 4.42×10⁻⁴ and n = 1.53 the whole rise to 4 K is 0.0037 µΩ cm, about the scatter of ±0.004 µΩ cm. The paper's own R² inset gives 0.737 at n = 1.53 and 0.735 at the Fermi-liquid value n = 2. The inset offset, 11.245 µΩ cm, also differs from the quoted ρ₀ = 10.82 µΩ cm. Sakai et al. report T² behaviour in Fe₃Ga (C-001).

The Kadowaki–Woods statement (F-02) uses this A. The unified relation is defined for ρ₀ + AT² (C-005), and no γ was measured, so the plotted point has no independent horizontal position.

**Would resolve it:** zero-field data with noise well below the fitted change, over a wider range, with n and its interval, and a specific-heat γ.

#### I-5: The overall conclusion rests on legs that do not hold (G-01)

The claim that the Fermi level intersects flattened Weyl crossings combines the lattice constant (I-1), the Fermi level and AHC agreement (I-2), the MR (I-3), the planar effects (I-11) and the power law (I-4). No spectroscopy or quantum oscillations are presented. *Speculation:* the data are compatible with a ferromagnetic metal having a large Berry-curvature AHC from broadly distributed band features, plus orbital, magnetic-scattering and anisotropic MR. This assumes the AHC is intrinsic; it would be falsified by nodes observed at E_F.

### 3.2 Major

#### I-6: Fig. 1c cannot show D0₃ order (A-01)

Fig. 1c is a [111]-zone pattern whose labelled spots are all {220}. A (111) reflection cannot appear there (zone law: 1+1+1 ≠ 0), and {220} is allowed in A2, B2 and D0₃ alike. In Fig. S1 this review could not make out a clear spot at the arrowed (1-11) position. Sakai et al. found the Fe₃Ga (111) reflection very weak (C-001). Indexed superlattice spots with a line profile, or neutron or anomalous X-ray diffraction, would settle it.

#### I-7: The thermoelectric record claim has no supporting work (B-06)

The Summary claims a transverse thermoelectric conductivity factor above 500 A/(m·K). No measurement, calculation, method or figure for it appears in the paper or supplement. Sakai et al. report about 5 A/(K·m) for Fe₃Ga (C-001). *Hypothesis:* a unit or factor error; a stated α_xy(E,T) calculation would show otherwise.

#### I-8: AHC magnitude and band origin are overstated (C-02, C-03)

From Fig. 2a and ρ_xx: 3.2/(53² + 3.2²) gives 1140 S/cm at 300 K and 0.165/10.85² gives 1400 S/cm at the 2 K peak. The 1400 S/cm is the total Hall response at the 1.5 T knee, with no ordinary term removed and no geometry uncertainty; by 9 T it is about 600–700 S/cm. The large AHC is real (about twice the earlier single-crystal value), but "1400" is an upper reading. The near independence from σ_xx indicates an intrinsic-type mechanism; side-jump scales the same way, so it is not excluded, and the scaling does not identify a flat band.

#### I-9: The Hall analysis does not determine carrier densities or a Fermi-level position (C-04, C-05)

*Calculation.* With the printed n_e = 4.25×10²³ cm⁻³, μ_e = 10, n_h = 2.27×10²⁰ cm⁻³, μ_h = 4300 cm²/Vs:

1/ρ_xx(0) = e(n_eμ_e + n_hμ_h) = 8.4×10⁵ S/cm, so ρ_xx(0) = 1.19 µΩ cm, against 10.85 µΩ cm measured.

The same parameters do not reproduce the plotted fit (ρ_yx peak 0.133 against 0.155 µΩ cm) and give about +23 % MR at 33 T against +2 % measured. The model has no anomalous term in a ferromagnet and stops at 15 T, although the data change up to 33 T. The Hall knee near 1.5 T equals μ₀M for 6.5 µ_B per formula unit (volume about 50 Å³), the demagnetising saturation field of a thin plate (dimensions are not given), so it does not indicate Weyl points at E_F. A knee that does not move with sample shape would count against this reading.

#### I-10: The planar-effect analysis is internally inconsistent (E-01, E-04, E-05)

- One in-plane anisotropy fixes both signals: ρ_xx = ρ_⊥ − Δρ cos²θ, ρ_yx = −Δρ sin θ cos θ (C-002). In Fig. 3b the relative sign of PLMR and PHE differs between 2 K and 300 K.
- The paper's anisotropic-MR and anomaly formulae have the same angular form, so the phase relation cannot tell them apart (C-002).
- *Calculation:* fitting the digitised Fig. 4a traces with the PHE phase fixed at zero does not reproduce Fig. 4b above 25 K:

| T (K) | 2 | 10 | 25 | 50 | 100 | 200 | 300 |
|---|---|---|---|---|---|---|---|
| ΔΦ from Fig. 4a (°) | 41 | 48 | 40 | 29 | 1 | 170 | 135 |
| ΔΦ in Fig. 4b (°) | 45 | 45 | 45 | 45 | 55 | 75 | 90 |

![Phase difference plotted in Fig. 4b compared with the phase fitted from the Fig. 4a traces](figures/phase_fig4.png)

*Redrawn by this review from Fig. 4a (digitised and fitted) and Fig. 4b of Wang et al., arXiv:2603.29138. Values are modulo 180°.*

Two-fold oscillations are present; the phase criterion and the topological inference are not supported. Raw ρ_xx(θ) and ρ_yx(θ) at both field polarities, with wiring and sign convention, would settle the signs.

## 4. Minor and cosmetic points

- A-03 (Minor): the RRR is about twice the earlier crystals' value (about 5 against 2.6–2.8 read from Sakai's plot, C-001), not nearly three times.
- A-04 (Minor): Fig. S1 shows weak extra spots much like those in the earlier work; no like-for-like comparison supports higher quality.
- B-03 (Minor): no survey backs "highest intrinsic AHC to date"; a screening preprint reports calculated values up to about 2050 S/cm (C-007).
- B-07 (Minor): Sakai et al. place the nodal web about 74 meV above the calculated E_F, not below, and their fit puts the sample's Fermi level there (C-001).
- C-01 (Cosmetic): anomalous Hall resistivity is in µΩ cm, not mΩ cm.
- E-02 (Minor): the factor of 2 in Eqs. (3)–(4) follows from one anisotropy tensor if the two MRs are comparable, but not "exactly" (9 T data give about 2.4); their Weyl origin is not shown, and SI S4 changes a sign without stating a wiring convention.
- D-05 (Minor): the contact pairs do not clearly sample spine and edge, as the published squeeze test does (C-003).
- G-02 (Minor): bulk Fe₃Ga single crystals with transport data already existed (C-001).
- G-03 (Cosmetic): reference 58 is a paper on in-memory databases (C-008); reference 32 appears to be the intended phase diagram.
- G-04 (Minor): the SI table gives a chiral-anomaly window below 300 K; the text limits it to about 50 K.
- The arXiv listing abstract is worded differently from the PDF abstract; this review quotes the PDF.

## 6. References

Citations opened and confirmed are listed in Appendix B. Sakai et al. [10] supports the AHC comparison in part but not the sign of the 74 meV offset, the threefold RRR ratio or the satellite-spot contrast. Burkov [20] supports Eqs. (1)–(2), does not give Eqs. (3)–(4) with their amplitude argument, and does not support the phase criterion. Ong and Liang [29] describes a spine-and-edge squeeze test, which supports the paper's use only in part. Reference 58 does not support the statement it is cited for. Most background references were not checked.

## 7. Methods

- **Structure:** electron diffraction only, no stated calibration; superlattice order not shown.
- **Calculation against experiment:** sound dense-mesh Berry-curvature approach; cell, E_F and temperature dependence not matched to the sample; convergence for a 4 meV peak not shown.
- **Hall analysis:** tensor inversion reproducible; two-carrier fit not.
- **Magnetoresistance:** wide field and angle coverage and a second specimen; magnetic and disorder scattering not excluded; zero-field offsets of about 0.06 µΩ cm between angles not discussed.
- **Planar effects:** sign convention, symmetrisation and wiring not stated.
- **Power law:** change at the noise level.
- **Availability:** data on request; no code or input files deposited.

## 8. What would settle the open questions

The first four are the smallest set addressing the Critical findings.

1. Refined single-crystal XRD lattice parameters and superlattice reflections.
2. Band structure, node positions and σ_xy(E,T) at that cell, with convergence shown.
3. An independent Fermi-level measurement and a control for the MR (non-Weyl or Fermi-level-shifted ferromagnet), with exponents and angular widths.
4. Low-noise zero-field ρ(T) with an interval on n, and specific heat.
5. Raw planar sweeps at both field polarities; a joint ρ_xx, ρ_xy fit with an anomalous term to 33 T.
6. A calculation or measurement of α_xy, or removal of the claim.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: DFT confirms tilted Weyl points from flat-band crossings | not established |
| B-05: AHC in excellent agreement with DFT | contradicted |
| C-02: AHC up to 1400 S/cm | established in part |
| C-03: AHC is intrinsic, from the 3D nodal flat band | established in part |
| D-03: flat MR without decay to 33 T | established |
| D-04: flat MR driven by the chiral anomaly | not established |
| D-06: chiral-anomaly-dominated transport | not established |
| D-08: most robust Weyl flat MR to date | not established |
| E-01: ideal PLMR and PHE | established in part |
| F-01: non-Fermi-liquid resistivity | not established |
| G-01: E_F intersects flattened Weyl crossings | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | D03 order from the (111) reflections in Fig. 1c | 1 | Contradicted | Major | High |
| A-02 | Lattice constant 6.13 Å | 3 | Contradicted | Critical | High |
| A-03 | RRR nearly three times previous work | 1 | Partially Supported | Minor | High |
| A-04 | Sharp TEM without satellite spots | 2 | Unsupported | Minor | Medium |
| A-05 | Curie temperature above 800 K | 2 | Supported | none | Medium |
| A-06 | Composition close to Fe3Ga | 1 | Supported | none | Medium |
| A-07 | Magnetisation saturates without anomaly | 1 | Supported | none | High |
| B-01 | DFT confirms tilted Weyl points | 3 | Unsupported | Critical | High |
| B-02 | Calculated AHC reaching 2200 S/cm | 2 | Supported | none | Medium |
| B-03 | Highest intrinsic AHC reported to date | 2 | Unsupported | Minor | Medium |
| B-04 | Fermi level fixed at 11 meV, on the Weyl points | 3 | Contradicted | Critical | High |
| B-05 | AHC in excellent agreement with DFT | 3 | Contradicted | Critical | High |
| B-06 | Largest transverse thermoelectric factor | 3 | Unsupported | Major | High |
| B-07 | Earlier flat band 74 meV below EF | 1 | Contradicted | Minor | High |
| C-01 | Anomalous Hall resistivity values | 1 | Partially Supported | Cosmetic | High |
| C-02 | Measured AHC up to 1400 S/cm, twice earlier | 2 | Partially Supported | Major | Medium |
| C-03 | Intrinsic AHC from the 3D nodal flat band | 3 | Partially Supported | Major | Medium |
| C-04 | Two-carrier fit parameters | 2 | Contradicted | Major | High |
| C-05 | Hall slope change and MR show EF near Weyl points | 3 | Unsupported | Major | High |
| C-06 | MR quadratic then linear to 33 T | 1 | Supported | none | Medium |
| D-01 | Positive and negative MR of comparable size | 2 | Supported | none | High |
| D-02 | Longitudinal MR near B^2 in high field | 1 | Contradicted | Major | High |
| D-03 | Flat MR to 33 T | 2 | Supported | none | Medium |
| D-04 | Flat MR driven by chiral anomaly | 3 | Unsupported | Critical | High |
| D-05 | Squeeze test rules out current jetting | 2 | Partially Supported | Minor | Medium |
| D-06 | Negative MR is from the chiral anomaly | 3 | Unsupported | Critical | High |
| D-07 | WL and WAL excluded | 1 | Supported | none | Medium |
| D-08 | Most robust Weyl flat MR to date | 3 | Unsupported | Critical | Medium |
| E-01 | Ideal PLMR and PHE | 2 | Partially Supported | Major | Medium |
| E-02 | Modified formulas (3) and (4) | 2 | Partially Supported | Minor | High |
| E-03 | PLMR shifts phase above 50 K | 2 | Supported | none | Medium |
| E-04 | Phase difference identifies the chiral anomaly | 3 | Contradicted | Major | High |
| E-05 | PHE and PLMR support nontrivial Weyl points | 3 | Unsupported | Major | High |
| F-01 | Non-Fermi-liquid resistivity | 3 | Unsupported | Critical | High |
| F-02 | Enhanced electron correlations from Kadowaki-Woods | 2 | Unsupported | Major | High |
| G-01 | Fermi level intersects flattened Weyl crossings | 3 | Unsupported | Critical | High |
| G-02 | Bulk crystals previously largely unexplored | 1 | Partially Supported | Minor | Medium |
| G-03 | Binary phase diagram used for growth | 1 | Contradicted | Cosmetic | High |
| G-04 | Table: chiral anomaly window below 300 K | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [Sakai A, Minami S, Koretsune T, et al., Iron-based binary ferromagnets for transverse thermoelectric conversion, Nature 581, 53-57 (2020)](https://www.osti.gov/servlets/purl/1767683) | full text | confirmed |
| C-002 | [Burkov AA, Giant planar Hall effect in topological metals, Phys. Rev. B 96, 041110 (2017)](https://arxiv.org/pdf/1704.05467v2) | full text | confirmed |
| C-003 | [Ong NP, Liang S, Experimental signatures of the chiral anomaly in Dirac-Weyl semimetals, Nat. Rev. Phys. 3, 394 (2021)](https://arxiv.org/pdf/2010.08564v1) | full text | confirmed |
| C-004 | [Saha P, Das P, Singh M, Rai R, Patnaik S, Effect of Spin Fluctuations on Magnetoresistance and Anomalous Hall Effect in the Chiral Magnet Co8Zn8Mn4, arXiv:2310.00739 (2023)](https://arxiv.org/pdf/2310.00739v1) | full text | confirmed |
| C-005 | [Jacko AC, Fjaerestad JO, Powell BJ, A unified explanation of the Kadowaki-Woods ratio in strongly correlated metals, Nat. Phys. 5, 422 (2009)](https://arxiv.org/pdf/0805.4275v4) | full text | confirmed |
| C-006 | [Saito H, Kotani T, Miura Y, Obata M, Sato K, Ab initio calculations of the intrinsic anomalous Hall and Nernst conductivities for itinerant ferromagnets based on quasiparticle self-consistent GW method, arXiv:2612.07031 (2026)](https://arxiv.org/pdf/2612.07031v1) | full text | confirmed |
| C-007 | [Samathrakis I, Long T, Zhang Z, Singh HK, Zhang H, Enhanced anomalous Nernst effects in ferromagnetic materials driven by Weyl nodes, arXiv:2105.15132 (2021)](https://arxiv.org/pdf/2105.15132v1) | full text | confirmed |
| C-008 | [Tan KL, Cai Q, Ooi BC, Wong WF, Yao C, Zhang H, In-memory Databases: Challenges and Opportunities From Software and Hardware Perspectives, SIGMOD Record 44, 35-40 (2015)](https://api.openalex.org/works/doi:10.1145/2814710.2814717) | abstract | confirmed |
| C-009 | [Sakai A, et al., Author Correction: Iron-based binary ferromagnets for transverse thermoelectric conversion, Nature (2020)](https://www.nature.com/articles/s41586-020-2584-2) | full text | confirmed |

## Appendix C: Limits of this review

- Sakai et al. was read as the submitted version in OSTI; its Supplementary Information was not in that copy. Burkov, Ong and Liang, and Jacko et al. were read as arXiv versions. Findings resting on them could differ if the published versions differ.
- Raquet et al. (magnon MR) and Kawamiya et al. were not opened. Most background references were not checked.
- All values read from figures (diffraction spots, AHC curve, angle sweeps, MR traces) were digitised from images in the PDF; uncertainties are those of image reading, not of the experiment.
- No raw data, code or input files are available, so no calculation or fit of the paper was rerun from source.
- The thermal-averaging calculation assumes rigid bands and a temperature-independent chemical potential and magnetisation below 300 K.
