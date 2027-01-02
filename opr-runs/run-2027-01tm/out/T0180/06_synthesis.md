# Review of "Discovery of a nonsymmorphic superconductor with spontaneous rotational symmetry breaking and nontrivial zero modes"

| | |
|---|---|
| Paper | arXiv:2605.11395v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that PtPb4, a superconductor with a nonsymmorphic tetragonal structure, shows twofold field-angle anisotropy in transport, an elongated vortex core and an unsplit zero-energy vortex state, and reads these as spontaneous rotational symmetry breaking and possible Majorana physics. The field-angle modulations, the 0.4 K gap and the unsplit central peak are visible in the data. The interpretations are not established. The main reasons: the two transport geometries have their minima 90° apart without comment and ordinary origins (tilt, stacking, strain) are untested; the vortex core in the map is elongated by about 1.2, not the quoted 1.8; and an unsplit peak does not by itself separate a Majorana state from ordinary core states. The field and length scales from STM also disagree with published values for this compound by large factors.

**In plain language.** The authors measured how a superconducting crystal responds as a magnetic field is turned, and looked at one magnetic vortex with a scanning microscope. Some two-fold patterns are there. The data do not show that the superconductor itself chooses a direction, and they do not show the exotic particle-like state mentioned. Several numbers do not fit together.

## 2. What the paper establishes

- The Pb-Pt-Pb layered tetragonal structure type (A-01), good mosaic quality (A-04) and a square surface lattice (C-01).
- Z2 values that agree with published calculations for tetragonal PtPb4 (A-02).
- A resistive transition near 2.8 K (B-01) and a clear twofold modulation of both ρab (B-02, B-03) and ρc (B-05) with field angle in the superconducting transition region, gone near the top of the transition (B-04).
- A 0.42 meV gap at 0.4 K with a uniform 125 nm linecut (C-02, C-03).
- A zero-bias vortex-core peak that does not visibly split at 0.4 K resolution (D-05), shown with full linecut spectra.
- A fair account that the structure is debated (E-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Spontaneous symmetry breaking is not shown by transport (B-09, A-03)

ρab is lowest with H along b; ρc is lowest, and Hc2 highest, with H along a (Figs. 2c,d; 3b,f). The text does not mention this or say whether the same crystal was used. Two nematic domains could explain it, but so could field tilt or strain. Alignment of the rotation plane is not described, and stacking variants with twofold symmetry are reported for PtPb4 [C-002] [C-003]; the STEM, XRD and single-crystal orientation reported do not show they are absent from the measured pieces (A-03). The tilt needed depends on an unmeasured anisotropy: a few degrees if it is 5 or more, implausibly large if near 1 (Topic 2). Resolution: two-axis rotation on several structurally verified, annealed crystals.

#### I-2: The vortex data do not give direct evidence of a symmetry-broken condensate (D-04, D-01, D-03)

The map shows an axis ratio of about 1.14 to 1.17 by this review's colour-map moment analysis and about 1.2 for the drawn ellipse; the linecut guides suggest about 1.4 (D-01). One vortex is shown; the orthogonal pair is in Figure S10, which was not supplied (D-03), and even as described it would not exclude stacking domains. Tip, drift, calibration and pinning are not addressed (D-04). Resolution: many vortices, rotated scan frames, local structure.

#### I-3: Topological superconductivity and nontrivial zero modes are not established (D-07)

No topological surface state at E_F and no pairing symmetry is measured; the Z2 values are a bulk normal-state property (A-02). The unsplit peak is the main evidence. With an assumed E_F of 0.05 to 0.5 eV, ordinary core levels are spaced by 0.35 to 3.5 µeV against a thermal resolution near 120 µeV; absence of splitting counts against a clean trivial core, but disorder also produces it (D-06). A millikelvin STM study reports conventional s-wave behaviour, without excluding surface states on flat terraces [C-004]. Resolution: surface-state spectroscopy and discriminating vortex measurements.

### 3.2 Major

#### I-4: Temperature series of the gap does not reach Tc (C-04)

There is no spectrum between 0.8 and 4.2 K, and the gap depth at 0.8 K is about 0.2 of that at 0.4 K, where a thermally broadened 0.42 meV gap with Tc = 2.8 K should keep about 0.97. The claim that the series traces suppression up to 2.8 K is contradicted by the figure.

#### I-5: Field and length scales are inconsistent (C-05, D-02)

The 20 mT field is called consistent with Fig. 2b, which is for in-plane field and shows superconducting downturns at 50-60 mT. Published out-of-plane μ0Hc2(0) is 0.356 T [C-001], about 17 to 18 times larger. This paper's transport fields are also far below published ones, so its crystals may differ; Fig. 2b still cannot support an out-of-plane comparison. The fitted ξa and ξb imply μ0Hc2 = Φ0/(2π ξa ξb) = 6.3 mT, below the 10 mT at which the vortex was imaged. The cuts drawn on the map are about 270-280 nm long on its scale bar, while 400 nm is plotted.

#### I-6: Novelty is framed too broadly (E-01)

PtPb4 superconductivity and its nonsymmorphic band structure were reported before [C-001] [C-003]. What can be new is the field-angle and vortex data.

#### I-7: Majorana consistency needs a caveat (D-06)

The unsplit peak is compatible with a Majorana state but does not by itself favour it over ordinary core states, through unresolved levels or disorder; the Abstract gives no such caveat.

## 4. Minor and cosmetic points

- A-05: EDS in the text, EELS in the caption (Cosmetic).
- B-04: no angular sweep above Tc, though the modulation is gone near the top of the transition.
- B-06: the domain explanation of the fourfold component is untested.
- B-07: Hc2 criterion unstated; ratio reads as about 1.35; temperature-dependent data not shown.
- B-08: contacts differ from a Corbino disk; ρc derivation not given.
- E-03: nodal lines are gapped by spin-orbit coupling except at isolated points [C-003].
- E-04, E-05: hypothesis and outlook statements without supporting tests.
- Fig. 2e and 2f captions are interchanged (B-03); the label "H // I" is wrong for a rotating in-plane field (B-02).

## 6. References

[53] and [54] support the structural-debate sentence. [39] supports the nodal-line statement only in part, and reports the same Z2 values as the paper. [18] supports the analogy, and [19] is a useful standard for field alignment that the present measurements do not match. The paper does not cite the millikelvin STM study of PtPb4 [C-004], and does not use [53]'s Hc2. A PtPb4 anisotropy report published after this preprint, with overlapping authors [C-007], was not opened; no finding rests on it. Most other references were not checked.

## 7. Methods

Sound: atomic-resolution imaging, ±H averaging, field and temperature series, full linecut spectra. Gaps: structure of measured crystals, field alignment, a sweep above Tc, sample and vortex counts, fit ranges and uncertainties, thermometry and field scale, specification of the DFT, data on request only.

## 8. What would settle the open questions

Smallest set for the Critical findings is items 1-3.

1. Two-axis field rotation on several annealed, stacking-checked crystals, with both geometries on one crystal.
2. Vortex maps of many cores with rotated scan frames, on verified regions, with S10-type data.
3. A measured surface state at E_F and vortex spectroscopy able to separate core levels from a zero mode.
4. Calibrated temperature series from 0.4 to 3 K.
5. Out-of-plane transport on the STM crystal, and ξ fits consistent with Hc2, with reconciled length scales.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: discovery of a nonsymmorphic superconductor with these properties | established in part |
| A-02: nontrivial band topology | established (agrees with published calculations; Figure S1 not seen) |
| B-09: transport evidences spontaneous rotational symmetry breaking | not established |
| D-01: elliptical, twofold vortex | established in part |
| D-04: direct real-space evidence of a symmetry-broken state | not established |
| D-05: unsplit zero-energy vortex bound state | established |
| D-06: consistent with a Majorana bound state | established in part |
| D-07: nontrivial topological superconductivity and zero modes | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Shastry-Sutherland Pb layers | 1 | Supported | none | High |
| A-02 | Band topology | 2 | Supported | none | Medium |
| A-03 | Crystals are tetragonal, not the C2 polytype | 2 | Partially Supported | Major | Medium |
| A-04 | High crystalline quality | 1 | Supported | none | High |
| A-05 | Elemental mapping | 1 | Partially Supported | Cosmetic | High |
| B-01 | Resistive transition at 2.85 K | 1 | Supported | none | High |
| B-02 | Twofold in-plane magnetoresistance | 2 | Supported | none | High |
| B-03 | AMR of 194% | 1 | Supported | none | Medium |
| B-04 | Anisotropy vanishes in the normal state | 2 | Partially Supported | Minor | Medium |
| B-05 | Twofold c-axis resistivity | 2 | Supported | none | High |
| B-06 | Fourfold component from domains | 2 | Unsupported | Minor | Medium |
| B-07 | Hc2 and H0 anisotropy | 2 | Partially Supported | Minor | High |
| B-08 | Corbino-like geometry isolates c-axis current | 1 | Partially Supported | Minor | Medium |
| B-09 | Spontaneous symmetry breaking from transport | 3 | Unsupported | Critical | Medium |
| C-01 | Fourfold surface lattice | 1 | Supported | none | Medium |
| C-02 | Gap of 0.42 meV | 1 | Supported | none | High |
| C-03 | Uniform gap | 1 | Supported | none | Medium |
| C-04 | Gap followed up to 2.8 K | 1 | Contradicted | Major | High |
| C-05 | Critical field of 20 mT agrees with transport | 2 | Contradicted | Major | Medium |
| D-01 | Elliptical vortex core | 2 | Partially Supported | Major | Medium |
| D-02 | Coherence-length ratio 1.8 | 2 | Contradicted | Major | High |
| D-03 | Orthogonal vortex domains | 3 | Cannot Evaluate | Major | Medium |
| D-04 | Direct real-space evidence of broken symmetry | 3 | Unsupported | Critical | Medium |
| D-05 | Unsplit zero-energy bound state | 2 | Supported | none | Medium |
| D-06 | Consistency with a Majorana state | 3 | Partially Supported | Major | Medium |
| D-07 | Topological superconductivity and nontrivial zero modes | 3 | Unsupported | Critical | High |
| E-01 | Discovery framing | 3 | Partially Supported | Major | High |
| E-02 | Open structural debate | 1 | Supported | none | High |
| E-03 | Nodal lines from nonsymmorphic symmetry | 1 | Partially Supported | Minor | High |
| E-04 | Nematic origin as a possibility | 3 | Unsupported | Minor | Medium |
| E-05 | Platform for topological devices | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Q. Xu, B. Li, L. Zhang et al., Superconductivity in PtPb4 with Possible Nontrivial Band Topology, Phys. Rev. B 104, 125127 (2021) | full_text | corrected |
| C-002 | K. Lee, D. Mou, N. H. Jo et al., Evidence for large Rashba splitting in PtPb4 from angle-resolved photoemission spectroscopy, Phys. Rev. B 103, 085125 (2021) | full_text | confirmed |
| C-003 | H. Wu, A. M. Hallas, X. Cai et al., Nonsymmorphic symmetry-protected band crossings in a square-net metal PtPb4, npj Quantum Mater. 7, 31 (2022) | full_text | confirmed |
| C-004 | P. García Talavera, J. A. Moreno, E. Herrera et al., Superconducting density of states of PtPb4, arXiv:2507.21013 (2025) | full_text | confirmed |
| C-005 | R. Tao, Y.-J. Yan, X. Liu et al., Direct visualization of the nematic superconductivity in CuxBi2Se3, Phys. Rev. X 8, 041024 (2018) | full_text | confirmed |
| C-006 | S. Yonezawa, K. Tajiri, S. Nakata et al., Thermodynamic evidence for nematic superconductivity in CuxBi2Se3, Nat. Phys. 13, 123 (2017) | full_text | confirmed |
| C-007 | S. Lv, H. Guo, T. Gao et al., Signatures of quasi-two-dimensional superconductivity with in-plane anisotropy in nonsymmorphic PtPb4, Phys. Rev. Materials 10, 094803 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figures S1-S10 were not available.
- Cited works were read as arXiv versions; published versions were not opened.
- [C-007] and reference [52] were not opened (publisher refused; no open copy found for [C-007]). [C-007] may contain further transport data on this question.
- Most of the paper's references were not checked.
- Values read from figures carry the stated reading errors; the vortex-map analysis inverts a rendered colour map and is approximate.
- No raw data were available. No person has checked this review.
