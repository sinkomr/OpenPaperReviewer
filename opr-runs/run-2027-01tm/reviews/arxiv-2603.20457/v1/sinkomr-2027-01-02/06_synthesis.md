# Review of "Spin-reorientation as a switch for electronic topology in van der Waals ferromagnets"

| | |
|---|---|
| Paper | arXiv:2603.20457v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, specific heat, thermopower, magnetoresistance and Hall data on Fe4GeTe2 and argues that the spin-reorientation transition (SRT) near 100 K switches the electronic topology. The raw data show real changes near that temperature: a specific-heat peak, a thermopower slope change, a low-field magnetoresistance maximum, a sign change of the high-field Hall slope and a fall of the anomalous Hall conductivity. The link to topology is not shown. The Hall quantities are taken at fields that hold the magnetization along one axis on both sides of the transition, and the fall in conductivity is not normalised by the magnetization, which drops on warming. Several derived results do not follow from the paper's own numbers: the domain fraction cannot be obtained from the stated equation, the carrier density is off by a factor of about 30, and two panels for the same geometry disagree. Much of the SRT magnetotransport behaviour had been reported for this compound before. The most important reason is that the data shown do not connect the direction of the easy axis to any change in the bands.

**In plain language.** This magnet changes its preferred magnetization direction as it cools, and several electrical properties change at about the same temperature. The paper says this shows the change in direction reshapes the quantum structure of the electrons. The measurements show the changes but do not show that cause, and some of the calculated results are inconsistent with the plotted data.

## 2. What the paper establishes

- Ferromagnetic onset near 270 K (A-02) and c-axis easy direction at low temperature (A-03, D-01).
- A negative Seebeck coefficient with a derivative peak near 104 K (B-01, B-02).
- A low-field maximum in in-plane magnetoresistance at 100–130 K, high-field negative magnetoresistance largest near the transition, and an AMR maximum there (C-01, C-03, C-04, C-05, D-04).
- A maximum in anomalous Hall resistivity at 100 K, a nearly constant anomalous Hall conductivity below it and a drop above it (E-04, E-07, E-08); the conductivity values reproduce from the plotted resistivities.
- A shift of the resistivity anomaly with field (A-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The SRT-to-topology link is not shown (F-02)

Fig. 5a has its knee by about 0.6 T, and R0 and the anomalous Hall resistivity come from the fields above that. There the magnetization follows the field (H∥c, inferred) above and below the transition, so the Hall data do not compare two magnetization directions. No band-level probe, direction-resolved measurement or calculation is offered in this paper. An earlier calculation by the same group [C-001] concerns a rotated magnetization. The discussion says the transport data do not uniquely determine the origin; the title and conclusion do not keep that caution. Moving TSRT (thickness, doping, strain) and seeing the magnetization-normalised step move with it would test the claim.

#### I-2: The domain fraction does not follow from the stated equation (D-03)

Eq. (8) with Fig. 4b gives x = −MRc/(MRab − MRc): −0.13 at 20 K (plotted 0.62), 0.80 at 100 K (0.99), −2.6 at 130 K (0.31), −0.67 at 200 K (0.08). A fraction within 0–1 exists only at 100–120 K. Fig. 4c and the conclusion drawn from it need the inputs and formula actually used.

### 3.2 Major

#### I-3: The easy-axis evidence and its temperature (A-01, D-02)

The H∥c magnetization at 500 Oe (7.0–7.5 emu/g, flat) sits at the demagnetization ceiling for a plate (about 6.9–7.6 emu/g from the paper's Ms and factor, density from [C-001]). The anisotropy energy in Fig. 1e changes sign near 120 K, not 100 K, and peaks at 110 K. The magnetoresistance inequality offered for in-plane alignment holds only at 100–110 K. A narrower statement stands: a transition near 97 K, c-axis easy well below it, in-plane by 150 K [C-005].

#### I-4: Fermi-surface and Berry-curvature interpretations (B-03, F-01, E-06)

The thermopower and AMR anomalies mix scattering and band effects. Above 100 K ρA ∝ ρxx² need not hold, because the resistivity is nearly flat and the magnetization is falling. A rough check with the magnetization in [C-001] suggests that this can cover much of the decline of σA from 110 to 250 K but not its step at 100–110 K, whose origin is untested. Reporting σA/M(T) is the direct test.

#### I-5: The Hall coefficient and what is derived from it (E-01, E-02, E-03)

A linear fit assumes the anomalous term does not vary with field. Magnetoresistance acting on the anomalous term gives, by the reviewer's estimate from plotted values, a slope of about −0.65×10⁻¹⁰ Ω cm/Oe at 100–110 K against R0 of +0.12 and +0.88. Removing it alone would make R0 more positive; the opposite term from M growing with field is not quantified, so R0 there is not isolated. Carrier density in Fig. 5c is about 30 times smaller than 1/(eR0) at every temperature, and its spike is the divergence of 1/R0. Thermopower stays negative where the paper reads hole-like carriers.

#### I-6: The magnetoresistance mechanism is not isolated (C-02)

The low-field enhancement is attributed to canted spins and domains without excluding ordinary anisotropic magnetoresistance; an in-plane field across the current would separate them.

#### I-7: Relation to earlier work (F-04)

A 2024 study of Fe4GeTe2 flakes [C-002] already reported the Hall-coefficient sign change, maximal negative magnetoresistance and anomalous Hall anomaly at the reorientation, and the 2023 study [C-001] the fall of conductivity above it.

## 4. Minor and cosmetic points

- At 100 K and 0.5 T, Fig. 3f gives −0.33 % for field out of plane and Fig. 3d about −1 % (C-06); the sign change survives, the value needs explaining.
- γ = 310 mJ mol⁻¹K⁻² with the stated Debye and Einstein temperatures and a standard 21R lattice gives about 260 J/mol/K at 300 K against about 230 measured, and Cmag goes negative near 275 K (A-07); the transition peak is visible in the raw data.
- No visible dρ/dT feature at 270 K (A-04).
- ρdiff for H∥c at 50 K: Fig. 1c and Fig. 3c disagree (A-06).
- The large-γ correlation statement cites a Fe3GeTe2 study (A-08).
- 1.03 J/cm³ for Fe3GeTe2 not found in the cited main text (A-09).
- Only MRab changes sign near 100 K; MRc near 125 K (D-05).
- Hmax definition unclear (D-06); angular mechanism untested (C-07).
- α ≈ 2 does not separate intrinsic from side jump (E-05).
- "Highest AHC" overstates [C-001] (F-05); ref. [15] is about Fe3GeTe2 (F-06); the NV statement could not be checked (F-07).
- Device outlook not demonstrated (F-03).
- Eq. (2) has the opposite sign convention to Fig. 1e; the text says "95–130 K" where Fig. 3b shows 100–130 K.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[8] supports the reorientation. [28], [30] and [31] support their background use. [19] and [29] support their uses only in part and overlap substantially with the results here. [39] and [15] concern Fe3GeTe2. [42] gives a lower flake value than quoted. [56] and [52] were read only as abstracts.

## 7. Methods

Symmetrization, the shape-anisotropy term, the AMR arithmetic and the conductivity conversion are consistent. Gaps: low-field magnetization not corrected for shape; specific-heat normalisation unstated; Hall fit ignores field dependence of the anomalous term; no crystal identification, data statement or supplement; few uncertainties.

## 8. What would settle the open questions

1. σA/M(T), on samples with shifted TSRT (smallest set for I-1, together with item 2).
2. Tabulated ρab, ρc, ρ0 and the formula behind x(T) (smallest set for I-2).
3. Hall refit with measured ρxx(H) and M(H); two-band analysis.
4. Fig. S1 and Keff(T) in fine steps through 80–140 K.
5. In-plane MR with field across the current; raw curves for Fig. 3d and 3f.
6. Low-temperature C/T versus T².
7. A result-by-result comparison with refs. [19] and [29].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: easy-axis reorientation near 100 K | established in part |
| A-02: ferromagnetic ordering near 270 K | established |
| B-02: dS/dT peak at the SRT | established |
| B-03: anomalies suggest Fermi-surface reconstruction | established in part |
| C-01: low-field MR enhancement near SRT | established |
| C-02: due to canted spins and domains | established in part |
| D-03: rapid change of in-plane domain fraction | contradicted |
| E-01: R0 sign change near TSRT | established in part |
| E-04: anomaly in anomalous Hall resistivity | established |
| F-01: Berry-curvature response modified above TSRT | established in part |
| F-02: easy-axis rotation reorganizes Berry curvature | not established |
| F-04: SRT role largely unexplored | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | easy-axis reorientation near 100 K | 2 | Partially Supported | Major | Medium |
| A-02 | Curie temperature | 1 | Supported |  | High |
| A-03 | c-axis easy at low temperature | 1 | Supported |  | Medium |
| A-04 | two dρ/dT anomalies | 1 | Partially Supported | Minor | High |
| A-05 | field shift of the anomaly | 1 | Supported |  | Medium |
| A-06 | sign of ρdiff below 60 K | 1 | Partially Supported | Minor | Medium |
| A-07 | specific-heat fit and γ | 2 | Unsupported | Minor | Medium |
| A-08 | large γ implies correlations | 2 | Unsupported | Minor | Medium |
| A-09 | anisotropy smaller than Fe3GeTe2 | 1 | Partially Supported | Minor | Medium |
| B-01 | negative S | 1 | Supported |  | High |
| B-02 | dS/dT peak | 2 | Supported |  | High |
| B-03 | Fermi-surface reconstruction | 3 | Partially Supported | Major | Medium |
| C-01 | two-step MR | 2 | Supported |  | High |
| C-02 | attributed to canted spins and domains | 2 | Partially Supported | Major | Medium |
| C-03 | high-field negative MR | 1 | Supported |  | Medium |
| C-04 | only between 100 and 130 K | 1 | Supported |  | High |
| C-05 | negative MR peaks near SRT | 1 | Supported |  | High |
| C-06 | angular sign change | 1 | Contradicted | Minor | High |
| C-07 | angular evolution from canting and domains | 2 | Partially Supported | Minor | Medium |
| D-01 | c axis easy at 20–90 K | 1 | Supported |  | Medium |
| D-02 | in-plane alignment above 90 K | 2 | Contradicted | Major | High |
| D-03 | domain fraction x(T) | 2 | Contradicted | Critical | High |
| D-04 | AMR maximum near 100 K | 1 | Supported |  | High |
| D-05 | MRx sign change near 100 K in both | 1 | Partially Supported | Minor | High |
| D-06 | Hmax trend | 2 | Partially Supported | Minor | Medium |
| E-01 | sign change of R0 | 2 | Partially Supported | Major | Medium |
| E-02 | carrier-type crossover | 2 | Unsupported | Major | Medium |
| E-03 | carrier density anomaly | 3 | Unsupported | Major | High |
| E-04 | anomaly in ρA | 2 | Supported |  | Medium |
| E-05 | α ≈ 2 and Berry phase | 2 | Partially Supported | Minor | High |
| E-06 | breakdown of scaling means topology change | 3 | Unsupported | Major | Medium |
| E-07 | σA constant below TSRT | 1 | Supported |  | High |
| E-08 | drop in σA above TSRT | 2 | Supported |  | Medium |
| F-01 | Berry-curvature response modified above TSRT | 3 | Partially Supported | Major | Medium |
| F-02 | easy-axis rotation reorganizes Berry curvature | 3 | Unsupported | Critical | Medium |
| F-03 | route to devices | 2 | Unsupported | Minor | Medium |
| F-04 | role of SRT largely unexplored | 2 | Partially Supported | Major | High |
| F-05 | highest AHC in the family | 1 | Partially Supported | Minor | High |
| F-06 | spin polarization and anisotropy of F4GT | 1 | Partially Supported | Minor | High |
| F-07 | NV study shows enhanced anisotropy near TSRT | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Bera et al. (doi:10.1103/PhysRevB.108.115122) | full_text | confirmed |
| C-002 | R. Pal et al. (doi:10.1038/s41699-024-00463-y) | full_text | confirmed |
| C-003 | D. Sharma et al. (doi:10.1103/PhysRevB.110.125119) | full_text | confirmed |
| C-004 | C. Wang et al. (doi:10.1021/acs.nanolett.4c00795) | abstract | confirmed |
| C-005 | J. Seo et al. (doi:10.1126/sciadv.aay8912) | full_text | confirmed |
| C-006 | D. Rana et al. (doi:10.1103/PhysRevB.106.085120) | full_text | confirmed |
| C-007 | C. Tan et al. (doi:10.1038/s41467-018-04018-w) | full_text | confirmed |
| C-008 | M. Chakravorty and A. K. Raychaudhuri (doi:10.1063/1.4904919) | abstract | confirmed |
| C-009 | F. Wang and H. Zhang (doi:10.1103/PhysRevB.108.195140) | full_text | confirmed |
| C-010 | A. Halder et al. (doi:10.1021/acs.nanolett.4c01479) | full_text | confirmed |
| C-011 | M. N. Hasan et al. (doi:10.1103/PhysRevB.111.134449) | full_text | confirmed |
| C-012 | M. Sato and Y. Ishii (doi:10.1063/1.343481) | metadata | unverified |
| C-013 | A. F. May (doi:10.1103/PhysRevMaterials.3.104401) | abstract | confirmed |
| C-014 | D. Rana (doi:10.1103/PhysRevB.107.224422) | metadata | unverified |

## Appendix C: Limits of this review

The supplementary material was not available. The published versions of [C-001], [C-003], [C-006], [C-009], [C-010] and [C-011] were not opened; preprints were read. [C-004] and [C-008] were read as abstracts and [C-012] and [C-014] as records only, so what rests on them (a demagnetizing-factor checklist source and the title-based remark under F-06) is unverified. Values from figures were read by eye from rendered panels. The demagnetization and Hall-slope estimates are the reviewer's own and depend on the stated assumptions. Most remaining references were checked at record level only. No raw data were available.
