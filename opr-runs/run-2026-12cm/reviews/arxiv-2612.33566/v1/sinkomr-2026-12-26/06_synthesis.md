# Review of "Observation of a Canted Antiferromagnetic Modulation in Cr5Te8 and its Role in Magnetoresistance"

| | |
|---|---|
| Paper | arXiv:2612.33566v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports neutron diffraction on monoclinic Cr5Te8 showing a magnetic modulation with a tripled cell between the ferromagnetic (FM) and paramagnetic states, where a large negative magnetoresistance (MR) had been reported, and argues that canting of the moments causes the MR. The modulated phase is well established: satellites on two crystals and two instruments, with temperature dependence and suppression by a field along the layer normal. A non-collinear structure is favoured by the refinement, but its detailed geometry depends on the symmetry and constraints chosen. The mechanism claim goes further than the data: they tie the MR to the field-driven change from a modulated antiferromagnetic phase to FM, and contain no test that isolates canting. An earlier paper with overlapping authorship (ref. [10]) explains the same MR with a collinear interlayer antiferromagnet, and the preprint does not compare the two.

**In plain language.** In this crystal there is a narrow temperature range where the magnetic moments arrange in a pattern that repeats every six atomic layers (three crystal unit cells), and a modest magnet aligns them and lowers the electrical resistance. The new measurements show that pattern convincingly. They do not show that the tilt of the moments, as opposed to the pattern itself, is what causes the resistance change. The statement that this is the first observation of tilted moments in this material family conflicts with earlier work.

## 2. What the paper establishes

- A magnetic modulation with k ≈ (0,0,1/3) exists from about 155 to 180 K (C-01, C-03), reproduced on a second crystal (C-05).
- It has in-plane moment components, shown directly by the (0,0,2±1/3) satellites (D-01).
- A field along the layer normal removes the satellites while the FM intensity grows (E-02).
- The twin-resolved crystal structure, with a full Cr4 site and an empty Cr7 site, is carefully done (A-01, A-02).
- The FM moments are out of plane (B-02), about 2.7 µB, consistent with a related compound and with magnetization (B-04). The stated Cr–Te bond asymmetry follows from the coordinates (G-01).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The data do not isolate canting as the cause of the MR (F-01, F-02, F-03)

No measurement varies the canting separately from the existence of the modulated phase. The paper's own picture is that the modulated phase scatters like a paramagnet and the field turns it into a lower-resistance ferromagnet; the canting angle does not enter. Ref. [10] [C-001] attributes the same MR to antiparallel stacking of FM CrTe2 layers, switched by the field. A collinear or differently modulated antiferromagnet would produce the same overlap of temperature windows and the same field suppression. The refinement disfavours a collinear state within the models tried, which is a statement about the structure, not about which feature of the structure sets the resistance. The counterfactual that without canting the moments "could not be effectively aligned by a small field" is asserted without estimate or control.

What the data support: the large MR accompanies the field-induced transition from the modulated antiferromagnetic phase to FM. To go further: a comparison of measured or calculated MR between canted and collinear states, or a crystal in which the phase is absent.

#### I-2: The match between neutron and transport data is weaker than stated (E-01, E-04)

The temperature dependences are not "essentially identical". Read from Fig. 3 and normalized to their maxima:

| T (K) | satellite intensity | −MR |
|---|---|---|
| 155 | 0.69 ± 0.14 | 0.99 |
| 170 | 0.68 ± 0.06 | 0.50 |
| 175 | 0.49 ± 0.07 | 0.23 |
| 180 | 0.20 ± 0.04 | 0.00 |

(MR reading uncertainty about ±0.03.) They share a window.

In Fig. 4b the transition fields do agree, including their rise with temperature, and that is a real result. But the neutron symbols are intensity, not a canting angle, and are plotted on a second axis with unstated offsets and scales: at high field they sit at about 4, 10 and 15 units although the 170 K satellite in Fig. 4a goes to zero, and the 170 K step is about 8 units against about 19 in Fig. 4a. Transport and neutron crystals also differ; with µ0M about 0.28 T (estimate for 1.5 µB per Cr in 63 Å³), a difference ΔN in demagnetizing factor can shift the transition field by up to about ΔN × 0.3 T, and no shapes are given.

To resolve: resistance and diffraction on one characterized crystal with one thermometer, or stated scalings, shapes and demagnetization factors.

#### I-3: The refined magnetic geometry is model-dependent (D-03)

A symmetry-1 model fits with a lower goodness of fit (1.86) than the adopted model (2.05) and has a Cr5 plane 6.6(31)° from the normal, not 22°, with Cr6 modulated along b only. It is rejected because its moments are too large; that objection is reasonable for Cr5 (3.32 µB) but rests on an absolute scale whose factor is given as 35000 at 200 K, 7300 at 170 K and 12000 at 6 K without explanation. In the adopted symmetry the Cr6 spiral plane is fixed to contain the normal. No R-factors or magnetic structure file are given, and two rows of Table S6 are interchanged relative to the text. A non-collinear modulation is supported; the angles and the Cr6 plane are not firmly determined. Polarized neutrons on a few satellites, or a refinement that separates the models on intensities alone, would settle it.

#### I-4: Priority and prior-work statements conflict with published neutron results (G-03, G-04)

Refinements reporting canted ordered moments exist for Cr3+δTe4 (arXiv:2512.06262) [C-003] and Cr7Te8 (arXiv:2601.15702) [C-004], both in the Cr1+xTe2 family and both predating this preprint. Ref. [19], cited by the preprint among studies that did not reveal canted phases, is reported in [C-003] to show AFM as well as FM order in monoclinic Cr5Te8 (its own text was not reached here; a search summary, not verified, describes a canted structure below 70 K). A canted modulated phase above TC was not found in earlier work, so the statement should be narrowed to that.

## 4. Minor and cosmetic points

- D-02: the second half of the canting argument is wrong as written. (2,0,±1/3) lies 5.4° from the plane, and an in-plane moment perpendicular to Q scatters there with full weight, so a purely in-plane spiral would produce both satellite families. The out-of-plane component is supported by the refinement, not by this argument.
- D-04: the 1.80(3) µB uncertainty does not evidently include the 5.5% scale-factor error (combined about ±0.06 µB).
- D-05: a freely refined Cr4 moment is 0.04 ± 0.8 µB, so the bound is loose.
- B-01, C-02: TC is 155 K in the text and about 149 K in Fig. 3, while the FM intensity persists to about 162 K, overlapping the modulated phase.
- F-05: the Fig. 3b resistance curve reads 0.06–0.08 mΩ above the zero-field values of the ref. [10] field sweeps.
- A-04: ref. [10] indexes its crystals as trigonal; the phase of the transport crystal is not documented.
- B-03, C-04, E-03: the FM refinement, the chopper comparison and the in-plane-field data are not shown.
- D-06, G-06: supporting analysis is in a thesis or unpublished.
- G-05: field switching from AFM to FM was already proposed for this compound.
- A-03: the source for the trigonal variant's TC could not be checked.
- Cosmetic: ref. [43] is about optical circular dichroism, not DMI; ref. [39] is a review of Mott transitions and is an unlikely source for spin-disorder scattering.

## 6. References

Ref. [10] supports the MR data but offers a different mechanism that the preprint does not discuss. Ref. [17] supports the FM moment comparison. Ref. [19] could not be read. Ref. [39] could not be read beyond its abstract. Ref. [43] does not support its use and carries a correction notice (content not read).

## 7. Methods

Sound: twin-resolved structure refinement; identification of the modulation with temperature, field and a second crystal. Gaps: no agreement factors or structure file; unexplained scale factors; neutron-transport overlay without scaling, thermometry or demagnetization information; in-plane-field control not shown; data on request only.

## 8. What would settle the open questions

1. Resistance and satellite intensity versus T and H on one characterized crystal, same geometry and thermometer (I-2).
2. A test of canting against collinear antiferromagnetic order: transport calculation or a comparison sample (I-1).
3. Refinement table with R-factors, a basal-plane-only test, explanation of the scale factors, deposited mCIF; or polarized neutrons (I-3, D-02).
4. Restating the priority claim and reporting what ref. [19] found (I-4).
5. Showing the in-plane-field and chopper data.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: modulation with tripled cell | established |
| C-03: present from 155 to 180 K | established |
| D-03: canted spiral geometry | established in part |
| E-01: same temperature dependence as MR | established in part |
| E-02: field drives the phase into FM | established |
| E-04: canting removed at the same rate as MR | established in part |
| F-01: MR originates from canting | established in part |
| F-02: canted phase essential for MR | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Monoclinic C2/m structure | 1 | Supported | none | High |
| A-02 | Cr4 full, Cr7 empty | 1 | Supported | none | High |
| A-03 | Trigonal variant has higher TC | 1 | Cannot Evaluate | Minor | Low |
| A-04 | MR crystals from same batch | 1 | Partially Supported | Minor | Medium |
| B-01 | TC = 155 K | 1 | Partially Supported | Minor | High |
| B-02 | No in-plane FM component | 1 | Supported | none | High |
| B-03 | No FM moment on intercalated Cr | 2 | Unsupported | Minor | High |
| B-04 | FM moment 2.7 µB | 1 | Supported | none | Medium |
| B-05 | 10% negative MR window | 1 | Supported | none | High |
| C-01 | Satellites, tripled cell | 2 | Supported | none | High |
| C-02 | FM vanishes, then modulation | 2 | Partially Supported | Minor | Medium |
| C-03 | Phase from 155 to 180 K | 2 | Supported | none | High |
| C-04 | Modulation is static | 2 | Unsupported | Minor | Medium |
| C-05 | Second crystal agrees | 1 | Supported | none | High |
| D-01 | (00L) satellites show in-plane moments | 1 | Supported | none | High |
| D-02 | Two families show both components | 2 | Unsupported | Minor | High |
| D-03 | Refined spiral geometry | 2 | Partially Supported | Major | Medium |
| D-04 | Moment 1.80(3) µB | 2 | Partially Supported | Minor | Medium |
| D-05 | No moment on intercalated Cr | 2 | Partially Supported | Minor | High |
| D-06 | Lower symmetries confirm | 2 | Cannot Evaluate | Minor | High |
| E-01 | Satellite and MR T-dependence identical | 2 | Partially Supported | Major | High |
| E-02 | Field converts phase to FM | 2 | Supported | none | High |
| E-03 | No in-plane-field effect | 1 | Unsupported | Minor | High |
| E-04 | Canting removed at same rate as MR | 2 | Partially Supported | Major | High |
| F-01 | MR originates from canting | 3 | Partially Supported | Major | High |
| F-02 | Canted phase essential | 3 | Partially Supported | Major | Medium |
| F-03 | Without canting, no switching | 3 | Unsupported | Major | Medium |
| F-04 | No R step at 180 K | 2 | Supported | none | Medium |
| F-05 | R(T) curve from ref. [10] | 1 | Partially Supported | Minor | Medium |
| G-01 | Cr-Te bonds differ by 0.03 Å | 1 | Supported | none | High |
| G-02 | DMI as possible origin | 1 | Supported | none | Medium |
| G-03 | No prior canted-phase measurements | 2 | Contradicted | Major | Medium |
| G-04 | First canted moments in family | 3 | Contradicted | Major | Medium |
| G-05 | New pathway to large MR | 2 | Partially Supported | Minor | Medium |
| G-06 | Intercalant orders at low T | 2 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. 2022 (ref. [10]), accepted manuscript | full_text | confirmed |
| C-002 | Cao et al. 2019 (ref. [17]), accepted manuscript | full_text | confirmed |
| C-003 | Bhartiya et al., arXiv:2512.06262 (2025; v2 2026) | full_text | corrected (year) |
| C-004 | Guratinder et al., arXiv:2601.15702 | full_text | confirmed |
| C-005 | Huang et al. 2008 (ref. [19]) | metadata | unverified |
| C-006 | Laad and Craco 2024 (ref. [39]) | abstract | confirmed |
| C-007 | Parrish et al. 2025 (ref. [43]) | abstract | confirmed |
| C-008 | Cui et al. 2024 (ref. [40]) | abstract | confirmed |
| C-011 | Bensch et al. 1997 (ref. [36]) | metadata | unverified |

## Appendix C: Limits of this review

- Ref. [19] (publisher refused, other hosts unreachable) and ref. [36] were not read; refs. [18] and [20] were not read and nothing rests on them.
- Ref. [10] and ref. [17] were read as accepted manuscripts.
- Values from figures were read by eye from rendered pages.
- The raw data, the thesis (SI ref. [11]) and ref. [45] were not available; no refinement was re-run.
- The two external neutron studies in I-4 are preprints.
