# Review of "µSR measurements of 3D Ising ferromagnetism in bulk Fe3GeTe2 crystals"

| | |
|---|---|
| Paper | arXiv:2609.39806v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses zero-field µSR, magnetometry and dipole-field simulations on one Fe3GeTe2 crystal to argue that it is a 3D Ising ferromagnet from 220 K to 2 K and that the 170 K anomaly is domain freezing, not antiferromagnetism. The null result holds up well: the spectra and local field change smoothly from 10 K to TC, against a change to the layered antiferromagnetic state. The 3D Ising identification does not. It rests on a power law fitted from 10 K to TC, a reviewer refit of digitised points gives β from about 0.29 (all data) to 0.35 (near TC), and the quoted 0.33 ± 0.04 covers the Ising, XY and Heisenberg values. The domain-freezing account is a plausible hypothesis without a direct test.

**In plain language.** The measurements make a good case that this magnet does not switch to an "alternating" magnetic arrangement when cooled. They cannot tell which theoretical class of magnet it is. The proposed reason for the odd feature at low temperature has not been tested directly.

## 2. What the paper establishes

- Ferromagnetism from TC to 2 K: µSR from 10 K, magnetometry to 2 K (F-01).
- A damped zero-field precession with a tail, unchanged in character between 190 and 10 K in two spin geometries (C-01, C-03).
- No change of magnetic structure of the ferromagnet to layered-antiferromagnet kind between 10 K and TC (D-03, D-07); TC about 211 K by µSR (D-06).
- Dipole simulations that show how the two structures would differ at site 2 (C-05, C-06), and three candidate muon sites (A-04).
- A relaxation-rate peak near 203 K, larger for polarization normal to c (E-01).
- Muons probe well below any surface oxide (A-03); agreement with earlier magnetometry and µSR (B-03, C-02); one crystal used for both probes (A-02).

The two-orientation µSR design and the open display of the unfavourable muon-site cases are strengths.

## 3. Main problems

### 3.1 Critical

#### I-1: The 3D Ising identification is not established (D-04, F-02)

The fit of B(T) = A(1 - T/TC)^β runs to reduced temperature 0.95, far outside a critical region. Reviewer refit (calculation; 29 SR up-down points digitised from Fig. 6a, unweighted): β = 0.29 (all), 0.32 (T ≥ 100 K), 0.35 (T ≥ 150 K), 0.34 (T ≥ 170 K), 0.35 (T ≥ 190 K, 8 points). Near TC the value is compatible with 3D Ising but depends strongly on TC. Theory gives 0.3265 (Ising), 0.3485 (XY), 0.369 (Heisenberg) [C-008], all within about 1σ of the quoted 0.33 ± 0.04. A published bulk analysis of TC ≈ 215 K crystals found β = 0.327 but concluded that its exponents fit no conventional universality class [C-006]; Fe-deficient crystals give 0.372 [C-007]. Residuals of about ±100 G also do not support "extremely good". Sec. IV says "suggests", but the title and abstract do not hedge. To resolve: dense data within |1 - T/TC| < 0.1 with a window analysis, or a modified Arrott analysis on this crystal. Without it the title should drop "3D Ising".

### 3.2 Major

#### I-2: The structural discrimination depends on an untested simulation model (C-07, C-08, C-09)

The simulations need 0.45 µB/Fe to match the frequency, 2.5 times below a neutron moment on Fe-deficient crystals and 3.6 times below the value quoted for TC = 220 K material [C-002]. Only dipole fields are used; contact fields can be large in magnetic metals [C-009] (hypothesis: a contact field opposing the dipole field explains the factor; a DFT contact field near zero at site 2 would falsify it). A contact field would also rotate the local field and change the amplitude ratio that C-09 relies on. Site 2 is selected by fit; site 3 and other stackings are not simulated. What survives: at site 2 with dipole fields, the measured ∥/⊥ oscillating ratio (0.56-0.59 from Table II) matches FM (0.63) and not layered AFM (0.16). With 50/50 site occupation FM predicts only about 0.28.

#### I-3: The anisotropy argument is weaker than stated (E-03)

Anisotropy is said to be gained between the two transitions. The absolute difference in λ does peak near 203 K (2.24 against 0.97 µs^-1), but at 80-100 K, below the 170 K anomaly, λ for P ⊥ c is already about five times that for P ∥ c (derivation: Γc/Γa about 9, against about 2 at 200 K). Large anisotropic dynamics where domains are taken to be freezing needs explanation.

#### I-4: Domain freezing is a hypothesis, not a finding (E-05, E-06)

No domain, ac-susceptibility or time-dependent measurement is shown; λ has no feature at 170 K; ZFCW and FCC separate near 195-200 K. Only ZFCW drops at low temperature, while FCC keeps rising, so no approach to a compensated moment is observed. A test: frequency-dependent ac susceptibility and domain imaging through 100-220 K. Absence of any change in domain mobility there would falsify the idea.

## 4. Minor and cosmetic points

- The two P ∥ c data sets differ from each other by 3-5σ at several temperatures, and at 200 K read 515 and 1620 G against 596 G for P ⊥ c (D-02); the smooth B(T) rests on the up-down set.
- c-axis dominance also occurs below 170 K (E-04).
- Frequency ratio between 10 and 190 K is about 1.8 in the best data, not 1.5 (C-04).
- ZFCW rises from 170 K to 140 K, contrary to the text (B-02). Dashed lines in Fig. 1 sit at 165 and 215 K; caption says 170 and 220 K; dM/dT is not shown (B-01).
- No composition measurement, so "stoichiometric" is inferred (A-01). Second transition as "bulk" rests on one crystal (B-04).
- Ref. [23] reports oxide-flake antiferromagnetic coupling (abstract only) (B-05). Ref. [32] quotes bulk β from others (D-05).
- No displacements for the muon-induced distortion (A-05); no goodness of fit (D-01); no expected critical width (E-02).
- Single-frequency and 50/50 robustness statements need a fit (C-10, C-11).
- Eq. 1 should contain σ² for σ in µs^-1. Table II is captioned "Temperature dependent" but lists temperature-independent values. The Fig. 6 caption points to Fig. 5 data only. The data DOI is "XXX".

## 6. References

[30] supports its use. [21] supports the proposal described, at 152 K. [32] and [23] support in part. [12] supports its use, and also contains a neutron moment and a null result on antiferromagnetic reflections that bear on the paper. Two uncited bulk critical studies [C-006, C-007] are directly relevant; neither concludes short-range 3D Ising universality. [23] was read as abstract only.

## 7. Methods

Sound: two spin orientations on one crystal; ZFCW/FCC pair; site-by-site simulations shown. Gaps: no asymmetry calibration (half the signal is background); no goodness of fit; dipole-only fields; full-range exponent fit; no saturation moment or ac data; no composition analysis; data not yet deposited.

## 8. What would settle the open questions

1. (Resolves I-1) Critical analysis near TC on this crystal.
2. DFT contact field at all three sites and simulation of competing stackings (I-2).
3. M(H) saturation moment and composition of the measured crystal.
4. Global fit sharing B across the three detector sets, with χ² (D-02).
5. ac susceptibility and temperature-dependent domain imaging (I-3, I-4).
6. Weak-transverse-field calibration and a 2 K spectrum (F-01).

The smallest set for the Critical finding is item 1, or removal of the 3D Ising identification.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-02: 3D Ising character | not established |
| F-01: FM from TC to 2 K | established |
| C-09: amplitudes favour FM over AFM | established in part |
| D-07: no FM-AFM change with temperature | established |
| E-05: domain-freezing transition | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stoichiometric crystals | 1 | Partially Supported | Minor | Medium |
| A-02 | Same crystal for both probes | 1 | Supported | none | Medium |
| A-03 | µSR probes the bulk | 1 | Supported | none | Medium |
| A-04 | Three muon sites | 1 | Supported | none | Medium |
| A-05 | No lattice distortion | 1 | Unsupported | Minor | Medium |
| B-01 | Two transitions from dM/dT | 1 | Partially Supported | Minor | High |
| B-02 | ZFCW drop | 1 | Contradicted | Minor | High |
| B-03 | Consistency with earlier magnetometry | 1 | Supported | none | Medium |
| B-04 | Two transitions are bulk | 2 | Partially Supported | Minor | Medium |
| B-05 | Surface-oxide antiferromagnetism | 1 | Partially Supported | Minor | Medium |
| C-01 | Static disorder | 1 | Supported | none | Medium |
| C-02 | Agreement with earlier µSR | 1 | Supported | none | Medium |
| C-03 | Same signal at 10 and 190 K | 2 | Supported | none | High |
| C-04 | Frequency ratio | 1 | Contradicted | Minor | Medium |
| C-05 | Simulated amplitudes | 1 | Supported | none | High |
| C-06 | Field ratio of the two states | 1 | Supported | none | Medium |
| C-07 | Ordered moment 0.45 µB/Fe | 2 | Partially Supported | Major | Medium |
| C-08 | Only site 2 occupied | 2 | Partially Supported | Major | Medium |
| C-09 | Amplitudes favour FM | 2 | Partially Supported | Major | Medium |
| C-10 | Single frequency favours site 2 | 2 | Partially Supported | Minor | Medium |
| C-11 | Robustness to 50/50 occupation | 2 | Partially Supported | Minor | Medium |
| D-01 | One model fits all spectra | 1 | Partially Supported | Minor | Medium |
| D-02 | Three data sets agree | 2 | Contradicted | Minor | Medium |
| D-03 | Smooth through 170 K | 2 | Supported | none | Medium |
| D-04 | Critical exponent from full-range fit | 2 | Unsupported | Critical | High |
| D-05 | Prior 3D Ising in bulk | 1 | Partially Supported | Minor | High |
| D-06 | Transition temperature | 1 | Supported | none | Medium |
| D-07 | No FM-AFM change with temperature | 2 | Supported | none | Medium |
| E-01 | Broad λ peak | 1 | Supported | none | High |
| E-02 | Peak too wide for critical | 2 | Unsupported | Minor | Medium |
| E-03 | Isotropic dynamics at low T | 2 | Partially Supported | Major | Medium |
| E-04 | Enhanced c-axis fluctuations | 2 | Partially Supported | Minor | Medium |
| E-05 | Domain freezing at 170 K | 2 | Partially Supported | Major | Medium |
| E-06 | Compensated domains explain the drop | 2 | Unsupported | Major | Medium |
| F-01 | Ferromagnetic from TC to 2 K | 2 | Supported | none | Medium |
| F-02 | 3D Ising character | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yi et al. 2017 | full_text | confirmed |
| C-002 | May et al. 2016 | full_text | confirmed |
| C-003 | Fei et al. 2018 | full_text | confirmed |
| C-004 | Drachuck et al. 2018 | full_text | confirmed |
| C-005 | Kim et al. 2019 | abstract | confirmed |
| C-006 | B. Liu et al. 2017 | full_text | confirmed |
| C-007 | Y. Liu et al. 2017 | full_text | confirmed |
| C-008 | Pelissetto and Vicari 2002 | full_text | confirmed |
| C-009 | Onuorah et al. 2018 | abstract | confirmed |

## Appendix C: Limits of this review

- One source (Kim et al.) and one benchmark (Onuorah et al.) were read as abstracts only. Ad hoc items P-20 and P-21 are unverified judgement. The other references of the paper were not checked for content.
- µSR was not measured below 10 K.
- The refit uses points digitised from a figure; it is not a reanalysis of the data, and its β uncertainties (about 0.01-0.02) are statistical only.
- The raw µSR data are not available. No DFT or dipole calculation was rerun.
