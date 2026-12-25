# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Zhao et al., ACS Nano (2013), preprint | full_text | error (the draft misdescribed it) | other | patched; A-09 re-judged Supported |
| C-007 | Vizner Stern et al., Science (2021) | abstract | error (over-attributed in D-04) | unsupported | statement narrowed; D-04 verdict unaffected |

Valid: C-002, C-003, C-004, C-005, C-006, C-008 (6 sources).

Record lookup: seven of eight DOIs matched; the lookup for C-003 was rate-limited and its record was taken from the publisher page read in full. C-002 carries the correction listed as C-003. Quotations of C-001 to C-006 and C-008 were matched against the downloaded texts; C-007 against the arXiv abstract. The review relies on no outside source named by the core checklist cards.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, B-03: Fig. 1a at 2.251 eV | 1.3, 1.9, 2.3, 7.1 | same | re-read on a 900 dpi render | yes |
| A-02: Fig. 1a Si Raman | 6.6 vs 9.7 to 10.3 | same | 1 − 6.6/10 = 0.34 | yes |
| A-03: Fig. 1c | 0, 0.5, 2.7, 9.5 | same | re-read | yes |
| A-05, A-06 | 3.4, 1.8, 2.2 Å; −11% | 3.42, 1.76, 2.22; −11.1% | slope/(3.76/7.8); (3/7)/(3.76/7.8) = 0.889 | yes |
| B-02, B-03 | 1.46; 4.60 | 1.462; 4.599 | 7649.51/5232.59; 2408.98/523.77 | yes |
| B-04 | state fractions (new) | 82%, 86% | 445/544; 1097/1273 | the draft's counting-effect argument does not hold; removed |
| B-06 | spacing 0.22, 0.10 meV; shift 25 to 30 meV | 0.22, 0.10; 31, 25 | 0.45 eV/2029, /4534; (3.45, 2.73 Å) × 0.09 V/nm | yes |
| D-01: Fig. 4a slope | about 0.19 | 0.19 | colour-to-value ridge tracking | yes |
| D-05: Fig. 4a, 4b lines | cross near −0.05 V/nm | same | ridge tracking | yes |
| D-07: Fig. 4c slope | 0.10 to 0.11 | 0.107 (end points) | (2.2336 − 2.2165)/0.16 | yes |
| D-03, D-08 ridge intensities | 0.9/0.25; 0.24/0.26 | 0.74/0.37; 0.38/0.40 | colour-to-value reading | same conclusion; values replaced |
| p. 11 field | 0.196 V/nm | 0.1957 | 4 V / 20.44 nm | yes |

## 3. Quotations

Claim texts were matched mechanically against the plain-text extraction: 31 exact, 1 as words only (B-01, "2.34 eV", checked by hand against p. 6), 7 not matched (A-04, B-02, B-04, B-06, C-01, E-04, E-05). Of these, B-04 and B-06 carry Major findings; both were compared by hand with the layout text of pp. 7 and 8 and are verbatim (the extraction splits words). The other five were also seen in the layout text and were not otherwise checked. Quotations in the Major blocks from S4.6 and S7 were compared with the layout text.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis table was updated for every changed claim (A-09, B-03, C-06, D-11).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Fig. 1a heights rise monotonically to 6L, and p. 2 already says weak from 3L to 5L, stronger in 6L | partly | answered: the 3L to 5L features are comparable to a field-independent 3L bump and one 6L flake carries the step; block now cites p. 2. Major kept | — |
| A-08 | The abstract only says "suggesting" | yes | none: p. 6 states the attribution firmly | — |
| A-11 | At −0.3 V/nm the 6L line is far above the Si line | yes | none: brightness stays relative and depends on field and device | — |
| B-03 | The zero-field spectra give about 4, comparable in scale to 4.6 | no | verdict changed from Unsupported to Partially Supported; Major kept | Fig. 1a (6L/4L 3.7 raw, about 4 above baseline); absorption is still set against emission (p. 8), so it is an order-of-magnitude comparison only |
| B-04 | The interlayer-dominated share and representative-state strength rise strongly; p. 8 notes populations also matter | partly | counting-effect argument removed; verdict and Major kept (no 5L, states not tied to the line) | — |
| B-06 | S4.6 says composition can change; the conclusion says "illustrates" | yes | none: the claim says the model "captures" the lengths | — |
| C-03 | Spots are identified by KPFM and PL, and the symmetric device differs under field | yes | none: the zero-field splitting is not reproduced | — |
| D-04 | Hysteresis, an abrupt step and an enlarged Pup area fit wall motion | yes | none | — |
| D-05 | The branch assignment through a crossing is self-consistent and intensity follows the switch | partly | wording corrected; Major kept: two dipole orientations and both domains in one spot are not excluded | — |
| D-11 | A uniform field cannot give a domain-dependent response | no | verdict changed from Unsupported to Partially Supported; Major kept (no zero-field difference, and the conclusion on p. 13 does not carry that limit) | S7 and Fig. S8c, S8d: the response under field depends on the domain |
| C-06 | Fig. S7c shows no contrast, and p. 10 offers thickness only as "may reflect" | no | Unsupported to Partially Supported; severity Major to Minor | Fig. S7c and p. 10: the zero-gate absence is shown; the thickness conclusion rests on Fig. 1, not on this comparison |
| E-01 | Hybridization brightening is known and the calculation supports it | yes | none: "establish" exceeds "suggesting" | — |
| E-02 | Domain-dependent emission and switching are seen | yes | none: control of energy by polarization alone is not isolated | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [31] was said not to give the 100 to 1000 factor; a figure caption gives it | A-09 Supported, High | group_A, ref_31, synthesis, methods, citations | A-09 | Unsupported/Minor to Supported |
| 2 | B-03 was rated Unsupported although Fig. 1a gives a ratio of about 4 | Partially Supported | group_B, synthesis | B-03 | yes |
| 3 | B-04 and I-2 said part of the reclassification was geometric | removed; state fractions barely change | group_B, synthesis | B-04 | no |
| 4 | C-06 rated Unsupported/Major | Partially Supported/Minor; I-6 moved to the minor points | group_C, synthesis | C-06 | yes |
| 5 | D-11 verdict ignored the narrower statement its own block established | Partially Supported, Medium | group_D, synthesis | D-11 | yes |
| 6 | D-05 and I-4 overstated the zero-field intensity and the response of the second line; D-04 said Fig. 4b ends with one line | wording and readings corrected | group_D, synthesis | D-04, D-05, E-02 | no |
| 7 | Colour readings in D-03 and D-08 not reproduced numerically | replaced by re-read values | group_D | D-03, D-08 | no |
| 8 | [22] credited with domain-wall switching from its abstract | narrowed | group_D, citations | D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. The paper's other references were checked by record only and no statement of the review rests on them.
