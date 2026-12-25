# Review of "Finite-Momentum Antiferromagnetic Magnon Dynamics across the Morin Transition in Hematite"

| | |
|---|---|
| Paper | arXiv:2610.08030v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses magneto-Raman spectroscopy on one c-cut hematite crystal to follow zone-center and finite-wavevector magnons across the Morin transition, then fits a two-sublattice model for velocities, the Dzyaloshinskii–Moriya field and anisotropy fields. The headline claims hold. The most notable problem is that the plotted field data above TM do not match the zero-field frequencies quoted in the same section; this changes no trend or conclusion. Other points are missing data or uncertainties and small errors of citation and labelling.

**In plain language.** The researchers bounced laser light off an iron-oxide crystal to watch its magnetic waves at different temperatures and magnetic fields. The waves and their main changes are clearly seen. A few quoted numbers disagree with one of the paper's own graphs, and some quantities are calculated from a model and not measured directly.

## 2. What the paper establishes

- Zone-center and finite-k magnons are both resolved across TM (A-01), with softening to about 92 and 263 GHz at 255 K (B-01) and agreement of the zone-center branch with terahertz data (B-02).
- The limiting velocity v0 does not change with field along c up to spin-flop, where both wavevectors are measured; above it this rests on consistent fits and exchange theory (C-02).
- Below TM a field along c splits the finite-k modes into branches of opposite Raman optical activity (C-01), with spin-flop fields consistent with the fitted anisotropies (C-03, C-07). The q-AFM optical activity vanishes above spin-flop (C-04).
- The finite-k group velocity derived from the dispersion law peaks near TM (B-07) and jumps at spin-flop (C-05).
- The parallel and transverse field geometries are a sound way to separate HD from the anisotropy fields (E-01). HD stays near 2.0–2.3 T (E-02), HK1 falls much faster than HK2 (E-03), and the fitted effective anisotropy crosses zero close to TM (E-09).
- Recomputation with the paper's equations reproduced the wavevector, the plotted field frequencies that were spot-checked, the molecular-field curve and the effective anisotropy values.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- **Field data above TM against quoted values (D-01, E-04).** In all four panels of Fig. 5 the zero-field markers sit at 287–289 GHz (280 K) and 308–309 GHz (300 K) for q-AFM, and 244–245 GHz for q-FM. The text quotes 282 and 301, 249 and 246 GHz, which match the separate zero-field series of Fig. 2c. The plotted gap is about 43 and 64 GHz, not 33 and 55 GHz. The stated crossing fields (5.5 and 6.5 T) agree with the plotted branches. HK1 above TM agrees with the zone-center frequencies (147 and 177 GHz); the field runs' own values would give about −18.6 mT at 300 K instead of −16.2 mT. The sign and fall of HK1 are unaffected. Warmer field runs could explain the q-AFM offset but not all of the q-FM one; no temperature check is reported. Resolution: publish each run's peak positions and measured temperature and refit.
- v0 against field is drawn only as a dashed value (Fig. 3c,d), although the data up to spin-flop determine it; above spin-flop and for H ⊥ c it is a model input (C-02).
- Table I has no uncertainties; Fig. 6 gives error bars that do not include HE, n or HMD(0) (E-10).
- CrSBr velocities are quoted as 3–4 km/s; the cited work reports 0.7–3.0 km/s [C-007] (B-08).
- v0 data start near 20 K, not 10 K; there is a step of about 0.6 km/s above TM, and Fig. 2e shows no error bars (B-05).
- The paper does not say its v0 applies to k ∥ c or compare it with the 33.2 km/s reported along another direction [C-001] (B-05).
- Wavelength-dependence and linewidth data are described but not shown (A-03, A-04, B-04).
- The intensity rise below TM is largely explained by thermal population; the susceptibility part is untested (B-03).
- Exchange weakening is suggested while HE is held fixed in the fits (B-06).
- The claim that propagation is reconstructed at spin-flop rests on computed velocities (C-06).
- The drawn curves above TM cannot be reproduced from Table I; Eq. (B1) gives 240.6 GHz at 280 K against about 245 GHz plotted (D-03).
- The Besser-model residuals reach about 2 mT and are systematic (E-05).
- No evidence is given on exchange geometry (E-08).
- Heff at 255 K uses an HK2 that Table I leaves blank (E-09).
- Eqs. (A4), (A5) carry q-FM and q-AFM labels opposite to the matching forms in (B5), (B6).
- The q-FM mode keeps optical activity above spin-flop, without comment (C-04).

## 6. References

[25] supports the velocity peak [C-001]; [21] (abstract) supports velocity modulation near TM and field-insensitive velocity [C-002]; [11] supports the YIG comparison [C-006]; [38] supports the CrSBr comparison only in part [C-007]; [41] uses HE = 1040 T but takes it from elsewhere [C-005]. [37] and [18] were read as abstracts. The HMD(0) value from [45], the equations from the book [19] and the transition energy from [36] were not verified. [12] has a published correction whose content was not read [C-008].

## 7. Methods

The Raman identification is well supported by raw Stokes and anti-Stokes maps and polarization-resolved channels, and the two-geometry fitting strategy is sound. Gaps: instrument details and temperature under the laser are not given; fit details, tabulated uncertainties and several temperatures' data are missing; velocities are derived from one wavevector; there is no data statement.

## 8. What would settle the open questions

1. Peak positions and measured sample temperature for every field run, then a refit above TM (D-01, E-04).
2. A parameter table with uncertainties and correlations, including the effect of HE and n.
3. Field data at 220, 250 and 255 K.
4. A plot of v0 against field; zone-center data above spin-flop, or a second excitation wavevector.
5. The linewidth and wavelength-dependence data.

No Critical or Major finding was raised.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: k = 0 and finite-k magnons resolved across TM | established |
| C-02: v0 nearly field independent | established (measured up to spin-flop for H ∥ c) |
| B-07: vg peaks near TM | established |
| C-05: vg jumps at spin-flop (model value) | established |
| E-02: HD weakly temperature dependent | established |
| E-03: HK1 falls rapidly, HK2 slightly | established |
| E-09: sign reversal accounts for Morin transition | established |
| E-10: quantitative probe and key parameters | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | both wavevectors resolved | 2 | Supported | none | High |
| A-02 | wavevector value | 1 | Supported | none | High |
| A-03 | enhancement at 632.8 nm | 1 | Cannot Evaluate | Minor | High |
| A-04 | resonance mechanism | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | minimum frequencies | 1 | Supported | none | High |
| B-02 | THz agreement | 1 | Supported | none | Medium |
| B-03 | intensity origin | 1 | Partially Supported | Minor | Medium |
| B-04 | linewidth broadening | 1 | Cannot Evaluate | Minor | High |
| B-05 | v0 against temperature | 2 | Partially Supported | Minor | Medium |
| B-06 | exchange weakening | 1 | Partially Supported | Minor | Medium |
| B-07 | vg peak | 2 | Supported | none | High |
| B-08 | CrSBr comparison | 1 | Partially Supported | Minor | High |
| C-01 | handed modes | 2 | Supported | none | High |
| C-02 | v0 field independent | 2 | Supported | none | Medium |
| C-03 | spin-flop field, parallel | 1 | Supported | none | High |
| C-04 | ROA vanishes | 2 | Supported | none | Medium |
| C-05 | vg jump | 2 | Supported | none | Medium |
| C-06 | propagation reconstructed | 2 | Partially Supported | Minor | Medium |
| C-07 | spin-flop field, transverse | 1 | Supported | none | High |
| D-01 | zero-field frequencies above TM | 1 | Contradicted | Minor | High |
| D-02 | field behaviour above TM | 1 | Supported | none | High |
| D-03 | fit curves above TM | 1 | Partially Supported | Minor | Medium |
| E-01 | parallel-field constraints | 1 | Supported | none | High |
| E-02 | HD weak dependence | 2 | Supported | none | Medium |
| E-03 | HK1 and HK2 trends | 2 | Supported | none | Medium |
| E-04 | HK1 values above TM | 2 | Partially Supported | Minor | Medium |
| E-05 | Besser fit quality | 1 | Partially Supported | Minor | High |
| E-06 | model crossing 246 K | 1 | Supported | none | Medium |
| E-07 | HK2 temperature law | 1 | Supported | none | Medium |
| E-08 | DMI robustness | 2 | Unsupported | Minor | Medium |
| E-09 | accounts for Morin transition | 2 | Supported | none | Medium |
| E-10 | probe and key parameters | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., Nat. Commun. 2026 | full_text | confirmed |
| C-002 | Xu et al., Adv. Mater. 2026 | abstract | confirmed |
| C-003 | Li et al., Adv. Opt. Mater. 2026 | abstract | confirmed |
| C-004 | Hortensius et al., Nat. Phys. 2021 | full_text | confirmed |
| C-005 | Lebrun et al., Commun. Phys. 2019 | full_text | confirmed |
| C-006 | Hamdi et al., Phys. Rev. Mater. 2023 | full_text | confirmed |
| C-007 | Bae et al., Nature 2022 | full_text | confirmed |
| C-008 | Wang et al., Phys. Rev. Lett. 2023 | full_text | confirmed |
| C-009 | Chou et al., J. Phys. Chem. C 2012 | abstract | confirmed |
| C-010 | Besser et al., Phys. Rev. 1967 | abstract | confirmed |
| C-011 | Artman et al., Phys. Rev. 1965 | abstract | unverified |
| C-012 | Sherman and Waite, Am. Mineral. 1985 | none | unverified |
| C-013 | Morrish, book, 1994 | none | unverified |
| C-014 | Callen and Callen, J. Phys. Chem. Solids 1966 | metadata | unverified |
| C-015 | JCGM 100:2008 | metadata | unverified |
| C-016 | Wilkinson et al., Sci. Data 2016 | metadata | unverified |

## Appendix C: Limits of this review

- Values from figures were read by eye or from pixel positions; no raw data exist for this review.
- The book [19], the spectroscopy reference [36], and the full texts of [18], [45], [37], [47] were not read; the correction on [12] was not read.
- Refractive index, exchange field and HMD(0) were taken as stated.
- References without printed identifiers and marked background were not record-checked.
