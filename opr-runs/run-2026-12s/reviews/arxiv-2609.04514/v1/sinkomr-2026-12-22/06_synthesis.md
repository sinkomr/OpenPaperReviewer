# Review of "Triboelectrification of a dense metal-organic framework for resilient mechanical energy harvesters"

| | |
|---|---|
| Paper | arXiv:2609.04514v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper adds ZIF-zni, the densest zeolitic imidazolate framework, to polyurethane (PU) and tests the film against PDMS as a contact-separation triboelectric generator. The device data show that the composite works: under the standard test (about 100 N, 2.5 mm, 2 Hz) a 20 wt% film gives about 480 V peak and about 1.3 W m⁻² instantaneous peak power, holds its voltage to about 94,000 cycles, still operates above 500 N and drives a floor-tile demonstration. The explanation of why it works is not established: no experiment isolates any proposed cause, no interfacial polarization is measured or calculated, and the claimed "reduced dielectric screening" is shown by no comparison. The roughly fivefold gain over PU also shrinks to about 1.3 times in peak-to-peak voltage on the paper's second test rig.

**In plain language.** The researchers made a plastic film containing tiny crystals, and tapping it against silicone produces electricity. The film does produce more than the plain plastic. How much more depends on how it is tested, and the reasons given for the improvement have not been shown.

## 2. What the paper establishes

- The filler is made as the expected phase and survives in the films (A-01, A-02, A-03); it is the densest known ZIF (A-05).
- Device behaviour: a 20 wt% film outperforms PU under the standard test and is the best loading tried (B-01, B-04, F-01), with peak power near 1.3 W m⁻² (B-07), capacitor charging and LED lighting (B-08, B-09), stable peak voltage to about 94,000 cycles (B-06), and operation above 500 N (D-01, D-03).
- Demonstrations: a floor tile with several participants and stepwise capacitor charging (D-04, D-05); a humidity trend (D-06).
- Characterisation: surface potential rises and pull-off work falls with loading as measured (C-01, C-03); roughness is not the whole story (C-08); nano-FTIR locates a crystal at the composite surface (C-09); Raman shows no peak shifts in the composite (C-13).
- The paper states several limits itself: uncalibrated work function, bulk DFT that does not describe the interface, and porosity not isolated.

## 3. Main problems

### 3.1 Critical

#### I-1: No test connects the output to the proposed mechanism or design descriptors (F-02, F-06)

The abstract says the enhancement arises from favourable interfacial polarization and surface-accessible ZIF domains, and names interfacial electronic structure and polarization as key design parameters. Interfacial polarization is not measured. The electronic structure is calculated for bulk ZIF-zni only, and p. 14–15 say this does not describe the interface or prove charge transfer. There is no porous or inert comparator filler and no series that varies one descriptor. Surface crystals are shown, but not their effect. Resolution: matched comparisons at equal volume fraction, thickness and roughness, with replicate devices, and an interfacial measurement or model.

#### I-2: "Reduced dielectric screening" is not shown (F-03)

Measured film permittivity rises from 1.23 (PU) to 1.73 (20 wt%), and the results section credits an increased dielectric response. The paper argues on p. 4 and p. 13–14 that the dense lattice screens weakly in its frequency-dependent part, but shows no porous or other comparator, and the film values themselves are doubtful (I-5). Resolution: state what the reduction is relative to and show it, or remove it.

### 3.2 Major

#### I-3: The size of the gain over PU depends on the test (B-03, D-02)

Fig. 2b: about 485 V against 95 V (5.1 times in peak, 5.0 in peak-to-peak). Fig. S10, at up to 230 N with a 3 mm gap: composite about +400/−580 V, PU about +195/−570 V, so 1.3 times in peak-to-peak (2.1 in positive peak). At about 100 N on that rig it is about 760 against 605 V, again 1.3 times. Currents at 230 N are about +28/−20 µA and +25/−28 µA. At about 100 N the composite agrees between rigs (770 and 760 V) while PU differs about fourfold (155 and 605 V). Each comparison appears to use one device. Resolution: several devices of each, matched force and gap, peak-to-peak voltage and charge.

#### I-4: The "open-circuit" voltage is read across a 100 MΩ probe (B-02)

The load sweep (Fig. 2f) gives about 275 V at 100 MΩ and about 365 V at 2000 MΩ, yet about 480 V is reported through a 100 MΩ probe. The two cannot both be as described unless the measurement chain differs in a way not stated. The number 470 V remains a measured peak (B-01), but not an established open-circuit voltage. Resolution: an electrometer-grade measurement and the circuit used.

#### I-5: The film permittivities are not physically convincing (C-05)

PU at 1.23 is far below reported polyurethane values (8.0 at 1 MHz for one thermoplastic PU [C-003]; grades differ). With a filler volume fraction of about 0.16 (assuming PU density 1.2 g cm⁻³), the two-phase upper bound is about 1.38 (1.45 if the crystal value were 2.6), below the measured 1.73. Air gaps at rough electrodes are one possible cause (inference). The trend feeds the mechanism discussion. Resolution: sputtered electrodes on several films and a reference material.

#### I-6: Adhesion and roughness are correlations, not shown causes (F-04)

The abstract's "hence" is untested. The 10 µm punch is comparable to or smaller than the surface roughness (8–21 µm), so contact area can produce the adhesion trend. Resolution: matched-roughness films, charge per real contact area.

#### I-7: The PsHet images have two different sample descriptions (C-12)

The text presents them as composite surfaces; the Fig. 4 caption says the crystal is on a silicon substrate; Fig. S7c, with a matching crystal outline, says composite film. The nano-FTIR line scan on the composite is unaffected. Resolution: correct the text or caption, and image the composite if needed.

#### I-8: The calculated permittivity does not match its own figure (E-01)

Fig. 6a gives a low-frequency real permittivity of about 2.55 ± 0.1, not the 2.09 quoted as the static value and compared with the 2.16 pellet measurement. Resolution: tabulate the static tensor and recompare with a density-corrected value.

#### I-9: The calculated band-edge and charge arguments do not hold as written (E-03, E-04)

The plotted projected density of states at the conduction edge is mainly carbon p, then nitrogen p, with negligible Zn, which does not fit σ* states centred on ZnN4 (not all orbitals are plotted). Born charges of +2.1 sit at the nominal Zn charge, with no comparison to show they are large, and no piezoelectric response is computed. Resolution: projected weights, full tensors, a porous comparator.

#### I-10: One material does not establish a class (F-05)

"Dense MOFs" rests on ZIF-zni in PU against PDMS. What is shown is that this filler works in this system.

## 4. Minor and cosmetic points

- A-04: SAV is given as ≈1.5% citing ref 19, which reports 12% (porosity 36.9%) [C-001].
- B-05: text says 21.5 µC m⁻² and 10.3 mA; figures show about 21 nC (about 23 µC m⁻²) and about 10 µA.
- C-04: the stiffening explanation for the adhesion fall has no modulus behind it, and the representative load curves show no monotonic stiffening.
- C-02: the CPD sign convention is unstated and the PDMS 7.1 eV level is unsourced.
- C-06: pellet permittivity from one pellet of unstated density.
- C-07: caption says Sq, axis says Sa, text values differ from the plotted ones.
- C-10: the thin PU cover rests on a weak carbonyl signal.
- C-11: the bands assigned to ZIF on cycled PDMS are labelled PU elsewhere, and the 1500 cm⁻¹ ZIF band is absent.
- C-14: the PDMS-side Raman spectra are dominated by bands that match PET, probably the backing (inference) [C-004] [C-005] [C-006]; the PDMS-like bands lose much relative intensity.
- D-07: the printed humidity fit gives −8.6% at 55% RH and about 0% at 70% RH.
- E-02: the plotted bands give a slightly indirect gap (by about 0.013 eV).
- E-05: the mode ranking holds for the far-infrared modes only; peaks near 1085 and 1495 cm⁻¹ exceed the 667 cm⁻¹ one in Fig. 6a.
- F-07: ZIF-zni permittivity is called "significantly higher" than porous ZIFs and also "near the upper bound" of the ZIF range [C-002].
- F-08: the polarity-mismatch limit is asserted without a test.
- Outside the registry: refs 26 and 27, cited for ZIF electronic structure, are titled on halide perovskites [C-007] [C-008] (not read); ref 24 is malformed; p. 5 mentions mechanical properties from nanoindentation but none are reported; Fig. 5c(iv) steps are about 1.1 s apart although the pace is given as 0.5 step s⁻¹.

## 6. References

Ref 19 supports "densest" and "essentially nonporous" but not the 1.5% SAV. Ref 20 (read as its preprint) supports ZIF permittivities of 1.2–2.5 in the infrared; the 1.6–2.2 range quoted was not found there. Refs 16, 25 and 13/22–24 were not read.

## 7. Methods

Sound: phase and composite characterisation, the composite nano-FTIR line scan, long-cycle and high-load tests with a PU control, and stated computational settings. Gaps: electrical metrology and replication, film permittivity, adhesion on rough films, PsHet and Raman sample identity and substrate signal, DFT numbers against plots (permittivity, gap type, band-edge character), and no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Matched comparisons (ZIF-zni, a porous Zn imidazolate, an inert filler) at equal volume fraction, thickness and roughness, several devices each.
2. A stated reference for "reduced screening", with reliable film permittivities.
3. Electrometer-grade open-circuit voltage and charge, and PU against composite at matched force and gap on both rigs.
4. An interfacial measurement or model of ZIF/PU/PDMS.
5. Deposited data, traces and DFT inputs; corrected units, captions and fit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Output voltage of the 20 wt% device | established |
| B-03: Fivefold enhancement over PU | established in part |
| B-06: Stability to 94,000 cycles | established |
| B-07: Peak power density | established |
| D-01: Operation above 500 N | established |
| D-04: Floor tile demonstration | established |
| F-01: Dense MOF works as a high-loading filler | established |
| F-02: Claimed causes: polarization and surface domains | not established |
| F-03: Claimed cause: reduced screening | not established |
| F-04: Adhesion and roughness improve electrification | established in part |
| F-05: Dense MOFs as a class | established in part |
| F-06: Key design parameters | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity | 1 | Supported | none | High |
| A-02 | Vibrational agreement with DFT | 1 | Supported | none | Medium |
| A-03 | Crystalline filler retained | 1 | Supported | none | High |
| A-04 | Solvent-accessible volume | 1 | Contradicted | Minor | High |
| A-05 | Densest ZIF | 1 | Supported | none | High |
| B-01 | Output voltage of the 20 wt% device | 2 | Supported | none | Medium |
| B-02 | Voltage described as open-circuit | 2 | Partially Supported | Major | Medium |
| B-03 | Fivefold enhancement over PU | 2 | Partially Supported | Major | High |
| B-04 | Optimum at 20 wt% | 2 | Supported | none | Medium |
| B-05 | Charge and current values | 1 | Contradicted | Minor | High |
| B-06 | Stability to 94,000 cycles | 2 | Supported | none | Medium |
| B-07 | Peak power density | 2 | Supported | none | Medium |
| B-08 | Capacitor charging | 1 | Supported | none | High |
| B-09 | LEDs lit | 1 | Supported | none | Medium |
| C-01 | KPFM surface potential | 2 | Supported | none | Medium |
| C-02 | Electron-donating tendency | 2 | Partially Supported | Minor | Medium |
| C-03 | Adhesion work falls | 2 | Supported | none | Medium |
| C-04 | Stiffening explains adhesion | 2 | Unsupported | Minor | Medium |
| C-05 | Permittivity trend | 2 | Partially Supported | Major | Medium |
| C-06 | Pellet permittivity of ZIF-zni | 2 | Partially Supported | Minor | Medium |
| C-07 | Roughness values | 1 | Partially Supported | Minor | High |
| C-08 | Roughness alone insufficient | 1 | Supported | none | High |
| C-09 | Crystals at or near the surface | 1 | Supported | none | High |
| C-10 | Thin PU cover | 2 | Unsupported | Minor | Medium |
| C-11 | Material on PDMS | 2 | Unsupported | Minor | Medium |
| C-12 | PsHet images of the composite | 2 | Partially Supported | Major | High |
| C-13 | No chemical degradation of the composite | 1 | Supported | none | Medium |
| C-14 | No PDMS modification | 1 | Partially Supported | Minor | Medium |
| D-01 | Operation above 500 N | 1 | Supported | none | High |
| D-02 | ZIF contribution at high load | 2 | Partially Supported | Major | High |
| D-03 | Output at 610 N | 1 | Supported | none | High |
| D-04 | Floor tile demonstration | 1 | Supported | none | High |
| D-05 | Energy storage under stepping | 1 | Supported | none | High |
| D-06 | Humidity trend | 1 | Supported | none | High |
| D-07 | Quadratic humidity fit | 1 | Partially Supported | Minor | High |
| E-01 | DFT static permittivity | 2 | Contradicted | Major | High |
| E-02 | Direct gap | 1 | Contradicted | Minor | Medium |
| E-03 | Band-edge character | 2 | Contradicted | Major | Medium |
| E-04 | Born charges | 2 | Unsupported | Major | Medium |
| E-05 | Dominant oscillators | 1 | Partially Supported | Minor | Medium |
| F-01 | Dense MOF works as a high-loading filler | 2 | Supported | none | Medium |
| F-02 | Claimed causes: polarization and surface domains | 3 | Unsupported | Critical | High |
| F-03 | Claimed cause: reduced screening | 3 | Unsupported | Critical | Medium |
| F-04 | Adhesion and roughness improve electrification | 2 | Partially Supported | Major | High |
| F-05 | Dense MOFs as a class | 3 | Partially Supported | Major | High |
| F-06 | Key design parameters | 3 | Unsupported | Critical | High |
| F-07 | Permittivity compared with porous ZIFs | 2 | Partially Supported | Minor | Medium |
| F-08 | Polarity mismatch limit | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tan, Bennett, Cheetham, PNAS 107, 9938 (2010) | full_text | confirmed |
| C-002 | Ryder et al., arXiv:1802.06702 | full_text | confirmed |
| C-003 | Wang et al., Polymers 16, 1465 (2024) | full_text | confirmed |
| C-004 | Suescún-Bolívar et al., Bull. Environ. Contam. Toxicol. 117 (2026) | full_text | confirmed |
| C-005 | Umurhan et al., Environ. Sci. Pollut. Res. 32 (2025) | full_text | confirmed |
| C-006 | Cruz-Félix et al., Heliyon 5, e03064 (2019) | full_text | confirmed |
| C-007 | Mandal et al., J. Am. Chem. Soc. 145, 24990 (2023) | metadata | unverified |
| C-008 | Mondal and Mahadevan, J. Phys. Chem. C 125, 11462 (2021) | metadata | unverified |

## Appendix C: Limits of this review

- Movies S1–S7 were not available; no raw data or DFT files exist in the material.
- The published version of ref 20 and refs 13, 16, 22–25 were not read; C-007 and C-008 were checked as records only; ref 11's record lookup failed.
- Values read from plots carry reading errors of roughly 3–5%.
- The instrument-impedance and DFT reporting benchmarks are the review's own unverified judgement.
- Whether the paper's device results reproduce cannot be judged from one preprint.
