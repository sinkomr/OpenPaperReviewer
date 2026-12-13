# Review of "Exceptionally low thermal conductivity of ultrathin amorphous SrTiO3 films on Si substrate"

| | |
|---|---|
| Paper | arXiv:2612.06908, version v1 (4 Dec 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), skill, unmodified |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It is a draft for a qualified person to check.

Citation verification is partial: 11 of the 15 outside sources the review uses were opened (6 in full text, 5 at abstract level); 4 remain unverified (C-011, C-013, C-014, C-015) and nothing negative rests on them. The paper's Supplementary Information (S1–S5, Table S2) was not available ("available upon request").

## 1. Summary

The paper measures, by time-domain thermoreflectance, six MBE-grown SrTiO3 films (2, 4 and 8 nm; crystalline and amorphous) between Pt and Si, and extracts film conductivities from the change in total interface resistance with thickness. The measurements themselves are internally consistent (frequency-independent Geff, Fig. 2), the crystalline-film value of about 2 W m−1 K−1 is reproduced from a three-point fit (C-02), and the κmin and κdiff values are internally consistent (D-01, D-04). The headline result, an amorphous-film conductivity of 0.26 W m−1 K−1 lying well below both minimum-conductivity models (C-05, D-05), holds only in a narrower form: it comes from a straight line through two samples (2 and 4 nm), with nominal thicknesses, no uncertainty, and the untested assumption that both samples have identical interface resistance. The most important reason is that an interface-resistance difference of about 4–5 m2 K GW−1 between the two films, smaller than the difference the paper itself infers between amorphous and crystalline interfaces, would bring the value up to the model limits. The claims about the substrate's apparent conductivity rest largely on one anomalous sample and on differences near the error bars (F-02).

**In plain language.** The authors measured how well heat crosses very thin layers of crystalline and glassy SrTiO3 on silicon. For the glassy material they report a conductivity so low that it would be below two standard theoretical floors. That number, however, comes from comparing just two samples and assuming everything except the layer thickness is the same in both; small, unmeasured differences between the samples could account for much of the effect. The result is interesting but needs more samples, measured thicknesses and error bars before it can be taken as a property of amorphous SrTiO3.

## 2. What the paper establishes

- The TDTR data are self-consistent: Geff is independent of modulation frequency for every sample (B-01, B-02) and the Geff–κapp fit correlation is checked and the problem sample named (B-05, though the analysis is in the missing SI). Using five modulation frequencies is good practice.
- Geff at 2 nm is the same for both phases and falls faster with thickness for the amorphous films (B-02, B-03); the rise of 1/Geff with thickness shows a film contribution (C-01).
- The crystalline films have an effective conductivity of about 2 W m−1 K−1 (C-02, reproduced from Fig. 3a, roughly ±20% by this review's estimate).
- The thin-film lumping is justified because the films are far thinner than the thermal penetration depth (B-04).
- κmin = 0.94 and κdiff = 0.59 W m−1 K−1 follow from the stated formulas and density (D-01, D-04), and the comparison with κmin is insensitive to the unexplained 0.7 velocity factor (D-03).
- κapp of Si is below the bulk value for every sample and drops strongly with frequency for the 8 nm amorphous-recipe film (F-01, F-02); it shows no relation to Geff (F-04).
- Cited values for a-GeTe, a-Sb2Te3, the linear thickness dependence in a-Si/a-Ge, sub-CWP a-Si and the authors' BTE result are cited correctly (C-08, C-10, E-04, F-07).
- The growth procedure is described in enough detail to repeat (Topic 3), the exclusion of the 8 nm film is disclosed (A-02), and the paper is open that anharmonicity was not examined (E-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**3.2.1 The amorphous-film conductivity rests on two samples and an untested equal-interface assumption (C-05, D-05, C-09).** κ(a-SrTiO3) = 0.26 W m−1 K−1 is the inverse slope of a line through the 2 and 4 nm films only (Fig. 3a; Sec. 2.3). This review reproduced it (0.265 W m−1 K−1) and estimated its sensitivity: Geff error bars alone give ±0.04; a ±0.5 nm thickness error gives 0.20–0.33; and an interface-resistance difference of 4.1 or 5.4 m2 K GW−1 between the two films would raise it to κdiff or κmin. The films are separately grown, the 1–2 nm interlayer thickness per sample is not reported (A-03), thicknesses are nominal (P-25), and the only third amorphous-recipe film deviates strongly and is excluded as partially crystalline (A-02). Two points cannot show the "nearly linear thickness dependence" the paper invokes (C-09); comparable studies use many thicknesses [C-001]. A value 3.6 times below κmin is a tier-3 claim, and the evidence does not exclude the ordinary explanation (P-10). What is established is the narrower statement: if the two films have identical interfaces and nominal thicknesses, their resistance difference corresponds to about 0.26 W m−1 K−1. What would resolve it: at least four fully amorphous thicknesses with replicates, measured layer and interlayer thicknesses, and a fitted uncertainty.

**3.2.2 The doubled zero-thickness conductance of amorphous films is an extrapolation (C-06).** At 2 nm the measured Geff of the two phases are equal (≈68 vs ≈70 MW m−2 K−1, Fig. 2c–d). The factor of two in Gd=0 (Fig. 3b) appears only when the steeper amorphous line is extrapolated to zero, and its intercept is fully anti-correlated with the slope in 3.2.1. The conclusion that amorphous SrTiO3 has a "higher interfacial thermal conductance" therefore stands only within the fit's assumptions, and the mechanism offered for it (E-01) is untested.

**3.2.3 Substrate κapp differences are mostly near the error bars (F-02).** Apart from the 8 nm amorphous-recipe film, sample-to-sample differences in κapp (≤10 W m−1 K−1) are about one per-point error bar (Fig. 4a–b); the 2 nm crystalline film's lower value does exceed the frequency-to-frequency scatter, but between-sample systematic error is not assessed. Spot sizes and repeat-measurement scatter are not reported, although TDTR κapp of Si is known to depend on spot size and on the interface [C-008], a work the paper does not cite. The 8 nm film's low κapp coincides with a −0.8 Geff–κapp fit correlation (B-05, F-08). The narrower established statement is that κapp is below bulk for all samples, markedly lower for the 8 nm amorphous-recipe film and somewhat lower for the 2 nm crystalline film.

**3.2.4 Structure of the 2 nm films not shown (A-01).** The crystalline/amorphous assignment is shown for the 4 nm pair only (Fig. 1b); the 2 nm films, on which κ(a) equally depends, are in the missing SI S1.

## 4. Minor and cosmetic points

- C-03 (Cosmetic): the bulk SrTiO3 value (~11.5 W m−1 K−1) is cited to a paper on silicon (ref. 20, abstract read [C-007]).
- C-04: attributing the crystalline-film reduction to boundary scattering is untested, and sits awkwardly with the thickness-independent κ the fit assumes; defect and stoichiometry alternatives are not excluded.
- B-01: frequency independence shows self-consistency, not accuracy against fixed inputs (spot size, Pt thickness, heat capacities), which are not reported.
- B-04: the quoted penetration depths (49, 17 nm) are not reproducible from the stated parameters with the standard definition [C-009]; the criterion holds anyway.
- C-08: both comparison materials (0.20, 0.23) are lower than 0.26, so "comparable" rather than "among the lowest" is what is shown.
- D-03: the 0.7 sound-velocity factor has no stated basis (without effect on the conclusion).
- E-02, E-05: the anharmonicity mechanism is a hypothesis the paper says it did not examine; "nanoscale confinement" conflicts with the paper's own assumption that quasi-ballistic effects are negligible.
- F-03, F-06, F-08: the attributions of κapp changes to the overlayer, to spectral transmission and to localized modes are plausible but untested; no bare-Si reference.
- G-01, G-02: implications are reasonable in general but depend on the points above.
- A-02–A-05, B-05, C-07, D-02, D-06, E-03, F-05: cannot be evaluated (missing SI or unreachable sources).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

All 35 reference records match (verify_citations.py); ref. 23 carries a publisher's note. Deep-dives (04_references/): refs. 21, 22, 26 and 32 support their use; ref. 23 supports in part (a-Si and a-Ge rather than a-SrTiO3, and with many more thicknesses than used here). Could not access beyond the record or abstract: refs. 3, 12, 25, 29 (record only) and 11, 16, 20, 24 (abstract only, which did not contain the specific values cited). Ref. 20, cited for the bulk SrTiO3 value, is about silicon by its abstract. Uncited relevant work: Wilson and Cahill (2014) [C-008] on spot-size and interface dependence of κapp in Si.

## 7. Methods

(05_methods.md.) TDTR at five frequencies with frequency-independent Geff is sound in design; inputs and sensitivity are not disclosed (Topic 1). The thickness-series extraction is the central gap: two amorphous points, nominal thicknesses, no uncertainty (Topic 2). Growth is well described; thickness, composition, density and interlayer per sample are not reported (Topic 3). The minimum-conductivity calculations are reproducible and robust to their assumed inputs (Topic 4). κapp analysis lacks spot sizes, repeat scatter and a reference (Topic 5). One sample per condition and no uncertainties on derived quantities (Topic 6). SI not available (Topic 7).

## 8. What would settle the open questions

1. A thickness series of at least four fully amorphous films (e.g. 2, 3, 4, 6 nm) with replicates, measured film and interlayer thicknesses (TEM/XRR), and κ(a) with a fitted uncertainty (C-05, D-05, C-06, C-09). This single set settles all Major findings on the film.
2. TEM and diffraction of the 2 nm films (A-01) and the SI S1–S5 (A-02–A-05, B-05, D-06).
3. Repeat κapp measurements with stated spot sizes, a Pt/processed-Si reference, and joint Geff–κapp confidence regions (F-02, F-03, F-08).
4. Film density (XRR) and sound velocity (picosecond acoustics) of the amorphous films (D-02, D-03).
5. Temperature-dependent κ or a lattice-dynamics calculation for a-SrTiO3 to test the anharmonicity mechanism (E-02).

No Critical findings, so no minimal set for them is needed.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: κ(c-SrTiO3) ≈ 2 W m−1 K−1 | established |
| C-05: κ(a-SrTiO3) ≈ 0.26 W m−1 K−1 | established in part |
| C-06: Gd=0 of a-SrTiO3 about twice c-SrTiO3 | established in part |
| D-05: a-SrTiO3 below κmin and κdiff | established in part |
| F-02: κapp of Si varies with crystallinity and thickness | established in part |
| F-04: κapp variation does not correlate with Geff | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystalline and amorphous films realized | 1 | Partially Supported | Major | Medium |
| A-02 | 8 nm amorphous-recipe film partially crystalline | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | 1–2 nm interlayer at SrTiO3/Si | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Pt thickness 92 nm for all samples | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | No Pt diffusion into SrTiO3 | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Frequency independence shows robust, reliable measurements | 1 | Partially Supported | Minor | High |
| B-02 | Geff equal at 2 nm and falls with thickness | 1 | Supported | — | High |
| B-03 | Steeper decrease implies lower κ in amorphous phase | 1 | Supported | — | Medium |
| B-04 | Lumped effective-layer criterion | 1 | Partially Supported | Minor | Medium |
| B-05 | Geff and κapp weakly correlated | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Rising 1/Geff shows film contribution | 1 | Supported | — | High |
| C-02 | κ(c-SrTiO3) ≈ 2 W m−1 K−1 | 2 | Supported | — | Medium |
| C-03 | Bulk SrTiO3 κ ≈ 11.5 W m−1 K−1 (ref. 20) | 1 | Unsupported | Cosmetic | Medium |
| C-04 | Reduction explained by boundary scattering | 2 | Unsupported | Minor | Medium |
| C-05 | κ(a-SrTiO3) ≈ 0.26 W m−1 K−1 | 2 | Partially Supported | Major | Medium |
| C-06 | Gd=0 of a-SrTiO3 about twice c-SrTiO3 | 2 | Partially Supported | Major | Medium |
| C-07 | Gd=0 comparable to ALD oxide stacks | 1 | Cannot Evaluate | Minor | Low |
| C-08 | Among the lowest reported for amorphous materials | 2 | Partially Supported | Minor | High |
| C-09 | Nearly linear thickness dependence of a-SrTiO3 resistance | 2 | Unsupported | Minor | High |
| C-10 | Linear behaviour in a-Si and a-Ge down to 3–4 nm (ref. 23) | 1 | Supported | — | High |
| D-01 | κmin = 0.94 W m−1 K−1 | 1 | Supported | — | Medium |
| D-02 | Density ratio 0.75 from ab initio and XRR | 1 | Cannot Evaluate | Minor | Low |
| D-03 | Sound velocity taken as 0.7 of crystal | 1 | Unsupported | Minor | High |
| D-04 | κdiff = 0.59 W m−1 K−1 | 1 | Supported | — | Medium |
| D-05 | a-SrTiO3 below κmin and κdiff | 3 | Partially Supported | Major | Medium |
| D-06 | Other amorphous materials at or above their limits | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | Gd=0 enhancement from bonding and anharmonicity | 2 | Unsupported | Minor | Medium |
| E-02 | Structural changes may cause low κ via anharmonicity | 2 | Unsupported | Minor | High |
| E-03 | Coordination reduced by 49% and 28% (ref. 11) | 1 | Cannot Evaluate | Minor | Low |
| E-04 | Sub-CWP κ in undercoordinated a-Si (ref. 26) | 1 | Supported | — | Medium |
| E-05 | Disorder and confinement strongly suppress transport | 2 | Unsupported | Minor | High |
| F-01 | κapp independent of fEOM except 8 nm a-film | 1 | Supported | — | High |
| F-02 | κapp varies with crystallinity and thickness | 2 | Partially Supported | Major | Medium |
| F-03 | Variation reflects overlying film and interfaces | 2 | Unsupported | Minor | Medium |
| F-04 | κapp does not correlate with Geff | 2 | Supported | — | Medium |
| F-05 | Literature data (ref. 29) show no correlation | 1 | Cannot Evaluate | Minor | Low |
| F-06 | Variation due to spectral phonon transmission | 2 | Unsupported | Minor | Medium |
| F-07 | BTE: low-frequency transmission raises κapp | 2 | Supported | — | High |
| F-08 | 8 nm a-film κapp drop from localized modes | 2 | Unsupported | Minor | Medium |
| G-01 | Relevance to Joule heating in RRAM | 1 | Partially Supported | Minor | Medium |
| G-02 | Spectral characteristics must be considered | 2 | Partially Supported | Minor | Medium |

Totals: 41 claims; 11 Supported, 10 Partially Supported, 10 Unsupported, 0 Contradicted, 10 Cannot Evaluate.
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | W. Peng and R. B. Wilson, Nanoscale laser flash measurements of diffuson transport in amorphous Ge and Si, APL Mater. 10, 041111 (2022) | full_text | confirmed |
| C-002 | K. Ghosh, A. Kusiak, P. Noé, M.-C. Cyrille and J.-L. Battaglia, Thermal conductivity of amorphous and crystalline GeTe thin film at high temperature: Experimental and theoretical study, Phys. Rev. B 101, 214305 (2020) | full_text | confirmed |
| C-003 | Q. Li et al., Temperature dependent thermal conductivity and transition mechanism in amorphous and crystalline Sb2Te3 thin films, Sci. Rep. 7, 13747 (2017) | full_text | confirmed |
| C-004 | D. G. Jeong, T. Tadano and J. S. Lee, Apparent thermal conductivity governed by interface-injected phonon spectra, arXiv:2611.30276 (2026) | full_text | confirmed |
| C-005 | P. Ci et al., Anomalously Low Thermal Conductivity in Undercoordinated Amorphous Silicon, Phys. Rev. Lett. 137, 196302 (2026) | abstract | confirmed |
| C-006 | J. E. Medvedeva et al., Structure and electronic properties of amorphous strontium titanate, Phys. Rev. Materials 6, 075605 (2022) | abstract | confirmed |
| C-007 | C. Jeong, S. Datta and M. Lundstrom, Thermal conductivity of bulk and thin-film silicon: A Landauer approach, J. Appl. Phys. 111, 093708 (2012) | abstract | confirmed |
| C-008 | R. B. Wilson and D. G. Cahill, Anisotropic failure of Fourier theory in time-domain thermoreflectance experiments, Nat. Commun. 5, 5075 (2014) | full_text | confirmed |
| C-009 | D. Zhao, X. Qian, X. Gu, S. A. Jajja and R. Yang, Measurement techniques for thermal conductivity and interfacial thermal conductance of bulk and thin film materials, J. Electron. Packag. 138, 040802 (2016) | full_text | confirmed |
| C-010 | E. A. Scott, J. T. Gaskins, S. W. King and P. E. Hopkins, Thermal conductivity and thermal boundary resistance of atomic layer deposited high-k dielectric aluminum oxide, hafnium oxide, and titanium oxide thin films on silicon, APL Mater. 6, 058302 (2018) | abstract | confirmed |
| C-011 | R. Cheaito et al., Thermal boundary conductance accumulation and interfacial phonon transmission: Measurements and theory, Phys. Rev. B 91, 035432 (2015) | metadata | unverified |
| C-012 | F. Hanzig et al., Crystallization dynamics and interface stability of strontium titanate thin films on silicon, J. Appl. Crystallogr. 48, 393 (2015) | abstract | confirmed |
| C-013 | M. T. Agne, R. Hanus and G. J. Snyder, Minimum thermal conductivity in the context of diffuson-mediated thermal transport, Energy Environ. Sci. 11, 609 (2018) | metadata | unverified |
| C-014 | D. G. Cahill, S. K. Watson and R. O. Pohl, Lower limit to the thermal conductivity of disordered crystals, Phys. Rev. B 46, 6131 (1992) | metadata | unverified |
| C-015 | J. D. Huang, M. H. Kuok, H. S. Lim and S. C. Ng, Velocity angular dispersion of surface and bulk acoustic modes in SrTiO3, J. Appl. Phys. 94, 7341 (2003) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Information S1–S5 and Table S2 were not available (arXiv: "available upon request"); claims resting on them are Cannot Evaluate (A-02–A-05, B-05, D-06) or partly limited (A-01, B-01, B-04, D-01, D-04).
- Not reached beyond the bibliographic record: refs. 3, 12, 25, 29 (publisher sites not reachable, no open copy found). Abstract only: refs. 11, 16, 20, 24 (APS and AIP pages returned browser checks; Purdue and IUCr hosts not reachable from this session).
- No raw data were available; values were read from the figures at screen resolution (±1 unit of the last digit quoted). Sensitivity estimates (C-05, D-05) and the penetration-depth check (B-04) are this review's calculations; the heat capacities and the 0.76 diffuson coefficient used in them are the reviewer's assumptions or recollection, labelled as such.
- The review ran in a single agent (no sub-agent tool was available), so Phase 7 was not done in a fresh context.
