# Verification log

Done in a fresh context: yes
Web access: yes

Web access was used for the record lookups. Source texts were read from the PDFs downloaded earlier in this run, by searching them for the quoted statements.

## 1. Sources

No source has the result error or could not open. Record lookup: five records match; C-002 differed only in year (arXiv record 2025; the reference text carried the paper's "Phys. Rev. Applied 25, 044050 (2026)"). The DOI the paper gives for Ref. [17], 10.1103/xnk6-5jqr, returned no registry record again. The reference text of C-002 now names the arXiv record, and its note keeps the journal citation as unconfirmed.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

## 2. Numbers

The embedded Fig. 2(a) and 2(b) images (3704×900, PDF page 3, stored upside down) were extracted again and the checks re-implemented with numpy and PIL: darkness = 1 − luminance, box-averaged to 500×1022 and 100×1005, mapped linearly onto the colour bars (20–40 kHz and 10–20 kHz).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, Topic 2 | upper 0.72, lower 0.24, ρ = −0.69 | 0.73, 0.24, −0.69 | Otsu on band means | yes |
| B-04, Topic 2 | S.2–S.6: ρ = −0.33, 100 switches, 0.52, 3.9 s | −0.333, 100, 0.524, 3.89 s | re-implemented | yes; but 0.52 is the upper state here and the paper's upper state (state 1) is 0.48 |
| B-04 | without subtraction ρ = −0.79 | −0.792; upper fraction 0.82; 4.4 s | same, no baseline | yes |
| B-02, B-03 | direct count 0.95 s | 1.3–1.8 s | thresholded band means | no; corrected |
| B-02, B-03 | HMM 3.0 s | 3.05 s unsmoothed, 4.5 s smoothed | 500 EM iterations | yes for unsmoothed; range widened |
| B-03 (new) | effect of baseline on τsw | hysteresis 3.9 / 4.4 / 4.2 s; HMM 3.0 / 3.3 / 3.3 s | median / none / 10th percentile | the subtraction does not materially change τsw |
| C-02 | D = 2.7, 1.15, 0.96, 0.56 at λ = 0.15–0.8 | 2.67, 1.13, 0.96, 0.56; 0.48 at 1.5 | Viterbi on Fig. 2(b), OU fit to 100 s | yes; "no plateau" holds only up to 0.8 |
| C-04 | D′ = 3.5×10⁻³, ratio 270 (Weeden 340) | 3.47×10⁻³, 268 (346) | σ² = 4D²t = 2D′t over 1 h | yes |
| C-04 | 2Dτc ≈ 60 MHz² | 59.5 | 2 × 0.93 × 32 | yes |
| C-05 | factor 800–4000 | 770–3850 | (600–3000 s)/0.78 s | yes |
| B-03 | HMM upper occupancy 0.41 | 0.41 | 0.185/(0.185+0.269) | yes |
| A-02 | relative error 0.59 | 0.59 | p = e^−0.1; 1/(x·sqrt(Np/(1−p))), x = 0.1, N = 30 | yes |
| C-01 | 5 MHz r.m.s. | 5.5 MHz | sqrt(0.93 × 32) | yes |

The Fig. 2(a) colour scale is clipped at 20–40 kHz, while the paper's Fig. S3 band scores reach about 70 kHz, so the reconstruction saturates on the strong feature. It reproduces the paper's ρ and switch count, but its values remain approximate.

Figures looked at again: Figs. 2, S3, S4 (band assignment and upper-score level), S8(a) (track on the −240 MHz edge: confirmed), S9 (panel labels 0.118 and −0.002: confirmed).

## 3. Quotations

All 25 claim texts were matched against the paper's text: 25 exact. The "nominal switching time" wording (Sec. IV) and the Sec. I passage on millisecond switching were checked. Other in-block paraphrases were not matched one by one.

## 4. Consistency

After the repairs, `claims.json` was rebuilt from the blocks; no differences remain between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | "Few seconds" is the claim; 3.59 s is printed, 2.2 s is called nominal, and the baseline does not move the switching times | no | severity lowered Major → Minor | Abstract ("a few seconds"), Sec. IV ("nominal"), SM II.A (3.59 s); the reanalysis shows τsw insensitive to Eq. (S.2), so the conclusion survives |
| B-04 | The numbers are what the count returns; nothing in the main text uses them | no | severity lowered Major → Minor; verdict kept | SM II.A is the only place; Abstract and Sec. III.A state only the timescale, which does not depend on the populations |
| C-01 | An OU fit is the usual description; the Fig. 2(b) feature visits a range of frequencies | yes | none; Fig. 2(b) shows two main positions | — |
| C-02 | The paper's own λ grid gives 0.90–0.93; the review's test uses other units and a clipped image | yes, in part | none; D stays tied to the diffusion reading of C-01, and the track touches the window edge | — |
| C-04 | The paper says it converted to the same short-time convention | yes, in Topic 4 | none: the units are converted, the lags are not | — |
| C-05 | "Typically", and [9] is fixed-frequency coherence tracking; novelty rests on frequency resolution | no | severity lowered Major → Minor; verdict kept | Sec. I: fixed-frequency tracking cannot follow the defect spectrally, and earlier spectral-diffusion work was on timescales of hours; the conclusion stands once [9] is corrected |
| F-01 | The claim says "frequency-resolved", and [27] is credited with millisecond switching | no | verdict Partially Supported → Supported; Major removed | Sec. I, paragraph beginning "Switches in relaxation time"; neither [9] nor [27] maps the frequency axis |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | τsw was said to depend on the median subtraction | Reanalysis shows it does not; finding rewritten around method spread | group_B, 05, 06 | B-03 | severity only |
| 2 | 0.52 was presented as reproducing the paper's upper state | Paper's upper state is 0.48; wording fixed | group_B, 05, 06 | B-04 | severity only |
| 3 | Direct-count 0.95 s not reproduced | 1.3–1.8 s; method range 1.3–4.6 s | group_B, 05, 06 | B-02, B-03 | no |
| 4 | "Additional jumps" the paper notes are in other features | Replaced by what Fig. 2(b) shows | group_C | C-01 | no |
| 5 | "No plateau" too broad | Levels near 0.5 at large λ | group_C, 05, 06 | C-02 | no |
| 6 | C-05 rated Major | Minor | group_C, 06 | C-05 | severity only |
| 7 | F-01 narrowing already contained in the claim | Supported | group_F, 06 | F-01 | yes |
| 8 | C-002 reference carried an unconfirmed journal year | arXiv record named | citations.json, 06 | — | no |

The former issue on the telegraph analysis (B-03, B-04) left Section 3 for Section 4, with its figure.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened; all sources were read as arXiv versions. Refs. [29] and [31] and the background records of Phase 1 were not rechecked, and no finding rests on them. No new prior-work search was made for F-01.
