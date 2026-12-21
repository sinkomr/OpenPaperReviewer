# Review of "Study on Thickness and Temperature Dependence of Thermoelectric Properties in SnS Nanofilms"

| | |
|---|---|
| Paper | arXiv:2609.08734v1 (English translation of Acta Phys. Sin. 75, 070709 (2026)) |
| Notices on the paper | none found on the arXiv record (checked 2026-12-21); the journal version was not checked |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Several outside sources could be read only as abstracts or bibliographic records, because publisher sites were not reachable from the review environment; Appendix B gives the access reached for each.

## 1. Summary

The paper measures Seebeck coefficient, electrical conductivity (ZEM-3) and thermal conductivity (TDTR) of sputtered SnS films 82, 199, 616 and 813 nm thick between 300 and 600 K, computes ZT, and reports ZT up to 1.01 at 550 K. It concludes that low-dimensionalization boosts SnS performance through quantum confinement, energy filtering and phonon scattering. The measurements themselves are internally consistent: PF and ZT recompute correctly from the plotted S, σ and κ, and the trends with temperature are the ordinary ones. The headline interpretation does not hold. Within the paper's own thickness series, the thinnest film has the lowest ZT at most temperatures, and the best films are the two that the paper itself describes as bulk-like (E-01). Quantum confinement cannot act in films about 9–220 times the hole de Broglie wavelength, and the thickness trend runs opposite to it (E-04). Energy filtering is not tested, and the paper's own S and σ are explained by a lower carrier concentration than the doped crystal used as "bulk" (E-05). The single most important reason is that there is no carrier-concentration measurement and no same-route bulk control, so nothing separates a dimensional effect from ordinary differences in doping and measurement direction.

**In plain language.** The authors made thin layers of tin sulfide in four thicknesses and measured how well they turn heat into electricity. Their numbers are consistent with each other, and some layers score better than one published crystal. But the thinnest layer is not the best one, as a "making it thinner helps" story would need. The comparison crystal was chemically doped differently, and the heat and electrical measurements were taken in different directions through a material whose properties depend on direction. So the better scores may come from ordinary differences between samples, not from the layers being thin.

## 2. What the paper establishes

- Four films of 82, 199, 616 and 813 nm were made and their thicknesses measured by SEM (A-01); both Sn and S are present (A-02).
- All films are p-type (B-01). S rises from the 82 nm to the 199 nm film to the two thicker films at every temperature, and the two thickest are indistinguishable (B-05, B-10); the maximum is 406 μV/K at 600 K (B-12).
- σ of every film is below that of the plotted crystal and falls with temperature, the ordinary signature of phonon-limited mobility (C-01, C-03, C-04).
- The quoted PF values and the PF trends follow from PF = S²σ and the plotted data (C-05, C-07); the electronic share of κ is small (D-01).
- The two thinner films have lower cross-plane κ than the two thicker ones (D-03), and κ falls with temperature roughly as 1/T (D-09).
- ZT depends strongly on temperature and thickness (E-02).
- The background claims that SnS is an earth-abundant thermoelectric candidate with low κ and high S, and that low-dimensionalization is a widely pursued strategy, are supported (F-03, F-04).
- Methods done well: the raw TDTR ratio signals and fits are shown for every film and temperature (Fig. 6), κ carries error bars, and every derived quantity in Figs. 5 and 8 is reproducible from the plotted inputs to within the reading uncertainty (Topic 2, D-13).

## 3. Main problems

### 3.1 Critical

#### I-1: The thickness series does not show a low-dimensional enhancement (E-01, D-08, E-07)

The direct test of dimensionality is the paper's own series of films made the same way. In Fig. 8 the 82 nm film has the lowest ZT of the four at 300, 350, 450 and 500 K (0.62 against 0.78–0.93 at 500 K) and is below the 813 nm film at every temperature, and the 616 and 813 nm films have the highest from 500 K up. The 199 nm film leads at 350–450 K, but by 1–7 % over the 813 nm film, within the ±15 % ZT uncertainty estimated in I-4. Thinning lowers PF at least as much as κ (82 vs 813 nm: PF −32 %, κ −28 % at 300 K; −34 % and −29 % at 600 K; Figs. 5, 7), so the stated decoupling of electrical and thermal transport (D-08) is contradicted. The paper itself says the two thickest films have bulk-like carrier transport (p. 8) and κ close to bulk (p. 13), yet they carry the largest gain over the crystal. The only evidence for the headline is therefore the comparison with one external crystal, which confounds dimension with doping, microstructure and measurement direction (I-3, I-4). Resolving it needs a thick film or bulk sample made by the same route and measured in the same way and direction.

#### I-2: Quantum confinement is excluded by length scale and by the data (E-04, B-04)

The thermal de Broglie wavelength of holes in SnS at 300 K is 3.7–9.4 nm (from the directional hole masses in C-003), so the films are about 9–220 times larger than the confinement scale. The theory the paper cites requires the confinement length to be below this wavelength, and says bulk may do better above it [C-004]. The paper's data go the same way: S, PF and ZT are lowest in the thinnest film (Figs. 3, 5, 8). No band-structure evidence is offered. Evidence of confinement (a thickness-dependent optical gap, or S above the Pisarenko line growing as thickness falls) would be needed to keep this attribution.

#### I-3: Energy filtering and low mobility are untested; a lower carrier concentration explains the data (E-05, B-03, B-02, B-07, C-02, C-09)

No carrier concentration, mobility, barrier height or grain size is measured. The bulk reference is described by its source as hole-doped SnS crystals, and the plotted PF matches that doped crystal, not undoped SnS [C-001]. With a single parabolic band and equal effective mass and scattering, the films' higher S and lower σ at 300 K imply a 2–3.5× lower hole concentration (≈ 3.5× for 616 nm, ≈ 1.9× for 82 nm) and a mobility similar to or above the crystal's (μ_film/μ_crystal ≈ 1.7 for 616 nm, ≈ 0.9 for 82 nm). This contradicts "mobility far lower than bulk" (C-02) under that model, and needs no filtering. The rise of S with temperature is shared by the grain-boundary-free crystal, and for the thick films equals the fixed-carrier-concentration estimate of ~90 μV/K from 300 to 600 K (B-07). Strong grain-boundary filtering would also be largest in the finest-grained thinnest film and would make σ rise with T; neither is seen (Figs. 3, 4). "Breaking the trade-off" (C-09) then reduces to a film whose carrier concentration lies nearer the PF optimum. Temperature-dependent Hall measurements on each film would settle all of these.

### 3.2 Major

#### I-4: ZT mixes in-plane PF with cross-plane κ and carries no uncertainty (D-13, D-11, E-03)

ZEM-3 on a film measures in-plane S and σ; TDTR measures cross-plane κ [C-005]. SnS is strongly anisotropic, with cross-plane κ_L 40–60 % below in-plane [C-003]; the films' texture is unknown and their morphology columnar. Every film carries an Al transducer (Fig. 1), and the paper does not say whether S and σ were measured on the same films. If the in-plane κ is 1.7–2.5 times the cross-plane value (the bulk SnS ratio in C-003), the 616 nm ZT at 550 K becomes 0.61–0.41 instead of 1.01, below the crystal's 0.67. ZT has no uncertainty: about ±15 % follows from κ ±10 % and an assumed ±5 % on S and σ. The 1.01 rests on one point (PF 27.8 at 550 K, between 29.4 and 19.9). Against the crystal, the 82 nm film is within 2–16 % at every temperature, so "markedly superior" holds only for the three thicker films and only against one doped crystal (E-03). In-plane κ on the same films, with uncertainties, would settle this.

#### I-5: The κ comparison with bulk and the phonon mean-free-path mechanism (D-02, D-04, D-05, D-06, E-06)

The films' κ is below the plotted crystal only at 300–450 K; at ≥ 500 K the thick films equal it (Fig. 7). Against other bulk SnS values in the literature opened (polycrystalline ≈ 1.25 and single-crystal in-plane ≈ 1.7 W m⁻¹ K⁻¹ near 300 K, calculated cross-plane ≈ 0.9 [C-003]), the films' 2.1–2.9 W m⁻¹ K⁻¹ are higher, not lower, and the paper does not comment (D-02). The mechanism offered rests on an MFP distribution attributed to [56] (dominant MFPs 50–150 nm), which could not be read. A first-principles study read in full gives dominant MFPs of 1–30 nm and a median of ~5 nm for bulk SnS [C-003], which would make 82–813 nm film boundaries nearly irrelevant (D-05, D-06). Grain boundaries of tens of nm could remove more, but the 82 nm film's κ is 28 % below the 813 nm film's at 300 K and 29 % below at 600 K, whereas boundary scattering should matter less at high T as intrinsic MFPs shorten (D-04). Some extra phonon scattering in the thinner films is consistent with the data, but its cause is not shown, and it does not explain the best films' gain at high T (E-06). Grain size, in-plane κ and a phonon-transport estimate would settle it.

#### I-6: The measurement basis is not documented (A-03, A-06; A-05 Minor)

The films' phase, stoichiometry, texture, grain size and substrate are not reported; only qualitative EDS on one film is given (A-03). The ZEM-3 description is of the instrument, not of how a film was mounted, on what substrate, or with what uncertainty; the near-equal σ of all four films rules out an Al or substrate shunt, so this is a Minor gap (A-05). The TDTR fits are shown, but no model inputs or sensitivities are given. In Fig. 6(a) and (c) the 300, 400 and 500 K signals nearly overlap while the extracted κ changes by 30–43 %, which a reader cannot reconcile without the fitted parameters (A-06). XRD for each film, the ZEM-3 configuration, and the TDTR parameter and sensitivity tables would close this.

## 4. Minor and cosmetic points

- The text's description of the high-temperature Seebeck reversal (82 nm "slows down", 199 nm declines "after 550 K") contradicts Fig. 3 (B-08).
- The bipolar effect cannot be significant at 550–600 K in SnS, whose gap is ~1.0–1.2 eV; the abstract's "narrow-bandgap" is also inaccurate (B-09, F-01).
- The defect/carrier-concentration explanation of S rising with thickness is untested, and Eq. (4) is the degenerate-limit formula applied to nondegenerate films (B-06).
- "Bulk-like transport" of the thick films is not defined and sits oddly with their being furthest from the bulk curve (B-11).
- The PF of the 199 nm film is above the crystal only at 350–500 K (C-08).
- The ZT rise with T is mostly the explicit factor T; κ falling faster than PF adds only 8–26 % (D-10).
- ZT ≈ 0.9 at high T for the thick films carries the direction issue of I-4 (D-12).
- The thick films' κ is "close to bulk" at high T but 12–15 % below the crystal at 300 K, which sits uneasily with D-02 (D-07).
- TDTR accuracy is asserted, not shown (A-04). ZEM-3 precision on these films is asserted, not shown, and no uncertainty is given for S or σ (A-05).
- The abstract's claims of a "foundational framework" and of bulk SnS being "inherently constrained by intrinsic point defects" have no support in the paper (E-08, F-02).
- "800 nm" is used for the 813 nm film (C-06, p. 8 and p. 10).
- The footnote DOI (…20251794500) differs from the DOI line (…20251794); ref. [45] gives article number 47 where the record has 78; several cited sources concern other materials ([31] YbB6, [37] microcrystalline Si, [38] Er-doped SiC, [41] WS2, [44] CaMg2Bi2, [45] cold metals).

## 6. References

- [32] He et al. 2019 (abstract read): supports in part. It supplies SnS crystal data, but hole-doped, not undoped (C-001).
- [18] Hung et al. 2016 (abstract): supports in part. Confinement gains need L below the de Broglie wavelength, a condition the films do not meet (C-004).
- [8] Tan et al. 2014 (abstract): supports the low κ and high S of SnS; it calls the 1.2 eV gap "relatively wide" (C-002).
- [52] Chen & Hao 2023 (abstract): supports in part; it models in-plane, not cross-plane, κ of columnar films (C-008).
- [9] Zhu et al. 2024 (abstract) and [56] Li & Yang 2023 (record only): could not be judged (C-006, C-007).
- Two sources not cited by the paper were read in full: Guo et al. 2015 on SnS anisotropy and phonon MFPs (C-003), and Jiang, Huang & Koh 2016 on TDTR practice for thin films (C-005).
- Record checks: 54 of 58 identifiers matched; minor year mismatches for [2], [6], [7], [19]; [1] not found; no notices.

## 7. Methods

- Sample preparation: thickness well documented; phase, texture, grain size, composition and substrate missing (Topic 1).
- ZEM-3 on films: configuration and uncertainty missing; internal PF arithmetic sound (Topic 2).
- TDTR: raw signals and fits shown for all films (good practice); inputs and sensitivities missing; some signals hard to reconcile with the extracted κ (Topic 3).
- Directions: ZT combines in-plane and cross-plane quantities in an anisotropic material (Topic 4).
- Benchmark: one hole-doped crystal used as "undoped bulk" (Topic 5).
- No carrier-concentration data, so no mechanism is tested (Topic 6).
- No uncertainties on S, σ, PF, ZT; one film per thickness (Topic 7); no data availability statement (Topic 8).

## 8. What would settle the open questions

1. **Temperature-dependent Hall measurements (p, μ) on each film**, with S placed on a Pisarenko plot against bulk SnS at the same p. *(Resolves I-3 and much of I-2.)*
2. **A thick film or bulk sample made by the same sputtering route, measured with the same instruments and in the same direction.** *(Resolves I-1.)*
3. **In-plane κ of the same films on which S and σ were measured**, with XRD texture. *(Resolves I-4, and with item 2 completes I-1.)*
4. XRD phase, texture and grain size, quantitative composition, substrate and deposition conditions (I-6, I-5).
5. TDTR model inputs, fitted parameters, sensitivity plots and the numbers in Eq. (3) for each film and temperature (I-6, I-5).
6. Uncertainties on S, σ, PF and ZT from repeat or heating/cooling runs, and a second film of at least one thickness (I-4).
7. The optical band gap of the films (B-09, F-01, I-2).

Items 1–3 are the smallest set that would resolve the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: low-dimensionalization boosts SnS performance | contradicted |
| E-02: ZT depends strongly on thickness and temperature | established |
| E-03: all four films markedly superior to bulk SnS | established in part |
| E-04: enhancement due to quantum confinement | contradicted |
| E-05: enhancement due to energy filtering | not established |
| E-06: enhancement due to intensified phonon scattering | established in part |
| D-02: films' κ significantly lower than bulk | established in part |
| D-11: ZT 1.01 at 550 K, 1.5× bulk | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thicknesses 82, 199, 616, 813 nm by SEM | 1 | Supported | none | High |
| A-02 | EDS shows Sn and S | 1 | Supported | none | Medium |
| A-03 | SnS films prepared by sputtering | 1 | Partially Supported | Major | Medium |
| A-04 | TDTR accurate; ZEM-3 measures S, σ | 1 | Partially Supported | Minor | High |
| A-05 | ZEM-3 high precision and reliability | 1 | Unsupported | Minor | Medium |
| A-06 | TDTR fits confirm model and κ | 1 | Unsupported | Major | Medium |
| B-01 | Positive S, p-type | 1 | Supported | none | High |
| B-02 | S above "undoped bulk SnS" | 2 | Partially Supported | Major | Medium |
| B-03 | Energy filtering raises S | 2 | Unsupported | Major | Medium |
| B-04 | Quantum confinement raises S | 3 | Contradicted | Major | High |
| B-05 | S increases with thickness | 1 | Supported | none | High |
| B-06 | Thinner films have more carriers | 2 | Unsupported | Minor | Medium |
| B-07 | S rises with T due to filtering | 2 | Unsupported | Major | High |
| B-08 | 82 nm slows, 199 nm declines after 550 K | 1 | Contradicted | Minor | High |
| B-09 | Bipolar effect significant | 2 | Contradicted | Minor | Medium |
| B-10 | Weak thickness effect in thick films | 1 | Supported | none | High |
| B-11 | Thick films bulk-like transport | 2 | Unsupported | Minor | Medium |
| B-12 | Max S 406 μV/K at 600 K | 1 | Supported | none | High |
| C-01 | Films' σ below bulk | 1 | Supported | none | High |
| C-02 | Mobility far lower than bulk | 2 | Unsupported | Major | Medium |
| C-03 | σ falls with T, phonon scattering | 1 | Supported | none | Medium |
| C-04 | 616 nm σ 34.2 → 11.8 × 10³ S/m | 1 | Supported | none | High |
| C-05 | PF minima 13.8, 15.2 at 600 K | 1 | Supported | none | High |
| C-06 | "800 nm" film PF 29.8 near 500 K | 1 | Partially Supported | Cosmetic | High |
| C-07 | PF trend from S–σ competition | 1 | Supported | none | High |
| C-08 | PF of 199/616/813 nm above bulk | 2 | Partially Supported | Minor | High |
| C-09 | Band structure and filtering break trade-off | 2 | Unsupported | Major | Medium |
| D-01 | Electronic κ minimal | 1 | Supported | none | High |
| D-02 | Films' κ significantly below bulk | 2 | Partially Supported | Major | Medium |
| D-03 | κ decreases with thickness | 1 | Supported | none | Medium |
| D-04 | Boundary scattering in thinner films | 2 | Unsupported | Major | Medium |
| D-05 | SnS MFP 50–150 nm, 70–80 % < 200 nm | 1 | Contradicted | Major | Medium |
| D-06 | 82 nm truncates dominant phonons | 2 | Unsupported | Major | Medium |
| D-07 | Thick films' κ close to bulk | 2 | Partially Supported | Minor | Medium |
| D-08 | κ reduced more than PF | 2 | Contradicted | Major | High |
| D-09 | κ falls with T, phonon–phonon | 1 | Supported | none | Medium |
| D-10 | Steeper κ decline drives ZT rise | 1 | Partially Supported | Minor | High |
| D-11 | ZT 1.01 at 550 K, 1.5× bulk | 3 | Partially Supported | Major | Medium |
| D-12 | ZT ≈ 0.9 at high T | 2 | Partially Supported | Minor | Medium |
| D-13 | ZT calculated from measured data | 1 | Partially Supported | Major | High |
| E-01 | Low-dimensionalization boosts performance | 2 | Contradicted | Critical | Medium |
| E-02 | ZT depends on thickness and T | 1 | Supported | none | Medium |
| E-03 | All four films markedly superior to bulk | 3 | Partially Supported | Major | Medium |
| E-04 | Due to quantum confinement | 3 | Contradicted | Critical | High |
| E-05 | Due to energy filtering | 2 | Unsupported | Critical | Medium |
| E-06 | Due to intensified phonon scattering | 2 | Partially Supported | Major | Medium |
| E-07 | Dimensionality reduction proven efficient | 2 | Unsupported | Major | Medium |
| E-08 | Foundational framework, significant value | 1 | Unsupported | Minor | Medium |
| F-01 | SnS narrow-bandgap, application potential | 1 | Partially Supported | Minor | Medium |
| F-02 | Bulk constrained by point defects | 1 | Unsupported | Minor | Low |
| F-03 | Low-dimensional engineering pivotal | 1 | Supported | none | Medium |
| F-04 | SnS low κ and high S | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He et al., Science 365, 1418 (2019) [paper ref. 32] | abstract | confirmed |
| C-002 | Tan et al., J. Mater. Chem. A 2, 17302 (2014) [paper ref. 8] | abstract | confirmed |
| C-003 | Guo et al., Phys. Rev. B 92, 115202 (2015), arXiv:1505.02601 | full_text | confirmed |
| C-004 | Hung et al., Phys. Rev. Lett. 117, 036602 (2016) [paper ref. 18] | abstract | confirmed |
| C-005 | Jiang, Huang, Koh, Rev. Sci. Instrum. 87, 075101 (2016), arXiv:1511.04852 | full_text | confirmed |
| C-006 | Zhu et al., Mater. Res. Lett. 12, 140 (2024) [paper ref. 9] | abstract | confirmed |
| C-007 | Li & Yang, Physica E 145, 115521 (2023) [paper ref. 56] | metadata | unverified |
| C-008 | Chen & Hao, J. Appl. Phys. 134, 045103 (2023) [paper ref. 52] | abstract | confirmed |
| C-009 | Goldsmid & Sharp, J. Electron. Mater. 28, 869 (1999) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; the data were read off the plots (reading uncertainty given in `00_extraction.md`).
- Publisher pages (science.org, tandfonline.com, ssrn.com, journals.aps.org, repository.arizona.edu) could not be reached from the review environment. [32], [8], [18], [9] and [52] were read as abstracts only, and [56] only as a bibliographic record. The D-05 verdict therefore rests on C-003, not on what [56] says.
- The Goldsmid–Sharp relation (C-009) was used only as a cross-check in B-09 and was not opened.
- The single-band carrier-concentration and mobility estimates (B-02, C-02, B-07) assume equal effective mass and scattering mechanism in film and crystal; they show what the data allow, not what the films are.
- The estimated ZT uncertainty (±15 %) assumes ±5 % each on S and σ, which the paper does not state.
- The Acta Physica Sinica version of the paper was not consulted.
