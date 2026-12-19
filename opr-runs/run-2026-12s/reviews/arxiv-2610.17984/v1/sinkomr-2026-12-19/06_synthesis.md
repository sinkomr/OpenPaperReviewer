# Review of "Direct view of exciton and carrier dynamics in twisted bilayer graphene"

| | |
|---|---|
| Paper | arXiv:2610.17984, v1 (13 Oct 2026) |
| Notices on the paper | none found on the arXiv landing page (checked 2026-12-19); no ancillary files |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review; the intake question was not asked because the run was automated) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: 9 outside sources were opened (C-001 to C-004 at full text; C-007, C-008, C-009, C-012 and C-013 at abstract level) and are confirmed, and 5 remain unverified (C-005, C-006, C-010, C-011, C-014; record level or abstract without the cited statement). No Critical severity or Contradicted verdict rests on an unverified source; the only Contradicted verdict (A-07) rests on the paper's own numbers.

## 1. Summary

The paper uses spatially resolved TR-ARPES on one 9° twisted bilayer graphene island on H-intercalated SiC to report (i) a pump-induced feature in the m-point spectrum 0.4 eV below the modelled conduction band, assigned to the predicted ghost-Fano exciton, and (ii) a factor 1.5 difference in the peak electronic temperatures of the two layers, attributed to a field-driven interlayer energy transfer. What holds: the sample characterisation (twist angle, hole doping of both layers, 3 × 10^11 cm^-2 difference), the observation of the in-gap intensity and its slower decay than the conduction-band signal, the layer selectivity, and the layer-resolved T_e difference of about 900 K, which survives a second extraction model. What does not hold as written: the identification of the in-gap feature as the exciton rests on four agreements none of which excludes a hot-carrier tail or other populations, and the interlayer-redistribution mechanism is argued by elimination, with a bare-monolayer reference that lies close to the bottom layer in the main analysis and between the layers, nearer the bottom, in the finite-slit analysis. The paper's own wording ("consistent with", "points to") is hedged; the title ("Direct view of exciton…") and the "We assign" sentence are not.

**In plain language.** The authors shone a short laser pulse on two stacked, slightly twisted graphene sheets and watched the electrons with a photoemission experiment. They saw an extra signal at an energy where no electrons should sit, and say it comes from a bound electron–hole pair; they also saw that one sheet got much hotter than the other. The measurements look genuine. But the extra signal behaves much as hot electrons would, so it is not yet shown to be a bound pair, and the reason one sheet is hotter is not yet established.

## 2. What the paper establishes

- A-01, A-02, A-04, A-06 (Supported): twist of 9 ± 1°, both layers hole doped with Dirac points 63 and 93 meV above E_F, density difference ≈ 3 × 10^11 cm^-2 (recomputed 3.4 × 10^11), valence-band splitting of about 0.4 eV at m.
- B-01, B-02 (Supported): after the pump, intensity appears at two energies near m, and the lower one (X_A, centred near 0.26 eV) decays more slowly than the higher one (C).
- D-01 (Supported): at 9° the cones separate by 0.267 Å^-1, giving real layer selectivity at the Dirac points.
- D-03, D-04, D-05 (Supported): the bottom layer reaches ≈ 2500 K and the top ≈ 1640 K (finite-slit analysis ≈ 2850 and ≈ 1950 K): a difference of about 900 K in both analyses, well above the fit errors; the fractional decay of the excess T_e is the same; equal excitation is the right baseline. The bare-QFMLG trace sits close to the bottom layer's (≈ 2400 against 2500 K in the main analysis; ≈ 2500 against 2850 K in the finite-slit analysis), which is itself informative (see I-3).
- D-07, E-03, E-05 (Supported): the field estimate (0.088 V/nm) and the fluence (0.754 mJ/cm²) are recomputed correctly, and the 3TM curves follow the data.
- Methods done well: the T_e extraction follows a published method, discloses its own misfit at peak excitation and repeats the analysis with a second model; the Appendix gives the fluence calculation and the 3TM equations in enough detail to recompute them.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The in-gap feature is called the ghost-Fano exciton on non-discriminating agreement (C-01, C-02, C-03, E-01, B-06)

The assignment (C-02, headline) and the conclusion (C-03) rest on four agreements: energy, k localisation, size, lifetime. None is compared with a number predicted for 9° hole-doped tBLG, and no test that could separate an exciton from other pump-induced populations is shown: no fluence, pump-energy or polarisation dependence, no k-map, no second island or twist angle (P-5, P-7, P-11). For k localisation (B-06), Fig. 2e's MDC is single-peaked near m (centre −0.08 to −0.1 Å^-1, k_x calibration not given), but its 0.4 Å^-1 width exceeds the 0.267 Å^-1 K_b–K_t separation along the same line; the comparison with Fig. 3 uses a different cut and delay, and cone-state intensity 0.13 Å^-1 away, if the stated 0.05–0.06 Å^-1 are Lorentzian half widths, is 12–17% of peak (about 5% if full widths). The paper's wording of the abstract is hedged, and in that narrow reading it is true; the title's "direct view" and the sentence "We assign" go further than the evidence (E-01). Evidence: Fig. 2a, 2e, 3; p. 3; C-001, C-002. Resolution: fluence and pump-energy series, a k–E map across K_b–m–K_t at 0.25 eV, and a calculation at 9° and the measured doping.

#### I-2: The decay time does not discriminate (C-04)

The 300 fs decay (C-04) is attributed to the ghost-Fano suppression of continuum coupling, but the paper's own T_e(t) gives a thermal-tail decay of the same scale: occupancy of a 0.25 eV window relative to its peak is ≈ 0.45, 0.26, 0.07 at 0.3, 0.5, 1 ps for the bottom-layer T_e (≈ 0.27, 0.11, 0.04 for the top-layer T_e), against X_A readings of 0.45, 0.3, 0.15 (my estimate, assuming constant spectral weight, which the TB model denies at m; ±10% in T_e changes the values by about ±0.05). The paper says its comparison time, a dephasing time, "is not directly equivalent" to the population decay, but the conclusion still lists the lifetime among the matches. The energy offset (B-05) is treated in section 4: the paper calls it "approximate". Resolution: the predicted tail shown with X_A, and a measured conduction-band position at the same k.

#### I-3: The interlayer-redistribution mechanism is argued by elimination and quantitatively unsupported (D-06, D-08)

The paper establishes a layer-dependent effective excitation strength (β differs by a factor 2) and says redistribution "would be indistinguishable" from it. The bare-QFMLG reference (Fig. 13, ≈ 2400 K; Fig. 11, ≈ 2500 K) is close to the bottom layer (≈ 2500; 2850 K), so the anomaly is a deficit in the top layer. With electronic energy ∝ T_e³ (undoped-graphene scaling, an order-of-magnitude assumption), the top layer holds ≈ 0.32 of the QFMLG energy and the bottom ≈ 1.13 of it: about 20% of the top layer's deficit shows up in the bottom layer in the main analysis (≈ 90% in the finite-slit analysis). A 30 meV bias against kT_e of 0.13–0.22 eV gives a forward/backward ratio of only 1.15–1.26 under detailed balance, and net-charge transfer of the needed size (≈ 1–6 × 10^12 cm^-2 at 0.5 eV per electron, my assumption) would build a potential of ≈ 0.07–0.4 V, 2.5–13 times the built-in one (D-08); a static bias moves electrons and holes in the same net-charge direction; the paper offers no calculation, and its examples [33, 34] are a type-II junction and a WSe2/graphene stack (abstracts only). Resolution: an equal-doping or field-reversed control, a fluence series, per-layer carrier counting at the Dirac cones, and discussing the QFMLG peak.

## 4. Minor and cosmetic points

- B-05: the 0.4 ± 0.1 eV separation is measured against a modelled conduction-band minimum, and the ±0.1 eV has no stated origin; the paper itself calls it "only an approximate estimate" and "of the same order of magnitude" as the prediction (severity lowered from Major in Phase 7).
- A-03: the 30 meV offset is 30 ± 11 meV by error propagation; the abstract gives no uncertainty.
- A-05: the explanation of the doping difference is offered without data.
- A-07: k_F = 0.013/0.02 Å^-1 in the model is ≈ 1.4 times that implied by the Dirac energies (0.0096/0.0141 Å^-1 at v_F = 10^6 m/s); the implied density difference would be 7 × 10^11 cm^-2.
- B-03, B-04: C sits between the two TB conduction-band minima (0.64 and 1.03 eV), not at the minimum; X_A lies below both and outside the 0.39 eV hybridization gap, so "within the hybridization-induced band gap" is imprecise.
- B-07: 0.7 nm is right arithmetically from 0.4 Å^-1 (4 ln 2/0.4 Å^-1 = 0.69 nm) but rests on one MDC with no uncertainty.
- B-08, B-09: τ_X has no uncertainty or stated offset; the plateau is not shown to exceed the 80 fs resolution.
- C-05, C-07: the 3.5-fold difference from the 1.05 ps of [17] is reconciled by assertion; [12] gives no nm size in its text.
- D-02: absolute peak T_e depend on the extraction model by 15–20%, larger than the quoted fit errors.
- D-09, D-10, E-04: no 3TM parameter uncertainties; no fit with an interlayer term; β's unit as printed (J m^-2 K^-1) with F_P = 7.5 J/m² gives F_P/β ≈ 1.7 × 10^7 K, so the unit or F_P's definition is probably off by 10^4.
- E-02: "potentially control" is speculative.
- Cosmetic: θ denotes both the twist and the incidence angle in the Appendix; Figs. 9 and 10 do not say which layer they show; Fig. 11 and Fig. 4 use different axis units (fs, ps).
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

[12] (C-001) supports a strongly bound, dark, ghost-Fano exciton in tBLG, with ≈ 0.5 eV binding relative to the vHs transition, at other twist angles and without doping; its text gives no nm size. [17] (C-002) supports the optical dark-state signatures and the ≈ 1 ps (1.05 ps) relaxation time, and gives 0.5–0.7 eV for 7.5°–16.5°. [31] (C-003) supports the extraction method (the paper's momentum-integrated Fermi-edge fit is closest to the MDC-integration approach that [31] recommends, rather than to a single EDC at k_F). [32] (C-007), [33] (C-008) and [29] (C-009) were read at abstract level (arXiv versions) and support what is attributed to them: 2.3% absorption per layer, ultrafast charge transfer in a type-II MoS2/WS2 junction, screening on a few-femtosecond scale. [34] (C-012) and [27] (C-013) were read at abstract level. [30], [16], [6], [28] and [5] are unverified as to content (record level, or an abstract that does not contain the cited statement); no finding rests on them.

## 7. Methods

See `05_methods.md`. Sound: the twist angle, the layer-ordering of T_e, the fluence calculation. Gaps: the Fig. 2 analysis (boxes, uncertainties, axes, no fluence series), the exciton-versus-tail test, the 3TM parameter uncertainties, a single island, and a reference region that is not used in the argument.

## 8. What would settle the open questions

1. Fluence and pump-photon-energy dependence of X_A, with raw spectra and the line-shape fit with uncertainty (smallest set for I-1 and I-2).
2. A k–E map at E − E_F ≈ 0.25 eV across K_b, m and K_t at one delay, with the analyser acceptance stated.
3. The thermal-tail prediction from the measured T_e(t) shown with the X_A trace.
4. A calculation (GW-BSE or effective model) at 9° and the measured doping.
5. A second island and a second twist angle.
6. An equal-doping or field-reversed bilayer; fluence series of the T_e asymmetry; per-layer carrier counts (smallest set for I-3).
7. The 3TM parameter uncertainties, corrected units for β, consistent k_F.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: two features visible after excitation | established |
| C-01: binding energy and k location consistent with the ghost-Fano exciton | established in part |
| C-02: assignment to the ghost-Fano exciton | established in part |
| C-03: signature consistent with the exciton, including energy, lifetime, k location, extent | established in part |
| D-01: direct layer selectivity | established |
| D-03: peak T_e ≈ 2500 K versus ≈ 1640 K | established |
| D-04: very similar cooling | established |
| D-06: asymmetry points to ultrafast interlayer redistribution | established in part |
| E-01: "Direct view of exciton and carrier dynamics" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we determine a twist angle of θ = 9 ± 1◦ | 1 | Supported | none | Medium |
| A-02 | They are located 63±9 and 93±7 meV above EF for the top and bottom... | 1 | Supported | none | Medium |
| A-03 | Both graphene layers are hole doped, with a Dirac-point offset of 3... | 1 | Partially Supported | Minor | High |
| A-04 | This is consistent with previous results [6] and indicates a carrie... | 1 | Supported | none | High |
| A-05 | This difference is attributed to the bottom-layer doping being fixe... | 1 | Unsupported | Minor | Medium |
| A-06 | a fit to the energy-distribution curve at the midpoint between the... | 1 | Supported | none | Medium |
| A-07 | The present fits used kF = 0.02 Å−1 and l ≈ 1/(0.06 Å−1 ) = 16.7 Å... | 1 | Contradicted | Minor | Medium |
| B-01 | Two distinct features are visible, most clearly at early delays aro... | 2 | Supported | none | Medium |
| B-02 | The two signals exhibit markedly different dynamics: XA shows a bro... | 1 | Supported | none | Medium |
| B-03 | Comparison with the tight-binding band structure overlaid in Fig. 2... | 1 | Partially Supported | Minor | Medium |
| B-04 | reveals a spectral feature within the hybridization-induced band gap | 2 | Partially Supported | Minor | High |
| B-05 | the XA structure lies inside the hybridization-induced gap, approxi... | 2 | Partially Supported | Minor | Medium |
| B-06 | Second, the XA feature is confined to the vicinity of the m point. | 2 | Partially Supported | Major | Medium |
| B-07 | this corresponds to a real-space exciton extent (FWHM) of ≈ 4 ln(2)... | 2 | Partially Supported | Minor | Medium |
| B-08 | with a time constant of τX = 300 fs obtained from the fit in Fig. 2... | 1 | Partially Supported | Minor | Medium |
| B-09 | Finally, the XA signal exhibits a plateau around its maximum, consi... | 1 | Unsupported | Minor | Medium |
| C-01 | its binding energy and k-space location are consistent with the pro... | 3 | Partially Supported | Major | Medium |
| C-02 | We assign this feature to the strongly bound ghost-Fano exciton ari... | 3 | Partially Supported | Major | Medium |
| C-03 | spatially resolved TR-ARPES reveals a spectroscopic signature consi... | 3 | Partially Supported | Major | Medium |
| C-04 | the large difference in timescale is consistent with the ghost-Fano... | 3 | Unsupported | Major | Medium |
| C-05 | this decay time is shorter than the ∼ 1 ps excitonic relaxation tim... | 2 | Partially Supported | Minor | Medium |
| C-06 | Signatures consistent with the dark exciton have been reported in o... | 1 | Supported | none | Medium |
| C-07 | the ghost-Fano exciton can remain strongly bound with a nm-scale sp... | 1 | Partially Supported | Minor | Medium |
| D-01 | the twist separates the largely layer-polarized Dirac cones in mome... | 1 | Supported | none | Medium |
| D-02 | Both approaches give consistent qualitative results (see Appendix) | 1 | Partially Supported | Minor | Medium |
| D-03 | the bottom layer reaches a substantially higher peak temperature th... | 2 | Supported | none | Medium |
| D-04 | The two layers show very similar post-excitation cooling dynamics. | 1 | Supported | none | Medium |
| D-05 | Comparable excitation of the two layers would be expected, or possi... | 1 | Supported | none | Medium |
| D-06 | The asymmetry therefore points to an ultrafast redistribution of th... | 3 | Partially Supported | Major | Medium |
| D-07 | produce a built-in interlayer electric field of order 0.1 V/nm | 1 | Supported | none | Medium |
| D-08 | this field can bias interlayer transfer and thereby redistribute en... | 3 | Unsupported | Major | Medium |
| D-09 | Nearly identical cooling parameters but different excitation streng... | 2 | Partially Supported | Minor | Medium |
| D-10 | A substantial interlayer energy transfer persisting after excitatio... | 2 | Partially Supported | Minor | Medium |
| E-01 | Direct view of exciton and carrier dynamics in twisted bilayer grap... | 2 | Partially Supported | Major | Medium |
| E-02 | illustrating how twist and electrostatic asymmetry can expose and p... | 2 | Unsupported | Minor | Medium |
| E-03 | The pump fluence was set to 0.75 mJ/cm2 | 1 | Supported | none | High |
| E-04 | β = 4.4 × 10−7 (2.2 × 10−7 ) J m−2 K−1 | 1 | Partially Supported | Minor | Medium |
| E-05 | They reproduce the measured dynamics reasonably well. | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liang et al., Phys. Rev. B 90, 115418 (2014) (arXiv preprint read) | full_text | confirmed |
| C-002 | Patel et al., Nat. Commun. 10, 1445 (2019) | full_text | confirmed |
| C-003 | Ulstrup et al., Rev. Sci. Instrum. 85, 013907 (2014) (arXiv read) | full_text | confirmed |
| C-004 | Dong et al., Nat. Sci. 1, e10010 (2021) (arXiv read) | full_text | confirmed |
| C-005 | Johannsen et al., Phys. Rev. Lett. 111, 027403 (2013) | metadata | unverified |
| C-006 | Patel et al., Nano Lett. 15, 5932 (2015) | metadata | unverified |
| C-007 | Nair et al., Science 320, 1308 (2008) (arXiv preprint abstract) | abstract | confirmed |
| C-008 | Hong et al., Nat. Nanotechnol. 9, 682 (2014) (arXiv abstract) | abstract | confirmed |
| C-009 | Cui et al., Nat. Phys. 10, 505 (2014) (arXiv abstract) | abstract | confirmed |
| C-010 | Ohta et al., Phys. Rev. Lett. 109, 186807 (2012) | metadata | unverified |
| C-011 | Man et al., Sci. Adv. 7, eabg0192 (2021) | metadata | unverified |
| C-012 | Dong et al., Nat. Commun. 14, 5057 (2023) (arXiv abstract) | abstract | confirmed |
| C-013 | Rustagi and Kemper, Phys. Rev. B 97, 235310 (2018) (arXiv abstract) | abstract | confirmed |
| C-014 | Brihuega et al., Phys. Rev. Lett. 109, 196802 (2012) (arXiv abstract) | abstract | unverified |

## Appendix C: Limits of this review

- The review rests on the arXiv PDF only; figure values were read off plots at 300–600 dpi and carry the reading uncertainties stated in `00_extraction.md`. The Dirac-point fits, the EDC fit at m and the raw spectra at the m point are not in the paper, so A-02 and B-01 could not be re-fitted.
- References [30], [16], [6], [28] and [5] were not read for the statements attached to them (record level, or an abstract that does not contain them); [32], [33], [29], [34] and [27] were read at abstract level only; [24]–[26] were not checked at all. [12], [31], [32], [33], [29], [34] and [27] were read as arXiv versions, not the published ones.
- The thermal-tail comparison (C-02, C-04) and the energy bookkeeping (D-06) are my estimates from values read off Fig. 4 and Fig. 11, under stated assumptions (constant spectral weight; T_e³ scaling); they are not tests the paper makes, and they do not show the feature is not an exciton.
- Single island and single dataset; nothing in this review can speak to reproducibility.
- No supplementary material or data were available beyond the PDF.
