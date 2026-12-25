# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error. Valid: C-001 to C-012 (12 sources).

- Quotations for C-001, C-002, C-004, C-005 and C-006 were matched against the downloaded texts; C-003 was checked by eye (two-column layout breaks the match); C-007 and C-009 against the publisher pages.
- C-007: the record lookup flagged the missing first author; "T. Nishida et al." added. Its quotation was confirmed on the publisher page.
- C-008: previously record only; abstract now read through OpenAlex.
- C-010, C-011, C-012 are new entries: Refs. [8], [14] and [48] of the paper were characterized in E-05 and F-02 without an entry.
- Records: C-003 and C-006 matched on a second lookup after a rate limit; C-005 title compared by hand (markup in the registry title).
- C-001 was reopened for D-02 and E-05: its Fig. 2 plots the even average of Ic+ and Ic-, and its Fig. 3d shows TBKT a few kelvin above the 1% zero-resistance temperature.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 2ω extrema | 0.070 / 0.079 / 0.129 mV | 0.070 / 0.08 / 0.13 mV | Fig. 1d re-read; 12 T / 0 T = 1.85 | yes |
| B-04 ratio | about 70 | 74 | 5 mV / 0.068 mV; the 14 K window (230-402 µA) contains 250 µA; colour assignment of the traces agrees with the legend and the monotonic shift | yes |
| B-04 Fourier estimate | 1.8 (peak), 1.3 (rms) | 1.79, 1.27 | θs = asin(230/250) = 66.9°; Vdc = R I0 cos θs/π = 0.125 R I0; b2 = (cos 3θs/3 - cos θs)/π = -0.224 R I0 | yes |
| B-01 | "about 50 times" | 74 | as above | no, corrected to 70 |
| B-06 time average | (R I0/π) cos θ1; decay above Ic2 | same | positive minus negative conducting arcs: R I0 (cos θ1 - cos θ2)/π; for large I0 → R (Ic2² - Ic1²)/(2π I0). With a retrapping angle the voltage can step at Ic2 but does not return to zero | yes |
| B-06 R/R(30 K) at 20 K | 0.76-0.84 | 0.75-0.84 | pixel reading of Fig. 1c | yes |
| D-02 R/R(30 K) at TBKT | 0.14 (0°), 0.04 (90°) | 0.16, 0.044 | pixel reading at 14.2 K and 10.9 K | 0° corrected; synthesis now 4-16% |
| D-03 | a.c. and pulsed thresholds differ "at least 10%" | about 6-10% | 1050/960 = 1.09; with ±15 µA, 1035/975 = 1.06 | wording corrected to "about 10%" |
| C-02 weights | a2 +98, a4 -88 µA | a2 +98, a4 -80 to -90 | midpoints 840, 900-915, 645, 900-920; a4 = (I0 + I90 - I45 - I135)/4. Lower boundary alone +74/-89; upper +121/-78 | yes |
| C-03 weights | a2 +28, a4 -52 µA | a2 +29, a4 -47 to -52 | same method | yes |
| E-05 Ic pairs | 827/822, 1053/1049, 776/776 | 823/824, 1050/1049, 775/776 | marker centroids of Fig. 3d, centre 700 µA, edge 1100 µA | yes within reading error; values replaced |

## 3. Quotations

All 33 claim texts were matched against a plain text extraction: 32 exact; E-09 was checked by hand (line break at "order-parameter") and is verbatim. Other quoted phrases in the scrutiny blocks and synthesis were matched; "Eu-doped nickelate" is from the arXiv listing page, as the synthesis says.

## 4. Consistency

`claims.json` is built from the blocks and registry. The synthesis table was updated for B-03, C-06, E-04, E-05, E-07, E-08 and F-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The rectification is large, repeatable, zero-field and absent at 30 K | yes: none of this excludes fixed or remanent asymmetry | none | — |
| B-03 | The 14 K feature is suppressed: at fixed T near it the signal falls with field, and no conclusion uses the field dependence | partly | severity Major → Minor (verdict stays Contradicted: the low-temperature magnitude grows) | II.A p. 4: zero-field nonreciprocity is taken from the 0 T curve and Fig. 1e; abstract and Sec. IV do not invoke field dependence, so they stand with the sentence corrected |
| B-04 | "Under different control conditions"; frequencies differ | yes, with the matched-condition sentence of Methods B | detection-phase error added as an alternative | — |
| B-06 | This is the usual diode window, Refs. [33], [41] | yes: shape and persistence at 20 K | none | — |
| C-01 | Overlap explains the single band (II.B) | partly | kept Major: the envelopes are still assigned separate symmetries at all angles | — |
| C-02 | The twofold weight is the largest harmonic; Fig. 2e looks twofold | yes: fourfold weight is comparable and larger for the lower boundary | none; re-reading recorded | — |
| C-06 | Worded "potentially"; two bands do mean two current thresholds | no | verdict Unsupported → Partially Supported; severity stays Major | II.B p. 6 "potentially associated"; II.C opening drops the hedge, so that conclusion still needs narrowing |
| D-02 | Standard α = 3 criterion, Ref. [22]; R(T) probe current may be large | yes | none; value corrected | — |
| D-03 | Details are in Fig. S22; short pulses used | partly | S22 noted as unseen; kept: the main text gives only an operational definition | — |
| E-01 | Twofold symmetry and axis do agree | yes: stated as the narrower form | none | — |
| E-03, E-09 | Sec. III says the order is not uniquely identified and asks for theory | yes: that concerns the symmetry-breaking order, while the correspondence is asserted in the abstract and Sec. IV | none | — |
| E-04 | A "may" hypothesis, not used in any conclusion | no | severity Major → Minor | II.C p. 8 "may arise"; III p. 12 "do not uniquely identify"; abstract and Sec. IV do not assert vortex unbinding, so they stand with a caveat |
| E-05 | The sentence is conditional theory ("can allow"); Fig. 3d may show an average | partly | verdict Unsupported → Partially Supported; severity stays Major because Fig. 3e's caption and Sec. III use it to explain the high band | III p. 12 "can allow" |
| E-07 | "Current-dependent" may mean amplitude-dependent | partly | confidence High → Medium; both readings addressed | — |
| E-08 | Controls are in Sec. S5 (Ref. [40]) | no | verdict Unsupported → Cannot Evaluate; severity stays Major, since the main text alone does not show the exclusion | III p. 12, citation of Sec. S5 |
| F-02 | Presented as a concept and proposal throughout | no | severity Major → Minor | II.D "conceptual device design"; III p. 12 "proposed here"; Sec. IV claims only a rectifier, so it stands |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 said the readouts differ about 50 times | about 70 | group_B | B-01 | no |
| 2 | Resistance at TBKT for 0° read as 0.14 | 0.16 (4-16%) | group_D, synthesis | D-02 | no |
| 3 | "At least 10%" between thresholds, without the heating explanation | "about 10%", heating noted | group_D | D-03 | no |
| 4 | Second band "only near 90° and 270°" | within roughly 35° of them | group_C, synthesis | C-01 | no |
| 5 | Four-quadrant mirroring of Fig. 3d and the even average in C-001 not noted | added | group_D, group_E, synthesis, citations | D-04, E-05 | E-05 (defence pass) |
| 6 | Refs. [8], [14], [48] used without table entries; C-008 unverified; C-007 lacked author | entries added, opened | citations, synthesis, groups E, F | E-05, F-02, D-02 | no |
| 7 | Defence-pass changes of verdict, severity and confidence | as in section 5 | groups B, C, E, F, synthesis | B-03, C-06, E-04, E-05, E-07, E-08, F-02 | C-06, E-05, E-08 |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007, C-008 and C-010 to C-012 were read at abstract level only.
