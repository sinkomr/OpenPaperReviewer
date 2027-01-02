# Review of "Superconductivity in the pressure-amorphized topological insulator CrP4"

| | |
|---|---|
| Paper | arXiv:2606.12241v1 (listed as published in Phys. Rev. B 113, 224516; the published text was not opened) |
| Notices on the paper | none found on the arXiv page or the Crossref record |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compresses CrP4 in diamond anvil cells and reports superconductivity once the crystal loses long-range order near 70 GPa, with Tc rising to about 4.8 K at 141.3 GPa. That central experimental result holds: resistance reaches zero, the transition moves down in a magnetic field, several runs agree in trend, and diffraction shows no crystalline peaks in that range. The framing is weaker than the measurements. CrP4 is a metal, not an insulator. The "quantum phase transition" at 15 GPa is a gradual change in the sign of dR/dT whose pressure differs between runs, and its stated electronic cause is not demonstrated. The calculated topological transitions rest on supplementary figures that could not be obtained. "First Cr-based amorphous superconductor" is not right as written, since superconducting amorphous Cr films were reported in 1986. No finding is Critical.

**In plain language.** Squeezing this material very hard turns it from an ordered crystal into a glass-like solid that conducts without resistance at a few degrees above absolute zero. That observation looks sound. Some of the larger labels attached to it (insulator, topological transitions, first of its kind, a special magnetic mechanism) go further than the evidence shown.

## 2. What the paper establishes

- **Superconductivity in compressed, XRD-amorphous CrP4** (G-01, B-05): zero resistance from 75.9 GPa with systematic field suppression.
- **Tc rising with pressure** to just under 5 K (B-06).
- **Crystal structure under pressure:** C2/c retained to 69 GPa with c the softest axis (D-01, D-03); Bragg peaks gone by 71 GPa and not recovered on release (D-04, D-05, D-06). Two independent XRD runs give a consistent P-V curve.
- **Hall effect:** the net response changes from hole-like to electron-like near 15 GPa and is small and nearly constant above 75 GPa (C-01, C-04). The plotted R_H agrees with the raw slopes.
- **Ambient characterization** (A-01, B-01) and the run 3 agreement in trend (B-07).
- **Calculation:** Cr 3d states dominate near E_F in the crystalline phase (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: CrP4 is not an insulator (E-02)

The title and abstract call CrP4 a topological insulator. The paper's own R(T) is metallic at low pressure (Fig. 2(a)) and its calculations show bands crossing E_F with electron and hole Fermi surfaces (Fig. 5(a)-(c)). The catalogue cited for the label lists CrP4 in its topological-insulator table in the symmetry-indicator sense, among entries with non-zero density of states at E_F [C-004]. Reference [60] calls it a topological semimetal [C-005]. What stands: a metal predicted to carry non-trivial band topology. **Resolve by** saying "topological metal/semimetal" and showing a continuous direct gap.

#### I-2: The 15 GPa "quantum phase transition" and its cause (B-04, C-03)

The sign of dR/dT changes gradually; in run 1 the low-temperature resistance at the maximum is only about 1.3 times the 300 K value, and no gap, activation law or critical scaling is shown. Run 2 is still partly metallic at 25.4 GPa, and the resistance maximum is at 34.6, about 46 and about 40 GPa in runs 1-3 (B-02, B-03). The 10 K resistance does rise about five- to tenfold with pressure, but continuously, without a transition criterion. Smooth XRD shifts argue against a structural cause, and R_H changes nearby, but the calculations stay metallic and no calculated resistivity or Hall trend is compared with data in the main text (the paper cites Figs. S5 and S12, not seen, for Fermi-surface changes up to 20 GPa). Disorder, grain boundaries and non-hydrostatic strain remain possible. **Resolve by** single-crystal or better-characterized transport to lower temperature, a stated pressure medium, two-band Hall analysis, and calculated transport against the data.

#### I-3: Topological transitions cannot be checked (E-03)

The Z2 sequence (1;000), (0;000), (1;000) at 0, 30 and 60 GPa rests on Figs. S15-S19, which were not obtainable. The main text calls the 30 GPa state "trivial insulating" while the compound is metallic in the calculations shown, and locates no gap closing. Since C2/c has inversion symmetry, parity eigenvalues at the eight time-reversal-invariant momenta would settle the indices [C-011], provided a direct gap exists everywhere. The ambient index agrees with the catalogue's class for CrP4 [C-004]; 30 and 60 GPa have no such check. The calculations concern the crystal, not the superconducting glass, which the paper states.

#### I-4: "First Cr-based amorphous superconductor" (G-02)

Superconductivity up to 1.14 K was reported in amorphous Cr films co-sputtered from Cr and BN in 1986 [C-001] (abstract read). The paper adds "To our knowledge" on p. 14 only. What stands is that pressure-amorphized CrP4 is a Cr-containing amorphous superconductor. A narrower priority statement may hold but was not verified here.

## 4. Minor and cosmetic points

- Run 2 resistances plotted in Fig. 3(d) lie a nearly constant 0.03 ohm (reading error about 0.005 ohm) below the same run's curves in Fig. 2(b) and 2(c), at both 10 K and 300 K: about 0.003 against 0.033 ohm at 2.7 GPa and 10 K, 0.38 against 0.41 ohm at 46 GPa, and 0.057 against 0.089 ohm near 76 GPa. The paper does not mention an offset or subtraction. The pressure trend and Tc are unaffected, but absolute resistances and their ratios differ between the two figures (B-03).
- The HRTEM spacings 0.455 and 0.313 nm disagree with the refined cell, which gives d(110) = 0.443 nm and d(130) = 0.289 nm (A-02).
- The fitted V0 = 307.6 A3 exceeds the measured ambient 301.7 A3. Refitting digitized Fig. 4(d) with V0 fixed raises B0 from about 131 to 163 GPa and lowers B0' from 3.0 to 2.3 (D-02).
- "Cr-based superconductors were not reported until 2014" conflicts with Cr3Ru, 3.3 K, reported in 1962 [C-002] (G-03).
- The 0.44 muB moment and theta = -6.5 K may come from a dilute paramagnetic impurity (A-03, A-04).
- Run-dependent crossover pressures should be quoted as ranges (B-02, B-03).
- Hc2(0) is an extrapolation from T/Tc above about 0.5 without uncertainties (B-08).
- The R_H sign change alone does not show a Fermi-surface reconstruction (C-02).
- Resistive onsets start at 66-69 GPa, where diffraction still shows crystalline peaks, so "only in the amorphous phase" needs a mixed-phase caveat (D-07).
- Loss of superconductivity on release and Fermi-surface stability from 30 to 60 GPa rest on supplementary figures (D-08, E-04).
- The mechanism statements (3d-electron condensation, spin fluctuations, disrupted super-exchange) are hedged proposals without a test; VP4 shows similar amorphous superconductivity [C-006] (F-01, F-02, F-03).
- "New paradigm" is not testable as written (G-04).
- Reference [42] has a placeholder link and [63] prints "DOI".

## 6. References

[39] and [64] support the proposals they are cited for, as proposals [C-009, C-012]. [38] supports the homologue result [C-006]. [7], [40], [60] and [37] support their use in part [C-003, C-004, C-005, C-007]. [54] and [62] could not be read [C-013, C-014]. Two uncited works bear on priority statements [C-001, C-002].

## 7. Methods

Sound: standard transport evidence for superconductivity [C-010], two XRD set-ups that agree, Hall values consistent with raw data, and SOC-inclusive calculations. Gaps: no pressure medium, sample geometry, current or pressure uncertainty; no magnetic measurement; composition of the amorphous product not established in the main text; equation-of-state V0; topology evidence only in the supplement; data on request only.

## 8. What would settle the open questions

1. Post the supplement (S1-S19): it may answer much of D-08, E-03, E-04.
2. A parity table and direct-gap versus pressure (I-3, I-1).
3. Composition and local structure of the recovered amorphous material (STEM-EDX, pair distribution).
4. Transport and XRD with the same medium through 60-75 GPa.
5. Resistivity with activation or scaling analysis and two-band Hall fits from 10 to 40 GPa (I-2).
6. A diamagnetic measurement for the superconducting fraction.

No finding is Critical, so no set of experiments is marked for that level.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: superconductivity in pressure-amorphized CrP4 | established |
| B-06: Tc rises to 4.8 K at 141.3 GPa | established |
| D-06: re-metallization and superconductivity alongside amorphization near 70 GPa | established |
| B-04: metal to semiconducting-like quantum phase transition near 15 GPa | established in part |
| C-03: transition driven by electronic-structure changes | established in part |
| E-02: CrP4 is a topological insulator | established in part |
| E-03: calculated re-entrant topological transitions | not established |
| G-02: first Cr-based amorphous superconductor | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample synthesis and phase | 1 | Supported | none | High |
| A-02 | HRTEM spacings | 1 | Contradicted | Minor | High |
| A-03 | Effective moment | 2 | Partially Supported | Minor | Medium |
| A-04 | Antiferromagnetic correlations | 2 | Partially Supported | Minor | Medium |
| B-01 | Metal at low pressure | 1 | Supported | none | High |
| B-02 | Onset of semiconducting-like state | 2 | Partially Supported | Minor | High |
| B-03 | Resistance maximum | 1 | Partially Supported | Minor | High |
| B-04 | Quantum phase transition near 15 GPa | 2 | Partially Supported | Major | Medium |
| B-05 | Zero resistance | 2 | Supported | none | High |
| B-06 | Tc rises with pressure | 2 | Supported | none | High |
| B-07 | Reproducibility | 1 | Supported | none | Medium |
| B-08 | Upper critical field | 2 | Partially Supported | Minor | Medium |
| C-01 | Hall sign change | 1 | Supported | none | High |
| C-02 | Carrier change and Fermi surface reconstruction | 2 | Partially Supported | Minor | Medium |
| C-03 | Transition driven by electronic structure | 2 | Partially Supported | Major | Medium |
| C-04 | Hall signal above amorphization | 1 | Supported | none | High |
| D-01 | Crystalline structure retained | 2 | Supported | none | Medium |
| D-02 | Equation of state | 1 | Partially Supported | Minor | High |
| D-03 | Anisotropic compression | 1 | Supported | none | High |
| D-04 | Amorphization near 70 GPa | 2 | Supported | none | Medium |
| D-05 | Irreversibility | 2 | Supported | none | Medium |
| D-06 | Coincidence with amorphization | 2 | Supported | none | Medium |
| D-07 | Superconductivity only in amorphous phase | 2 | Partially Supported | Minor | Medium |
| D-08 | No superconductivity after decompression | 2 | Cannot Evaluate | Minor | High |
| E-01 | Cr 3d states near E_F | 1 | Supported | none | Medium |
| E-02 | CrP4 is a topological insulator | 2 | Partially Supported | Major | High |
| E-03 | Pressure-driven topological transitions | 2 | Cannot Evaluate | Major | Medium |
| E-04 | Fermi surface plateau | 2 | Cannot Evaluate | Minor | Medium |
| F-01 | Superconductivity from 3d electrons | 3 | Unsupported | Minor | Medium |
| F-02 | Spin-fluctuation pairing | 3 | Unsupported | Minor | Medium |
| F-03 | Phosphorus disrupts super-exchange | 3 | Unsupported | Minor | Medium |
| G-01 | Superconductivity in pressure-amorphized CrP4 | 2 | Supported | none | Medium |
| G-02 | First Cr-based amorphous superconductor | 2 | Partially Supported | Major | Medium |
| G-03 | First Cr-based superconductor in 2014 | 1 | Contradicted | Minor | Medium |
| G-04 | New paradigm | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Aoki, Y. Asada, T. Hatano, K. Nakamura, K. Ogawa, Y. Makino, Superconductivity in amorphous Cr films, Solid State Commun. 60, 735-737 (1986) | abstract | confirmed |
| C-002 | B. T. Matthias, T. H. Geballe, V. B. Compton, E. Corenzwit, G. W. Hull, Superconductivity of Chromium Alloys, Phys. Rev. 128, 588-590 (1962) | abstract | confirmed |
| C-003 | W. Wu, J. Cheng, K. Matsubayashi et al., Superconductivity in the vicinity of antiferromagnetic order in CrAs, Nat. Commun. 5, 5508 (2014) | full_text | confirmed |
| C-004 | T. Zhang, Y. Jiang, Z. Song et al., Catalogue of topological electronic materials, Nature 566, 475 (2019) | full_text | confirmed |
| C-005 | C. Li, X. Liu, Z. Yu et al., The Remarkable Anisotropic Compressibility and Metallic Cr-Cr Chains in Topological Semimetal CrP4 under High Pressure, Phys. Status Solidi B 258, 2000544 (2021) | abstract | confirmed |
| C-006 | N. Zuo, B. Zheng, C. Zhang et al., Pressure-driven amorphous superconductivity in the topological semimetal VP4, Phys. Rev. B 112, 184508 (2025) | abstract | confirmed |
| C-007 | C. Zhang, X. Xing, S. Huang et al., Pressure-induced superconductivity, amorphization, and topological phase transitions in the topological semimetal MoP4, Phys. Rev. B 111, L140502 (2025) | abstract | corrected |
| C-008 | J. A. Flores-Livas, A. Sanna, A. P. Drozdov et al., Interplay between structure and superconductivity: Metastable phases of phosphorus under pressure, Phys. Rev. Materials 1, 024802 (2017) | full_text | confirmed |
| C-009 | Z. N. Xiang, Y. J. Zhang, Q. Lu et al., Superconductivity up to 14.2 K in MnB4 Under Pressure, Adv. Mater. 2416882 (2024) | full_text | confirmed |
| C-010 | M. I. Eremets, V. S. Minkov, A. P. Drozdov et al., High-temperature superconductivity in hydrides: experimental evidence and details, arXiv:2201.05137 (2022) | full_text | confirmed |
| C-011 | L. Fu, C. L. Kane, Topological insulators with inversion symmetry, Phys. Rev. B 76, 045302 (2007) | full_text | confirmed |
| C-012 | Y. Zhao, T. Ying, L. Zhao et al., Disorder-Broadened Phase Boundary with Enhanced Amorphous Superconductivity in Pressurized In2Te5, Adv. Mater. 36, 2401118 (2024) | full_text | confirmed |
| C-013 | W. Wu, Z. H. Yu, M. Xu et al., Large magnetoresistance and unexpected low thermal conductivity in topological semimetal CrP4 single crystal, Appl. Phys. A 128, 196 (2022) | metadata | unverified |
| C-014 | H. Zhang, C.-X. Liu, X.-L. Qi et al., Topological insulators in Bi2Se3, Bi2Te3 and Sb2Te3 with a single Dirac cone on the surface, Nat. Phys. 5, 438 (2009) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S19 were not available (arXiv has no ancillary files; the publisher returned HTTP 403). Claims resting on them alone are Cannot Evaluate.
- The published PRB version was not opened; changes made there are not reflected.
- [54] and [62] were reached only as records; [60], [37], [38], Aoki et al. and Matthias et al. only as abstracts.
- [7], [39], [40], [64] and the phosphorus work were read as preprints (relevant passages).
- Values read or digitized from plots carry the reading errors stated. No raw data were available, and no DFT was rerun.
- References without a printed identifier, other than those in the deep-dives, were not record-checked.
- The literature search for earlier amorphous Cr superconductors was brief.
