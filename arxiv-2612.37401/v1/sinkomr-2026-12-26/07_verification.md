# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Vinogradova & Yakubov 2003 | metadata | could not open (not opened in this run; checklist benchmark only) | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-010, C-012 (6 sources).

The record lookup matched all 7 records. The quotations of C-001, C-002 and C-004 were found in the downloaded arXiv versions (the C-002 symbol was checked on the rendered page). C-012 was re-read through OpenAlex (paraphrased by the fetch tool) and supports its statement. C-003 and C-010 were not re-opened: no Critical or Major finding rests on them and Phase 4 or the citations table holds a quotation and URL. An attempt to reach the C-003 page failed because the host is not allowed by the network settings.

## 2. Numbers

The values from Figs. 4 and 5 were re-extracted from the vector graphics with new code. The theory values were recomputed with a second solver written in this phase (thick incompressible half-space with exact annular kernels, axisymmetric Reynolds equation, backward Euler with Newton iteration, cantilever included).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, peak data over curve | 1.6-2.6 | 1.61-2.55 | data maximum / interpolated plotted curve | yes |
| D-02, largest data over curve | 3.5 | 3.9 (PDMS10 1 Hz 3.8, PDMS20 1 Hz 3.9) | same, all points | no; corrected |
| D-02, fall below the curve | 0.01-0.6 | minima 0.01, 0.02, 0.10, 0.26 in 0.6-1.5 µm | same | range reworded |
| D-02, runs within a factor 1.5 | at most 4 of 32-41 | longest run 4; 34, 32, 41, 40 points | same | yes |
| D-02, window within a factor 4 (new) | — | about 0.32-0.54 µm, all four sets | same | added |
| D-02, acceleration term | order 10 % | median 4-12 %, maximum 24 % | (64/145) abs(dlnU/dln d), U inverted from curves | yes; bound added |
| D-02, cycle maxima | 1.8, 2.7, 1.3, 1.9 µN at 0.30, 0.40, 0.43, 0.57 µm | 1.89, 2.76, 1.32, 1.93 µN at 0.30, 0.40, 0.43, 0.58 µm | second solver; finer grid 1.35 µN for PDMS20 1 Hz | yes, within 5 % |
| I-1, height agreement with data | 6-26 % | 9-27 % (finer grid 22 % for PDMS20 1 Hz) | simulated / measured maximum | close; both now stated |
| I-1, where the simulation departs from data | above about 0.6 µm | data/simulation below 0.5 from about 0.4-0.65 µm | ratio by set | no; corrected |
| I-1, turnaround dependence | 1.30 vs 1.21 µN | 1.32 vs 1.21 µN | −2 and −1 µm | yes |
| Methods, constant-speed table | 0.021 … 0.877 | 0.0208 … 0.877 | second solver, two grids | yes |
| B-02, B-03 | 41.912, 18.499, 2.2235 | 41.91, 18.50, 2.2235 | 3915π³/(2048√2); 27π³/(32√2); 1305π²/(4096√2) | yes |
| E-01 | factor 1100; speeds | 1455/1.3 = 1119; 150/0.71 = 211 | ratios | yes |
| E-02, spread at kappa_n 0.1, 1, 9 | 0.13-0.25, 0.39-0.51, 0.66-0.76 | 0.13-0.25, 0.39-0.51, 0.66-0.77 | Fig. 5 markers | yes |
| E-02, PDMS20 above PDMS10 | 10-20 % | 36 %, 15 %, 7 % at 0.1, 1, 8; 5-14 % above theory at 1-9 | ratios of set means | no; corrected |
| A-02, E-02, PDMS70 against theory | three sets within 4-14 % | three within 2-12 % at kappa_n 1-9; fourth 4-17 % above | marker / second solver | no; corrected |
| E-04 | slopes 0.86-1.0, 0.54-0.96 | 0.86-1.00, 0.54-0.95 | log-log fit 0.008-0.1 | yes |
| E-06 | 0.126-0.188, 0.43-0.50, 0.70-0.77 | 0.126-0.188, 0.43-0.50, 0.73-0.77 (two sets reach 10) | Fig. 4a and inverted U | yes |
| D-03 | 0.7 at 0.4-0.6 µm; 0.1-0.2 at 0.1-0.2 µm | 0.5-1.0; 0.04-0.36 | data / curve | no; corrected |
| D-01, factor-2 window | from about 0.3 µm | from 0.3-0.45 µm | data / curve | no; corrected |
| A-02 | ±0.25 at kappa_n = 1 | 0.55 × 0.45 = 0.25 | (1 − 0.45) × 0.45 | yes |
| A-03 | kappa_n 0.01 near 0.8 µm; 20 nm | d = 0.83 µm; 0.98 × 20/830 = 0.024 | (ηUR^1.5/(Gκ))^0.4 | yes |

Not recomputed: the cantilever-compliance effect for the PDMS70 probe (under 1.5 %) and the statement that grid refinement changes the table by less than 0.1 % (the two grids used here differ by up to 0.4 %). No Major finding rests on either.

The figure `figures/theory_comparison.png` was inspected. Panel (b) shows the 1 Hz sets only, as its caption says, and shows the simulation departing from the data above about 0.4-0.5 µm, which the text had placed at 0.6 µm. The text was corrected. Some tick labels in panel (b) overlap; the figure was not redrawn.

## 3. Quotations

All 27 claim texts were matched against the paper's text by `build_claims.py`: 24 exact; A-02, A-04 and B-04 were checked by hand and are verbatim apart from symbol extraction. The registry text of D-02 did not match the sentence its block judged and was replaced by the abstract sentence.

## 4. Consistency

Verdicts, severities and confidence agree between the scrutiny blocks, the synthesis table and `claims.json`, which was built from the blocks. The only mismatch found was the D-02 claim text (above).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (was Critical, Contradicted) | A parameter-free formula matches the size of the retraction force near its maximum on a five-decade plot; §4.2 already says retraction agreement is "restricted to a narrower range"; the headline sentence holds for approach. | partly: the block gave an order-of-magnitude reading but the rating said no narrower form stood | verdict lowered to Partially Supported; severity lowered to Major; confidence lowered to Medium | Fig. 4b, p. 7: all four sets lie within a factor of 4 of the curve at about 0.32-0.54 µm. §4.2, p. 7 already narrows the retraction statement. The abstract sentence survives for approach (Fig. 4a, D-01), and the retraction maximum (D-04) and the approach collapse (E-02) do not depend on it. The objection is not fully answered: the abstract and §5 still say "both directions", so it is not Minor. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 rated as having no narrower form, though one is supported | Partially Supported, Major, Medium; synthesis summary, main problem, tables and next steps rewritten | group_D.md, 06_synthesis.md, claims.json | D-02 | yes |
| 2 | D-02 registry text differed from the sentence judged | abstract sentence used | 02_claims_registry.md, claims.json | D-02 | — |
| 3 | Where the simulation departs from the data; "what theory predicts" overstated | from about 0.4-0.65 µm; wording limited to the rise and maximum | group_D.md, 05_methods.md, 06_synthesis.md | D-02 | no |
| 4 | Largest data/curve ratio, lower ratios, acceleration-term bound | corrected | group_D.md, 06_synthesis.md | D-02 | no |
| 5 | Approach ratios and window; velocity agreement | corrected | group_D.md | D-01, D-03, D-06 | no |
| 6 | PDMS20 and PDMS70 offsets in Fig. 5 | corrected | group_A.md, group_E.md, 05_methods.md, 06_synthesis.md | A-02, E-02 | no |
| 7 | Height agreement of the simulation | second solver's range added | 05_methods.md, 06_synthesis.md | D-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was so marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Vinogradova & Yakubov 2003), used only as the benchmark of checklist item P-21, which is marked as unverified judgement.
