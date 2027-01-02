# Review of "Spin nematic liquid crystal and scalar spin chirality in tetragonal lattice YbMnBi2"

| | |
|---|---|
| Paper | arXiv:2608.11776v1 (published version Phys. Rev. X 16, 041001 (2026) not opened) |
| Notices on the paper | none found (arXiv abstract page; Crossref record of the published DOI) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports polarized and unpolarized neutron scattering, crystal-field spectroscopy, photoemission and Hall data on YbMnBi2 and CaMnBi2, and argues that a dynamic spin nematic phase in YbMnBi2, acting with Yb moments in a field, produces scalar spin chirality and hence anomalous Hall and Nernst effects. The c-axis C-type order, the Néel temperatures, the Yb3+ crystal-field excitations and a sizeable Hall anomaly stand. A spin-space anisotropy of the paramagnetic fluctuations near T_N is seen, at modest significance. The nematic phase, the chirality mechanism and the Nernst part do not stand. The main reason: anisotropy between M_a and M_b at a wave vector (1,0,L) is already allowed by tetragonal symmetry with spin-orbit coupling, and no chirality is measured.

**In plain language.** The authors measured how magnetic fluctuations in a crystal point in different directions, and how the crystal deflects electric current in a magnetic field. Some direction dependence is seen, but it does not show that a new kind of order has formed, since the crystal's symmetry already permits it. The proposed link between that effect and the electrical signal is a hypothesis without a direct measurement.

## 2. What the paper establishes

- Both compounds refine in P4/nmm (A-01) and order as C-type antiferromagnets with moments along c, T_N ≈ 290 K (Yb) and 270 K (Ca) (B-02; B-01 in its non-strict form).
- Large canting of the kind proposed from ARPES (about 10°) is absent (part of B-05).
- Below T_N the excitations of YbMnBi2 are gapped, transverse spin waves (C-11).
- Near T_N at about 2 meV, fluctuations at (1,0,L) are anisotropic in spin space in YbMnBi2, for the fitted range of the scale ratio (C-01, C-05 in narrowed form), which is consistent with tetragonal symmetry (C-09).
- Yb3+ crystal-field excitations exist (F-02), and the quoted crystal-field parameters reproduce the measured levels, intensity ratios and g factors on recalculation (F-03).
- The nematic–chirality coupling term written down is symmetry-allowed (G-01).
- YbMnBi2 has a Hall anomaly several times that of CaMnBi2 up to 400 K (parts of E-02, E-03). The raw Hall curves are shown, which made the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: Anisotropy is not evidence of a spin nematic phase (C-02, C-10)

M_a and M_b at Q = (1,0,L) are related by C4 to the components at (0,1,L), not to each other, so M_a ≠ M_b is allowed in an ordinary tetragonal paramagnet with spin-orbit coupling. The paper itself states that the anisotropy is locked to Q and breaks no tetragonal symmetry. No order parameter, transition or anomaly marks 400 K. The paper's expectation that the transverse components stay equal, "similar to spin excitations in AFM ordered BaFe2As2", runs against its own ref. 50, which reports M_c > M_b > M_a in the ordered state and M_a > M_b ≈ M_c developing on cooling in paramagnetic tetragonal BaFe2As2, and discusses the latter as a spin-orbit effect (C-001). Refs. 49, 51 and 56, cited with it, were not opened. The paper's definition of a spin nematic as broken spin-rotation symmetry does not help, since spin-orbit coupling has already broken that symmetry. What would resolve it: an onset in a quantity that symmetry forbids in the parent phase, such as a B1g nematic susceptibility or in-plane torque.

#### I-2: No measurement links chirality to the Hall or Nernst signals (G-03, E-04, G-04)

Scalar spin chirality is not measured. No Nernst data are shown for either compound. The Hall anomaly is about 85% of its maximum at 220 K, where M_a−M_b at 230 K is 40 ± 70 and the spins are gapped, so the stated account (gap suppresses nematic order and therefore the AHE) conflicts with Fig. 1f and 3o. Earlier work attributes the YbMnBi2 signals to Berry curvature of canted moments (C-002), a route the present canting bound does not close (I-6). What would resolve it: an AHE that tracks Yb3+ content or a chirality-sensitive observable, and Nernst data on both compounds.

#### I-3: The Landau analysis does not yield the Hall response (G-02)

The induced chirality is linear in B with or without the nematic term, so nothing in Eq. (4) gives a rapid rise. A Hall signal needs uniform chirality, but the order is placed at finite Q with α(0) = 0, whose induced chirality averages to zero. The stated sign α(|Q|≠0) < 0 with μ² = α(T − T_S) would order the system above T_S. What would resolve it: a computed ρ_AHE(B, T).

### 3.2 Major

#### I-4: The attribution to Yb is not isolated (C-03)

Spin-space anisotropy of spin-orbit (or dipolar) origin, seen in the Yb compound and not resolved in the Ca compound, is a fair statement. That Yb causes it is not shown: the two compounds differ in 4f magnetism, lattice constant, T_N and sample assembly, and Bi gives large spin-orbit coupling to both. What would resolve it: a substitution series or a calculated anisotropy.

#### I-5: The decomposition behind the anisotropy and its CaMnBi2 control (C-01, C-08)

M_a is obtained only from (1,0,2), with weight 0.41, after subtracting M_c and applying a fitted intensity ratio r. Reading Fig. 3b,f at 2 meV and 300 K, M_a−M_b is roughly 460–540, 270–340 and 190–260 for r = 0.70, 0.78 and 0.82 and vanishes near r = 0.94–0.98; the authors' global fit is r = 0.75 ± 0.02, and pointwise r at 1–3 meV is 0.95–1.1 with large errors. The sign is therefore stable over the authors' range, but the size and significance depend on r, and it is not stated that its error is propagated. Above 4 meV the raw cross sections fit isotropy, but the derived M_a−M_b swings between about +570 and −270, more than its error bars allow and as large as the 2 meV signal. The CaMnBi2 null would show an effect of the Yb size but has errors of about a quarter of M_c and no stated limit. What would resolve it: a third wave vector or an independently fixed r, with propagated errors.

#### I-6: The canting bound is not shown (B-01, B-03, B-05)

The intensities quoted on p. 24 give about 5×10⁻⁵ μB, not the stated 0.009 and 0.019 μB, so they are on mixed scales or misprinted. The plotted residuals at (0,0,1), about ±20 counts/min against 5500 at (1,0,0), correspond by a peak-height estimate (m_ab/m_c = sqrt(0.34 × 20/5500)) to about 0.12 μB or 2° (about 1.4–1.7° from the one-sided σ_x−σ_z residual alone). The 2° Weyl threshold (C-003) is then not beaten, and the cited earlier work gives 3° (C-004) and about 2° (C-005), not 0.3°. Counting times are not given; longer counting could support a tighter bound than this estimate. What would resolve it: integrated intensities with errors.

#### I-7: Hall processing and statements about the Hall data (E-01, E-03, E-05)

Extended Data Fig. 2d shows ρ_cb of YbMnBi2 flattening and staying flat to 9 T at 260–380 K, yet Fig. 1c,d show the anomalous part returning to zero by 7–9 T. At 400 K the plotted result matches the raw curve minus a line from the origin to the 9 T point, not the stated high-field background. The Hall anomaly is still 5 μΩ cm at 400 K, the highest temperature measured, so an onset near 400 K is not shown, and CaMnBi2 has about 1.5 μΩ cm above T_N, so the effect is not absent there. What would resolve it: release of the traces and subtracted backgrounds, and data above 400 K.

![Raw and subtracted Hall resistivity of YbMnBi2](figures/hall_raw_vs_subtracted.png)

*Left: raw curves stay flat to 9 T at most temperatures from 260 K. Right: the paper's anomalous part returns to zero at high field. From Extended Data Fig. 2d and Fig. 1c of Xie et al., arXiv:2608.11776v1; cropped, resized, placed side by side and labelled.*

#### I-8: Yb3+ fraction (F-01)

The XPS fit has a Yb2+ 4d3/2 peak but treats its 4d5/2 partner, which should be stronger, as too small to see. Half of the Yb as free Kramers doublets (2.22 μB) would give about 0.039 μB per formula unit at 7 T and 300 K, above the whole measured 0.023. What would resolve it: a bulk valence measurement with a quoted fraction.

#### I-9: Crossover at 400 K in the unpolarized data (D-02)

Correlation lengths and intensities vary smoothly through 400 K.

## 4. Minor and cosmetic points

- C-04: above 4 meV the raw cross sections fit isotropy; the derived M_a scatters well beyond its errors.
- G-06: the ring-exchange origin is a conjecture with no estimate, and the cited models are spin-1/2, rotation-invariant ones (C-010, C-011).
- A-02: assignment of forbidden reflections to defects is untested.
- A-03: Bi2 occupancy 0.974(2) and 0.980(3) against a quoted 0.5% bound on deficiency.
- B-04: magnetization shows a weak net moment of order 4×10⁻⁴ μB; "strictly" holds at neutron sensitivity only.
- C-05, C-06, C-07: anisotropy marginal at 3 meV; 400 K described as isotropic while Fig. 3o shows 145 ± 60; no onset temperature determined.
- D-01: c-axis correlations at 450 K are weak, not absent.
- D-03: plotted correlation lengths equal 1/half-width in r.l.u., apparently missing 2π (ξ_H about 5 a, not 32 a, at 300 K).
- E-02: "one order of magnitude" holds for conductivity, not resistivity.
- E-06: exclusion of multiband effects rests on SmMnBi2.
- E-07: regime assignment depends on using in-plane σ_xx for a strongly anisotropic crystal.
- E-08: a different origin for the CaMnBi2 AHE is asserted.
- F-04: the reduced c-axis g factor does not explain the in-plane magnetization.
- G-05: collinear order excludes static chirality, not other AHE routes.
- Refs. 13 and 50 are the same paper; ref. 47's arXiv number is malformed; ref. 77 is JANA2006 while the text says JANA2020; p. 25 writes f²(Q2) for Q3; the 300 K U11 of Yb1 has a decimal error.

## 6. References

Supports: refs. 23, 36, 38, 40, 41, 43, 44. Supports in part: refs. 10, 11 (different models), 37 and 47 (canting bounds of 3° and about 2°, not 0.3°), 39, 55, 85 (another compound). Contradicts: ref. 50 for the BaFe2As2 expectation. All were read as preprints except ref. 85. Other references were checked for records only or not at all.

## 7. Methods

- Polarization analysis: sound design; M_a is fragile through r.
- Null results: systematic floor of several per cent visible in Fig. 2 and not discussed.
- Hall processing: raw data shown; subtraction in Fig. 1c,d does not match the description.
- Crystal field: sound and reproducible from the quoted parameters; XPS fit weaker.
- Symmetry analysis: allowed coupling correct; no Hall response derived.
- Samples and availability: thorough diffraction; data only on request.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1–3.

1. A symmetry-breaking observable with an onset temperature (nematic susceptibility or torque) in YbMnBi2.
2. AHE and Nernst data against Yb content, both compounds, with a chirality-sensitive or Berry-curvature-excluding test.
3. A computation giving ρ_AHE(B, T) from the proposed coupling.
4. A third wave vector, or an independent r, with propagated errors.
5. Integrated (0,0,1) intensities with counting times and errors.
6. Hall traces, backgrounds and measurements above 400 K.
7. Bulk Yb valence fraction.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: strictly c-axis collinear C-type order | established in part |
| B-02: T_N ≈ 290 K and 270 K | established |
| C-01: excitations turn anisotropic in plane on cooling | established in part |
| C-02: dynamic spin nematic phase around 400 K | not established |
| C-03: due to Yb spin-orbit coupling | established in part (spin-orbit origin; role of Yb not isolated) |
| C-08: CaMnBi2 isotropic, no nematic | established in part |
| E-03: AHE absent in CaMnBi2 | established in part (smaller, not absent) |
| E-04: compelling evidence for SSC-induced ANE | not established |
| G-02: coupling could explain the field dependence | not established |
| G-03: Yb moments and nematic induce SSC and AHE | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | nuclear structure | 1 | Supported | none | High |
| A-02 | origin of forbidden reflections | 2 | Partially Supported | Minor | Medium |
| A-03 | no Bi deficiency | 1 | Contradicted | Minor | High |
| B-01 | strictly collinear c-axis order | 2 | Partially Supported | Major | Medium |
| B-02 | Néel temperatures | 1 | Supported | none | High |
| B-03 | 0.3° canting bound | 2 | Unsupported | Major | Medium |
| B-04 | no c-axis ferrimagnetism | 2 | Partially Supported | Minor | Medium |
| B-05 | canting Weyl scenario ruled out | 2 | Partially Supported | Major | Medium |
| C-01 | anisotropy develops on cooling | 2 | Partially Supported | Major | Medium |
| C-02 | dynamic spin nematic phase | 3 | Unsupported | Critical | Medium |
| C-03 | origin in Yb spin-orbit coupling | 3 | Partially Supported | Major | Medium |
| C-04 | isotropy above 4 meV | 2 | Partially Supported | Minor | Medium |
| C-05 | anisotropy below 4 meV | 2 | Partially Supported | Minor | Medium |
| C-06 | isotropy at 400 K | 2 | Partially Supported | Minor | Medium |
| C-07 | onset and peak of anisotropy | 2 | Partially Supported | Minor | Medium |
| C-08 | CaMnBi2 isotropic | 2 | Partially Supported | Major | Medium |
| C-09 | C4 symmetry preserved | 1 | Supported | none | High |
| C-10 | BaFe2As2 baseline | 2 | Contradicted | Major | Medium |
| C-11 | spin gap below T_N | 1 | Supported | none | High |
| D-01 | c-axis correlations at 450 K | 1 | Partially Supported | Minor | Medium |
| D-02 | 2D to 3D crossover at T_S | 2 | Unsupported | Major | Medium |
| D-03 | correlation lengths | 2 | Contradicted | Minor | Medium |
| E-01 | AHE onset near 400 K | 2 | Unsupported | Major | High |
| E-02 | CaMnBi2 AHE ten times smaller | 2 | Partially Supported | Minor | High |
| E-03 | AHE absent in CaMnBi2 | 2 | Partially Supported | Major | High |
| E-04 | anomalous Nernst effect | 3 | Unsupported | Critical | High |
| E-05 | Hall background subtraction | 2 | Contradicted | Major | Medium |
| E-06 | upturn is an AHE | 2 | Partially Supported | Minor | Medium |
| E-07 | intrinsic regime | 2 | Partially Supported | Minor | Medium |
| E-08 | origin of CaMnBi2 AHE | 2 | Unsupported | Minor | Medium |
| F-01 | majority Yb3+ | 2 | Unsupported | Major | Medium |
| F-02 | CEF excitations show Yb3+ | 2 | Supported | none | Medium |
| F-03 | crystal-field ground state | 2 | Supported | none | Medium |
| F-04 | reconciling small susceptibility | 2 | Unsupported | Minor | Medium |
| G-01 | allowed coupling term | 2 | Supported | none | Medium |
| G-02 | coupling explains AHE field dependence | 3 | Unsupported | Critical | Medium |
| G-03 | SSC-induced AHE | 3 | Unsupported | Critical | High |
| G-04 | spin gap suppresses AHE | 2 | Contradicted | Major | Medium |
| G-05 | collinear order gives no SSC AHE | 2 | Partially Supported | Minor | Medium |
| G-06 | ring exchange enhanced by Yb | 3 | Unsupported | Minor | Medium |
| G-07 | new way to produce AHE | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li, Wang, Song, Man, Lu, Bourdarot, Dai, Spin excitation anisotropy in the paramagnetic tetragonal phase of BaFe2As2, Phys. Rev. B 96, 020404 (2017) | full_text | confirmed |
| C-002 | Pan et al., Giant anomalous Nernst signal in the antiferromagnet YbMnBi2, Nat. Mater. 21, 203 (2022) | full_text | confirmed |
| C-003 | Ni, Chen, Yao, Hou, Origin of the type-II Weyl state in topological antiferromagnetic YbMnBi2, Phys. Rev. B 105, 134406 (2022) | full_text | confirmed |
| C-004 | Soh et al., Magnetic structure and excitations of the topological semimetal YbMnBi2, Phys. Rev. B 100, 144431 (2019) | full_text | confirmed |
| C-005 | Sapkota et al., Peierls transition and magnetism in a Dirac semimetal: CaMnBi2, Phys. Rev. X 16 (2026) | full_text | confirmed |
| C-006 | Borisenko et al., Time-reversal symmetry breaking type-II Weyl state in YbMnBi2, Nat. Commun. 10, 3424 (2019) | full_text | confirmed |
| C-007 | Tang et al., Unconventional anomalous Hall effect and large anomalous Nernst effect in antiferromagnet SmMnBi2, Commun. Mater. 5, 89 (2024) | full_text | confirmed |
| C-008 | Guo, Li, Zhu, Behnia, Onsager reciprocal relation between anomalous transverse coefficients of an anisotropic antiferromagnet, Phys. Rev. Lett. 131, 246302 (2023) | full_text | confirmed |
| C-009 | Zaliznyak et al., Polarized neutron scattering on HYSPEC, J. Phys. Conf. Ser. 862, 012030 (2017) | full_text | confirmed |
| C-010 | Shannon, Momoi, Sindzingre, Nematic order in square lattice frustrated ferromagnets, Phys. Rev. Lett. 96, 027213 (2006) | full_text | confirmed |
| C-011 | Läuchli et al., Two-step restoration of SU(2) symmetry in a frustrated ring-exchange magnet, Phys. Rev. Lett. 95, 137206 (2005) | full_text | confirmed |
| C-012 | Sapkota et al., Signatures of coupling between spin waves and Dirac fermions in YbMnBi2, Phys. Rev. B 101, 041111 (2020) | full_text | confirmed |
| C-013 | Wang et al., Magnetotransport study of Dirac fermions in YbMnBi2 antiferromagnet, Phys. Rev. B 94, 165161 (2016) | full_text | confirmed |
| C-014 | Zhang et al., Anisotropic neutron spin resonance in underdoped superconducting NaFe1−xCoxAs, Phys. Rev. B 90, 140502 (2014) | full_text | confirmed |
| C-015 | Nagaosa, Sinova, Onoda, MacDonald, Ong, Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |

## Appendix C: Limits of this review

- The published Phys. Rev. X version was not opened (HTTP 403); findings apply to arXiv v1 and may have been addressed in it.
- Values were read from raster figures; typical reading uncertainty 2–5%.
- The r-sensitivity and canting estimates are the review's own approximate calculations; raw data are not available. They assume Mn2+ form-factor ratios between the two wave vectors used.
- Cited works were read as arXiv preprints, searched for the relevant passages. Refs. 57, 65, 78 and the background list were not opened.
- The ad hoc checklist items on XPS and Landau analysis rest on unverified judgement.
- The intake question was not asked (automated run).
