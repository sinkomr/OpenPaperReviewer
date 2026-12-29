# Verification log

Done in a fresh context: yes
Web access: yes (no new fetches were needed; the copies fetched in this run were re-read; nature.com was not requested again)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Author Correction to Zhong et al. 2024 | metadata | could not open | — | stays unverified; reference text now carries the first author |
| C-006 | Cheng et al. 2022 (arXiv:2203.16759v5) | full_text | error | unsupported | two statements rewritten to what the source says (A-04, B-06, methods Topic 1) |

Valid: C-001, C-002, C-003, C-004 (4 sources). Records were looked up with `verify_citations.py`: five matched; C-005 differed only in the first author missing from the reference text. Quotations for C-001 to C-004 were matched against the fetched abstracts and text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | about 14× and 10× | 14×, 10× | 27.4/2; 7.9/0.8 (Fig. 2G, H viewed) | yes |
| B-10 | about 50× delay, 125–180× EDP | 44–54×, 125–180× | 2×10⁻⁸/4.5×10⁻¹⁰, 3.5×10⁻⁸/6.5×10⁻¹⁰; 10⁻²¹/8×10⁻²⁴, 8×10⁻²²/4.5×10⁻²⁴ (Fig. 2J viewed) | yes |
| E-03 | about 5× | 5×; 880× over the single CNT point | 1500/300; 1500/1.7 | yes |
| E-05 | gain ≈23 at 0.2 V | ≈23 (Fig. 3H); 25–40 (Fig. 3G slope) | pixel positions on a 1200 dpi render: ΔV_out/ΔV_in of the steep section | yes |
| E-15, I-1 | 26 MHz from 2.6 MHz; stage delay "≈20–40 ns" | 26 MHz; 38–54 ns | 2×5×2.6; 1/26.3 MHz, 1/18.4 MHz | delay range was wrong, fixed |
| A-04, I-8 | RchW ≈0.06 MΩ·µm at 0.7 µm, contacts about half | 0.06–0.10; contacts 40–55 % | slope (1.79−0.21)/18 = 0.088; 0.088×0.7 = 0.061; 0.21−0.088×1.3 = 0.096; 0.07/(0.07+0.061…0.096) | single value was too narrow, fixed |
| E-01 | gm/I_D ≈4.6 V⁻¹, ≈500 mV/dec | 4.6; 500 | 2.5 µS / (36 nA/µm × 15 µm); ln10/4.6 | yes |
| E-07 | ≈1 µW | 1.1 µW | 0.54 µA × 2 V | yes |
| E-16 | about 100× | ≈130× | 4×10⁻⁸/3×10⁻¹⁰ (Fig. 3N viewed) | yes |
| E-09 | yield 92.9–98.2 % | same | 208/224; 220/224 | yes |
| D-08 | over 20× | 21× and 206× | 536/26; 536/2.6 | yes |
| A-09 | 143 µm² per transistor | 143 | 10⁸/7×10⁵ | yes |

Figure readings behind Major findings were checked on the panels: Figs. 2B, 2E, 2F, 2G–I, 2J, 2K, 3D–F, 3G–H, 3J–M, 3N, 4G–J. They agree with the values used, apart from the items above.

## 3. Quotations

All 53 claim texts were matched against the paper's layout text with `build_claims.py`: 43 exact, 10 as words only (A-06, B-01, B-03, B-04, B-06, B-07, B-08, D-01, D-03, D-10; the extraction drops µ and κ), none missing. One was not verbatim: B-01 gave the transconductance as "22 S m-1" where the paper prints "22 µS µm-1"; fixed in the registry and block.

## 4. Consistency

Before the corrections `build_claims.py` reported no mismatch among blocks, registry and `claims.json`. `claims.json` was rebuilt after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-15 (was Critical) | The paper defines the RFID threshold as a stage-switching frequency above 13.56 MHz, says "stage-delay frequencies", and prints f_o beside the switching frequency. A narrower form of the headline therefore stands. | partly: E-14 was Supported, but E-15 was rated as if nothing survived | verdict Unsupported → Partially Supported; severity Critical → Major; confidence High → Medium | p. 2 and p. 6 (definition of the threshold), Fig. 3L, N: the stage delay is below the carrier period at 4 V and above, so the headline survives as a stage-delay statement. The passages do not answer that nothing operates at 13.56 MHz; that remains in I-1 |
| A-04 | TLM shows contact resistance cut far more than channel resistance | yes (A-05 Supported) | none; contact share restated as 40–55 % | — |
| B-05 | The margin over prior work is still an order of magnitude | yes | none: both ratios are about 3× too high and are the stated measure of the advance | — |
| B-06 | The I_D trace is smooth below the I_G spikes, and the caption says the value is averaged over a decade | yes (confidence Medium; only the lowest decade) | none | — |
| B-10 (was Major) | EDP does improve by over 100×; delay by 50× still supports the speed and energy conclusions | no | severity Major → Minor | Fig. 2J and p. 5 ("high speed, and unprecedented energy efficiency"): both conclusions stand with 50× in delay |
| C-01 | Fig. 2K shows survival of 50 % cycling | yes | none | — |
| D-05 | All 16 devices are shown, so the best values are transparent | yes | none: the abstract writes maxima as floors and no strain test exists | — |
| D-06 | The stack is that of the strained transistors | yes | none | — |
| D-09 | At similar channel length the value is within a few times the plotted flexible CNT points | yes | none: f_max is about 0.1 GHz and the requirement is undefined | — |
| E-01 | Gain does rise towards low current | yes | none; the bias currents (30–60 nA/µm) also lie above where Fig. 2F already reaches 500 mV/dec (another device, lower V_DS, so indicative only) | — |
| E-03 | Against the stretchable CNT point the factor is near three orders | yes | none: the claim says previous intrinsically stretchable devices | — |
| E-05 | Another device may give gain above 60 | yes | none; the cited Fig. 3G curve itself gives 25–40 | — |
| E-06 | 200 mV operation is shown and the 110 mV data may be supplementary | yes | none: no supplement is supplied | — |
| E-07 | Data may be in supplementary material | yes (limits) | none | — |
| E-08 | Strain data for transistors imply circuit tolerance | yes | none: no circuit data | — |
| E-16 | This work is faster than several flexible CNT points at similar V_DD | yes | none: the claim is parity with the state of the art | — |
| F-01 | Stage delays are RF-relevant, so ICs reach RF | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-15 rated Critical although a narrower form stands | re-rated; synthesis Section 3 reorganised, no Critical finding | group_E, synthesis | E-15 | yes |
| 2 | B-10 severity | Major → Minor; moved from I-6 to Section 4 | group_B, synthesis | B-10 | severity only |
| 3 | Stage delay given as 20–40 ns | 38–54 ns | group_E | E-15 | with 1 |
| 4 | A-04 extrapolation assumed zero intercept | range given | group_A, synthesis | A-04 | no |
| 5 | C-006 cited for rules in words it does not use | statements rewritten | group_A, group_B, 05_methods, citations | A-04, B-06 | no |
| 6 | B-01 quotation not verbatim | unit fixed | registry, group_B | B-01 | no |
| 7 | C-005 reference lacked first author | added | citations | A-07, B-05 | no |
| 8 | Added checks: Fig. 3G slope; five stages and 'Lch10' label in Fig. 3J | recorded | group_D, group_E, 00_extraction, synthesis | E-05, E-14, D-08 | no |
| 9 | After Phase 7 returned, the main agent re-read the Fig. 3J label from the embedded 200 ppi image: it is too blurred to show whether it has decimal points, so 'indicates 10 µm devices' was not supported | statement removed; channel length recorded as unstated | group_D, 00_extraction | D-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-006 is still cited, only for what it says.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (content of the Author Correction to [15]). The review states only that the correction exists and that it was not read; it could bear on A-07 (Cannot Evaluate) and on the [C-001] figure in B-05, which also rests on the paper's own Fig. 2G, H.
