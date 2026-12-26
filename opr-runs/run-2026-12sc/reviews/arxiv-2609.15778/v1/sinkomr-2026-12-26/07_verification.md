# Verification log

Done in a fresh context: yes (a separate agent with the skill, the review folder and the work folder)
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py`; quotations were matched mechanically against the copies in the work folder. No source was found in error. C-015 has no DOI or arXiv identifier and was not opened. C-014, C-016 and C-017 have matching records but were not opened. C-009 first showed a year mismatch (journal year given beside the preprint identifier); the reference text was rewritten and it now matches.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Steele and Hein 1953 | metadata | could not open | | kept as unverified; no verdict rests on it |
| C-015 | Wang et al. 2018 | none | could not open | | kept as unverified; no verdict rests on it |
| C-016 | Hulm et al. 1968 | metadata | could not open | | kept as unverified; no verdict rests on it |
| C-017 | Allen and Cohen 1969 | metadata | could not open | | kept as unverified; no verdict rests on it |

Valid: C-001 to C-013, and C-018, added in this phase (14 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, I-6: loops B, E | 0.00–0.06 period | 0.00–0.07 | independent extraction from the page images embedded in the PDF; cosine plus quadratic background, ±1.5 and ±2.5 periods, zero at the B = 0 gridline | yes |
| E-04, I-6: loops A, F | A 0.11–0.21; F 0.17–0.34 | A 0.12–0.21; F 0.17–0.34 | as above | yes |
| E-04, I-6: loop G | 0.14–0.15 and 0.27–0.29 | 0.17–0.19 and 0.31–0.32 | as above; a difference of about 0.4 mT, inside the stated ±1 mT | ranges widened |
| E-04: offsets after subtracting 1.3 mT | 0.03–0.13 | 0.03–0.13 | (1.6−1.3)/9.9; (2.5−1.3)/9.65; (2.1−1.3)/9.9 = 0.08 | yes |
| D-03 (before repair): vortex entry field | 0.19 T | 0.19 T | 1.7·π·2.07e-15/(4·(1.2e-7)²) | yes, but not relevant to current-driven entry |
| D-03: ξ from Hc2 | 52 and 80 nm; w/ξ 1.5–2.3 | same | sqrt(Φ0/(2π·0.12)); sqrt(3)Φ0/(π·1.2e-7·0.12) | yes |
| C-02: Tc ratio | 2 to 8 | 2.3 to 8 | 0.8/0.35; 0.8/0.1 | yes |
| B-01: Thouless temperature | 0.54 mK at 5 µm | 0.54 mK | D = 8.8e5·6e-9/3; ħD/(kB L²) | yes |
| B-04: normal-metal length | 0.2 and 0.5 µm | 0.21 and 0.52 µm | sqrt(ħD/(2πkB T)), 50 and 8 mK | yes |
| A-04: thickness for 2.05e20 | about 50 nm | 50 nm | 1/(e·n·0.61 Ω/T) | yes |
| B-02: lead line | 7.8 kΩ | 7.8 kΩ | 1 mV / 128 nA | yes |

## 3. Quotations

All 33 claim texts were matched against a plain text extraction: 24 exact. The other nine (A-04, A-05, B-01, C-02, C-03, D-04, E-01, E-02, E-05) were compared by hand with the layout extraction and are verbatim and correctly located. One location error outside the claim texts (C-05 block, "p. 8" for a p. 7 passage) was corrected. Fig. 4j (no dashed h/e line, 1/T axis) and the Fig. 7a arrow near 3.5 GHz were checked on the page images.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py`. After the repairs, verdicts, severities and confidences agree between blocks, synthesis table and `claims.json`: 11 Supported, 10 Partially Supported, 10 Unsupported, 2 Contradicted; 3 Critical, 10 Major, 8 Minor, 1 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | The wording is "likely", p. 7 admits no In is detected, and the other origins are eliminated | partly | none. Major was considered: it needs a narrower statement that the evidence establishes (Partially Supported), and "In is a candidate" is a possibility, not an established result. A headline claim judged Unsupported is Critical | — |
| C-05 (Critical) | pp. 4 and 7 word the layer conditionally ("could enable", "might facilitate") | partly | none, for the same reason; no layer is observed | — |
| E-06 (Critical) | pp. 6–7 say "likely"; the bulk carrier density is high | partly | answered with evidence: a sentence added to the block; rating kept, since bulk carriers existing does not show they carry the supercurrent, and the null offered does not discriminate | — |
| A-03 (Major) | The elimination arguments hold for any Tc from 100 to 350 mK | yes | none: the quantity itself is shown nowhere | — |
| C-02 (Major) | A thin proximitized layer has a lower Tc; "comparable" means order of magnitude | yes | none: the paper does not make the proximity argument, and no reported bulk value lies between 0.35 and 0.8 K in the source read | — |
| C-07 (Major) | It is stated as an inference, and p. 7 says "believed" | yes | none | — |
| D-01 (Major) | Thin dirty superconductors are generally type II | yes: the claim judged is that this behaviour indicates it | none | — |
| D-03 (was Contradicted, Major) | Vortices are driven by current, not by field, so the field-entry threshold does not apply; ξD is only a rough estimate | no | verdict lowered to Unsupported; severity Major kept | Supp. C (p. 15) gives ξD as an estimate, Fig. 3c (p. 6) implies a shorter ξ (w/ξ up to about 2.3), and p. 4 describes current-driven de-pinning. The paper's own numbers therefore do not exclude the reading; they do not establish it |
| D-04 (Major) | Plateau 4 is already noted as an exception | yes: the objection is plateau 5, which exceeds the normal resistance | none | — |
| E-04 (Major) | p. 6: the smaller loops show a maximum at zero field; the largest are excluded | yes | none: the re-fit, repeated independently, does not put the 500 nm maxima at zero | — |
| E-05 (Major) | The sentence says such loops "should" show half quanta, citing [62] | yes | none | — |
| E-07 (Major) | It is an outlook, hedged on p. 7 ("might become a platform") | yes | none: p. 2 states it without the hedge and its ingredients are unshown | — |
| E-08 (Major) | Zero need only be known to a quarter period, and the largest loops are excepted | yes | none: the symmetry argument does not fix zero at the level the 10 mT loops need | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rested on a field-entry threshold, which does not bear on current-driven vortices at zero field, and on "no room for several parallel channels", although channels cross the width and can sit along the length | Argument replaced by the regime of applicability (w much larger than ξ); C-018 added | group_D.md, 05_methods.md, 06_synthesis.md, citations.json | D-03, D-01 | D-03: Contradicted to Unsupported |
| 2 | [59] rated "Does not support", though it shows stepwise voltage features in a different regime | "Supports in part" | ref_59.md | D-03 | no |
| 3 | Loop G offsets narrower than a second extraction allows | Ranges widened; wording on the 500 nm quarter period made precise | group_E.md, 06_synthesis.md | E-04 | no |
| 4 | Eu representation omitted from the statement about In-doped SnTe | Stated that the source sets it aside | group_E.md, 06_synthesis.md | E-05 | no |
| 5 | C-009 reference mixed preprint and journal years | Rewritten | citations.json | E-05, E-06 | no |
| 6 | Wrong page in C-05 block | p. 7 | group_C.md | C-05 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 to C-017 (titanium Tc and SnTe carrier-density literature) are listed in the sources table; no verdict or synthesis statement rests on them. The paper's refs. [34], [35], [37] and [38] were not read. Published versions of the sources read as preprints were not opened. The loop offsets come from rendered figures, not raw data.
