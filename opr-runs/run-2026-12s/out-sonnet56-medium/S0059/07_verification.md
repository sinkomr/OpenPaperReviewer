# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the outputs, not the reasoning that produced them)
Web access: yes

## 1. Sources

No source had the result error or could not open. C-008 had been left unverified at metadata level; in this phase its preprint (arXiv:2003.05923) was read and supports the paper's use of [29], and the publisher correction was confirmed from the Crossref record (content not read).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-008 (8 sources). Records: scripts/verify_citations.py, 8 matches (C-008 title compared by hand). Quotations of C-001 to C-005 matched mechanically against the downloaded texts; C-006 and C-007 against their arXiv abstract pages; C-008 by reading the preprint.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, S.I.3 | 33 Ω/sq, 82 %, 94 % | 33, 82 %, 94 % | 9.9e-8/3e-9 = 33; 150/(150+33) = 0.82; 150/(150+9.7) = 0.94 | yes |
| D-01 alternative | 168 Ω/sq, about 47 % | 168, 47 % | 50.4e-8/3e-9; 150/318 | yes |
| D-02 | 78 %, 92 % | 78 %, 92 %; 94 % with both measured values at 6 nm | 118/151; 118/127.7; Cu 4.9e-8/6e-9 = 8.2, 118/126.2 | yes; third value added |
| C-01 model resistances, 1–6 nm | 95, 48, 27, 17, 12, 9 Ω | same | 1.68×(1+117/(8t)) / t, in parallel with 150 Ω | yes |
| C-01 estimated ratios | 0.9, 1.3, 1.8, 2.1, 1.5, 1.5 (10⁻³) | 0.7–0.95, 1.25, 1.8, 2.1, 1.5, 1.55 | step / model R | yes; peak near 4 nm does not depend on the full- or half-step definition |
| C-01 implied R̄xx | 35 and 5–6 Ω | 36 and 5.5 Ω (full step); 18 and 2.8 Ω (half step) | 36/1.0, 14/2.55 | only for the full-step definition; replaced by the ratio 6.5 (model 17.3/9.1 = 1.9) |
| C-02 | 1.15, 2.8-fold, factor about five | 1.15, 2.8, 4.7 | 94/82; 2.55/0.9; 14/3 | yes |
| C-05 | ratio 2.8 here, about 2 in [21] preprint | 2.8; 2.0 with the fit of its Fig. S5b, about 1 as raw values | 7.1/2.55; 0.5/0.25; 0.26/0.25 | yes, definition now stated |
| C-06 | about 18 mΩ in [21] preprint | about 16 mΩ | shift arrow in its Fig. S5a, −0.053 to −0.037 Ω | no; corrected |
| C-07 | 36 times | 36 | 0.28/0.0078 | yes |
| F-02 | 7×10⁻³ against 1×10⁻⁴ | 7×10⁻³ is the sinusoidal term | Fig. 3; hysteretic 2.55×10⁻³ against 2–8×10⁻⁵ | no; corrected |
| A-06 | 12 Å | 12.0 Å | 1.81×2.13/0.32 | yes |

Figure values: Fig. 3 and Fig. S1 were re-read at 300 dpi. They agree within the stated reading errors. The raw-trace steps quoted for 1–3 nm are the largest steps, near α = 90°; near α = 0° some are smaller because one sweep is mid-transition.

Amplitude convention: the paper does not define either amplitude in Fig. 3. The preprint of [21] takes the hysteretic amplitude as the full shift between sweep directions, and fits A sin² to the shifted data. The findings on B-06, C-01 and C-09 do not depend on which definition the paper used.

## 3. Quotations

All 38 claim texts were matched by build_claims.py against the plain-text extraction: 34 exact, 4 as words only (A-08, B-01, C-06, E-07), 0 not found. The four differ by line breaks and symbols; E-07 (Major) was compared by hand and is verbatim.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks. No claim differs between block, synthesis table and claims.json after the changes below. Counts: 14 Supported, 18 Partially Supported, 6 Unsupported; 1 Critical, 12 Major, 11 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | By elimination: the cap removes surface oxide, pure Cu is inactive, so Cu–O at CoO/Cu must act; [36] also points to the oxygen gradient | partly | reply added and answered: elimination observes no bond, and the Abstract states the bonds as the cause; severity kept; confidence High → Medium, as experts may weigh the inference differently | — |
| B-06 | The amplitude meant is the normalised one of Fig. 3, which rises | yes | none; R̄xx is still needed to reproduce it | — |
| B-07 | Only the word "longitudinal" is unsupported; the Conclusion speaks of the transverse signal | no | severity Major → Minor | Conclusion, p. 10 ("systematic evolution of the transverse signal"), Figs. 2, 3: no result depends on longitudinal data |
| C-01 | Fig. 3 shows the rise | yes | implied-resistance statement restated independently of the amplitude definition | — |
| C-02 | S.I.2: 6 and 25 nm behave very similarly; the current share comes from resistivities | partly | severity Major → Minor | p. 9 and S.I.3 give the shares without using saturation; the Conclusion (p. 10) does not use it |
| C-04 | The sign reversal cannot come from Pt spin current passing through Cu | no | alternative corrected; verdict and severity kept (orbital nature still inferred from resemblance) | — |
| C-09 | Two signs of opposite contribution separate spin from orbital | yes | none | — |
| E-01 | [36] supports a Cu/CoO source; [17] excludes a metallic Pt/Cu source | partly | [17] added; kept | — |
| E-03 | [17], [22] make pure Cu and metallic Cu/Pt unlikely | no | reply added; "solely" still untested for the other routes; kept Major; confidence High → Medium | — |
| E-04 | [36] saw torque from Cu/CoO without Pt | yes | none (different observable) | — |
| E-05 | [22] shows O–Cu hybridisation, which applies to any such contact | yes | none; the sentence states a CoO/Cu prediction that [22] does not contain | — |
| E-07 | [36] measured torques with Co, not MR in Pt-capped trilayers | yes | none; the sentence names torques too | — |
| F-01 | The Pt cap protects the Cu (S.I.4) | yes | none; no time or replicate data | — |
| F-02 | The MR ratio is far above CoO/Pt | yes, after correction | ratio corrected to the hysteretic term; kept | — |
| F-04 | [21] shows OMR in CoO/Cu* without Pt | partly | added; kept, since that Cu is naturally oxidised and all devices here contain Pt | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-07 rated Major although no conclusion rests on it | Minor; main problem I-4 moved to section 4 | group_B, synthesis, claims.json | B-07 | no (severity) |
| 2 | C-02 rated Major | Minor | group_C, synthesis, claims.json | C-02 | no (severity) |
| 3 | Implied R̄xx values assumed an unstated amplitude definition | restated as a 6.5-fold against 1.9-fold drop | group_C, synthesis | C-01 | no |
| 4 | C-04 listed transmitted Pt spin current as able to explain the reversal | corrected | group_C | C-04 | no |
| 5 | C-05 preprint ratio given without its definition; C-06 preprint step 18 mΩ | definition stated; 16 mΩ | group_C | C-05, C-06 | no |
| 6 | F-02 compared the sinusoidal term as if it were the magnetic signal | uses the hysteretic term | group_F | F-02 | no |
| 7 | [17] result on metallic Pt/Cu and the paper's elimination argument not weighed | added | group_E, synthesis | E-01, E-02, E-03 | no (confidence) |
| 8 | [21] no-Pt result not mentioned under F-04; measured Cu(6) value omitted under D-02 | added | group_F, group_D | F-04, D-02 | no |
| 9 | Definition of amplitudes not discussed | note added | 05_methods, 00_extraction | C-09 | no |
| 10 | C-008 unverified | preprint read, confirmed | citations.json, synthesis, run.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: published version of [21] and the text of the correction to [29] not read; preprints read for [16], [17], [21], [22], [29].
