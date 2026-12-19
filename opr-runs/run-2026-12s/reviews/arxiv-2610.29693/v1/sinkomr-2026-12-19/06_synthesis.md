# Review of "Zero-group-velocity modes in textured steel plates: experiments and elastic modeling"

| | |
|---|---|
| Paper | arXiv:2610.29693, version v1 (21 Oct 2026) |
| Notices on the paper | none found on the arXiv landing page (checked 2026-12-18) |
| Review | standard; 2026-12-18 to 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: of the twelve outside sources used, one (Kiefer et al. 2023) was confirmed at full text (the arXiv version), three (Dever 1972, Sugiyama et al. 2021, Clorennec et al. 2007) at abstract level, and eight are unverified (record confirmed, content not opened); no verdict of Contradicted or Critical rests on an outside source.

## 1. Summary

The paper measures the angular dependence of the lowest zero-group-velocity (ZGV) resonance of 1 mm plates of 70 %-cold-rolled Ti-stabilised IF steel in the full-hard (FH) and recrystallized (RX) state by laser ultrasonics, and compares it with predictions from X-ray texture, Voigt–Reuss–Hill averages and finite-element (FE) homogenization with uniform strain and stress boundary conditions. The measurements are repeatable (about 0.1 % for RX and for three of four FH discs, the fourth FH disc 0.2–0.3 % lower), the model reproduces RX and recovery-annealed FH to 0.3–0.5 % in f·h and in the 0.5 % angular modulation, and the FE bounds are indeed about 0.7 % wide against 5 % for Voigt–Reuss. As-received FH lies 0.5–0.9 % below the model and moves up by 0.7–0.9 % (and c_L by about 1 %) after annealing at 400–500 °C, while one RX disc does not change. What does not hold as strongly as written is the attribution to dislocations and the "theoretical estimations" said to support it: the shift is not tied to a measurement of dislocations, stress or post-anneal texture, and the Granato–Lücke estimate uses one free segment length, assumed densities and a shear-velocity change that does not follow from the stated ZGV shift in my isotropic-plate check. The identifiability result (three independent combinations) is a model calculation with a threshold not tied to the measured precision.

**In plain language.** The authors listen to how a thin steel plate "rings" at one special frequency that depends on how stiff the steel is in different directions. The ringing frequencies match what the steel's crystal texture predicts, which is a solid and repeatable result. When the steel is rolled but not yet softened, it rings about 0.8 % lower than predicted, and gentle heating brings it back to the prediction; the authors suggest that tangled defects called dislocations explain this. That may well be right, but they did not measure the defects, and their supporting arithmetic does not stand up as an independent confirmation.

## 2. What the paper establishes

- A directional ZGV measurement with a long line source is demonstrated and validated on silicon (A-03), and gives repeatable curves: RX to about 0.1 % (A-05), FH to about 0.1 % for three of four discs, the fourth 0.2–0.3 % lower (A-06) (F-04).
- For RX and for recovery-annealed FH, measured f·h(α) lies inside the FE bounds and within 0.3 % (RX against Hill) to 0.15 % (FH against Hill) of the Hill prediction, with the correct angular modulation (C-01, C-03, C-04, C-06); c_L agrees to 0.35 % (C-05).
- The FE KUBC/SUBC bands are 0.6–0.75 % wide and the Voigt–Reuss band 4.7–5.1 % wide (B-04), computed on a 2000-grain RVE with a mesh extrapolation of modest size (0.2–0.3 %, Fig. 8).
- FH curves shift up by 0.7–0.9 % in f·h after any of three recovery treatments, with unchanged shape, on two samples (A-07, A-08), and c_L moves in the same direction (Fig. 11); an RX disc treated the same way changes by 0.1–0.25 %, with the opposite sign and only at some angles (A-09). As-received FH lies below the model, annealed FH on it (D-01).
- Methods done well: a control on a known crystal that also shows the failure mode being excluded (Fig. 4a,b); independently prepared samples for repeatability; an RX control that excludes generic annealing artefacts; an explicit statement that mesh extrapolation is not a proof and that the elongated-grain effect may be numerical (B-05, B-07); a second observable (c_L) that shifts with the first.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Dislocations are proposed as the cause of the FH shift without a measurement that distinguishes them from other causes (D-02)

The shift on annealing is real and reproducible (A-07), and the RX control excludes artefacts of the heat treatment (A-09). The attribution to dislocations rests on a literature argument (10¹⁵ to 10¹² m⁻² on recrystallization; about 30 % removed by recovery; sources [40]–[42] could not be opened) and on the RX control. Neither dislocation density, hardness, X-ray line broadening, residual stress nor the texture of the annealed discs was measured (Sec. 4.3, pp. 9–10). Residual-stress relaxation, change of dislocation pinning at 400 °C (less likely by free interstitials in a Ti-stabilised interstitial-free steel, Abstract and Table 1, but not excluded by any measurement) and other FH-specific processes would also raise the velocities, and nothing in the paper separates them (the identical result of three different treatments, A-08, is also what a fast single process would show). The abstract's verb "indicates" and the text's "hypothesis" are fair; what is established is "consistent with, and possibly due to". Would resolve: hardness, XRD profile and residual stress on the same discs before and after the first 400 °C step, plus one intermediate dose.

#### I-2: The "theoretical estimations" do not independently test the dislocation interpretation (D-03, D-04, D-08)

Sec. 4.3 evaluates Granato–Lücke-type Eqs. (2), (3) with an assumed movable density Λ_ar = 3×10¹⁴ m⁻², an assumed Λ_rec ≈ 0 (set because the recovered state agrees with the model, D-07) and a free segment length L, and reports L_T = 34.8 nm and L_L = 39.4 nm as "These independently obtained values are in good agreement". I recomputed the arithmetic and it is right (1.875 % and 0.926 %). But Δc_T is not measured; it is derived from the ZGV frequency and c_L with an isotropic-plate relation. In my isotropic Lamb-wave calculation (Topic 7 of the methods review) f_ZGV depends on c_L and c_T with exponents 0.73 and 0.27 (they sum to 1, as scaling requires), and the paper's (Δc_L, Δc_T) = (55.6, 60.6) m/s predicts Δf/f = −1.19 %, while the shift read from Fig. 5a is −0.7 to −0.9 % (mean −0.83 % for sample 4, −0.87 % for samples 3 and 4, −0.91 % if the four as-received curves are averaged), which would need Δc_T ≈ 3–28 m/s. If so, L_T would be about 7–24 nm (19 nm at the mean reading), not 35 nm, and the shear change relative to the longitudinal change would be 0.1–0.9 (0.6–0.9 at the central readings) instead of the 2.6 that Eqs. (2)–(3) give. For any non-negative exponents that sum to 1, the paper's pair can only give a shift between 0.92 % (all weight on c_L) and 1.87 % (all weight on c_T) in magnitude; the measured shift (0.83–0.91 %) is at or just below the lower limit, within the reading uncertainty. The calculation uses my implementation of the isotropic-plate approximation the paper names and a reading of a plot (±0.1 %), so the conclusion is flagged as "not reproduced from the stated numbers" and not as an error of the paper. Independently of this, one free length fitted to one shift, with Λ spanning 10¹³–10¹⁵ m⁻² giving L from 216 to 22 nm, can show plausibility but not discriminate among causes. What stands: with Λ ≈ 3×10¹⁴ m⁻² a segment length of about 40 nm reproduces the c_L change. Would resolve: show the inversion with uncertainties; measure c_T or c_SAW before and after annealing; measure Λ.

#### I-3: "At least three independently observable combinations" is a model result at an undefined practical threshold (E-01)

Table 2 shows rank 3 at a singular-value cut-off of 2×10⁻² (applied to the normalised sensitivity matrix of App. B; the paper does not say whether relative to the largest singular value), with 9 entries, thickness and density known, around the Hill tensor; this is what a smooth, π-periodic orthorhombic f_ZGV(α) should give (mean, cos 2α, cos 4α). The cut-off is said to reflect "limited precision of experimental measurements" but is not tied to the measured repeatability (0.1 % RX, 0.1–0.3 % FH) or to a parameter prior. The normalised rows sum to 0.5 (f ∝ √C), so for 19 angles the largest singular value is at least 0.73 and, with the stated condition numbers (35.7 and 30.0), the third singular value is at least 0.020, i.e. at or near the cut-off; the third combination is then resolved to about 2–5 % (1σ) at 0.1 % noise and 5–15 % at 0.3 %. No measured curve is inverted. Would resolve: relate the cut-off to noise and invert one measured curve with confidence intervals.

## 4. Minor and cosmetic points

- A-04: time-window independence in steel is stated, not shown (Sec. 2.3).
- B-01: Fig. 3 on a shared 0–16 mrd scale does not show the FH fibre composition; the statement that texture is dominated by the γ-fibre cannot be read for FH.
- B-02: the XRD-based ODFs were chosen because they agreed better with the data; the EBSD-based predictions are not shown.
- B-03: single-crystal constants of pure iron, solutes neglected, no model uncertainty propagated; f ∝ √C turns 1 % in C into 0.5 % in f, the size of the effects discussed.
- B-05: the mesh extrapolation (0.2–0.3 %) is validated in part by agreement with experiment; the paper says it is not a proof.
- C-02: "For both investigated material states, the experimental results lie within the corresponding FE bounds" is true only for recovered FH; as-received FH lies 0.5–0.65 % below the lower bound. Figs. 7 and 11 do not say which FH state is plotted; Fig. 10 does.
- D-06: the 30 % removal and unchanged-texture statements rest on sources on other materials; unverified.
- D-07: Λ_rec ≈ 0 is assumed from the agreement it is then used to explain.
- F-01: f_ZGV/c_L is not thickness-independent as written (f scales as 1/h; the paper's own f·h axes show it).
- F-02: monitoring is an outlook; the 0.8 % recovery contribution is a confound for FH–RX monitoring and is not discussed.
- F-03: "rich information" is three practical combinations (E-01).
- Cosmetic: "KG samples" (p. 8) is undefined; "shon", "anistropic", "valueable" (Fig. 1 caption, Acknowledgments); "Millitzer" (Acknowledgments) against "Militzer" (ref. [17]); reference [23] carries "May 2024 2025"; "[7, 8]" after the full stop (p. 2); Table 1 lists 99.93 wt % (0.07 wt % unlisted); the text says "section 4.3)" (p. 5); the sentence on dislocation density (p. 9) repeats "are reduced by recrystallization ... are reduced"; the reference [39] (hydrogen and recrystallization textures in pure iron) is cited for grain-shape sensitivity, which the title does not suggest (C-011, unverified).
- c_L as received read from Fig. 11 is about 5953 m/s, giving Δc_L ≈ 65 m/s with c_L,rec = 6017.9, while the text says Δc_L = 55.6 m/s (reading uncertainty ±3 m/s); a difference of 8–9 m/s that the paper may explain by averaging over samples.

## 5. Concerns raised at intake

None (standard review). The intake question was not asked because the run was automated.

## 6. References

Records of 37 of 42 references with DOIs match; two flagged by the lookup were artefacts of my transcription ([17] first name, [48] diacritic), and three Zenodo DOIs (GEWTool, DOLFINx, the data archive) are not in Crossref (DataCite not reachable). Six references were deep-dived. [13] Dever: abstract confirms measurement of the three elastic constants of α-iron, 25–900 °C (Supports; values not read). [29] Kiefer et al.: the arXiv version (2307.14259v2) was read in full and supports what the paper uses it for (Supports: the angular ZGV curve of a silicon wafer, and the dependence of the ZGV and transverse-group-velocity contributions on line length and time). [40] Sugiyama et al.: abstract read; it reports a decrease of dislocation density on annealing pure iron, with no recovery fraction (Supports in part). [43] Maurel et al., [41] Smith et al. and [42] Williamson and Smallman: records match; content could not be opened (Could not access). [22] Clorennec et al.: abstract read (S1 minimum frequency–thickness product; the ratio of two resonance frequencies is thickness-independent). The 30 % recovery fraction and the texture statement of D-06 therefore stay unverified. Reference [39] is cited for a topic its title does not suggest (cosmetic and unverified, C-011).

## 7. Methods

Sound: a silicon control, repeatability across independent samples, an RX annealing control, explicit FE equations and boundary conditions, shown mesh dependence, stated limits of the extrapolation and of the elongated-grain model, and a second observable. Gaps: thickness and model-input uncertainty are not propagated into the 0.3–0.8 % comparisons; ODF and peak-extraction details are missing; the ODF source was chosen by agreement; the annealed discs were not characterised; the Granato–Lücke step contains assumed and fitted inputs; the identifiability threshold is not tied to the measurement precision; the Zenodo archive could not be opened. Details and the 31-item checklist close-out are in `05_methods.md`.

## 8. What would settle the open questions

1. Hardness, XRD line-profile dislocation density and residual stress on the same FH discs before and after the 400 °C anneal, with one intermediate dose (settles I-1; smallest set for the main open issue).
2. The ZGV-to-velocity inversion with uncertainties, or a direct before/after measurement of c_T or c_SAW (settles I-2).
3. Input uncertainty bands (single-crystal constants, solutes, thickness, density) on Figs. 7, 9, 10, and the EBSD-based predictions beside the XRD-based ones.
4. XRD on an annealed FH disc, and EBSD and XRD on the measured discs themselves.
5. A time-window overlay for steel and a stated frequency uncertainty.
6. A cut-off tied to noise and an inversion of one measured curve for the three combinations (I-3).
7. One finer mesh and one larger RVE to check the 0.7 % bounds.

No Critical finding was made, so no smallest set for Critical findings applies.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: FE bounds about 0.7 % against 5 % for Voigt–Reuss | established |
| C-01: Hill and FE reproduce the measured angular dependence for both states | established (for RX and recovered FH) |
| D-01: FH agrees with the model only after recovery | established |
| D-02: dislocations in FH contribute to its elastic response | established in part |
| D-03: interpretation further supported by theoretical estimations | established in part |
| E-01: at least three independently observable combinations | established in part |
| F-04: ZGV measurements are a repeatable and sensitive means | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The investigated specimens were cold-rolled steel sheets with a rol... | 1 | Supported | none | High |
| A-02 | Chemically identical samples (material composition see Table 1) wer... | 1 | Supported | none | Medium |
| A-03 | To validate the measurement procedure, control experiments were per... | 1 | Supported | none | Medium |
| A-04 | no indication of insufficient line length was observed, as evidence... | 1 | Partially Supported | Minor | Medium |
| A-05 | For the RX condition, shown in Fig. 5(b), excellent repeatability w... | 1 | Supported | none | High |
| A-06 | The FH condition (Fig. 5(a)) exhibited one sample (sample 2) with a... | 1 | Supported | none | Medium |
| A-07 | Compared to the untreated FH state, the curves are shifted to highe... | 2 | Supported | none | High |
| A-08 | All recovery treatments resulted in nearly identical ZGV curves des... | 2 | Supported | none | Medium |
| A-09 | As a control experiment, one RX sample was subjected to the same re... | 2 | Supported | none | Medium |
| B-01 | A clear evolution of the grain morphology and crystallographic text... | 1 | Partially Supported | Minor | Medium |
| B-02 | The XRD-derived ODFs yielded better agreement with the experimental... | 2 | Unsupported | Minor | Medium |
| B-03 | The total alloying content of the investigated material was below a... | 2 | Partially Supported | Minor | Medium |
| B-04 | For the ZGV frequency, the separation between the two FE bounds is... | 1 | Supported | none | High |
| B-05 | While the extrapolated values do not constitute a rigorous proof of... | 1 | Partially Supported | Minor | Medium |
| B-06 | we restrict this report on static models, as good agreement with ex... | 1 | Supported | none | Medium |
| B-07 | A small influence of grain elongation on the effective elastic resp... | 1 | Supported | none | Medium |
| B-08 | The angular variation observed experimentally is in fact somewhat c... | 1 | Supported | none | Medium |
| C-01 | Classical Voigt–Reuss–Hill estimates and microstructure-resolved fi... | 2 | Supported | none | Medium |
| C-02 | For both investigated material states, the experimental results lie... | 2 | Partially Supported | Minor | High |
| C-03 | the measured response is about 0.3% above the Hill prediction | 1 | Supported | none | High |
| C-04 | the Hill average also provides a good approximation for the strongl... | 1 | Supported | none | Medium |
| C-05 | This agreement is observed for both the ZGV frequencies and the lon... | 2 | Supported | none | Medium |
| C-06 | The experimental results obtained after recovery annealing below th... | 1 | Supported | none | High |
| D-01 | For the full-hard state, agreement with the texture-based model is... | 2 | Supported | none | Medium |
| D-02 | This indicates that dislocations present in the full-hard material... | 2 | Partially Supported | Major | Medium |
| D-03 | an interpretation that is further supported by theoretical estimations | 2 | Partially Supported | Major | Medium |
| D-04 | These independently obtained values are in good agreement, and the... | 2 | Unsupported | Major | Medium |
| D-05 | dislocations introduced by cold-rolling which are reduced by recrys... | 1 | Supported | none | Low |
| D-06 | We estimate the recovery annealing below the RX temperature is know... | 2 | Cannot Evaluate | Minor | Low |
| D-07 | we assume that the density of acoustically movable dislocations is... | 2 | Unsupported | Minor | Medium |
| D-08 | The magnitude of this shift is consistent with the order of magnitu... | 2 | Partially Supported | Major | Medium |
| E-01 | An identifiability analysis shows that the directional ZGV measurem... | 2 | Partially Supported | Major | Medium |
| E-02 | Under the practical identifiability criterion, the effective rank i... | 1 | Supported | none | Medium |
| E-03 | certain texture changes may produce a measurable change in the dire... | 1 | Supported | none | Medium |
| F-01 | the directional ZGV response may be normalized by the through-thick... | 2 | Contradicted | Minor | Medium |
| F-02 | This offers a promising route towards the non-contact determination... | 2 | Partially Supported | Minor | Medium |
| F-03 | directional ZGV measurements provide rich information on the macros... | 2 | Partially Supported | Minor | Medium |
| F-04 | Directional zero-group-velocity measurements were demonstrated as a... | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Maurel et al., Phys. Rev. B 72, 174111 (2005) | metadata | unverified |
| C-002 | Dever, J. Appl. Phys. 43, 3293 (1972) | abstract | confirmed |
| C-003 | Sugiyama et al., Materials 14, 895 (2021) | abstract | confirmed |
| C-004 | Smith et al., ISIJ Int. 44, 1188 (2004) | metadata | unverified |
| C-005 | Williamson and Smallman, Phil. Mag. 1, 34 (1956) | metadata | unverified |
| C-006 | Kiefer, Mezil, Prada, Sci. Adv. 9, eadk6846 (2023) | full_text | confirmed |
| C-007 | Clorennec, Prada, Royer, J. Appl. Phys. 101, 034908 (2007) | abstract | confirmed |
| C-008 | Roy, J. Comput. Phys. 205, 131 (2005) | metadata | unverified |
| C-009 | Huet, J. Mech. Phys. Solids 38, 813 (1990) | metadata | unverified |
| C-010 | Hill, Proc. Phys. Soc. A 65, 349 (1952) | metadata | unverified |
| C-011 | Ren et al., Mater. Sci. Eng. A 947 (2025) | metadata | unverified |
| C-012 | Tarantola, Inverse Problem Theory (SIAM, 2005) | metadata | unverified |

## Appendix C: Limits of this review

- The Zenodo data and code archive (doi:10.5281/zenodo.22894167) could not be opened; the window-independence data, c_L raw data, the derivation of the isotropic velocities and the example FE code were not seen.
- Eight of twelve outside sources were not opened beyond their records (publisher hosts such as mdpi.com and jstage were not reachable from this environment, and no open copies were found); four were read at abstract or full-text level (Appendix B). No Contradicted or Critical verdict depends on an outside source. The Granato–Lücke coefficients were checked only for internal consistency with the paper's numbers.
- Values read off plots carry a reading uncertainty of ±0.002–0.003 MHz mm (≈ 0.1 %) and ±3 m/s; shifts of 0.7–0.9 % are therefore known to about ±0.15 %.
- The isotropic-plate ZGV calculation behind I-2 is the reviewer's own implementation (a symmetric Rayleigh–Lamb branch scan, recomputed independently in Phase 7 with the same result) and reproduces the measured f·h to 0.5 %; it is not the authors' calculation, and the textured plate is anisotropic.
- The identifiability table was not recomputed; only its consistency with the normalisation of App. B was checked (singular-value lower bound).
- No author, institution or earlier review was consulted. Quotes with line-break hyphens (D-04, F-01) and a quote that crosses a page break (C-04) could not be matched mechanically and were checked by hand.
