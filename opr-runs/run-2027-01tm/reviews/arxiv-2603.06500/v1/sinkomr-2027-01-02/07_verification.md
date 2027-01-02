# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Shannon, revised ionic radii (1976) | none (record only) | could not open | none | keep as unverified; enters one illustrative extrapolation in A-08, whose verdict (Minor) does not depend on it |

Valid: C-001 to C-011 (11 sources). Records: `verify_citations.py` matched all 12 (C-005 and C-007 titles carry MathML and were compared by hand). Quotations: C-001, C-002, C-005, C-007 to C-010 found in the local copies of the texts read; C-003, C-004, C-011 re-read as OpenAlex abstracts; C-006 as the Crossref abstract. The statements C-001 and C-002 carry for B-09 and C-02 (Dirac cone about 0.1 eV below EF along Γ–A; 70 s RHEED period equal to two formula units, 100 formula units about 41 nm) were checked in the source text. C-005's loss of satellite peaks above 300 °C was checked in the source text. The C-009 quotation was lengthened so that it carries the rock-salt point.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | Λ = 13.2, 13.5 nm | same | satellite spacing re-read from Fig. 3a (about 25 px at 37.55 px per degree, 0.67–0.68°); 0.15406/(cos 10.7°·0.01185) = 13.2; 0.15406/(cos 16.2°·0.01187) = 13.5; 0002 satellites give about 13.9 | yes |
| C-02 | 6.33 nm needs 1.42° | 1.42° | 0.15406/(6.33·0.983) = 0.02476 rad | yes |
| C-02 | STEM 12.7 nm; profile about 13.7 nm | 12.7 nm; about 14 nm | 6.2 + 6.5; row-average autocorrelation of Fig. 3b, scale bar read to a few per cent | yes |
| C-02 | 8 + 8 formula units = 6.66 nm | 6.5–6.6 nm | c/4 = 0.41 nm; 16 × 0.41 | yes |
| C-03, C-06 | interface width about 1 nm | about 1 nm | new row average of Fig. 3c: level changes over 1.2–1.4 nm with a 0.83 nm boxcar | yes |
| B-02, I-3 | no rigid 0.9 eV shift | best shift 0.05 eV (0–4 eV); r = −0.02 and −0.39 at ±0.9 eV | independent digitization of Fig. 2a; the best shift stays within 0.2 eV for windows to 3, 6 and 8 eV | yes in substance; the r values differed and the block now gives a range |
| E-04 | 15.7 % = 1/2.52² | 0.1575 | 1/6.3504; (0.42/2.52)² = 2.8 % | yes |
| E-03 | 1/R² applies across the cylinder only | agrees | calipering needs Fermi-surface normals parallel to R; the side wall of an open, warped cylinder has none along its axis | yes (reasoning; abstract of C-003 states the calipering rule) |
| B-06 | 0.1 Å⁻¹ = 0.54 π/c | 0.54 | c about 16.8 Å, π/c = 0.187 Å⁻¹ | yes |
| Methods, Topic 4 | 2.4 and 7.2 emu/cm³ at 300 and 100 K | same | N = 4/291 Å³ = 1.37×10²² cm⁻³ (a = 4.54 Å from the stated mismatch); C = Nμ²/3k_B = 0.180; × 4000/T. A θ of −20 K gives about 2.25 at 300 K, so the gap to the plotted 0.7 remains | yes; stays a hypothesis about background |

## 3. Quotations

All 45 registry claim texts were matched against the paper's text by `build_claims.py`: 42 exact, 3 not matched (B-10, D-04, F-03). All three were checked by hand and are verbatim; the misses come from a page break with a figure caption (B-10, F-03) and a lost hyphen in extraction (D-04).

## 4. Consistency

Before the corrections below, no difference was found between the blocks, the synthesis table and `claims.json`. `claims.json` was rebuilt from the registry and the blocks afterwards. The group summaries of A and E were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | A single lattice orientation runs through the imaged stack, the film rocking curve is nearly as narrow as sapphire's, RHEED oscillations were seen, and the isostructural LaAuSb relation on the same substrate is published | no (block asked for a pole figure as a condition of the claim) | verdict lowered to Supported; Major removed; the missing pole figure is now a note | p. 2 (Fig. 1c widths, RHEED oscillations, Ref. [11]); Fig. 3b,c. A randomly oriented fibre texture does not fit these, so epitaxy stands; the exact relation to sapphire remains unshown. As a headline claim it could only be Major or Supported, and it does not need narrowing |
| B-02 | The shift is read from dispersive bands; integrated spectra mix cross-sections and kz | yes | none | — |
| B-09 | −2 eV is a different crossing, or the feature is only a marker for the shift | yes: the text names the expected crossing of Ref. [10] | none; stays Major, since the reported observation of a topological crossing has to be withdrawn, not caveated | — |
| B-11 | GdAuSb is isostructural with similar bands, so its Fermi surface should be similar | partly: B-01 does not fix the shape after EF moves, and no GdAuSb calculation is shown | none; Major, as the premise of the range argument | — |
| C-02 | "Formula unit" was used for two; only the quoted number is wrong | yes | none; stays Major, because the layer thicknesses behind the exchange discussion then need to be established | — |
| C-03, C-06 | Fig. 3c shows sharp stripes and a continuous lattice | yes | none | — |
| D-04 | Both kinks are visible in Fig. 4a and as derivative peaks | yes | none; headline claim with a narrower form, so Major | — |
| E-01, E-05 | The attribution is worded as a hypothesis | yes; p. 4 then says the suppression was successfully observed | none | — |
| E-03 | Real Fermi surfaces are warped, so some coupling along c remains | yes | none | — |
| E-04 | The percentage follows from 1/R² with R in nm; the paper's data do not contradict it | no | verdict changed from Contradicted to Unsupported (no defined reference, so the statement cannot be tested); severity stays Major | p. 4: no reference separation is stated, so there is no inconsistency with data to show |
| F-01 | "Platform" is a prospect, and p. 4–5 say more work is needed | yes | none; headline claim, narrower form "candidate platform", so Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 rated Partially Supported, Major | Supported; issue "In-plane epitaxy is not shown" removed, later issues renumbered, note added in section 4 | group_A.md, 06_synthesis.md, 05_methods.md, claims.json | A-01 | yes |
| 2 | E-04 rated Contradicted | Unsupported; wording of the issue adjusted | group_E.md, 06_synthesis.md, claims.json | E-04 | yes |
| 3 | Cross-correlation coefficients not reproduced exactly | given as a range | group_B.md | B-02 | no |
| 4 | C-02 literature line described the RHEED statement loosely | now cites 100 formula units ≈ 41 nm; possible factor-of-two source added, marked as inference | group_C.md | C-02 | no |
| 5 | Limits said Ref. [2] was not read, but it was (C-007) | removed from the unread list | 06_synthesis.md | none | no |
| 6 | Wording referring to the authors' group | now refers to Ref. [11] | 05_methods.md, 01_checklist_and_references.md | none | no |
| 7 | Short C-009 quotation; C-002 use in synthesis not listed | quotation lengthened; `used_for` updated | citations.json | F-04 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Shannon radii, recalled), used only in the illustrative extrapolations of A-08. Not opened and not relied on: the paper's Refs. [1], [3], [4], [13]–[15], [18]–[20]. The directional part of E-03 is this review's derivation, with the calipering rule read from an abstract only.
