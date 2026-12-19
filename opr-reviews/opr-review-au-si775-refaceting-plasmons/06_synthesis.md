# Review of "Quasi-one-dimensional adsorbate-induced refaceting and plasmon evolution mediated by gold atomic wires on Si(775)"

| | |
|---|---|
| Paper | arXiv:2612.17105, v1 (10 Dec 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper deposits 0.32–0.96 ML of Au on vicinal Si(775) and follows the facet structure with SPA-LEED and the wire plasmons with momentum-resolved EELS. Two things are well shown. Adding Au beyond the 0.32 ML optimum changes the (775) step array into (553) facets coexisting with √3×√3-Au (111) areas at 0.56–0.64 ML. LEED and EELS agree on this, and the geometry and Au budget recompute correctly. The plasmons are 1D throughout, and their dispersion changes in step with the facets. Several abstract-level statements go further than the data. The (332) facet at 0.48 ML rests on one first-order spot position at one electron energy, and the (331) facet near 1 ML is not shown. The abstract places (111) coexistence "above 0.40 ML" using √3×√3 spots that appear only from 0.56 ML. The "insulating" (111) terraces and the "dominant" e-h decay are interpretations that the data allow but do not single out. The most important reason is that the new facet assignments and the two electronic headlines are each argued from one kind of measurement, without the energy-dependent diffraction, real-space imaging or electronic spectroscopy that would exclude ordinary alternatives.

**In plain language.** Gold atoms laid on a finely stepped silicon surface reshape the steps. The paper shows clearly that adding gold turns wide steps into narrower ones next to flat gold-covered patches, and that the gold "wires" on the steps keep carrying one-dimensional electron waves whose behaviour changes with the step type. The claims about an intermediate step type, about the flat patches being electrically insulating, and about why the electron waves die out are plausible but not proven by the measurements shown.

## 2. What the paper establishes

- **Au-driven refaceting at fixed orientation (C-01, C-07, C-08).** The (775) step train at 0.32 ML (B-01) gives way, at 0.56–0.64 ML, to a regular (553) series (peaks read at ~21.8, 43.8, 64.0, 85.6 %SBZ in Fig. 2c) with √3×√3 spots (Fig. 2b). Coexistence with flatter (111) areas follows from the geometry. This matches earlier STM reports of higher-angle facets above 0.32 ML on 8° samples [C-005].
- **Geometric bookkeeping (C-06, C-09 arithmetic, C-10).** Inclinations, area fractions (85 %/15 % and 69.1 %/30.9 %) and the Au budgets (0.47 and 0.64 ML) are all correct.
- **1D plasmons on all facets (D-01, D-03).** Dispersing losses appear only along the wires; the full k⊥ series is shown at 0.56 ML and single-k⊥ spectra for every coverage (Fig. 3).
- **Plasmons track the structure (D-05, D-07, D-09, F-02, F-03).** 0.40 ML equals 0.32 ML, as LEED suggests. 0.56/0.64 ML matches macroscopic Si(553)-Au (Fig. 4b), a two-technique identification of the (553) facets. The 0.48 ML dispersion is the steepest of the series. Coverage therefore tunes the wire plasmon by a factor of ~1.45 at 0.12 Å⁻¹.
- **Robust optimal-coverage structure (B-03, C-02, C-11).** The ×3 modulation persists to +0.1 ML; the broadening at 0.40 ML and the split √3 spots are read in the standard way.
- **Methods done well.** A Si(553)-Au reference measured with the same instrument gives an internal benchmark for the plasmon fingerprints. The raw loss spectra are shown alongside the fitted dispersions. Clean-surface diffraction is shown as a baseline. The fitted spectral components are stated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**(a) The (332) and (331) facets of the headline sequence are not established (C-05, C-14, C-12; E-01).** At 0.48 ML the (332) assignment rests on one first-order peak at "about 19 %SBZ" in a single-energy profile. The higher orders expected for a regular (332) array (~38, 57, 76 %SBZ) are not visible. The visible peaks (~±45, +65, ±87–89 %SBZ, read from Fig. 2c) fall near (775) and (553) orders. A disordered mixture of (775)-like and (553)-like terraces would put the first-order intensity near the inverse mean terrace width (~18 Å, ~18.5 %SBZ), and nothing in the paper excludes this. The plasmon cannot settle it: the 0.48 ML dispersion is assigned to (332) from the LEED, and there is no independent (332) reference. It does show that the 0.48 ML surface is distinct (steepest dispersion). For (331) no peak positions are given. Ref. [27], which the paper cites, predicts a stable Si(775)-Au structure at 0.96 ML with a √3-like terrace structure [C-001]. That is an alternative the paper does not discuss. Resolve with energy-dependent SPA-LEED (facet-rod inclination) [C-012] or STM at 0.48 and 0.96 ML. The paper itself says the (332) structure needs atomically resolved microscopy.

**(b) The abstract dates (111) coexistence too early (C-13).** "Above 0.40 monolayer … as evident from the appearance of the √3 × √3 diffraction pattern": the text says √3×√3 is faint at 0.56 ML only after extended annealing, and that at 0.48 ML the (111) areas "remain invisible in LEED". The established statement is coexistence from ~0.56–0.64 ML upward. Below that, coexistence is a geometric inference tied to the (332) assignment.

**(c) The quasi-1D wires as the cause of the facet sequence (C-15).** The data are consistent with facets that keep the Au double strand, plus (111)-√3×√3-Au areas. No facet energetics are computed, so the alternative driving force cannot be separated: the stability of the 2D √3×√3-Au phase. For (331) facets the paper says they cannot hold a double strand, which weakens the wire-based mechanism for the last member of the sequence. The theory source cited, [30], could not be opened (C-010).

**(d) "(111) terraces are insulating" (E-02).** The paper names two explanations for the missing (111) plasmon: small, disordered facets, or insulating facets. It prefers the second because the (553) dispersion is unchanged between 0.56 and 0.64 ML, a fact that does not bear on the (111) areas. ARPES on flat Si(111)α-√3×√3-Au shows small electron pockets at EF [C-003], i.e. a metallic but low-density surface state. That work is not cited. A weak, heavily damped 2D plasmon is therefore a third possibility. The text's own hedge, "insulating or has very low conductance", is what the data allow. ARPES or STS on these areas would settle it.

**(e) e-h pair generation as the dominant decay (E-04, E-05).** Linewidths extrapolating to zero at zero energy are consistent with Landau damping. They are equally expected for other damping that scales with frequency or wave vector. The extrapolation is drawn as a guide line, without intercept uncertainties or a stated resolution treatment. For 0.40 and 0.96 ML (Fig. S3b) a straight line through the data reaches roughly +30–40 meV, so "for all θAu" is not shown. The conclusion's own phrasing, "fully compatible with", is the supported form. A Landau-damping width computed from the known (553)-Au band [23] would test "dominant".

**(f) "Quasi-1D properties are mixed with anisotropic 2D properties" (C-18).** This holds structurally: 2D (111)-√3×√3-Au areas coexist with the wire facets from ~0.56 ML. It does not hold electronically. The paper's own EELS response "remains strictly one-dimensional along the wires", and the (111) areas show no plasmon. The conclusion's "drives the system away from quasi-1D towards 2D properties" is therefore a structural statement only. An electronic signature of the 2D component would settle it.

## 4. Minor and cosmetic points

- B-02: correlation lengths of 150–180 nm are given without a profile fit or the instrumental transfer width.
- B-04: "the model of [27] does not account for" the ×3 modulation; no structure-factor calculation is shown.
- B-05: Fig. S1 is cited for Si(553) but shows only Si(775); the 0.03 ML figure is not in the abstract of [46].
- B-06, C-04: Fig. 2(e) has no 0.56 ML curve, although it is cited for the vanishing of the modulation there. Fig. S2(c) reports a ×3 modulation at 0.96 ML, which conflicts with its use as a (775) signature.
- C-03: at 0.48 ML only the first-order (775) spot is shown to be absent.
- C-09: "saturation at 0.64 ML in agreement with observation" has no data point between 0.64 and 0.96 ML. The √3×√3-Au local coverage is 0.76–0.96 ML [C-002], not exactly 1 ML.
- C-16, C-17: mechanism wording. The "obvious" increase of surface free energy is not derived.
- D-02: "exceptionally narrow" widths are not quantified; HWHM/E ≈ 0.25–0.4.
- D-04: the ~240 meV non-dispersive loss is assigned to quantum-well states without a test. Alternatives: a vibrational loss (Si–H near 255–260 meV; hydrogen contamination is a known issue [C-004]), an interband transition, or finite-segment modes.
- D-06: "even higher than macroscopic Si(553)" is within point scatter across panels.
- D-08, D-10, E-06: explanations offered without calculation. D-10 departs from the terrace-width explanation in the earlier Ref. [54] [C-004] without saying so.
- D-11, E-07: "always" near 0.05 Å⁻¹ has the stated 0.48 ML exception. "Almost identical" HWHM holds for 0.56 ML below ~300 meV.
- A-01: no coverage uncertainty.
- A 700 °C anneal (Fig. 2e, S1) is not described in the methods.
- Ref. [31] year: the record gives 2019; the citation says 2018.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [54] Lichtenstein et al. 2016 (full text) supports its use for the dispersion fits. It also gives the terrace-width explanation that D-10 sets aside, and warns about beam-activated hydrogen (D-04).
- [27] Braun et al. 2017 (abstract) supports the 0.32 ML model in part. Its 0.96 ML stable structure is not addressed by the paper.
- [47] Nagao et al. 1998 (abstract) supports in part: √3×√3-Au over 0.76–0.96 ML rather than exactly 1 ML.
- [46] Mamiyev et al. 2021 (abstract): could not access the specific numbers cited.
- [30] Fink et al. 2022: could not access (metadata only).
- Uncited, relevant: Crain et al. 2002 (full text), a metallic α-√3×√3-Au surface state, bearing on E-02.
- Background reference records were checked by script: 48 of 51 match. The three flags were a diacritic, a year (2019 vs 2018), and an identifier-parsing artefact.

## 7. Methods

- SPA-LEED (Topic 1): sound for (775) and (553). Facet orientation was never determined from energy-dependent spot positions, which leaves the (332) and (331) facets unidentified.
- Preparation and coverage (Topic 2): standard recipe. Coverage uncertainty and the preparation sequence are not stated.
- EELS acquisition (Topic 3): no ageing or contamination check, which matters for the 240 meV loss and the widths.
- Fitting (Topic 4): dispersion positions are robust. Linewidth extrapolations lack uncertainties and a resolution treatment.
- Replication (Topic 5): one data set per coverage. LEED and EELS change together, which partly makes up for this.
- Consistency (Topic 6): several figure cross-references do not show what is cited. Computed numbers are correct.
- Independent techniques (Topic 7): two techniques, no real-space or electronic-structure probe, no new theory.
- Availability (Topic 8): plotted data only.

## 8. What would settle the open questions

1. Energy-dependent SPA-LEED (spot positions vs primary energy) at 0.48 and 0.96 ML, or STM of those surfaces. This would settle (332) and (331) (C-05, C-12, C-14, E-01, E-03) and the (111) onset (C-13).
2. ARPES or STS on the √3×√3-Au (111) areas, or on flat Si(111) prepared identically (E-02).
3. Landau-damping widths computed from the (553)-Au band of Ref. [23], with resolution-deconvolved HWHM fits and intercept uncertainties for every coverage (E-04, E-05, E-06).
4. First-principles facet free energies vs Au chemical potential, including the 0.96 ML structure of Ref. [27] (C-15, C-17).
5. Coverage calibration with uncertainty; repeat preparations at 0.48 and 0.64 ML (A-01, C-09, D-06).
6. The 240 meV loss vs terrace width and measurement time (D-04).

No Critical findings; the smallest set that would resolve the Major findings is items 1–3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Au drives refaceting of Si(775) at fixed orientation | established |
| C-14: sequence (775), (332), (553), (331) seen in LEED | established in part |
| C-15: quasi-1D nature of the wires stabilizes the sequence | established in part |
| C-13: (111) coexistence above 0.40 ML, evident from √3×√3 | established in part |
| C-18: quasi-1D mixed with anisotropic 2D properties | established in part |
| D-03: plasmon dispersion strictly anisotropic | established |
| E-01: dispersion identifies the various facets | established in part |
| E-02: (111) terraces insulating | established in part |
| E-05: e-h pair generation is the dominant decay | established in part |
| F-02: Au coverage tunes the plasmon dispersion | established |
| F-03: strong structure–electronic correlation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | QMBs precisely control Au amount | 1 | Partially Supported | Minor | Medium |
| A-02 | EELS resolution 0.001 Å⁻¹, ~25 meV | 1 | Supported | none | Medium |
| A-03 | Single primary energy justified by prior work | 1 | Supported | none | Medium |
| B-01 | Long-range step order only after Au | 1 | Supported | none | High |
| B-02 | Correlation lengths 150–180 nm | 1 | Unsupported | Minor | Medium |
| B-03 | ×3 modulation robust to +0.1 ML | 1 | Supported | none | High |
| B-04 | Model of [27] does not account for ×3 | 2 | Unsupported | Minor | Low |
| B-05 | Si(775) tolerates more surplus than Si(553) | 2 | Partially Supported | Minor | Low |
| B-06 | ×3 modulation signature of (775) facets | 2 | Partially Supported | Minor | Medium |
| C-01 | Au drives refaceting at fixed orientation | 2 | Supported | none | Medium |
| C-02 | Broadening at 0.40 ML | 1 | Supported | none | Medium |
| C-03 | (775) spots absent at 0.48 ML | 2 | Partially Supported | Minor | Medium |
| C-04 | 1/3 modulation vanishes at 0.56 ML | 1 | Unsupported | Minor | High |
| C-05 | (332) facet at 0.48 ML | 2 | Partially Supported | Major | Medium |
| C-06 | 85 % (332), 15 % (111) | 1 | Supported | none | High |
| C-07 | (553) facets at 0.56–0.64 ML | 2 | Supported | none | High |
| C-08 | √3×√3 implies (111) coexistence | 2 | Supported | none | Medium |
| C-09 | 69.1 % (553); saturation at 0.64 ML | 1 | Partially Supported | Minor | Medium |
| C-10 | (332) double-chain budget 0.47 ML | 1 | Supported | none | High |
| C-11 | Split √3 spots: stacking-fault network | 1 | Supported | none | Medium |
| C-12 | (331) facets near 1 ML | 2 | Unsupported | Minor | Medium |
| C-13 | (111) coexistence above 0.40 ML (abstract) | 2 | Partially Supported | Major | High |
| C-14 | Sequence (775),(332),(553),(331) | 2 | Partially Supported | Major | Medium |
| C-15 | Quasi-1D wires stabilize the sequence | 2 | Partially Supported | Major | Medium |
| C-16 | Surplus taken up by shorter terraces | 2 | Partially Supported | Minor | Medium |
| C-17 | Surface free energy "obviously" increases | 2 | Unsupported | Minor | Medium |
| C-18 | Quasi-1D mixed with anisotropic 2D | 2 | Partially Supported | Major | Medium |
| D-01 | Drude background, metallic chains | 1 | Supported | none | Medium |
| D-02 | Exceptionally narrow half-widths | 2 | Unsupported | Minor | Medium |
| D-03 | Strictly anisotropic response | 1 | Supported | none | Medium |
| D-04 | 240 meV loss = quantum-well states | 2 | Unsupported | Minor | Medium |
| D-05 | 0.40 ML dispersion = 0.32 ML | 1 | Supported | none | High |
| D-06 | 0.48 ML steepest, above Si(553) | 2 | Partially Supported | Minor | Medium |
| D-07 | 0.56/0.64 ML = (553) facets | 1 | Supported | none | Medium |
| D-08 | Lower slope from surplus Au | 2 | Unsupported | Minor | Medium |
| D-09 | Si(775)/Si(553) slopes differ ~50 % | 1 | Supported | none | Medium |
| D-10 | Three bands explain flatter dispersion | 2 | Unsupported | Minor | Medium |
| D-11 | Imax near 0.05 Å⁻¹ from excitation process | 2 | Partially Supported | Minor | Medium |
| E-01 | Dispersion identifies facets | 2 | Partially Supported | Major | Medium |
| E-02 | (111) terraces insulating | 2 | Partially Supported | Major | Medium |
| E-03 | 0.96 ML plasmon from (331) facets | 2 | Unsupported | Minor | Medium |
| E-04 | HWHM → 0 at E → 0 for all θAu | 2 | Partially Supported | Major | Medium |
| E-05 | e-h pairs dominant decay | 2 | Partially Supported | Major | Medium |
| E-06 | Band curvature explains sub-linear HWHM | 2 | Unsupported | Minor | Medium |
| E-07 | HWHM 0.56 ML ≈ Si(553) | 1 | Partially Supported | Minor | Medium |
| F-01 | Electronic response not addressed before | 1 | Supported | none | Low |
| F-02 | Au tunes plasmon dispersion | 1 | Supported | none | Medium |
| F-03 | Structure–electronic correlation | 1 | Supported | none | Medium |

Counts: 19 Supported, 18 Partially Supported, 11 Unsupported, 0 Contradicted, 0 Cannot Evaluate (48 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Braun et al., Phys. Rev. Materials 1, 055002 (2017) | abstract | confirmed |
| C-002 | Nagao et al., Phys. Rev. B 57, 10100 (1998) | abstract | confirmed |
| C-003 | Crain et al., Phys. Rev. B 66, 205302 (2002) | full_text | confirmed |
| C-004 | Lichtenstein et al., Phys. Rev. B 93, 161408 (2016) | full_text | confirmed |
| C-005 | Pedri, Wu, Gallagher, J. Phys. Conf. Ser. 61, 322 (2007) | abstract | confirmed |
| C-006 | Mamiyev et al., Phys. Rev. Lett. 126, 106101 (2021) | abstract | confirmed |
| C-007 | Lichtenstein et al., Phys. Rev. B 97, 165421 (2018) | abstract | confirmed |
| C-008 | Sanna et al., J. Phys. Chem. C 122, 25580 (2018) | abstract | confirmed |
| C-009 | Hild et al., Surf. Sci. 512, 117 (2002) | metadata | unverified |
| C-010 | Fink et al., Surf. Sci. 718, 122010 (2022) | metadata | unverified |
| C-011 | Pedri, Toppozini, Gallagher, Surf. Sci. 601, 924 (2007) | metadata | unverified |
| C-012 | Horn-von Hoegen, Z. Kristallogr. 214, 591 (1999) | abstract | confirmed |
| C-013 | Nagao, Surf. Interface Anal. 40, 1764 (2008) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary material: complete (Figs. S1–S3 in the PDF); no ancillary files.
- Full texts behind APS, Elsevier, ACS and Wiley paywalls could not be reached (HTTP 403). [27], [42], [46], [47], [23] were read at abstract level only. [30], [5] and [7] were not read beyond their records (C-009–C-011, unverified). No verdict rests on an unverified source.
- No raw data: every peak position, dispersion value and linewidth quoted in this review was read from digitized figure renderings (stated precision ±1–2 %SBZ, ±10–20 meV).
- The novelty claim (F-01) was checked with one web search only.
- The whole method ran in one agent: no sub-agent tool was available, so Phase 7 was not done in a fresh context.
