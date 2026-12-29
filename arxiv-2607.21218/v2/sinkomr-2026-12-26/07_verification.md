# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run in this phase; source texts read from the copies downloaded in this run)

## 1. Sources

No citation was found with a wrong record. `verify_citations.py`: 11 of 11 records matched before C-012 was added; C-012 (arXiv:2604.06959) was then looked up on its own and also matched. All supporting quotations were matched mechanically against the source texts.

Errors were in how sources were described or left out, not in the records:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Y. Wang et al. | full_text | error | unsupported (described as non-magnetic or "electronic" edge states; the source reports spin-polarized ones) | E-05 and I-2 rewritten |
| C-008 | Kezilebieke et al. | full_text | source valid; review omitted that it reports Shiba bands inside CrBr3 islands | other | D-03, D-06, I-2, methods amended; quote replaced |
| C-009 | Heinrich et al. | full_text | recorded quotation was about tip resolution, not the statement it supports | other | quote replaced |
| C-002 | Amini et al. | full_text | valid; its 0.17 ΓK value was presented as "measured", without the later conflicting reading | other | C-01, C-03 re-judged |

C-001 (Jiang et al.): the description "one image per thickness, no Fourier transform, no bias stated, moiré dominates, preprint" was checked against Supplementary Part I-5 and Fig. S6 and holds. The quoted sentence is verbatim. The 2q modulation could not be confirmed by eye from the panels.

C-002 bias statement: verbatim and on HOPG, not "graphite" in general. Its supplementary bias analysis was not read.

Valid: C-001 to C-007, C-010, C-012 (and C-002, C-008, C-009 after the changes above).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 lattice constant from Fig. 1b | 4.40 Å | 4.40 Å | FFT of the embedded panel: row spacing 0.380–0.383 nm in three directions, bar 236 px = 4 nm; a = 2d/√3 | yes |
| A-02 bar implied by 3.91 Å | 3.55 nm | 3.55 nm | 4 × 3.91/4.40 | yes |
| A-01 moiré period | 28.6 Å | 28.6 Å | 3.91 × 3.44/0.47; Fig. 2c line spacing about 2.95 nm | yes |
| I-5 lattice mismatch | 14 % | 13.7 % | 3.91/3.44 | yes |
| C-03 Fig. 1d minimum | 0.42 ΓK | 0.42 ΓK | pixel position between Γ and K | yes |
| C-04 E(K), E(M) | 15, 12 meV | 15.4, 12 meV | pixel reading of Fig. 1e | yes |
| E-01 Fig. 3b peaks | SS ±0.82, ±1.45; FM ±1.07; SC ±1.14 Δ | SS ±0.82, ±1.45; FM −1.09/+1.05; SC −1.16/+1.12 | pixel positions, 137 px per Δ | yes |
| E-07 Fig. 3f middle section | flat, ±0.6 mV | no zero-bias maximum | column average over 1.25–2.45 nm, luminance 65–80 between −0.6 and +0.6 mV | yes |
| E-08 Fig. 3g extent | 0–7.7 nm | about 0.3–7.7 nm | tick spacing 188 px/nm on an enlarged crop | corrected |
| E-08 moiré period and Fig. 3f length | 2.9 nm, 3.7 nm | 2.9–3.0 nm, 3.7 nm | Fig. 2c line spacing; Fig. 3f axis | yes |
| C-01, C-03 spin-resolved wavevector (new) | 0.33 ΓK | 0.33 ΓK | (1/1.76 nm)/(2/(3 × 0.388 nm)) = 0.33; (1/1.74)/(2/(3 × 0.39)) = 0.34; Amini reading (1/3.56)/(2/(3 × 0.385)) = 0.16 | — |

Fig. 2c (new check): a rough periodicity fit of the conduction-band intensity along the line finds the moiré period (about 3 nm, the smooth variation seen by eye) and no clear second period. It was not used to set a limit.

Not recomputed: the D-01 fit statistics (R², gap width), a Minor finding.

## 3. Quotations

All 32 claim texts were matched with `build_claims.py --paper`: 28 exact, 3 as words only (A-01, C-03, C-05: subscripts and symbols), 1 not found (E-03). E-03 and the three others were checked by hand; they differ only by line, page and hyphenation breaks. Page locations of the headline claims were checked page by page.

## 4. Consistency

`build_claims.py` reported no disagreement between blocks and `claims.json` at the end. The synthesis table was updated for B-03, B-05, C-01, C-03, E-07 and E-08.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | Images at three biases and spectra from −2 to 2 V (Fig. 2c) show no stripes | no: Fig. 2c was not considered | verdict lowered in strength of criticism: Cannot Evaluate → Partially Supported; severity Major kept | Fig. 2c, p. 3: the narrower statement is established for the data shown; "any bias" over the film is not |
| B-05 (Critical) | Fig. 2c crosses the conduction band, where stripes should show, and has only the moiré period | no | answered: one line, one direction, no Fourier analysis or amplitude limit; confidence High → Medium; synthesis wording "rests on images at 0.1 and 1 V" corrected | — |
| C-04 (Major) | The method (generalized Bloch theorem) is described and E(q) shown | partly | none; reply noted in the block | — |
| C-05 (Critical) | p. 2 offers RKKY only as a rationalization, and NbSe2's ferromagnetic susceptibility is published | partly | answered: the Discussion states it as fact and no narrower mechanism is shown | — |
| D-06 (Critical) | The claim says only "supports"; the FM model is closer than the spiral one | yes (E-01) | none; contrary literature on interior bands added | — |
| E-01 (Major) | The paper claims only that FM is "more in-line" | yes | none | — |
| E-04 (Major) | Fig. S2 and two panels show the edges | yes: S2 unavailable, one long edge shown | none | — |
| E-05 (Critical) | A spiral would break threefold symmetry; equal long edges exclude it | partly | answered: C-011 gives equivalent edges from termination in a sample taken to be spiral-ordered | — |
| E-07 (was Major) | Spectra are in Fig. S3; nothing central rests on them | no | severity lowered Major → Minor | Discussion, p. 5: uses edge symmetry and spatial variation (E-05, E-06), not zero-bias peaks, so every conclusion stands with a caveat |
| E-08 (was Unsupported, Major) | The text claims support for several states modulated over the period, which Fig. 3g shows | partly | verdict lowered Unsupported → Partially Supported; severity Major → Minor | Results, p. 5, and Fig. 3g: qualitative agreement holds; no headline claim depends on a quantitative match |
| F-01 (Critical) | Three independent lines agree | yes | none | — |
| F-03 (Major) | YSR states are spin-averaged but sensitive to the state | yes | none | — |
| F-04 (Critical) | Follows from F-01 | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Stripe argument ignored Fig. 2c, which is a measurement across the conduction band | added and weighed | group_B, group_F, 05_methods, 06_synthesis, registry | B-03, B-05 | B-03: Cannot Evaluate → Partially Supported; B-05 confidence High → Medium |
| 2 | "Measured monolayer wavevectors are different (0.17 ΓK)": spin-resolved studies give about 0.33 ΓK, near the calculated 0.4 ΓK | C-03 rewritten; C-012 added | group_C, citations, 06_synthesis, ref_13 | C-03 | Partially Supported/Minor → Supported |
| 3 | Closeness to the ferromagnetic transition on graphite treated as established | disagreement stated | group_C, 05_methods, 06_synthesis | C-01, C-04 | C-01: Supported → Partially Supported, Minor |
| 4 | Spin-polarized edge states (C-011) called non-magnetic | rewritten | group_E, 06_synthesis | E-05 | no |
| 5 | "Ferromagnetic CrBr3 islands leave the interior gap unchanged" omitted a contrary report (C-008) | both reported | group_D, 05_methods, 06_synthesis, citations | D-03, D-06 | no |
| 6 | E-07 severity too high | lowered | group_E, 06_synthesis | E-07 | severity Major → Minor |
| 7 | E-08 judged as if quantitative agreement were claimed; extent of Fig. 3g misread as from 0 | rewritten | group_E, 06_synthesis | E-08 | Unsupported/Major → Partially Supported/Minor |
| 8 | "Graphite" for Amini's bias result (HOPG) | specified | group_B, 05_methods, 06_synthesis | B-05 | no |
| 9 | C-009 quotation did not support its statement | replaced | citations | F-02 | no |
| 10 | Citation verification recorded as partial although every source relied on was opened | set to all | run.json, 06_synthesis | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source in the way marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits that remain: published versions of C-001 to C-005, C-007 to C-010 and C-012 were not opened; C-001 is not peer reviewed; the supplementary material of the paper under review and of C-002 was not read; figure readings are from embedded images.
