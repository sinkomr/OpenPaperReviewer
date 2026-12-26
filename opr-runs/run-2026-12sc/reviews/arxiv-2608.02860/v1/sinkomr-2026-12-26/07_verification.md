# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Zhu et al. 2021 | metadata | could not open (record only) | — | keep; only its record and correction notice are used |
| C-007 | EBEX Collaboration 2018 | metadata | could not open (record only) | — | keep; only its record is used |
| C-008 | AMD datasheet DS926 | none | could not open | — | keep as unverified; no statement rests on it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records looked up with `verify_citations.py` (5 matches); quoted and attributed statements compared with the text of the arXiv copies. For C-002, a search of the preprint found no mention of CORDIC. The record check of 22 paper references was repeated: 21 matches, 1 form difference; the Zhu correction notice was confirmed through Crossref.

C-006 to C-008 were missing from the citations table and were added. On the completed table the lookup gives 6 matches, 1 mismatch (C-007, the author-name form noted above) and 1 entry without an identifier (C-008).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | −144.1 dBm/Hz | −144.1 | 5 − 56.2 − 10 log10(1.966e9) = 5 − 56.2 − 92.9 | yes |
| D-04 | −119 dBc/Hz | −119.1 | −144.1 − (−25); also −149.2 − (−30) | yes |
| D-08 | −99.4 dBc/Hz | −99.4 | 10^−14.41 + 10^−15.17 = −143.4 dBm/Hz; + 44 | yes |
| D-11 | τ ≈ 90 µs; ≥ 64 dB at 1 µs | 89 µs; 64 dB | 10^(−25/20) = 0.056 = 2π·100·τ; −20 log10(2π·100·1e-6) | yes |
| E-01 | LNA −112; unexplained ≥ 0.7e-11 | −112.1; 0.73e-11 | kT(4.5 K) = −192.1 dBm/Hz; 2.88e-11 − 1.15e-11 − 1.0e-11 | yes |
| E-03 | −105.2 to −105.8 | −105.2, −105.8 | 5.89e-11 − 2.88e-11; 5.89e-11 − 3.24e-11 (45–51 % of total) | yes |
| D-07 | 12.3 and 10.5 dB | same | 115.0 − 102.7; 125.5 − 115.0 | yes |
| E-06 | −97.3 | −97.3 | power sum of −100 and −100.6 | yes |
| A-02 | 0.7 % at 20 Hz | 0.66 % | exp(−(π·20·0.089/1.5)²/(4 ln 2)) | yes |
| B-09 | 20.5 ms | 20.5 | 10/488 | yes |
| D-05 | −107.7 | −107.7 | −151.7 + 44 | yes |

Figure values behind Major findings were re-read at 400 dpi (Fig. 9) and agree; the Fig. 6 line reads 0.253 GHz.

## 3. Quotations

All 38 claim texts were matched against the paper text. Twelve were flagged by `build_claims.py` (numbers or symbols, page breaks, hyphenation); a second match on an unwrapped extraction and a look at the lines showed them verbatim, the remaining differences being a running page header, a line-end hyphen or an apostrophe form. No claim was mislocated; the location of B-02 was worded more precisely (the Abstract states a design).

## 4. Consistency

`claims.json` was built from the blocks; verdict, severity and confidence in the synthesis table were updated to match. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | the abstract claims a design; firmware is dual-channel; channels are independent | no | answered with evidence: §5 says "demonstrated" and no two-channel data exist | — |
| B-06 | a design range, with no noise claim at high LO | no | answered with evidence: only the LO's range is given; confidence High → Medium | — |
| D-02 | loss before the ADC pins would make −149.2 right there | partly | severity lowered Major → Minor; confidence High → Medium | §4.1 (margin to the requirement holds at −119) and §4.2, Fig. 8 (measured −102.7 does not depend on the value): every conclusion stands after correction |
| D-11 | hedged attribution; the measured floor is what matters | no | severity lowered Major → Minor | §4.3 and Fig. 8 give the floor independently of its cause; neither the abstract nor §5 uses the attribution |
| D-12 | cleaning is stated in the body and routine | partly | answered; severity kept, as the abstract omits it; confidence High → Medium | — |
| E-01 | the gap is within the precision of the power estimate | no | answered with evidence | — |
| E-03 | on resonance exceeds off resonance by at least about 3 dB, more in the signal band; the 1000-tone limit is stated | partly | severity lowered Major → Minor | §2 (band to about 20 Hz), Fig. 9 left, §4.4 (1000-tone caveat): readout conclusions survive with the margin stated |
| F-01 | capacity scales by adding independent channels and boards | no | answered; severity kept; confidence High → Medium | — |
| F-03 | KidPy is named as open source | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 rated Major without answering the reference-plane reply | reply added; Minor, Medium confidence; D-04 shown to give −119 in either plane | group_D, synthesis, methods | D-02, D-04 | no |
| 2 | D-11 rated Major though no conclusion rests on it | Minor | group_D, synthesis | D-11 | no |
| 3 | E-03 rated Major without weighing the margin in the signal band | Minor | group_E, synthesis | E-03 | no |
| 4 | E-04 and F-01 listed E-03 as blocking, though they fail on their own grounds | blocker removed | group_E, group_F | E-04, F-01 | no |
| 5 | F-02 called the 14 dB margin that of "the readout"; it is IF loopback | 14 dB and 11.5 dB both stated | group_F | F-02 | no |
| 6 | E-05 did not say SKIPR is a different array from the one the 10 dB refers to | stated | group_E | E-05 | no |
| 7 | three sources absent from the citations table | added as C-006 to C-008 | citations, synthesis | none | no |
| 8 | main problems did not reflect the above | main problems rewritten; four Major items | synthesis | several | no |

Final sweep: no source was found in error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 and C-007 (record-level statements about two of the paper's references); C-008 (none; the datasheet comparison was not made).
