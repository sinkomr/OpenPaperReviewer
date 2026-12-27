# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Jadaun et al., PNAS 117, 11878 | full_text | error | other | patched: the quotation was the published abstract's wording but the URL was the preprint, which words it differently; URL now the published full text (PMC), which was searched: no mention of Heusler |
| C-010 | Liu et al., Appl. Phys. Rev. 9, 021402 | full_text | error | other | patched: quotation made verbatim ("sufficiently-thick") |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-011, C-012 (10 sources). The script matched all 12 records (title compared by eye where it could not). Abstracts for C-002, C-003, C-004, C-007, C-008, C-011 and C-012 were re-fetched from OpenAlex and hold the recorded quotations. The passages of C-001, C-006, C-009 and C-010 used by Critical and Major findings were re-read in the downloaded full texts. Every outside source found in phases 1 to 6 has a table entry; the publisher notices on [24] and [26] are recorded as notices and no statement rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 | slope zero at 5.3 nm; positive over 88 % of 6 nm | 5.29 nm; 88 % | z* = ts ln[(ts+tr)/ts] = 1.61 ln(43.01/1.61); z*/6 | yes |
| E-02, I-1 | upper minus lower half +0.23, +0.20, +0.12, -0.02 A | +0.23, +0.20, +0.11, -0.02 | Eq. (3) numerically, c0 = 0.64 A, ts = 1.61, tr = 41.4 nm | yes |
| E-02 | c(t) - c(0) > 0 at 3-20 nm | 0.50, 0.54, 0.50, 0.39 A | c0 (1 - e^(-t/ts)) e^(-t/tr) | yes |
| E-01 | fit with paper's lengths c0 = 0.64, c_inf = 5.73 A; best ts = 1.15, tr = 67 nm | same with the Phase 3 readings; 1.30, 59 nm, c0 0.68, c_inf 5.66 with readings changed by 0.001-0.003 A | least squares on Eq. (4) | yes; the spread supports "weakly fixed" |
| C-04 | 0.331 at 20 nm; -0.040 at 3 nm | 0.3312; -0.0402 | 0.01657 x 20; 2e Ms t chi / hbar; -0.01339 x 3 | yes |
| C-05, I-3 | -0.0134, 0.0110, 0.0092, 0.0166 /nm | same | 2e Ms chi / hbar | yes |
| C-01 | H_k = 26 kOe; M_x/M = 0.077; 22 uV | 26.1; 0.077; 22 uV | 2 x 3.9e6 / 299; 2/26.1; 1.7/0.077 | yes |
| B-06 | 65, 17, 38, 17 % | 64, 17, 38, 17 % | loop height over full AHE step, Fig. 2b,c | yes |
| D-01 | +36, -27, -8 % | +36, -27, -8 % | 264/194, 268/367, 269/293 | yes |

## 3. Quotations

All 46 claim texts were matched against `paper_raw.txt` by `build_claims.py`: 46 exact, 0 not found. One text (C-01) stopped mid-sentence before "extracted using [37]:" and was completed in the registry, block and tables.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | "Gradient" means the slope at the film's top, which does change sign (Eq. (5) at z = t) | yes, in the block | answered with evidence: endpoint relation of C-001 added; verdict and severity kept | — |
| E-03 | The calculated SHC keeps its sign, so conversion by symmetry breaking must cause the reversal | yes, Alternatives | none | — |
| E-04 | The sign changes with c: negative at 6.06 A, positive at 6.16-6.21 A | no | answered in the block; kept | — |
| E-05 | The 3 nm film is still about 5 % elongated and nearest the substrate; the polarity reversal is real | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Critical to Major), confidence High to Medium | Figs. 2c-e and 3c, p. 5 and p. 7: the reversal between 3 nm and thicker films is shown, so the claim survives without "strongly strained" |
| E-06 | Thickness tunes sign and size, whatever the mechanism | yes, Strongest reading | none: the headline is control by strain and symmetry, which is not shown | — |
| A-05, A-06 | c elongation is measured and the wording is "can" and "indicating" | yes | none | — |
| C-01, C-03 | Fits are linear and signs agree with switching | yes | none | — |
| C-06, C-07 | xi grows with thickness, as a volume torque would | yes | none | — |
| C-09 | S3 holds the DMI test; the sign reversal is seen directly in the damping-like field | no | severity lowered (Major to Minor) | Fig. 3c,d, p. 7: H_DL changes sign with thickness in the low-field harmonic measurement, so the reversal does not rest on the DMI test |
| C-11 | S5 supplies the direct test of composition gradients | yes, C-12 | none: the thickness argument alone still does not exclude them | — |
| C-12 | S5 holds the reversed-gradient films | yes | none: the control against composition, a live alternative to E-03, is not in the supplied paper | — |
| C-14 | Fig. 2c shows no switching at 40 nm | yes, B-02 | none | — |
| D-04 | Fig. 4b shows the trend directly | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 was Contradicted and Critical although the polarity reversal it states is established (B-03) | Partially Supported, Major, Medium; narrower statement given | group_E, synthesis, claims.json | E-05 | yes |
| 2 | C-09 severity higher than the severity tests support | Minor | group_C, synthesis, claims.json | C-09 | no (severity only) |
| 3 | C-01 claim text cut mid-sentence | completed | registry, group_C, synthesis, claims.json | C-01 | no |
| 4 | Two source quotations not verbatim for the URL given | see section 1 | citations.json | D-07, C-07 | no |
| 5 | E-04 did not state the authors' best reply | added | group_E | E-04 | no |
| 6 | E-02 lacked a literature check on the surface-slope reading | added, from C-001 Eq. (3) | group_E, citations.json | E-02 | no |
| 7 | Ref. [33] title error, found in Phase 1, missing from the synthesis | added | synthesis | — | no |
| 8 | Citation verification recorded as partial although all 12 sources are confirmed | set to all | synthesis, run.json | — | no |

Final sweep: the two source errors were quotation errors, patched in place; no source was removed and no statement in any phase file depends on the old wording.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Statements marked as recalled (GaAs lattice constant, usual direction of strain relaxation) are not outside sources and stay marked as recalled.
