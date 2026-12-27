# Verification log

Done in a fresh context: no (no sub-agent or fresh context was available, so the whole method, Phase 7 included, ran in one agent. The checks below were made by the agent that wrote the phases, so the independence the method intends is missing. Every check that a script could do was done by script, with code written separately from the code that produced the figures.)
Web access: yes

## 1. Sources

35 outside sources are in `citations.json`. None was found to be misattributed, misdescribed or nonexistent. The record of each source with an identifier was compared with `scripts/verify_citations.py`: 34 records matched on first author and year; 20 titles agreed by the script and 14 were flagged as "title not found in the reference text" only because the Crossref titles carry MathML or subscript markup, and I compared the visible start of each by hand against the reference string (all agree). One source has no identifier. The script reported no correction, retraction or expression of concern on any record.

Sources whose result is "could not open" (the record was confirmed, or could not be found, but no abstract or text was reached):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-034 | [43] Ivanchenko and Zil'berman, Sov. Phys. JETP 28, 1272 (1969) | none | could not open | none | B-03 to B-06 rest on [31] (C-002, opened in full) and are marked as such; status unverified |
| C-023 | [18] Martini et al., Mater. Today 67, 106 (2023) | metadata | could not open | none | E-03 rests on [16], [17] and [19] (abstracts); the part on [18] stays unverified |
| C-031 | [25] Pan et al., Nature 403, 746 (2000) | metadata | could not open | none | E-06 rests on [24], [26] and [28] (abstracts); the part on [25] stays unverified |
| C-032 | [27] McElroy et al., Nature 422, 592 (2003) | metadata | could not open | none | as for C-031 |
| C-035 | [39] Fournier et al., Physica C 257, 291 (1996) | metadata | could not open | none | A-02 rests on [40], [41] and [42]; the part on [39] stays unverified |

Valid (30 sources: 10 at full text, 20 at abstract level): C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017, C-018, C-019, C-020, C-021, C-022, C-024, C-025, C-026, C-027, C-028, C-029, C-030, C-033.

All 30 quotations in `citations.json` were found verbatim in the text that was read (full text or abstract), after normalising case, spacing, hyphenation and markup.

## 2. Numbers

All derived figures were recomputed with a new script (`work/.../scripts/verify_numbers.py`) that does not reuse the earlier code. Figure readings (digitized points of Fig. 1(d), sampled map values, the lattice scale) are approximate and are not recomputed, only their derived values.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, methods 1 | R_J = 3.00 MΩ at 10 nA and 0.20 MΩ at 150 nA (30 mV) | 3.000 and 0.200 MΩ | R = 30 mV / I | yes |
| B-02 | 1/R_J² spans a factor 225 | 225 | (150/10)² = 225; 0.111 to 25.0 µS² | yes |
| B-02, B-03 | g0 ∝ G^2.06; slope through origin 1.553 (nS per µS²) | 2.056 and 1.553 | least squares on 17 digitized points; log-log fit for 1/R_J² > 1 µS² gives exponent 1.028 in 1/R_J², i.e. 2.06 in G | yes |
| B-02, methods 4 | 85 nA: G = 2.83 µS, R_J = 0.353 MΩ, 1/R_J² = 8.03 µS² | 2.8333 µS, 0.3529 MΩ, 8.028 µS² | 85 nA / 30 mV | yes |
| B-02, methods 4 | fit line at 85 nA = 12.5 nS; colour-bar maximum 12.51 nS | 12.46 | 1.553 × 8.028 | yes |
| methods 4 | y axis of Fig. 1(d) in µS gives about 7.6 times 1/R_J at 0.2 MΩ | 7.6 | 1/R_J = 5.0 µS; 38 / 5.0 | yes (corrected from "8 times", see section 6) |
| B-03, methods 1 | E_J/k_BT from 0.01 (3 MΩ) to 0.16 (0.2 MΩ) | 0.011 and 0.164 | E_J = ħ I_c/2e, I_c R_N = (πΔ/2e) tanh(Δ/2k_BT), Δ = 1.4 meV, T = 1.6 K; k_BT = 137.9 µeV; E_J = 1.51 and 22.58 µeV | yes |
| A-05, D-06 | Δ_s + Δ_t = 20.4 meV against the observed ±20 meV | 20.4 | 19 + 1.4 | yes |
| B-06, C-05, methods 3 | thermal-quasiparticle conductance of a BCS tip at 1.6 K is 3.2e-4 of G, i.e. 0.9 nS at 85 nA | 3.22e-4; 0.91 nS | numerical integral of the BCS density of states (E = Δ cosh u) against -df/dE; the closed form sqrt(2πΔ/k_BT) exp(-Δ/k_BT) gives 3.1e-4. Assumes the sample's zero-energy LDOS does not exceed its LDOS at the set-point voltage | yes |
| C-01, methods 5 | means Cu 2.51 (n = 16), Ox 7.99 (12), Oy 4.30 (12), plaquette 3.13 (9) nS | same | from the sampled values | yes |
| C-01 | ratios Ox/Cu 3.18, Oy/Cu 1.71, Ox/Oy 1.86, P/Cu 1.25 | same | ratios of the means | yes |
| C-01, C-08 | all 12 Ox sites above the largest Cu value (3.52 nS); 8 of 12 Oy sites above it, 4 within the Cu range | 12 of 12; 8 of 12 | counts | yes |
| C-05, methods 5 | after subtracting the Cu mean: Ox 5.5, Oy 1.8 nS | 5.5 and 1.8 | means minus 2.51 | yes |
| C-01 | Welch t (descriptive only, sites are not independent): Ox-Cu 7.6, Oy-Cu 3.9, Oy-plaquette 2.5, Ox-Oy 4.5 | same | Welch statistic | yes |
| methods 4 | Cu-Cu spacing 3.57 Å on the Fig. 2(c) axis (-6.8 %) and 3.26 Å by the scale bar (-14.9 %), against 3.83 Å | -6.8 % and -14.9 % | 3.57/3.83 - 1; 3.26/3.83 - 1 | yes |
| methods 6 | spread of Ox sites about 30 percent | 30.5 percent | 2.44 / 7.99 | yes |

## 3. Quotations

- All 40 claim texts were compared with the extracted paper text in this phase (case, spacing, hyphenation and Unicode normalised; ellipses mark omissions and each segment was matched separately). All 40 match verbatim. The page of each claim text was also re-derived from the page breaks of the extracted text: all 40 fall on the page given in the claim's location (a claim spanning pages gives the first).
- Every double-quoted passage of three or more words in the phase files (185 passages) was compared with the paper and the source texts that were read. 174 matched. Of the 11 that did not, 2 were one real error repeated in two files: [36] was quoted as saying a method "could also be used"; the source says the results raise the question of "whether JSTS can also be used to investigate the order parameter of unconventional superconductors". It was corrected (section 6). The other 9 were false alarms: quotation-mark pairing artefacts (2), the instruction texts of the modified method quoted in `prompt.md` (5), and two registry quotes that the PDF text splits across a figure or a page number ("As shown ... in Fig. 1(d)"; "intra- ... unit-cell"), which I checked against the PDF text by hand.
- Figure readings are not quotations and are marked as readings where used.

## 4. Consistency

For each of the 40 claims, verdict, severity, confidence and tier were compared across the scrutiny block, the synthesis table (Appendix A) and `claims.json` by a script that parses the three files separately: 0 mismatches. The six headline claims in `claims.json` (B-03, C-01, D-07, D-08, E-01, E-10) are those marked as headline in the registry and assessed in section 9 of the synthesis. Counts: 33 Supported, 6 Partially Supported (C-03, C-06, C-08, D-07, D-08, E-09), 1 Unsupported (C-05), 0 Contradicted, 0 Cannot Evaluate. Severity: Major for D-07 and D-08 (headline claims that are Partially Supported); Minor for the others; none for Supported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-07 (Major) | The calculation does what a short paper needs: it shows the zeros and maxima that symmetry fixes, with the bilayer and Wannier ingredients, and [38] supports the result. A quantitative overlay is not needed to show the pattern. | yes, in D-07 and methods 7: the review accepts the match and the soundness of the symmetry argument, and objects to the words "incorporating the bilayer ... realistic Wannier-based" because [38] states that the pattern is independent of those details, and to the lack of a stated parameter set (the calculation cannot be repeated) and of any treatment of the Cu floor and the Ox:Oy ratio | none (verdict kept; Partially Supported fits "reproduces the pattern" for the symmetry-fixed features and not for the rest) |
| D-08 (Major) | "Complementary evidence" is a hedge, and the group's own related work [32] and the independent [46] contain the s-wave controls that rule out a tip or geometry origin; the pattern predicted in [38] is now seen. | yes, in D-08: the review accepts "complementary evidence" and objects only to "reveal how"; the controls in [32] (Nb tip, NbSe2) and [46] are not invoked in the paper, are not made with this tip, and cannot show how the sign change enters | none |
| C-05 (Minor, Unsupported) | The sentence says "may be attributed", which is a hedge, and a small floor is expected. | yes, in C-05: the verdict rests on the absence of any test, and my estimate shows that a clean gapped tip supplies less (0.9 nS) than the floor (1 to 4.7 nS) | none (severity Minor reflects the hedge) |
| Attribution of the prediction to [38] (no separate verdict; D-07, D-08, E-09, E-10) | The paper cites [38] for the mechanism, and the reader can see that the calculation follows it. | yes, in D-01, E-09 and E-10: the citation is accurate (D-01 Supported) and the review asks only for a statement that the pattern was predicted and independent of tip and Wannier details | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | An early working value gave the conductance at 85 nA and 30 mV as 0.35 µS | 2.83 µS (R_J = 0.353 MΩ); the 0.9 nS quasiparticle bound and the 85 nA line value were recomputed | numbers script and output; claims B and C; 05_methods.md | B-02, B-06, C-05 | no |
| 2 | D-08 said that [46] shows a different pattern on bulk Fe(Te,Se) | [46] finds the modulation absent, with relatively uniform maps, on s-wave Pb/Si(111) and bulk Fe(Te,Se) | claims D; group_D.md; ref_46.md | D-08 | no |
| 3 | [36] was quoted as saying a method "could also be used" for unconventional superconductors | The source raises the question of "whether JSTS can also be used to investigate the order parameter of unconventional superconductors" | claims E; group_E.md; ref_36.md | E-09 | no (E-09 stays Partially Supported, Minor: the point is that [36] is an s-wave study) |
| 4 | "8 times" for the µS-axis comparison | "about 7.6 times" (38 / 5.0) | 05_methods.md; 06_synthesis.md | none | no |
| 5 | A-02 did not say that [42]'s measured Pb content for nominal x = 0.8 is 0.58 | Added; the title formula is probably nominal | claims A; group_A.md | A-02 | no |
| 6 | Sources [29] and [39] had no citation id where they are mentioned (Phase 1 triage, A-02), so they were missing from the table | Ids C-033 and C-035 added there and in `citations.json` | 01_checklist_and_references.md; claims A; citations.json | A-02 | no |
| 7 | Typo "overdosed" (B group); grammar of C-08; three wording slips in 05_methods.md | Corrected | claims B and C; 05_methods.md | B-06, C-08 | no |

Final sweep: after corrections, a search of every phase file for the sources that could not be opened ([43] and C-034, and [18], [25], [27], [39]) and for the misquoted passage found that each remaining use is marked as unverified or rests on a source that was opened; no source is marked as an error, and no claim of Contradicted or Critical rating rests on an unverified source (there are none).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-023 (access: metadata): Bibliographic record confirmed in Crossref; no abstract could be read. Reference [18] of the paper.
- C-031 (access: metadata): Bibliographic record confirmed in Crossref; no abstract could be read. Reference [25] of the paper.
- C-032 (access: metadata): Bibliographic record confirmed in Crossref; no abstract could be read. Reference [27] of the paper.
- C-034 (access: none): No identifier in the paper; searches in Crossref and OpenAlex found no record. Could not be reached. Reference [43] of the paper; the review relied on [31] for its content.
- C-035 (access: metadata): Bibliographic record confirmed in Crossref; no abstract could be read. Reference [39] of the paper.

- Statements resting on them: B-03 to B-06 cite [43] together with [31]; the review's check rests on [31] alone. E-03 (part, [18]), E-06 (part, [25] and [27]) and A-02 (part, [39]) cite sources confirmed as records only. These parts are marked unverified in the synthesis; the other sources cited for those claims were opened.
- Abstract-level sources (not full text) are marked as such in `citations.json`; they support the statements for which they are cited only as far as an abstract does.
