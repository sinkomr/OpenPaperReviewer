# Review of "Large Transverse Thermoelectric Effect in Weyl Semimetal TaIrTe4 Engineered for Photodetection"

| | |
|---|---|
| Paper | arXiv:2602.14959v2 |
| Notices on the paper | none found on arXiv or in the Crossref record of doi:10.1002/adfm.75986 |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports scanning photocurrent maps of two TaIrTe4 devices at 635 nm and 7.8-12.5 µm and models them as photothermoelectric currents from an anisotropic Seebeck tensor. The observations hold: off-axis edges carry current that on-axis edges do not, the pattern persists into the long-wave infrared, and a flake region over an evaporated-oxide step shows much larger edge current. The thermal interpretation is the most plausible account, but it is stated more strongly than shown. The single most important problem is that no discriminating quantity is measured or compared in absolute terms: one of the offered tests (the roll-off time) is hundreds of times slower than the paper's own thermal parameters allow, and the infrared ratio test agrees only roughly.

**In plain language.** Shining a laser on a crystal flake makes a current even far from the wires. The paper says this comes from heating, and that is likely. But some of the proof offered does not work as described, the material's usefulness figure comes from other people's measurements, and the proposed detector uses were not tried.

## 2. What the paper establishes

- Edge photocurrent at the off-axis edge of device A, independent of 635 nm polarization at equal reflectance (C-02), with the crystal axes assigned by polarized Raman (C-01).
- An anisotropic thermoelectric current is the best account at 635 nm (C-06), in line with earlier visible-light work, and it operates in the LWIR (D-07, D-08).
- Substrate engineering changes the local response strongly: current concentrates over the oxide step at uniform reflection (A-03, E-04).
- Computed optical absorption anisotropy (D-02, D-05) and a sensitivity grid showing the simulated pattern does not depend on exact Seebeck values (F-01).
- Sound practice shown: reflection maps recorded with photocurrent, two polarizations, five IR wavelengths, and a disclosed parameter table.
- Supported background and inputs: B-02, B-05, B-07, B-09, D-01.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The evidence for a thermal origin is narrower than stated (A-01, D-06)

Edge selectivity, polarization independence at 635 nm and the model make an anisotropic photothermoelectric current the best account of the patterns. No Seebeck voltage, temperature or absolute current was measured, and no power dependence. In the LWIR the five measured |Ja|/|Jb| ratios differ from |∇Ta|/|∇Tb| by −4 % to +50 % with no uncertainties (Fig. 3J), which does not support 'fully explained' or exclude a smaller nonlinear part. **Resolves it:** power sweeps, repeated ratios with error bars, and an absolute current prediction.

![Measured and predicted polarization ratios](figures/fig3j.png)

*Compare the measured points with the dashed prediction; the point at 9.17 µm lies above 1. From Fig. 3J of Blevins et al., arXiv:2602.14959v2; cropped.*

#### I-2: The size of the transverse figure of merit depends on which literature inputs are combined (B-08)

1.6e-3 follows from S of [8], σ of [27] and κ of [33] (reviewer calculation). Ref. [8] has no κ, and its own 300 K resistivities give about 5e-4 [C-001]. 'Large' holds only relative to other zero-field conductors at the 1e-3 level [C-002], and nothing thermoelectric is measured in this paper. **Resolves it:** S, ρ and κ on one crystal batch.

#### I-3: Orientation engineering and detector applications are proposals, not demonstrations (A-02, A-04)

The substrate step was engineered; edge-electrode orientation was not varied in experiment (flakes were exfoliated and then selected; the 45° geometry is simulated). No responsivity, noise or application is reported. **Resolves it:** patterned devices at several angles; detector metrics.

#### I-4: The mechanism of the step enhancement rests on an assumed conductance contrast (E-02, E-05)

The hundredfold lower boundary conductance on evaporated oxide is an assumption. Ref. [41] concerns Al on Si and Ref. [49] high-conductance metal/SiO2 interfaces (abstracts) [C-013, C-014]. Raman damage on the step side indicates hotter conditions, and strain at the step edges, doping and contact position are not excluded by a control. The enhancement itself is observed. **Resolves it:** measured conductance and a flat evaporated-oxide control.

#### I-5: The thin-flake reconciliation is a model result (D-10)

The absorption reversal is reproduced by the reviewer's estimate, but no thin flake was measured, Ref. [2] is a TaAs study, and Ref. [50] assigns the giant low-power E∥a excess at 4 µm to a shift current, while naming PTE among the mechanisms at higher power [C-006]; absorption anisotropy in the LWIR does not reconcile the former. **Resolves it:** a 30-60 nm flake on the same set-up.

## 4. Minor and cosmetic points

- B-01: Ref. [2] is a TaAs study; the third-order attribution is in [50].
- B-03: "no out-of-plane component" holds for a plane wave on a uniform sample, not a 0.4 NA focus at an edge.
- B-04: one (00l) series does not confirm the space group; "(ℓ00)" in text.
- B-06: Eq. (4) as printed peaks near 65°, not 45°; the rotated (σS) product is needed. The 45° conclusion itself is right for the stated inputs (B-07).
- C-03, E-08: simulation-data agreement is qualitative.
- C-04: the chopping roll-off is not a thermal time constant. Table S2 gives ρ Cp t / G = 28 ns for device A (about 70 ns with the oxide in series; recalled SiO2 conductivity), against fitted values of 26-32 µs that are equal at contact and edge and in both bands, as a common instrumental bandwidth would give. Remove it as evidence for PTE, or repeat the sweep with a fast reference detector. The 635 nm conclusion (C-06) does not depend on it.
- C-05: fitted times are uncorrected system values.
- D-03: Fig. 3C shows E∥a light reaching the SiO2.
- D-04: "At each wavelength Ib > Ia" (SI S4) conflicts with 1.05 at 9.17 µm.
- D-09: the FDTD curve matches only the sense of the contact anisotropy.
- E-03: Raman burning is qualitative.
- E-06: Ref. [42] gives a spread of literature values, not a controlled reduction.
- E-07: peak shifts at the step edges are not negligible by the SI's own calibration.
- F-02: Fig. S8C is not "largely insensitive" to Sb.
- F-03: "exceptional" is not shown.
- E-01 (cosmetic): step height 320 nm against 360 nm elsewhere.
- Not registered as claims: Fig. 3I is labelled nA while the maps are pA; "far-infrared" is used for 7.8-12.5 µm; "E∥a and E∥a" in the Fig. 3 caption.

## 6. References

Support their use: [6], [14], [26], [27], [32], [33]. Support in part: [8] (no thermal conductivity), [12] (abstract), [35] (WSe2, an estimate), [42], [50]. Do not support: [2] (TaAs), [41], [49] (the latter two judged from abstracts). Could not be judged from the abstract: [13], [40].

## 7. Methods

SPCM design is reasonable but lacks power dependence and instrument-response calibration. The Shockley-Ramo modelling follows prior work and includes a sensitivity study, but gives arbitrary units and takes material inputs from other samples or materials. Optical modelling is sound on a reviewer check, with IR permittivity from another work. Controls are within-device only. No data or code statement.

## 8. What would settle the open questions

The first three are the smallest set that would settle the Major points on mechanism.

1. Power dependence of edge and contact currents at 635 nm and in the LWIR.
2. Repeated IR polarization ratios with uncertainties, and an absolute current simulation.
3. Boundary conductance on and off the step; a flat evaporated-oxide control.
4. S, ρ and κ from one crystal batch.
5. A 30-60 nm flake and devices at several edge-electrode angles.
6. Frequency response measured against a fast reference detector, beyond 10 kHz.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: anomalous photocurrents are transverse thermoelectric | established in part |
| A-02: orientation and thermal environment engineered | established in part |
| A-03: substrate engineering enhances photocurrent locally | established |
| A-04: enables broadband detection schemes | established in part |
| B-08: zT about 1.5e-3 | established in part |
| D-06: LWIR response fully explained by PTE | established in part |
| D-07: PTE extends to the LWIR | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Photocurrents are transverse PTE | 2 | Partially Supported | Major | Medium |
| A-02 | Engineering of orientation and thermal environment | 2 | Partially Supported | Major | High |
| A-03 | Substrate engineering enhances photocurrent locally | 2 | Supported | none | Medium |
| A-04 | Broadband detection applications | 2 | Partially Supported | Major | Medium |
| B-01 | Original attribution of anomalous currents | 1 | Partially Supported | Minor | High |
| B-02 | Second-order tensor elements | 1 | Supported | none | High |
| B-03 | Normal incidence gives no BPVE | 1 | Partially Supported | Minor | Medium |
| B-04 | XRD confirms space group | 1 | Partially Supported | Minor | High |
| B-05 | Seebeck and conductivity inputs | 1 | Supported | none | High |
| B-06 | Eq. (4) ratio to maximize | 1 | Contradicted | Minor | High |
| B-07 | Electrode current minimized at 45 degrees | 1 | Supported | none | High |
| B-08 | Transverse figure of merit | 2 | Partially Supported | Major | High |
| B-09 | Comparable to LaPt2B | 2 | Supported | none | High |
| C-01 | Raman axis assignment | 1 | Supported | none | High |
| C-02 | Edge photocurrent independent of polarization | 1 | Supported | none | Medium |
| C-03 | Simulation agrees with maps | 2 | Partially Supported | Minor | High |
| C-04 | Roll-off indicates thermal diffusion limit | 1 | Contradicted | Minor | High |
| C-05 | Fitted response times | 1 | Partially Supported | Minor | Medium |
| C-06 | Dominant mechanism at 635 nm | 2 | Supported | none | Medium |
| D-01 | Weyl nodes above Fermi level | 1 | Supported | none | High |
| D-02 | Absorption larger for E parallel to b | 1 | Supported | none | Medium |
| D-03 | a-polarized light does not reach SiO2 | 1 | Contradicted | Minor | High |
| D-04 | Edge current larger for E parallel to b at each wavelength | 1 | Contradicted | Minor | High |
| D-05 | Calculated gradient larger for E parallel to b | 1 | Supported | none | Medium |
| D-06 | LWIR response fully explained by PTE | 2 | Partially Supported | Major | Medium |
| D-07 | PTE extends to the LWIR | 2 | Supported | none | Medium |
| D-08 | Contacts have opposite polarization dependence | 1 | Supported | none | Medium |
| D-09 | FDTD agrees with contact trend | 2 | Partially Supported | Minor | Medium |
| D-10 | Thickness crossover reconciles literature | 2 | Partially Supported | Major | Medium |
| E-01 | Step height | 1 | Contradicted | Cosmetic | High |
| E-02 | Expected conductance contrast from oxide porosity | 2 | Unsupported | Major | Medium |
| E-03 | Raman confirms thermal confinement | 1 | Partially Supported | Minor | Medium |
| E-04 | Visible absorption unaffected by step | 1 | Supported | none | High |
| E-05 | Enhancement caused by reduced heat dissipation | 2 | Partially Supported | Major | Medium |
| E-06 | Two-order reduction consistent with literature | 1 | Partially Supported | Minor | High |
| E-07 | Minimal strain on the step | 1 | Partially Supported | Minor | High |
| E-08 | LWIR simulation replicates device B | 1 | Partially Supported | Minor | High |
| F-01 | Pattern robust to parameter changes | 1 | Supported | none | High |
| F-02 | Ratio insensitive to Sb | 1 | Contradicted | Minor | High |
| F-03 | Exceptional figure of merit | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mutch et al., p x n-Type Transverse Thermoelectrics in a Type-II Weyl Semimetal TaIrTe4 (2022) | full_text | confirmed |
| C-002 | Manako et al., Nature Communications 15, 3907 (2024) | full_text | confirmed |
| C-003 | Zhang et al., Science Advances 9, eadg9819 (2023) | full_text | confirmed |
| C-004 | Zhu et al., Anisotropic Hot Carrier Relaxation and Coherent Phonon Dynamics in Type-II Weyl Semimetal TaIrTe4 (2025) | full_text | confirmed |
| C-005 | Q. Ma et al., Nature Physics 13, 842 (2017) | full_text | confirmed |
| C-006 | J. Ma et al., Nature Materials 18, 476 (2019) | full_text | confirmed |
| C-007 | Lai et al., ACS Nano 12, 4055 (2018) | abstract | confirmed |
| C-008 | Y.-X. Wang et al., Nature Physics 19, 507 (2023) | full_text | confirmed |
| C-009 | Shao et al., PNAS 118, e2116366118 (2021) | abstract | confirmed |
| C-010 | Xing et al., National Science Review 7, 579 (2020) | full_text | confirmed |
| C-011 | Liu et al., Advanced Materials 30, 1706402 (2018) | full_text | confirmed |
| C-012 | Frausto-Avila et al., Applied Physics Letters 120, 262202 (2022) | full_text | confirmed |
| C-013 | Hopkins et al., Physical Review B 82, 085307 (2010) | abstract | confirmed |
| C-014 | Kimling et al., Physical Review B 95, 184305 (2017) | abstract | confirmed |
| C-015 | Hunter et al., ACS Applied Materials & Interfaces 12, 51069 (2020) | abstract | confirmed |
| C-016 | Deng et al., Nano Letters (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- [7], [9]-[11], [15]-[25] and other background references were checked as records only; [51] was not record-checked.
- Abstracts only: [12], [13], [35], [40], [41], [49]; findings E-02 and reference verdicts on [41], [49] rest on abstracts.
- [2], [6], [14], [32], [42], [50] were read as preprints.
- The published journal version was not opened; it may differ from arXiv v2.
- No raw data or code; values were read from figures. The reviewer's transfer-matrix estimate used permittivities read from Fig. S3B and recalled SiO2 indices.
- Verification (Phase 7, fresh context) found every cited source valid after one correction (C-006). "All" includes sources read only as abstracts (C-007, C-009, C-013 to C-016).
- The SiO2 thermal conductivity and infrared indices used in two estimates are recalled values, not checked sources.
- No person has checked this review.
