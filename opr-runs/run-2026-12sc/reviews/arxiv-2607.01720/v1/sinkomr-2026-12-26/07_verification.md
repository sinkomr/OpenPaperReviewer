# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was run by a separate agent given the phase files, the paper, the opened sources and the review's scripts, on the same model as the other phases.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Barber et al. 2018 | full_text | error | unsupported | statement rewritten from Fig. 3(a) of the source; C-07, D-01, Topic 4 and synthesis re-checked |
| C-008 | Matsui et al. 2001 | metadata | could not open | — | stays unverified; no Critical, Major or Contradicted finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007 (6 sources). Records: `verify_citations.py` reports 8 matches; titles of C-003, C-006 and C-008 contain markup and were compared by eye. C-007 carries a correction (doi:10.1038/s41567-020-01090-2), not read. Quotations and the key statements of C-001, C-003 (Table II), C-004, C-005 (attempt times, torque, C66 anomaly), C-006 and C-007 were checked in the opened texts.

## 2. Numbers

The figure data were re-extracted with the review's script and the calibration compared with the printed axes. Colour-to-frequency assignment matches the legends. The conversion (8.686, Eq. (1), CT from the 0.5 T trace less its 1×10^8 offset) is supported by the 150 MHz data, which it reproduces to within about 125 dB/m with no constant.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-7 | τ150/τ121 = 4.3 from Fig. 2(a); 1.65 in Fig. 3 | 4.32; 1.65 | (4564/688)(121/150)^2; 0.0344/0.0208 | yes |
| C-02 | constants 0–120, 1100–1170, 330–380, −30 to −60 dB/m | −29 to 125, 1103–1173, 348–369, −35 to −59 | `recon.py` | yes |
| C-01 | 0.40, 0.49, 0.42, 0.53; ±15 % | same (1.7–14 K); spread larger on sub-intervals | `fits.py` | yes, qualified |
| D-05 | (vT/v66)^3 = 0.71 and 0.38; ≥ 3,500 dB/m | 0.707, 0.382; 3,500 (3,900 to 7,250 with the (158/150)^2 factor) | (2.94/3.30)^3; (2.41/3.31)^3 | yes |
| D-05, D-09 | same ω_xy in CT and C66 | \|ω\| = qξ0/2 in both; A2g and B1g do not mix at long wavelength | from Eq. (5) | yes |
| A-03, I-5 | B1g prediction 490 dB/m at 108 MHz; observed 600 | 492; 600 (270 with the paper's CT) | 9240×0.103×(108/150)^2 | yes, qualified |
| A-05 | CT 34.5 GPa against 52–53 | confirmed; earlier series in C-003 gives 31–37 | Table II of C-003 | yes, incomplete: added |
| C-07 | T^2 fits better than T | yes with free constant; no with Fig. 3 backgrounds fixed (3.7/8.0, 4.1/4.2, 4.2/7.9, 6.9/10.4 ps) | `v_check.py` | only conditionally: corrected |
| C-07 | a = 12–17 K^2; ρres/A ≈ 15 and 5 K^2 | a confirmed; ratios rested on strained-sample values | Fig. 3(a) of C-006 | no: corrected |
| C-07 | 150 MHz 40 % above line at 14.5 K | 37 %; 72 and 40 MHz also 30–45 % above | 0.0344/0.0252 etc. | yes, extended |
| C-08, I-4 | free zν 0.5–1.4 over 1.5–15 K | 0.64–1.40 (0.51–1.07 over 3–15 K) | `fits.py` | no: corrected |
| C-10 | 29 µeV; 4.7 µeV with ħ | 29.4; 4.67 | h×7.1 GHz | yes |
| D-01 (new) | — | η = 0.27 Pa s | (13800/8.686)×5900×2940^3/(2π×150 MHz)^2 | added |
| C-12 | τ0 ratio 8.7 | 8.7 | 6.0e-11/6.9e-12 | yes |

## 3. Quotations

All 42 claim texts were compared with `paper.txt` by letters only (ignoring symbols, spacing and line breaks) and all were found. `build_claims.py` on the column extraction reported 18 as not found exactly because of symbols and line breaks; none was judged non-verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py --write`. No mismatch with the synthesis appendix after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | the hypothesis is only "suggested"; C66 may not see it | yes, I-1 | none: same rotation, paper's Table III lists α66 | — |
| D-09 | rotation acts together with strain in CT | yes | none: A2g and B1g do not mix at long wavelength | — |
| D-01 | viscosity is itself a slowing B1g multipole relaxation | no | answered with evidence | — |
| D-07 | the sentence is hedged and asks for more work | partly | answered: abstract and Sec. 5 ignore the reservation | — |
| D-08 | "likely", not certain | yes | none | — |
| C-06 | an order of magnitude from the standard analysis | yes | none | — |
| C-08 | Fig. 3 inset shows a linear rate | yes | numbers corrected | — |
| E-05 | the data are new whatever the mechanism | yes: data credited in Sec. 2 | none | — |
| A-03 | 600 dB/m is not "significant" beside 9,200 | yes | none: per velocity cubed it is comparable | — |
| C-01 | Δα scales as f^2 | yes | none | — |
| C-02 | Fig. 2 traces are offset for clarity (caption) | no | answered with evidence | — |
| C-04 | the four traces collapse | yes | none | — |
| C-05 | stated openly as an assumption | yes: conclusions ignore it | none | — |
| C-07 | the line runs within the frequency spread | partly | answered; T^2 comparison made conditional | — |
| C-10, C-11 | conditional on τ | yes | none | — |
| D-03 | symmetry allows the terms | yes | none | — |
| D-06 | no softening argues against quadrupole order | yes | none | — |
| E-01 | follows from the A2g assignment | yes | none | — |
| A-05 | absolute scale does not enter the conclusions; earlier work agrees | no | severity lowered Major → Minor; confidence High → Medium | Eq. (1), Sec. 3 and Abstract ("approximately 10−10 s"): τ ∝ v^3/ΔC, so a common rescaling by 1.5 changes τ by about 1.2; the mode comparisons use independent velocities |
| E-02 | the paragraph itself excludes Eg by the A2g criterion | the review had this wrong | severity lowered Major → Minor | Sec. 4, p. 5: "and Eg can generate the irrep A2g" and "the combination B1g and A2g remains compatible"; only the list of allowed pairs needs completing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | ρres/A derived from resistivities measured under strain | replaced by unstrained data | group_C, 05, ref_additional, citations, 06 | C-07, D-01 | no |
| 2 | T^2 preference stated without saying it needs a free background | stated as conditional, fixed-background fits added | group_C, group_D, 05, 06 | C-07, D-01 | no |
| 3 | free zν range 0.5–1.4 | 0.6–1.4 | group_C, 06 | C-08 | no |
| 4 | review said the paper keeps Eg against its own criterion | removed | group_E, 06 | E-02 | severity Major → Minor |
| 5 | CT comparison omitted earlier values that agree with the paper | added; severity re-rated | group_A, group_C, 05, 06 | A-05, C-05 | severity Major → Minor |
| 6 | missing qualifications (f^2 spread, offset caption, paper's hedge, B1g with paper's CT, multipole reply, size of viscosity) | added | group_A, C, D, 06 | C-01, C-02, D-01, D-07, A-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than in its corrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Matsui et al., ref. 32), only the note in A-06 that it was not opened.
