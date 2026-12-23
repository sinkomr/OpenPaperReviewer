# Review of "Pronounced Site Preference in Cr-Doped Mn-Based M-Type Hexaferrites and Its Chemical Origins"

| | |
|---|---|
| Paper | arXiv:2609.37720v1, with its supplementary information |
| Notices on the paper | none found |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50) |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.357 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a Cr-doped series KSb3(Mn1-xCrx)9O19 and concludes that Cr3+ goes preferentially to the Mn3 Kagome site, that doping brings Mn2 vacancies and Mn3+/Sb3+ mixing, that crystal field, bonding and strain explain this, and that a spin glass appears at x = 25%. The structure type, the trend in lattice parameters and a reduced electron density on the Mn2 and Sb2 sites are well supported. The degree of Cr preference is not measured: the paper compares raw Cr signal at positions that also hold the most Mn. The stated valences conflict with the paper's own bond lengths and charge balance, which point to Sb5+ and mixed Mn2+/Mn3+. The mechanism beyond a crystal-field preference, the spin-glass state and the entropy trend are not established. No headline claim fails in every form, so no finding is Critical; all eight headline claims need narrowing. The most important single reason is that no measurement separates Cr from Mn or fixes the composition and valences.

**In plain language.** The authors made a family of crystals in which some manganese is swapped for chromium, and asked where the chromium sits. It probably favours one particular position, but the measurements shown cannot say how strongly. Some stated electrical charges of the atoms do not fit the reported distances between them. The claim of a new "frozen" magnetic state rests on a very small effect.

## 2. What the paper establishes

- The doped samples are predominantly the M-type (magnetoplumbite) structure, with refinements of single crystals at all six doped compositions (A-04).
- The a parameter falls steadily with Cr loading and c falls after a small rise, consistent between powder and single-crystal data (A-02).
- Refinements give less than full scattering on Mn2, Mn3 and Sb2 (A-05), and a Mn content on Sb2 that does not vary monotonically (B-10). The Mn2 deficit is too large to be produced by Cr substitution alone.
- Cr is detected at the Kagome positions in two areas of one x = 10% crystal (B-02).
- The crystal-field stabilization values for a d3 ion in the three coordinations are correct (C-02), and the Mn2–O4 distances are as described (C-08).
- All samples show strong antiferromagnetic interactions, with negative Curie–Weiss temperatures of roughly 160–180 K in size (D-04), and no large heat-capacity ordering anomaly.
- Done well: two EDS areas are compared, the paper states that EDS cannot show sole occupancy and that X-rays cannot separate Cr from Mn, the sample-holder background is subtracted from the susceptibility, and AC data at two other dopings are shown for comparison.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Cr site preference is not quantified (B-01, B-03)

Fig. 2a compares Cr atomic fractions, but the Kagome positions hold 6 of the 9 Mn sites and also show the most Mn. Reviewer digitization gives Cr/(Cr+Mn) of 0.069 and 0.064 at the Kagome lines against 0.054 in both areas at the Mn2 lines: a modest enrichment, which delocalization could have diluted from a stronger one. Mn2 and Sb2 are about 0.05 nm apart along c and cannot be separated, so a missing Cr peak sets no limit. Mn1 is not analysed. Octahedral preference of Cr3+ in an M-type ferrite is known from neutron work [C-006], so the direction is plausible. Neutron refinement, with Cr and Mn scattering lengths of opposite sign [C-013], would settle it.

#### I-2: The Mn3+ and Sb3+ labels conflict with the paper's own structure (B-12, B-08)

From the Table S2 coordinates the bond-valence sums are about 5 on both Sb sites, about 1.8–2.0 on Mn1 and Mn2, and 2.6–3.0 on Mn3 [C-002][C-003]. Sb–O near 1.98 Å matches Sb5+, not Sb3+ [C-004]. With the refined occupancies an all-3+ formula misses neutrality by 1.6–2.4 charges, a point the parent study had raised [C-001]. μeff of 5.2–5.4 μB also exceeds the Mn3+ spin-only value. One-component XPS fits do not decide this. The Sb/Mn mixing itself stands; the valences should be re-determined by Sb Mössbauer or XAS and Mn XAS.

#### I-3: Composition is unmeasured and the Mn2 vacancies are not identified (A-03, B-05)

The Cr content is taken as nominal on the strength of the melting point of Cr2O3; SEM-EDS is described but not reported. The Mn2 scattering deficit (7–14%) is robust within the refinement, but without composition or neutron data it is not shown to be vacancies, and the bond lengths indicate the site holds Mn2+, not Mn3+. Measure the composition of the refined crystals.

#### I-4: The proposed mechanism goes beyond its support (C-03, C-04, C-07)

The crystal-field estimate is sound. The bond-length argument against Cr on Sb2 turns on a few thousandths of an ångström, while the paper places the larger Mn3+ on the same site; charge mismatch with Sb5+ is not considered. One of the three cited spinel papers was read and gives no Cr–O range [C-007]; the other two were not accessible. The correlation in Fig. 3c, even where it holds, does not show that distortion causes vacancies. Calculated site and vacancy energies would test the mechanism.

#### I-5: Phase purity and the magnetic comparison are not secured (A-01, D-01, D-02, D-10)

Purity is judged from laboratory patterns by eye. Ferrimagnetic Mn3O4 orders at 41.9 K [C-008], close to the ~40–45 K features, and is not excluded quantitatively. The x = 0 data here differ from the published parent (θCW about −177 against −152 K; remanence about 0.55 against 0.22 μB/f.u.) [C-001], and their preparation is not described. Loop sizes vary erratically with x, and Fig. 4a plots x = 0 at one third scale: its step near 40 K is at least 2.5 times any doped one. A missing λ peak in offset heat-capacity curves does not exclude canted or ferrimagnetic order. The series shows the same kinds of features as the parent, not the same magnitudes; the origin of the features needs phase quantification and neutron data.

#### I-6: A doping-induced spin glass is not established (D-12, E-03)

The only signature is a shift of the ~12 K AC peak at 25% of roughly 0.14–0.4 K over two decades in frequency, comparable to the 0.4 K point spacing; 16.7% moves about 0.1 K. No peak temperatures, χ″, field-cooled splitting or aging data are given. A review of the field names four basic experimental properties for characterizing a canonical spin glass [C-010]; a lower magnetic entropy alone is, in this reviewer's judgement, not a test. A glassy component remains possible. Fine-step AC data with fitted Tf(f) and memory or aging tests would decide.

#### I-7: The magnetic-entropy trend rests on inconsistent heat capacities (E-02)

Total Cp at 100 K, read from Fig. 5a, runs from about 206 to 381 J/mol/K across near-identical compounds. The parent study's K and Rb compounds both give about 285 J/mol/K [C-001], as does x = 0 here. The extracted entropy follows the total (r = 0.85). Re-measurement with verified masses and a common lattice reference is needed.

#### I-8: Family-wide and design-principle conclusions exceed one series (F-02, F-03)

One substituent in one host, one refinement per composition, and Sb2 mixing that is present without Cr do not show that substitution induces coupled disorder, or give a tested design rule. The results are consistent with the known octahedral preference of Cr3+ [C-006].

## 4. Minor and cosmetic points

- Mn2 occupancy at x = 6.67%: 88% in Table 2 and Fig. 2b, 90.4% in Tables S2 and S4 (B-07).
- "Mn2–O1 exhibits a reduced bond length": Table 1 shows it lengthening (C-05).
- The linearity in Fig. 3c leans on the undoped point: R² is 0.98 as plotted and 0.90 without it (0.93 and 0.68 with the SI's 9.6% at x = 6.67%) (C-06).
- Hysteresis matches the parent only qualitatively; the x = 0 remanence here is about 2.5 times the published one (D-09).
- The Cr/Mn scattering ratio cannot validate the Mn3 deficits, which are about twice what Cr alone could give (B-04).
- EDS peak asymmetry and the Mn peak on Sb2 are not separable from noise and overlap (B-06, B-09).
- The site formula uses x over 6 Mn, the series over 9 (B-11).
- Size arguments use Mn3+ where the competing sites hold other ions (C-01).
- The order of exchange interactions is only partly as in the source (D-05).
- The μeff trend, the Mn3–Mn3 distance argument, spin tilting and the Sb2 link to θCW are not shown (D-03, D-06, D-07, D-08).
- AC peak positions at 10 and 16.7% do not move within reading precision, but the amplitude changes at 9984 Hz (D-11).
- Absence of a λ anomaly supports only no large ordering (E-01).
- The parent is not as free of disorder as the introduction implies (F-01).
- Wording and labels: Mn2 and Mn3 coordination numbers swapped (p. 6); a heading says Mn2 site for Mn3 (p. 8); fit window 100–300 K in text and 200–300 K in caption; wR2 "0.512"; unit labels in Figs. 4a and 4d; supplementary link "xxxxxxx"; duplicate references [7]/[31], [15]/[33], [25]/[32]; [26] concerns cold atoms, not cation disorder [C-011]; [54] is an absorption-correction method cited for structure solution [C-012].

## 6. References

- [40], the parent study, supports the qualitative statements in part; it also flags the charge imbalance and gives magnetization and heat-capacity values that differ from, or constrain, this paper's (C-001).
- [67] gives spinel structures consistent with a Cr–O length near 1.99 Å but no range (supports in part).
- [66] and [68] could not be accessed beyond their records.
- Uncited but directly relevant: neutron, Mössbauer and magnetization work on Cr3+ siting in SrFe12−xCrxO19 [C-006].

## 7. Methods

Single-crystal refinement is adequate for structure type, lattice constants and total site scattering, not for telling Cr, Mn, Al and vacancies apart. STEM-EDS is qualitative as analysed. Valences rest on XPS alone and conflict with crystal chemistry. Magnetometry lacks uncertainties and one stated fit window; the spin-glass tests are minimal. Heat-capacity totals are inconsistent across the series. Values disagree between text, figures and SI in several places. No CIFs or raw data are provided.

## 8. What would settle the open questions

The first three form the smallest set that would resolve most Major findings.

1. Measured composition of every sample and refined crystal, and Rietveld phase fractions.
2. Neutron powder diffraction on doped compositions, for Cr/Mn/vacancy occupancies and magnetic order.
3. Sb Mössbauer or XAS and Mn XAS for the valences, with a charge-balanced formula.
4. Fine-step AC χ′ and χ″ with Tf(f) fits and aging or memory tests at 0, 16.7 and 25%.
5. Repeated heat capacity with verified masses and a common lattice reference.
6. Density-functional site-substitution and vacancy energies.
7. Deposited CIFs and raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Cr3+ prefers the Kagome sublattice | established in part |
| B-05: missing Mn3+ ions on Mn2 | established in part |
| B-08: Mn vacancies and Mn3+/Sb3+ disorder | established in part |
| C-03: crystal field, bonding and strain govern selectivity | established in part |
| D-01: magnetism similar to the parent | established in part |
| D-12: doping-induced spin glass at 25% | established in part |
| F-02: chemical picture and coupled redistribution | established in part |
| F-03: design principles | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High phase purity | 1 | Partially Supported | Major | Medium |
| A-02 | Lattice-parameter trends | 1 | Supported | none | High |
| A-03 | Cr content equals loading | 1 | Unsupported | Major | High |
| A-04 | M-type structure | 1 | Supported | none | High |
| A-05 | Sites below full occupancy | 1 | Supported | none | Medium |
| B-01 | Kagome preference | 2 | Partially Supported | Major | Medium |
| B-02 | Cr peaks at Kagome positions | 1 | Supported | none | Medium |
| B-03 | Cr absent from Sb2 and Mn2 | 2 | Unsupported | Major | High |
| B-04 | Scattering ratio validates vacancies | 1 | Unsupported | Minor | High |
| B-05 | Mn3+ vacancies on Mn2 | 2 | Partially Supported | Major | Medium |
| B-06 | Uneven EDS peaks show vacancies | 2 | Unsupported | Minor | High |
| B-07 | Monotonic Mn2 occupancy plot | 1 | Partially Supported | Minor | High |
| B-08 | Vacancies and Mn/Sb disorder | 2 | Partially Supported | Major | Medium |
| B-09 | EDS shows Mn on Sb2 | 2 | Unsupported | Minor | Medium |
| B-10 | Non-monotonic Mn on Sb2 | 1 | Supported | none | Medium |
| B-11 | Site-specific formula | 1 | Partially Supported | Minor | High |
| B-12 | XPS proves Mn3+ and Sb3+ | 2 | Contradicted | Major | High |
| C-01 | Size does not explain preference | 1 | Partially Supported | Minor | Medium |
| C-02 | Crystal-field values | 1 | Supported | none | High |
| C-03 | Three factors govern selectivity | 2 | Partially Supported | Major | Medium |
| C-04 | Bond length excludes Sb2 | 2 | Unsupported | Major | High |
| C-05 | Mn2–O1 shortens | 1 | Contradicted | Minor | High |
| C-08 | Mn2–O4 behaviour | 1 | Supported | none | High |
| C-06 | Linear distortion–vacancy relation | 2 | Partially Supported | Minor | High |
| C-07 | Distortion causes vacancies | 2 | Unsupported | Major | High |
| D-01 | Magnetism like the parent | 1 | Partially Supported | Major | Medium |
| D-02 | Anomalies from short-range order | 2 | Unsupported | Major | Medium |
| D-03 | μeff falls with Cr | 1 | Unsupported | Minor | Medium |
| D-04 | Strong antiferromagnetism | 1 | Supported | none | Medium |
| D-05 | Exchange hierarchy | 1 | Partially Supported | Minor | High |
| D-06 | Mn3–Mn3 drop and θCW | 2 | Unsupported | Minor | High |
| D-07 | Spin tilting | 2 | Unsupported | Minor | High |
| D-08 | Mn on Sb2 explains θCW jump | 2 | Unsupported | Minor | High |
| D-09 | Hysteresis consistent with parent | 1 | Partially Supported | Minor | Medium |
| D-10 | Cp excludes canted or ferrimagnetic order | 2 | Unsupported | Major | High |
| D-11 | No frequency shift at 10 and 16.7% | 1 | Partially Supported | Minor | Medium |
| D-12 | Spin glass at 25% | 2 | Partially Supported | Major | Medium |
| E-01 | No λ anomaly, no long-range order | 1 | Partially Supported | Minor | High |
| E-02 | Entropy trend | 2 | Unsupported | Major | High |
| E-03 | Cp supports spin glass | 2 | Unsupported | Major | High |
| F-01 | Description of the parent | 1 | Partially Supported | Minor | High |
| F-02 | Chemical picture, coupled redistribution | 2 | Partially Supported | Major | Medium |
| F-03 | Design principles | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., parent study (preprint arXiv:2412.05944) | full text | confirmed |
| C-002 | Mills et al. 2009, Sb bond-valence parameters | abstract | confirmed |
| C-003 | cctbx bond-valence parameter table | full text | confirmed |
| C-004 | Shannon radii as tabulated in pymatgen | full text | confirmed |
| C-005 | Shannon & Prewitt 1970 (paper ref. 65) | metadata | unverified |
| C-006 | Obradors et al. 1984, Cr siting in SrFe12−xCrxO19 | abstract | confirmed |
| C-007 | Kemei et al. 2013 (paper ref. 67) | full text | confirmed |
| C-008 | Dwight & Menyuk 1960, Mn3O4 | abstract | confirmed |
| C-009 | Kothleitner et al. 2014, quantitative atomic-resolution EDS | abstract | confirmed |
| C-010 | Mydosh 2015, spin glasses | abstract | corrected |
| C-011 | Struck et al. 2011 (paper ref. 26) | abstract | confirmed |
| C-012 | Walker & Stuart 1983 (paper ref. 54) | abstract | confirmed |
| C-013 | Neutron scattering lengths as tabulated in pymatgen | full text | confirmed |
| C-014 | Lenaz et al. 2004 (paper ref. 66) | metadata | unverified |
| C-015 | Kochur et al. 2014 (paper ref. 68) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data, CIFs or EDS spectrum images were available. EDS fractions, AC peak positions, heat capacities and loop values were digitized from embedded figure images and carry reading errors.
- The parent study was read as its arXiv preprint; the published version was not opened.
- References [65], [66] and [68] were not read beyond their records; [44] was not found as cited. Most background references were checked for existence only.
- Several sources were read as abstracts only (Appendix B). Some publisher and encyclopedia sites were blocked.
- Bond-valence sums, radius comparisons, scattering estimates, digitizations and refits are reviewer calculations, not reproduced refinements.
- No person has checked this review.
