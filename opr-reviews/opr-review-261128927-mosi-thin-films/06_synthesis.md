# Review of "Tuning of superconducting and physical properties of Mo1−xSix thin films for Superconducting Nanowire Single-Photon Detector Applications"

| | |
|---|---|
| Paper | arXiv:2611.28927, v1 (21 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps the room-temperature sheet resistance of DC co-sputtered amorphous Mo1−xSix films against nominal Si fraction (x ≈ 0.14–0.5) and nominal thickness (≈1–60 nm), reports Tc for four ≈42 nm films, compares three substrates and estimates the kinetic inductance of ≈5 nm films. The qualitative trends hold: R□ rises with Si content and, by two orders of magnitude, with decreasing thickness, roughly as 1/d down to ≈1.5 nm; thick-film Tc falls overall from 7.7 K to 5.2 K with Si; Si/SiO2 and Si/Si3N4 give the same R□ within ≈10%. The quantitative statements in the abstract do not hold as written: the R□ range (110–1990 Ω/□) and resistivity range (125–478 µΩ·cm) are contradicted by the paper's own Fig. 4 and Table II, Tc is not monotonic in Table I, and the Al2O3 effect reverses at the thinnest film. The most important underlying limitation is that neither composition nor ultrathin-film thickness is measured: both axes of every map are nominal values from quartz-microbalance rates.

**In plain language.** The authors made very thin films of a molybdenum–silicon alloy used in single-photon detectors and measured how their electrical resistance depends on how much silicon they contain and how thick they are. The general picture they find is believable: more silicon and thinner films give higher resistance, and more silicon lowers the temperature at which the films become superconducting. But several of the specific numbers in the summary do not match the paper's own figures and tables, and the film composition and the thickness of the thinnest films were set by the deposition rates rather than measured.

## 2. What the paper establishes

- **R□ grows with decreasing thickness for both compositions** (C-07), from ≈20–30 Ω/□ at 40–60 nm (x ≈ 0.2) to above 10³ Ω/□ below ≈3 nm, with the x ≈ 0.5 films about twice as resistive as x ≈ 0.2 at 42 nm (C-08).
- **R□ tends to increase with nominal Si content** in ≈4–6 nm films (C-05), and together with the thick-film Tc data this supports the qualitative trade-off between higher R□/kinetic inductance and lower Tc (D-08, D-09).
- **Thick-film Tc spans 5.2–7.7 K** (D-01); the Mo-rich value agrees with literature maxima near measured Mo83Si17 [C-001, C-002], and Tc of thinner films is lower, so the Table I values are upper bounds for detector-thickness films (D-07).
- **No systematic R□ difference between Si/SiO2 and Si/Si3N4** within ≈10% for one film per thickness (E-01).
- **The kinetic-inductance formula is correct and the estimate is a lower bound** (F-01, F-04): Eq. (3) matches Annunziata et al. [C-003] and the approximations used all err low.
- **Methods shown well.** The XRD positive control on a pure Mo film shows bcc peaks the alloy film lacks (B-03); the XRR curves of two thick films show clean Kiessig fringes (B-05); the composition formula, Eq. (1), reproduces the stated range from the stated rate windows (A-02). R□ comparisons with NbN in Fig. 4 are of the same order (C-12), and the paper is explicit about its main limitation: that composition and thickness vary together and a fixed-thickness series is needed for quantitative separation (Abs-4, Sec. III.C, III.D).

## 3. Main problems

### 3.1 Critical

**R□ range in the abstract and conclusion (C-01).** "The room-temperature sheet resistance ranges from 110 to 1990 Ω/□" is contradicted by the paper's own data: Fig. 4 shows films at ≈21–65 Ω/□ (and Sec. III.D says "about 20–30 Ω/□ at d ≈ 40–60 nm"), and Table II lists 2069–18518 Ω for 1.0–2.4 nm films. Even the subsets the paper names ("d = 2–6.1 nm", Sec. IV; "d ≥ 2.4 nm", Sec. III.E) include values above 1990 Ω/□ (2.4 nm: 2269–2744 Ω). Critical here means that the headline number as stated does not stand; restating the range correctly (≈20 Ω/□ to ≈2×10⁴ Ω/□ for the films shown) would resolve it and would not affect the qualitative trends.

**Resistivity range (C-02).** "The resistivity of all films ranges between 125 and 478 µΩ·cm" is contradicted by Table II with the paper's Eq. (2): 545–547 µΩ·cm at 2.4 nm, 553–714 at 1.54 nm, ≈1.6–1.9 mΩ·cm at 1.0 nm; Fig. 4's 1.5 and 2.3 nm points also exceed 478. The 125 µΩ·cm floor comes from the 61 nm film, outside the "ultrathin" set of the conclusion. Resolution: tabulate ρ for each film with the thickness used.

### 3.2 Major

**Composition is nominal (A-01; Topic 1).** x is computed from QCM-calibrated rates with bulk densities; no film composition is measured. For a paper whose purpose is "selection of film stoichiometry", every trend (C-05, D-02, D-06, F-06) is indexed by an unverified quantity. Comparable work measured composition by EELS [C-001]. Resolution: RBS/WDS/EDX on calibration films and EELS or XPS on thin films.

**Thickness of the ultrathin films is unverified (A-03; Topic 2).** "XRR confirms the QCM-derived thicknesses" rests on two thick films (41 nm, 72 nm) shown without fits or fitted values; the axis is labelled 2θ though the fringe period fits ≈45 nm only if it is θ. Nothing is shown for 1–6 nm films, which carry the thickness dependence, the substrate comparison and the LK estimate; Table II's R□(1.92 nm) < R□(2.4 nm) on all substrates is the kind of step a calibration error produces. Resolution: QCM-vs-XRR table with fits for ultrathin films.

**Amorphous structure "across the full composition range" (B-01, B-02; Topic 3).** One XRD pattern (x = 0.35, ≈41 nm) is shown. Kubo reports a crystalline phase in sputtered MoSi below 20% Si [C-005], and Bosworth that crystallisation is suppressed by substrate cooling [C-002]; the x = 0.14–0.16 films (including the x = 0.16 Tc reference) lie in that region, and the paper's own Sec. III.A says nanocrystalline inclusions cannot be excluded at x = 0.143. The paper also states that the ≈80% Mo limit "informed the upper bound" of its range, which the range exceeds (B-04).

**Tc "decreasing monotonically" (D-02).** Table I has 6.28 K at x = 0.25 and 6.52 K at x = 0.30. The overall decrease (7.7 → 5.2 K) stands; "monotonically" does not, and the uncertainty invoked in the body to discount the inversion is not given (D-03).

**Al2O3 elevation "at the lower thicknesses" (E-02, E-03).** Table II shows ≈10–40% higher R□ on Al2O3 at 1.54–2.9 nm but 10% lower at 1.0 nm; the body's "systematically elevated below approximately 3 nm" is contradicted by its own 1.0 nm row. One film per cell, no uncertainties, and no statement whether the substrates were coated side by side; run-to-run offsets are not excluded (E-04).

**"Basis for the selection of film stoichiometry" (F-06).** The map is qualitative: nominal axes, single films, no uncertainties, misquoted ranges, and no low-temperature data (Tc, R just above Tc) for the 4–6 nm films that detectors would use.

## 4. Minor and cosmetic points

- Sample set described inconsistently: "21 … films … d = 2–6.1 nm" (Sec. IV) vs "2 to 50 nm" (Sec. II.B) vs films at 1.0–61 nm in Fig. 4 and Table II (A-04, Contradicted); "d ≥ 2.4 nm" premise in E-06.
- "Within this series, ρ ranges from 273 to 478 µΩ·cm" not reproduced; x ≈ 0.5 films span ≈258–714 µΩ·cm (C-10).
- "Below d ≈ 3 nm … considerably steeper" holds clearly only at 1.0 nm (C-09); "broadly compatible with 1/d" holds for 1.5–30 nm, not 1.0 nm (C-11); Table II has no "R□ ∝ d−1 guide" though Sec. III.E refers to one.
- R□ "200–360 Ω/□" for x = 0.27–0.32 contradicts Fig. 1 (≈310–475 Ω/□) (F-02); with Fig. 1's values the same formula gives LK ≈ 66–105 pH/□ (F-03). LK "relevant for SNSPDs" has no stated criterion (F-05). Eq. (3) uses room-temperature R□ and thick-film Tc (both make the estimate low, as the paper says).
- Fig. 1's x = 0.5 points (≈430–700 Ω/□) differ from Table II's 5.0 nm x ≈ 0.5 values (855–908 Ω); "d ≈ 5 nm" evidently spans ≈4–6 nm. The "exponential guide" has no parameters.
- Geometric correction factors 3.11–4.31 described as "van der Pauw formalism" for a four-point probe, without dimensions (A-05).
- δTc said to be used for homogeneity, but no δTc or R(T) curve is reported (A-06); sample-inclusion criterion undefined (A-07); scatter attribution untested (C-06).
- Literature citations: Banerjee's 7.5 K is a Simonin-model value, not Finkel'stein, and "below 5 K" is not in its text (D-04); Bosworth's abstract gives 7.6 K, not 7.4 K (D-05); agreement at x ≈ 0.40 not shown, and Table I says x = 0.16 where the text says 0.17 (D-06). Resistivity comparison with WSi unverified (C-03). The Mooij argument needs the temperature coefficient, which is not shown (C-04).
- Substrate-independence of transport holds for Si/SiO2 vs Si/Si3N4 but not, as reported, for Al2O3 below 3 nm (E-05).
- Cosmetic: Ref. 15 has the wrong venue (it is Nanotechnology 21, 445202 (2010), not APL 96, 122501); Ref. 5 article number is 172601, not 062601; Ref. 18 has no venue; the Table II caption mentions NbN data not in the table; broken cross-references ("fringes 3", "≈ 73 2", "values in I"); "respectfully", "S3N4", "amo rphous", "MoAl2O3"; Eq. (1) symbols differ from the text's rMo/rSi; empty "Dated:"; XRD/XRR instrument and wavelength not given.
- No text addressed to reviewers or AI systems was found.

## 5. Concerns raised at intake

Standard review; none.

## 6. References

- **Ref. 8, Banerjee et al.** (full text, C-001): supports in part. Tc = 7.3 K at 20 nm, Finkel'stein Tco = 7.8 K, ρ = 235 µΩ·cm at 5 nm, EELS composition, no long-range order; the 7.5 K value is from a different model and "below 5 K" was not found in the text.
- **Ref. 14, Bosworth et al.** (abstract, C-002): supports in part. Maximum Tc 7.6 K at Mo83Si17 (100 nm), no long-range order; 7.4 K, monotonic decrease and resistivities not checked.
- **Ref. 15, Annunziata et al.** (full text via arXiv, C-003): supports Eq. (3); venue in the reference list is wrong.
- **Ref. 17, Kubo** (abstract, C-005): supports in part; crystalline phase below 20% Si, which places the paper's Mo-rich films outside the single-phase amorphous region; bcc and Tc suppression not in the abstract.
- **Ref. 23, Semenov et al.** (abstract, C-004): could not access the R□ values; thickness range (3–14 nm, sapphire) matches Fig. 4.
- Refs. 20 and 22 (the authors' conference contributions) and Ref. 18 have no identifiers and were not obtained. All 21 references with DOIs have matching records; no notices found.

## 7. Methods

Composition (Topic 1) and ultrathin thickness (Topic 2) are nominal, the main gap. Structure (Topic 3): good positive control, but one alloy pattern and none at the Mo-rich end. R□ measurement (Topic 4): plausible correction factors, geometry not reported. Tc (Topic 5): adequate for the 5.2–7.7 K range, not for 0.2 K comparisons; no ultrathin Tc. Consistency (Topic 6): six quoted values or descriptions contradicted by the paper's own data. Replication (Topic 7): one film per cell, no uncertainties; adequate for large trends, not for the 5–40% substrate effects. Availability (Topic 8): no data statement.

## 8. What would settle the open questions

1. **(Resolves the Critical findings.)** A sample table listing every film (run, substrate, nominal x, nominal and XRR thickness, R□, ρ), from which the quoted R□ and ρ ranges are recomputed and the film set of each figure, table and conclusion is identified.
2. Direct composition measurement for films across the range (RBS/WDS/EDX; EELS for thin films).
3. XRR with fits for several 1–6 nm films per substrate, compared with QCM thickness.
4. XRD/GIXRD or electron diffraction for the x = 0.14–0.16 films (thin and 42 nm).
5. R(T) curves with Tc criterion and δTc for the Table I films, plus Tc and R just above Tc for 4–6 nm films at several compositions (which would also give a direct LK estimate).
6. Repeat 1–3 nm films deposited side by side on Al2O3, Si/SiO2 and Si/Si3N4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: x varied over 0.14–0.5 | established in part (nominal only) |
| A-03: XRR verifies QCM thicknesses | established in part (two thick films) |
| B-02: XRD confirms amorphous structure across the full range | established in part (one composition shown) |
| C-01: R□ 110–1990 Ω/□ | contradicted |
| C-02: ρ 125–478 µΩ·cm | contradicted |
| C-05: R□ increases with Si content | established |
| C-07: R□ increases with decreasing thickness | established |
| D-01: Tc 5.2–7.7 K for thick films | established |
| D-02: Tc decreases monotonically with Si | established in part (overall decrease, not monotonic) |
| E-01: no systematic SiO2 vs Si3N4 difference | established |
| E-02: Al2O3 elevated at lower thicknesses | established in part (1.54–2.9 nm only, single films) |
| F-06: basis for stoichiometry selection | established in part (qualitative map) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | x = 0.14–0.5 by rate control | 1 | Partially Supported | Major | High |
| A-02 | Eq. (1) composition formula | 1 | Supported | none | High |
| A-03 | XRR confirms QCM thickness | 1 | Partially Supported | Major | Medium |
| A-04 | 21 films, d = 2–6.1 nm | 1 | Contradicted | Minor | High |
| A-05 | Correction factors 3.11–4.31 | 1 | Partially Supported | Minor | Medium |
| A-06 | δTc used for homogeneity | 1 | Unsupported | Minor | High |
| A-07 | Sample-inclusion criterion | 1 | Unsupported | Minor | High |
| B-01 | No Bragg peaks for x = 0.14–0.5 | 1 | Partially Supported | Major | High |
| B-02 | XRD confirms amorphous across range | 1 | Partially Supported | Major | High |
| B-03 | Mo control shows bcc peaks | 1 | Supported | none | High |
| B-04 | >80% Mo bcc; set range bound | 1 | Partially Supported | Minor | Medium |
| B-05 | Kiessig fringes, smooth interfaces | 1 | Supported | none | High |
| B-06 | Tc not from crystalline Mo | 1 | Supported | none | Medium |
| C-01 | R□ 110–1990 Ω/□ | 1 | Contradicted | Critical | High |
| C-02 | ρ 125–478 µΩ·cm | 1 | Contradicted | Critical | High |
| C-03 | ρ in line with MoSi, WSi | 1 | Partially Supported | Minor | Medium |
| C-04 | Strongly disordered conductors | 1 | Partially Supported | Minor | Medium |
| C-05 | R□ increases with x | 1 | Supported | none | Medium |
| C-06 | Scatter from run-to-run variation | 1 | Unsupported | Minor | Medium |
| C-07 | R□ increases as d decreases | 1 | Supported | none | High |
| C-08 | ≈2× at 42 nm | 1 | Supported | none | High |
| C-09 | 1/d for 5–30 nm, steeper below 3 nm | 1 | Partially Supported | Minor | High |
| C-10 | ρ 273–478 µΩ·cm in series | 1 | Contradicted | Minor | High |
| C-11 | x ≈ 0.5 broadly 1/d | 1 | Partially Supported | Minor | High |
| C-12 | Same order as NbN | 1 | Supported | none | Medium |
| D-01 | Tc 5.2–7.7 K | 1 | Supported | none | Medium |
| D-02 | Tc decreases monotonically | 1 | Partially Supported | Major | High |
| D-03 | 0.2 K within uncertainty | 1 | Unsupported | Minor | High |
| D-04 | Banerjee values | 1 | Partially Supported | Minor | Medium |
| D-05 | Bosworth values | 1 | Partially Supported | Minor | Medium |
| D-06 | Good quantitative agreement | 1 | Partially Supported | Minor | Medium |
| D-07 | Table I is upper bound for thin films | 1 | Supported | none | High |
| D-08 | More Si raises R, lowers Tc | 1 | Supported | none | Medium |
| D-09 | Design trade-off | 1 | Supported | none | Medium |
| E-01 | No SiO2 vs Si3N4 difference | 1 | Supported | none | Medium |
| E-02 | Al2O3 elevated at low d | 2 | Partially Supported | Major | High |
| E-03 | Systematically elevated below 3 nm | 1 | Contradicted | Minor | High |
| E-04 | Interface scattering or coalescence | 1 | Partially Supported | Minor | Medium |
| E-05 | Transport governed by bulk film | 1 | Partially Supported | Minor | Medium |
| E-06 | Al2O3 effect irrelevant; d ≥ 2.4 nm | 1 | Partially Supported | Minor | High |
| F-01 | LK = ħR□/(πΔ) | 1 | Supported | none | High |
| F-02 | R□ 200–360 Ω/□ at x = 0.27–0.32 | 1 | Contradicted | Minor | Medium |
| F-03 | LK 42–79 pH/□ | 1 | Partially Supported | Minor | High |
| F-04 | Estimate is a lower bound | 1 | Supported | none | Medium |
| F-05 | LK relevant for SNSPDs | 1 | Unsupported | Minor | Medium |
| F-06 | Basis for stoichiometry selection | 1 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Banerjee et al., Supercond. Sci. Technol. 30, 084010 (2017) | full_text | confirmed |
| C-002 | Bosworth et al., AIP Adv. 5, 087106 (2015) | abstract | confirmed |
| C-003 | Annunziata et al., Nanotechnology 21, 445202 (2010); arXiv:1007.4187 | full_text | confirmed |
| C-004 | Semenov et al., Phys. Rev. B 80, 054510 (2009) | abstract | confirmed |
| C-005 | Kubo, J. Appl. Phys. 63, 2033 (1988) | abstract | confirmed |
| C-006 | Zhang et al., Phys. Rev. B 94, 174509 (2016) | abstract | unverified |
| C-007 | Mooij, Phys. Status Solidi (a) 17, 521 (1973) | abstract | confirmed |
| C-008 | Erbe et al., Phys. Rev. Appl. 22, 014072 (2024) | abstract | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; the authors' conference contributions (Refs. 20, 22), which hold the sample-selection details and the XRD/XRR presentation, were not available; Ref. 18 has no identifiable venue.
- Full texts of Refs. 14 (Bosworth), 17 (Kubo) and 23 (Semenov) could not be reached (publisher 403 or no open copy; repository hosts not reachable from this session); their verdicts rest on abstracts. The Banerjee full text was read through a fetch tool that returned requested passages; its Fig. 1(a) was not viewed.
- Values from Figs. 1 and 4 were read by eye from 300 dpi renderings (≈5% precision on a log scale); no raw data were available.
- The resistivity comparison with WSi (Ref. 9) and the source of Eq. (1) (Ref. 16) were not verified beyond their abstracts (C-006, C-008).
- The whole method ran in one agent: no sub-agent tool was available in this session.
