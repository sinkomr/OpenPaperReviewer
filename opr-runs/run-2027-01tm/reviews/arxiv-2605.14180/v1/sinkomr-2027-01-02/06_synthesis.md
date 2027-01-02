# Review of "Carrier-density dependence of magnetotransport in correlated Dirac semimetal CaIrO3"

| | |
|---|---|
| Paper | arXiv:2605.14180v1 (published version, Phys. Rev. B 113, 205126, not read) |
| Notices on the paper | none found on the arXiv listing or the Crossref record (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport in CaIrO3 crystals spanning nH = 2.2 to 11 x 10^16 cm^-3. The measurements of a high mobility (1.2 x 10^5 cm^2/Vs) and large transverse MR (about 2600% at 12 T) in the lowest-density crystal stand, and the Shubnikov-de Haas data favour a mostly linear dispersion. The weak part is the account of the MR. The highest-density curve shown (S9) is not B-linear, the exponent above 2 rests on two crystals and for one of them depends on where the fit stops, and the proposed long-range Coulomb mechanism is not supported: the cited theory gives exponents between 2 and 1 for Coulomb impurities, and no measurement tests it.

**In plain language.** The authors measured how the electrical resistance of a special oxide crystal changes in a strong magnetic field. The large effects they measured look real. The explanation of why the shape of the curves changes between crystals has not been demonstrated, and some statements do not match the paper's own plots.

## 2. What the paper establishes

- A resistivity peak near 20 K that moves with carrier density (A-02), and Kohler collapse at low field (B-05).
- LK7 reaches about 2600% MR at 12 T and has a mobility near 1.2 x 10^5 cm^2/Vs (B-01, B-03, D-01); its MR turns over and rho_yx changes sign near 12 T (B-04).
- Clear quantum oscillations, with frequencies, masses and quantum-limit fields that reproduce arithmetically (C-01, C-05, D-05).
- A Fermi velocity that changes little while kF changes by 1.5, favouring mostly linear dispersion (D-04), with the mass caveat of C-04.
- MR falls with increasing density, with large scatter (D-03). The lifetime and mass contributions to LK7's high mobility are reasonably apportioned (D-07, D-08).
- A seven-crystal series and a fit-free mobility estimate from the Hall-conductivity peak are useful features of the work.

## 3. Main problems

### 3.1 Critical

#### I-1: The Coulomb-interaction explanation is not supported (E-03)

The evidence is a screening-length estimate and theory. The cited theory for charged impurities [C-001, read as arXiv:1507.03481v2] gives quadratic MR at low field and linear MR at high field: nothing above 2, and 1 in the quantum limit, where the data were taken. No measurement varies impurity charge or screening. Alternatives are not examined: two-carrier compensation (rho_yx changes sign in LK7), the field-induced ordering proposed for this compound in the quantum limit from B ∥ I measurements [C-006], and disorder differing between crystals. What would resolve it: MR exponent against impurity density at fixed carrier density, with a multi-carrier analysis.

### 3.2 Major

#### I-2: "Nearly B-linear" and "alpha above 2" do not survive the paper's own curves (B-02, E-01, E-02)

Calculation from Fig. 2 digitized at 600 dpi (about ±3% of MR), fit rho = d + f B^alpha:

| Sample (nH, 10^16) | 5.25-10 T | 5.25-14 T | 9-14 T | Paper, Fig. 8(d) |
|---|---|---|---|---|
| S9 (8.5) | 2.7 | 1.9 | 1.4 | 0.84 or 1.29 |
| LU17 (4.8) | 1.5 | 1.0 | 0.3 | 1.19 |
| LM5 (3.6) | 2.9 | 2.6 | 2.3 | 2.28 |
| LK7 (2.2) | 2.3 | no fit (maximum at 12.5 T) | no fit | 2.63 |

S9's slope rises from about 21 %/T at 6 T to 55 %/T at 13 T, and it has a minimum at 5 T, so it does not increase linearly above 4 T. The paper fits above 5 T with no upper limit stated; one 8.5 x 10^16 value (1.29) and that of LM5 are close to fits that start near 9-10 T. Resolve with stated fit windows, uncertainties and dMR/dB for all seven crystals.

#### I-3: Statements about impurities and screening behind the mechanism (E-05, E-06, E-08)

The two B-linear models are said to use non-charged impurities; both concern screened Coulomb impurities [C-002, C-001; Ref. [32] itself not opened], and in Ref. [34] uncharged pointlike impurities give no linear MR in strong fields. The screening length changes only about 1.4 times across the Fig. 7 samples at zero field (calculation), and no estimate supports "suppressed" screening in the quantum limit, where the n = 0 density of states grows with field. Resolve by stating which potential each model assumes and estimating screening against field.

#### I-4: The density trend of mobility and lifetime rests mostly on one crystal, and Fig. 8(a,b) disagrees with Table I (D-02, D-06)

Table I gives mobilities (10^4 cm^2/Vs) of 12, 5.0, 6.7, 4.0, 3.3, 2.9, 5.0 at nH (10^16) of 2.2, 3.6, 4.7, 4.8, 8.5, 8.5, 11. Only LK7 stands out, although the mean below 5 x 10^16 (6.9) exceeds the mean above (3.7). Fig. 8(a,b) plot LM16 at 2.6 instead of 4.7 and LM5 at 4.0 instead of 3.6, and S5 at mobility 4.2 instead of 5.0, while Fig. 8(c,d) use the table's densities.

![Fig. 8(a,b) of the paper: points sit at 0.26 and 0.40 x 10^17 where Table I has no crystal](figures/fig8ab.png)

*Look at the second and third points from the left. From Fig. 8(a,b) of Yamada et al., arXiv:2605.14180v1; cropped.*

## 4. Minor and cosmetic points

- B^2 scaling holds only roughly at the lowest fields in Fig. 3 (B^1.5 to B^1.9), falling to about B (B-06).
- The T-point band is called quadratic but Fig. 6(d) shows a crossing like that at U (C-06); the new frequency's assignment then lacks its main support (C-07).
- Masses of 0.11 and 0.14 m0 from two indices of one orbit (C-04); "beating" not shown (C-02).
- lambda_TF from the stated inputs is 13 to 18 nm: of order 10 nm, but not "slightly larger than the lattice constant" (E-04).
- The reported exponent-2 prediction of Ref. [34] omits its linear high-field branch and writes the threshold as Nimp^(-1/3) v, where the source has v Nimp^(1/3) (E-07).
- The single-sphere n3D rests on the 1.9 T (B along c) frequency, while B along a gives 9.2 T; Ref. [11] reads two sheets [C-005]. The Fermi-surface count is not established (C-09). "Line-node electrons govern transport" needs a high-field caveat, as LK7 turns hole-like near 12 T (C-10).
- Cd3As2 mobility ranges do not match the source's preprint (E-09); the SrNbO3 10^22 cm^-3 belongs to relaxed films (F-02).
- Composition origin of the density spread and "unique" giant MR are asserted (A-01, F-03); single-carrier model is approximate (A-03); Kohler breakdown reading (B-07).
- Cannot evaluate: g-factor (C-03), hole-pocket mass and >20 T oscillations (C-08).
- Fig. 8 caption says 14 T, panel 12 T (D-10). LU17 appears as 4.7 and 4.8 x 10^16; Fig. 1(c) caption says three samples for four; "background scattering" appears to mean backward scattering.

## 6. References

Refs. [18] and [30] support their use. [11], [33], [34], [8] and [17] support it in part; [31] contradicts the statement it is cited for (preprint read). [26] main text was read but its supplement was not reached; [32] was not opened; only the abstract of [25] was read.

## 7. Methods

Sound: oscillation data, Lifshitz-Kosevich arithmetic, and a fit-free mobility estimate. Gaps: no statement of field symmetrisation or Hall contact geometry; no multi-carrier analysis; power-law fit with a lower limit (5 T) but no upper limit, uncertainty or stability test; no uncertainties on headline quantities; no data statement and no supplement in arXiv v1.

## 8. What would settle the open questions

1. (Resolves I-1, with item 2) MR exponent against controlled impurity density at fixed nH.
2. dMR/dB and stated-window fits for all seven crystals, to higher field for the low-density ones.
3. Two-carrier fits of sigma_xx and sigma_xy for each crystal.
4. Corrected Fig. 8(a,b) and a per-sample table with uncertainties.
5. Angle dependence of all frequencies fitted to a Fermi-surface model.
6. A field-dependent screening estimate and a calculation at finite chemical potential.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: mobility above 1 x 10^5 | established |
| B-01: MR 2000% at 12 T | established |
| D-02: mobility enhanced with decreasing density | established in part |
| D-03: MR ratio enhanced with decreasing density | established |
| D-04: vF nearly constant, k-linear dispersion | established |
| E-01: MR nearly B-linear for nH of 4e16 and above | established in part |
| E-02: exponent above 2 at lower density | established in part |
| E-03: Coulomb interaction as cause | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Origin of the density spread | 1 | Unsupported | Minor | Medium |
| A-02 | Resistivity peak and its shift | 1 | Supported | none | High |
| A-03 | Single-carrier model at low T and field | 1 | Partially Supported | Minor | Medium |
| B-01 | MR ratio reaches 2000% at 12 T | 2 | Supported | none | High |
| B-02 | S9 MR nearly linear above 4 T | 2 | Contradicted | Major | High |
| B-03 | MR ratios of the four samples | 1 | Supported | none | High |
| B-04 | LK7 downturn and Hall sign change | 2 | Supported | none | High |
| B-05 | Kohler collapse at low field | 1 | Supported | none | High |
| B-06 | B-squared scaling at low field | 1 | Partially Supported | Minor | Medium |
| B-07 | Kohler breakdown and relaxation time | 1 | Partially Supported | Minor | Medium |
| C-01 | Frequencies, phases and quantum-limit fields | 1 | Supported | none | Medium |
| C-02 | Beating pattern for B along c | 1 | Unsupported | Minor | Medium |
| C-03 | g-factor from peak splitting | 2 | Cannot Evaluate | Minor | Medium |
| C-04 | Mass and velocity for B along c | 1 | Partially Supported | Minor | High |
| C-05 | Mass and velocity of the B-along-a pocket | 1 | Supported | none | Medium |
| C-06 | Band at T said to be quadratic | 2 | Contradicted | Minor | Medium |
| C-07 | Assignment of the new frequency to T | 2 | Unsupported | Minor | Medium |
| C-08 | Hole pocket from earlier work | 1 | Cannot Evaluate | Minor | Medium |
| C-09 | Dirac pockets determine the Hall density | 2 | Partially Supported | Minor | Medium |
| C-10 | Line-node electrons govern transport | 2 | Partially Supported | Minor | Medium |
| D-01 | Mobility above 1e5 in the lowest-density crystal | 2 | Supported | none | Medium |
| D-02 | Mobility enhanced with decreasing density | 2 | Partially Supported | Major | High |
| D-03 | MR ratio enhanced with decreasing density | 2 | Supported | none | Medium |
| D-04 | Vf independent of filling and linear dispersion | 2 | Supported | none | Medium |
| D-05 | Fermi energy range resolved | 1 | Supported | none | High |
| D-06 | Transport lifetime grows, quantum lifetime flat | 2 | Partially Supported | Major | Medium |
| D-07 | Suppressed backscattering | 2 | Supported | none | Medium |
| D-08 | Two causes of the mobility enhancement | 2 | Supported | none | Medium |
| D-09 | Highest mobility among bulk oxide semiconductors | 2 | Supported | none | Medium |
| D-10 | Field of the MR panel | 1 | Contradicted | Cosmetic | High |
| E-01 | MR nearly B-linear at nH of 4e16 and above | 2 | Partially Supported | Major | High |
| E-02 | Exponent above 2 at lower density | 2 | Partially Supported | Major | High |
| E-03 | Long-range Coulomb interaction as the cause | 2 | Unsupported | Critical | High |
| E-04 | Size of the screening length | 1 | Partially Supported | Minor | Medium |
| E-05 | Screening length supports the impurity scenario | 2 | Unsupported | Major | Medium |
| E-06 | B-linear theories said to use uncharged impurities | 2 | Contradicted | Major | High |
| E-07 | Reported prediction of exponent 2 | 2 | Partially Supported | Minor | High |
| E-08 | Screening suppressed in the quantum limit | 2 | Unsupported | Major | Medium |
| E-09 | Cd3As2 exponent against mobility | 1 | Contradicted | Minor | Medium |
| F-01 | Cd3As2 benchmark | 1 | Supported | none | High |
| F-02 | SrNbO3 comparison | 1 | Partially Supported | Minor | Medium |
| F-03 | Unique giant MR from dilute correlated semimetal | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Klier et al. 2015 [34] | full_text | confirmed |
| C-002 | Song et al. 2015 [31] | full_text | confirmed |
| C-003 | Liang et al. [8] | full_text | confirmed |
| C-004 | Ok et al. 2021 [17] | full_text | confirmed |
| C-005 | Fujioka et al. 2019 [11] | full_text | confirmed |
| C-006 | Yamada et al. 2022 [26] | full_text | confirmed |
| C-007 | Das Sarma et al. 2015 [33] | full_text | confirmed |
| C-008 | Carter et al. 2012 [18] | full_text | confirmed |
| C-009 | Quirk et al. 2021 [30] | full_text | confirmed |
| C-010 | Fujioka et al. 2021 [25] | abstract | unverified |
| C-011 | Abrikosov 1998 [32] | metadata | unverified |

## Appendix C: Limits of this review

- Only arXiv v1 was read; the published article (HTTP 403) may differ.
- Supplementary material (Figs. S2-S4, Eq. S3) was not available. No raw data.
- Supplements of Refs. [11] and [26] were refused by the network settings. Ref. [32] paywalled with no open copy; Ref. [25] abstract only. Refs. [8], [17], [18], [30], [31], [33], [34] read as arXiv preprints.
- Values from figures were digitized or read from pixels; uncertainties are reading estimates, and the refits use 2 K curves only for four crystals.
- The other references were checked for their records only.
