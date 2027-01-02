# Verification log

Done in a fresh context: yes (a separate agent with the phase files and outputs, not the reasoning behind them; same model)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Liu et al. 2017, APL ([22]) | full text (preprint) | error | unsupported | The review called its maskless aligner a "laser writer"; wording patched (A-06, ref_22). Verdicts unaffected. |
| C-009 | Middleton et al. 2024 ([21]) | full text (preprint) | error | unsupported | The review said it states no scatter; it reports a spread of about 20 %. Patched (A-03, ref_21, synthesis). Verdict unaffected. |
| C-011 | Albert et al. 2024 ([20]) | none | could not open | — | Entry added; stays unverified. |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010 (8 sources).

Record lookup: 10 of 11 identifiers matched (C-010's title, which contains markup in the registry, was compared by hand). C-007 is not in the registries queried; its record was confirmed through the Zenodo API.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | Eq. (1) has √2σ | √2σ | page image of p.2; [22] has the same form, with σ from a fit to spacings | yes |
| A-01 | Monte Carlo 90, 86, 83 % at printed limits; 95 % with 2σ | 90.1, 85.8, 83.3 %; 94.8, 94.9, 94.9 % | own script, 400 draws, independent Gaussian errors, one octave, λmin 8e-5 | yes |
| A-02 | 3.5e-4, 1.4e-4, 4.8e-5 printed; 2.4e-4, 9.7e-5, 3.4e-5 corrected | 3.46e-4, 1.38e-4, 4.78e-5; 2.44e-4, 9.73e-5, 3.38e-5 | solve P0 = 0.95; ratio √2 | yes |
| C-08 | 4.9e-5 from KDE FWHM | 4.89e-5 | FWHM 8.15 linewidths / 5e4 / 2.355 / √2 | yes |
| C-08 | std 1.8e-4; IQR 7.9e-5, 1.05e-4 | 1.79e-4; 7.86e-5, 1.05e-4 (spacings < 2e-3) | std(λ)/√2; IQR/1.349/√2; all 505 lower-band spacings are below 2e-3 | yes |
| C-09 | 3950, 3200, 2300, 1300 | 3944, 3218, 2308, 1256 | largest N with P0 > 0.95 | yes (rounded) |
| C-11 | −1.0 to −1.5 dB ± 1.6–1.8 (50 kHz) | same | rerun of the reviewer's script; added 1 MHz streams: −1.4 to +0.2 ± 1.3–1.8 dB | yes |
| C-02 | 782, 962; 761, 960 at Ql 4.4e4 | same | own script on the mapping file | yes |
| C-04 | 1.11e-2, 3.54e-4, mean −8.4e-4 | same | rerun | yes |
| C-10 | 601 and 823; 4.37±1.83, 4.41±1.63 (e4) | same | rerun | yes |
| D-02 | 4.49e-3, 1.09e-3 | same | rerun | yes |
| D-10 | 7.3e-3, 3.9e-3 per GHz | same | rerun | yes |

## 3. Quotations

All 36 claim texts were matched by script: 29 exact, 3 as words only (B-03, C-10, D-02), 4 not found (C-06, C-08, C-09, D-05). The seven were compared by eye with the text layer and agree apart from line breaks, hyphenation and symbols. D-01 joins two passages with an ellipsis; its first fragment is from the Fig. 6 caption, so the location was corrected. The source quotations of C-001 to C-010 (C-009 replaced) were checked against the source texts or the Zenodo record; [18] contains no factor of 4000 (it gives more than 1,000 detectors per network over two octaves).

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis table was updated for C-08; no other difference was found by the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Eq. (1) is that of [22], and measured yields do not use it. | yes: the paper's own definition of σ (Sec. II A) is one resonator, [22] fits spacings; I-1 says the measured yields are unaffected | none; Major kept because the error carries into the quoted reach per octave | — |
| A-02 | Fig. 1 is illustrative; the qualitative need for trimming only gets stronger. | partly (strongest reading) | none; Major kept with A-01. A judgement: a reader weighting only the abstract and conclusions could rate it Minor | — |
| C-08 | The text says the width is from a KDE and is a lower limit, and names finger-pair jumps as correctable. | no | verdict lowered from Contradicted to Partially Supported; Major kept | Sec. III A, p.7 ("The width is obtained with a kernel density estimate (KDE)") and Fig. 4 caption: the core width is disclosed and reproducible; the std(λ) label and the use as the array's floor still are not supported |
| C-09 | It is a conditional one-sentence outlook, absent from abstract and conclusions. | yes (I-2) | none; with the paper's own 4.9e-5 the corrected formula already gives about 3200, so "nearly 4000" does not stand as written. Major is a judgement | — |
| C-11 | Device D is listed in the deposit as noise before and after trimming, so it shows the process adds no noise. | no | answered with evidence: chip LT402chip1 is not the trimmed array, the paper does not mention it, its trim is undocumented, and the resolution is a few dB; Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [21] said to give no scatter value | reports about 20 % spread | group_A, ref_21, synthesis, citations | A-03 | no |
| 2 | [22] said to use a laser writer | maskless aligner, type not stated | group_A, ref_22, citations | A-06 | no |
| 3 | C-08 verdict stronger than the paper's disclosure allows | Partially Supported | group_C, synthesis | C-08 | yes |
| 4 | Noise recomputed only at 50 kHz; deposit's 1 MHz streams and README not reported | added | group_C, synthesis, citations | C-11 | no |
| 5 | [20] cited without a table entry | C-011 added | citations, synthesis | A-03 | no |
| 6 | D-01 location incomplete | Fig. 6 caption added | registry | D-01 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the two erroneous statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [20] (C-011), one of three references for the upper end of the literature scatter range (A-03, Minor). Its absence changes no verdict.
