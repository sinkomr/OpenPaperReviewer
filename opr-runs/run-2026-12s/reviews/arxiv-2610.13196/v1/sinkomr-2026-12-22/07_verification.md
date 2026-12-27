# Verification log

Done in a fresh context: yes (separate agent with the phase files, not the reasoning)
Web access: yes

## 1. Sources

No source was in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). C-004 at abstract level. C-005 was unverified before this phase; its open-access PDF was opened and gives htm ≈ 0.106 meV (2t/h ≈ 51 GHz), matching the paper's 50 GHz.

The record lookup flagged two mismatches, both explained. C-001: the arXiv record is the 2010 preprint; Crossref gives the published paper (doi:10.1063/1.3676083, 2012, vol. 100, 022106, title as cited). C-002: the record spells the first author "Graeber" (Gräber).

Quotations for C-001 to C-003 were matched in the preprint texts. The definitions of t in C-001 and C-002 were checked: in both, the splitting at zero detuning is 2t.

## 2. Numbers

Own digitization of Fig. 3B (600 dpi, 204 column medians of data points; 188 of the green curve) and own numerical code for spinless I = (e/h)∫T(f_L − f_R)dE, T = 280 mK.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, methods: centred fit | t 0.295, Γ 0.037/0.287, rms 0.16 | 0.294, 0.036/0.284, 0.166 | multi-start least squares | yes |
| C-07: shifted window | t 0.085, 0.19-0.21, 0.31; rms 0.10-0.15 | 0.086, 0.18, 0.20, 0.31; rms 0.10-0.14 | ε_avg = ±0.05, ±0.1 | yes; table row for ±0.05 omitted its best solution (t 0.086, rms 0.12) |
| C-07: range of t | 0.09-0.36 meV | 0.09-0.31 meV | 0.36 comes from V = 0.8 mV, but V_DS = 0.66 mV is stated | no; corrected |
| C-07: "reproduced only" with centred window | — | t 0.31 also at ±0.05 | as above | no; corrected |
| Centre used by the authors (new) | "not stated" | ε_avg = 0.000 | 4-parameter plus centre fit to the green curve: t 0.294, Γ 0.036/0.288, rms 0.005 nA | text now says so |
| C-07: ±10% lever arm | t 0.29-0.30 | 0.288-0.302 | detuning axis × 0.9, 1.1 | yes |
| C-06: no window (20 mV) | rms 0.46 | 0.462 | V = 20 mV | yes |
| C-04: current from Eq. 3 | 12.2 nA; half 6.1 | 12.21; 6.11 | quoted t, Γ; also analytically (2e/ħ)/2π = 2e/h | yes |
| C-03: Eq. 1 peak and width | 5.68 nA, 0.381 meV | 5.68, 0.381 | 38.74 nA/meV × 0.44·0.22²/(0.44²/4 + 2·0.22²) = 38.74 × 0.1467; √(0.44²/4 + 2·0.22²) | yes |
| C-03: prefactor e/ħ | 2π larger | confirmed | small-t limit of (e/h)∫T dE = (e/ħ)·4t²/(Γ_L+Γ_R), equal to Eq. 1 with e/ħ for Γ_L ≫ Γ_R | yes |
| C-03: alternatives | (0.27, 0.047), (0.068, 0.74) | (0.269, 0.047), (0.069, 0.737) | Γ³ − 0.581Γ + 0.027 = 0 | yes |
| D-02 | 150-174 GHz; 0.35 THz | 150-174; 352 GHz | 2t/h, 1 meV = 241.8 GHz | yes |
| D-05 | dots 105 nm, neck 30 nm, centres 180 nm | 103, 32-37, 184 nm | scale bar 188 px = 200 nm | yes |
| D-06 | half width/transition 0.13 | 0.133 | (0.04+0.28)/4 / 0.6 | yes |
| C-10 | full width 1.2 meV; HWHM 0.65-0.7 | bar 1.19; full width at half height 1.33 | pixel reading of Fig. 3C, 340 px/meV | yes |

## 3. Quotations

The claim check gave 24 exact matches, 3 matching as words only (A-01, C-10, D-03) and 1 not found (B-05). All four were compared by hand with the paper text; they are split by page breaks, captions or symbols and are verbatim and correctly located. All 28 claim texts were covered.

## 4. Consistency

No disagreement between blocks, synthesis table and claims.json was found before the changes below; claims.json was rebuilt after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | A finite-bias Landauer model is valid for Γ > kT and fits the whole curve | partly | severity Major stays; confidence High → Medium (judgement about what one fit determines) | — |
| C-07 | The cut is at the centre of the triangle separation (p. 9, Fig. 3C caption), so a symmetric window is natural, and V_DS is stated | no | answered with Fig. 3C (maxima at ±0.3 meV) and the data preferring ±0.09 meV; width rows demoted to sensitivity; Major stays | — |
| C-08 | Spinless Γ are effective values (p. 11, factor of 4); the fit fixes them | no | note added; non-uniqueness stands; Major stays | — |
| D-01 | Even the paper's other estimates are near 0.1 THz | yes | none; Major stays, since the splitting is inferred from one model-dependent cut | — |
| D-02 | Earlier values were from transport, not driven spectroscopy | yes | none (this paper's value is also from transport); Major stays | — |
| D-04 | The claim is access to the parameters, shown by the fit | yes | none; headline claim holds only as model-dependent estimates | — |
| D-05 | A graphene DQD of this size has a large dipole; the number is a cited, indicative value | partly | severity Major → Minor | p. 13 gives d with ref. 23 as a descriptive attribute; Fig. 1B dot separation (~180 nm) keeps the dipole large (about 90 nm × e), so the "large dipole" point and the outlook stand once the value is attributed correctly |
| D-06 | It is an outlook worded "could enable" and cites resonator work | partly | Major stays: a headline claim that holds only in narrower form is Major by the rubric | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Range 0.09-0.36 meV mixed in window widths that contradict the stated V_DS | 0.09-0.31 meV (0.04-0.15 THz) | group_C, 05, 06 | C-07 | no |
| 2 | Window placement presented as unknown and the published t as needing the reviewer's assumption | the plotted curve implies a centred window; t 0.31 also at ±0.05; the objection is that the choice is not argued | group_C, 05, 06 | C-05, C-07 | no |
| 3 | ±0.05 meV table row incomplete; fit values refreshed | table replaced | 05, group_C | C-05 to C-08 | no |
| 4 | The paper's factor-of-4 remark was not mentioned | added | group_C | C-04, C-08 | no |
| 5 | Severity of D-05 too high | Major → Minor; moved to section 4; issue I-4 renumbered I-3 | group_D, 06 | D-05 | no |
| 6 | Confidence of C-06 | High → Medium | group_C, 06 | C-06 | no |
| 7 | Ref. 36 unchecked | full text read; supports 50 GHz | ref_36, group_D, 06, citations.json, run.json | D-02 | no |
| 8 | C-02 did not give the common single-dot use of Γ ≪ kT; "same group" wording; PAT range paraphrase | caveat added; wording fixed | group_C, group_D | C-02, D-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 was read at abstract level only; C-001 and C-002 in preprint form. The Supplementary Material was not available, so the lead potentials the authors used are inferred from their plotted curve.
