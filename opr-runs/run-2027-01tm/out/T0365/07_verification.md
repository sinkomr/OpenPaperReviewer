# Verification log

Done in a fresh context: yes
Web access: yes (source texts were the copies saved in earlier phases; record lookups were run live)

## 1. Sources

No source resulted in "error" or "could not open".

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources).

Record lookup: seven entries matched. C-009 reported a year mismatch because its identifier was the arXiv preprint (2020) and the reference is the journal article (2021); the journal DOI matches and now identifies the entry. Each quotation was matched against the saved source text (C-009 by a line search, its copy carrying line numbers). Published versions were not opened except C-007; preprints were read. C-005 rests on the absence of Bi4I4 from the preprint.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-1: centre separations (meV) | 210, 193, 138, 145, 144, 249 | same | x_CB − x_VB from Supp. Table 1, x=0.25 valence taken as −229 | yes |
| B-02: mean width at 62% | 129 | 128.9 | (117.7 + 140.0)/2 | yes |
| B-02: edge gap at 62% | 15.8 (stated by paper 17) | 15.8 | 144.6 − 128.85 | yes |
| B-02: zone length along (001) normal | 0.33 Å⁻¹ | 0.327 | 2π/(20.1 Å × sin 107°) | yes |
| C-02: edge-to-edge surface values (meV) | −12 to 7 | −11.8 to 7.05 | (x_c − w_c/2) − (x_v + w_v/2), Supp. Table 2 | range yes; "no such trend" was wrong at Γ-bar |
| C-03: Z/Γ gap ratio at 0.62 | 0.88 | 0.876 | 14.8/16.9 | yes |
| Methods Topic 3: 4kT at 77 K | 27 meV | 26.5 | 4 × 6.64 | yes |
| D-04: ribbon branches (figure) | −46 to −44 meV | about −46 to −43 | read from Supp. Fig. 7h | corrected |
| D-04: surface gap and offset | 10.2 meV; about 40 meV | same | Supp. Fig. 7d,f, gap near −7 meV against −45 | yes |
| B-06: DFT minimum gap | 10.7 meV | same | read from Fig. R14 | yes |

## 3. Quotations

All 26 claim texts were matched against the paper's text: 25 exactly. B-01 was checked by hand (the overlines on M and Γ defeat the match) and is verbatim. Quotations used in Critical or Major findings (the Z4 = 3 sentence, the supplement's "can not be directly correlated" and "hint") are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for D-06; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The edge definition is stated openly; centres also narrow from 210 to about 140 meV; Fig. 4d has error bars | partly | answered with evidence; Major kept because the dip and closing built on the definition go beyond the stated caveat | — |
| B-03 | The claim says "possible"; DFT and surface spectra support an inversion | yes | none | — |
| B-06 | "Around 0.73" agrees with the DFT minimum at 0.75 and the surface change between 0.62 and 0.8 | yes | none | — |
| C-03 | The same second derivative resolves two crossings at Γ-bar and one at Z-bar; DFT agrees | partly | answered with evidence: Z-bar raw EDCs are a single broad hump (Supp. Figs. 9e, 10e); the weaker argument from the Γ-bar gap size was replaced | — |
| C-04 | Surface change and DFT agree | yes | none | — |
| D-02 | Parities (Supp. Fig. 7b,c) and a single cone (Supp. Figs. 7e, 11) are the usual evidence | yes (ordered cell; C-03 limits) | none | — |
| D-03 | p. 5: inversions at M unchanged, ribbon calculation, α-As precedent | yes | none | — |
| D-04 | Ribbon and slab may use different energy references; branches connect across panel h's own gap | partly | answered with evidence | — |
| D-06 | Ref. [21], in the paper's list, finds α trivial and β weak; Fig. 4d allows "NI or WTI" | partly | verdict changed from Unsupported to Partially Supported, confidence High to Medium; Major kept, because the dispute over α is nowhere stated | Introduction reference [21] (source C-001): the labels have published support, so they are not without basis |
| E-01 | Fig. 4d hedges the end member; spectra change with x | yes | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review said gaps carry no uncertainties; Fig. 4d draws error bars | Said what is drawn and what is not explained | 00, 03 B and C, 05, 06 | B-02, C-01, C-02 | no |
| 2 | Synthesis said fitted peak positions show no minimum; they are lowest at 50% | "No dip at 62% and no approach to zero"; figure caption reworded | 06 | B-02, B-03 | no |
| 3 | Edge-to-edge surface values said to show no trend; they fall at Γ-bar | Corrected | 03 C | C-02 | no |
| 4 | C-03 argued from the Γ-bar gap size without meeting the resolved Γ-bar pair | Argument rebuilt on Z-bar linewidth | 03 C, 06 | C-03 | no |
| 5 | Ribbon branch energies slightly misstated; panel h's own gap not mentioned | Corrected | 03 D, 06 | D-04 | no |
| 6 | D-06 judged as if no source supported the labels | Re-judged | 03 D, 04 ref 39, 06, claims.json | D-06 | yes |
| 7 | Missed: x=0 points in Fig. 4d disagree with Supp. Table 2 | Added | 03 C, 06 | C-01 | no |
| 8 | C-009 identified by preprint; C-005 quotation was only a title | Journal DOI; substantive quotation | citations.json, 04 ref 39 | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. References of the paper that the review does not rely on were not read.
