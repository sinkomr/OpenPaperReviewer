# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Johnson et al. 2009 | abstract | could not open (full text host blocked by the network proxy) | | keep unverified; C-05 stays Cannot Evaluate |
| C-002 | Hunsche et al. 1995 | abstract | could not open (full text host blocked) | | keep unverified; C-07 stays Cannot Evaluate |
| C-010 | Li 2020, arXiv:2006.08033 | full_text | error | misattributed | listed as "Li et al."; the record has one author; corrected, argument unaffected |
| C-011 | Qu et al. 2025, ref. [36] | full_text (preprint) | not opened before this phase; now opened | | F-06 re-judged: Cannot Evaluate to Supported |

Valid: C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011 (8 sources). C-004, C-005 and C-006 were read as abstracts only.

Record lookup (`verify_citations.py`): C-007 first reported a year mismatch because the arXiv id (2014) stood for the journal version (2015); its identifier is now the DOI.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03 | 5 fs; 2 fs with FWHM | 5.3 fs; 2.2 fs | 6.58e-16 eV s / 0.125 eV; / 0.294 eV | yes |
| E-03 | absorption rises "about 40-fold between 0.275 and 0.355 eV" | 171-fold (42-fold between 0.325 and 0.355) | 513/3.00; 126/3.00 (Table S1) | no, corrected |
| B-07, C-01 | N_surf rises about 200 times | 216 | alpha/E: (1/1.52 um / 0.429) / (1/513 um / 0.275) | yes |
| C-02 | N_surf rises about 130 times to 0.355 eV, responsivity 1.5 times | 132; 1.5 | (513/3.00) x 0.275/0.355; 0.97/0.64 | yes |
| B-06 | amplitude over fluence 0.9 to 2.2 | 0.92 to 2.23 | 0.6/0.65; 8.6/3.85 (Fig. 2b re-read) | yes |
| B-06 (added) | zero-fluence slope about 0.66 and 0.75 | 0.66; 0.75 | straight line in amplitude/fluence through end points | new |
| E-02 | 0.3% of above-gap absorption; JDOS 30% | 0.28%; about 0.32 | 1.46/513; Fig. 4a | yes |
| C-03 | 0.13%, 0.75 pm | 0.127%, 0.75 pm | 4.54e-3 x 0.56 / 1.46e-4 / (0.485 eV) / 1.77e23; Eq. S27 | yes |
| C-07 | 0.04% "does not match" 0.0085% of Fig. 2b | not established | Fig. S3: residual about 2 x FFT peak (1.2e-3 against 0.62e-3); peak-to-peak at 0.485 eV about 0.03-0.04% | no, corrected |
| C-08 | about 80 times | about 85 | 5.5e-3 / 6.5e-5 (Fig. 2c) | yes |
| A-02 | envelope factors 0.63, 0.95 | 0.63, 0.95 | exp[-(2 pi 3.6e12 tau)^2 / (16 ln 2)] | yes |
| 05, Topic 1 | mid-IR pulses at least about 75 fs | about 71 to 86 fs | 2.355 x hbar / (2 x 0.0109 or 0.0090 eV) | roughly; reworded to 70-85 fs |

## 3. Quotations

All 41 claim texts were matched by `build_claims.py` against the paper's text: 38 exactly, 3 (B-04, E-01, E-09) only when numbers and symbols are ignored, 0 not found. None of the three carries a Critical or Major finding. The short quotations from pp. 4-5 and SM p. 21 behind E-03, E-08 and F-01 were read in the paper's text and are as quoted.

## 4. Consistency

`claims.json` was built from the registry and the blocks; after the changes below, verdict, severity, confidence and tier of all 41 rows of the synthesis table match it. Several Blocked-by lines named claims that were not the only reason for the failure (C-02 even named a Supported claim); they were removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Critical) | The measured absorption is for unexcited material; the lifetime comes from carrier-carrier scattering at high density; tau_coh is a dephasing time, not the thermalization time | no | answered in part; the 278 fs argument and "incompatible with the absorption edge" removed. Verdict and severity kept: one width spans very different densities, no sensitivity test or independent measurement | — |
| F-01 (Critical) | The 200-fold density contrast is firm and first-principles couplings show sign cancellation that follows the data | partly | verdict Unsupported to Partially Supported; severity Critical to Major, because a narrower form stands | p. 3 with Fig. 2c and Fig. S5b (density alone does not set the amplitude); p. 5 with Fig. 4a (selectivity can produce the turnover in the model) |
| B-06 (Major) | The paper states the deviation above about 2 mJ cm-2 and uses the low-fluence slope | partly | kept (the model fit uses these values with no uncertainty); confidence High to Medium | — |
| B-08 (Major) | The rise on crossing the gap is in the linear data of Fig. 2a, and the fall is several-fold under any fit | no | verdict raised to Supported, severity none | p. 3 with Fig. 2a (0.64 to 0.97 across the gap) and Fig. 2b (0.470 eV far below 0.429 eV) |
| C-02 (Major) | The wording is hedged; DECP alone cannot give the sub-gap to above-gap behaviour, and the paper adds the 50-fold amplitude comparison | yes, mostly | none: the sub-gap channel and the 0.470 eV control remain open, and the 50-fold comparison could not be checked | — |
| D-02 (Major) | Only "qualitative support" is claimed | yes | none: it is the only time-domain support offered | — |
| E-02 (Major) | The SM restricts the model to real transitions and fits only above 0.32 eV | partly | answered with the SM statement; kept | — |
| E-04 (Major) | The sentence concerns the model curves | yes | none: the next sentence applies it to the material | — |
| E-07 (Major) | The paper calls the phase reading tentative | yes | severity Major to Minor | p. 5, "This interpretation remains tentative"; SM p. 21 excludes the point from the fit, so E-02 does not depend on it |
| E-08 (Major) | The main text states correctly that sigma and the scale are fitted | no | severity Major to Minor | p. 5, "the broadening parameter sigma and the overall scaling factor of the prethermal force are fit to the data"; no conclusion rests on the SM sentence |
| F-02 (Major) | The works are offered only as examples from other semiconductors | yes | severity Major to Minor | p. 5, "other highly excited semiconductors"; the lifetime is derived from sigma, not from these works |
| F-05 (Major) | Two widely used models do misjudge the amplitude here | partly | verdict Unsupported to Partially Supported; severity kept | p. 3 and p. 4 with Fig. 2c |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Absorption ratio 40-fold given for 0.275-0.355 eV | 170-fold, with note that 0.355 eV is a literature value | group_E, synthesis | E-03 | no |
| 2 | A dephasing time was equated with the time the force acts | argument removed; authors' reply stated and answered | group_E, synthesis | E-03 | no |
| 3 | F-01 rated as not standing in any form | narrower form stated | group_F, synthesis | F-01 | yes |
| 4 | F-05 likewise | narrower form stated | group_F, synthesis | F-05 | yes |
| 5 | Qualitative claim faulted for fit-window values that do not change it | re-judged | group_B, synthesis | B-08 | yes |
| 6 | 0.04% called inconsistent with the figures without regard to FFT normalization | reason rewritten | group_C, synthesis | C-07 | no |
| 7 | Ref. [36] not opened | opened; record and Phase 4 note added | group_F, citations, 01, 04_references/ref_36, synthesis | F-06 | yes |
| 8 | "Li et al." for a single-author source | author corrected | citations, synthesis | E-02 | no |
| 9 | Severities of E-07, E-08, F-02 too high | Minor | group_E, group_F, synthesis | E-07, E-08, F-02 | severity only |
| 10 | Not noted: Fig. 2a includes an above-gap series; fitted scale has free sign; SM excludes sub-gap points from the fit | added | group_B, group_E, group_F, synthesis | B-05, E-02, E-05, F-01 | no |
| 11 | Mid-IR duration bound 75 fs | 70-85 fs | 05_methods | A-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (the 1.15 pm and 0.2% values, C-05) and C-002 (the 2% amplitude, C-07). Both claims are Cannot Evaluate; no Critical or Major finding rests on either.
