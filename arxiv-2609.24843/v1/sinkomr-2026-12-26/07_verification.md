# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Author Correction to ref. 32, Nat. Commun. (2024) | metadata | could not open (text not read; record matches) | — | kept as unverified; no verdict rests on it |

Valid: C-001 to C-014 (14 sources). `verify_citations.py`: 15 of 15 records match.

C-012, C-013 and C-014 were cited in the scrutiny blocks without table entries and were added after reading the passages in the copies saved from arXiv. C-015 was cited in the checklist and synthesis without an entry. For the sources under Major findings (C-002, C-003, C-004, C-008, C-010) the passages were checked against the saved full text; C-004 is a study of Bi2Se3, now said where it is used. References the paper cites that the review had described without opening them (refs. 35, 36, 38, 53-57) are now only said to be unopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 BZ area | 2.647 Å⁻² | 2.647 | (2π/3.862)² | yes |
| B-02 excess electrons, #8 | +0.11 /Fe | 0.107 | π(2×0.272² − 0.24²)/2.647 | yes |
| B-02 range, B1 kF 0.28-0.20 | 0.08-0.13 | 0.083-0.128 | same | yes |
| B-02 hole pocket needed | 0.30 Å⁻¹ | 0.301 | √0.0904 | yes |
| B-02 with one M pocket (added) | +0.02 | 0.019 | π(0.272² − 0.24²)/2.647 | new |
| B-02 B1 kF, Fig. 1i | 0.24 Å⁻¹ | 0.24 | circle radius 71 px, 296 px per Å⁻¹ | yes (extraction said 0.23; updated) |
| B-02 B1 kF, Fig. 2c | 0.24 ± 0.04 | 0.23 | fitted curve meets EF line, #8 | yes |
| B-03 as-grown count | 0.256 /Fe | 0.256 | π(0.083² + 2×0.323²)/2.647 | yes |
| D-02 parabola bottoms #4-#8 (Fig. 3b) | -14.2, -14.2, -12.5, -12.2, -13 meV | -14.3, -14.3, -12.6, -12.6, -13.3 | pixel positions | within ±1; updated |
| D-02 m* with Fig. 3e kF | 23, 20, 23, 23, 22 mₑ | 23, 20, 22, 22, 21 | 3.81 eV Å² × kF²/E0 | yes within reading |
| D-02 m* from parabolas as drawn (added) | — | 23, 23, 24, 22, 21 | kF drawn ≈0.30, 0.30, 0.28, 0.27, 0.27 | #5 differs from Fig. 3e |
| Fig. 1l dashed M curves | about -45 meV | -41 to -48 | pixel positions | yes; description corrected |
| C-01 B4 mass | 0.76 → 0.55 mₑ | 0.75 → 0.56 | 3.81 × 0.083²/0.035; 3.81 × 0.057²/0.022 | yes |
| A-06 carriers per Fe | 0.13 to 0.67 | 0.13 to 0.67 | n2D/20 × 7.46×10⁻¹⁶ cm² | yes |

## 3. Quotations

All 36 claim texts were compared with `paper_raw.txt`: 28 exact, 3 as words only (A-07, E-01, E-05) and 5 not found (A-02, B-01, B-06, F-01, F-03). The eight were then compared by hand with the surrounding text: the differences are line order, page numbers, overbars and symbols. A-07 was not verbatim (see section 6) and now differs from the text file only because the μ is a Symbol-font glyph; checked on the rendered page. The abstract copied in the extraction file had two lines out of order; corrected.

## 4. Consistency

No difference was found between blocks and synthesis before the changes. `claims.json` is built from the registry and blocks. The first build rejected a lowering of B-07 to Minor (a headline claim judged Partially Supported is Major); the lowering was withdrawn.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The claim is about low-energy bands, not compensation; calculated hole bands cross EF (p. 10), perhaps at another kz | partly | answered: those bands show the measured map is incomplete; dependence on two M pockets stated | — |
| B-07 | The paper hedges: "may facilitate" (p. 12), "possible ... channel despite their different sizes and imperfect nesting" (p. 13) | no | hedge recorded in block and synthesis; severity stays Major because the abstract says "favor" and a narrowed headline claim is Major | — |
| C-02 | "≈2 meV" comes from a fit (Fig. S10), which can beat the resolution | yes | answered with evidence: Fig. 2c ridge near Γ̅ is at about -10 meV | — |
| C-04 | Calculation puts B4 above EF (p. 6); the Hall sign changes (p. 9) | partly | answered: neither observes the pocket change; p. 9 says "likely contribute" | — |
| C-05 | The #5 point in Fig. 2d is S1, not B4 (p. 8 implies S1 was fitted up to #5) | no | wording corrected; verdict stands, as B4 above EF is not observed | — |
| D-02 | Fig. S12, unseen, carries the trend; the plotted fits change within their uncertainty | no | verdict lowered, Contradicted to Unsupported; severity stays Major | p. 9 cites Fig. S12 for the trend; the drawn parabolas of Fig. 3b give a mass about 10% lower at #8 than #4, which the data neither establish nor exclude |
| D-05 | B4 steepens (Figs. 2, S8), B1 disperses, prior work reports a lighter dxy band | yes | none | — |
| E-03 | Calculation gives the as-grown and stoichiometric band order (p. 11, Fig. S19) | yes | none (Fig. S19 unseen; no as-grown laser data) | — |
| E-04 | Seen in both polarizations, CD matches the calculated OAM, Wilson loop (pp. 11-12) | yes | none: no test of surface character | — |
| F-04 | Only "a promising platform for exploring" is claimed | yes | none: the premise (coexisting TSS) is still open | — |
| F-05 | A caption title; the text claims only a platform | no | severity lowered, Major to Minor | Abstract, last sentence, and p. 13: "a promising platform for exploring topological superconductivity". No stated conclusion rests on the title, and F-05 is not a headline claim |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The excitation current was read as "1 A"; the PDF prints 1 μA (μ lost in text extraction). The finding was false | Claim text corrected; finding removed | 00, 02, 03/A, 05, 06 | A-07 | Contradicted (Cosmetic) to Supported |
| 2 | D-02 called the paper's data inconsistent with the claim | Lowered; drawn-parabola reading and Fig. S12 reply added | 03/D, 06 | D-02, D-05 | Contradicted to Unsupported |
| 3 | The #5 point of Fig. 2d was treated as B4 plotted after B4 left | Presumably S1; reworded | 03/C, 06 | C-04, C-05 | no |
| 4 | Fig. 1l dashed curves described as fits to the measured bands | p. 7 calls them fitted eDMFT bands (the caption calls them fits to second-derivative minima); stated | 00, 03/D, 06 | D-02 | no |
| 5 | B1 intensity end point and crossing stated loosely; "between #6 and #8" | Re-read from Fig. 2c | 00, 03/C | C-03 | no |
| 6 | Luttinger excess did not say it depends on two M pockets | Sensitivity added | 03/B, 05, 06 | B-02 | no |
| 7 | F-05 rated Major | Minor | 03/F, 06 | F-05 | severity only |
| 8 | CD study's system (Bi2Se3) not named | Named | 03/E, 06, citations | E-04 | no |
| 9 | Sources cited without table entries or described unopened | C-012 to C-015 added; wording changed | 03/B, 03/F, 06, citations | B-04, F-01, F-02 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining "1 A" reading other than the notes recording the correction.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (ref. 32's Author Correction): only the statement that the correction exists. Sources were read as arXiv versions, not the published ones. Figs. S1-S22 and the Zenodo data were not available. The Zenodo DOI was not re-tried in this phase.
