# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open. C-001 to C-010 are valid (10 sources). Records were run through `verify_citations.py`: 9 match; C-003 differs only in year (record 2019 online, issue 2020). C-008 (abstract) and C-009 (article page) had been left unverified at metadata level; both were opened in this phase and are now confirmed. C-006 was also read in the passage on its London-model simulation, so its access is full text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-2 | offsets 0.58, 0.60, 0.23 MHz; 0.7 linewidth | about the same | positions re-read from Fig. 2c–e against the axis ticks; 4102.4/5030 = 0.816 MHz; 0.58/0.816 = 0.71. Shifts −40 to −26 dBm: 1.67 and 1.33 MHz | yes |
| C-01, I-1 | Ic dips at 2.2, 2.37, 2.56, 2.87, 3.09, 4.10 GHz only | same | Fig. 8 re-read | yes |
| C-03 | ratios 3.4, 2.9, 2.4 | same | 0.34/0.10, 1.44/0.50, 6.1/2.51. With Pin as generator power (+23 dB, Table 1) the same values are about 1 to 2 % of Pin | yes, but see corrections |
| B-05 | 12.5 µA | 12.5 µA | independent RSJ integration, 13.9/76.5 drive, Ω = 4.1024/96.2 | yes |
| A-01 | 0.080 µm², 33 % | same | 2.068e-15/(0.0283 × 0.9135) = 8.0e-14 m² | yes |
| B-04, §4 | dashed line at about −30.7 dBm | −30.7 dBm | Fig. 1d line at 9.2e-4 √W; squared = 8.5e-7 W | yes |
| B-06 | 1.8 µT | 1.8 µT | √(10/3.16) × 1 µT | yes |
| E-03 | 0.65/0.40 and 0.13/0.03 | same | Fig. 3d re-read at both ends | yes |
| D-01 | gaps faint, device barely visible | no | Fig. 3a enlarged: shorted end, both gaps and lower rectangles are visible | no; corrected |

## 3. Quotations

The 34 claim texts were matched against `paper_raw.txt`: 33 exact. C-08 was not matched because "self-resonances" breaks across a line; checked by hand, it is verbatim (SI 7.3, p. 13). Quoted strings in the phase files were also matched against the paper and source texts; the only misses are elisions or artefacts of the matching.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated to match; the validator reports no difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 (Partially Supported, Major) | The claim is about power coupled into the SQUID; the conversion from waveguide field is stated to be unknown | no | verdict lowered to Supported, severity removed | Sec. 2, p. 5 ("a priori unknown coupling factor"; effective current extracted by RSJ) and SI 7.3, p. 13 ("coupled into the SQUID"). The sentence claims no calibration to the sample; broadband behaviour is carried by C-01 |
| C-01 | SI 7.3 explains the dips and says no self-resonance is needed at the resonator | yes | none; stays Major | — |
| C-02 | The sentence concerns behaviour (shift, jump), which is reproduced | partly | answered in the block; stays Major, confidence High → Medium, since the weight of the offset is a judgement | — |
| C-05 (Unsupported, Major) | The shorted end is the electric node, and a flux-only model follows the data | no | verdict raised to Partially Supported, severity Major → Minor | Sec. 3, p. 6 (field distributions) and Fig. 3d, e. Magnetic pickup is supported; the untested electric part changes no headline claim |
| D-01 (Partially Supported, Major) | Fig. 3a shows the device and was recorded with Fig. 3b | no | verdict Supported, severity removed, confidence High | Fig. 3a, b, p. 9: the outlines drawn on b and c match features in a |
| D-02 | Fig. 3f is far from the resonator, where ΔIc is near zero, so it is not microwave contrast | no | answered in the block; stays Major because Meissner currents and vortices have no field test | — |
| D-03 | Sec. 4 says dV/dI detects static flux; its sharp bands are absent from ΔIc | no | answered in the block; stays Unsupported, Major | — |
| E-02 | SI 7.7 states the model's limits and recommends smaller contacts | partly | answered in the block; stays Major (screening omission is not stated in the paper) | — |
| F-02 (Unsupported, Major) | Sec. 2 attributes the floor to thermal fluctuations; the clause is incidental | no | severity Major → Minor, as for B-04; confidence High → Medium | Sec. 2, p. 5. No result or headline claim rests on the clause in Sec. 6 |
| F-03 (Partially Supported, Major) | The sentence is hedged, and the stated difference is topography | no | severity Major → Minor; confidence High → Medium | Introduction, p. 3 ("do not combine microwave detection with simultaneous topographic imaging"). That difference holds (F-01), so no conclusion changes |
| F-04 | Sec. 6 words the correlations as what the approach could do | yes | none; stays Major, because the abstract says "establish" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Topograph described as barely showing the device | Block and summary rewritten | group_D, synthesis, 05_methods, ref_32 | D-01 | yes |
| 2 | "Transmitted power cannot exceed input" ignored that Table 1 uses Pin for generator power | Contradicted → Cannot Evaluate; "mislabelled", "not physical" removed | group_C, synthesis, 05_methods | C-03 | yes |
| 3 | E-03 said the reported kink is not evident | It is visible in Fig. 3d; sentence corrected | group_E | E-03 | no |
| 4 | Outcomes of the defence pass | As in section 5 | group_A, C, D, E, F; synthesis; ref_31 | A-03, C-02, C-05, D-02, D-03, E-02, F-02, F-03 | A-03, C-05 |
| 5 | Fig. 3f strip size given as 10 × 45 µm | 10 × 50 µm | 00_extraction | — | no |
| 6 | 0 dBm supplied compared directly with a power at the sample | Converted by Table 1 losses (about −23 dBm) | group_C | C-01 | no |
| 7 | Two sources unverified | Opened and confirmed | citations.json, synthesis | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Background references of the paper were checked by record only, as Phase 1 and the limits of the review state; the review makes no statement that rests on their content.
