# Review of "Self-induced spin-orbit torque switching in a synthetic antiferromagnetic Co2MnGa/MnGa bilayer"

| | |
|---|---|
| Paper | arXiv:2610.09885v1 (journal reference on the listing: Phys. Rev. B 114, L140401) |
| Notices on the paper | none found on arXiv or in the Crossref record |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports current-induced switching of a Co2MnGa(1.5 nm)/MnGa(3 nm) antiparallel bilayer without a heavy-metal layer, a harmonic Hall spin Hall angle of 0.24, and macrospin simulations of a sequence in which MnGa reverses first. The switching itself is well shown: the loops reverse with the sign of the in-plane field and vanish at zero field. What is weaker is the explanation. No measurement isolates Co2MnGa as the torque source, the torque size may contain a thermal signal and depends on an unstated moment, and the simulations assume the mechanism they are said to confirm, with current densities that do not follow from the listed parameters. No headline claim fails outright.

**In plain language.** The authors can flip the magnetization of a very thin two-layer magnet by passing current through it, and the data for that are convincing. They say one layer makes the "spin current" that does the flipping. That is plausible, but the tests needed to rule out other sources were not done. The computer model illustrates the idea and does not prove it.

## 2. What the paper establishes

- Epitaxial growth of the stacks and an L21-ordered, (001) Co2MnGa film (A-02, A-04), with anomalous Hall conductivity of 608–727 Ω⁻¹cm⁻¹ (A-05).
- A weakly coupled trilayer in which the two layers reverse separately with additive moments (B-01 to B-03).
- Field-sign-dependent current switching of MnGa in that trilayer, the same along three current axes (B-04 to B-06).
- A perpendicular bilayer whose low moment matches antiparallel layers (C-01, C-04).
- Deterministic current switching of that bilayer under an in-plane field, with no zero-field switching (D-01, D-02, D-03, D-05).
- A second harmonic linear in in-plane field (E-01), and, in the model, a higher threshold for coupled layers than for MnGa alone (F-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The CMG layer is not isolated as the spin-current source (B-09, D-07, D-09, G-01)

No stack contains MnGa without CMG, so torques from MnGa itself or its interfaces are not measured (Figs. 2, 3). The CMG/Mn control reached a nominal current density above the bilayer threshold, but only at 0 and ±200 Oe (Fig. S6b), while the bilayer is shown switching from ±500 Oe (Fig. 3c). The symmetry argument in S6 assumes a mirror plane that a film on GaAs lacks, and single Co2MnGa layers have been measured to carry their own torque [C-001]. The Al neighbours of MnGa favour CMG, which remains the most likely source. Resolution: a MnGa/Al reference and a control at matched field.

#### I-2: The damping-like efficiency and spin Hall angle are not established (E-02, E-04)

The anomalous Nernst voltage from a vertical temperature gradient and field-tilted magnetization is linear in Hx with the same symmetry as the damping-like signal [C-002]; S7 argues from constancy of Mz, which does not address it. V2ω has zero-field offsets of about 6.5 µV, and no fitted V1ω curvature is given. Eq. (2) gives 0.22 with the net bilayer moment, 1.22 with MnGa values and 1.01 with CMG values; the paper does not say which it used. Resolution: thermal separation, shown fits, and a stated moment and thickness.

#### I-3: The simulations do not confirm the mechanism (F-01, F-02, F-09)

Torque is placed on MnGa only by assumption (p. 9, Table 1), so the model cannot test where it comes from or what reverses first. The symmetry argument offered for leaving CMG untorqued (S6) does not apply to a film without a mirror plane. The sequence "MnGa first" is not measured. Numerical inconsistencies in the simulations are listed in Section 4. Resolution: present the model as an illustration, release the code and vary the torque location.

#### I-4: Efficiency and application claims lack a benchmark (D-11, G-02, G-03)

No efficiency, power or energy is compared with a heavy-metal device, and no dynamics are measured. Resolution: a like-for-like reference and switching energy, or narrower wording.

## 4. Minor and cosmetic points

- A-01: The (004) angle gives c = 5.90 Å, not 5.84 Å.
- A-03: A {111} reflection shows L21 order is present; the degree of order is not measured.
- A-06: Berry-curvature origin is plausible and reported in the literature, but the scaling argument in S1 does not show it.
- A-07: Fig. S1(b) shows σxx of 1.2×10⁴, not 10⁵, and σxy rising 23 % over a 6 % range of σxx.
- A-08: The AMR sign in this compound depends on current direction, so one sign at one direction does not show half-metallicity.
- A-09: Non-saturating linear negative MR is the ordinary signature of field suppression of spin-wave scattering in ferromagnets.
- A-10: Eq. (3) with the quoted values gives at most 46 Oe, but the plotted data and fit swing by about ±190 Oe.
- B-07: No sign reversal between axes is shown; a switching threshold is not a measure of spin Hall isotropy.
- B-08: No strain is measured; c is 1.3–2.4 % above bulk and S4 attributes a uniaxial anisotropy to strain.
- C-02: The moment matches antiparallel layers, but a low total moment is indirect evidence.
- C-03: A 4 % dip that recovers by 90 kOe is not shown to be a spin-flop.
- D-04: The values are reproducible only with an unstated choice of threshold and conducting thickness; the current in mA is lower in the bilayer.
- D-06: The estimates are rough and the Curie temperatures of the thin layers are not measured.
- D-10: True for an ideal mirror-symmetric layer; a film on a substrate or under MnGa lacks that mirror, and self-torque has been measured.
- D-12: No reference values are quoted, the full texts were not reachable, and [37] uses Ta rather than Pt.
- E-03: The neglected planar Hall term is larger than the field-like to damping-like ratio, so this value is not established.
- E-05: [13] reports −0.19 ± 0.04 for Co2MnGa itself, not another material, by a different method and with a negative sign.
- E-06: The measured damping-like-type signal dominates, but it may include a thermal part and does not identify the intrinsic spin Hall effect.
- F-03: The input χ = 30×10⁻⁶ Oe cm²/A on MnGa alone implies θSH ≈ 1.22, not 0.24.
- F-04: Fig. 4(a,b,d) shows the two moments far from antiparallel during reversal, against the statement on p. 10.
- F-05: The current densities of the two time traces are not stated, so the times cannot be compared.
- F-07: Only the ordering of thresholds agrees with experiment; the plotted magnitudes exceed the measured ones 25–30 times.
- F-08: Integrating Eqs. (3)–(5) with Table 1 for this review gives thresholds of about 0.65×10¹² (decoupled) and 1.1×10¹² A/m² (coupled), about ten times below Fig. 4(f); the ordering is reproduced.
- Not a registered claim: Fig. S3(b) labels ±0.5 as mΩ where Ω is expected; S6 refers to a "Fig. R1(c)"; the Fig. 3(e) legend reads "HL" for the field-like points; ref. [31] has a blank address.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

[35] supports its use and also shows self-torque in single Co2MnGa films [C-001]. [13] supports a similar magnitude for the same compound, with negative sign [C-004]. [33] reports a current-direction-dependent AMR sign, which does not support the half-metal reading [C-007]. [38] gives the coupled model [C-011]. [30] supports the Berry-curvature origin [C-009]. [36] and [37] could be read only as abstracts; [37] names Ta caps, not Pt [C-005] [C-006].

## 7. Methods

Growth, structure, the trilayer magnetometry and the field-sign switching test are sound. Gaps: no source-free reference or matched control (Topic 3); no thermal separation or planar Hall correction in the harmonic analysis (Topic 4) [C-002] [C-003]; an unstated moment convention (Topic 5); simulation inputs that do not reproduce the plotted thresholds (Topic 6); no uncertainties, device counts or data statement (Topic 7).

## 8. What would settle the open questions

No finding is Critical. The first three items address most Major findings.

1. MnGa/Al without CMG, switched and measured by harmonics under the same conditions.
2. Harmonic Hall data with thermoelectric separation and planar Hall correction, with shown fits and a stated Ms·t.
3. Simulation code, a corrected current axis, and runs with torque on each layer.
4. CMG/Mn control at the bilayer's current density and 500–2000 Oe.
5. A heavy-metal-capped copy of the bilayer for efficiency and energy.
6. XMCD hysteresis for the two sublattices; reciprocal space maps of the device films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-09: CMG switches MnGa in the trilayer | established in part |
| D-02: SOT switching in the antiparallel bilayer | established |
| D-07: the spin current comes from CMG | established in part |
| F-01: simulations confirm the mechanism | established in part |
| F-09: MnGa switches first, then CMG | established in part |
| G-01: CMG is source and magnet | established in part |
| G-02: elucidates dynamics, new pathway | established in part |
| G-03: scalable, energy-efficient | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CMG lattice constant | 1 | Partially Supported | Minor | High |
| A-02 | L10 MnGa | 1 | Supported | none | Medium |
| A-03 | L21 order | 1 | Partially Supported | Minor | Medium |
| A-04 | Epitaxial relationship | 1 | Supported | none | High |
| A-05 | Anomalous Hall conductivity | 1 | Supported | none | High |
| A-06 | Intrinsic origin of AHC | 2 | Partially Supported | Minor | Medium |
| A-07 | Conductivity regime | 1 | Contradicted | Minor | High |
| A-08 | Meaning of negative AMR | 2 | Unsupported | Minor | Medium |
| A-09 | Negative MR and Weyl nature | 2 | Unsupported | Minor | Medium |
| A-10 | In-plane anisotropy fields | 1 | Partially Supported | Minor | High |
| B-01 | Layers are decoupled | 1 | Supported | none | Medium |
| B-02 | CMG magnetization | 1 | Supported | none | Medium |
| B-03 | MnGa magnetization | 1 | Supported | none | Medium |
| B-04 | Switching in the trilayer | 2 | Supported | none | High |
| B-05 | Switching ratio | 1 | Supported | none | Medium |
| B-06 | Same switching along three axes | 2 | Supported | none | Medium |
| B-07 | Isotropic spin Hall effect | 2 | Partially Supported | Minor | Medium |
| B-08 | Lattice matching and strain | 2 | Unsupported | Minor | Medium |
| B-09 | CMG switches MnGa | 2 | Partially Supported | Major | Medium |
| C-01 | Bilayer PMA and low moment | 1 | Supported | none | Medium |
| C-02 | AFM coupling | 2 | Partially Supported | Minor | Medium |
| C-03 | Spin-flop attribution | 2 | Unsupported | Minor | Low |
| C-04 | CMG made perpendicular | 2 | Supported | none | Medium |
| D-01 | Bilayer switching ratio | 2 | Supported | none | High |
| D-02 | SOT switching in the SAF | 2 | Supported | none | High |
| D-03 | Same polarity, same mechanism | 2 | Supported | none | Medium |
| D-04 | Critical current densities | 1 | Partially Supported | Minor | Medium |
| D-05 | No zero-field switching | 1 | Supported | none | High |
| D-06 | Device temperature | 1 | Partially Supported | Minor | Medium |
| D-07 | Spin current must come from CMG | 2 | Partially Supported | Major | Medium |
| D-08 | CMG/Mn control shows no switching | 1 | Supported | none | Medium |
| D-09 | Control excludes CMG self-switching | 2 | Partially Supported | Major | Medium |
| D-10 | Symmetry forbids CMG self-torque | 2 | Partially Supported | Minor | Medium |
| D-11 | SOT efficiency enhanced | 2 | Unsupported | Major | High |
| D-12 | Lower current than Pt stacks | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Linear second harmonic | 1 | Supported | none | High |
| E-02 | Damping-like efficiency | 2 | Partially Supported | Major | Medium |
| E-03 | Field-like efficiency | 2 | Unsupported | Minor | Medium |
| E-04 | Spin Hall angle | 2 | Unsupported | Major | High |
| E-05 | Comparable to other Weyl magnets | 2 | Partially Supported | Minor | High |
| E-06 | Damping-like dominance | 2 | Partially Supported | Minor | Medium |
| F-01 | Simulations confirm mechanism | 2 | Partially Supported | Major | High |
| F-02 | Torque acts only on MnGa | 2 | Unsupported | Major | High |
| F-03 | Damping-like torque input | 2 | Partially Supported | Minor | High |
| F-04 | Layers stay antiparallel | 2 | Contradicted | Minor | High |
| F-05 | Coupled MnGa switches faster | 2 | Unsupported | Minor | Medium |
| F-06 | Coupled layers need more current | 2 | Supported | none | High |
| F-07 | Agreement with experiment | 2 | Partially Supported | Minor | High |
| F-08 | Simulated switching thresholds | 2 | Contradicted | Minor | Medium |
| F-09 | MnGa first, then CMG | 2 | Partially Supported | Major | Medium |
| G-01 | CMG as source and magnet | 2 | Partially Supported | Major | Medium |
| G-02 | Elucidates dynamics, new pathway | 2 | Partially Supported | Major | Medium |
| G-03 | Scalable, energy-efficient | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Aoki et al., Gigantic Anisotropy of Self-Induced Spin-Orbit Torque in Weyl Ferromagnet Co2MnGa, Nano Lett. 23, 6951 (2023) | full_text | confirmed |
| C-002 | C. O. Avci et al., Interplay of spin-orbit torque and thermoelectric effects in ferromagnet/normal-metal bilayers, Phys. Rev. B 90, 224427 (2014) | full_text | confirmed |
| C-003 | M. Hayashi et al., Quantitative characterization of the spin-orbit torque using harmonic Hall voltage measurements, Phys. Rev. B 89, 144425 (2014) | full_text | confirmed |
| C-004 | L. Leiva et al., Giant spin Hall angle in the Heusler alloy Weyl ferromagnet Co2MnGa, Phys. Rev. B 103, L041114 (2021) | full_text | confirmed |
| C-005 | K. Jono et al., Spin-orbit torque induced magnetization switching for an ultrathin MnGa/Co2MnSi bilayer, AIP Advances 11, 025205 (2021) | abstract | confirmed |
| C-006 | S. Li et al., Magnetic characterization of a thin Co2MnSi/L10-MnGa synthetic antiferromagnetic bilayer prepared by MBE, Chin. Phys. B 29, 107501 (2020) | abstract | confirmed |
| C-007 | T. Sato et al., Signs of anisotropic magnetoresistance in Co2MnGa Heusler alloy epitaxial thin films based on current direction, Appl. Phys. Express 12, 103005 (2019) | abstract | confirmed |
| C-008 | I. Bakonyi et al., High-field magnetoresistance of microcrystalline and nanocrystalline Ni metal at 3 K and 300 K (2022) | full_text | confirmed |
| C-009 | Y. Zhang et al., Berry curvature origin of the thickness-dependent anomalous Hall effect in a ferromagnetic Weyl semimetal, npj Quantum Mater. 6, 17 (2021) | abstract | corrected |
| C-011 | S.-G. Je et al., Spin-orbit torque-induced switching in ferrimagnetic alloys: Experiments and modeling, Appl. Phys. Lett. 112, 062401 (2018) | abstract | confirmed |
| C-012 | T. Sato et al., Large negative anisotropic magnetoresistance in Co2MnGa Heusler alloy epitaxial thin films, Appl. Phys. Lett. 113, 112407 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- Full texts of [36], [37], [38], [30], [33] were not read; only their abstracts were.
- [14], [24] and other background references were not opened; no statement rests on them.
- The published journal version was not opened.
- Raw data and simulation code are not available. The re-integration of the model uses choices (integrator, pulse shape, initial state) that the paper does not state.
- Values read from plots carry the reading uncertainties given in 00_extraction.md.
- In the re-integration the coupled layers did not end reversed at 2.0×10¹² A/m², far above threshold; this depends on pulse shape and relaxation, and only the threshold comparison is used.
- The macrospin threshold formula used as a cross-check is recalled, not sourced; the numerical integration does not depend on it.
