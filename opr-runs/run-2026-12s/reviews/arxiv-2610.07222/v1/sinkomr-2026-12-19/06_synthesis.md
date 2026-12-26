# Review of "Effect of Source-to-Substrate Distance on the Optical and Electrical Properties of Thermally Deposited CdTe, CdSe and Sb2S3 Thin Films"

| | |
|---|---|
| Paper | arXiv:2610.07222, version v1 (5 Oct 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-19); one of its cited references, [11], has a retraction notice (doi:10.1039/d6nr90014c) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Of the 17 outside sources, 6 were opened as far as an abstract or notice record and 11 were checked at record level only; Appendix B and Phase 7 state what rests on them.

## 1. Summary

The paper reports thermally evaporated CdTe, CdSe and Sb2S3 films on glass at four source-to-substrate distances (SSD) of 15–24 cm, with XRD and EDX for one film of each material, UV-Vis spectra and Tauc band gaps for all twelve films, and I–V resistivities for all twelve. It concludes that the optical and electrical properties "can be effectively modified" by SSD and that CdTe and CdSe are promising absorbers. What holds: the phases and gaps are typical of the materials (cubic CdTe, a hexagonal CdSe phase, amorphous Sb2S3 with no Bragg peaks; gaps of 1.54–1.60, 1.73–1.74 and 2.05–2.08 eV), the optical gaps do not depend on the thickness values, and resistance rises with SSD as thinner films would give. What does not: the film thicknesses on which α, ρ and the claim that thickness decreases with SSD rest are not shown, their size (1–2 µm, recoverable from Table 4) is 7–13 times what the stated 0.1 g of source can deposit, and the formulae and source given for the envelope method are wrong; the SSD effect on Eg (0.01–0.06 eV) and conductivity (non-monotonic, up to ×1.5) is not shown to exceed film-to-film scatter because no film was repeated; structure and composition were measured at SSD = 18 cm only; and absorber suitability rests on two optical numbers. The single most important reason is that the headline "effect of SSD" is a small, unreplicated difference between single films whose thicknesses are unreported.

**In plain language.** The authors made thin semiconductor films by heating powder in a vacuum at four distances from the glass and measured how they absorb light and conduct electricity. The materials look like what they say they are, apart from the antimony sulfide, which is not shown to have the right composition. The changes with distance are small, were measured once per distance, and the film thicknesses needed to turn the raw numbers into material properties are not given and seem too large for the amount of powder used. The claim that CdSe could serve as a solar-cell absorber is not tested by anything beyond its colour response.

## 2. What the paper establishes

- Twelve films were made and measured by transmittance and I–V; every film shows the plotted spectra and a linear I–V in Figs. 4–9 (A-01, D-01).
- CdTe and CdSe films are crystalline, with strongly oriented growth; CdTe is cubic and a CdSe phase is consistent with a hexagonal assignment (B-01, B-03 in part); the Sb2S3-labelled films show no Bragg peaks (B-02); crystallite sizes are of order 20 nm (B-04); the expected elements are present (B-05).
- The optical gaps are CdTe 1.54–1.60 eV, CdSe 1.73–1.74 eV and Sb2S3 2.05–2.08 eV; the tangent-intercept values do not depend on the thickness (C-09), and the variation with SSD is marginal (C-03).
- Resistance between the probes is 3–7×10¹⁰ Ω, consistent between Fig. 8 and Table 4, with σ = 1/ρ exact in Table 4 (D-05 and D-03 in part).
- Methods done well: complete cleaning protocol for the substrates, a stated characterisation set with named instruments, optical data for all twelve films, and the same 12 sample codes throughout the figures.

## 3. Main problems

### 3.1 Critical

No finding is Critical.

### 3.2 Major

#### I-1: Film thickness is not shown, its method is mis-specified and its size conflicts with the source mass (C-05, C-06)

The abstract's "film thickness, determined using the envelope method, decreased with increasing SSD" (C-05) refers the reader to Table 1, which holds no thickness (p. 8, p. 4). No refractive index is reported. Eq. 3 as printed has 2S multiplying (S² + 1)/2 as well, so for T_M = T_m it gives n = 3.11 where n must equal S = 1.51 (C-06; calculation in the block), and the source named for Eq. 2, [11], is a review of 2D TMD photodetectors whose record carries a 2026 retraction notice (C-006, C-007); the original method paper (Swanepoel 1983, C-009) is not cited. The thicknesses that went into Eq. 7 can be recovered from Table 4 and fall from about 2 µm to 1.1–1.4 µm over 15 to 24 cm, which is consistent with the absorbance and α in Figs. 4 and 6. But a cosine-law source of 0.1 g cannot deposit more than 0.24 µm of CdTe or CdSe at 15 cm (0.31 µm for Sb2S3), or 0.09–0.12 µm at 24 cm, so these values are 7–13 times too large for the stated charge. Because α ∝ 1/t and ρ ∝ t, a thickness error of that size would move α and ρ by the same factor, though not the band gaps. What would resolve it: a table of n and t with fringe orders, an independent thickness (profilometer or cross-section SEM), and the deposition mass and geometry.

#### I-2: Structure and composition were not examined across the SSD series (A-02)

The abstract states that the effect of SSD on structural and compositional properties "was systematically investigated"; XRD and EDX are shown for one film per material at SSD = 18 cm only, a single crystallite size is given per material, and FESEM, listed in Sec. 3, has no result (pp. 3–6). Any structural cause of the optical and electrical changes is therefore untested. What would resolve it: XRD (with FWHM and peak intensities) and EDX for all 12 films, and the FESEM images.

#### I-3: The SSD dependence of the band gap and the conductivity is not shown to exceed scatter (C-02, D-06, E-01)

Eg changes by 0.061, 0.011 and 0.029 eV across the series for CdTe, CdSe and Sb2S3, and only the Sb2S3 series is monotonic (Fig. 7); CdSe returns to its starting value. σ varies non-monotonically by factors of 1.3, 1.2 and 1.5 (Table 4, Fig. 9), while R rises by 1.7–1.8 times in each series, as thinner films would give. No film was repeated and no uncertainty is stated for Eg, t or σ, so differences of 0.01–0.06 eV and 18–47 % cannot be compared with reproducibility. SSD also cannot be changed without changing thickness, and the rate and substrate temperature are not reported. The abstract itself calls the gap variation "marginal", which does not fit "effectively modified". What would resolve it: three or more films at each of two SSDs with Eg, t and σ, and a stated Tauc window.

#### I-4: The Sb–S films are not shown to be Sb2S3 (A-04)

The Sb2S3 films are amorphous (no phase identification is possible by XRD) and the only composition measurement, one EDX spectrum at SSD = 18 cm, gives Sb:S = 0.99 against 0.667 (Table 2), with Cd:Te = 0.80 and Cd:Se = 1.49 for the others, none commented on; Table 2 also includes Ca, Si, O and C contrary to the text (B-06). The Sb–S results (Eg 2.05–2.08 eV, above the 1.10–1.70 eV range the paper quotes for Sb2S3) rest on that identification. What would resolve it: quantitative composition with uncertainty at each SSD or a crystallised pattern after annealing.

#### I-5: Absorber suitability is inferred from two optical numbers (E-02, E-03)

The conclusion that CdTe and CdSe are promising absorbers (CdSe in particular) rests on the gaps and α above the gap (Figs. 6–7). The films have dark conductivities of about 10⁻⁸ S/cm, no carrier type, mobility, lifetime or photoresponse is measured, and no device is made; the earlier CdSe cell with about 5 % efficiency on which the paper relies (E-04) has no citation. The paper's own Introduction says suitability depends on electrical properties and band alignment, and its reference [4] concerns CdSe as a buffer or window layer. What would resolve it: transport and photoresponse data, or a device.

## 4. Minor and cosmetic points

- B-03: the CdSe peaks are indexed (022) and (103), which are not valid hexagonal indices.
- B-06: Table 2 contains Ca, Si, O and C although the text says they were excluded.
- C-01: the edge shift with SSD is visible only for D4 and B4; CdSe shows none.
- C-04: the quantum-confinement explanation has no size-versus-SSD data and the CdSe gap does not change.
- C-07: the plotted α reaches about 6×10⁴ cm⁻¹ (CdSe; the CdTe and Sb2S3 panels are clipped at 4×10⁴), none is shown at 10⁵; in the NIR α is below 10⁴ cm⁻¹; Fig. 6 axes are partly energy, partly wavelength.
- C-08: only m = 2 was tried; for amorphous Sb2S3 a direct-gap reading is not established.
- C-10, C-11: films transmit 70–97 % in the NIR; low above-gap transmittance is an expected consequence of absorption, not independent evidence of suitability.
- D-02: the contact is not described; linearity of a 10¹⁰ Ω film does not test a Schottky barrier, and a four-probe set-up is insensitive to contacts.
- D-03: ρ rests on the unreported thickness; no blank-substrate control; σ is within a factor of 2.4 across three different materials, which a common leakage path would also give.
- D-04: one room-temperature conductivity does not confirm a semiconductor.
- E-04, E-05: the 5 % CdSe cell and the 10.75 % Sb2S3 efficiency are uncited.
- Cosmetic: A-03 (Table 1 labels B1–B4 as CdTe; its caption describes content it lacks), B-07 and C-12 (panel (a) and (b) captions are interchanged in Figs. 3 and 4), Table 4 lists "D4" twice and no D3 and its caption omits Sb2S3, substrate size "50 × 25 × 0.9 cm⁻¹", the garbled citation "[3] O. I. Olusola et al. [4]".

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [11] (Nanoscale 2024): record matches; it is a review of 2D TMD photodetectors with a retraction notice (2026) and its subject, from the abstract sentence read, is unrelated to the envelope method; its full text was not read (C-006, C-007).
- [12] (J. Alloys Compd. 2016): record matches; a ZnSe laser-annealing study named as the source of Eq. 4; not opened (C-008).
- [4] (J. Mater. Sci.: Mater. Electron. 2015): record matches; its content was not opened (C-001).
- [7] (Adv. Mater. 2024): abstract read; supports the 7.66 % cell efficiency quoted (C-002).
- Swanepoel 1983, the original of Eqs. 2–4, is not cited; record confirmed (C-009).
- Background references [2], [3], [5]: records match and the Crossref abstracts were read in Phase 7; they support only the general statements they are cited for (C-011, C-012, C-013). [1], [6], [8], [9], [10]: records match; contents not opened. For [1] the first author's family name is "Procel-Moya" in the record against "Moya" in the paper.

## 7. Methods

Deposition and its control are under-specified (rate, temperature, charge geometry), and the stated charge is inconsistent with the implied thicknesses (Topic 1). The envelope method is mis-specified and its results are not shown (Topic 2). XRD identifies phases but is taken at one SSD with one unqualified crystallite size (Topic 3). EDX shows presence but not stoichiometry (Topic 4). Optical data cover all 12 films with gaps that do not depend on thickness, though the Tauc procedure is undescribed (Topic 5). The I–V resistances are consistent but the conversion to ρ lacks geometry, thickness and a blank (Topic 6). No replicates or uncertainties stand behind any trend (Topic 7). Labels and captions contain several errors (Topic 8) and no data availability statement is given (Topic 9).

## 8. What would settle the open questions

1. An independent thickness for each film and a table of n, t and fringe orders (I-1). This and the next item are the smallest set that would let α, ρ and the thickness claim be evaluated.
2. Replicate films at each SSD with Eg, t, σ and uncertainties (I-3).
3. XRD and EDX for every film, with FWHM and quantified composition (I-2, I-4).
4. A blank glass slide in the same I–V fixture, with the probe geometry (D-03).
5. Transport and photoresponse data or a device for the absorber claims (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: films deposited by thermal evaporation at four SSDs | established |
| A-02: effect of SSD on structure, composition, optics, electrical properties systematically investigated | established in part |
| A-04: CdTe, CdSe and Sb2S3 films were successfully deposited | established in part |
| B-01: CdTe and CdSe films polycrystalline | established |
| B-02: Sb2S3 films amorphous | established |
| B-05: EDX confirms the constituent elements | established |
| C-02: Eg increases gradually with SSD | established in part |
| C-03: marginal variation in Eg | established |
| C-05: thickness by envelope method decreases with SSD | established in part |
| C-09: Eg below 2 eV for CdTe and CdSe, higher for Sb2S3 | established |
| D-06: conductivity strongly influenced by SSD | established in part |
| E-01: optical and electrical properties effectively modified by SSD | established in part |
| E-02: CdTe and CdSe promising absorber candidates | established in part |
| E-03: CdSe shows potential as an absorber | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | cadmium telluride (CdTe), cadmium selenide (CdSe), and antimony sul… | 1 | Supported | none | High |
| A-02 | The influence of the SSD on the structural, compositional, optical… | 2 | Partially Supported | Major | High |
| A-03 | In table 1, the sample code of the CdTe, CdSe ad Sb2S3 are listed. | 1 | Contradicted | Cosmetic | High |
| A-04 | CdTe, CdSe, and Sb2S3 thin films were successfully deposited by the… | 1 | Partially Supported | Major | Medium |
| B-01 | XRD analysis revealed the polycrystalline nature of the CdTe and Cd… | 1 | Supported | none | High |
| B-02 | whereas the Sb2S3 thin films exhibited an amorphous nature | 1 | Supported | none | Medium |
| B-03 | CdTe crystallizes in the cubic structure (JCPDS Card No.: 01-070-80… | 1 | Partially Supported | Minor | Medium |
| B-04 | the obtained values confirm the nanocrystalline nature of the CdTe… | 1 | Supported | none | Medium |
| B-05 | EDX spectroscopy confirmed the presence of the constituent elements… | 1 | Supported | none | High |
| B-06 | The atomic percentages of the constituent elements, after excluding… | 1 | Contradicted | Minor | High |
| B-07 | XRD pattern of the (a) CdTe, (b) CdSe and (c) Sb2S3 thin films | 1 | Contradicted | Cosmetic | High |
| C-01 | With an increase in SSD, the absorption edge of the thin films shif… | 1 | Partially Supported | Minor | Medium |
| C-02 | The estimated Eg values were found to increase gradually with incre… | 2 | Partially Supported | Major | Medium |
| C-03 | Optical analysis revealed a marginal variation in the optical band… | 1 | Supported | none | Medium |
| C-04 | This increase may be attributed to the quantum confinement effect a… | 2 | Unsupported | Minor | High |
| C-05 | the film thickness, determined using the envelope method, decreased… | 2 | Partially Supported | Major | Medium |
| C-06 | The refractive index (n) of the thin films was determined using Eq.… | 1 | Unsupported | Major | Medium |
| C-07 | The calculated values of α were found to be in the range of 10⁴–10⁵… | 1 | Partially Supported | Minor | Medium |
| C-08 | For m = 2, the Tauc plots exhibited a distinct linear region near t… | 1 | Partially Supported | Minor | Medium |
| C-09 | The optical band gap energies of CdTe and CdSe were found to be bel… | 1 | Supported | none | High |
| C-10 | The deposited films exhibited strong optical absorption in the visi… | 1 | Partially Supported | Minor | High |
| C-11 | The films exhibited relatively low optical transmittance, which is… | 1 | Partially Supported | Minor | Medium |
| C-12 | Absorbance versus wavelength spectra of (a) CdTe, (b) CdSe and (c)… | 1 | Contradicted | Cosmetic | High |
| D-01 | All the investigated thin films exhibited a linear I−V response, in… | 1 | Supported | none | Medium |
| D-02 | This linearity suggests a negligible Schottky barrier at the interf… | 1 | Unsupported | Minor | Medium |
| D-03 | The resistivities of all the investigated thin films were found to… | 1 | Partially Supported | Minor | Medium |
| D-04 | Electrical characterization confirmed the semiconducting nature of… | 1 | Partially Supported | Minor | Medium |
| D-05 | sample D3 exhibits the highest electrical conductivity, whereas sam… | 1 | Supported | none | High |
| D-06 | These results indicate that the electrical conductivity of the thin… | 2 | Partially Supported | Major | Medium |
| E-01 | the results demonstrate that the optical and electrical properties… | 2 | Partially Supported | Major | Medium |
| E-02 | The relatively low band gap energies and high absorption coefficien… | 2 | Partially Supported | Major | Medium |
| E-03 | in addition to the well established CdTe absorber, CdSe thin films… | 2 | Partially Supported | Major | Medium |
| E-04 | In our previous study, we fabricated CdSe-based TFSCs and obtained… | 1 | Unsupported | Minor | High |
| E-05 | with reported PCEs reaching approximately 10.75% | 1 | Unsupported | Minor | High |

Counts: 9 Supported, 16 Partially Supported, 5 Unsupported, 4 Contradicted, 0 Cannot Evaluate. Severities: 9 Major, 13 Minor, 3 Cosmetic, 0 Critical.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | O. I. Olusola et al., Development of CdSe thin films for application in electronic devices, J. Mater. Sci.: Ma… | metadata | unverified |
| C-002 | X. Liu et al., Grain Engineering of Sb2S3 Thin Films to Enable Efficient Planar Solar Cells with High Open-Cir… | abstract | confirmed |
| C-003 | P. Makuła, M. Pacia, W. Macyk, How To Correctly Determine the Band Gap Energy of Modified Semiconductor Photoc… | metadata | unverified |
| C-004 | J. I. Langford, A. J. C. Wilson, Scherrer after sixty years: a survey and some new results in the determinatio… | metadata | unverified |
| C-005 | F. M. Smits, Measurement of sheet resistivities with the four-point probe, Bell Syst. Tech. J. 37, 711 (1958) | metadata | unverified |
| C-006 | A. Ahmed et al., Recent advances in 2D transition metal dichalcogenide-based photodetectors: a review, Nanosca… | abstract | confirmed |
| C-007 | Retraction: Recent advances in 2D transition metal dichalcogenide-based photodetectors: a review, Nanoscale 18… | abstract | confirmed |
| C-008 | A. S. Hassanien et al., Study of optical properties of thermally evaporated ZnSe thin films annealed at differ… | metadata | unverified |
| C-009 | R. Swanepoel, Determination of the thickness and optical constants of amorphous silicon, J. Phys. E: Sci. Inst… | metadata | unverified |
| C-010 | P. P. Moya et al., Unlocking the potential of carrier-selective contacts: Key insights for designing c-Si sola… | metadata | unverified |
| C-011 | K. Yamamoto et al., High-efficiency heterojunction crystalline Si solar cells, Jpn. J. Appl. Phys. 57, 08RB20 … | abstract | confirmed |
| C-012 | L. Zhao et al., Growth and Device Application of CdSe Nanostructures, Adv. Funct. Mater. 22, 1551 (2012) | abstract | confirmed |
| C-013 | P. Myagmarsereejid et al., Doping Strategies in Sb2S3 Thin Films for Solar Cells, Small 17, 2100241 (2021) | abstract | confirmed |
| C-014 | R. Parize et al., In situ analysis of the crystallization process of Sb2S3 thin films by Raman scattering and … | metadata | unverified |
| C-015 | A. M. Salem et al., Structure and optical properties of chemically deposited Sb2S3 thin films, J. Phys. D: App… | metadata | unverified |
| C-016 | X. Wu et al., High-efficiency polycrystalline CdTe thin-film solar cells, Sol. Energy 77, 803 (2004) | metadata | unverified |
| C-017 | K. Li et al., Rapid thermal evaporation for cadmium selenide thin-film solar cells, Front. Optoelectron. 14, 4… | metadata | unverified |

## Appendix C: Limits of this review

- Publisher pages and full texts were not reachable from the review's network; every outside source was read at record level through Crossref, with the abstract also read for [2], [3], [5] and [7], the first abstract sentence for [11], and the notice record for the retraction. The stated reason of the retraction was not reached.
- The ad hoc benchmarks (C-003, C-004, C-005, C-009) were not opened, so the ad hoc checklist items are unverified judgements.
- Statements recalled from the field and used only as context are marked "recollection" in the scrutiny files (bulk gaps, Bohr radii, XRD line positions, densities); no verdict rests on them.
- Values read from plots (Figs. 3, 4, 6, 8) carry the uncertainty stated where used (about ±10–20 %).
- The mass-balance bound in I-1 assumes the 0.1 g charge, a small cosine-law source, normal incidence, unit sticking, handbook densities (recalled) and a 5 × 2.5 cm slide (reading "cm" as mm); a different charge or geometry would change the factor, not the existence of a thickness question.
- No supplementary material or data was supplied or referred to; no code or raw data is available.
