# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the sources, not the reasoning that produced the review)
Web access: yes

## 1. Sources

The record lookup (`verify_citations.py`) gave 6 matches of 6 for authors, title, venue, year and identifier.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | van der Veen et al., IITC 2018 | abstract | could not open (full text) | none | stays unverified; E-02 is already Cannot Evaluate |
| C-004 | Kobayashi et al., Appl. Phys. Lett. 2021 | abstract | could not open (full text) | none | stays unverified; C-04 does not rest on it |
| C-005 | Almeida et al., Nano Lett. 2022 | preprint full text | could not open (published version) | none | stays unverified; C-04 does not rest on it |
| C-006 | Jyoko et al., Electrochem. Solid-State Lett. 1999 | abstract | could not open (full text) | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002 (2 sources).

C-001 is the only outside source behind a Major finding. Its preprint text was re-read: the dead region D0/2 = 2.5 ± 0.7 nm, G proportional to (D_TEM − D0)² (so the electrical diameter is about 5 nm below the physical one), ion milling, the loss of stability in interfacial-anisotropy junctions below about 20 nm, and the squared-barrier switching model with τ0 = 1 ns are as the review states. C-002 was checked against its recorded quotation. One sentence in B-02 attributed content to the paper's refs [3] and [11], which were not opened and have no table entry; it now says only that the paper cites them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1 | D_elec < 10 nm means R_min > 65 kΩ | 64.9 kΩ | 4 × 5.1e-12 / (π × (1e-8)²) | yes |
| C-03 | R·A uncertainty moves D_elec by ± 3 % | ± 2.9 % | 0.5 × 0.3/5.1 | yes |
| C-02, I-1 | ECD medians 10.2, 8.0, 8.0, 8.3 nm (Fig. 5f) | 10.2, 8.1, 8.1, 8.3 nm | re-read on the embedded figure, 9.75 px per nm | yes |
| C-02 | R_min about 1 to 500 kΩ at via sizes 28-34 nm | 1 to 500 kΩ in Fig. 5e; Fig. 5f spans about 3.5 to 43 nm (530 to 3.5 kΩ) | x-axis 2.18 px per kΩ; R = 4 R·A/(π D²) | yes |
| I-1 | a fixed offset would give 6 nm growth | 6 nm | 34 − 28 | yes |
| I-1, C-03 | medians would be near 13 to 15 nm with the dead edge | 13.0 to 15.2 nm | 8.0 to 10.2 nm plus 2 × 2.5 nm | yes |
| C-03, I-1 | Δ about 4 to 19 for a 10 nm disc | 3.8 to 19 | K t π D²/(4 k_B × 300 K), K t = 0.2 to 1.0 mJ/m² | yes |
| A-02 | H2 equilibrium near −0.45 to −0.5 V vs Ag/AgCl | −0.43 to −0.49 V | −0.197 − 0.059 × pH, pH 4 to 5 (assumed) | yes |
| A-02 | reverse-scan peak positive, about +0.8 mA near −0.45 V | same | re-read on Fig. 2 | yes |
| C-09 | R = 0.17 kΩ, D near 200 nm | 0.167 kΩ, 197 nm | 1.5 × 10/90; sqrt(4 × 5.1/(π × 167)) µm | yes |
| C-10 | R_min = 2 kΩ is D_elec ≈ 57 nm; such devices absent from Fig. 5f | 57 nm; column centred near 1 kΩ (81 nm) | formula; pixel positions in Fig. 5e | yes |
| D-02 | R_min ≈ 3.2 kΩ gives 45 nm | 45.0 nm | formula | yes |
| D-03 | squared barrier gives 0.45 V; linear needs Δ ≈ 15 | 0.449 V; 15.3 | ln(100/(1 × ln 2)) = 4.97 | yes |
| A-05 | Table 1 sums 140, 170, 220 nm | same | 70+70, 100+70, 150+70 | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 33 exactly, 2 not found. D-04 had a line-break hyphen kept as part of the word ("super-paramagnetic"); the paper says "superparamagnetic", now corrected. E-02 fails only because the plain-text extraction drops the hyphen of "back-end-of-line" at a line break; checked by hand against the layout text, it is verbatim. C-02 was a fragment that left out the condition in the same sentence; the claim text now includes it. The short quotations inside the scrutiny blocks that were searched ("much smaller contribution", "remains an important objective for future work", "a larger device") are verbatim.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json` before the corrections below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The sentence is conditional on an unchanged R·A, stated in the paper, and higher resistance at fixed R·A is a smaller area. | partly | answered with evidence; claim text extended to include the condition | — (the conversion also needs negligible series resistance, and p. 5 reports a contact resistance in the ECD process; abstract and conclusion drop the condition) |
| C-03 | "Electrical diameter" is a defined quantity, the values follow from the stated formula, and p. 4 says it is usually smaller than the SEM diameter. | partly | answered with evidence in I-1; verdict and Major kept | — (the reply does not cover series resistance, p. 5, which raises R_min without any change of junction size, or the missing size measurement) |
| D-05 | The paper says no direct device comparison is made, and its conclusions claim only integration and retention of essential transport properties. | no | severity lowered, Major to Minor; verdict kept | p. 5 ("no direct device-device comparison between the two processes is made"); end of the Introduction, p. 2 ("retaining its essential transport properties"); conclusion, p. 6. The conclusions claim function, which TMR and STT switching show, so they stand once this one sentence is reworded. |
| A-02 (Contradicted) | "Associated with hydrogen evolution" covers re-oxidation, on the reverse scan, of hydrogen evolved earlier. | no | verdict lowered, Contradicted to Partially Supported; Minor kept | p. 2, the claim's own wording "often associated with hydrogen evolution". The figure rules out only that the peak is the evolution current. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 rated Major although no conclusion of the paper needs the claim in its strong form | Severity Minor; issue I-2 moved from the main problems to the minor points; summary and open questions adjusted | group_D, 06_synthesis, claims.json | D-05 | no (severity only) |
| 2 | A-02 Contradicted read the wording more narrowly than the paper wrote it | Partially Supported; block, synthesis and group count revised | group_A, 06_synthesis, claims.json | A-02 | yes |
| 3 | C-02 claim text omitted the stated R·A condition | Full clause quoted; defence recorded | 02_claims_registry, group_C, claims.json | C-02 | no |
| 4 | I-1 did not say why the stated assumption is not enough | Added the series-resistance condition and the reported contact resistance | 06_synthesis | C-02, C-03 | no |
| 5 | D-04 text not verbatim | Hyphen removed | 02_claims_registry, group_D, claims.json | D-04 | no |
| 6 | B-02 attributed content to unopened references | Reworded | group_B | B-02 | no |

Final sweep: no source was marked as an error, so none needed to be removed from the phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (what ref. [14] shows on electrodeposited filling; E-02), C-004 and C-005 (whether refs. [30] and [31] say the electrical diameter is below the SEM diameter; note in C-04), C-006 (the bath recipe in ref. [24]; no verdict). No Major finding or Contradicted verdict rests on any of them.
