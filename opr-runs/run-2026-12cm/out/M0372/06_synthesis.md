# Review of "Deformation of a circular dielectric elastomer actuator: experiments and a finite-elasticity approximation"

| | |
|---|---|
| Paper | arXiv:2611.39485v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures, by digital image correlation, the in-plane displacement of a VHB 4910 dot actuator up to 7 kV and compares it with a closed-form annulus estimate that takes the disk stretch from the data. The seven headline claims stand. No Critical or Major problem was found. The corrections needed are specific: the closed forms printed in Eq. (9) are wrong (the decimals are right); Eq. (14) gives only an upper limit on the shear modulus, not an acceptable range of 30-50 kPa; and one sentence about scatter is contradicted by Fig. 5. The main reservation is about reach: the annulus estimate is the small-strain Lamé form, so its agreement with the data does not test the neo-Hookean or ideal-dielectric description, and the experimental protocol is thinly reported.

**In plain language.** A stretched rubber film with soft electrodes in the middle spreads out when a voltage is applied, and the authors measured how every point moves. Their simple formula for the outer ring matches those measurements. One formula is misprinted and one range of material stiffness is stated more narrowly than the data allow. Details such as how long the voltage was held and how many samples were tested are missing.

## 2. What the paper establishes

- With no stress in the driven disk, the outer ring behaves as a stretched membrane with a free hole (A-01), giving an optimal coverage near 0.49 in the large-prestretch limit (A-02, A-04, A-06).
- The finite-prestretch estimate (A-07) is accurate: the review's exact neo-Hookean solution differs from it by at most 0.24% of the edge displacement at the largest measured stretch.
- The measured motion is essentially radial (B-03) and the disk deformation nearly homogeneous (B-04). With the disk stretch as the only input, the estimate follows the ring data within about one standard deviation (C-01, C-02).
- The full-field data are shown with every point and the annular scatter (Fig. 5), and no parameter is fitted to the ring data.
- Table 1 reproduces from Eq. (14) (D-03), and the upper bound on μ/εr follows under the stated model (D-02). The bound is flat over 4-7 kV, consistent with constant parameters (C-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- **A-03.** Eq. (9) prints √5 − 2 (= 0.236) and (√5−1)/2 (√5−2) (= 0.146). Both need a square root over (√5−2), giving 0.486 and 0.300.
- **D-04.** "Between 30-50 kPa" should be μ ≤ 8εr kPa, that is at most 24-56 kPa for εr = 3-7. No lower limit is established.
- **D-05.** Agreement with published moduli means only that they are not excluded; VHB moduli depend strongly on time scale [C-003].
- **B-06.** Relative scatter is also large at the centre (57%, 28%, 17% in the first three bins).
- **D-07.** Dependence of permittivity on stretch is supported; no opened source shows that the shear modulus depends on field intensity [C-004], [C-006].
- **B-05.** The fit that gives λe = 1.121 is not described; fits to the annular means give a slope of 0.124 with an intercept or 0.135 through the origin.
- **B-08.** The other voltages do not scale in proportion to voltage (factor 4.3 from 4 to 7 kV).
- **A-05.** The agreement with Koenigsdorff et al. compares different quantities and regimes [C-002]. At a fixed voltage the paper's own material model, linearised by the review, puts the optimum at 0.58.
- **B-01, B-07.** The marker tests and the bin-number comparison are asserted without data.
- **Not a claim, but worth stating in the paper.** Fig. 2 shows a wide strip, apparently an electrode lead, across the membrane. Specimen number, hold time and DIC noise floor are not given.
- **A possible strengthening.** The model can give μ/εr itself, not only a bound: with force continuity at the electrode edge, the review obtains about 5.8 kPa at 4-7 kV (2-3 kV give 10.1 and 7.8). This assumes the nominal thickness and λo and an elastic film, so it is an effective value.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Friedberg and deBotton supports the closed form and the stretch values [C-001]. Koenigsdorff et al. supports the comparison only in part [C-002]. Bortot et al. supports the permittivity range and, in part, the modulus comparison [C-003]. McKay, Kofod, Di Lillo and Cohen and deBotton (2016) were read as abstracts [C-004], [C-005], [C-006], [C-008]. The 3M data sheet, Wissler and Mazza, Koh, Plante and Dubowsky, Hu, Cohen et al. 2017, Cooley et al. 2026 and the 2021 thesis were not opened.

## 7. Methods

Sound: full-field imaging, a fitted centre, raw points shown, and a comparison with nothing tuned to the ring. Gaps: no noise floor or DIC settings; an unmentioned strip on the membrane; no hold time or specimen count for a viscoelastic film; no uncertainties; no data statement. A testing standard for these actuators exists [C-007].

## 8. What would settle the open questions

1. State specimen number, hold time and loading history, and repeat on several specimens with time traces at fixed voltage.
2. Give uncertainties on λe, thickness, prestretch and the bound; describe the slope fit.
3. Report a 0 V image-pair noise floor, the pixel scale and the DIC settings; show residuals of Fig. 5.
4. Describe the lead and electrodes, and show the field with the lead region masked.
5. Correct Eq. (9) and the modulus sentence.
6. To test the constitutive description, predict λe(V) from independently measured μ and εr, or test a second coverage ratio.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: holed-membrane equivalence | established |
| A-04: optimal coverage estimate | established |
| A-07: finite-prestretch estimate | established |
| B-03: radial displacement | established |
| B-04: near-homogeneous disk deformation | established |
| C-01: estimate reproduces the passive ring | established |
| D-02: upper bound on μ/εr | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | holed-membrane equivalence | 1 | Supported | none | High |
| A-02 | loss-of-tension stretch and actuation ratio | 2 | Supported | none | High |
| A-03 | printed closed forms of the optimum | 1 | Contradicted | Minor | High |
| A-04 | optimal coverage estimate | 2 | Supported | none | High |
| A-05 | agreement with Koenigsdorff et al. | 2 | Partially Supported | Minor | Medium |
| A-06 | accuracy and transition stretches | 1 | Supported | none | High |
| A-07 | finite-prestretch estimate | 2 | Supported | none | High |
| B-01 | marker has no effect | 1 | Unsupported | Minor | High |
| B-02 | voltages below breakdown and loss of tension | 1 | Supported | none | High |
| B-03 | radial displacement | 1 | Supported | none | High |
| B-04 | near-homogeneous disk deformation | 1 | Supported | none | Medium |
| B-05 | electrode stretch 1.121 | 2 | Partially Supported | Minor | Medium |
| B-06 | where relative scatter is large | 1 | Contradicted | Minor | High |
| B-07 | insensitivity to bin number | 1 | Unsupported | Minor | High |
| B-08 | other voltages scale with voltage | 1 | Partially Supported | Minor | High |
| C-01 | estimate reproduces the passive ring | 2 | Supported | none | Medium |
| C-02 | prediction at lower voltages | 2 | Supported | none | High |
| C-03 | consistency with an ideal dielectric disk | 2 | Supported | none | Medium |
| D-01 | displacement estimate needs no material constants | 1 | Supported | none | High |
| D-02 | upper bound on μ/εr | 2 | Supported | none | Medium |
| D-03 | values of the bound | 2 | Supported | none | High |
| D-04 | shear modulus range 30-50 kPa | 2 | Contradicted | Minor | High |
| D-05 | comparison with published moduli | 2 | Partially Supported | Minor | Medium |
| D-06 | dielectric constant range | 1 | Supported | none | Medium |
| D-07 | parameters depend on stretch and field | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Friedberg and deBotton 2024 | full_text | confirmed |
| C-002 | Koenigsdorff et al. 2024 | abstract | confirmed |
| C-003 | Bortot et al. 2016 | full_text | confirmed |
| C-004 | McKay et al. 2009 | abstract | confirmed |
| C-005 | Kofod et al. 2003 | abstract | confirmed |
| C-006 | Di Lillo et al. 2012 | abstract | confirmed |
| C-007 | Carpi et al. 2015 | abstract | confirmed |
| C-008 | Cohen and deBotton 2016 | abstract | confirmed |

## Appendix C: Limits of this review

- Raw images and DIC output were not available; values from Fig. 5 were read from the embedded raster.
- The numerical checks use an incompressible neo-Hookean ideal dielectric with nominal H0 and λo; they are the review's calculations, not measurements.
- Network policy refused several hosts (3M, DigiKey, MDPI, SPIE, DTU Orbit, Caltech, DORA Empa, NCBI E-utilities), so the paper's references listed in section 6 as not opened are unchecked; no finding rests on them. Published versions of C-001 and C-003 were read as preprints.
- The statements in the checklist about DIC and actuator testing practice are unverified judgement.
