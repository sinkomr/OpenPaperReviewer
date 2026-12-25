# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py` on C-001 to C-010: 8 records match; C-008 lookup failed (HTTP 429), then title and abstract agreed in the OpenAlex record. C-006's title was compared by hand (match). C-001 and C-002 gave HTTP 403 at the publisher; their abstracts, and those of C-005, C-006, C-008 and C-010, were re-read from OpenAlex and the recorded quotations are there. C-003 (lifetime convention, 40 GHz limit, 30 mK widths), C-004 and C-007 were checked in the downloaded full texts.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Ref. 40, Damon and Eshbach 1961 | none | could not open (not attempted) | none | added, unverified; E-06 rests on the textbook limit |
| C-013 | Ref. 53, Clogston 1955 | none | could not open (not attempted) | none | added, unverified; D-09 confidence already Low |
| C-014 | Ref. 54, Seiden 1964 | none | could not open (not attempted) | none | added, unverified |

Valid: C-001, C-003 to C-008, C-010 (8 sources), each for the statement its note describes. C-002 was opened (abstract) but does not give the 2 mT value and stays unverified. C-011 (EuS listing) is recorded as removed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-04: 30 mK widths, 66.7-67.7 GHz (Fig. S1b, re-read at 1500 dpi) | 6.8, 7.0, 7.4, 5.45 mT | 6.7, 7.1, 7.35, 5.43 (a second point near 5.67) | log-axis reading | yes |
| I-2, C-02: 20 GHz widths | 24, 28, 35 mT | 24.0, 27.7, 31.2 (750 mK), 34.6 | log-axis reading | yes; 750 mK added |
| C-02 | 45 % rise | 46 % | 35/24 | yes |
| D-03 | 1.1e-3; 1.5e-3 | 1.12e-3; 1.52e-3 | 27.82 x 0.00545/(2 x 67.7); 27.82 x 0.0074/(2 x 67.5) | yes |
| D-04 | 158 MHz, 2 ns; 1.5 ns | 157.7 MHz, 2.02 ns; 1.49 ns | df/dB = 27.82 x 5.05/(2 x 2.428) = 28.9 GHz/T; 1/(pi df) | yes |
| D-10 | 1.2e-3, 5.6 mT | 1.16e-3, 5.67 mT | 27.82 x 0.002/48; 2 x alpha x 68/27.82 | 5.6 corrected to 5.7 |
| E-04 | 15-22 times | 15-21 | 0.214 + 0.15 = 0.36 mT at 70 GHz; 5.5/0.36, 7.8/0.36 | yes, within reading |
| D-05 | n = 0.21 | 0.207 | 1/(exp(1.76) - 1) | yes |
| A-05 | 91 % | 0.909 | 997/1097 | yes |
| B-05 | +1.0 % | 1.010 | 1108/1097 | yes |
| E-03 | 24 mT | 24.2 | 2 x 5.4e-3 x 66/29.4 T | yes |
| B-03 | +19 % at 67.5 GHz | 19 % | 6.5/5.45 | yes |

Also re-read: Fig. 2a FiM-FM step at 1.8 K (A-04, Contradicted): two branches about 4.4 mT apart, confirmed. Fig. S1a at 10 K, 20 GHz (C-11): 0.500 and 0.545 T, confirmed.

## 3. Quotations

All 50 claim texts were matched against `paper.txt` by script: 46 exact. A-04, C-08, D-05 and D-09 were not matched because of line-break hyphenation; checked by eye against the page renders, verbatim. One paper quotation in the C-02 block was elided and is now quoted in full.

## 4. Consistency

No verdict or severity differed between blocks, synthesis table and `claims.json` (rebuilt by script). Confidence changed for E-01 and E-03 in both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | p. 5 and the summary say the low-frequency width rises and limit temperature independence to high frequencies | partly | answered: the abstract sentence drops the limit, so the stated-limitation rule does not apply to it; narrower form stands, Major | — |
| C-04 | 5.45 mT is a measured value, repeated at other temperatures, and p. 5 states a scatter of about 1 mT | no | answered: the spread near 67 GHz is about 2 mT and the headline carries none; Major kept | — |
| D-03 | A Gilbert term adds at every frequency, so the smallest width is a valid bound | no | answered: valid only if that point is not biased low; 2 mT step in 0.2 GHz and untested correction; Major kept, Medium confidence | — |
| D-04 | The lifetime is stated at the measured point with its convention named | partly | answered with C-04; Major kept | — |
| D-10 | f- and T-independence is the signature of inhomogeneity; weak spin-orbit coupling predicts little intrinsic damping | yes (D-08, D-10) | none; a Gilbert slope of 1e-3 is within the scatter, and the expectation is not a measurement | — |
| E-01 | p. 5 says the bulk data are at low field, where the film is several times broader | yes | answered: the abstract omits it; also 2 mT is well below 5.5 mT; Major kept | — |
| E-07 | "Promising" is a hedged outlook; class members share the 4f7, L = 0 basis; the summary says "candidate" for EuSe | partly | kept Major under the rubric's headline rule (narrower form stands); a close call, since no measured result changes | — |

No severity or verdict was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 750 mK widths at low frequency omitted, although plotted in Fig. S1b | added | group_C, synthesis | C-02 | no |
| 2 | Paper's stated 1 mT scatter and the minimum-width reply not addressed | added | group_C, group_D, synthesis | C-04, D-03 | no |
| 3 | C-05 check overstated the overlap below 750 mK | exceptions noted | group_C | C-05 | no |
| 4 | D-10 basis listed an unverified source it does not rest on | removed from basis | group_D, claims.json | D-10 | no |
| 5 | 5.6 mT arithmetic | 5.7 mT | group_D, synthesis | D-10 | no |
| 6 | High confidence with an outside source read only as abstract | Medium | group_E, synthesis | E-01, E-03 | no |
| 7 | E-07 block gave 1-2 ns lifetime | 1.5-2 ns | group_E | E-07 | no |
| 8 | C-007 and C-008 cited for practice standards they do not state | reworded as judgement | methods | none | no |
| 9 | Refs. 40, 53, 54 and the EuS listing missing from the citations table | added C-011 to C-014 | citations.json, synthesis, triage, group_D, group_E | D-09, E-06 | no |

Final sweep: no source is marked as an error. The dropped listing (C-011) is used for no finding.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (the 2 mT bulk value, quoted from the paper in E-01 and D-10; no verdict depends on its accuracy); C-012 (E-06, surface-wave estimate); C-013 and C-014 (D-09, slow-relaxer theory, Low confidence). From C-001 only the 6 mT width and anisotropy constants are confirmed, not the bulk range, g or purification results.
