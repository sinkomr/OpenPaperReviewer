# Review of "Study on Thickness and Temperature Dependence of Thermoelectric Properties in SnS Nanofilms"

| | |
|---|---|
| Paper | arXiv:2609.08734v1 (English translation of Acta Phys. Sin. 75(7), 070709 (2026)) |
| Notices on the paper | none found (arXiv page and the Crossref record of the published version, checked 2026-12-18) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review); the intake question was not asked because the run was automated |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: outside sources were read at abstract level only (the publisher pages were not reachable), and three sources (Appendix B: C-008, C-009, C-010) were reached at record level only. No Critical finding rests on an unverified source.

## 1. Summary

The paper reports Seebeck coefficient, electrical conductivity (ZEM-3) and thermal conductivity (TDTR) of four sputtered SnS films, 82–813 nm thick, from 300 to 600 K, and concludes that "low-dimensionalization" raises ZT, to about 1.0 at 550 K for the 616 nm film, against a literature "bulk" curve, through quantum confinement, energy filtering and phonon boundary scattering. The measured values are internally consistent (PF and ZT recompute from S, σ and κ to within the reading uncertainty), the 616 and 813 nm films do lie 12–54% above the plotted curve in ZT, and S, σ and κ show clear temperature trends. What does not hold is the attribution to low dimensionality: no like-for-like bulk or thick control exists, the comparator is a literature crystal of unstated carrier concentration, not a control made the same way, ZT, S and PF fall as the films get thinner, the paper itself calls the best films bulk-like, and none of the three mechanisms is measured. The paper's own Eq. (4) lets a lower carrier concentration account for the S and σ differences, and a constant interface resistance can account for the κ thickness trend. The most important reason is the missing control: without one, a difference in carrier concentration, microstructure or measurement direction cannot be separated from an effect of film dimension.

**In plain language.** The authors made thin layers of tin sulfide of four thicknesses and measured how well each converts heat into electricity. Their best layers perform better than a published reference sample, which is a fair observation. But the thinnest layers perform no better than the thicker ones, the reference sample is a literature crystal whose carrier concentration is not known, and the paper does not measure any of the physical effects it says caused the improvement. So the data are useful, but the explanation is not shown.

## 2. What the paper establishes

- Four SnS-type films with SEM thicknesses of 82, 199, 616 and 813 nm exist and contain Sn and S (A-02, A-03; A-01 narrowly).
- The Seebeck coefficient is positive at all temperatures (p-type, B-01, B-02), rises with temperature, and is lowest in the 82 nm film (B-04); σ falls with temperature and is lower than the plotted curve (B-09, B-10); κ falls with temperature (C-06).
- The printed numbers agree with the figures, and PF and ZT recompute from S, σ and κ (B-08, B-12, B-13, B-15, D-04 value, D-07, D-08): at 500–600 K the 616 and 813 nm films have ZT of 0.9–1.0 within the plotted values, with the highest point 1.015 for the 616 nm film at 550 K.
- Against the plotted curve, the 616 and 813 nm films have PF about 10–45% higher and ZT 12–54% higher (B-14, D-03 in part), and the 82 and 199 nm films have κ lower by 8–36% with a thickness trend of about 2 combined error bars (C-03 in part).
- Methods done well: the raw TDTR signals and fits are shown for every film and temperature (Fig. 6); κ carries error bars; thickness is measured by SEM and labelled on the images; the text values agree with the plots.

## 3. Main problems

### 3.1 Critical

#### I-1: Dimensionality as the cause is not established; the comparison has no like-for-like control (D-05, B-16; D-01 as a Minor point)

The abstract's central statement is that "low-dimensionalization effectively boosts the thermoelectric performance". The evidence is a comparison with a literature curve from [32] and the thickness series. (i) The comparator is called "undoped bulk SnS"; the plotted PF of ≈31 μW cm⁻¹ K⁻² at 300 K matches the ~30 that the abstract of [32] gives for its SnS crystals before Se alloying (D-01, C-001; abstract-level access), so the label is plausible, but the carrier concentration, crystal form and direction of that sample are not stated and no control was made and measured the same way. (ii) Within the films, S increases with thickness (Fig. 3), PF is lowest in the thinnest film, and at 500 K ZT rises monotonically with thickness (0.62, 0.78, 0.92, 0.93), so thinning does not raise the quantity said to be boosted. (iii) The text describes the 616 and 813 nm films as bulk-like (p. 8, p. 13), yet they show the largest gain. (iv) Under the paper's own Eq. (4), a hole concentration about 0.55 times the comparator's (300 K) with similar mobility accounts for the S and σ differences of the thick films (B-11 calculation). The measured values can be right while the attribution is wrong. What would resolve it: a like-for-like control (bulk or thick film of known carrier concentration made and measured the same way) and Hall data for all films.

#### I-2: Three mechanisms named, none measured; ordinary alternatives fit the data (E-01, E-02, E-03, B-05, B-11)

Quantum confinement, energy filtering and phonon boundary scattering are argued from the literature; no density of states, barrier height, carrier concentration, mobility, grain size or phonon quantity is measured. Quantum confinement is not expected at 82–813 nm: assumed Bohr radii and thermal de Broglie wavelengths are 1.3–26 nm and 3–10 nm (calculation under E-01; ε_r and reduced mass assumed, not from the paper), and S falls, not rises, with thinning. Energy filtering is not separated from a carrier-concentration difference: with Eq. (4) and equal effective mass the mobility of the thick films is within ~10% of the comparator's (sensitive to the effective mass: a 30% larger m* would give mobility ratios of 0.6–0.7). The statements that thin films have higher carrier concentration, lower mobility and better crystallinity at greater thickness (B-05, B-11) are likewise unmeasured. What would resolve it: Hall concentration and mobility for all films, S against concentration, XRD or TEM grain size.

### 3.2 Major

#### I-3: The κ thickness dependence cannot be separated from interface resistance, and the thick films equal the curve (C-03, C-04)

The 82 and 199 nm films have κ below the comparator by 8–36% (Fig. 7), and 82 against 813 nm differs by about two combined error bars at each temperature. A constant series interface resistance of 1.0–1.5×10⁻⁸ m² K W⁻¹ (conductance 67–100 MW m⁻² K⁻¹) with an intrinsic κ of 2.9–3.3 W m⁻¹ K⁻¹ reproduces all four 300 K values within their error bars (C-04 calculation; it fails for some other (κ, R) pairs, so it shows consistency, not a determination). The paper reports no interface conductance or fit sensitivities. The 616 and 813 nm films match the curve within error at 500–600 K, so "significantly lower than the bulk value" holds for the thin films only, as the paper itself says on p. 13 (C-03). The direction of the TDTR measurement (usually through-plane) and of S and σ (in-plane in ZEM-3) is not stated. What would resolve it: fit parameters with sensitivities, free interface conductances for the 82 nm film, stated measurement directions.

#### I-4: ZT is reported without uncertainty and the differences are overstated (D-02, D-03, D-04)

ZT carries no uncertainty. With κ error bars of 6–11% and assumed 3–7% for S and 5–10% for σ (not in the paper), the ZT uncertainty is 10–20%. The film-to-curve ratios are 1.02–1.16 for the 82 nm film and 1.05–1.33 for the 199 nm film, which "All four SnS thin films … markedly superior" does not describe; the 616 and 813 nm films are 12–54% above the curve. The 1.01 at 550 K is the top of a 0.9–1.0 plateau (about 10% above its neighbours; the paper itself gives "approximately 0.9" for high temperature, p. 13); a thickness dependence is resolved only from about 500 K. What would resolve it: a propagated ZT uncertainty and replicate films per thickness.

## 4. Minor and cosmetic points

- D-01: the comparator curves match the unalloyed SnS crystal of [32] (PF ≈ 30–31 μW cm⁻¹ K⁻² at 300 K); its carrier concentration, form and direction are not stated.
- B-05: the thickness trend of S is explained by crystallinity and carrier concentration that are not measured; the paper words it as what "can be explained" (p. 8).
- A-01: no deposition conditions, substrate, XRD, Raman or quantitative composition; EDS (Fig. 2) for one film only.
- A-04, A-05: no calibration or uncertainty for S and σ; TDTR fit inputs and sensitivities not listed.
- A-07, F-01, F-02: unreferenced or unsupported general statements ("inherently constrained", "foundational framework", guidance for devices).
- B-03, B-14: "generally higher" does not hold for the 82 nm film in S above about 500 K, nor for the 199 nm film in PF at 300, 550 and 600 K.
- B-06: the 616/813 nm films are called bulk-like with no measurement, while their S and σ differ from the comparator by about ±50% at 300 K.
- B-07 (Contradicted, Minor): the text says the 199 nm S "shows a decline after 550 K"; Fig. 3 shows a one-point dip at 550 K and a rise to 600 K. E-04: the bipolar explanation of that dip is unsupported, and [8] calls the SnS gap "relatively wide" (1.2 eV) while the abstract calls it narrow.
- C-01: agreement of the fits does not by itself establish the κ values. C-02: κ_e is 5–22% of κ by Wiedemann–Franz, not "minimal". C-05: the mean-free-path numbers rest on [56], which could not be read (Cannot Evaluate). C-07: PF falls as much as κ with thinning (−32% against −28% at 300 K), so the stated premise for "partial decoupling" does not follow from Figs. 5 and 7.
- D-06: the ZT rise with T comes mostly from the explicit factor T in ZT = PF·T/κ (75–90% of the log rise), not only from κ falling faster than PF.
- Cosmetic: the 813 nm film is called "800 nm" on p. 8–9 (B-15). In the reference list, [6] and [7] have a year one off from the records, [45] carries a different article number from the record, and [1] has no matching record.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Opened at abstract level: [32] (supports in part: its abstract gives the PF of the unalloyed SnS crystals as ~30 at 300 K, which matches the plotted curve; it does not give carrier concentration, form or direction; D-01), [9] (SnTe films; abstract does not mention filtering; could not access full text), [52] (supports in part: in-plane κ of columnar-grained films), [8] (supports; describes a relatively wide gap of 1.2 eV). Record only: [56] (could not access; carries the mean-free-path argument, C-05), [59] (could not access; a simulation of Ψ-graphene nanotubes, cited for scattering in the thick films). Records of all 59 references were checked by Crossref lookup: 55 matched at first run, [6] and [7] have a one-year difference, [37] a name-form difference, [45] a different article number, [1] no matching record; [16] carries a correction notice that no claim rests on. No retractions found.

## 7. Methods

Sound: the arithmetic of PF and ZT from S, σ and κ; SEM thicknesses; raw TDTR signals and κ error bars. Gaps: no deposition parameters, structure or Hall data (Topic 1); no uncertainty, substrate, geometry or direction for S and σ (Topic 2); no TDTR sensitivities and interface treatment for 82–199 nm films (Topic 3); ZT assembled from three quantities without a stated direction or uncertainty (Topic 4); no like-for-like control (Topic 5); no replicates (Topic 6). See `05_methods.md`.

## 8. What would settle the open questions

Smallest set for the Critical findings (I-1, I-2): (1) Hall carrier concentration and mobility, with XRD (phase, texture, crystallite size) for all four films; (2) a like-for-like reference: a bulk or thick film of known carrier concentration made and measured the same way, or the carrier concentration of the specific sample behind the [32] curves; (3) S plotted against carrier concentration for the films and the reference.

Further, most decisive first: (4) TDTR fit parameters with sensitivities and a fit with free interface conductances for the thinnest film; (5) the measurement direction of S, σ and κ stated, and the anisotropy measured or bounded; (6) propagated uncertainty on S, σ, κ, PF and ZT, and replicate films per thickness; (7) quantitative composition per film; (8) the cumulative κ against mean free path from [56] for bulk SnS.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-05: "low-dimensionalization effectively boosts the thermoelectric performance of SnS" | not established |
| D-03: "All four SnS thin films … markedly superior to that of bulk SnS" | established in part |
| D-04: ZT 1.01 at 550 K, "approximately 1.5-fold improvement over bulk materials" | established in part |
| D-02: "pronounced dependence on both film thickness and temperature" | established in part |
| E-01: "primarily attributed to the quantum confinement effect, energy filtering effect, and intensified phonon scattering" | not established |
| C-03: κ "significantly lower than the bulk value and decreases markedly with reduced film thickness" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SnS thin films with four different thicknesses (82 nm, 199 nm, 616… | 1 | Partially Supported | Minor | Medium |
| A-02 | The results confirm that the sample thicknesses are 82 nm, 199 nm,… | 1 | Supported | none | High |
| A-03 | Figure 2 presents the EDS image of the 199 nm sample, indicating th… | 1 | Supported | none | Medium |
| A-04 | The system ensures high precision and reliability of data across a… | 1 | Unsupported | Minor | Medium |
| A-05 | TDTR provides accurate characterization of the thermal conductivity… | 1 | Partially Supported | Minor | Medium |
| A-06 | the inherently low thermal conductivity and high Seebeck coefficien… | 1 | Supported | none | Medium |
| A-07 | the thermoelectric performance of its bulk counterpart is inherentl… | 1 | Unsupported | Minor | Medium |
| A-08 | achieving material "low-dimensionality" through structural design h… | 1 | Supported | none | Medium |
| B-01 | the Seebeck coefficients of all samples remain positive throughout… | 1 | Supported | none | High |
| B-02 | This indicates that the prepared SnS films exhibit p-type semicondu… | 1 | Supported | none | High |
| B-03 | Compared with undoped bulk SnS materials[32], the SnS films in this… | 2 | Partially Supported | Minor | Medium |
| B-04 | Figure 3 shows that the Seebeck coefficient of SnS thin films gener… | 1 | Supported | none | Medium |
| B-05 | the improved crystallinity and reduced carrier concentration associ… | 2 | Unsupported | Minor | Medium |
| B-06 | Their carrier transport mechanisms more closely resemble those of b… | 2 | Unsupported | Minor | Medium |
| B-07 | the 199 nm sample even shows a decline after 550 K. | 1 | Contradicted | Minor | High |
| B-08 | Ultimately, the 616 nm thick SnS film sample achieves the maximum S… | 1 | Supported | none | Medium |
| B-09 | Overall, the electrical conductivity of all film samples is lower t… | 1 | Supported | none | Medium |
| B-10 | Specifically, electrical conductivity decreases as temperature rises. | 1 | Supported | none | High |
| B-11 | The confined grain size and high density of lattice defects in the… | 2 | Unsupported | Major | Medium |
| B-12 | Its electrical conductivity drops substantially from 34.2×103 S/m t… | 1 | Supported | none | High |
| B-13 | the 199 nm sample reaches its minimum electrical conductivity of 10… | 1 | Supported | none | High |
| B-14 | the PF values of the 199 nm, 616 nm, and 813 nm SnS films are gener… | 2 | Partially Supported | Minor | Medium |
| B-15 | although the 800 nm film generally shows a declining trend, it main… | 1 | Supported | none | High |
| B-16 | the significant increase in the Seebeck coefficient achieved throug… | 2 | Partially Supported | Major | Medium |
| C-01 | The experimental data exhibit excellent agreement with the theoreti… | 2 | Partially Supported | Minor | Medium |
| C-02 | the electronic contribution to total thermal conductivity is minimal | 1 | Partially Supported | Minor | Medium |
| C-03 | the thermal conductivity of the films is significantly lower than t… | 2 | Partially Supported | Major | Medium |
| C-04 | This phenomenon is mainly attributed to the classical phonon size e… | 2 | Unsupported | Major | Medium |
| C-05 | approximately 70%—80% of the thermal conductivity of SnS is contrib… | 2 | Cannot Evaluate | Minor | Low |
| C-06 | Figure 7 shows that the thermal conductivity of SnS thin films decr… | 1 | Supported | none | High |
| C-07 | This suggests that electrical and thermal transport can be partiall… | 2 | Partially Supported | Minor | Medium |
| C-08 | their thermal conductivity approaches the limit of bulk materials | 1 | Supported | none | Medium |
| D-01 | undoped bulk SnS materials[32] | 2 | Partially Supported | Minor | Medium |
| D-02 | with the thermoelectric figure of merit (ZT) displaying a pronounce… | 2 | Partially Supported | Major | Medium |
| D-03 | All four SnS thin films exhibit thermoelectric performance that is… | 2 | Partially Supported | Major | Medium |
| D-04 | the 616 nm thin film sample achieved a ZT value of 1.01 at 550 K, r… | 2 | Partially Supported | Major | Medium |
| D-05 | Our results confirm that low-dimensionalization effectively boosts… | 2 | Unsupported | Critical | Medium |
| D-06 | the more pronounced decline in thermal conductivity leads to an inc… | 1 | Partially Supported | Minor | High |
| D-07 | The combined effect of these factors causes the ZT value to general… | 1 | Supported | none | High |
| D-08 | In the high-temperature range, the ZT values of the 616 nm and 813… | 1 | Supported | none | Medium |
| E-01 | This enhancement is primarily attributed to the quantum confinement… | 3 | Unsupported | Critical | Medium |
| E-02 | quantum confinement effects reshape the electronic band structure | 3 | Unsupported | Major | Medium |
| E-03 | Numerous grain boundaries and interfaces in the films form potentia… | 2 | Unsupported | Major | Medium |
| E-04 | the bipolar effect[44], which occurs readily in narrow-bandgap mate… | 2 | Unsupported | Minor | Medium |
| F-01 | establishes a foundational framework for the development of high-ef… | 2 | Unsupported | Minor | High |
| F-02 | it offers significant scientific guidance for potential application… | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He et al., Science 365, 1418 (2019), doi:10.1126/science.aax5123 | abstract | corrected |
| C-002 | Zhu et al., Mater. Res. Lett. 12, 140 (2024), doi:10.1080/21663831.2024.2307372 | abstract | confirmed |
| C-003 | Chen and Hao, J. Appl. Phys. 134, 045103 (2023), doi:10.1063/5.0158778 | abstract | confirmed |
| C-004 | Tan et al., J. Mater. Chem. A 2, 17302 (2014), doi:10.1039/c4ta04462b | abstract | confirmed |
| C-005 | Hicks and Dresselhaus, Phys. Rev. B 47, 12727 (1993), doi:10.1103/physrevb.47.12727 | abstract | confirmed |
| C-006 | Cahill, Rev. Sci. Instrum. 75, 5119 (2004), doi:10.1063/1.1819431 | abstract | confirmed |
| C-007 | Borup et al., Energy Environ. Sci. 8, 423 (2015), doi:10.1039/c4ee01320d | abstract | confirmed |
| C-008 | Mohan et al., Nat. Rev. Methods Primers 5, 55 (2025), doi:10.1038/s43586-025-00425-8 | metadata | unverified |
| C-009 | Li and Yang, Physica E 145, 115521 (2023), doi:10.1016/j.physe.2022.115521 | metadata | unverified |
| C-010 | Yuan et al., J. Math. Chem. 62, 1209 (2024), doi:10.1007/s10910-024-01588-7 | metadata | unverified |

## Appendix C: Limits of this review

- Full texts of the outside sources were not read (publisher pages were not reachable); all "confirmed" and "corrected" sources are at abstract level. The match of the plotted comparator to the unalloyed SnS crystal of [32] rests on its abstract (PF ~30 at 300 K); which figure the plotted curves come from, and the sample's carrier concentration, form and direction, are not settled, and that is why D-01 carries Medium confidence.
- [56] and [59] could not be read beyond their records.
- The published Chinese version was not opened. No supplementary material exists or is cited.
- Values were read from raster figures (200 ppi embedded images): S ±3 μV/K, σ ±1×10³ S/m, PF ±0.5 μW cm⁻¹ K⁻², κ ±0.05 W m⁻¹ K⁻¹, ZT ±0.015; the comparator curves were interpolated between points spaced 25–50 K apart (an extra ±0.02 in ZT).
- Calculations that assume values not in the paper (Lorenz number, ε_r and reduced mass for the Bohr radius, equal effective mass in Eq. (4), the instrument uncertainties for ZT) are marked as such where used, with the sensitivity stated.
- The review is an AI-assisted draft for a qualified person to check.
