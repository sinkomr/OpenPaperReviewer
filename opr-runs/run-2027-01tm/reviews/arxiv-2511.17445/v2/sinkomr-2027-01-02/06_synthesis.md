# Review of "Origin of the large topological Hall effect in the EuCd2Sb2 antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2511.17445v2 |
| Notices on the paper | none found (arXiv listing; Crossref record of doi:10.1103/l8f6-98b9), 2027-01-02 |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews arXiv v2; the Physical Review B version was not opened.

## 1. Summary

The paper reports magnetization, heat capacity, magnetoresistance and Hall data on EuCd2Sb2 and assigns its unconventional ("topological") Hall signal to three mechanisms. The measurements hold up: the main transport curves were reproduced here from the deposited raw files, and a Hall signal of 15-23 µΩcm that does not follow the magnetization is present. The assignment to mechanisms does not. The cited band-structure studies support a gapped Dirac point below TN and Weyl points in the field-polarised state, not Weyl nodes in the canted state where the signal occurs; the chirality model cited for the domain-wall term peaks at Hs/√3 when worked through, not at the Hs/√2 the features are matched to; and the conductivity scaling plot, drawn with an inverted axis, shows a negative exponent where the text reads about +1. The single most important point is that no measurement or calculation in the paper separates any proposed mechanism from the others.

**In plain language.** The material shows an unusual sideways voltage in a magnetic field, and that observation looks solid. The paper then says which microscopic effects cause it. The evidence offered does not show that, some supporting statements are stated more strongly than the cited work allows, and some are the reverse of what the paper's own plots show.

## 2. What the paper establishes

- Antiferromagnetic order below 7.4 K (A-01), divalent Eu (A-02, A-04).
- MR peaks of 31% and 24% at 2 and 4 K and large negative MR at 8 K (B-02, B-03), reproduced from raw data.
- A nearly temperature-independent high-field hole density of 2.3e19 cm-3 (C-01); conventional skew scattering is not relevant (C-03).
- A large unconventional Hall signal, Hall angle up to 2.6%, confined to fields where M is still rising (C-06, C-07, D-08, D-10). The main dip survives changes in the assumed anomalous-Hall form to within 10-20%.
- Cited calculations give a gapped Dirac point in the antiferromagnetic state and Weyl points in the field-polarised state (E-02, narrower form only).
- Spin fluctuations visible in χ and ρ below about 40 K, and a literature basis for fluctuation-induced Weyl states in this family (E-03, E-05).
- Raw data are openly deposited and suffice to redo the analysis (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The momentum-space (Weyl) account is not established and one premise is overstated (E-01, E-02, E-10)

No Hall conductivity is calculated for the canted states where the signal occurs, so "Weyl states are the main sources" is an assignment without a test (E-01, Critical), and the count of three mechanisms rests on it and on I-2 (E-10, Critical). The abstract also says that breaking C3 "generates Dirac points that split into Weyl nodes" (E-02, Major). The sources say breaking C3 gaps the crossing: Ref. [22] writes that "The energy gap arises because for T < TN the C3 symmetry along the Γ − A line is broken" [C-003], and Ref. [14] (preprint) that the Dirac point "is no longer protected" [C-002]. The paper's Sec. I does mention the gap, and Ref. [22] itself speaks of a "gapped Dirac point close to the Fermi level" (0.215 eV above it in its body), so a narrower form holds. The Weyl points of Ref. [14] are for the field-polarised state, where the paper's analysis sets the topological term to zero. The paper words the conclusion as a proposal in places ("possible mechanisms", "We suggest"); a proposal that Weyl states may contribute is open, but the evidence does not support that they are the main source. Would resolve it: DFT anomalous Hall conductivity for canted configurations at the measured hole density, compared with ρT(H).

#### I-2: The domain-wall chirality term rests on a field coincidence that fails (E-07, E-08, E-09)

- For spins tilted by a common angle α (sin α = H/Hs = h), S1·(S2×S3) = sin α cos²α × (azimuthal factor), so the field dependence is h(1−h²), maximal at h = 1/√3 = 0.58. Ref. [18] itself places the maximum at a tilt angle "slightly above π/4" with H ∝ cos ϑ [C-004], which also means below 0.71 Hs.
- The small features lie at H/Hs of about 0.66-0.74: the Hall humps below 1/√2 at 2 and 4 K (the 2 K magnetoresistance maximum is within 1% of it), all above 1/√3. In Fig. 6 the 4 K line marked Hs/√2 is drawn at 2.04 T, while that panel's Hs line (3.10 T) gives 2.19 T.
- The features are 0.3-2 µΩcm on a dip of about 20, and their size and sign depend on the subtraction: the 2 K value is −2.0, +1.7 or +4.7 µΩcm for ρCA ∝ ρxx²M, ρxxM or M [C-010].
- No domain wall is imaged or manipulated, no size estimate is given, and a thin-film study of the same compound attributes its humps to momentum-space curvature [C-005].

What the data show is a weak extra feature below TN near 2 T, of open origin. Would resolve it: change the domain-wall density (field history, sample, angle) and test whether the feature follows.

### 3.2 Major

#### I-3: The conductivity-scaling argument reads inverted axes and uses inconsistent σxx (D-02, D-04, D-05, D-07)

![Fig. 5(a,b): the red axis and the y axis of panel (a) increase downward](figures/fig5ab.png)

*Look at the vertical axes of σT: 25 or 26 at the top, 30 at the bottom. From Fig. 5(a,b) of Gul et al., arXiv:2511.17445v2, CC BY 4.0; cropped and enlarged.*

- |σT| falls as σxx rises: α ≈ −0.5 (2-6 K) and −1.6 to −1.9 (8-15 K), not ≈ +1 (D-04).
- σxx of about 1.1-1.5e3 (Ωcm)−1 is 7-9 times below the 1e4 border the paper quotes, so the sample is in the bad-metal regime, not at its edge (D-02). The plotted and quoted σxx values are also about 1.4 times higher than the paper's own resistivity gives (D-01).
- "Predominantly intrinsic" then has no support from scaling; resemblance to GdPtBi (not opened) is not a test (D-05).
- |σT,max| rises below TN and falls above, the reverse of the text (D-06); a change of trend at TN does not by itself require two mechanisms (D-07).

Would resolve it: corrected plot, and σxx varied at fixed spin state (disorder or thickness series).

#### I-4: Negative MR is taken as confirming Weyl nodes (B-05)

Large negative MR appears both with H ∥ j (−31% at 8 K) and with H ⊥ j (−17%), and the two geometries also differ in field direction relative to the crystal. Spin-disorder suppression explains negative MR in both. Sec. V calls the chiral-anomaly reading tentative; the conclusion says the MR "corroborated" Weyl nodes. Would resolve it: angle dependence at fixed angle to c.

## 4. Minor and cosmetic points

- θP = 3.5 K is not recovered from the deposited data (5.2 K for the file matching the caption, 4.1-7.7 K with window); the field direction is H ∥ c in the caption and H ⊥ c in SI S2 (A-03).
- N(EF) from the paper's formula and γ is 3.44, not 3.6 eV-1 (A-06). p and θE depend strongly on the fit window (A-05).
- Soh et al.'s own θP is −3.8(2) K; the −3.3 K in their table is another study's value (A-07). θP, nH and resistivity ratio attributed to Ref. [14] differ from its preprint: −4.6 K, 3.13e19 cm-3, about 1.5 (A-08, A-09, C-02; Cannot Evaluate).
- TMR at 2 K and 5 T is about +5%, not "close to" −4.6% (B-04). MR maxima are not near Hs/√2 at 6 K (B-01).
- Side jump is not the σ^1.6 regime (D-03). Humps are reported to survive to about 10 K in some films (E-06).
- 2.6% is not "close to" 1% (D-09). Ref. [35] does not compute a Weyl-point topological Hall sign (E-04). ARPES temperature independence rests on a supplement not read (C-05). The zero of ρT above Hs is imposed (C-04).
- The deposited files named TMR and LMR hold the opposite panels' data; the saturation fields suggest the file names, not the figure labels, are swapped (Topic 5).
- Cosmetic: "Fig. 4(d)" does not exist; σxx is given once in "Ω cm"; the Curie constant is given in µB²; SI S2 cites Fig. 1(a) for χ(T) at 0.05 T; "than split".

## 5. Concerns raised at intake

Not a focused review.

## 6. References

Supports: [15], [36]. Supports in part: [3], [14], [18], [21], [22], [24], [17], [35]. Contradicts on a point used: [22] (sign and value of θP, A-07). Could not access: [33]. All arXiv-read sources are preprint or accepted versions. Ref. [17] carries a publisher correction whose content was not read.

## 7. Methods

Hall antisymmetrization and the existence of the residual are sound and reproducible. The AHE form is not tested; the scaling analysis has axis and conversion errors; the chirality comparison uses the wrong maximum; no sample count or uncertainties are given for derived values; the data deposit is a real strength but lacks geometry and a file map.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. DFT or model anomalous Hall conductivity for canted spin states at the measured density (I-1).
2. A test that changes domain-wall density or state and tracks the hump, with the corrected h(1−h²) comparison (I-2).
3. Replot Fig. 5 with consistent σxx and normal axes; vary σxx independently (I-3).
4. Angle-resolved MR at fixed angle to c (I-4).
5. Uncertainties, sample count, a deposit read-me (minor points).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: TN = 7.4 K | established |
| C-06: Large unconventional Hall signal | established |
| C-07: Anomalies track magnetization | established |
| E-01: Weyl states are the main momentum-space sources | not established |
| E-02: C3 breaking generates Dirac points that split | narrower form only: gapped point below TN, Weyl points when polarised |
| E-03: Fluctuations can induce Weyl states above TN | established |
| E-09: Domain-wall chirality contribution | not established |
| E-10: At least three intrinsic mechanisms | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Néel temperature | 1 | Supported | none | High |
| A-02 | Effective moment and divalent Eu | 1 | Supported | none | High |
| A-03 | Curie-Weiss temperature | 1 | Partially Supported | Minor | Medium |
| A-04 | Magnetic entropy | 1 | Supported | none | Medium |
| A-05 | Acoustic modes dominate | 1 | Unsupported | Minor | Medium |
| A-06 | Density of states from γ | 1 | Contradicted | Minor | High |
| A-07 | Sign and value attributed to Soh et al. | 1 | Contradicted | Minor | Medium |
| A-08 | θP attributed to Su et al. | 1 | Cannot Evaluate | Minor | Low |
| A-09 | Resistivity ratio compared with Su et al. | 1 | Cannot Evaluate | Minor | Low |
| B-01 | MR maxima near Hs/√2 | 2 | Partially Supported | Minor | High |
| B-02 | Size of MR peaks | 1 | Supported | none | High |
| B-03 | Negative MR at 8 K | 1 | Supported | none | High |
| B-04 | Comparison with Soh et al. MR | 1 | Contradicted | Minor | High |
| B-05 | Negative longitudinal MR shows Weyl nodes | 2 | Unsupported | Major | High |
| C-01 | Carrier density | 1 | Supported | none | High |
| C-02 | Density reported by Su et al. | 1 | Cannot Evaluate | Minor | Low |
| C-03 | Skew scattering negligible | 1 | Supported | none | Medium |
| C-04 | Topological term negligible near Hs | 2 | Partially Supported | Minor | Medium |
| C-05 | ARPES: temperature-independent bands | 1 | Cannot Evaluate | Minor | Medium |
| C-06 | A large topological Hall effect exists | 2 | Supported | none | Medium |
| C-07 | Anomalies track magnetization | 1 | Supported | none | High |
| D-01 | Longitudinal conductivity value | 1 | Contradicted | Minor | High |
| D-02 | Regime of the sample | 2 | Contradicted | Major | High |
| D-03 | Side jump assigned to the 1.6 power law | 1 | Contradicted | Minor | High |
| D-04 | Scaling exponent about 1 | 2 | Contradicted | Major | High |
| D-05 | Predominantly intrinsic THE | 2 | Unsupported | Major | Medium |
| D-06 | Trends of field and conductivity extrema | 2 | Contradicted | Minor | High |
| D-07 | Distinct mechanisms below and above TN | 2 | Unsupported | Major | Medium |
| D-08 | Maximum Hall angle | 1 | Supported | none | High |
| D-09 | Hall angle close to other compounds | 1 | Partially Supported | Minor | Medium |
| D-10 | Broadening and field shift of anomalies | 1 | Supported | none | Medium |
| E-01 | Weyl states are the main source | 3 | Unsupported | Critical | Medium |
| E-02 | C3 breaking generates Dirac points | 2 | Partially Supported | Major | Medium |
| E-03 | Fluctuations can induce Weyl states above TN | 2 | Supported | none | Medium |
| E-04 | Sign dependence cited to Ref. [35] | 1 | Partially Supported | Minor | Medium |
| E-05 | Spin-fluctuation onset temperature | 1 | Supported | none | Medium |
| E-06 | Humps vanish above TN | 1 | Contradicted | Minor | Medium |
| E-07 | Alignment of humps with Hs/√2 | 2 | Contradicted | Major | Medium |
| E-08 | Chirality maximum field from Ref. [18] | 2 | Contradicted | Major | High |
| E-09 | Domain-wall chirality contribution | 3 | Unsupported | Critical | High |
| E-10 | At least three intrinsic mechanisms | 3 | Unsupported | Critical | Medium |
| F-01 | Data availability | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nagaosa et al. 2010 | full text | confirmed |
| C-002 | Su et al. 2020 (arXiv v1) | full text | confirmed |
| C-003 | Soh et al. 2018 (arXiv v3) | full text | confirmed |
| C-004 | Singh et al. 2024 (arXiv v1) | full text | confirmed |
| C-005 | Nakamura et al. 2024 (arXiv v1) | full text | confirmed |
| C-006 | Ma et al. 2019 (arXiv v1) | full text | confirmed |
| C-007 | Xu et al. 2021 (arXiv v2) | full text | confirmed |
| C-008 | Yi et al. 2023 (arXiv v2) | full text | confirmed |
| C-009 | Singh et al. 2025 (arXiv v2) | full text | confirmed |
| C-010 | Zenodo 18301167 | full text | confirmed |
| C-011 | Suzuki et al. 2016 | metadata | unverified |

## Appendix C: Limits of this review

- The published Phys. Rev. B text was not opened (HTTP 403); findings refer to arXiv v2.
- Refs. [14], [15], [17], [18], [21], [22], [24], [35] were read as arXiv versions. The Dirac-point finding (E-02) rests on [14] v1 and [22] v3; the chirality finding rests on [18] v1 and on an elementary derivation.
- Ref. [33] not read; supplement of [21] and the correction to [17] not read; Schellenberg et al. [23] not checked.
- Reprocessing of the raw files used this review's own geometry factors (ρ(300 K) = 1.7 mΩcm; Hall slope matched to Table II), a sample mass from a file header, and no demagnetization or diamagnetic corrections.
- No independent measurement of domain structure or band structure was available.
