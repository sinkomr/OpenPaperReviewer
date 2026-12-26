# Verification log

Done in a fresh context: yes
Web access: yes (publisher hosts partly blocked by the network policy; OpenAlex and OSTI reached; no block was worked around)

## 1. Sources

All records were looked up by identifier. Abstracts were fetched again from OpenAlex and the recorded quotations compared with them (C-014 against the OSTI record; C-006 agrees apart from mark-up).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Paparazzo, REELM | abstract | error | misattributed | first page 221 → 219; argument unchanged |
| C-017 | Mukherjee et al., ECCI | abstract | error | misattributed | title was wrongly shortened; recorded title restored |
| C-019 | Hinz and Raether | metadata | could not open | — | stays unverified |
| C-020 | Rosenblad et al. | abstract exists, on Si epitaxy; entry left at metadata | could not open for the claim | — | stays unverified |
| C-021 | Marchionna et al. | metadata | could not open | — | stays unverified |
| C-022 | Powell and Jablonski 2002 | metadata | could not open | — | stays unverified |
| C-024 | French and King (added) | metadata | could not open | — | unverified |
| C-025 | Vos et al. (added) | metadata | could not open | — | unverified |

Valid: C-001 to C-013, C-016, C-018, C-023 (16 sources). C-023 was added in this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-1: dislocation density per area | 0.09 µm⁻² | 0.09 | 9×10⁶ cm⁻² / 10⁸ | yes |
| B-05: area-averaged change, r = 20 and 100 nm | 0.01 %, 0.3 % | 0.011 %, 0.28 % | 0.09πr² | yes |
| B-05: radius for 10 % and 3 % | 0.6, 0.3 µm | 0.59, 0.33 µm | √(f/0.09π) | yes |
| G-01: dislocations per area | 40–150 | 37–149 | areas 414, 988, 1650 µm² × 0.09 | yes ("about") |
| B-04: predicted contrast | 29, 22, 10 % | 29.5, 21.8, 9.8 % | r = exp(5.41 Å/IMFP), IMFP 8.9, 12.2, 27.4 Å; (r−1)/(r+1) | yes |
| C-01: strain tilt at 100 nm | 6×10⁻⁴ rad | 6.4×10⁻⁴ | 0.4 nm / (2π×100 nm) | yes |
| C-01: wavelength, (004) Bragg angle at 190 eV | 0.89 Å, 18° | 0.89 Å, 18.3° | 12.26/√190; asin(λ/(2×1.4145 Å)) | yes |
| Fig. 2 maxima, disl/ref (B-03, I-1) | 9–15 % | 9–16 % | ZLP 1.09, 1.12, 1.10; plasmon 1.12, 1.16, 1.09 (read from image) | corrected |
| A-03: ratios from LMM and MVV | 0.28/0.11, 0.19/0.09; 5.0/2.0, 2.0/0.9 | same | (C/0.165, O/0.338) / (Ge/0.140) | yes |
| A-06: thickness with cos θ; expected LMM rise | 3.4 Å; 23 % (17 %) | 3.4 Å; 23 % (17 %) | 3.4·ln 3.83·cos 42.3°; exp(4.5/(29.1×0.74)) | yes |
| E-10: v/c | 0.027–0.063 | 0.027–0.063 | √(2E/511 keV) | yes |

Figures looked at again: Fig. 2, Fig. 3, Fig. 5 and Fig. S1 (the Ge-LMM offset of about 1 eV holds).

## 3. Quotations

All 42 claim texts were matched mechanically: 36 exactly. B-03, E-04, E-07, G-01, G-03 and G-05 differ only at line breaks and hyphenation; their letters match the text in full.

## 4. Consistency

`claims.json` was built from the registry and blocks. Changed rows were updated in the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | §3.2.1 calls the dislocation origin tentative and the most plausible hypothesis | yes: the abstract and §4 state it as fact, and the size estimate is not answered | none | — |
| C-01 | "We tentatively suggest" | yes: abstract and §4 drop the hedge | none | — |
| F-03 | Sec. 3.2.4 notes consistency across sections | yes, all rest on the same two samples | none | — |
| G-03 | Only "potential" is claimed | no | answered in block; confidence High → Medium | — |
| B-04 | As written, the claim is only that the trend fits neither overlayer model, which is correct | no | verdict raised to Partially Supported; severity stays Major | S1.3 and Fig. S4c: the rise with energy is not what attenuation gives; the wider inference still fails |
| D-01 | The sentence is about maxima, which are higher | partly | verdict Supported | Fig. 3(a–c): higher ZLP and plasmon maxima at all three energies |
| D-04 | Hedged, and "relative contribution" is true of normalised spectra | partly | severity Major → Minor | §3.2.2 "appear to"; abstract and §4 carry no depletion claim, so they stand unaffected |
| F-01 | Enhancements also show without the subtraction | no | severity Major → Minor | §3.2.3, Fig. 4a; §4 uses only the enhancements |
| F-02 | No separate peak is claimed, only an underlying feature; the film has less oxygen | partly | block now states the noise level and the oxygen direction; unchanged | — |
| F-05 | §3.2.4 says a single-scattering distribution is plotted | no | verdict Unsupported → Partially Supported; severity Major → Minor | §3.2.4, Fig. 5: peaks above 4 eV are shown, no ELF value enters a conclusion |
| G-01 | "Spatially selective" means selected areas | yes: analysis of dislocations still needs attribution | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 judged a broader claim than the paper wrote | re-judged on its wording | group_B, synthesis | B-04 | Unsupported → Partially Supported |
| 2 | D-01 faulted an observation for an interpretation | interpretation left to B-05; width kept as a note | group_D, synthesis | D-01 | Partially Supported (Major) → Supported |
| 3 | D-04, F-01 rated above the severity test | Minor | group_D, group_F, synthesis | D-04, F-01 | severity only |
| 4 | F-05 ignored the narrower statement that stands | re-judged | group_F, synthesis | F-05 | Unsupported (Major) → Partially Supported (Minor) |
| 5 | G-02 "Contradicted" ignored that the sentence is scoped to [7–9] | Cannot Evaluate; C-023 to C-025 added | group_G, synthesis, citations | G-02 | Contradicted → Cannot Evaluate |
| 6 | C-014 page and C-017 title wrong | corrected | citations, synthesis | — | no |
| 7 | C-01 cited the paper's reference [2], never opened, as support | removed from that sentence | group_C | C-01 | no |
| 8 | "9–15 %" and "tens to more than a hundred" | 9–16 %; about 40 to 150 | synthesis, group_G | B-05, G-01 | no |

Final sweep: the two sources with record errors are now cited in their corrected form; no other source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 (bulk-plasmon width range, E-07), C-020 (complete relaxation, A-02), C-021 (etch-pit method, A-01), C-022 (attenuation lengths, A-06), C-024 and C-025 (primary energies of [7, 8], G-02). No Critical severity rests on any of them, and no claim is judged Contradicted.
