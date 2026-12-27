# Review of "Detecting a large magneto-optical shift in Py/NiO bilayers"

| | |
|---|---|
| Paper | arXiv:2609.27106, v1 (22 Sep 2026) |
| Notices on the paper | none found (arXiv listing checked 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification: partial | three of the paper's references ([22], [49], [50]) were reached only as bibliographic records; no Critical finding or Contradicted verdict rests on them |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a magnetic field of ≈5 kOe shifts an optical spectral feature of a Py(20 nm)/NiO(200 nm) bilayer by ≈400 nm (Fig. 3) and the NiO two-magnon Raman band by ≈74 cm⁻¹ (Fig. 4), derives a "magneto-optical energy" of order 10^7 eV said to match the NiO magnon energy, and concludes that the field controls antiferromagnetic magnon energies in NiO. The sample characterization holds: XRD, EDS and a ≈50 Oe exchange-bias loop shift show (111)-textured NiO with antiferromagnetic order at the Py interface. The headline results do not hold as written. The single most important reason is that the 400 nm "wavelength shift" is not shown to be an optical wavelength change: the only light source described is a 532 nm laser, yet Fig. 3 is plotted at 4–12 µm, and the paper's own conversion of the Raman shift (74 cm⁻¹ → 400 nm) is obtained only by treating Raman shifts as photon wavenumbers. For scattered light from a 532 nm laser, 74 cm⁻¹ corresponds to 2.4 nm. So Figs. 3 and 4 are not shown to be two independent observations. Every derived energy also fails recomputation from its stated inputs. What remains is one pair of Raman spectra in which the 2M band differs by ≈80 cm⁻¹ while phonon bands coincide, with no test that the field, and not heating or a spot change, causes the difference.

**In plain language.** The authors shine a green laser on a thin magnetic film and say a magnet shifts the colour of light coming back by a huge amount. The plotted "colour" is in the mid-infrared, which the green laser cannot produce. The "huge" shift is a light-scattering shift re-expressed in a unit that makes it about 170 times larger than the actual change in the colour of the scattered light, and the energy calculations do not add up. There is one interesting pair of measurements in which a magnetic feature moves, but it has not been repeated or checked against ordinary causes such as heating.

## 2. What the paper establishes

- **Sample and characterization (A-01, A-03, A-04, A-06).** Sputtered Py/NiO bilayers in which NiO is polycrystalline with a (111) preference (Fig. 1b), Ni and O are the main film elements (Fig. 1c), and a room-temperature exchange-bias shift of ≈+52 Oe appears against a centred Py loop (Fig. 1d). That shows antiferromagnetic order in NiO at least near the interface. The broader "well textured … robust antiferromagnetic behavior" (A-07) is established only in this narrower form.
- **NiO magnon structure (C-01).** That NiO's two anisotropy axes give two non-degenerate zone-centre magnon modes is established in the literature (1.07 THz and 0.14 THz [C-002]), and Fig. 2b shows them correctly.
- **Raman spectra (D-01, D-03, D-05).** The Raman bands are assigned in the established order (one-phonon, three two-phonon bands, two-magnon band). In Fig. 4b the phonon bands of the 0 Oe and 5 kOe spectra coincide, which rules out a uniform calibration drift between those two acquisitions, while the 2M band differs by 82 ± 10 cm⁻¹ (read; the text gives ≈74 cm⁻¹, within reading uncertainty). This pair of spectra is the paper's most robust new observation (D-02, in narrower form).
- **Spin-current attenuation (C-07, C-08, in narrower form).** If spin current in NiO decays with a length of ≈10 nm, as measured for NiO below 50 nm [C-003], a spin current injected from Py would be negligible after 200 nm.

## 3. Main problems

### 3.1 Critical

#### I-1: The Fig. 3 "wavelength shift" is not shown to be an optical measurement, or to be independent of Fig. 4 (B-01, B-02, B-03, D-04)

The set-up has one stated light source, a 532 nm laser (p. 4; Fig. 3 caption), and Fig. 3a is a "relative reflection" spectrum from 4 to 12 µm. No infrared source, spectral range or reference for "relative" reflectance is given (B-01). Two coincidences tie Fig. 3 to the Raman data. First, the Fig. 3a peaks (7.14 and 7.56 µm) equal the reciprocals of the Fig. 4b 2M positions (1407 and 1325 cm⁻¹ → 7.11 and 7.55 µm), and the weak 10 µm feature sits at the reciprocal of the 2LO band at 1001 cm⁻¹ (B-02). Second, the paper's conversion "74 cm⁻¹, corresponding to a wavelength variation of about 400 nm" (p. 8) holds only as 10⁴/1326 − 10⁴/1400 = 0.40 µm, which treats each Raman shift as the wavenumber of a photon. The light actually scattered from a 532 nm laser at those shifts lies at 572.4 and 574.8 nm, 2.4 nm apart (D-04). The end points of Fig. 3b reproduce the paper's 74 cm⁻¹ to 0.3 cm⁻¹. Whatever Fig. 3 is, its "400 nm" is not a measured optical wavelength change, and its agreement with Fig. 4 is not shown to come from independent data. An infrared measurement of the same excitations would also put features at these positions, but the paper describes no source that could produce one, and it divides Δλ by the 532 nm laser wavelength (p. 7), treating Δλ as a shift of the laser light. In addition, the 20 ramp points of Fig. 3b lie on a straight line to within 0.0015 µm, at the digitisation limit, though the spectra they come from are ≈1 µm wide and visibly noisy. No extraction method or error bars are given (B-03).

*What would resolve it:* the raw detector output for Fig. 3 with the instrument's calibrated wavelength axis and the identity of the light source; for Fig. 4, the detected scattered wavelengths.

#### I-2: The quantitative energy analysis does not follow from its inputs (C-02, C-03, C-05, C-06)

- **The magnon splitting.** ΔE_αβ is given as 2.6 × 10^7 eV, printed with a positive exponent (p. 5). The paper's own Fig. 2b shows Δf_αβ ≈ 0.94 THz, and hΔf = 3.9 meV, which agrees with the established 1.07 THz and 0.14 THz modes [C-002]. Neither exponent sign turns 2.6 into 3.9: 10⁻⁷ eV corresponds to 60 MHz (C-02).
- **The gyromagnetic ratio.** The paper uses γ = 2π × 2.8 MHz/kOe. The electron value is 2π × 2.80 GHz/kOe [C-001], so the paper's figure is 10³ too small (C-03).
- **The magneto-optical energy.** The expression ΔE_M-O = γhΔλΔH/λ_Laser is given without derivation. It is said to equal 1.1 × 10^7 eV and then to "yield" 1.6 × 10^7 eV. Evaluated with the stated inputs it gives 2.96 × 10⁻⁷ eV, and with the correct γ 3.0 × 10⁻⁴ eV. It also divides a Δλ measured near 7 µm by the 532 nm laser wavelength (C-05).
- **The comparison.** The claim that the two energies are "comparable" (C-06) therefore compares two wrong numbers. Recomputed from the paper's own inputs, the two energies differ by a factor of 13 to 10⁴. Read with negative exponents, the stated inputs give 2.96 × 10⁻⁷ eV, close to the quoted 2.6 × 10⁻⁷ eV; but that agreement needs both γ 10³ too small and a ΔE_αβ that contradicts Fig. 2b, and correcting either removes it.

*What would resolve it:* a derivation of ΔE_M-O from a stated physical model, and both energies recomputed with correct constants and propagated uncertainty.

#### I-3: Field control of magnon energies and "strong magneto-optical coupling" are not established; ordinary alternatives are untested (E-02, E-03, E-06, D-02, D-07, B-04)

With Fig. 3 not shown to be independent (I-1) and the analysis failing (I-2), the evidence for E-02 and E-03 is one pair of Raman spectra (Fig. 4b). Its size is exceptional. A 9–10 meV shift of the exchange-dominated 2M band at 0.5 T is ≈160 times the electron Zeeman energy (0.06 meV [C-001]), and it exceeds the NiO zone-centre magnon energies themselves (4.4 and 0.6 meV [C-002]). No mechanism for this amplification is proposed (D-02). The ordinary explanations are not excluded by any measurement:

- a different local temperature in the two acquisitions;
- a different spot on a textured polycrystalline film, if spots differ in grain orientation: 2M depends on film orientation, by ≈20 cm⁻¹ between (111) and (001) films while two-phonon bands stay fixed [C-005]. That is about a quarter of the observed difference, so it would not explain all of it alone;
- sample motion in the field.

None of the usual checks was made: no field series, no ±H, no zero-field repeat, no spot temperature, no second sample. The 2M-only change localises the difference to a magnetic feature but does not show that the field caused it (D-07). For Fig. 3 the caption's claim that monotonic behaviour rules out thermal effects fails, because coil heating also grows monotonically with field (B-04). The plateau above 5 kOe in Fig. 3b weighs against coil heating if the field really rises beyond 5 kOe, but no temperature is measured. "Strong magneto-optical coupling" is not quantified, and no magneto-optical observable other than the ordinary Py Kerr loop of Fig. 1d is reported (E-03). The platform claim (E-06) rests on E-02.

D-02, D-07 and B-04 are Major, not Critical: a narrower statement survives for D-02, and D-07 and B-04 are not headline claims. They are grouped here because they share the cause.

*What would resolve it:* a Raman field series up and down and with H reversed, on one spot at recorded temperature, on two samples and on a NiO-only film.

### 3.2 Major

#### I-4: The NiO origin of the effect is argued only against spin-current injection, not against the Py layer's own optical response (E-01, C-08)

The abstract's attribution of the effect to "magnons intrinsic to the antiferromagnetic NiO layer rather than … spin currents injected by the Py underlayer" rests on an exponential spin-current decay over ≈7 nm. That length is cited to Ref. [32], which concerns CuMnAs and gives no NiO value [C-004]. A NiO measurement gives 9–11 nm below 50 nm, with slower decay above [C-003], so a single exponential extrapolated to 200 nm is assumed rather than shown (C-08).

More directly, the argument does not address the optical probe reaching Py. NiO's band gap of ≈3.6 eV [C-005] lies above the 2.33 eV laser photon energy, and Fig. 1d itself records the Py loop optically through the bilayer. The paper also states that magneto-optical activity in hybrid structures is "primarily governed by the ferromagnetic component" (p. 6). No Py-free or NiO-free control is measured. The narrower statement that stands is that the band which differs in Fig. 4b is the NiO 2M band (E-01).

*What would resolve it:* the Fig. 3 and Fig. 4 measurements on a 200 nm NiO film without Py.

#### I-5: Mechanistic and "quantitative measure" statements have no model behind them (E-04, E-05)

The conclusion makes two such statements:

- that the zero-field magnon gap "enabl[es] efficient magneto-optical coupling" (E-05);
- that the "wavelength shift" is "a quantitative measure of the interaction strength" (E-04).

No model connects either to the data. The gap concerns zone-centre modes (≈5 and 36 cm⁻¹), while the band that moves is the zone-boundary 2M band at ≈1400 cm⁻¹. The only expression that uses Δλ is the contradicted C-05.

*What would resolve it:* a model that predicts the size and field dependence of the 2M shift from stated parameters.

## 4. Minor and cosmetic points

- A-02: a ≈200 nm "native" SiO2 layer from "natural oxidation" is asserted without measurement or source.
- A-05: the weak Fe EDS signal is attributed to an EDS sensitivity limit of "approximately 10%" without source. A buried 20 nm layer explains it as well.
- A-07: "well textured" and "robust" AF behaviour are not quantified.
- B-05, B-06: the magnetoplasmonic analogy is cited to works ([44], [47]) that concern spin-torque oscillators and spin current, not plasmonic crystals [C-006, C-007]. The analogy as stated would point to the ferromagnetic Py layer.
- C-04: Planck's constant is given as 4.3 × 10⁻¹⁵ eV s; the exact value is 4.1357 × 10⁻¹⁵ [C-001].
- C-07: the 7 nm NiO decay length is cited to a CuMnAs paper [C-004].
- D-01: all two-phonon and 2M positions lie ≈87 ± 3 cm⁻¹ below established room-temperature NiO values [C-005], which suggests a wavenumber-axis offset. The text calls 2M "the most intense band", but in Fig. 4a the one-phonon band is stronger.
- D-06: Raman saturation above 5 kOe is asserted; no Raman spectra above 5 kOe are shown.
- E-07: NiO is said to have "been demonstrated" to generate THz radiation via magneto-optical interactions [44]. Ref. [44] is a theoretical spin-torque proposal [C-006].
- Field value for Fig. 4b: 5.2 kOe in the text, 5 kOe in the legend and caption.
- References:
  - [3] and [4] are cited but missing from the list.
  - Five works appear twice under different numbers ([12]/[24], [14]/[22], [17]/[48], [20]/[29], [23]/[45]).
  - Several citation ranges ("[32–36]" for non-reciprocal optics, "[21-30]" for γ) point to unrelated works.
- No text addressed to reviewers or AI systems was found in the paper.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

- **Read in full or in abstract:**
  - [25] Wang et al. supports spin transmission through thin NiO, and shows slower decay above 50 nm [C-003].
  - [39] Satoh et al. supports the NiO zone-centre mode frequencies, but is a pump–probe study, not the field-dependent Raman methodology it is cited for [C-002].
  - [32] Wadley et al. (CuMnAs) does not support the NiO decay length, the NiO magnon non-degeneracy or the non-reciprocal-optics passage it is cited for [C-004].
  - [44] Cheng et al. is a theoretical proposal and does not support a "demonstration" via magneto-optics [C-006].
  - [47] Lin et al. concerns thermally injected spin current and does not support the plasmonic-crystal statements [C-007].
- **Reached only as records (could not access):** [22] Arana et al. [C-008], [49] Hildever et al. [C-010] and [50] Rezende et al. [C-009]. No verdict rests on them.
- **Not reached:** [33], [51]–[54], and the remaining members of the [41–50] range cited for the ΔE_M-O expression.
- **Records:** all 35 references checked by identifier have matching records and no notices.

## 7. Methods

- **Sound:**
  - sample growth and Fig. 1 characterization (Topic 1);
  - the coincidence of phonon bands in Fig. 4b, which excludes a uniform calibration drift (Topic 3).
- **Gaps:**
  - the measurement producing Fig. 3 is undescribed and inconsistent with the stated source (Topic 2);
  - Raman acquisition and calibration parameters are absent, and band positions are offset (Topic 3);
  - there are no control samples, no field reversal and no temperature monitoring (Topic 4);
  - every derived number fails recomputation (Topic 5);
  - there are no repeats or uncertainties, and the scatter in Fig. 3b is smaller than the spectra allow (Topic 6);
  - data are available only on request (Topic 7).

## 8. What would settle the open questions

Most decisive first. Items 1–3 are the smallest set that would resolve the Critical findings.

1. **(Critical, I-1)** The raw spectrometer output behind Fig. 3, with the light source, detector range and calibrated wavelength axis, and the detected scattered wavelengths behind Fig. 4b.
2. **(Critical, I-2)** A derivation of ΔE_M-O from a stated model, and both energies recomputed with correct constants (h, γ_e/2π = 2.80 GHz/kOe) and uncertainties.
3. **(Critical, I-3)** A Raman field series, up and down and with H reversed, on a fixed spot with the spot temperature recorded, repeated on a second sample.
4. **(Major, I-4)** The same Raman and optical measurements on 200 nm NiO without Py, and on Py alone.
5. A Raman calibration spectrum and the acquisition parameters (excitation, power, resolution).
6. Raw data deposited with an identifier.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: field produces a measurable shift of reflectance features (Fig. 3a) | not established |
| B-03: monotonic shift of up to ~400 nm, saturating | not established |
| C-05: magneto-optical energy ≈1.1–1.6 × 10^7 eV | contradicted |
| C-06: that energy is comparable to the NiO magnon energy scale | contradicted |
| D-02: the field induces a ≈74 cm⁻¹ shift of the Raman spectrum | established in part |
| E-01: effect originates in NiO magnons, not in Py-injected spin currents | established in part |
| E-02: direct evidence for field control of AF magnon energies | not established |
| E-03: unequivocal evidence of strong magneto-optical coupling | not established |
| E-06: Py/NiO is a promising platform for optical AF spin dynamics | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Py 20 nm / NiO 200 nm sputtered | 1 | Supported | none | Medium |
| A-02 | native SiO2 ≈200 nm | 1 | Unsupported | Minor | Medium |
| A-03 | XRD: polycrystalline, (111) preferred | 1 | Supported | none | Medium |
| A-04 | EDS: strong O and Ni | 1 | Supported | none | High |
| A-05 | weak Fe due to EDS sensitivity <10% | 1 | Unsupported | Minor | Medium |
| A-06 | exchange-bias loop shift | 1 | Supported | none | High |
| A-07 | NiO well textured, robust AF | 1 | Partially Supported | Minor | Medium |
| B-01 | 532 nm laser + spectrometer + mid-IR diode | 1 | Unsupported | Critical | Medium |
| B-02 | field shifts Fig. 3a reflectance features | 3 | Unsupported | Critical | Medium |
| B-03 | shift up to ~400 nm, saturating | 3 | Unsupported | Critical | Medium |
| B-04 | monotonic, so not thermal | 2 | Unsupported | Major | High |
| B-05 | consistent with plasmonic crystals [44–50] | 1 | Unsupported | Minor | Medium |
| B-06 | related magneto-optical mechanism | 2 | Unsupported | Minor | Medium |
| C-01 | two anisotropy axes lift magnon degeneracy | 1 | Supported | none | Medium |
| C-02 | ΔE_αβ = 2.6 × 10^7 eV | 1 | Contradicted | Critical | High |
| C-03 | γ = 2π × 2.8 MHz/kOe | 1 | Contradicted | Critical | High |
| C-04 | h = 4.3 × 10⁻¹⁵ eV s | 1 | Contradicted | Minor | High |
| C-05 | ΔE_M-O = 1.1 / 1.6 × 10^7 eV | 2 | Contradicted | Critical | High |
| C-06 | ΔE_M-O comparable to magnon scale | 2 | Contradicted | Critical | High |
| C-07 | NiO spin decay length ≈7 nm [32] | 1 | Partially Supported | Minor | Medium |
| C-08 | exp(−200/7): Py spin current negligible | 2 | Partially Supported | Major | Medium |
| D-01 | Raman band assignments and positions | 1 | Partially Supported | Minor | Medium |
| D-02 | field induces Raman shift | 3 | Partially Supported | Major | Medium |
| D-03 | shift ≈74 cm⁻¹ | 2 | Supported | none | Medium |
| D-04 | 74 cm⁻¹ ↔ 400 nm, agrees with Fig. 3 | 2 | Contradicted | Critical | High |
| D-05 | phonon modes unchanged | 1 | Supported | none | High |
| D-06 | no further shift above 5 kOe | 1 | Unsupported | Minor | High |
| D-07 | purely magnonic origin, MO detection | 2 | Unsupported | Major | Medium |
| E-01 | origin in NiO magnons, not Py spin currents | 3 | Partially Supported | Major | Medium |
| E-02 | direct evidence of field control of magnon energies | 3 | Unsupported | Critical | Medium |
| E-03 | unequivocal evidence of strong MO coupling | 3 | Unsupported | Critical | Medium |
| E-04 | Δλ as quantitative measure of interaction | 2 | Unsupported | Major | High |
| E-05 | zero-field gap enables MO coupling | 2 | Unsupported | Major | Medium |
| E-06 | promising platform | 2 | Unsupported | Critical | Medium |
| E-07 | NiO THz emission demonstrated via MO [44] | 1 | Unsupported | Minor | High |

Counts: 7 Supported, 6 Partially Supported, 16 Unsupported, 6 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mohr et al., CODATA 2022, arXiv:2409.03787 | full_text | confirmed |
| C-002 | Satoh et al., PRL 105, 077402 (2010) [paper's 39] | full_text | confirmed |
| C-003 | Wang et al., PRL 113, 097202 (2014) [paper's 25] | full_text | confirmed |
| C-004 | Wadley et al., Science 351, 587 (2016) [paper's 32] | full_text | confirmed |
| C-005 | Kaur et al., arXiv:2412.03047 (2024) | full_text | confirmed |
| C-006 | Cheng, Xiao, Brataas, PRL 116, 207603 (2016) [paper's 44] | full_text | confirmed |
| C-007 | Lin et al., PRL 116, 186601 (2016) [paper's 47] | abstract | confirmed |
| C-008 | Arana et al., PRB 102, 104405 (2020) [paper's 22] | metadata | unverified |
| C-009 | Rezende et al., PRB 102, 054435 (2020) [paper's 50] | metadata | unverified |
| C-010 | Hildever et al., Appl. Opt. 63, 4518 (2024) [paper's 49] | metadata | unverified |

Status values are final after Phase 7 (07_verification.md).

## Appendix C: Limits of this review

- No supplementary material exists; no raw data were available ("on reasonable request").
- [22], [49] and [50] were reached only as bibliographic records, and [33], [51]–[54] and most of [41]–[50] were not read. The ΔE_M-O expression's cited basis ([41–50]) could therefore not be checked beyond [44] and [47].
- Plot values were read from 300 dpi renderings of figures embedded at ≈140–230 ppi; reading uncertainties are given where values are used.
- The hypothesis that Fig. 3 is Raman data plotted on a reciprocal axis is not established: the peak positions coincide, but the curve shapes were not shown to be identical. The findings in I-1 do not depend on it.
- The NIST constants pages could not be reached from this environment; constants were taken from the CODATA 2022 paper instead.
- Statements in the claim blocks marked as the reviewer's recollection (the typical thickness of a native oxide, the Zeeman cancellation for two-magnon pairs, the temperature dependence of 2M) were not verified, and no verdict rests on them.
