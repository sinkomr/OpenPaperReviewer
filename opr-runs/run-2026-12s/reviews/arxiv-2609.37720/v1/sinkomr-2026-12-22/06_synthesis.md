# Review of "Pronounced Site Preference in Cr-Doped Mn-Based M-Type Hexaferrites and Its Chemical Origins"

| | |
|---|---|
| Paper | arXiv:2609.37720v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Cr substitution in the Mn-based M-type hexaferrite KSb3Mn9O19 and claims that Cr3+ strongly prefers the Kagome site, that Mn vacancies and Mn3+/Sb3+ mixing develop on neighbouring sites, that crystal field, bonding and strain explain this, and that a spin glass appears at 25 % Cr. A systematic lattice contraction and refined electron-density deficits on two neighbouring sites are established. A Kagome preference is plausible but not quantified. The spin-glass state is not demonstrated by either the AC susceptibility or the heat capacity. The most far-reaching problem is that the Sb-O distances indicate Sb5+ rather than Sb3+, and the refined formulas, with full oxygen, are not charge neutral with all cations 3+. Sb5+ would imply Mn2+ on some sites, which changes the chemical argument.

**In plain language.** The authors replaced some manganese with chromium in a layered oxide and asked where the chromium goes. It probably goes mainly to one particular kind of position, but how strongly was not measured. The assumed electric charges of the atoms do not add up. The claimed glass-like magnetic state is not visible in the data shown.

## 2. What the paper establishes

- A series of hexaferrite samples with the expected structure; the a lattice parameter shrinks with nominal Cr content in both powder and single-crystal data (A-02).
- Single-crystal refinements on six compositions, with tables of coordinates and occupancies that reproduce the quoted bond lengths when recomputed (B-01 in part).
- The quoted d3 crystal-field stabilisation energies (C-02).
- Qualitatively similar magnetisation curves across the series (D-01) and no sharp heat-capacity anomaly (E-01).
- The priority statement matches the cited parent paper (F-01).
- Atomic-resolution STEM-EDS on two areas, with the paper stating openly that it cannot be definitive on the Cr site.

## 3. Main problems

### 3.1 Critical

#### I-1: The spin glass at 25 % Cr is not demonstrated (D-06, E-04)

The only direct evidence is a drawn arrow over broad AC maxima (Fig. 4e). Read from the figure, the maxima lie between about 12.2 and 12.6 K with point spacing of about 0.4 K and a noisy lowest-frequency trace; Fig. S4c shows no resolvable movement and resembles the 10 % and 16.7 % panels, which are called frequency independent. A canonical spin glass could shift by as little as about 0.1 K over two decades [C-006]; the highest-frequency apex may sit up to 0.3 to 0.4 K above the lowest, which would be spin-glass-like if real. The data as plotted neither show nor exclude one. The heat capacity has the same broad maximum in all samples, and the entropy at 25 % (about 4.05 J/mol/K) is higher than at 3.33 and 6.67 % (about 3.6 and 3.4), so its "drop" is no signature of a glass (Fig. 5c). Fitted freezing temperatures against frequency, χ'', and a memory or ageing test would settle it.

### 3.2 Major

#### I-2: The 3+ valences are inconsistent with the refined formulas (B-09, B-08)

With K+, 19 O2- and all of Mn, Cr and Sb as 3+, the refined formulas carry only +35.6 to +36.4 where +38 is needed. About 0.8 to 1.2 oxygen vacancies would close the gap (untested), but would not explain the Sb-O distances. The Sb-O distances (mean 1.97 to 1.99 Å, regular on Sb2) match Sb5+ (about 2.0 Å) and not Sb3+ (about 2.16 Å) [C-002]. The parent paper itself notes the charge imbalance [C-001]; this paper states that XPS "proved" single valence. A single-doublet XPS fit without reference energies does not decide this. Sb5+ with Mn2+ on the tetrahedral and bipyramidal sites would be close to neutral (hypothesis). If so, Cr3+ going to the site that holds Mn3+ follows from charge matching, and the "Mn3+/Sb3+ disorder" is Mn/Sb mixing of other valences. XANES or Mössbauer would settle it.

#### I-3: Cr contents were never reported (A-03)

SEM-EDS is named as used for the K:Sb:Mn:Cr ratio, but no result appears. The argument offered, the high melting point of Cr2O3, does not address the reaction with excess K2CO3 at 1200 °C (atmosphere not stated): high-temperature alkali roasting is how chromate, partly water-soluble Cr(VI), is extracted from chromite ore [C-005], and the samples were washed with water. Whether Cr was lost is unknown (hypothesis). Publishing measured compositions would settle it.

#### I-4: The strength of the Kagome preference is not measured (B-04, B-03)

The Cr line profile (one nominal 10 % lamella) has a modulation of about 0.5 to 1 atomic % with weak maxima near Kagome positions; no Cr site fraction is given. The single-crystal Mn3 occupancies cannot help: with all Cr on Mn3 the expected apparent occupancy at 25 % is 0.985, against 0.990 for Cr spread evenly, with an uncertainty of 0.007. Cr on Mn2 is not bounded numerically, although crystal-field theory makes much of it unlikely (B-05, Minor). One argument in the paper's favour that it does not use: the long Mn3-O1 bond shortens steadily across the doped series, from 2.169 to 2.123 Å, as expected for Cr3+ replacing Mn3+ there. Neutron diffraction would quantify the distribution.

#### I-5: Vacancy evolution and its strain explanation (B-07, C-05)

The Mn2 deficit in doped crystals (7 to 14 %) is well above its uncertainty and too large to be Cr. The zero at x = 0 is taken from the parent paper, where Mn occupancies are listed at 1 and only Sb2 is reported as relaxed [C-001], so the onset with doping is not established (C-04, Minor: the growth from 7 to 14 % within the doped series stands without it). A lighter cation, for example Al from the crucibles, is not excluded (hypothesis). The angle-deficit correlation survives without the parent point (R² about 0.90, recomputed), but correlation along one composition axis does not show that distortion creates vacancies. Re-refining the parent with Mn2 free, and measuring composition including Al, would settle the first point.

#### I-6: The mechanism and design principles go beyond the evidence (C-06, C-03, F-02)

Crystal-field theory does favour octahedral Cr3+. The bond-length argument against Sb2 rests on a gap of a few thousandths of an ångström from the quoted Cr-O range, on a site the paper says holds the larger Mn3+. The strain argument concerns vacancies, not where Cr goes. Charge matching is not considered. One host and one dopant with no predictive test do not establish design principles.

## 4. Minor and cosmetic points

- Phase purity rests on visual inspection and Le Bail fits (A-01).
- Cell-parameter agreement cannot validate occupancies (B-02). Mn3 deficits at low x are marginal, and the large Mn1 U33 is not discussed (B-01).
- EDS peak asymmetry is within noise (B-06). The size argument applies only to octahedral Mn3+ (C-01).
- µeff and θCW trends are within fit-method sensitivity; the x = 0 values (about 5.35 µB, -177 K) differ from the parent paper's 4.946 µB and -152 K [C-001] without comment; the fit range is 100-300 K in the text and 200-300 K in the caption (D-02, D-03, D-04).
- AC amplitude depends on frequency in all three samples, so "no frequency-dependent behavior" should refer to peak position (D-05).
- Heat capacity does not exclude magnetic order; the sister compound shows magnetic Bragg peaks without a λ anomaly [C-001] (E-02). The entropy trend depends on an untested single-Debye background (E-03).
- The roughly 43 K feature coincides with the ordering temperature of Mn3O4 (about 42 K) [C-003]; a contribution from it is a hypothesis that Rietveld limits would test.
- Page 5 gives Mn2 six-fold and Mn3 four-fold coordination, opposite to Fig. 1c. The page 8 subheading says Mn2 where Mn3 is meant. Table S1 prints wR2 0.512 for 13.3 %. Appendix A has a placeholder link. References [7]/[31], [15]/[33] and [25]/[32] are duplicates. Reference [26], an ultracold-atom study, does not support a statement about cation disorder [C-004].
- No data or code availability statement and no CIF deposition numbers.

## 6. References

[40] supports the parent structure, Sb2 mixing and magnetism, and reports no Mn2 vacancy, without reporting a test of Mn occupancy [C-001]. [26] does not support its use [C-004]. The bond-length range from [66]-[68] could not be checked [C-007, C-008, C-009]. Other references were not read.

## 7. Methods

Charge balance and bond lengths were recomputed from Tables S2 and S4; bond lengths agree with Table 1, and, with full oxygen, the charge does not balance for all 3+. The XRD contrast between Cr and Mn is too small to assign sites. EDS quantification is not described. Curie-Weiss, Debye-subtraction and AC analyses lack uncertainties.

## 8. What would settle the open questions

Smallest set for the Critical finding:
1. Freezing temperature against frequency from χ' and χ'' for 10, 16.7 and 25 %, with a memory or ageing test at 25 %.

Then, most decisive first:

2. Measured compositions (ICP or SEM-EDS) for every sample, including Al.
3. Neutron powder diffraction for the Cr/Mn distribution and Mn occupancies, with the parent refined the same way.
4. Mn and Sb XANES, or 121Sb Mössbauer.
5. Rietveld phase fractions.
6. Curie-Weiss range tests and a non-magnetic heat-capacity reference.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: pronounced Cr3+ preference for the Kagome site | established in part |
| B-07: evolution of Mn vacancies | established in part |
| B-08: Mn3+/Sb3+ disorder | established in part |
| C-06: crystal field, bonding and strain govern selectivity | established in part |
| D-01: similar magnetic behaviour | established |
| D-06: spin glass at the highest Cr content | not established |
| E-04: heat capacity supports the spin glass | not established |
| F-02: chemical picture and design principles | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | phase purity | 1 | Partially Supported | Minor | Medium |
| A-02 | contraction shows incorporation | 1 | Supported | none | Medium |
| A-03 | Cr content equals loading | 2 | Unsupported | Major | High |
| B-01 | refined deficits | 2 | Partially Supported | Minor | Medium |
| B-02 | cells validate refinement | 1 | Unsupported | Minor | High |
| B-03 | Cr on Mn3, XRD agrees | 2 | Partially Supported | Major | High |
| B-04 | pronounced Kagome preference | 2 | Partially Supported | Major | Medium |
| B-05 | little Cr on Mn2 | 2 | Partially Supported | Minor | Medium |
| B-06 | EDS asymmetry shows vacancies | 2 | Unsupported | Minor | Medium |
| B-07 | Mn vacancies evolve | 2 | Partially Supported | Major | Medium |
| B-08 | Mn3+/Sb3+ disorder | 2 | Partially Supported | Major | Medium |
| B-09 | XPS proves single 3+ valence | 2 | Contradicted | Major | High |
| C-01 | size does not explain preference | 1 | Partially Supported | Minor | Medium |
| C-02 | CFSE values | 1 | Supported | none | High |
| C-03 | bond lengths exclude Cr from Sb2 | 2 | Unsupported | Major | High |
| C-04 | no Mn2 vacancy in parent | 2 | Partially Supported | Minor | Medium |
| C-05 | strain creates vacancies | 2 | Unsupported | Major | High |
| C-06 | three factors govern selectivity | 2 | Partially Supported | Major | High |
| D-01 | similar magnetism | 1 | Supported | none | Medium |
| D-02 | µeff falls with Cr | 2 | Unsupported | Minor | High |
| D-03 | θCW follows Mn3-Mn3 distance | 2 | Unsupported | Minor | High |
| D-04 | Mn on Sb2 explains θCW jump | 2 | Unsupported | Minor | High |
| D-05 | no frequency dependence at 10, 16.7 % | 1 | Partially Supported | Minor | High |
| D-06 | spin glass at 25 % | 2 | Unsupported | Critical | Medium |
| E-01 | no λ anomaly | 1 | Supported | none | Medium |
| E-02 | heat capacity excludes ordering | 2 | Unsupported | Minor | High |
| E-03 | entropy trend | 2 | Unsupported | Minor | Medium |
| E-04 | heat capacity supports spin glass | 2 | Unsupported | Critical | High |
| F-01 | first Mn-based M-type | 1 | Supported | none | Medium |
| F-02 | chemical picture and design principles | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., Adv. Mater. 37, 2417906 (2025) | full_text | corrected |
| C-002 | Shannon radii, as tabulated in pymatgen-core | full_text | confirmed |
| C-003 | Kemei et al., arXiv:1407.2299 | full_text | confirmed |
| C-004 | Struck et al., Science 333, 996 (2011) | abstract | confirmed |
| C-005 | Zhang et al., ACS Omega 5, 19633 (2020) | full_text | corrected |
| C-006 | Bakaimi et al., arXiv:1605.06067 | full_text | confirmed |
| C-007 | Kemei et al., J. Phys.: Condens. Matter 25, 326001 (2013) | abstract | unverified |
| C-008 | Lenaz et al., Phys. Chem. Miner. 31, 633 (2004) | metadata | unverified |
| C-009 | Kochur et al., J. Electron Spectrosc. 195, 208 (2014) | metadata | unverified |
| C-010 | Chen, Bae, Granick, Nature 469, 381 (2011) | metadata | unverified |

## Appendix C: Limits of this review

- Raw data, CIF files and reflection files were not available.
- Values from figures were read from embedded images.
- Refs. [66]-[68] were not verified; Shannon's original paper was not opened (a transcription was used).
- Neutron scattering lengths for Cr and Mn are recalled, not verified.
- No XPS reference database could be opened, so no statement about Sb binding energies rests on an outside source.
- References other than those listed were not read.
