# Review of "Controlled Growth and Disorder Mitigation of GaAs1-xSbx/InAs Core-Shell Quantum Wires"

| | |
|---|---|
| Paper | arXiv:2611.16203, version v1 (journal DOI listed on arXiv: doi:10.1021/acs.jpclett.6c02953) |
| Notices on the paper | none found (arXiv abstract page and Crossref record checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows InAs shells on GaAs1-xSbx nanowire cores with x = 0.15, 0.30 and 0.35 and reports that higher Sb content goes with a lower counted stacking-fault density (about 10 → 5 µm⁻¹), a higher mean field-effect mobility (3850 → 4800 cm²/Vs, two devices each), a threshold voltage closer to zero, and Aharonov-Bohm-like oscillations in axial field. The measured trends between x = 0.15 and x = 0.35 hold as descriptions of these samples. What does not follow from the paper's own data is the headline interpretation: no GaAs-core (x = 0) control was grown, so every comparison with "the GaAs-InAs system" rests on an unpublished thesis that could not be found, and the attribution of the trends to lattice mismatch is not separated from other things that change with x (core diameter, core defect content, band alignment, growth run). The single most important reason is that composition is confounded with these variables and there is no x = 0 reference (D-05, D-02).

**In plain language.** The authors made tiny semiconductor wires with a core and a shell, and changed the core's recipe so its atomic spacing better matches the shell's. Wires with the better-matched core had about half as many stacking errors in their crystal and conducted electrons about 25% more easily, based on two test devices of each kind. That fits the idea that mismatch causes disorder, but other things also changed between the samples, and the comparison with the usual unmatched wires was not measured here. The magnetic-field oscillations are consistent with electrons circling the shell, but the analysis does not yet rule out ordinary random fluctuations.

## 2. What the paper establishes

- **Growth and structure.** Continuous, smooth, zinc-blende InAs shells on GaAs1-xSbx cores across x = 0.15–0.35, shown by SEM, low-magnification TEM, HRTEM/FFT and cross-sections at each composition (A-02, A-03, A-05, A-10). FFTs show core and shell spots moving together as x rises, as the smaller mismatch predicts (A-09).
- **Defect trend.** Over more than 30 wires per composition, counted along their full length, the mean stacking-fault density falls monotonically with x (A-07). Counting whole wires rather than single fields is a sound design.
- **Transport values.** Linear I-V (B-01); every x = 0.35 device has a higher mobility than every x = 0.15 device in both sweep directions (B-04); the quoted means and the 25% ratio are reproduced from Table S1 (B-03); x = 0.15 devices pinch off and have thresholds ~30–38 V more negative than x = 0.35 (B-08, B-09). Both sweep directions are shown and device parameters are tabulated (Fig. S9, Table S1).
- **Arithmetic.** Vegard's-law lattice constants and mismatches (B-05, D-01), the AB area and radius (C-02) and the tentative h/2e estimate (C-05) recompute correctly.
- **Magnetoconductance observations.** Quasi-periodic oscillations with a dominant FFT component at 2.5 T⁻¹, raw traces shown, persisting over 12 gate voltages (C-01, C-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**No x = 0 control; comparisons with GaAs/InAs rest on an inaccessible thesis (B-06, B-07, D-02, D-03, B-11).** The abstract frames the result as an improvement "compared with the well-studied GaAs-InAs system", and the summary says shells have "fewer crystalline defects and misfit dislocations than shells grown on GaAs cores". No GaAs-core wire is grown, imaged or measured, misfit dislocations are not analysed for any composition, and the mobility (<500 cm²/Vs) and pinch-off benchmarks come only from Ref. 21, a 2012 master's thesis that could not be found [C-001]. Resolved by growing and measuring x = 0 wires with the same protocol (Topic 1).

**Attribution to lattice mismatch not isolated (A-04, A-08, B-10, D-04, D-05).** One growth run per composition; core diameter jumps from ~83 to ~114 nm between x = 0.30 and 0.35 (Figs. S1–S3); core defects are not counted, although the paper states that core quality sets shell quality and side-view HRTEM cannot separate faults crossing the core from shell faults (A-04); the band alignment between core and shell changes with x, an electrostatic route to the threshold shift [C-007] (B-10); Sb in the shell is not measured (A-12). The causal chain from mismatch to defects to mobility is not tested at any link (D-04). The strongest reading of D-05: higher Sb content correlates with fewer stacking faults, higher mobility and less negative threshold in this sample set. Resolved by bare-core defect counts, replicate growths and the x = 0 control (Topics 1, 2).

**Defect density without spread or counting rules (A-06).** The halving rests on means with no reported uncertainty, on the stated grounds that counting needs none (SI p. 6), which is not correct; Poisson error alone is ±25% on a single wire with 16 faults. Resolved by the per-wire distribution and counting protocol (Topic 2).

**Two devices per composition, one sweep direction in the abstract (B-03, B-04, D-04).** The 25% mobility difference holds for the four devices but is a two-versus-two comparison (Welch p ≈ 0.03 up-sweep, ≈ 0.16 down-sweep, computed here). The abstract gives only up-sweep values; down-sweep means are 4195 and 3430 cm²/Vs. An x = 0.30 device was cross-sectioned after transport (Fig. S8) but no x = 0.30 transport is reported (A-14). Resolved by reporting all measured devices at all compositions (Topic 5).

**AB interpretation not separated from processing and fluctuations (C-03).** The dominant period equals the smoothing window in both devices (0.4 T and 0.5 T); a moving-average background subtraction would shape the spectrum near 1/W; no other window is shown. Oscillations of larger amplitude at a similar frequency appear in perpendicular field (Fig. S10). Averaging FFT amplitudes over gate voltage does not cancel aperiodic fluctuations, and no temperature or phase analysis is given; Ref. 15 [C-006] shows the fuller analysis usual for this geometry. AB oscillations are also well established in 7%-mismatch GaAs/InAs wires [C-004, C-006], so their presence does not indicate reduced disorder. Resolved by recomputing spectra with several backgrounds and adding temperature dependence (Topic 6).

**Significance claim stronger than the result (D-06).** "Low-disorder" is not benchmarked; the mobilities (3200–4900 cm²/Vs) are several times below the best InAs-based nanowire values listed in Ref. 25 [C-005].

## 4. Minor and cosmetic points

- Sb contents are stated without spectra, method or uncertainty (A-01).
- The Fig. 3h line scan's distance axis (Ga plateau ≈ 130 nm) does not match the 82 nm core in the text and the Fig. 3e scale bar (A-11).
- Sb segregation and intermixing are argued, not measured; no Sb map is shown (A-12).
- SI dimension statistics: core diameter does not increase "slightly" (≈ 81, 83, 114 nm) and shell thickness is not monotonic (≈ 17.5, 24.6, 19.0 nm); the Fig. 3 wire and device A lie outside the x = 0.35 ranges in Fig. S3 (A-13).
- Post-transport cross-sections are shown only for x = 0.15 and x = 0.30 and are qualitative (A-14).
- Mobility method: fit range, Rs values and sweep rate not stated; 20% capacitance correction transferred from solid InSb wires [C-005] (B-02).
- Error bars: "standard deviations" in the text, "mobility differences between the two devices" in the caption; Fig. 4e axis starts at 3000 cm²/Vs (B-03).
- Mismatch percentages use the mean lattice constant as denominator while the introduction's "7%" uses a(GaAs); a(InAs) = 6.058 Å is written as 6.05 Å (B-05).
- "For each Sb composition … we measured two devices, denoted as A and B" (p. 12), while A and B have different compositions and the second devices are C and D.
- Perpendicular-field loop geometry is asserted from one trace (C-06); device C's field is "nearly parallel" with no angle (C-07).
- The sentence on h/2e supercurrent oscillations (p. 3) has no citation at that point; Ref. 15 has a journal version [C-008] not cited.
- Ref. 19, cited as background, carries an expression of concern and a correction [C-009]; no claim leans on it.

## 6. References

- Ref. 21 [C-001]: not found; sole support for B-06 and B-07, which receive Cannot Evaluate.
- Ref. 23 [C-002]: abstract only; supports in part (zinc-blende GaAs1-xSbx wires can be grown), not the claim that the present cores contribute no defects.
- Ref. 24 [C-003]: record only; not needed for A-03, which rests on the paper's cross-sections.
- Ref. 16 [C-004]: abstract only; supports h/e oscillations in GaAs/InAs core/shell wires; the surface-accumulation statement was not found in the abstract.
- Ref. 25 [C-005]: full text; supports the fit method; its 20% correction was derived for solid InSb wires.
- Ref. 15 [C-006]: full text; supports its citation and shows that AB and AAS oscillations are routinely seen in high-mismatch GaAs/InAs wires, with a fuller analysis than here.
- All 25 references with identifiers have matching bibliographic records.

## 7. Methods

- Sample design (Topic 1): one growth per composition; no x = 0 control; composition confounded with core size, band alignment and growth run. Fixed shell recipe is sound.
- Defect counting (Topic 2): whole-wire counts over >30 wires is a strong design; spread, rules and core/shell separation missing.
- Composition (Topic 3): no Sb maps or EDS quantification.
- Mobility extraction (Topic 4): standard, both sweep directions shown; fit range, Rs, capacitance justification missing.
- Statistics (Topic 5): n = 2 per composition; device yield not stated.
- Magnetoconductance processing (Topic 6): raw data shown; window robustness, temperature dependence and phase analysis missing.
- Dimensions (Topic 7): inconsistent between SI statistics, Fig. 3 and device A.
- Data availability (Topic 8): no statement.

## 8. What would settle the open questions

1. Grow, image and measure x = 0 GaAs/InAs wires with the identical protocol (B-06, B-07, D-02, D-03, D-05).
2. Count stacking faults in bare cores of each composition from the same growths, and report per-wire distributions with counting rules (A-04, A-06, A-08).
3. Report all measured devices, at all three compositions and from more than one growth run, each with its own cross-sectional core and shell dimensions (B-04, D-04, A-14, A-13).
4. Recompute the magnetoconductance spectra with several background windows and a polynomial background, and add temperature dependence (C-03, C-07).
5. Model the equilibrium electron density and threshold voltage versus x with the measured shell thickness (B-10, B-11).
6. Map Sb across the core-shell interface (A-12).

There are no Critical findings; items 1 and 2 would most directly resolve the Major ones on the headline.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: Sb substantially reduces core-shell mismatch | established |
| D-02: crystal quality and device performance improved significantly vs GaAs-InAs | established in part |
| A-06: stacking-fault density halves from x = 0.15 to 0.35 | established in part |
| A-07: higher Sb content improves shell crystal quality | established |
| B-03: mobility increases from 3850 to 4800 cm²/Vs | established |
| B-11: Sb makes wires easier to pinch off, enhancing tunability | established in part |
| C-03: AB-like oscillations suggest a phase-coherent tubular shell | established in part |
| D-05: lattice mismatch identified as a critical disorder source | established in part |
| D-06: a practical route toward low-disorder core-shell quantum devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sb contents 0.15/0.30/0.35 by EDS | 1 | Partially Supported | Minor | Medium |
| A-02 | SEM morphology | 1 | Supported | none | High |
| A-03 | Continuous shells | 1 | Supported | none | High |
| A-04 | Core quality precludes core-derived defects | 2 | Unsupported | Major | Medium |
| A-05 | Zinc-blende shells | 1 | Supported | none | High |
| A-06 | SF density halves | 2 | Partially Supported | Major | Medium |
| A-07 | Crystal quality improves with x | 2 | Supported | none | Medium |
| A-08 | SFs at low x due to mismatch | 2 | Unsupported | Major | Medium |
| A-09 | FFT spot splitting | 1 | Supported | none | Medium |
| A-10 | Cross-section geometry and quality | 1 | Supported | none | High |
| A-11 | Sharp interface from EDS | 1 | Partially Supported | Minor | Medium |
| A-12 | No Sb segregation or intermixing | 2 | Unsupported | Minor | Medium |
| A-13 | Dimension statistics | 1 | Partially Supported | Minor | High |
| A-14 | Post-transport cross-sections confirm trend | 2 | Partially Supported | Minor | Medium |
| B-01 | Linear I-V | 1 | Supported | none | High |
| B-02 | Mobility extraction method | 1 | Partially Supported | Minor | Medium |
| B-03 | Mobility 3850 → 4800 cm²/Vs | 2 | Supported | none | High |
| B-04 | Higher mobility at x = 0.35, both sweeps | 2 | Supported | none | High |
| B-05 | Lattice constants and mismatches | 1 | Supported | none | High |
| B-06 | GaAs/InAs mobility below 500 cm²/Vs | 2 | Cannot Evaluate | Major | Low |
| B-07 | GaAs/InAs hard to pinch off | 2 | Cannot Evaluate | Major | Low |
| B-08 | x = 0.15 wires pinch off | 1 | Supported | none | High |
| B-09 | More negative Vth at x = 0.15 | 1 | Supported | none | High |
| B-10 | Vth shift caused by mismatch | 2 | Unsupported | Major | Medium |
| B-11 | Sb makes pinch-off easier, tunability | 2 | Partially Supported | Major | Medium |
| C-01 | Oscillations, FFT peak 2.5 T⁻¹ | 2 | Supported | none | High |
| C-02 | AB area and radius | 1 | Supported | none | High |
| C-03 | AB-like, phase-coherent tubular shell | 2 | Partially Supported | Major | Medium |
| C-04 | Peak persists across gate voltage | 1 | Supported | none | Medium |
| C-05 | Tentative h/2e peak | 1 | Supported | none | Medium |
| C-06 | Perpendicular-field loop planes | 2 | Partially Supported | Minor | Medium |
| C-07 | Oscillations in device C | 2 | Partially Supported | Minor | Medium |
| D-01 | Sb reduces mismatch | 1 | Supported | none | High |
| D-02 | Improvement vs GaAs-InAs | 2 | Partially Supported | Major | Medium |
| D-03 | Fewer defects and misfit dislocations than on GaAs | 2 | Unsupported | Major | High |
| D-04 | Mobility gain attributed to mismatch | 2 | Partially Supported | Major | Medium |
| D-05 | Mismatch a critical disorder source | 2 | Partially Supported | Major | Medium |
| D-06 | Practical route to low-disorder devices | 2 | Partially Supported | Major | Medium |

Counts: 17 Supported, 14 Partially Supported, 5 Unsupported, 0 Contradicted, 2 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. 21: Gül, master's thesis, Jülich (2012) | none | unverified |
| C-002 | Ref. 23: Li et al., Nano Lett. 17, 622 (2017) | abstract | confirmed |
| C-003 | Ref. 24: Li et al., J. Alloys Compd. 724, 659 (2017) | metadata | unverified |
| C-004 | Ref. 16: Gül et al., Phys. Rev. B 89, 045417 (2014) | abstract | confirmed |
| C-005 | Ref. 25: Gül et al., Nanotechnology 26, 215202 (2015) | full_text | confirmed |
| C-006 | Ref. 15: Basarić et al., arXiv:2606.10788 | full_text | confirmed |
| C-007 | Ganjipour et al., Appl. Phys. Lett. 101, 103501 (2012) | abstract | confirmed |
| C-008 | Basarić et al., Phys. Rev. Materials, journal version of Ref. 15 | metadata | unverified |
| C-009 | Ref. 19: Vaitiekėnas et al., Science 367, eaav3392 (2020), notices | metadata | unverified |

## Appendix C: Limits of this review

- Ref. 21 could not be found; Ref. 24 was reached only as a record; Refs. 16 and 23 only as abstracts (publisher pages blocked).
- The Supporting Information was in the arXiv PDF and was read; no raw data, per-wire defect counts or fit details are available, so the processing checks in Group C are by reasoning from the stated window, not by reanalysis.
- Dimensions read from figures (Fig. 3e scale bar, Fig. 3h axis) were measured from 250-dpi renderings and carry a few-percent uncertainty.
- The run was done by one agent without sub-agents, so Phase 7 verification was not done by a fresh reviewer (see `07_verification.md`).
