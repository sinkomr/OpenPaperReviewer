# Review of "Anomalously high quasiparticle thermal conductivity in the underdoped cuprate superconductor HgBa2CuO4+δ"

| | |
|---|---|
| Paper | arXiv:2607.06332v2 |
| Notices on the paper | none found (arXiv landing page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the thermal conductivity of one underdoped Hg1201 crystal (Tc = 76 K, p = 0.11), extrapolates a residual term κ0/T = 14 ± 2 mW/K²m, converts it to vF/vΔ = 23 ± 3 for one node per quadrant, and concludes, together with an earlier specific-heat result, that more than one Fermi-surface sheet crosses the nodal line. The measurement is sound and the residual term is large compared with underdoped YBCO; this review's refits of the figures reproduce the reported numbers. The step to extra nodes is not established. Thermal conductivity fixes only the sum of vF/vΔ over nodes, the gap slope vΔ of Hg1201 is not measured or discussed, and a single node with a gap set by Tc (Δ0 = 4kBTc) and the paper's own vF would give a ratio of about 23 (a scaling that fails for underdoped YBCO, so it is a possibility, not an expectation). The uncertainty on the headline ratio also leaves out the choice of field-extrapolation form and a possible scattering excess.

**In plain language.** The paper finds that a copper-oxide superconductor carries more heat at very low temperature than similar materials do, and reads this as a sign that its electrons form more groups than expected. The heat measurement holds up. The same number would also arise from one group of electrons if a property of the superconducting gap, not measured here, is smaller in this material. The earlier heat-capacity result does point to something extra, but it cannot say whether that extra part produces the heat flow.

## 2. What the paper establishes

- In finite field, κ/T of this crystal is linear in T and extrapolates cleanly (A-02); Tc and doping are documented (A-01), and the zero-field linear fit agrees with the in-field extrapolation within the errors (A-05).
- The universal-limit relation is correctly stated with its assumptions (B-01) [C-002].
- The crystal is clean by the cited measures (B-04) [C-011] [C-018].
- The value of vF/vΔ obtained under the one-node assumption is well above the YBCO and Bi2212 estimates near p = 0.1 (B-08) [C-006]. This survives the lower extrapolation (about 20) and a moderate scattering correction (about 15–17).
- The earlier specific heat requires more electronic states than the single quantum-oscillation pocket (C-03) [C-001] [C-019].
- The comparisons with YBCO (D-03) and with the Yamaji-effect pocket size (D-04) are as stated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Extra nodes are not separated from a small gap slope (C-01, C-02, C-06)

κ0/T measures the sum over nodes of vF/vΔ (plus the inverse) [C-002]. The paper assigns the excess over YBCO and Bi2212 to more nodes, which takes vΔ in Hg1201 to be like theirs (Sec. III, p. 4). With the paper's Δ0 = 25 meV and vF = 2.5×10^5 m/s, and kF ≈ 0.7 Å⁻¹ taken from a study of other cuprates [C-006], a simple d-wave gap gives vF/vΔ = ħkF vF/2Δ0 ≈ 23. Scaling the Hg1201 ARPES value of 18 at Tc = 95 K [C-009] with Tc gives about 22.5 ± 2. Raman scattering on Hg1201 reports a nodal energy scale that falls with Tc on underdoping [C-008]; turning that into a gap slope needs a model, and ARPES measures the gap away from the node with its own assumptions, so these are indications, not proof that vΔ is small. In YBCO κ0 implies the opposite trend of vΔ [C-006], and the same Tc-based estimate would give about 27 for YBCO at Tc = 62 K against a measured 8. The authors can reply that their comparison at equal doping (Fig. 3) is the natural expectation; Hg1201 would have to differ from YBCO in its gap, which would itself be a finding. The paper's own Hg1201 ARPES point (18 at p = 0.144) already lies above the other cuprates there, so that possibility is not remote. The specific heat does require extra states [C-001] but is a normal-state quantity that cannot show whether they carry nodes; the same study allows open bands as well as closed pockets and does not say whether they carry nodes.

What would resolve it: a near-nodal gap-slope measurement on Hg1201 near Tc = 76 K. A ratio near 10 for one node would support extra nodes; a ratio near 23 would remove the need for them.

#### I-2: The one-node value and its uncertainty rest on an incomplete universal-limit and extrapolation argument (B-06, B-07)

By the fit, ħΓ/Δ0 ≈ 0.12, or ħΓ/kBTc ≈ 0.46. The cited controls show κ0/T rising by up to 30–50 % above its universal value at such rates [C-003] [C-004], although the paper describes the dependence as weak. An excess of that size would turn vF/vΔ = 23 into about 15–17. A reply is available in one of the paper's sources: the 1040 Å thermal-Hall mean free path [C-011] corresponds to about 0.12 in ħΓ/kBTc, where the excess is negligible. Other cited work points the other way: quantum-oscillation data give about 0.4 (85 Å) [C-019] and 0.7 (Dingle temperature 18 K) [C-018]. These normal-state rates include small-angle scattering and probably overstate Γ, so the matter is open; the paper discusses none of these numbers as a bound. Separately, A + B√B fitted to the four field points gives 12.6 instead of 14.3 (vF/vΔ ≈ 20, at the lower edge of the quoted interval), and the ±3 is not stated to include either effect.

What would resolve it: Γ from an independent measurement with a stated bound on the excess, and more fields below 1 T.

## 4. Minor and cosmetic points

- C-07: the outlook that the findings should apply to cuprates generally rests on one crystal at one doping, and the paper reports that YBCO shows no similar enhancement. The sentence is hedged and followed by the caveat that materials may differ (Sec. IV, p. 5), and no other conclusion depends on it.
- C-04: m* = 2.7 m0 gives γ = 4.0, not 3.7 mJ/K²mol; 3.7 goes with m* = 2.45 m0 [C-001]. The measured γ is then 3.0 times the single-pocket value.
- C-05: the remainder 7.9 ± 1.8 omits the ±1.3 of the subtracted term; about ±2.2.
- B-02: a √B extrapolation gives 12.6; the model choice is not in the error.
- B-03: 4kBTc at 76 K is 26.2 meV, not 25; the inferred rate is model dependent.
- B-05: the sources call the rise slight or modest [C-020], but it reaches 40–50 % near ħΓ/kBTc = 0.6 [C-003] [C-004].
- B-09: a pocket cyclotron mass does not fix the nodal vF; the ARPES data [C-009] [C-016] give no Hg1201 nodal velocity near p = 0.11.
- A-03, A-04: the decoupling explanation is likely but its parameters are not reported, and the curve crossing is not direct evidence.
- D-01: that the charge-order hole pockets miss the nodal line is asserted without a construction and could not be evaluated.
- D-02: the source supports "among the shortest" correlation lengths [C-014].

## 6. References

Deep-dives are in 04_references. Refs 8, 34 and 35 support their use; ref 34 is a reanalysis of published YBCO data [C-005], not an independent measurement. Ref. 21 supports extra states but says nothing about nodes, and is paired with the wrong mass in one sentence. Refs 4 and 32 support a slow rise of κ0/T with scattering, not independence at the paper's rate. Ref. 24 supports cleanliness; its vF is an assumed value. Ref. 27 supports the fit function, not its regime here. Ref. 44 supports "among the shortest". The Raman study of Hg1201 by Le Tacon et al. [C-008] is not cited and bears on vΔ. Ref. 33 calls the dependence in Sr2RuO4 weak and adds one sample [C-020].

## 7. Methods

Sound: in-field thermometer calibration and field-cooling procedure; linear temperature extrapolation in field, which the refit of the plotted points confirms; disclosed fit ranges and forms. Gaps: no separate geometric-factor uncertainty or contact resistances; field extrapolation with one model; universal-limit regime argued loosely; no independent gap slope; one crystal; a few derived numbers to correct; no data statement. Details are in 05_methods.

## 8. What would settle the open questions

1. Near-nodal gap slope of Hg1201 near p = 0.11 (ARPES or B2g Raman). This is the smallest set that resolves I-1.
2. An independent scattering rate (mean free path, Dingle temperature) with a bound on the excess in κ0/T; Zn or irradiation series as a direct test (I-2).
3. κ0(B)/T at several fields below 1 T (I-2, B-02).
4. A second Hg1201 doping or a second single-layer cuprate (C-07).
5. Recomputed γ, Δ0 and error on the second-sheet term, and the data deposited.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: vF/vΔ = 23 ± 3 for one node | established in part |
| B-08: larger than other cuprates at this doping | established |
| C-01: hard to explain with one pocket | established in part |
| C-02: more than one sheet crosses the nodal line | established in part |
| C-03: more than the single pocket (from specific heat) | established |
| C-06: extra nodal sheets most natural | established in part |

For C-02 and C-06, the part established is that extra nodal sheets are a possible explanation; the data do not prefer it over a small gap slope with extra states that carry no nodes.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc = 76 K and p = 0.109 | 1 | Supported | none | Medium |
| A-02 | In-field κ/T extrapolates linearly | 1 | Supported | none | High |
| A-03 | B = 0 downturn likely from decoupling | 2 | Partially Supported | Minor | Medium |
| A-04 | Curve crossing is direct evidence of weaker coupling | 2 | Unsupported | Minor | Medium |
| A-05 | B = 0 linear fit agrees with in-field value | 1 | Supported | none | High |
| B-01 | Eq. 1 gives vF/vΔ | 1 | Supported | none | High |
| B-02 | κ0/T = 14 ± 2 | 2 | Partially Supported | Minor | Medium |
| B-03 | ħΓ/Δ0 ≈ 0.12 | 1 | Partially Supported | Minor | Medium |
| B-04 | Sample is clean | 1 | Supported | none | Medium |
| B-05 | Weak scattering dependence elsewhere | 2 | Partially Supported | Minor | Medium |
| B-06 | Universal regime applies | 2 | Partially Supported | Major | Medium |
| B-07 | vF/vΔ = 23 ± 3 for one node | 2 | Partially Supported | Major | Medium |
| B-08 | Larger than other cuprates near p = 0.11 | 2 | Supported | none | Medium |
| B-09 | Masses suggest smaller vF | 2 | Unsupported | Minor | Medium |
| C-01 | Hard to explain with one pocket | 3 | Partially Supported | Major | Medium |
| C-02 | More than one sheet crosses nodal line | 3 | Partially Supported | Major | Medium |
| C-03 | More than the single pocket | 2 | Supported | none | Medium |
| C-04 | Single-pocket γ = 3.7 with m* = 2.7 | 1 | Contradicted | Minor | High |
| C-05 | Parameters of the extra sheet | 2 | Partially Supported | Minor | High |
| C-06 | Extra nodal sheets most natural | 3 | Partially Supported | Major | Medium |
| C-07 | Result applies to cuprates generally | 3 | Unsupported | Minor | Medium |
| D-01 | CDW hole pockets miss the nodal line | 2 | Cannot Evaluate | Minor | Low |
| D-02 | Hg1201 has the shortest CDW length | 1 | Partially Supported | Minor | Medium |
| D-03 | YBCO shows no such enhancement | 1 | Supported | none | Medium |
| D-04 | Yamaji pockets differ from oscillation pockets | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Girod et al., High density of states in the pseudogap phase of the cuprate superconductor HgBa2CuO4+δ from low-temperature normal-state specific heat, Phys. Rev. B 102, 014506 (2020) | full_text | corrected |
| C-002 | Durst and Lee, Impurity-induced quasiparticle transport and universal-limit Wiedemann-Franz violation in d-wave superconductors, Phys. Rev. B 62, 1270 (2000) | full_text | confirmed |
| C-003 | Taillefer et al., Universal Heat Conduction in YBa2Cu3O6.9, Phys. Rev. Lett. 79, 483 (1997) | full_text | confirmed |
| C-004 | Suzuki et al., Universal Heat Transport in Sr2RuO4, Phys. Rev. Lett. 88, 227004 (2002) | full_text | confirmed |
| C-005 | Li et al., Low-temperature phonon thermal conductivity of single-crystalline Nd2CuO4: Effects of sample size and surface roughness, Phys. Rev. B 77, 134501 (2008) | full_text | confirmed |
| C-006 | Sutherland et al., Thermal conductivity across the phase diagram of cuprates: Low-energy quasiparticles and doping dependence of the superconducting gap, Phys. Rev. B 67, 174520 (2003) | full_text | confirmed |
| C-007 | Kübert and Hirschfeld, Quasiparticle Transport Properties of d-Wave Superconductors in the Vortex State, Phys. Rev. Lett. 80, 4963 (1998) | full_text | confirmed |
| C-008 | Le Tacon et al., Two energy scales and two distinct quasiparticle dynamics in the superconducting state of underdoped cuprates, Nature Physics 2, 537 (2006) | full_text | confirmed |
| C-009 | Vishik et al., Angle-resolved photoemission spectroscopy study of HgBa2CuO4+δ, Phys. Rev. B 89, 195141 (2014) | full_text | confirmed |
| C-010 | Smith et al., Origin of anomalous low-temperature downturns in the thermal conductivity of cuprates, Phys. Rev. B 71, 014506 (2005) | full_text | confirmed |
| C-011 | Altangerel et al., Thermal Hall conductivity in the strongest cuprate superconductor: Estimate of the mean free path in the trilayer cuprate HgBa2Ca2Cu3O8+δ, Phys. Rev. B 112, 014522 (2025) | full_text | confirmed |
| C-012 | Oliviero et al., Magnetotransport signatures of antiferromagnetism coexisting with charge order in the trilayer cuprate HgBa2Ca2Cu3O8+δ, Nature Communications 13, 1568 (2022) | full_text | confirmed |
| C-013 | Oliviero et al., Charge order near the antiferromagnetic quantum critical point in the trilayer high Tc cuprate HgBa2Ca2Cu3O8+δ, npj Quantum Materials 9, 75 (2024) | full_text | confirmed |
| C-014 | Uchida, Ubiquitous Charge Order Correlations in High-Temperature Superconducting Cuprates, J. Phys. Soc. Jpn. 90, 111001 (2021) | full_text | confirmed |
| C-015 | Chan et al., Observation of the Yamaji effect in a cuprate superconductor, Nature Physics 21, 1753 (2025) | full_text | confirmed |
| C-016 | Vishik et al., Doping-Dependent Nodal Fermi Velocity of the High-Temperature Superconductor Bi2Sr2CaCu2O8+δ Revealed Using High-Resolution Angle-Resolved Photoemission Spectroscopy, Phys. Rev. Lett. 104, 207002 (2010) | full_text | corrected |
| C-017 | Doiron-Leyraud et al., Hall, Seebeck, and Nernst Coefficients of Underdoped HgBa2CuO4+δ: Fermi-Surface Reconstruction in an Archetypal Cuprate Superconductor, Phys. Rev. X 3, 021019 (2013) | full_text | confirmed |
| C-018 | Barišić et al., Universal quantum oscillations in the underdoped cuprate superconductors, Nature Physics 9, 761 (2013) | full_text | confirmed |
| C-019 | Chan et al., Single reconstructed Fermi surface pocket in an underdoped single-layer cuprate superconductor, Nature Communications 7, 12244 (2016) | full_text | confirmed |
| C-020 | Hassinger et al., Vertical Line Nodes in the Superconducting Gap Structure of Sr2RuO4, Phys. Rev. X 7, 011032 (2017) | full_text | confirmed |
| C-021 | Correction for Bonetti et al., Proc. Natl. Acad. Sci. U.S.A. 122 (2025), a notice on Ref. 50 | metadata | unverified |

## Appendix C: Limits of this review

- The published version (Physical Review B 114, 274501) was not opened or compared; this review is of arXiv v2.
- Outside sources were read as arXiv versions, not as published.
- Several low-priority references were checked only as records or not at all (see Phase 1). The correction notice on Ref. 50 (C-021) was seen only as a record; no verdict rests on it.
- Raw data are not available. Values were recovered from the vector figures.
- The estimate of kF used for Hg1201 comes from a study of other cuprates; the single-node estimate of about 23 moves in proportion to kF and vF and inversely with Δ0, and assumes a simple d-wave gap up to the antinode.
- D-01 could not be evaluated.
