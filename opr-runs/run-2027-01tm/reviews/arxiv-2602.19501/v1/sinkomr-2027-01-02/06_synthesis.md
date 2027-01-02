# Review of "Anisotropic magnetoresistance and magnetic field-tunable Weyl nodes in Weyl metal SrRuO3 thin films"

| | |
|---|---|
| Paper | arXiv:2602.19501v1 |
| Notices on the paper | none found on the arXiv page; journal version (doi:10.1038/s41535-026-00882-8, April 2026) showed no correction or retraction notice |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures magnetoresistance (MR) and Hall resistivity of one 13.7 nm SrRuO3 film with a radial ("sunbeam") Hall-bar device, as a function of current direction α and in-plane field direction φ. The measurements stand: a negative MR with field along the current, strongly anisotropic φ dependences, and a fourfold component at low temperature. The mechanism does not. The weak-field chiral-anomaly formula is applied far beyond the quantum limit set by the paper's own numbers; the calculated Weyl nodes predict weak effects at α = 22.5°, where the data show a large negative MR; and only the noncrystalline form of anisotropic MR (AMR) is excluded. The single most important reason is that nothing measured separates a chiral anomaly from ordinary magnetic sources of negative MR.

**In plain language.** The authors passed current through a thin magnetic oxide in many directions and saw that a magnetic field can lower its resistance. They attribute this to an exotic quantum effect linked to special points in the electronic structure. The measurements look informative, but they do not show that this effect is the cause. Several statements in the text also disagree with the paper's own plots.

## 2. What the paper establishes

- The film has low residual resistivity and a 19 % in-plane resistivity anisotropy that follows cos 2α (A-01, A-02, A-03, A-05). The radial device is a well-chosen design for this.
- Negative MR occurs with field along the current for α = 0° and 90° (B-01), with angle dependences far from a simple form (B-03) and a 4φ harmonic that is largest at 2–5 K (B-04).
- The MR at field perpendicular to current changes sharply below 25 K (C-01), and the change in conductivity is far too large for weak localization (E-02). Domain walls are not present at the high fields used (E-06).
- Within the stated DFT+U model, Weyl-node energies depend strongly on the magnetization direction (D-02, D-03).
- Tracing Fig. 3 independently reproduces the twofold amplitudes and phases of Fig. 4, so those parameters are consistent with the plotted data.

## 3. Main problems

### 3.1 Critical

#### I-1: The chiral-anomaly attribution is not isolated (E-04, E-03)

Negative MR with H ∥ I is observed, but negative MR of comparable size also appears with H ⊥ I (−0.18 and −0.10 at 25 K, Fig. 4a), where the anomaly term vanishes. At 2 K the H ⊥ I values are near zero, a contrast that AMR can also produce. Spin-disorder and AMR contributions are not subtracted. The supporting estimate uses β(µ0H)², valid only for µ ≫ ħωc [C-001]. With the paper's ε−εF = 2.66 meV and υ = 1.34×10⁵ m/s the quantum limit is reached near 0.3 T, and the quantum-limit expression with the paper's τ = 11.4 ps gives about 23 times less conductivity than fitted (calculation of this review). Matching it would need a longer τ, so τinter ≫ τintra is not disproved, but no lifetime can be extracted. The velocity comes from a surface-orbit analysis with µ = 15.4 meV [C-003]. Rao et al. [C-005], cited by the paper in support, attribute their negative MR to spin fluctuations and AMR. Takiguchi et al. [C-006] do attribute negative MR in SrRuO3 to the anomaly, so a contribution is plausible. Resolution: separate the isotropic and anisotropic parts and use a transport model valid in the actual regime.

#### I-2: The Weyl-node calculation does not account for the α dependence (E-05)

Fig. 5(d) has no node within about 50 meV at αM = 22.5°, the same distance the paper says suppresses the anomaly at 45°. Yet the α = 22.5° device with H ∥ I shows Δρxx/ρxx = −0.14, against −0.03 at 45° and −0.13 at 90° (traced from Fig. 3, 2 K, 12 T). If M does not follow H (I-6), the assignment αM = α fails for all devices; for H at 22.5° the uniaxial estimate gives an in-plane M direction near 29° and a 19° out-of-plane tilt, which no calculation covers. Resolution: compute conductivity versus α and φ with the actual M and compare with all four devices.

#### I-3: The abstract's two named ingredients are not shown to explain the angle dependence (F-03)

The anomaly is not isolated (I-1), and the route for the resistivity anisotropy into the Hall angle dependence does not work (I-7).

### 3.2 Major

#### I-4: Low-temperature growth of the anisotropy comes from the perpendicular channel (C-02, E-09)

Below 25 K the negative MR at H ∥ I shrinks (α = 90°: −0.21 to −0.15; α = 0°: −0.30 to −0.28). |ΔMR| grows because the H ⊥ I negative MR disappears. For α = 90°, ΔMR at 100 K equals its 2 K value. "Growing NLMR" is contradicted by Fig. 4(a); "entry into the chiral-anomaly-dominant regime" is not established by it.

#### I-5: Statements about the angle data and fit parameters disagree with the figures (B-05, C-03, C-04)

- At α = 22.5° the MR is −0.14 with H ∥ I and about −0.01 with H ∥ [1-10]o, against the statement that negative MR occurs along [001]o or [1-10]o rather than at H ∥ I.
- Above 25 K, Fig. 4(b),(c) give C2T/C2L of 0.73–1.8 (about 3 at 180 K), not "≈ 1", and C4φ of up to 27 % of C2L at 50 K, not "vanishing".
- The 2–5 K ratios (0.2, 2.3) hold, but no data between 5 and 50 K locate a rapid change at 25 K.

#### I-6: Magnetization is assumed to follow the field, and the fourfold term is read as forbidden (D-01, C-06)

With a 10 T anisotropy field and an easy axis 20° off the normal, a uniaxial estimate puts M about 25° from H at 12 T for H ∥ [1-10]o (aligned only near [001]o). A monoclinic lattice does not forbid fourth-order AMR terms [C-013], and a lagging M also produces 4φ harmonics. Resolution: measure M(φ) at 12 T.

#### I-7: The built-in anisotropic field cannot set the Hall angle dependence (E-07)

Fig. 3 plots the change from zero field, so a field-independent term cancels. The formula also has the high-resistivity axis along [001]o, whereas Fig. 1(d) has it along [1-10]o.

#### I-8: Only noncrystalline AMR is excluded (F-02)

The dashed curves of Fig. 3 are noncrystalline AMR. Crystalline AMR, which the paper's own fit uses and which is established for SrRuO3 [C-004], allows unequal longitudinal and Hall amplitudes. "Incompatible with conventional AMR" should read "with noncrystalline AMR alone".

## 4. Minor and cosmetic points

- A-04: the correlation origin of the anisotropy is untested.
- B-02: the α = 0° parabola departs from the data near 3–7 T.
- C-05: Fig. 4(c) shows a 31° phase difference, not π/4.
- C-07: cos4φ should be crystal-referenced, cos4(φ+α); amplitudes are in arbitrary units with no offset; traced α = 0° C4/C2 is −0.24 against −0.42.
- E-01: the current-jetting test could not be seen.
- F-01: current-direction AMR studies of SrRuO3 exist [C-004].
- Wording: "εF = 1.34×10⁵ ms⁻¹" is a velocity; "inversely proportional to the energy difference" (p. 1) should be to its square; Code availability names WIEN2k, Methods VASP; "(VASP) [38]" is stray; the supplementary link is a placeholder; ρxy and ρyx are mixed.
- The zero-field anisotropy analysis of Fig. 1(d) already appears in ref. 18 [C-007]; say so.

## 6. References

Refs. 9, 10 support the formula only at weak field [C-001, C-002]. Ref. 12 supplies numbers for a different electronic state [C-003]. Ref. 37 supports negative MR but attributes it to spin fluctuations and AMR, not the anomaly [C-005]. Ref. 38 supports an anomaly claim in SrRuO3, with linear rather than quadratic field dependence [C-006]. Ref. 18 supports the easy axis [C-007]; ref. 39 supports the anisotropy field, and its wall resistance gives a smaller margin than stated [C-008]. Ref. 22 was read as abstract only [C-004]; ref. 30 abstract only [C-009]; ref. 31 not read [C-010]. Uncited relevant work: Genish et al. on in-plane resistivity anisotropy of SrRuO3 [C-011].

## 7. Methods

Sound: one-film radial device; unsymmetrized loops shown; DFT setup described. Gaps: no separation of MR sources; jetting test not visible [C-012]; transport model outside its regime; AMR fit without uncertainties or residuals [C-013]; M direction not measured; no U or structure test of node energies; one film.

## 8. What would settle the open questions

The smallest set for the Critical findings is the first two.

1. Decompose ρ(H, T, φ) into isotropic, AMR and (E·B) parts on all devices, with M(φ) measured.
2. Predict magnetoconductivity versus α from the calculated nodes in the correct quantum regime, including α = 22.5°.
3. A global crystalline-AMR fit with parameters, uncertainties and residuals.
4. Temperatures between 5 and 50 K.
5. Release the supplementary notes (jetting test, anisotropy field) and raw sweeps.
6. A U and strain scan of node energies.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: large negative longitudinal MR | established |
| B-03: unusual φ dependences at low T | established |
| B-04: fourfold component at low T | established |
| C-04: low-T ratios 0.2 and 2.3 with rapid change | established in part |
| D-02: Weyl nodes vary with M (calculation) | established |
| E-04: negative MR due to the chiral anomaly | not established |
| E-05: unified Weyl-node-tuning picture | contradicted |
| F-02: incompatible with conventional AMR | established in part |
| F-03: anomaly and anisotropy play important roles | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film quality | 1 | Supported | none | High |
| A-02 | anisotropy magnitude | 1 | Supported | none | High |
| A-03 | size relative to AHE | 1 | Supported | none | Medium |
| A-04 | origin of the anisotropy | 2 | Partially Supported | Minor | Medium |
| A-05 | single domain | 1 | Supported | none | Medium |
| B-01 | negative MR with H ∥ I | 1 | Supported | none | High |
| B-02 | H² form of σxx | 2 | Partially Supported | Minor | High |
| B-03 | unusual angle dependence | 2 | Supported | none | High |
| B-04 | fourfold component at low T | 2 | Supported | none | High |
| B-05 | where the negative MR occurs | 1 | Contradicted | Major | High |
| C-01 | T dependence at H ⊥ I | 1 | Supported | none | High |
| C-02 | growing negative longitudinal MR | 2 | Contradicted | Major | High |
| C-03 | ratio ≈ 1 and no fourfold term above 25 K | 2 | Contradicted | Major | High |
| C-04 | low-T ratios of 0.2 and 2.3 | 2 | Partially Supported | Major | High |
| C-05 | phase difference of π/4 | 2 | Contradicted | Minor | High |
| C-06 | fourfold term incompatible with monoclinic symmetry | 2 | Unsupported | Major | High |
| C-07 | the fitting formula | 1 | Partially Supported | Minor | Medium |
| D-01 | M follows H at 10 T and above | 2 | Partially Supported | Major | Medium |
| D-02 | Weyl nodes vary with M direction | 2 | Supported | none | Medium |
| D-03 | node energies at 0° and 45° | 2 | Supported | none | Medium |
| E-01 | current jetting excluded | 2 | Cannot Evaluate | Minor | Medium |
| E-02 | not weak localization | 1 | Supported | none | High |
| E-03 | τinter bound of 12 ps | 2 | Unsupported | Major | High |
| E-04 | negative MR due to the chiral anomaly | 2 | Unsupported | Critical | Medium |
| E-05 | unified picture through Weyl-node tuning | 2 | Contradicted | Critical | High |
| E-06 | domain walls negligible | 1 | Supported | none | Medium |
| E-07 | built-in field dictates Hall angle dependence | 2 | Contradicted | Major | High |
| E-08 | Hall proportional to sin α | 1 | Supported | none | High |
| E-09 | chiral-anomaly-dominant regime below 25 K | 2 | Unsupported | Major | High |
| F-01 | no prior current-orientation study | 2 | Partially Supported | Minor | Medium |
| F-02 | incompatible with conventional AMR | 2 | Partially Supported | Major | High |
| F-03 | anomaly and anisotropy play important roles | 2 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. T. Son and B. Z. Spivak, Chiral anomaly and classical negative magnetoresistance of Weyl metals, Phys. Rev. B 88, 104412 (2013) | full_text | confirmed |
| C-002 | A. A. Burkov, Negative longitudinal magnetoresistance in Dirac and Weyl metals, Phys. Rev. B 91, 245157 (2015) | full_text | confirmed |
| C-003 | U. Kar et al., The thickness dependence of quantum oscillations in ferromagnetic Weyl metal SrRuO3, npj Quantum Mater. 8, 8 (2023) | full_text | confirmed |
| C-004 | N. Haham, Y. Shperber, J. W. Reiner and L. Klein, Low-temperature anisotropic magnetoresistance and planar Hall effect in SrRuO3, Phys. Rev. B 87, 144407 (2013) | abstract | confirmed |
| C-005 | R. A. Rao, D. B. Kacedon and C. B. Eom, Anisotropic magnetotransport properties of epitaxial thin films of conductive ferromagnetic oxide SrRuO3, J. Appl. Phys. 83, 6995 (1998) | abstract | confirmed |
| C-006 | K. Takiguchi et al., Quantum transport evidence of Weyl fermions in an epitaxial ferromagnetic oxide, Nat. Commun. 11, 4969 (2020) | full_text | confirmed |
| C-007 | U. Kar et al., Nonlinear and nonreciprocal transport effects in untwinned thin films of ferromagnetic Weyl metal SrRuO3, Phys. Rev. X 14, 011022 (2024) | full_text | confirmed |
| C-008 | L. Klein et al., Domain wall resistivity in SrRuO3, Phys. Rev. Lett. 84, 6090 (2000) | full_text | confirmed |
| C-009 | M. Oogane et al., Fourfold symmetric anisotropic magnetoresistance in half-metallic Co2MnSi Heusler alloy thin films, Jpn. J. Appl. Phys. 57, 063001 (2018) | abstract | confirmed |
| C-010 | M. Tsunoda et al., Anomalous anisotropic magnetoresistance in pseudo-single-crystal γ'-Fe4N films, Appl. Phys. Express 3, 113003 (2010) | metadata | unverified |
| C-011 | I. Genish, L. Klein, J. W. Reiner and M. R. Beasley, Determination of the resistivity anisotropy of SrRuO3 by measuring the planar Hall effect, arXiv:cond-mat/0609321 | full_text | confirmed |
| C-012 | S. Liang et al., Experimental tests of the chiral anomaly magnetoresistance in the Dirac-Weyl semimetals Na3Bi and GdPtBi, Phys. Rev. X 8, 031002 (2018) | full_text | confirmed |
| C-013 | P. Ritzinger and K. Výborný, Anisotropic magnetoresistance: materials, models and applications, R. Soc. Open Sci. 10, 230564 (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary notes were not read. arXiv v1 has none; the journal article links a supplementary PDF whose host was refused by this session's network settings.
- The journal version was compared only by text search of a few passages, not its figures.
- Refs. 22, 30, 37 were read as abstracts; ref. 31 as a record only. Other sources were read as arXiv versions.
- Values from figures were traced or read by eye; the tracing is this review's and carries about ±0.003 in Δρ/ρ.
- The magnetization-angle estimate uses a single-constant uniaxial model.
- Raw data and DFT inputs were not available.
