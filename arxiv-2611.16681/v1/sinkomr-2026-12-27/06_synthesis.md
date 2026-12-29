# Review of "Dislocation Arrays Hosting Topological Bound States in Epitaxial Tetragonal FeSe Films"

| | |
|---|---|
| Paper | arXiv:2611.16681v1 (published as ACS Nano 20, 32483; published version not read) |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supporting Information (Figs. S1–S13) could not be obtained.

## 1. Summary

The paper reports that FeSe films grown on SrTiO3(111) contain screw dislocations and grain boundaries made of edge dislocations, that tunnelling spectra at dislocation cores differ from the surrounding film, and that these differences are topological bound states. The structural observation and the local spectral change hold. The topological assignment is not established: the spectra show no discrete level, the same V shape appears at step edges and screw cores, strain and charging are not excluded by any discriminating measurement, and the model is an antiferromagnetic monolayer whose protection does not carry over to stacked layers with an in-plane Burgers vector.

**In plain language.** The films really do have rows of crystal defects, and the electronic behaviour right at those defects is different from elsewhere. The paper says this difference is a special "protected" quantum state. The evidence shown does not separate that explanation from ordinary effects of a damaged, strained spot in a crystal.

## 2. What the paper establishes

- Spiral growth with screw dislocations (A-05) and boundaries made of edge dislocations with an in-plane Burgers vector of one lattice constant (A-03). The image scales are consistent with the FeSe lattice constant, and the 5° boundary obeys Frank's relation.
- At dislocation cores the −0.2 eV peak is lost and the low-energy gap is filled, with a V shape, repeatably across the cores shown (C-01, C-02). This is a clear, large, spatially resolved effect.
- Step edges carry enhanced low-energy conductance (B-03), and the −0.2 eV peak is assigned conventionally (B-01).
- Within the monolayer model, in-gap levels appear localized at the dislocations (D-04).
- Solid-state realizations are fairly described as limited (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The topological assignment is not established (E-01, E-05)

No measurement distinguishes topological states from ordinary defect states. The core spectra have a minimum at the Fermi level and no resolved peak (Figs. 3c, 4c); the model predicts levels at about +4 and +10 meV (Fig. 5i). Spin, propagation and field response are not measured, and the paper defers them. Ran et al. [C-001] give the condition for protected one-dimensional modes on a dislocation as b·M = π, with M along the stacking direction for stacked two-dimensional topological insulators. The paper describes multilayer FeSe as such a stack along c, so an edge dislocation with b = (a,0,0) has b·M = 0 (a derivation from the paper's own description; the multilayer indices are not computed by anyone here). The same criterion is met for the screw dislocations (b along c), so this objection concerns the edge dislocations. A single layer can bind point states if its band inversion momentum satisfies K·b = π [C-003], but that invariant is not given, and the films are several layers thick. What would resolve it: the multilayer indices, high-resolution and spin- or field-dependent spectroscopy, and a defect control where the invariant is trivial.

### 3.2 Major

#### I-2: The 0–60 meV energy window conflicts with the paper's spectra (C-03)

The text says the cores are enhanced at 0–60 meV and suppressed outside. Fig. 4c shows core spectra well above bulk at +80 meV (about 0.6 against under 0.1) and still above at +0.4 eV, and p. 10 reports localized states at +100 meV in other boundaries. The map setpoint (0.1 V, constant current) fixes the 0–100 meV integral at every pixel. Rescaling Fig. 4c by the core-to-bulk ratio of that integral (10–13, derived here) makes cores bright at 20–50 meV and dark at 80 meV, as the maps show, so the window can be a setpoint effect. The authors could reply that the sentence describes the maps and that the spectra's setpoint, not stated, differs; normalised over the wider range the spectra span, cores still exceed bulk at 80 meV. The window also supports the separation from nematic walls (C-06). Spectra on the mapped boundary at two setpoints would settle it.

![Fig. 4c core and bulk spectra beside the 80 meV map](figures/fig4c_4i.png)

*What to look at: at +0.08 eV the core curves (1–3) lie far above the black bulk curve, while the 80 meV map shows the cores dark. From Fig. 4c and 4i of Zhang et al., arXiv:2611.16681, CC BY 4.0; cropped and placed side by side.*

#### I-3: Strain and charging are not excluded (E-02, E-03)

Presence of the same spectrum at every edge dislocation does not exclude strain, which every dislocation has. The charging argument rests on an unquantified lack of angle dependence (Fig. S6, not available) and cites references 41 and 42, which are on antiferromagnetic topological insulators [C-009] and HgTe edge channels [C-010], not Bi2Se3 or MoS2. References 47 and 48 appear to be the intended ones [C-012, C-011].

#### I-4: The symmetry and dimensionality arguments for helical modes and a common mechanism (D-05, E-04)

The model is antiferromagnetic and its levels split, so time-reversal symmetry does not protect them as Kramers pairs; point states do not propagate; no one-dimensional mode along a boundary is calculated or measured. Screw and edge dislocations have perpendicular Burgers vectors, so similar V shapes do not show one Dirac-mass mechanism [C-001].

#### I-5: Growth mechanism and scalability go beyond the data (A-01, A-02, A-08)

For a square lattice, domains rotated by 120° differ by 30°. The boundaries shown have misorientations near 5°, 6°, 7.5°, 19° and 20° (as measured here; the 6° panel is labelled 3.8° and the 20° panel 68.3°), none near 30°. Defect networks are observed, but their control by growth conditions, tunable density and wafer-scale use have no data.

## 4. Minor and cosmetic points

- A-04: the panel labelled 3.8° rotates by about 5.7° (FFT of the two sides) and its dot spacing is 3.6 nm, not the 5.7–5.9 nm that 3.8° implies; 68.3° should be quoted as 21.7°. With corrected angles Eq. (1) is well obeyed.
- A-06: a 0.4 nm step cannot be one FeSe layer (c = 0.553 nm [C-004]); the claim is Contradicted as written.
- A-07: no data for spiral density against thickness.
- B-02: ref. 34 (Bi2Se3 spiral growth [C-008]) is cited for nematic order; the gap is given as 52 meV and as [0, 80] meV.
- B-04: Fig. 3f has no distance scale for the 2 nm confinement.
- B-05, B-06: weak-TI and Luttinger-liquid readings are consistent with the data but not tested here.
- C-04: no discrete level is resolved, so the absence of splitting does not show weak coupling. The maps state 2 mV rms modulation; the spectra fall under the general 20 mV rms (about 49 meV FWHM, against a calculated 6 meV splitting), though their sharp cusps suggest less.
- C-05, C-06, D-06: rest on Figs. S6, S5, S11 (Cannot Evaluate).
- C-07: calculated 1.5 nm and measured 2.2–2.7 nm differ by 1.5–1.8 times and "radius" is undefined.
- C-08: one screw-core spectrum.
- D-01: the π shift requires K·b = π.
- D-02: the introduction's 1D helical channel along the boundary is neither calculated for the multilayer nor measured; for stacked 2D layers an in-plane Burgers vector gives b·M = 0 [C-001].
- D-03: caption says 30% hopping, text 20%.
- D-07, F-02, F-03: fractional charge, dissipationless transport and Majorana modes are outlook without data.
- Wording: "Figures (a-c)" placeholder (p. 6); stray quotation mark (p. 10); "Tshe" (p. 14); "Enery" axis labels; the "Bulk" legend line in Fig. 4c is blue and the curve black; the text's references to Figs. 4b and 4c appear interchanged (p. 9); "chiral" used for helical (p. 12); mass-angle jump in Fig. 5h is about 0.85π, not the π stated.

## 5. Concerns raised at intake

None (standard review; the question could not be asked).

## 6. References

All 57 references with identifiers match their records (ref. 11 has none); refs. 14, 42 and 49 carry corrections. Read for content: refs. 24 and 45 support the general dislocation-mode theory, with a condition the paper does not check; ref. 31 (abstract) supports monolayer edge states; ref. 32 supports a narrower statement (fragile, near-topological); refs. 33, 44, 47, 48 support their use; ref. 34 does not support the nematic attribution; refs. 41 and 42 do not support the statements about Bi2Se3 and MoS2. Refs. 31, 34, 47 and 48 were read as abstracts only. A relevant uncited work is Juričić et al. [C-003].

## 7. Methods

Lattice-resolved imaging and the site-resolved spectroscopy are sound and carry the structural and local-spectrum findings. Gaps: modulation and setpoints not stated for the point and line spectra; map contrast not separated from the setpoint; no trivial-defect control or counts; monolayer antiferromagnetic model without an invariant; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical issue: items 1–3.

1. Weak indices of multilayer FeSe with the films' magnetic state, and a 3D calculation with an edge-dislocation line.
2. Core point spectra with ≤2 mV rms modulation, resolving any discrete level, with magnetic field or spin-polarized tip.
3. Controls: defects or strained regions where the invariant is trivial.
4. Grid spectroscopy at two setpoints (I-2).
5. Strain and band-edge maps against distance and angle (I-3).
6. Boundary-angle statistics and a growth series (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: epitaxy generates screw dislocations and edge-dislocation boundaries | established in part |
| A-08: scalable route to defect networks and states | established in part |
| C-01: localized states pinned to dislocation cores | established |
| E-01: the states are topological bound states | not established |
| E-05: protected helical modes bound to the dislocation | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Defect networks form on SrTiO3(111) | 2 | Partially Supported | Major | Medium |
| A-02 | Three 120° domains produce the defects | 2 | Unsupported | Major | High |
| A-03 | Dots are edge dislocations with b = [a,0] | 1 | Supported | — | High |
| A-04 | Spacing falls as angle rises, per Eq. 1 | 1 | Partially Supported | Minor | Medium |
| A-05 | Screw dislocations drive spiral growth | 1 | Supported | — | Medium |
| A-06 | Spiral step height | 1 | Contradicted | Minor | High |
| A-07 | Spiral density falls with thickness | 1 | Unsupported | Minor | High |
| A-08 | Scalable, tunable route | 2 | Partially Supported | Major | High |
| B-01 | Peak below E_F from Fe dz2 | 1 | Supported | — | Medium |
| B-02 | 52 meV gap attributed to nematicity | 1 | Partially Supported | Minor | Medium |
| B-03 | Step edges host V-shaped states | 1 | Supported | — | High |
| B-04 | Edge states confined within 2 nm | 1 | Unsupported | Minor | Medium |
| B-05 | Edge states are weak-TI boundary modes | 2 | Partially Supported | Minor | Medium |
| B-06 | V shape reflects Luttinger liquid | 2 | Partially Supported | Minor | Medium |
| C-01 | Localized states at dislocation cores | 2 | Supported | — | Medium |
| C-02 | Universal V-shaped core spectra | 1 | Supported | — | High |
| C-03 | States confined to 0–60 meV | 2 | Contradicted | Major | Medium |
| C-04 | Neighbouring states weakly coupled | 2 | Unsupported | Minor | Medium |
| C-05 | Same behaviour at 5.2° and 68.3° | 1 | Cannot Evaluate | Minor | High |
| C-06 | Distinct from nematic domain walls | 1 | Cannot Evaluate | Minor | High |
| C-07 | Calculated and measured radius agree | 2 | Partially Supported | Minor | Low |
| C-08 | Screw dislocations show the same states | 2 | Partially Supported | Minor | Medium |
| D-01 | π phase shift at an edge dislocation | 1 | Partially Supported | Minor | High |
| D-02 | GB is a 1D helical channel | 2 | Unsupported | Minor | Medium |
| D-03 | Edge bands merge and gap | 1 | Partially Supported | Minor | Medium |
| D-04 | Four in-gap levels in the model | 2 | Supported | — | Medium |
| D-05 | Kramers-paired helical modes | 2 | Unsupported | Major | High |
| D-06 | 2 ML results are similar | 2 | Cannot Evaluate | Minor | High |
| D-07 | Half fractional charge | 3 | Unsupported | Minor | Medium |
| E-01 | States are topological bound states | 3 | Unsupported | Critical | Medium |
| E-02 | Strain ruled out | 2 | Unsupported | Major | High |
| E-03 | Charging excluded | 2 | Unsupported | Major | Medium |
| E-04 | Common Dirac-mass mechanism | 3 | Unsupported | Major | High |
| E-05 | Protected helical modes | 3 | Unsupported | Critical | High |
| F-01 | Solid-state realizations are limited | 1 | Supported | — | Medium |
| F-02 | Conduits or building blocks | 2 | Unsupported | Minor | Medium |
| F-03 | Route to Majorana modes | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Ran, Y. Zhang, A. Vishwanath, One-dimensional topologically protected modes in topological insulators with lattice dislocations, Nature Physics 5, 298 (2009) | full_text | confirmed |
| C-002 | Y. Ran, Weak indices and dislocations in general topological band structures, arXiv:1006.5454 (2010) | full_text | confirmed |
| C-003 | V. Juricic, A. Mesaros, R.-J. Slager, J. Zaanen, Universal probes of two-dimensional topological insulators: dislocation and pi-flux, Physical Review Letters 108, 106403 (2012) | full_text | confirmed |
| C-004 | T. M. McQueen et al., Extreme sensitivity of superconductivity to stoichiometry in Fe1+dSe, Physical Review B 79, 014522 (2009) | full_text | confirmed |
| C-005 | Z. F. Wang et al., Topological edge states in a high-temperature superconductor FeSe/SrTiO3(001) film, Nature Materials 15, 968 (2016) | abstract | confirmed |
| C-006 | A. Luo, Z. Song, G. Xu, Fragile topological band in the checkerboard antiferromagnetic monolayer FeSe, npj Computational Materials (2022) | full_text | confirmed |
| C-007 | H. Zhang, Q. Zou, L. Li, Tomonaga-Luttinger liquid in the topological edge channel of multilayer FeSe, Nano Letters 21, 6253 (2021) | full_text | confirmed |
| C-008 | Y. Liu, M. Weinert, L. Li, Spiral growth without dislocations: molecular beam epitaxy of the topological insulator Bi2Se3 on epitaxial graphene/SiC(0001), Physical Review Letters 108, 115501 (2012) | abstract | confirmed |
| C-009 | R. S. K. Mong, A. M. Essin, J. E. Moore, Antiferromagnetic topological insulators, Physical Review B 81, 245209 (2010) | full_text | confirmed |
| C-010 | J. Strunz et al., Interacting topological edge channels, Nature Physics 16, 83 (2020) | full_text | confirmed |
| C-011 | Y. L. Huang et al., Bandgap tunability at single-layer molybdenum disulphide grain boundaries, Nature Communications 6, 6298 (2015) | abstract | confirmed |
| C-012 | Y. Liu et al., Charging Dirac states at antiphase domain boundaries in the three-dimensional topological insulator Bi2Se3, Physical Review Letters 110, 186804 (2013) | abstract | confirmed |
| C-013 | Y. Yuan et al., Edge states at nematic domain walls in FeSe films, Nano Letters 18, 7176 (2018) | full_text | confirmed |
| C-014 | L.-H. Hu, R.-X. Zhang, Dislocation Majorana bound states in iron-based superconductors, Nature Communications 15, 2337 (2024) | full_text | confirmed |
| C-015 | A. Kreisel, P. J. Hirschfeld, B. M. Andersen, On the remarkable superconductivity of FeSe and its close cousins, Symmetry 12, 1402 (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- Supporting Information (Note 1, Figs. S1–S13) not obtained: no arXiv ancillary files; publisher page refused automated access; figshare and DataCite blocked by the network policy. Some findings might be answered there, in particular modulation settings, S5, S6, S10, S11.
- The published ACS Nano version was not read.
- Refs. 31, 34, 47, 48 read as abstracts; several others as arXiv versions. Refs. 28, 39, 40, 43, 58 and most background references were not read.
- Values read from figures and rendered colour maps (spacings, angles, dot widths, spectra) carry the reading uncertainties stated; dot widths are rough.
- No raw data.
