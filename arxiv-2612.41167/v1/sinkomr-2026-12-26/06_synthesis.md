# Review of "Nanoscale imaging of the domain wall strain tensor in a uniaxial ferroelectric"

| | |
|---|---|
| Paper | arXiv:2612.41167v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps strain and rotation around one reversed domain in periodically poled congruent LiNbO3 by scanning X-ray diffraction with three reflections, and attributes the strain at the walls to defects that produce a 3.3 kV/mm internal field. The reconstruction algebra is sound, a tensile out-of-plane strain of order 10⁻⁵ in the domain is visible in two kinds of map, and the paper itself documents an X-ray-induced lattice change. The wall attribution is not established: no measurement of defects or field at the walls exists, and 3.3 kV/mm is computed from the domain interior. In addition, one reflection is projected about 0.5 µm across the walls by Bragg geometry, the sample changed during data collection by as much as the signal, and the reported εyy step is mechanically inadmissible for a long stripe domain.

**In plain language.** The authors used a very fine X-ray beam to measure how the crystal lattice is distorted around a region of reversed polarisation. Some distortion is clearly seen. The explanation given for it, defects piling up at the boundaries, was not tested, and several measurement effects could shape the fine detail at the boundaries.

## 2. What the paper establishes

- Three non-coplanar reflections can be combined into full tensor maps; Eqs. (1)–(3) are correct and the lattice reference agrees with accepted values (A-06; method part of A-07).
- Irradiation changed the lattice in the scanned area, shown against unexposed stripes in the same crystal (E-01). Heating is an unlikely cause (E-03).
- All stripes show tensile out-of-plane contrast in overview maps (E-04), and a bulge-like shape is consistent with earlier X-ray topography (D-06).
- The quoted stoichiometry of congruent crystals is standard (F-02).
- Narrower forms that stand: tensile εzz of order 2×10⁻⁵ in the measured domain (B-01); diffraction changes localised near both walls (C-01); an internal field of order a few kV/mm (D-01); defects as a plausible, untested contributor to the wall strain (C-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The 3.3 kV/mm wall field and its defect origin are not measured (C-05, C-04)

*Calculation and reading of the paper.* The 3.3 kV/mm comes from εzz/d33, with εzz the contrast between domain interior and matrix (p. 12). The abstract says wall defects induce a field of this order, and the conclusion says defects segregated at walls produce it, dropping the abstract's "likely". No defect density, charge or field is measured at a wall. The known internal field of congruent LiNbO3 is a bulk property linked to non-stoichiometry [C-005], which by the paper's own p. 12 reasoning explains the domain strain without segregation. Beam charging, projection, registration and coherent interference at walls are not excluded for the wall features. Defects remain a plausible contributor on prior work [C-007], [C-009], which is as far as the abstract's "likely originate" can be taken (C-04, Major).

*To resolve:* the same measurement on a near-stoichiometric or annealed crystal, or a wall-resolved defect or field probe.

### 3.2 Major

#### I-2: Resolution, and beam projection across the walls (A-02, A-03)

*Derivation from the paper's parameters.* With a = 5.15 Å, c = 13.86 Å and 9 keV, the (-2 4 12) Bragg angle is 53.2° and q lies 41.9° from the surface normal, in the plane crossing the walls. Incidence is then 95.1°, so the beam moves 0.09 µm sideways per µm of depth. With a signal-weighted depth of about 5–6 µm the spread is about 0.4–0.5 µm (assumes coplanar geometry as drawn in Fig. 1(b) and attenuation length 29–35 µm). The spread scales linearly with depth; it would vanish only for a non-coplanar setup, which is not described. The paper states there is no projection across the walls for any reflection. The sharp wall spikes in Fig. 2 do not rule the smear out, since they are differences with the unsmeared (0 0 12) field. The 65 nm figure also conflicts with the roughly 90 nm footprint the paper states (along the walls); the 70 nm step is only a marginal further limit.

#### I-3: The tensor maps combine changing states, with no error budget (A-04, A-05, A-07, B-01, C-01, C-03)

*Observation from Fig. 4 and p. 13.* The 5D scans took about 11 h and raised εzz by about 1.5–2×10⁻⁵ in the scanned region, comparable to every strain reported. The three reflections were recorded in sequence, sample different depths, and are subtracted from one another (Eqs. 2, 3). No uncertainty, registration accuracy or size of the angular correction is given. So the values in Fig. 2, the ~250 nm width and the reasons offered for wall strain cannot be taken as intrinsic. A falsifying test for the "artefact" reading: wall profiles that persist unchanged in a low-dose repeat with registration shifted by ±1 pixel.

#### I-4: The εyy step is mechanically inadmissible (B-02, B-03)

*Derivation.* For a stripe long in y, ∂/∂y = 0 and compatibility gives εyy = A + Bx + Cz: no step between domain and matrix. Fig. 2 shows a step of about −1.8×10⁻⁵, and the text explains it by the domain's great length, which is the reason it should be zero. A beam-modified finite patch could give a gradual domain–matrix difference, but not a jump at a coherent wall. Unless misfit dislocations are present (none reported), this points to a systematic error of order 10⁻⁵ in at least one component, which also limits trust in the others.

#### I-5: The internal-field estimate omits the reversal factor of 2 (D-01)

*Derivation, assuming a defect field frozen along the original polarisation.* Matrix strain is +d33·E, reversed-domain strain −d33·E, so the contrast is 2·d33·E and E = 2×10⁻⁵/(2 × 6 pm/V) = 1.7 kV/mm for unclamped strain. Clamping and depth averaging are expected to raise the true value, possibly back towards 3.3, by an amount that needs an elastic model. The order of magnitude stands; "3.3" is not established by the stated calculation. The result scales inversely with d33, which could not be checked at source [C-013].

#### I-6: Non-uniaxial-field and bulge interpretations (D-04, B-08)

*Reading of Figs. 2 and 3(b).* The claim that the complex strain supports a non-uniaxial internal field has no forward model; elastic clamping gives shear and in-plane terms even for a uniaxial field. Separately (B-08, Minor), ωzx falls at a similar rate in left matrix, domain and right matrix (about 0.3–0.4×10⁻³ deg/µm), as a global bend or scanner ramp would, so it does not corroborate the bulge. The εzz contrast behind the bulge picture is unaffected.

![Fig. 3(b) rotation profiles](figures/fig3b_crop.png)

*What to look at: the green ωzx line keeps its slope outside the domain (walls are the grey bands). From Fig. 3(b) of Zatterin et al., arXiv:2612.41167v1; CC BY-NC-ND 4.0; cropped.*

## 4. Minor and cosmetic points

- The ωzx profile does not corroborate the bulge (B-08; see I-6).
- Units on p. 11: "-0.8 x 10-5 and 0.4 x 10-5" are Fig. 3's values in 10⁻³ degrees; in radians they are −1.4×10⁻⁵ and +0.7×10⁻⁵ (B-09).
- εyz reaches about ±0.35×10⁻⁵, not < 0.25 (B-05); εxz and εxy vary more than the single numbers suggest (B-04, B-06); the xy-shear explanation is not established (B-07).
- 3.3 kV/mm lies above the paper's own literature range (D-02); the range itself could not be checked and reference [40] concerns LiTaO3 (D-03).
- "40 to 200 times smaller" cites no source and compares unlike widths (C-02).
- BPVE is plausible but untested (E-02); switching implications come from prior work (F-04).
- Statements attributed to [14] and [1, 15] could not be confirmed from abstracts (F-01, F-03).
- Figure S1 and the FEM results are missing (A-01, D-05).
- References [24]/[39] and [14]/[44] are duplicates; "tantalite", "niobite" and "Zhqn" are misspellings in the list.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Supports: [35] internal field ~2.5 kV/mm [C-005]; [43] wide strain regions [C-004]; [41] transverse field components [C-006]; [30] method [C-002]; [23] scanning technique [C-001]. Supports in part: [24] surface displacement [C-003]; [15] [C-007]. Could not access for the specific value: [42] d33, [37]–[40] field range, [14] on strain. All except [30] were read at abstract level only.

## 7. Methods

Good: small focused probe, continuous scanning, three independent reflections, internal reference, before/after radiation control. Gaps: resolution and projection, no error budget, sample change during the series, no compatibility or forward-model check, one domain, no data statement.

## 8. What would settle the open questions

1. A near-stoichiometric or annealed crystal measured identically (smallest set for I-1, with item 2).
2. A wall-resolved defect or field probe.
3. Diffractometer geometry per reflection and an edge-response measurement (I-2).
4. Low-dose repeat with interleaved reflections, error maps, registration test, raw patterns across a wall (I-3).
5. Coupled finite-element model of the stripe compared with all six strains and three rotations (I-4 to I-6).
6. ωzx over an unpoled region.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: full strain and rotation tensors imaged | established in part |
| B-01: domain εzz and εxx values | established in part |
| C-01: few 10⁻⁵ deformation within ~250 nm of walls | established in part |
| C-04: strain likely from defects and wall structure | established in part (plausible, untested here) |
| C-05: segregated defects give 3.3 kV/mm, origin of strain | not established |
| D-01: Eint = 3.3 kV/mm | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Focal spot size | 1 | Cannot Evaluate | Minor | High |
| A-02 | 65 nm resolution | 2 | Contradicted | Major | High |
| A-03 | No projection across walls | 2 | Contradicted | Major | High |
| A-04 | Sub-pixel precision of 10⁻⁵ | 2 | Unsupported | Major | Medium |
| A-05 | Registration of the three maps | 2 | Cannot Evaluate | Major | Medium |
| A-06 | Reference lattice | 1 | Supported | none | Medium |
| A-07 | Full tensor from three reflections | 2 | Partially Supported | Major | High |
| B-01 | Domain εzz and εxx | 2 | Partially Supported | Major | Medium |
| B-02 | Domain εyy compression | 2 | Unsupported | Major | High |
| B-03 | εyy unconstrained along y | 2 | Contradicted | Major | High |
| B-04 | εxz sign change | 1 | Partially Supported | Minor | High |
| B-05 | εyz bound | 1 | Contradicted | Minor | Medium |
| B-06 | εxy value | 1 | Partially Supported | Minor | High |
| B-07 | εxy explanation | 2 | Unsupported | Minor | Medium |
| B-08 | Bulging domain and rotation | 2 | Unsupported | Minor | High |
| B-09 | ωxy and ωyz values | 1 | Contradicted | Minor | High |
| C-01 | Deformation near walls | 2 | Partially Supported | Major | Medium |
| C-02 | Narrower than literature | 1 | Partially Supported | Minor | Medium |
| C-03 | Why walls differ | 2 | Unsupported | Major | Medium |
| C-04 | Origin in defects and wall structure | 3 | Partially Supported | Major | Medium |
| C-05 | Wall defects give 3.3 kV/mm | 3 | Unsupported | Critical | High |
| D-01 | Eint from εzz | 2 | Partially Supported | Major | Medium |
| D-02 | Agreement with literature | 1 | Partially Supported | Minor | Medium |
| D-03 | Literature field range | 1 | Cannot Evaluate | Minor | Medium |
| D-04 | Non-uniaxial field | 3 | Unsupported | Major | Medium |
| D-05 | εzz underestimated | 2 | Cannot Evaluate | Minor | Medium |
| D-06 | Bump consistent with topography | 1 | Supported | none | Medium |
| E-01 | Irradiation-induced distortion | 2 | Supported | none | High |
| E-02 | Bulk photovoltaic mechanism | 2 | Unsupported | Minor | Medium |
| E-03 | Not heating | 1 | Supported | none | Medium |
| E-04 | All domains tensile | 1 | Supported | none | High |
| F-01 | Walls not strain-free | 1 | Cannot Evaluate | Minor | Medium |
| F-02 | Congruent LiNbO3 defects | 1 | Supported | none | Medium |
| F-03 | LiNbO3 representative of all | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | Implications for switching | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chahine et al., J. Appl. Cryst. 47, 762 (2014) | abstract | confirmed |
| C-002 | Richter et al., Phys. Rev. Applied 18, 064015 (2022) | full_text | confirmed |
| C-003 | Jach et al., Phys. Rev. B 69, 064113 (2004) | abstract | confirmed |
| C-004 | Kim, Gopalan and Steiner, Appl. Phys. Lett. 77, 2051 (2000) | abstract | confirmed |
| C-005 | Gopalan et al., Appl. Phys. Lett. 72, 1981 (1998) | abstract | confirmed |
| C-006 | Stone et al., Phys. Rev. B 84, 134303 (2011) | abstract | confirmed |
| C-007 | Gopalan, Dierolf and Scrymgeour, Annu. Rev. Mater. Res. 37, 449 (2007) | abstract | confirmed |
| C-008 | Gonnissen et al., Adv. Funct. Mater. 26, 7599 (2016) | abstract | confirmed |
| C-009 | Kong et al., Adv. Mater. 32, 1806452 (2020) | abstract | confirmed |
| C-010 | Hassani et al., J. Appl. Phys. 104, 043515 (2008) | abstract | confirmed |
| C-011 | de Angelis et al., Appl. Phys. Lett. 85, 2785 (2004) | abstract | confirmed |
| C-012 | Zhi et al., Appl. Phys. Lett. 90, 032903 (2007) | abstract | confirmed |
| C-013 | Smith and Welsh, J. Appl. Phys. 42, 2219 (1971) | abstract | confirmed |
| C-014 | Nataf et al., Nat. Rev. Phys. 2, 634 (2020) | metadata | unverified |
| C-015 | Eggestad et al., J. Mater. Chem. C 12, 17099 (2024) | abstract | confirmed |
| C-016 | Stone et al., Appl. Phys. Lett. 102, 042905 (2013) | abstract | confirmed |
| C-017 | Kim et al., J. Appl. Phys. 90, 2949 (2001) | abstract | confirmed |

## Appendix C: Limits of this review

- Supporting Information (Figs. S1–S4, FEM) was not supplied and is not in the arXiv record.
- Full texts other than [30] were not read: the network policy refused the Purdue and Oxford repository hosts, and OpenAlex and arXiv searches gave no other open copy.
- No raw data; values were read from raster figures (±0.1×10⁻⁵ in strain).
- The projection estimate assumes coplanar diffraction as drawn in Fig. 1(b); the compatibility argument assumes coherent walls without dislocations.
- The 9 % structure-factor contrast (p. 6) was not checked.
