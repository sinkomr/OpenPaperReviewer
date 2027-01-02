# Verification log

Done in a fresh context: yes
Web access: yes (record lookups with `verify_citations.py`; sources were read in the copies downloaded earlier in this run)

## 1. Sources

No source has a result of error or could not open.

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). Each recorded quotation was found mechanically in the downloaded copy. Record lookup: 10 matches. The first run reported two mismatches, both from the form of the reference text (C-007 gave the journal year with an arXiv identifier; C-011 did not start with the first author); both references were reworded. For C-004, Fig. 3d of the published PDF was also read.

The access levels and versions are those in `citations.json`. Refs. [59], [60] and the paper's refs. [1-4, 24, 25] are mentioned only as what the paper cites; no finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08, Fig. 2r, D2 backward | −1 from +5 to about −1.8 mT; 0 from −1.8 to −2.7 | −1 down to −1.8; 0 from about −2.0 to −2.6; +1 below −2.8 | 600 dpi crop, 88.5 px/mT | yes |
| B-08, windows "1.5-2.5 mT away between branches" | 1.5-2.5 mT | windows −2.7 to −1.8 and −0.7 to +1.9 mT; do not overlap | same crop | no, reworded |
| B-08, ED Fig. 4 | spots 3, 5, 6 have one branch ±1 at 0 mT | yes; spot 3 forward and spot 4 forward also step away from +1 just at 0 mT | 900 dpi crop | yes, extended |
| B-08, D1 in ED Fig. 7 (not used before) | — | forward sweep σ+ up to about +1 mT; window +1 to +3.5 | 600 dpi crop | added |
| B-04 range | 0.7-10 mT | about 0.3-10 mT | ED Fig. 4 spot 3 (about 0.3); Fig. 3b1 and ED Fig. 5 (up to 10) | no, corrected |
| C-03, probe power from pulse energy and fluence | about 70 nW against 200 nW stated | 60 nW; 69 nW | 1.5×10⁻¹³ J × 4×10⁵ s⁻¹; 22 µJ cm⁻² × π(0.5 µm)² × 4×10⁵ s⁻¹ | yes |
| C-03, "about 2× higher" than 100 nW | 2× | 0.6-2× | 60-200 nW / 100 nW | no, corrected |
| C-03, 10 s probe fluence and ratio | 4×10²⁰ cm⁻², 400× | 4×10²⁰; 400× the stated 10¹⁸, about 2× the corrected 2×10²⁰ | 4×10⁶ pulses × 10¹⁴; 1.8×10¹⁹ cm⁻² s⁻¹ × 10 s | no: the ratio used a threshold the review itself calls 100× low; corrected |
| C-03, threshold flux | about 2×10¹⁹ cm⁻² s⁻¹ | 1.8×10¹⁹ | 100 nW / [π(1 µm)² × 1.79×10⁻¹⁹ J] | yes |
| D-03, Zeeman energy at 5 mT | about 1 µeV (0.3-3) | 0.96 µeV (0.29-2.9) | (1/3)·g·µB·B, g = 10 (3-30), µB = 57.9 µeV/T | yes |
| D-03, field for 1 meV | about 1 T | about 5 T at g = 10 | 1000 µeV / (3.33 × 57.9 µeV/T) | no, corrected |
| D-02, D-05, E-02, ED Fig. 14 | PVP − NP at λ = 1 about −4 ± 2 meV; FTI edges 0.65, 0.4-0.45, 0.35, <0.15 | as stated (edges 0.65, 0.51, 0.45, 0.43, 0.41, 0.35, 0.11 at 3.4-4.0°) | 400 dpi page | yes |
| E-02, HF intervalley coherence 0.5-0.95 | 0.5-0.95 | as stated (plot to 0.8; lower limit from Methods 8.3.7) | ED Fig. 14f, p. 26 | yes |
| B-05, ⟨Sz⟩ of (−1, −1/3) | 0.5 | 0.5 | (1 − 1/3)/(4/3) | yes |
| A-04, ED Fig. 2g-l (not read before) | "saturation is not shown" | amplitude about 0.6, 0.95, 0.94/0.77 (13 ps) and 0.3, 0.6, 0.73/0.55 (1.2 ns) at 7, 21, 42 µJ cm⁻² | pixel colours mapped to the colour bar | no, corrected |
| Cosmetic: ED Fig. 12g axis label | reads E_PVP − E_NP | reads E_FVP − E_NP, as the caption says | 600 dpi crop | no, removed |
| A-01: twist-angle formula | "garbled in text extraction only" | printed θ = √(8n/(√3a₀²)), dimensionally wrong | 300 dpi crop of p. 12 | no, corrected |

## 3. Quotations

All 30 claim texts were matched with `build_claims.py`: 15 exact, 10 as words only, 5 not found (A-01, B-04, C-07, D-02, E-01). The five were compared by hand with the extracted text; their words are the paper's and the differences are symbols, formula layout and line breaks. The ten words-only matches differ only in symbols and numbers set in mathematical type; those of the Major findings agree with the page text. One location was wrong: the Methods 4 sentence on linear growth is on p. 14, not p. 15. Quotations from the paper elsewhere in the blocks were not all matched separately.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; `build_claims.py` reports no problems. The synthesis table was updated for every changed verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The maps at 21 and 42 µJ cm⁻² have similar amplitude, so the data support saturation | no | verdict Contradicted → Partially Supported; severity Major → Minor; confidence High → Medium | ED Fig. 2g-l; ED Fig. 7g-r reproduces the CD pattern without the pump assumption, so no conclusion depends on the missing curve |
| B-02 | Static reflectance gives finite, nearly equal spectra in both helicities | partly | answered with evidence; confidence High → Medium. Also removed intervalley coherence from the list of alternatives to equal populations, since it has equal populations | — |
| B-04 | "~2-6 mT" is approximate, and ED Fig. 5 states up to 10 mT | yes | none; headline quantity must be restated, so Major stands | — |
| B-05 | Only one helicity responds for −1.3 < ν < −1; no second transition up to 6 T | yes | none | — |
| B-06 | The same method sees weak slopes at 6 K and 3.3° | no | answered in the block; verdict and severity stand | — |
| B-08 | Fig. 2i shows the window around zero; a magnet remanence shifts the loop | partly | answered with evidence (non-overlapping windows; ED Fig. 7) | — |
| C-01 | Static CD, delay independence and pump-fluence independence rule out a light effect | partly | answered: none of these varies the probe | — |
| C-03 | Each pump pulse resets the state; only part of the probe is resonant | partly | answered; arithmetic corrected | — |
| C-06 | Gate maps at 0 and −6 mT cover all correlated fillings, and ν = −2 was swept | no | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium | Fig. 1c-h; ED Figs. 3a-l, 10: the comparison tests the behaviour at its own field scale; further sweeps are an optional control |
| C-07 | The 4.0° and 3.3° devices show no window | yes | none; one device per angle with large spot-to-spot variation | — |
| D-02 | Methods state the finite-size limits | yes | none: the abstract calls the sector energies FTI versus PVP | — |
| D-03 | Near degeneracy lets a small field tip the balance | no | answered in the block; severity stands | — |
| E-01 | [16] studies 3.7° and finds an FTI there with screening | partly | answered with [16] Fig. 3d (FTI at 3.5-3.8°, not 3.9°) | — |
| E-02 | The claim says only "consistent with", and the paper calls for transport and imaging | no | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium | Abstract; p. 11: the claim as written asserts consistency, and no measurement is incompatible with an FTI |
| E-03 | "Candidate" is hedged | partly | none: "with TRS" still needs narrowing (B-02, B-08) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said saturation is not shown; ED Fig. 2g-l suggests it | Block, methods and synthesis rewritten | group_A, 05, 06 | A-04 | yes |
| 2 | C-06 lowered for a missing optional control | Supported; removed from Major finding I-6 | group_C, 05, 06 | C-06 | yes |
| 3 | E-02 narrowed although the claim is only consistency | Supported; I-8 rebuilt on E-01 and E-03 | group_E, 06 | E-02 | yes |
| 4 | C-03 power ratio and 400× figure inconsistent with the review's own corrections | 0.6-2×; about 2× the corrected fluence; broadband caveat added | group_C, 05, 06 | C-03 | no |
| 5 | Field for 1 meV given as 1 T | 5 T | group_D | D-03 | no |
| 6 | D2 window separation misstated; ED Fig. 7 zero-field polarization in D1 missed | Reworded and added | group_B, 06 | B-08, E-03 | no |
| 7 | Switching range 0.7-10 mT | 0.3-10 mT | group_B, 06 | B-04 | no |
| 8 | "Optical signal absent" although static reflectance has signal | "Transient signal"; static defence added | group_B, 06 | B-02, B-06 | no (B-02 confidence) |
| 9 | ED Fig. 12g label reported as wrong; it is correct | Removed | 06 | none | no |
| 10 | Twist-angle formula called an extraction artefact; the printed formula is wrong | Corrected and listed as cosmetic | group_A, 06 | A-01 | no |
| 11 | D-05 did not mention that the Fig. 4c caption calls the whole region well-formed | Added | group_D | D-05 | no |
| 12 | E-01 and C-01 missed relevant evidence ([16] Fig. 3d; ED Fig. 2g-l) | Added | group_C, group_E, ref_16 | C-01, E-01 | no |
| 13 | Methods 4 page; two reference strings; verification line "partial" with all sources confirmed | p. 14; reworded; "all" | group_A, group_C, citations.json, 06, run.json | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all (published versions not opened where `citations.json` notes a preprint).
Sources still unverified and the statements that rest on them: none. The 100 nW the paper attributes to [27] was not found in the preprint of [27]; the review uses it only as the paper's own figure.
