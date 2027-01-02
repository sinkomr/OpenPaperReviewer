# Review of "Intrinsic magnetotransport and orientation dependent topological Hall effect in EuAuBi"

| | |
|---|---|
| Paper | arXiv:2604.25365v1 (a published version, Phys. Rev. B 114, 014428, was not opened) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows EuAuBi from Pb flux, obtains rod crystals elongated along c, and reports sharp Hall features at the metamagnetic transitions for I ∥ c, B ⊥ c. The rod growth and the existence of features in the plotted Hall resistivity are shown. Their reading as an orientation-dependent topological Hall effect from non-collinear textures is not established: no measurement probes the spin texture in the relevant fields, the sweep-branch pairing in a hysteretic measurement is not given, and the orientation comparison is with different crystals whose field was also perpendicular to c. The statements on superconductivity conflict with the paper's own low-temperature inset.

**In plain language.** The team made a new kind of crystal of a magnetic metal and saw small bumps in one electrical signal at certain magnetic fields. The bumps may come from unusual swirling magnetic patterns, but the paper does not show that those patterns exist or rule out simpler causes. It also says the material does not superconduct, although one of its own plots shows the resistance dropping to zero at very low temperature.

## 2. What the paper establishes

- Pb flux at 515 °C suppresses the Au2Bi reflections seen in Bi-flux crystals (A-01).
- Pb flux yields hexagonal rods elongated along c, with composition near 1:1:1 (A-02, A-03). Orientation is checked by morphology, Laue and XRD.
- Au2Bi crystals grown for comparison superconduct near 2 K (B-02).
- TN is about 4.8 K from Cp and M (C-01, C-05); two hysteretic metamagnetic features move to lower field on warming (C-03); a further Cp peak appears from 2 T (C-08); the two Debye temperatures agree (C-09).
- The Hall features line up with the magnetization and magnetoresistance hysteresis, and the upper one with an extra specific-heat peak (E-03).
- No resistive step near 2 K appears in the 515 °C crystals (B-06).
- Longitudinal resistivity shows hysteretic steps that vanish above TN (D-03, D-04), a useful and clearly presented data set.
- This Hall geometry is new relative to the two earlier studies (E-01).
- The Hall features survive three different background models (part of E-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Topological origin and orientation dependence are not established (E-06, E-07)

The case is a residual after background subtraction that coincides with the metamagnetic hysteresis. No probe of the spin structure at the anomaly fields is given. The earlier study found a canted, non-collinear antiferromagnet by zero-field neutron diffraction and called its ac-susceptibility evidence for a field-induced phase indirect [C-002]. Ordinary sources are not excluded: mixing of sweep branches, a changed anomalous or ordinary Hall coefficient in the intermediate phase, or coexisting phases during a first-order transition. Methodological studies conclude that such Hall features alone do not identify chiral textures [C-003, C-004]. A size estimate (B_eff ≈ 1.7 T for an assumed P = 0.1, one flux quantum per (49 nm)²) does not exclude textures but does not test them.

The orientation argument compares these rods with Bi-flux plates measured as ρzx with B ∥ [1-210] and I ∥ [10-10] [C-002]. That field was already perpendicular to c. Flux, TN and crystal differ along with the current and voltage directions. Resolve with both Hall geometries on one crystal or batch, and in-field magnetic scattering.

### 3.2 Major

#### I-2: The Hall features need a sweep-branch check (E-02)

The lower peaks are flat-topped, and both sets lie in or around the windows where up and down sweeps of ρzz and M differ. The paper gives the antisymmetrization formula but not which sweep supplies +B and which −B. Pairing different magnetic states lets hysteretic longitudinal voltage into the Hall signal. This is a possibility, not a finding that it happened: the upper peak would need a contact offset passing about 17 % of the ρzz step into the Hall voltage (large, but not impossible), while the lower ρzz loop (about 0.15 µΩcm) is too small to explain the lower peak that way with the same contacts. Raw ±B data for both sweep directions would settle it.

![Hall residual beside hysteretic magnetoresistance](figures/hall_vs_mr.png)

*What to look at: the peaks in the left panel against the hysteretic windows on the right. From Figs. 4(c) and 3(d) of Lipika et al., arXiv:2604.25365v1; cropped and placed side by side.*

#### I-3: Superconductivity statements conflict with the paper's own data (B-03, B-04, B-05)

The Fig. 2(e) inset shows resistance falling to zero below about 0.6 K, against "no superconducting transition ... even at temperature as low as 300 mK". The inset also changes 2.4-fold between 3 K and 2 K where the main curve of the "same crystal" changes by 2 %. Zero resistance can be filamentary, so this does not show bulk superconductivity; it does mean absence was not shown. The susceptibility in Fig. 2(f) is the data of Fig. S1.3(c), labelled as the 450 °C crystal that contains Au2Bi, and its scale cannot be right as labelled (one of the two sample labels must also be wrong). Attribution to Au2Bi is a plausible correlation, helped by the 450 °C versus 515 °C Pb-flux comparison, but the earlier report of Hc2 = 9.8 T and about 80 % field-cooled fraction [C-001] is not addressed.

![Resistivity with low-temperature inset](figures/fig2e.png)

*What to look at: the inset reaches zero. From Fig. 2(e) of Lipika et al., arXiv:2604.25365v1; cropped.*

#### I-4: "Impurity-free, high-quality" is overstated (A-05)

No Au2Bi is seen on one face of a 515 °C crystal, but a 450 °C Pb-flux crystal contains it, Pb residue is present, and superconducting signals persist. RRR is about 2, and the resistivity of Pb-flux crystals differs up to about 8-fold between figures. "Impurity-free" should be replaced by the measured bound.

## 4. Minor and cosmetic points

- Magnetization at 1–5 Oe (Figs. 1(d), 2(f)) is several hundred times too large for the paramagnetic response, and Fig. S1.2(a) shows a large moment at "0 Oe" (B-01). Check units.
- Laue on one spot cannot exclude domains (A-04).
- The higher TN is not shown to come from crystal quality in this material; two of the cited analogues concern nanorods or nanoparticles, though [30] does show such an effect in annealed BaFe2As2 crystals (C-02).
- Demagnetization (estimated ≤ 0.22 T) is too small for the roughly 0.9 T shift of the upper loop (C-04).
- The magnetic entropy is integrated from about 3.4 K, not 0 K; adding the missing part (3.8–11 J/molK) would exceed R ln 8 (C-06, C-07).
- ρ0 = 161 µΩcm exceeds ρ(2 K) ≈ 154 µΩcm (D-01); RRR of 2 is weak evidence of quality (D-02).
- Fig. 4(c) has no scale and omits 4.5 K (E-04); linearity at 5 K does not exclude multiband effects below TN (E-05); "abrupt reconstruction of texture" and the B ⊥ z requirement rest on the unestablished interpretation (E-09, E-10).
- Ref. [24] contains no Hall data (E-08).
- Wording: "using Eq. (1)" in the specific-heat section should refer to Eq. (3); the antisymmetrization formula is written for ρxy while ρyz is reported.

## 6. References

[22] supports the absence of THE in ρzx but not the field-direction argument. [24] supports the superconductivity report and TN, not any Hall statement, and argues against an impurity origin. [27] could not be read. [34] supports its use as an analogue (abstract level). Two reference slips in the paper: [30] is article 949, not 984 [C-010]; and [37], cited with the topological-Hall examples, is by its abstract a study of EuAuAs that reports no topological Hall effect, while the EuAgAs named in that sentence has no matching reference [C-015].

## 7. Methods

Growth and orientation checks are sound. Hall background choice was tested with three forms, although the ordinary and anomalous terms are not separable (ordinary term 2.35–3.65 µΩcm at 7 T). Gaps: sweep protocol, sample identity per figure, magnetization units, entropy integration limit, replication, uncertainties, and no data statement.

## 8. What would settle the open questions

1. Raw Hall voltage for both sweep directions, paired between time-reversed branches, with reciprocity check (smallest set for I-1, with items 2 and 3).
2. ρyz and ρzx with the same B direction on one crystal or batch.
3. In-field neutron or resonant x-ray scattering, or Lorentz microscopy, in the anomaly windows.
4. ac susceptibility and R(T,B,I) to 50 mK on the transport crystals.
5. A sample table with batch, dimensions and phase-purity bound; corrected M units.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Pb flux suppresses Au2Bi | established |
| A-02: c-axis oriented rods | established |
| A-05: high-quality, impurity-free crystals | established in part |
| B-05: superconductivity is from Au2Bi | established in part |
| E-01: unexplored Hall geometry | established |
| E-02: residual Hall contribution below TN | established in part |
| E-03: coincidence with M, MR and Cp features | established |
| E-06: topological Hall effect from non-collinear textures | not established |
| E-07: orientation dependence | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pb flux suppresses Au2Bi | 2 | Supported | none | Medium |
| A-02 | c-axis oriented rods | 1 | Supported | none | High |
| A-03 | EDX stoichiometry | 1 | Supported | none | Medium |
| A-04 | No domains or twinning | 1 | Partially Supported | Minor | Medium |
| A-05 | High-quality, impurity-free crystals | 2 | Partially Supported | Major | High |
| B-01 | Bi-flux drop without Meissner signal | 2 | Partially Supported | Minor | Medium |
| B-02 | Au2Bi superconducts near 2 K | 1 | Supported | none | Medium |
| B-03 | No transition down to 300 mK | 2 | Contradicted | Major | High |
| B-04 | No intrinsic superconductivity | 2 | Unsupported | Major | High |
| B-05 | Earlier superconductivity comes from Au2Bi | 2 | Partially Supported | Major | Medium |
| B-06 | No drop near 2 K in Pb-flux crystals | 1 | Supported | none | Medium |
| C-01 | TN about 4.8 K | 1 | Supported | none | High |
| C-02 | Higher TN from crystal quality | 2 | Unsupported | Minor | Medium |
| C-03 | Two hysteresis loops shift with T | 1 | Supported | none | High |
| C-04 | Shift due to demagnetization | 2 | Unsupported | Minor | Medium |
| C-05 | Lambda peak at 4.8 K | 1 | Supported | none | High |
| C-06 | Magnetic entropy 15.5 J/molK | 2 | Unsupported | Minor | High |
| C-07 | Short-range order above TN | 2 | Partially Supported | Minor | Medium |
| C-08 | Extra Cp peak from 2 T | 1 | Supported | none | High |
| C-09 | Debye temperatures agree | 1 | Supported | none | High |
| D-01 | Bloch–Grüneisen fit | 1 | Partially Supported | Minor | High |
| D-02 | RRR = 2.14 | 1 | Partially Supported | Minor | Medium |
| D-03 | Hysteretic resistivity steps | 1 | Supported | none | High |
| D-04 | Features vanish above TN | 1 | Supported | none | High |
| E-01 | Unexplored Hall geometry | 1 | Supported | none | Medium |
| E-02 | Residual Hall anomaly below TN | 2 | Partially Supported | Major | Medium |
| E-03 | Coincidence with other anomalies | 2 | Supported | none | Medium |
| E-04 | THE persists to 4 K | 2 | Partially Supported | Minor | Medium |
| E-05 | Linearity above TN excludes multiband | 2 | Unsupported | Minor | Medium |
| E-06 | Topological Hall effect from non-collinear textures | 3 | Unsupported | Critical | High |
| E-07 | Orientation dependence of the textures | 3 | Unsupported | Critical | High |
| E-08 | No THE reported before | 1 | Partially Supported | Cosmetic | High |
| E-09 | Abrupt texture reconstruction | 3 | Unsupported | Minor | Medium |
| E-10 | B⊥z is needed to see THE | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takahashi et al., JPSJ 92, 013701 (2023) [24] | full_text | confirmed |
| C-002 | Lipika et al., PRB 113, 104406 (2026) [22] | full_text | confirmed |
| C-003 | Kimbell et al., Commun. Mater. 3, 19 (2022) | full_text | confirmed |
| C-004 | Gerber, PRB 98, 214440 (2018) | full_text | confirmed |
| C-005 | Shoenberg, Nature 142, 874 (1938) [27] | metadata | unverified |
| C-006 | Nishihaya et al., PRB 110, 035159 (2024) [34] | abstract | confirmed |
| C-007 | Quan et al., arXiv:2606.16249 (2026) | full_text | confirmed |
| C-008 | Wang et al., PRB 108, 115126 (2023) [32] | full_text | confirmed |
| C-009 | Roychowdhury et al., JACS 145, 12920 (2023) [33] | abstract | confirmed |
| C-010 | Li et al., Sci. Rep. 7, 949 (2017) [30] | abstract | confirmed |
| C-011 | Wang et al., PRB 111, 054428 (2025) [36] | abstract | confirmed |
| C-012 | Ram et al., PRB 109, 155152 (2024) [35] | abstract | confirmed |
| C-013 | Attanayake et al., Nanomaterials 13, 1340 (2023) [29] | full_text | confirmed |
| C-014 | Patel et al., PCCP (2023) [31] | abstract | confirmed |
| C-015 | Malick et al., PRB 105, 045103 (2022) [37] | abstract | confirmed |
| C-016 | Pakhira et al., PRB 106, 024418 (2022) [38] | metadata | unverified |
| C-017 | Pakhira et al., PRB 101, 214407 (2020) [39] | metadata | unverified |
| C-018 | Sangeetha et al., PRB 94, 014422 (2016) [40] | metadata | unverified |

## Appendix C: Limits of this review

- The published PRB version was not opened; it may differ from v1.
- [22], [24] and [34] were read as preprints. [27] was not read. The EuCuAs RRR value in [33] was not checked (full text hosts unreachable). [30], [31], [35] and [37] were checked at abstract level or little more; [38]–[40] only as records, and no finding rests on them.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- Items P-23 and P-25 rest on judgement without a verified benchmark.
