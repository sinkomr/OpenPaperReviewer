# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked)

## 1. Sources

The record lookup matched all 7 entries with a DOI; C-003 is an installed package. The C-001 abstract was reopened and supports the recorded quotation and the 0.51 to 0.39 nm statement. Other abstract-level quotations were not reopened; no Critical or Major finding rests on them.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Filatova et al. 2024 [19] | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-006 | Garzon-Fontecha et al. 2018 [50] | metadata | could not open | — | stays unverified; A-04 is judged on the paper's data |

Valid: C-001, C-002, C-003, C-004, C-007, C-008 (6 sources).

## 2. Numbers

Reflectivity was recomputed with a separately written Parratt code (s and p average, Table 4 stacks, periodictable constants).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, 4.47 nm peaks | 0.147, 0.214, 0.233 | 0.147, 0.214, 0.233 | σ on the upper face of each layer (refnx) | yes |
| D-01, areas | 0.144, 0.240, 0.226 | 0.145, 0.242, 0.228 | peak ±2° | yes |
| D-01, plot/model area | 0.78, 0.61, 0.64 | 0.77, 0.61, 0.63 | plotted area over model | yes |
| D-01, can conventions reconcile | not tested | no | Névot-Croce or Debye-Waller: no change. σ on the lower face: Cr/C and Cr/C:N unchanged, Cr/Cpass 0.078 (worse). Table rounding: peaks move by under 0.01 | — |
| D-01, can smearing or scale reconcile | scale: no | no | smearing conserves area; Cr/C plotted width 0.81° is below the model's 0.85° | yes |
| D-01, can shared constants reconcile | not tested | no within 0.7-1.5 times | best fit with common scale and resolution: Cr/C 0.110 against 0.128, Cr/C:N 0.155 against 0.127 | — |
| D-02, E-02: a-CNx constants alone | not tested | yes | δ of C0.9N0.1 times 2.3, 2.5, 2.7 gives Cr/C:N peak 0.147, 0.137, 0.127 | added to D-01, D-02, E-02, E-04, synthesis |
| D-02, unnarrowed Cr/C:N | 0.133, area 0.137, Cu Kα 0.37 and 2.1e-4 | 0.133-0.140, 0.138-0.146, 0.37-0.39 and 1.8-2.3e-4 | σ 0.42-0.43, Γ 0.44 | yes |
| E-02 | 0.214 to 0.227 | 0.214 to 0.228 | carbon spacer | yes |
| E-04 | 0.239, 0.233, 0.226 | 0.240, 0.233, 0.226 | relabelled layers | yes |
| C-05, stack-1 carbide share | five-Gaussian fits 0.09-0.15 | 0.08-0.09 | area of the paper's drawn C1 component (Gaussian to the red fill) over the envelope area, Fig. 5b | yes, and tighter |
| C-05, stack 1 to stack 4 | 1.1-1.8 | peak height over area 1.13; drawn C1 over Table 3's stack-4 raw share about 1.5 | Fig. 5b | yes |
| C-02, F as printed | 3-7 (n = 20), 40-60 (n = 200) | Eq. (1): 3.2-3.6, 61; Eq. (2): 9.7-9.9, 98 | λ = 1.8, 2.8 nm | no; corrected |
| C-02, readings of Eq. (1) | 0.51, 0.25; 0.75, 0.62 | 0.51, 0.25, 0.46, 0.51; 0.75, 0.62, 0.73, 0.76 | λ search 1.5-3.5 nm: best maximum error 0.27 with overlayer, 0.022 without | yes; wording made precise |
| C-03, dilution | about 10% against 8% | 9.6% against 8.2% | 25×0.32/(0.75+0.25×0.32) | yes |
| C-04, dilution | about 7% against 3.6% | 7.3%; 3.1% from a 9% start | same | yes |
| D-04, integrated excess | 1.3 times | 1.31 in degrees; 1.13 per unit tan θ | 0.147/tan 72.1° over 0.112/tan 69.45° | overstated; corrected |

## 3. Quotations

All 29 claim texts matched the paper's text exactly (`build_claims.py --paper`). The abstract quoted from the arXiv listing matches the saved listing record. Locations of quotations were not checked one by one.

## 4. Consistency

Before corrections, no difference between blocks and `claims.json`. After corrections `claims.json` was rebuilt and the synthesis table edited to match. The figure caption in `06_synthesis.md` had broken wording and was repaired. The image is panel b of Fig. 5, and the stack order stated for it is right.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | Our fit used other constants or a scale factor, and Fig. 6 agrees closely | partly | answered with evidence; a-CNx route disclosed; rating kept, since no constants are given | — |
| E-04 (Critical) | Exposure after growth can only act at the surface; [12] reports narrower interfaces | yes, in part | rating kept: nothing measures carbide in a passivated sample | — |
| E-05 (was Critical) | Where N is supplied is set by the process, and the mirrors differ in peak reflectance | no | verdict and severity lowered to Partially Supported, Major | p. 5 (supply during or after deposition) and Fig. 6d, f: the narrower statement that the supply mode matters survives; "rather than total amount" does not |
| D-04 (was Major) | By reflectance we mean the peak value, and the wider peak is at a higher angle | no | verdict lowered to Supported | Fig. 6b, d (Rmax 0.128, 0.127); p. 18 quotes reflectance as the peak (18%). Peaks are equal, so the claim holds as written |
| C-02 (Major) | A typographical slip; the F values are about right | yes, in part | rating kept: the close reading omits the carbon overlayer, and including it changes the Conclusions' 32% to 13% | — |
| C-03 (Major) | The text only says "reasonable to assume", and 8% is below the 10% predicted | yes | none | — |
| C-04 (Major) | The fall exceeds attenuation on Table 3's own values | yes | answered with evidence (Fig. 5b height ratio 0.46) | — |
| C-05 (Major) | Stack 1 used another denominator | no | answered with evidence; rating kept | — |
| C-06 (Major) | Fig. 5a shows the redistribution directly | yes (C-01 Supported) | none | — |
| D-01 (Major) | Settings differ from the reviewer's assumptions | partly | answered with evidence | — |
| E-01 (Major) | Fig. 4a shows carbide falling at every step | yes (B-01 Supported) | none | — |
| E-02 (Major) | a-CNx constants differ from tabulated ones | no | answered; verdict kept, none are shown | — |
| E-03 (Major) | Fig. 3b shows nitride and Fig. 4a less carbide | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F magnitudes for the equations as printed | recomputed values | group_C, synthesis | C-02 | no |
| 2 | Recomputation did not say that a-CNx constants could reconcile Cr/C:N | caveat added | group_D, group_E, 05, synthesis | D-01, D-02, E-02, E-04 | no |
| 3 | Integrated excess did not allow for the peak angle | about 13% in wavelength-relative terms | group_D, synthesis | D-04 | yes: Partially Supported, Major to Supported |
| 4 | E-05 had a narrower supported form | narrower statement stated; separate Major point I-7 | group_E, synthesis | E-05 | yes: Unsupported, Critical, High to Partially Supported, Major, Medium |
| 5 | Stronger evidence for C-05 was not used | the paper's drawn stack-1 fit added | group_C, 05, synthesis | C-05, C-04 | no |
| 6 | Reference note linked passivation result to the co-nitriding claim | reworded | ref_12 | D-02 | no |
| 7 | Garbled figure caption | repaired | synthesis | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [19] (C-005), mentioned in E-04 as what the paper says it found; [50] (C-006), the flow-to-phase sequence noted in A-04. No Critical or Major finding rests on either.
