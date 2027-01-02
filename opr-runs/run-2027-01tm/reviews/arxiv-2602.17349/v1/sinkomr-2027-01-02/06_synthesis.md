# Review of "Emergence of a symmetry-broken Chern insulator near a moiré Kondo breakdown"

| | |
|---|---|
| Paper | arXiv:2602.17349v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a MoTe2/WSe2 moiré bilayer, a gate-tunable Kondo lattice, develops at filling 4/3 and a few tesla a state with Hall resistance close to h/e² and small longitudinal resistance, which it identifies as a symmetry-broken Chern insulator. That observation and identification stand for Device I. The weaker parts are the links to other things. The state is already developed while the Kondo-breakdown line is still well short of 4/3, so "appears only near a Kondo breakdown" is looser than written. The twist-angle dependence rests on one further device with data, which does not show quantization, and two devices shown only as field ranges. The drawn C = −1 dispersion line is not backed by a fit, and a tentative reading of the figure image suggests a flatter slope.

**In plain language.** The authors stacked two atom-thin crystals and found that, in a magnetic field, electric current flows along the edge with a resistance fixed by fundamental constants, at an electron density where this is only possible if the electrons arrange themselves in a new repeating pattern. That result looks solid for one sample. Why it happens, and how it depends on the angle between the layers, is less firmly shown.

## 2. What the paper establishes

- A feature at ν ≈ 4/3 in the mixed-valence region, seen consistently in filling, field and electric-field maps (B-01).
- Rxy within about 2 % of h/e² with Rxx near 0.25 kΩ (B-02), disappearing on warming near 1 K (B-08).
- The standard inference of a symmetry-broken Chern insulator with |C| = 1 (B-03, E-01), distinct from the Landau fan (B-06), present from about 2 to 5 T (B-05) and ending at the field where Rxy changes sign (B-07, C-08).
- A coherence downturn with filling-dependent T* in the mixed-valence region, and a sign-change boundary that runs continuously from the Kondo-lattice region (C-01, C-04, C-06).
- Region V band alignment alone does not produce the state: it vanishes with field within that region (C-11, narrower form).
- A working quantum anomalous Hall state at ν = 1 in Device II, a useful quality control (D-09), and a plainly worded statement that the ν = 4/3 state is not fully developed there (D-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Only near the Kondo breakdown" (C-07)

In Device I the Rxy hot spot is present at 2.1 T, when the sign-change boundary is near ν ≈ 1.13 (Fig. 3b), about 0.2 in filling from the state. At 3.1 T the state is essentially quantized with the boundary near ν ≈ 1.2. No criterion for "near" is given. The paper's answer, that the hot spot emerges as the boundary approaches and vanishes once it passes (p. 5), establishes the upper edge but not that proximity sets the window, because the boundary is moved only by the field that also acts on the state. What is shown: the state exists in region V below the breakdown field and is destroyed when the boundary crosses it. Resolution: gap against field, with the breakdown field moved independently (other E, tilted field).

#### I-2: Twist-angle dependence (D-04)

Data are shown for two devices. Supp. Fig. 4 adds two as field ranges only. Device II (300 mK, other E cut) reaches about 10 kΩ without an Rxx dip, so the field that "stabilizes the Chern insulator" there is that of a precursor feature. One device per non-zero angle cannot separate angle from device-to-device variation. Resolution: maps, B_C, temperature and quantization level for all four devices.

## 4. Minor and cosmetic points

- "Most stable right before the breakdown" rests on a shallow Rxx minimum and the width of the hot spot in E; the gap is measured at one field and fluctuations are not measured, and the paper leaves criticality open (C-09).
- Absence in region IV does not by itself imply a role for local-moment fluctuations, and a band-alignment origin of the IV/V difference is not excluded; the paper says this difference is not yet understood (C-10, C-11).
- The text says the dispersion follows C close to −1 but shows only a drawn line. Expected |dν/dB| = e/(h n_M) = 0.0053 T⁻¹; readings of the Fig. 2a,b images give about 0 to 0.003 T⁻¹. The shift at stake is smaller than the width of the Rxx dip, so this is a flag for a check against raw line cuts, not a measurement; |C| = 1 rests on Rxy (B-04).
- a_M = 4.8 nm with n_M = 4.5 or 4.6×10¹² cm⁻², and 4.5 nm with 5.1×10¹², violate n = 2/(√3 a²) (A-03, D-01).
- Arrows in Supp. Fig. 2c sit 0.4–0.8 T above the curve maxima they are captioned as marking (C-05).
- The gap of 0.25 meV assumes exp(−Δ/kT); with exp(−Δ/2kT) it is about 0.5 meV. The fit covers a factor of about 3 (B-09).
- No T² plot or fit is shown (C-02); no Hall density in region V or ν_W in region IV is extracted (C-03, A-09).
- The density calibration has no procedure or uncertainty (A-10).
- The moiré-density explanation of the higher fields is not in the preprint of the cited work (D-03).
- The near-vertical "Mo-layer" lines of Supp. Fig. 3c are not explained (D-07).
- "Chern insulator" is used for Device II's field window although the paper says it is not developed there (D-02); range narrowing and Device II location claims are weakly resolved (D-05, D-06, D-10).
- Berry-curvature and chiral-Kondo readings are speculation the cited preprints do not address (E-02, E-03); the quantum-phase-transition reading remains open (E-05).
- No ±B procedure and no data availability statement.
- Reference 30 lacks a volume or article number.

![Rxx near the state with the C = −1 line and Rxx minima](figures/fig2a_ridge.png)

*Yellow points: Rxx minimum in each field row; black dashed line: C = −1 from 4/3. Horizontal axis ν, vertical B. From Fig. 2a of Tian et al., arXiv:2602.17349v1 (arXiv non-exclusive licence); cropped, enlarged, axes relabelled and points and line redrawn by this review. The points are a tentative reading of a rendered image (B-04).*

## 6. References

Supporting their use as read: [19], [20], [21], [22], [30], [31]. In part: [18] (no moiré-density expectation in the preprint), [23] (chiral coupling, not this state), [27] (the QAH step, not the antiferromagnetic one). Not supporting the use as read: [24] for E-03 and [39] for E-02. All were read as arXiv versions; no published version was opened, so a statement added at publication would be missed. Other references were checked only as records, or not at all (ref 37).

## 7. Methods

Transport is low-temperature lock-in on dual-gated devices; the ±B treatment is not stated. The calibration of filling and the slope analysis lack fits and uncertainties. Gap, A and B_C extraction are under-described. The link to breakdown is tested by field alone. Two of four devices are undocumented. No data statement. Sound: the maps show state, boundary and region lines together, and the ν = 1 state serves as a quality control.

## 8. What would settle the open questions

The first two resolve the Major findings; there are no Critical ones.

1. Gap of the ν = 4/3 state against B at several E (different B_C).
2. Maps and quantization level for all four devices.
3. Line cuts in both field directions with fitted Rxx-minimum position against B.
4. Density calibration with uncertainty and corrected a_M.
5. Bias and temperature dependence with the Arrhenius formula stated.
6. Nonlocal or compressibility data at ν = 4/3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: chiral Kondo lattice is realized | established |
| B-01: feature at ν ≈ 4/3 in region V | established |
| B-02: Rxy quantized at h/e² with Rxx dip | established |
| B-03: symmetry-broken Chern insulator | established |
| C-07: appears only near the Kondo breakdown | established in part |
| D-04: fields depend on twist angle | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Kondo-lattice realization | 1 | Supported | none | Medium |
| A-02 | Independent tuning of ν and E | 1 | Supported | none | High |
| A-03 | Moiré period and density, Device I | 1 | Contradicted | Minor | High |
| A-04 | Five-region phase diagram | 1 | Supported | none | High |
| A-05 | Weak correlation in the W layer | 1 | Supported | none | High |
| A-06 | Chiral Kondo model | 1 | Supported | none | High |
| A-07 | Prior observations of chiral Kondo physics | 2 | Supported | none | High |
| A-08 | Field-tuned phases at ν = 1 | 1 | Supported | none | Medium |
| A-09 | Decoupled hole gas after breakdown | 1 | Partially Supported | Minor | High |
| A-10 | Density calibration | 1 | Partially Supported | Minor | High |
| B-01 | Feature at ν ≈ 4/3 | 2 | Supported | none | High |
| B-02 | Quantized Hall resistance | 2 | Supported | none | High |
| B-03 | Symmetry-broken Chern insulator | 2 | Supported | none | Medium |
| B-04 | Středa slope | 2 | Partially Supported | Minor | Low |
| B-05 | Field window | 2 | Supported | none | High |
| B-06 | Not a quantum Hall state | 2 | Supported | none | High |
| B-07 | Critical field | 2 | Supported | none | High |
| B-08 | Temperature scale | 2 | Supported | none | High |
| B-09 | Activation gap | 2 | Partially Supported | Minor | High |
| C-01 | Coherence temperature in region V | 2 | Supported | none | High |
| C-02 | Quadratic law | 2 | Unsupported | Minor | High |
| C-03 | Fermi-surface reconstruction in region V | 2 | Partially Supported | Minor | High |
| C-04 | Kondo scale grows with ν | 2 | Supported | none | High |
| C-05 | Peak positions in Supp. Fig. 2c | 1 | Contradicted | Minor | High |
| C-06 | Boundary continuity | 2 | Supported | none | High |
| C-07 | Only near the breakdown | 3 | Partially Supported | Major | Medium |
| C-08 | Disappearance at the crossing | 2 | Supported | none | High |
| C-09 | Most stable right before breakdown | 3 | Partially Supported | Minor | Medium |
| C-10 | Local-moment fluctuations needed | 3 | Unsupported | Minor | High |
| C-11 | Not a band-alignment effect | 3 | Partially Supported | Minor | Medium |
| D-01 | Device II parameters | 1 | Contradicted | Minor | High |
| D-02 | Higher fields in Device II | 2 | Partially Supported | Minor | High |
| D-03 | Moiré-density explanation | 2 | Unsupported | Minor | Medium |
| D-04 | Twist-angle dependence | 2 | Partially Supported | Major | High |
| D-05 | Range narrows | 2 | Partially Supported | Minor | High |
| D-06 | Same location in Device II | 2 | Partially Supported | Minor | High |
| D-07 | Two carrier species | 2 | Partially Supported | Minor | Medium |
| D-08 | Not fully developed in Device II | 1 | Supported | none | High |
| D-09 | QAH quality check | 1 | Supported | none | High |
| D-10 | Sensitivity to twist | 2 | Partially Supported | Minor | High |
| E-01 | Integer, not fractional | 1 | Supported | none | High |
| E-02 | Berry-curvature inference | 2 | Unsupported | Minor | Medium |
| E-03 | Chiral Kondo interaction | 3 | Unsupported | Minor | Medium |
| E-04 | Enhanced scattering | 1 | Supported | none | Medium |
| E-05 | Quantum phase transition | 3 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao et al., Gate-tunable heavy fermions in a moiré Kondo lattice, Nature 616, 61 (2023) | full_text | confirmed |
| C-002 | Zhao et al., Emergence of Chern metal in a moiré Kondo lattice (2025) | full_text | confirmed |
| C-003 | Han et al., Evidence of topological Kondo insulating state in MoTe2/WSe2 moiré bilayers (2025) | full_text | confirmed |
| C-004 | Zhang et al., Thermoelectricity of moiré heavy fermions in MoTe2/WSe2 bilayers (2025) | full_text | confirmed |
| C-005 | Guerci et al., Chiral Kondo lattice in doped MoTe2/WSe2 bilayers, Sci. Adv. 9, eade7701 (2023) | full_text | confirmed |
| C-006 | Mendez-Valderrama et al., Correlated topological mixed-valence insulators in moiré heterobilayers, Phys. Rev. B 110, L201105 (2024) | full_text | confirmed |
| C-007 | Pan et al., Topological phases in AB-stacked MoTe2/WSe2, Phys. Rev. Lett. 129, 056804 (2022) | full_text | confirmed |
| C-008 | Li et al., Quantum anomalous Hall effect from intertwined moiré bands, Nature 600, 641 (2021) | full_text | confirmed |
| C-010 | Chang et al., Electric-field-tuned consecutive topological phase transitions in moiré MoTe2/WSe2, Phys. Rev. Lett. (2026) | full_text | confirmed |
| C-011 | Zhao et al., Emergence of ferromagnetism at the onset of moiré Kondo breakdown, Nat. Phys. 20, 1772 (2024) | full_text | confirmed |
| C-012 | Polshyn et al., Topological charge density waves at half-integer filling of a moiré superlattice, Nat. Phys. 18, 42 (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data are not available; dispersion, boundary positions and peak positions were read from figure images.
- All outside sources were read as arXiv versions, mostly by targeted passages and text search; source figures were not examined.
- Published versions were not opened. Background references were checked as records only.
- Supplementary material consists of six figures inside the preprint; there is no supplementary text.
- No person has checked this review.
