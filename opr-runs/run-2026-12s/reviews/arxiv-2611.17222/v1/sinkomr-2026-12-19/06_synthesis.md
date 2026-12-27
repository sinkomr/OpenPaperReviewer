# Review of "Circular phonons generate negligible magnetization in insulators"

| | |
|---|---|
| Paper | arXiv:2611.17222, v1 (12 Nov 2026) |
| Notices on the paper | none found (arXiv listing read 2026-12-19; no correction, withdrawal or retraction notice, no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0 to 6); Phase 7: Claude Sonnet 5.5 (claude-sonnet-5-5), effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives the E1 phonon of 6H-SiC with 25.8 THz circularly polarized pulses, observes a helicity-odd polarization rotation of about 3 microradians inside the crystal, which an equivalent-field reading would turn into 0.3 T (or 4 microtesla under another assumption), and then measures the stray field outside the crystal with a GaP Faraday detector, finding none within about 0.8 microtesla. A finite-element calibration converts this into an upper bound on the pump-induced magnetization of 1 mT. What holds: the detector sensitivity is calibrated in situ and the noise is as the shot-noise estimate says; no stray field is resolved; a magnetization of the size the equivalent-field reading gives (0.3 T) is excluded by a factor of about 300, whatever the calibration details; so a large rotation does not imply a large magnetization in this crystal. What does not: the quoted bound of 1 mT matches a uniform-disk calibration, while the paper's own description of the model is a Gaussian profile that gives about 1.7 mT, and the gap between detector and sample, on which the bound depends, is assumed for a wedged detector without being measured, so the bound is 1 to 4 mT; the title generalizes from one material and one mode to "insulators"; and the claim that the bound validates the original theoretical estimates holds only as consistency, since the theory value for SiC (about 0.4 mT at the assumed drive of Ref. 11) is of the order of the bound, which can exclude a large enhancement but cannot test the small value. The most important reason is the third one: the measurement can exclude the large values, but it cannot test the small ones that the theory predicts.

**In plain language.** Earlier experiments saw a large twisting of light passing through crystals shaken by circularly polarized light, and some read it as a strong magnetization of the crystal. The authors place a second crystal next to the shaken one that senses the magnetic field a magnetization would produce outside it, and find none, so in silicon carbide the magnetization is far smaller than the twist alone suggests. The null result is convincing for the large values; the number put on it (1 mT) is likely too tight by a factor of 2 to 4, and one material cannot speak for all insulators.

## 2. What the paper establishes

- A helicity-odd rotation of a few microradians in 6H-SiC at about 24 THz drive, well resolved (B-01), and its conversion to 0.3 T or 4 microtesla is arithmetic that is reproduced (B-03, B-04); the paper's reasons for doubting the rotation as a measure of magnetization are shown (C-01, C-02, C-03).
- The detector calibration and noise (A-03, A-04): an in-situ Helmholtz calibration of 10.5 nrad per microtesla (the right axis of Fig. 4b implies 14.4, which is unexplained), and error bars of about 3 to 5 nrad that follow the shot-noise estimate and the scatter.
- No stray field is resolved in the GaP at the sensitivity of about 0.3 to 0.5 microtesla per point (D-01), with a pump isolation that is supported by a reported linear-pump control (A-02).
- A transient magnetization of 300 mT is excluded by a factor of about 300, robust to the profile, gap and depth (E-03), and the bound is more than two orders below the equivalent-field reading provided it is below 3 mT (E-05). Hence the central statement that a large rotation does not imply a comparably large magnetization stands for this crystal (F-02, F-03).
- Methods done well: the odd and even structure of the signal is controlled by design (probe-angle average and helicity half-difference), the pump polarization is measured at the sample, the detector (GaP (100)) has no Pockels contribution for in-plane fields, drifts are compensated, the depth of the magnetized layer is varied (E-04), and the field is computed with Maxwell's equations and the dielectric functions, which my independent quasi-static calculation reproduces within 20 %.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The bound of 1 mT rests on a calibration whose profile and geometry are not those of the experiment (D-02, E-01, E-02)

The bound comes from the band of +/-0.8 microtesla (Fig. 4b) through the calibration of Fig. 5b, where 1 mT gives about 0.75 microtesla (Fig. 5b, S8.3). Fig. S8.2 gives 0.8 microtesla for 2 mT, a factor of 1.9 lower. My independent calculation (a Gaussian-profile magnetization of 1/e2 radius 40 um and depth 0.5 um, a detector of 60 um starting 40 um above the layer, quasi-static) gives 0.47 microtesla per millitesla for the Gaussian profile that S8 says was used and 0.87 for the uniform disk that the main text describes; Fig. 5b matches the latter and S8.2 the former; the paper does not say which is the detector response (a wider Gaussian reading of S8 gives 0.92, and S8.2 includes retardation, which lowers a peak by itself), and the bound of 1 mT holds only if Fig. 5b is. With the Gaussian profile the same band bounds the peak magnetization at 1.7 mT. In addition, S6.1 describes a GaP wedge of 1.5 degrees lifted by about 70 um, in which the gap at the probe position is neither stated nor measured; in the same calculation 2 mT gives 0.93, 0.66, 0.48, 0.27 microtesla at gaps of 5, 15, 25, 45 um, so a gap of 25 um doubles the bound again. The in-situ calibration also implies about 44 um of GaP per pass, not 60 um. The factor-of-two sensitivity to the layer depth is stated (S8.3) and verified (E-04). The confidence level of the band, which is about 2 to 3 sigma of a single point (error bars read at 0.25 to 0.4 microtesla), is not given, and the sensitivity behind the microtesla scale of Fig. 4b is 10.5 or 14.4 nrad per microtesla (A-03), a further factor of up to 1.4. What the data establish is a bound of about 2 mT (range 1 to 4 mT, model uncertainty of my calculation about 20 %) on the peak magnetization. The qualitative result, 0.3 T excluded, is unaffected (E-03). Resolution: rerun the simulation with the Gaussian profile and the measured gap and thickness, state the bound at a confidence level, and show a known-field detection in this stack.

#### I-2: The title and the conclusion generalize from 6H-SiC to "insulators" (F-01)

Data exist for one crystal, one mode (E1, 25.8 THz), one pump and one detector stack. The cited theory (Ref. 11, C-001) lists mode effective charges and induced moments that differ strongly between materials (for example M = 7.2 mu_N per unit cell for the 1.7 THz soft mode of SrTiO3 against 2.9 for SiC), and the experiment the paper contests (Ref. 4, C-002) concerns a soft mode of a quantum paraelectric with a proposed angular-momentum transfer mechanism that a hard mode in SiC does not test. The measurement supports the narrower statement "in 6H-SiC, at this mode and drive, the magnetization is well below 0.3 T". Resolution: the same measurement on a soft-mode quantum paraelectric (for example Ref. 4's or Ref. 6's), or a title and conclusion limited to SiC.

#### I-3: "Validating the original theoretical estimates" holds only as consistency (F-04)

The paper converts the theoretical expectation to no value in tesla (p. 2 gives "~10-4 microB"). Ref. 11 gives phonon magnetons of about 1e-4 microB but induced moments of about 1e-3 microB per unit cell under strong excitation; for wurtzite SiC at its assumed drive (about 21 MV/cm, 100 fs) M = 2.9 mu_N per unit cell, i.e. about 0.44 mT (calculation in 04_references/ref_11.md), at the level of the paper's bound. At this experiment's drive (about 4 to 8 MV/cm, 500 fs, reflectivity near 1) the value is uncertain by more than a decade, between about 0.01 and 1 mT. In every case the measured bound is at or above the prediction and cannot confirm it, nor distinguish it from the 4 microtesla estimate, which is 250 times lower than the bound. The data are consistent with the theory and exclude an enhancement of 1000 or more over it (so a "four orders larger" result like that of Ref. 4 is excluded for SiC); they do not validate its value. Resolution: a bound below the theoretical value, or a statement of consistency.

## 4. Minor and cosmetic points

- B-01: the peak rotation differs between Fig. 3b (3.0 urad), Fig. S5.1c (about 4.7 urad, fluence not stated) and Fig. S9.1 (1.5 to 2 urad near 10 mJ/cm2).
- B-02: Fig. S5.1a,b shows a helicity-even part of up to -7.7 urad (reading uncertainty 0.5), larger than the odd part, not discussed.
- B-05: "colossal" and "similar to what was reported in previous work" are not quantified; the abstract's "5 MV/cm" does not appear in the body and does not match either fluence (about 3.8 and 7.5 MV/cm by my estimate for a vacuum Gaussian pulse).
- B-06: the stated F_sat = 6.17 mJ/cm2 (with "Eq. XX") does not describe the plotted data and curve of Fig. S9.1, which imply about 25 mJ/cm2 (16 to 43); 10 mJ/cm2 is then not above it.
- F-05: the "~10-4 microB" of the introduction is the single-phonon value; Ref. 11 gives ten times more for strong excitation.
- F-06: the claim that the method can "extract" magnetization rests on one null bound and no positive control at the microtesla level.
- Error bars are not defined in the captions of Figs. 3b, 4b, S5.1 and S9.1; the right axis of Fig. 4b (14.4 nrad per microtesla in its logarithmic part) does not match the calibration of 10.5; "polarization purity" and "ellipticity" are not defined; the time in S3.2 (~110 h, ~9 h per point) does not match 16 points.
- The expected signal drawn in Fig. 5c has the shape of the magnetization (peak at 0 ps), not of the simulated detector response of S8.2 (peak at +0.5 ps with a negative lobe).
- Ref. 4 is described as "Faraday rotation" (p. 2); its measurement is a Kerr rotation in reflection. S7 refers to "Supplementary Section S2" for the preparation of GaP, which is about SiC. Ref. 19 in the main list gives no volume or pages.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no intake question was asked because the run was automated.

## 6. References

Five references were read (Appendix B). Ref. 4 (C-002) is described accurately by the paper (one detail of the review's own regime note was corrected in Phase 7); Ref. 11 (C-001) supports "small" but not the number quoted and supports at most consistency of the bound with it (F-04, F-05); Refs 14 and 16 (C-005, C-003, abstracts read) support the possibility of a rotation without magnetization, not its size in SiC; Ref. 19 (C-004, abstract and setup read) supports ps-resolved GaP detection and not detection at the microtesla level in a stack. Refs 1-3, 5-10, 12, 13, 15, 17, 18, 20 and 21 were checked as bibliographic records only and are unread.

## 7. Methods

Sound practice: probe-angle averaging with half-difference (Topic 1), pump polarization measured at the sample (Topic 2), in-situ GaP calibration agreeing with the figure axis and shot-noise-limited noise (Topic 3, 7). Gaps: no positive control or shown leakage control (Topics 3, 6), undocumented gap and thickness (Topic 4), the profile and confidence level of the bound (Topics 5, 7), several inconsistencies between figures and sections (Topic 8) and unavailable source data (Topic 9). Details are in `05_methods.md`.

## 8. What would settle the open questions

Smallest set for the Major findings, in order:

1. The measured GaP-to-SiC gap and GaP thickness at the probe position, and the simulation rerun with the Gaussian profile, giving a bound with a stated confidence level (I-1).
2. A known microtesla-scale transient field, applied at the pumped layer of a SiC/GaP stack and detected, as a positive control (I-1, F-06).
3. The shown control traces for the linear pump on the 15 and 35 um stacks (A-02).
4. The measurement repeated on a soft-mode quantum paraelectric, or the title restricted to SiC (I-2).
5. A statement of the theory value in tesla for the drive used, and whether the bound lies above or below it (I-3).
6. One statement of the dataset and fluence behind Figs. 3b, S5.1 and S9.1, the definition of the error bars, and the fit of Fig. S9.1 (B-01, B-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: "this could correspond to magnetizations as high as ... 0.3 T" | established |
| B-04: "or as low as 4 µT" | established |
| D-01: no pump-induced stray field resolved at about 1 microtesla | established |
| E-02: "upper bound ... < 1 mT" | established in part (bound of about 2 mT, range 1 to 4 mT) |
| F-01: "Circular phonons generate negligible magnetization in insulators" | established in part (6H-SiC only) |
| F-02: "unambiguously determine that the magnetization in SiC is negligibly small" | established |
| F-03: a large rotation does not imply a comparably large magnetization | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Polarization purity of the pump | 1 | Supported |  | Medium |
| A-02 | Pump isolation from the detector | 2 | Supported |  | Medium |
| A-03 | Calibration of the GaP sensitivity | 2 | Supported |  | Medium |
| A-04 | Noise and acquisition time | 2 | Supported |  | Medium |
| B-01 | Helicity-odd rotation of about 3 urad | 2 | Partially Supported | Minor | Medium |
| B-02 | Probe-angle averaging and half-difference | 2 | Partially Supported | Minor | Medium |
| B-03 | The equivalent field of 0.3 T | 1 | Supported |  | Medium |
| B-04 | The magnetization of 4 microtesla | 1 | Supported |  | High |
| B-05 | "colossal" rotation, "similar to what was reported in previous work" | 2 | Partially Supported | Minor | Medium |
| B-06 | "Above the saturation fluence threshold" at 10 mJ/cm2 | 1 | Contradicted | Minor | Medium |
| C-01 | Antisymmetric chi(3) can give large rotations unrelated to magnetism | 2 | Supported |  | Medium |
| C-02 | Rotation cannot establish the magnitude | 2 | Supported |  | Medium |
| C-03 | Only a true magnetization gives a stray field | 1 | Supported |  | High |
| C-04 | Controversy about "true" magnetizations | 1 | Supported |  | Medium |
| C-05 | Circular phonons open non-equilibrium phenomena | 1 | Supported |  | Low |
| D-01 | No stray field resolved | 2 | Supported |  | Medium |
| D-02 | Geometry of the stack: GaP 60 um thick, 5 um from the SiC | 2 | Unsupported | Major | Medium |
| E-01 | Magnetization profile assumed in the simulation | 2 | Partially Supported | Major | Medium |
| E-02 | The upper bound of 1 mT | 2 | Partially Supported | Major | Medium |
| E-03 | A magnetization of 300 mT is excluded | 1 | Supported |  | High |
| E-04 | Penetration-depth sensitivity of at most a factor of two | 1 | Supported |  | High |
| E-05 | More than two orders of magnitude below the equivalent-field inference | 1 | Supported |  | Medium |
| F-01 | "Circular phonons generate negligible magnetization in insulators" | 3 | Partially Supported | Major | Medium |
| F-02 | "Unambiguously" negligibly small | 2 | Supported |  | Medium |
| F-03 | A large rotation does not imply a comparably large magnetization | 2 | Supported |  | Medium |
| F-04 | "validating the original theoretical estimates" | 2 | Partially Supported | Major | Medium |
| F-05 | Orbital moments of circular phonons are small | 1 | Partially Supported | Minor | Medium |
| F-06 | Stray-field magnetometry as a general basis | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Juraschek and Spaldin, Orbital magnetic moments of phonons, Phys. Rev. Mater. 3, 064405 (2019); arXiv:1812.05379 | full_text | corrected |
| C-002 | Basini et al., Terahertz electric-field-driven dynamical multiferroicity in SrTiO3, Nature 628, 534 (2024) | full_text | corrected |
| C-003 | Sellati, Fiore, Benfatto, Light-induced Faraday effect from dynamical breakdown of Kleinman symmetry, arXiv:2605.27127 (2026) | abstract | confirmed |
| C-004 | De Vecchi et al., Generation of ultrafast magnetic steps for coherent control, Nat. Photonics 19, 601 (2025); arXiv:2408.05153 | abstract | confirmed |
| C-005 | Merlin, Magnetophononics and the chiral phonon misnomer, PNAS Nexus 4, pgaf002 (2025); arXiv:2404.19593 | abstract | confirmed |
| C-006 to C-021 | The paper's Refs 1-3, 5-10, 12, 13, 15, 17, 18, 20 and 21 (record lookups agree for all with an identifier; Ref. 17 is a book) | metadata (none for Ref. 17) | unverified |

## Appendix C: Limits of this review

- Sources read: five (Appendix B); the arXiv versions of C-001, C-004 and C-005 were read, not the published versions, which may differ. Of the rest of the paper's reference list, records were checked and nothing was read; C-05 rests on those.
- The source data mentioned in the Data Availability statement are not in the PDF or the arXiv listing; the COMSOL model, the retarder settings and the control traces are not available. Values read off plots (Figs. 3b, 4b, 5b,c, S5.1, S8.2, S8.3, S9.1) carry reading uncertainties of 0.1 urad, 0.1 microtesla and about 15 % in the log-scale panels.
- My stray-field calculation is quasi-static, ignores the probe's time of flight and uses the stated geometry; it has an uncertainty of about 20 % and is used to compare calibrations and to size the effect of the gap, not to replace the paper's simulation.
- The theory value in F-04 comes from one table of an arXiv preprint and a simple scaling; it is uncertain by a decade.
- Phase 7 was done by a separate sub-agent; see `07_verification.md`.
