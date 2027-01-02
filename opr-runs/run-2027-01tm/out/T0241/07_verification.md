# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-007 (7 sources). No errors.

- The record lookup matched C-001 to C-005 and C-007. For C-005 the title comparison was made by hand (the registry title carries markup). C-006 is a DataCite DOI that the lookup does not find; title, authors, DOI and md5 were read on the Zenodo record.
- C-001 (under C-03): the passages on the lever arm from signature width and on first and second electron were reread in arXiv:cond-mat/0504325v2. Both support the review's statements.
- C-007 (under F-02): the abstract was fetched again from OpenAlex; the quoted sensitivity is there.
- C-004, C-005, C-002 and C-003: the recorded quotations were matched in the downloaded arXiv texts. In C-002 and C-003 a search for magnetic-field measurements found none, which is what F-05 states.
- The paper's references [12], [13], [22] and [24], mentioned as not opened, are not relied on by the review. The two scrutiny sentences that called them "recorded as unverified" were reworded, since they have no entry and support nothing.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 αt, trap 1 | 2.4×10⁻⁴ | 2.43×10⁻⁴ | 57.9×10⁻⁶ V/T × 4.2 T/V | yes |
| C-04 printed value | 57.9×10⁻⁶ / 4.2 | 1.38×10⁻⁵ | inverted slope; ratio 4.2² = 17.6 | yes |
| C-05 αt, trap 2 | 2.15×10⁻³ | 2.15×10⁻³ | 57.9×10⁻⁶ × 37.14 | yes |
| E-04 energy | 70 µeV; factor ≈ 6 | 70.5 µeV; 5.7 | 2.43×10⁻⁴ × 290 mV; Et = e²/(2 × 200.86 aF) = 0.40 meV | yes |
| A-04 CΣ | 486 aF | 486 aF | e / 0.33 mV | yes |
| A-04 diamond half-height | 0.20-0.35 mV | 0.20-0.35 mV | Device 1 raw maps, thresholds 0.1-0.3 | yes |
| A-05 α | 0.066-0.068 | 0.066; 0.068 | 0.33/5; 32/472 | yes |
| D-04 EC | 0.17 and 0.153 meV | 0.170; 0.153 meV | e²/(2 × 472 aF); notebook C = 472 + 0.5 × 100.4 = 522 aF | yes |
| B-01 step | 0.43-0.47 e | 0.43-0.47 | 2.2-2.4 / 5.08 mV | yes |
| B-02 line fit | −4.3 ± 0.9 T/V, 1.19 T | −4.29 ± 0.87, 1.189 T | script rerun on Fig. 1c raw data | yes |
| A-02 periods | 0.96-5.3 mV | 0.96, 3.50, 4.37, 5.32 mV | script rerun (FFT of zero-bias traces) | yes |
| D-02 offset at 5.4 T | about 5 mV | about one period | peak positions, data against stored simulation | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text: 37 exactly. F-03 was not matched because the extraction joins "magnetic-field-compatible" across a line break; checked by hand, it is verbatim. The short quotations used in the Major findings and in the changed passages were checked by reading.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the repairs. The synthesis table was updated for the four severity changes below; no verdict or confidence differed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | The abstract claims only consistency, and Sec. II B says the linearity "points to" Zeeman | in part | none (Major kept): Secs. II B-C go on to state the Zeeman effect as fact and build on it, with no independent lever arm | — |
| C-04 | A wrong number in one sentence that nothing else uses | no | severity lowered to Minor | Sec. III (energy paragraph) and Table S1: the simulation uses trap 2's αt, and β ≫ α (Sec. III) holds more strongly; every conclusion stands once the value is corrected |
| E-04 | 70 µeV is still a small part of the trap spectrum | in part | severity lowered to Minor | Sec. III: "only a limited portion of the addition spectrum is accessed" holds, since 70 µeV < 0.40 meV from Table S1's capacitances |
| C-07 | The second electron has the opposite spin, so "opposite orientation" is right; puddles can hold several electrons; \|ΔSz\| = 1/2 either way | no | severity lowered to Minor; verdict kept | Sec. III (multiple electrons) and Eq. 1: only the words "single occupation" (Sec. II B) need correcting; αt, fit and simulation are unchanged |
| E-02 | The paper says the location cannot be determined and only ranks likelihood | no | severity lowered to Minor (limitation stated by the paper) | Sec. III, first sentence; neither abstract nor summary (Sec. III, last paragraph) claims a location |
| F-02 | A half-period response shows sensitivity; the abstract calls integration a first step | yes, in I-2 | none: "sensitive" and "demonstrate their suitability" have no measurement; headline rule gives Major | — |
| F-04 | Same material and processing as TI hybrid devices; the abstract calls integration a first step | yes, in I-2 | none: "easily" is untested; headline rule gives Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 and E-04 rated Major although conclusions stand | Minor; moved to Section 4 | group_C, group_E, synthesis, claims.json | C-04, E-04 | no |
| 2 | C-07 described the sign as simply conflicting with occupation, rated Major | Reasoning now covers second-electron filling; Minor | group_C, ref_23, synthesis, claims.json | C-07 | no |
| 3 | E-02 rated Major despite the paper's stated limitation | Minor; moved to Section 4 | group_E, synthesis, claims.json | E-02 | no |
| 4 | Synthesis summary, main problems and next steps followed the old ratings | Rewritten for two Major issues | synthesis | — | no |
| 5 | Sources said to be "recorded as unverified" had no entry and are not relied on | Reworded | group_A, group_F | A-07, F-04 | no |
| 6 | C-001 `used_for` incomplete; C-006 lookup result unexplained | Completed; note added | citations.json | B-01, B-02, C-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007 was read as an abstract only.
