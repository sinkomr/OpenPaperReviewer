# Verification log

Done in a fresh context: yes
Web access: yes (partly restricted: some publisher hosts were not reachable; abstracts for three DOI sources were read through OpenAlex)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Liu et al., Science 2021 | full_text | error | other | recorded quotation not verbatim in the arXiv version; replaced |
| C-006 | Chen et al., Science 2021 | full_text | error | other | Tc read from its Fig. 2B at thickness below 2 nm corrected (about 1.9 K, not 1.7-1.8 K); the paper does not cite it for the 4 nm value |
| C-024 | Liu et al., Nat. Commun. 2023 | full_text | error | other | a word restored in the quotation |
| C-025 | Kim et al., arXiv:2511.12904 | full_text | error | other | highest value is 3.0 K under gating, not only 2.9 K; B-02 and B-05 reworded, verdicts unchanged |
| C-055 | Chen et al., J. Appl. Phys. 2017 | full_text | error | unsupported | measures ns, not transfer, and offers two explanations; D-02, F-03, F-06 and synthesis reworded |

Valid: C-005, C-023, C-030, C-039, C-040, C-045, C-048, C-051, C-063 (9 sources). C-042 stays unverified (abstract only). The record lookup gave 14 matches and 1 mismatch (C-051: online 2025, volume 2026).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-2 | Mn areal density 3.6×10^15 cm^-2 | 3.6×10^15 | 2 nm × 1/(0.381 nm)^3 = 36 nm^-2 | yes |
| D-02, I-2 | transferred charge 1.8–3.6×10^15, 20–40 × ns | 20–40 | divided by ns ≈ 9×10^13 | yes; Ta substitution would lower it, caveat added |
| D-02 | field 3×10^9–3×10^10 V/m | 3.3×10^9–3.3×10^10 | σ = 2.9–5.8 C/m^2; σ/(ε0 εr), εr = 100 to 20 | yes |
| F-04, F-05, I-1 | field just inside KTaO3 = e ns/ε | holds | planar Gauss's law, zero field deep in KTaO3, ns counting all electrons in KTaO3; sheets above the plane with zero net charge beyond +e ns give no extra field | yes |
| E-01 | d = 1.29 nm | 1.29 | √12 × 329 T nm^2 / (9.0 nm × 98 T) | yes |
| E-01 | in-plane data within ≈30 mK of Tc | 26 mK | (9/98)^2 × 3.12 K | yes |
| E-01 | 98 T ≈ 17 × Pauli value | 16.9 | 98/(1.86 × 3.12) | yes |
| Methods Topic 5 | out-of-plane line ≈4.5 T against 4.06 T | 4.5–4.6 T; 4.06 T | pixel reading of Fig. 4b; 329/9.0^2 | yes |
| I-2, F-03 | buffer-to-reference offsets 0.92, 0.32, 0.8–1.0 | same | Fig. 3d: 3.62−2.7; 3.18−2.86; 2.81−2.0 and 3.01−2.0; guides offset 0.85 and 0.87 | yes |
| D-03, D-04 | ns 8.6–10.4; literature 10–30 % lower | 11 % (111), 24–29 % (110) | 8.5 and 6.7–7.1 against Fig. 4a means 9.6 and 9.4 (×10^13) | yes |
| B-02 | midpoint ≈3.73 K with Rn = Rs(6 K) | consistent | Fig. 2b, half of 4.36 kΩ | yes |
| C-01, C-03, C-05, C-06 | Fig. 3 values | same within reading error | figure image | yes |
| F-07, E-02 | Fig. 4c points | same | figure image | yes |

## 3. Quotations

All 41 claim texts were matched by the claim check: 37 exact, 2 as words only (B-06, E-02) and 2 not found (B-08, F-03). The four were compared by hand with the text: they differ only by line breaks, hyphenation, superscripts or a page number, and are verbatim. Page locations of the Critical and Major claims were checked. One registry error: E-02 listed refs 5 and 6 as cited for the claim; the paper cites no source for the 4 and 8 nm values. The same attribution in the Phase 1 table and the ref 5 and 6 notes was removed.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The F-06 verdict change was applied to its block, the group summary, the synthesis Appendix A and `claims.json`. No other mismatch was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-04 (Critical) | The double layer is only "suggested"; Fig. 5 is a schematic; the Summary claims only spatial confinement; a dipole changes the potential step, and a local field may lower the permittivity (p. 6) | partly | answered with evidence: a potential step is not the drawn bending, and the permittivity route needs the field that the dipole does not supply. Critical kept: no narrower double-layer statement is established | — |
| F-05 (Critical) | "Can induce" is a possibility; Fig. 5b shows induced S+ and S- charges and more positive charge in LAO than negative in the buffer | partly (S- not mentioned) | answered: the drawn charges give no net field to induce S+. Block and synthesis wording corrected. Critical kept | — |
| C-09 (Major) | The Methods were left out of the preprint; the text refers to them, and the series design (inert gas, thickness) shows control | yes | none; Major kept, since the control comparison cannot be checked | — |
| D-02 (Major) | The uncapped films are less reduced, so the LAO cap causes the reduction; bilayers without LAO are insulating | yes: a cap that takes oxygen gives the same result | none | — |
| D-04 (Major) | The Introduction and Summary limit the statement to the buffer-composition series; literature densities are not much lower | yes | none; Major kept, since the Abstract says "this enhancement" without that limit | — |
| E-02 (Major) | The unbuffered values are established for this system and the difference is a factor of 2–6 | yes: thickness in [C-006] varies over that range with gating in one device, so a same-campaign control matters | none | — |
| F-03 (Major) | "Valence-governed" means the nominal valence sets the uptake; a constant offset is still uptake at every x | yes | none; no rise in capacity with x is shown | — |
| F-06 (Major) | The sentence says only that a schematic band alignment "suggests" this, as a "possible basis"; ref. 55 draws that alignment | no, the block said Unsupported | verdict raised to Partially Supported; Major kept | p. 6 wording and the band diagram of ref. 55: the tendency holds as a bulk expectation, though more transfer is not observed |
| F-07 (Major) | "Points to" is hedged; in [C-006] disorder rises as the layer thins and can offset the gain | partly | answered: added to F-07 and I-4. Major kept: correlation, not an established cause | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-06 judged Unsupported although the worded tendency rests on a band alignment the cited source draws | Partially Supported, block rewritten | group_F, 06, claims.json, ref_55 | F-06 | yes: Unsupported to Partially Supported |
| 2 | ref. 55 described as giving one explanation and as measuring transfer | reworded | group_D, group_F, 06, ref_55, citations.json | D-02, F-03, F-06 | see 1 |
| 3 | best prior (111) value given as 2.9 K | 3.0 K under gating | group_B, ref_25, citations.json | B-02, B-05 | no |
| 4 | Tc in [C-006] below 2 nm misread | about 1.9 K; disorder caveat added | ref_6, group_F, 06 | F-07 | no |
| 5 | paper said to cite refs 5 and 6 for the thickness values | removed | 01, 02, group_E, ref_5, ref_6 | E-02 | no |
| 6 | two quotations not verbatim | replaced | ref_4, ref_24, citations.json | B-04, D-03 | no |
| 7 | F-05 said the S+ charges have no origin and omitted the S- charges | reworded | group_F, 06 | F-04, F-05 | no |
| 8 | (110) ns covers only three compositions, not stated | noted | group_D | D-03 | no |
| 9 | ref. 41 not opened and ref. 51 access level not stated in the synthesis | added | 06 | none | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the replaced statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-042 (abstract only), one of the sources of the plotted Mn valence standards; no verdict rests on it alone. Ref. 41, another of those standards, was not opened. The search for higher reported Tc values was not repeated in this phase.
