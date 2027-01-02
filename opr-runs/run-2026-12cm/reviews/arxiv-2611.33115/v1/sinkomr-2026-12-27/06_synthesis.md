# Review of "Compositionally Tunable Synthesis of High-Entropy Transition Metal Dichalcogenides Exhibiting Above-Room-Temperature Magnetism"

| | |
|---|---|
| Paper | arXiv:2611.33115v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material (33 figures, 9 tables) was not available.

## 1. Summary

The paper makes high-entropy layered double hydroxides, converts them to thin hexagonal multi-metal sulfide, selenide and telluride platelets, and reports magnetism above room temperature in (V,Cr,Fe,Co,Ni) sulfide. Platelets containing Fe, Co and Ni are shown, and scanning NV microscopy sees stray field on the larger flakes at 294 and 410 K. Two things do not hold as written. First, the measured chalcogen:metal ratio is 1.13-1.37, not near 2, and no van der Waals gap is shown. Second, nothing measured assigns the above-room-temperature signal to the high-entropy phase: SQUID background and contamination controls are not described, and inclusions or secondary phases are not excluded. The most important reason is that the signal is small (by this review's estimate, equal to about 0.09 µg of iron, to within a factor of about two) and no control addresses it.

**In plain language.** The authors made tiny flat crystals that mix several metals with sulfur, and some of them are weakly magnetic even when hot. The flakes have much more metal relative to sulfur than the class of layered material named in the title. It is not yet shown that the magnetism comes from the new material itself and not from small amounts of another substance.

## 2. What the paper establishes

- Thin hexagonal platelets containing Fe, Co and Ni together with other metals are obtained by the two-step route (B-02), with the S 2p signature of a metal sulfide (C-03). The mean cation entropy of the measured composition is 1.53R if mixing is random (B-08).
- In the NV maps the strong stray-field features sit on the larger flakes and the bare substrate is quiet (D-01). Contrast survives at 410 K, with changes (D-02, in part).
- SQUID loops show small remanence and coercivity up to 395 K in the measured specimen (E-01, E-04, in part).
- Removing V or Cr from the starting metals changes the measured magnetic response (G-01, in part).
- Coercivity to 395 K argues against a glass freezing below room temperature as the source of that signal (E-06, in part).

## 3. Main problems

### 3.1 Critical

None. Each headline claim stands in a narrower form.

### 3.2 Major

#### I-1: The products are metal-rich chalcogenides; a van der Waals dichalcogenide is not shown (B-03, G-05, C-04, C-05)

Fig. 2 gives S or Se to metal ratios of 1.20-1.37, and the other formulas on p. 8 give 1.13-1.33. If the anion lattice is full and of the CdI2 type, that is 1.46-1.77 metals per two S: a filled layer plus roughly half to three quarters of the gap sites (calculation). The four XRD peaks fit one hexagonal cell with a = 3.42 Å and c = 5.53 Å, near NiAs-type monosulfides (calculation; hypothesis that the phase is of that family). The paper defines x to allow such ratios (p. 6), which names the product but does not show a layered structure. The charge-compensation account of x cites ref. 46, which concerns sphalerite-type sulfides and only notes that stoichiometry may follow valence [C-004]. The noisy, unindexed pattern of Fig. 3g cannot exclude minor phases (C-05). A clear van der Waals gap in cross-section would falsify the structural part of this finding.

#### I-2: Above-room-temperature signal is not shown to be intrinsic (E-07, D-05, E-01)

Two methods see a signal. NV excludes bare substrate, but inclusions, surface oxide or a minor sulfide inside the flakes would map onto the same flakes. The SQUID moment is at the 1e-5 emu level, where mounting and contamination artefacts are documented [C-001], and no blank or subtraction is described. NiAs-derived iron sulfide itself stays ordered to 603 K [C-002]. HR-TEM, XRD and STEM-EDS show no second phase but state no detection limit, and the paper says on p. 18 that more definitive verification of intrinsic properties is still needed. Element-resolved hysteresis on single flakes above 300 K would settle it.

#### I-3: No Curie temperature, so no ranking (D-04)

No transition is reached and no TC is extracted. A persisting signal is a lower bound, and ranks the material only if it is shown to belong to it.

#### I-4: Interpretation of the magnetic state goes beyond the data (E-02, E-06, F-03, F-02)

The 320 K feature can arise from a sum of two magnetic components. Coercivity to 395 K argues against a glass freezing below room temperature, but not against clusters blocked at higher temperature; no AC susceptibility was measured. The 0.283 eV compared with kBT is a total for 18 metal atoms (15.7 meV each), so the ratio depends on the cell size.

#### I-5: DFT does not describe the measured material, and the argument for Fig. 5 is not borne out (F-01, G-02)

The cell has S:metal 1.56 and 22% Ni against 1.20 and 36% measured. The text expects near-cancellation in the V-containing four-metal compound and a dominant spin component in the Cr-containing one, but the V compound has about 4-8 times the saturation moment. Neither was computed.

#### I-6: Synthesis and homogeneity claims in the abstract need narrowing (B-01, B-04, B-05)

Atomic-level mixing in the LDH is not testable from the main text. SEM-EDS maps are uniform, but the STEM-EDS Fe map (Fig. 2o3) is weaker at the centre than at the rim. Size, thickness and stoichiometry are not shown to be controlled.

#### I-7: Composition tunes the response, but not from ferromagnet to antiferromagnet (G-01, G-04)

Both four-metal sulfides and the five-metal one show hysteresis; none is shown to be antiferromagnetic. Compositions, phases and replicates of the four-metal samples are not given in the main text.

## 4. Minor and cosmetic points

- A-01: 'Only SSR and CVT' is contradicted by the liquid-phase route of ref. 22 [C-009] and a precursor route [C-005].
- A-02: 'Exclusively groups 4-6' is contradicted: Mn and Fe were already alloyed into layered high-entropy dichalcogenides, including in the paper's ref. 26 [C-006], and Mn and Re in (MoWReMnCr)S2 [C-005].
- A-03: Ref. 32 attributes its TC gain to spinodal decomposition, not to high entropy (abstract) [C-008].
- B-06: Zr, W, Mn, Cu and Zn compounds are shown only in the supplement.
- B-07: Ni fractions of 0.40 and 0.36 exceed the stated 35 at.% limit.
- B-09: No mixing enthalpy is given for the entropy-compensation statement.
- C-01: Single-phase nature rests on one HR-TEM field.
- C-02: XPS states lack charge reference; Co2+ at 784.54 eV needs checking.
- C-06: Stability data are only in the supplement.
- D-02: 'Largely unchanged' at 410 K: several features change shape or sign.
- D-03: Easy-cone anisotropy and sub-100 nm domains rest on an unsupplied reconstruction, which is not unique without added assumptions [C-003].
- D-06: Thickness dependence is only in the supplement.
- E-03: Absolute moments rest on a mass estimate in the supplement; the 3 K value (1.67 against about 0.27 at 100 K) suggests a separate low-temperature contribution.
- E-04: Fig. 4d and 4f disagree on M(395 K) against M(300 K) at 2000 Oe.
- E-05: NV-SQUID agreement unverifiable; bias given as 56 G and as 50-100 Oe.
- F-04: Refs. 59 and 60, cited for U values, are black phosphorus Raman studies [C-010, C-011]; ref. 58 defines the method [C-013].
- G-03: Fig. 5 caption says above room temperature; loops stop at 300 K.
- Fig. 4a scale bar has no length; Fig. 4b, c label temperature with a lower-case k.

## 5. Concerns raised at intake

None (standard review).

## 6. References

All 60 records match. Deep-dives: ref. 26 supports its use; ref. 22 in part; ref. 58 in part (method, not the U values); ref. 32 contradicts its use (abstract); ref. 46 supports its use only in part (valence and stoichiometry in other sulfide structures); refs. 59, 60 do not support theirs; ref. 50 could not be judged from the abstract. Refs. 30 and 31 carry correction notices; neither was opened and no finding rests on them.

## 7. Methods

SQUID background and contamination control, the central gap, and missing sample mass (Topic 1). Moments from M(T) and M(H) disagree at one point (Topic 2). NV observation sound, reconstruction and scan parameters missing (Topic 3). Phase identification by eye against binary cards; stoichiometry at odds with the name (Topic 4). XPS unreferenced, S 2p sound (Topic 5). No batch counts, blank controls, source data or supplement (Topic 6).

## 8. What would settle the open questions

Smallest set for the two most consequential problems (I-1, I-2): items 1 to 3.

1. Element-resolved hysteresis (XMCD) above 300 K on single flakes.
2. SQUID raw moments, sample mass, and a blank substrate from the same furnace run.
3. Cross-sectional HAADF-STEM with EDS or EELS, and Rietveld XRD with impurity limits.
4. M(T) above 400 K to find ordering temperatures.
5. AC susceptibility against frequency and aging tests.
6. Posting of the supplement and source data.
7. DFT at the measured stoichiometry over several configurations.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: LDH step gives atomic-level mixing | not established |
| B-03: The products are 2D HE dichalcogenides | established in part |
| B-04: Elemental distribution stays homogeneous | established in part |
| B-05: Synthesis circumvents SSR/CVT and controls structure | established in part |
| E-07: Intrinsic robust magnetism above room temperature | established in part |
| G-01: V-free compound differs from Cr-free compound | established in part |
| G-04: Tunable from ferromagnetic to antiferromagnetic | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Only SSR and CVT have been used | 1 | Contradicted | Minor | High |
| A-02 | Only group 4-6 metals so far | 2 | Contradicted | Minor | High |
| A-03 | Ref. 32 as evidence for an entropy effect on TC | 2 | Contradicted | Minor | Medium |
| B-01 | LDH step gives atomic-level mixing | 2 | Cannot Evaluate | Major | Medium |
| B-02 | Fe, Co, Ni incorporated beyond groups 4-6 | 2 | Supported | none | High |
| B-03 | The products are 2D HE dichalcogenides | 2 | Partially Supported | Major | High |
| B-04 | Elemental distribution stays homogeneous | 2 | Partially Supported | Major | Medium |
| B-05 | Synthesis circumvents SSR/CVT and controls structure | 2 | Partially Supported | Major | Medium |
| B-06 | Further compositions and elements | 2 | Cannot Evaluate | Minor | Medium |
| B-07 | All compositions fall in the HEM range | 1 | Contradicted | Minor | High |
| B-08 | Configurational entropy value | 1 | Supported | none | High |
| B-09 | Entropy compensates the mixing enthalpy | 2 | Unsupported | Minor | High |
| C-01 | Exfoliated crystal is single phase at the nanoscale | 1 | Partially Supported | Minor | High |
| C-02 | Cations and oxidation states from XPS | 2 | Partially Supported | Minor | Medium |
| C-03 | Sulfide formation from S 2p | 1 | Supported | none | High |
| C-04 | Charge compensation produces the S2-x lattice | 2 | Unsupported | Major | Medium |
| C-05 | XRD shows a single-phase high-entropy material | 2 | Partially Supported | Major | Medium |
| C-06 | Thermal and environmental stability | 1 | Cannot Evaluate | Minor | High |
| D-01 | Stray field originates from the flakes, not the substrate | 2 | Supported | none | High |
| D-02 | Magnetic pattern unchanged at 410 K | 2 | Partially Supported | Minor | Medium |
| D-03 | Easy-cone-like anisotropy and sub-100 nm domains | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | One of the highest TC reported | 3 | Unsupported | Major | High |
| D-05 | Signal originates from the crystals, not impurities | 2 | Partially Supported | Major | High |
| D-06 | Stray field grows with thickness | 1 | Cannot Evaluate | Minor | High |
| E-01 | Magnetism persists to 400 K (MPMS) | 2 | Partially Supported | Major | Medium |
| E-02 | 320 K anomaly is an intrinsic spin reorientation | 2 | Unsupported | Major | Medium |
| E-03 | Saturation moments | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | Remanence and coercivity | 2 | Partially Supported | Minor | Medium |
| E-05 | NV and MPMS magnetizations agree | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | Not a spin glass | 2 | Partially Supported | Major | Medium |
| E-07 | Intrinsic robust magnetism above room temperature | 2 | Partially Supported | Major | High |
| F-01 | DFT ground state is ferrimagnetic | 2 | Partially Supported | Major | Medium |
| F-02 | Energy barriers exclude a glassy state | 2 | Unsupported | Major | High |
| F-03 | Together the data indicate ferrimagnetism, not glass | 2 | Unsupported | Major | Medium |
| F-04 | DFT+U parameters and their references | 1 | Partially Supported | Minor | High |
| G-01 | V-free compound differs from Cr-free compound | 2 | Partially Supported | Major | Medium |
| G-02 | Ferrimagnetic argument for the V and Cr compounds | 2 | Unsupported | Major | Medium |
| G-03 | Four-metal loops and hysteresis above room temperature | 1 | Partially Supported | Minor | High |
| G-04 | Tunable from ferromagnetic to antiferromagnetic | 2 | Partially Supported | Major | High |
| G-05 | Translation to van der Waals 2D systems | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Garcia et al., doi:10.1063/1.3060808 | full_text | confirmed |
| C-002 | Armstrong, arXiv:1203.1475 | full_text | confirmed |
| C-003 | Dovzhenko et al., arXiv:1611.00673 | full_text | confirmed |
| C-004 | Xiao et al., doi:10.1021/acs.chemmater.3c00363 | full_text | corrected |
| C-005 | Qu et al., doi:10.1002/advs.202204488 | full_text | confirmed |
| C-006 | Ying et al., doi:10.1021/jacs.1c01580 | full_text | confirmed |
| C-007 | Chen et al., arXiv:2102.10306 | full_text | confirmed |
| C-008 | Rao et al., doi:10.1002/adfm.202007668 | abstract | corrected |
| C-009 | Wang et al., doi:10.1021/jacs.4c11363 | abstract | corrected |
| C-010 | Ling et al., doi:10.1021/acs.nanolett.5b04540 | full_text | confirmed |
| C-011 | Ribeiro et al., doi:10.1021/acsnano.5b00698 | abstract | confirmed |
| C-012 | Sun et al., doi:10.1039/d3cc01662e | abstract | confirmed |
| C-013 | Dudarev et al., doi:10.1103/physrevb.57.1505 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. 1-33, Tables 1-9 and texts, and the Source Data file, were not available.
- Publisher full text not reached for refs. 22, 32, 50, 58, 60; only abstracts were read. Some repositories were blocked by the network policy.
- Refs. 26 and 59 and several outside sources were read as preprints or accepted manuscripts.
- C-003 and C-005 were read only in the passages the review relies on.
- The silicon susceptibility and iron saturation moment used in estimates are recalled textbook values, not verified in this run.
- Values read from plots carry the reading uncertainty of rendered figures.
- Typical XPS satellite and line positions used in C-02 are recalled, not checked.
- Not a human review.
