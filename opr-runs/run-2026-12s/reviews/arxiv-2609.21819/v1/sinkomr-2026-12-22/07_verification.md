# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by network policy, among them en.wikipedia.org)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Le et al. (2021), ref. [49] | abstract | error (recorded quotation not verbatim) | other | quotation replaced; statement unchanged |
| C-018 | Yang et al., Small 20 (ref. [62]) | abstract | error (year) | misattributed | year 2023 changed to 2024 |
| C-022 | Shannon (1976) | none | could not open | none | stays unverified; D-03 keeps Medium confidence |
| C-023 | Ref. [31] | metadata | could not open (record only) | none | added as unverified |
| C-024 | Ref. [39] | metadata | could not open (record only) | none | added as unverified |
| C-025 | Ref. [41] | metadata | could not open (record only) | none | added as unverified |
| C-026 | Ref. [42] | metadata | could not open (record only) | none | added as unverified |
| C-027 | Ref. [63] | metadata | could not open (record only) | none | added as unverified |

Valid: C-001 to C-008, C-010 to C-017, C-019 to C-021 (19 sources). Quotations were matched against text fetched in this phase (full text for C-001, C-002, C-004, C-005, C-012, C-014, C-017; abstracts for the rest). Records were looked up with `verify_citations.py`. C-006 returned HTTP 429 in the batch run and was found on a single lookup. C-014 was flagged for a missing year in the reference text, now added. C-022 and C-023 to C-027 are record matches only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | a from (111)/(222): Fe 10.121/10.146, Co 10.030/10.081, Ni 9.985/10.000 Å | 10.121/10.147, 10.031/10.081, 9.986/10.000 | 1.78896 √(h²+k²+l²) / (2 sin θ) | yes, to 0.001 |
| D-02 | Co shoulder a ≈ 9.94 Å | 9.947 | same, 36.3°, (222) | corrected to 9.95 |
| D-02, D-06 | Au offset +0.19°, about 0.05 Å | 0.190°, 0.052 Å | 2 asin(λ/(2 × 4.0786/√3)) = 44.650°; Δa = a cot θ Δθ | yes |
| D-06 | Si(200) 38.46°, 38.65° shifted | 38.464°, 38.654° | 2 asin(1.78896/5.431) | yes |
| B-07 | K per metal pair 0.60, 1.78, 1.49 and 2.42, 2.60, 2.80 | same | K / ((M+Fe)/2) | yes |
| B-09 | K/Fe(Co,Ni) 1.84, 1.59; 2.51, 2.50 | same | Tables 1, 2 | yes |
| B-09 | C/N (EDX) 1.0-1.3 | 1.11-1.15 | 41.3/35.8, 38.0/34.2, 43.7/38.1 | corrected to 1.1-1.2 |
| C-08 | row sums 107.2, 100.1, 100.1; C/N 1.47-1.80 | same | Table 2 | yes |
| B-10 | dense film 0.97 µm | 0.973 µm | 0.060 C/cm² / e × a³/4 | yes, at full current efficiency |
| B-10 | SEM FeHCF 1.9-2.3 µm | about 1.7-2.3 µm | film 100-140 px against a 122 px bar (2 µm), Fig. 3 at 2x | corrected |
| C-07 | ratio 0.7-2.3 | 0.74-2.26 | 3.2/4.3 to 5.2/2.3 | yes |

Figure readings behind Major findings were repeated: Fig. 3 (bars, arrows, axes), Fig. 9 (extra peak near 38.6°, Co shoulder), Fig. 11 (N 1s about 403, 400, 399.5 eV; C 1s 289, 286, 286 eV; K 2p fits). Fig. 1 was re-read for the Contradicted verdict on A-02 (window to 0.75 V).

## 3. Quotations

All claim texts were compared mechanically with the no-layout text using `build_claims.py --paper`; the result is below. Table 3 values were checked against the extracted text.

- claim texts in the paper text: 48 exact, 0 as words only, 2 not found, of 50
- warning: B-04: claim text not found in the paper text; check it by hand
- warning: D-01: claim text not found in the paper text; check it by hand

Both unmatched texts (B-04, pp. 3-5; D-01, pp. 8-10) were checked by hand and are verbatim: the sentence is interrupted in the extraction by figures and captions at a page break. Neither belongs to a Critical or Major finding.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found before the changes below. `claims.json` was rebuilt from the registry and the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Any stress in an unloaded film is residual stress | no | answered with evidence; no change | — |
| B-07 | The statement rests on EDX (Table 1), and EELS samples a beam-exposed lamella | yes (Alternatives) | none | — |
| B-09 | Raman also shows two cyanide environments | partly (claim is the ratio-based inference) | none | — |
| B-10 | No conclusion uses a thickness | no | severity lowered Major to Minor | Abstract and Sec. 4: conclusions concern morphology, distribution, structure and valence; correcting Sec. 3, p. 6 leaves them standing |
| B-11 | Sec. 3 reports surface oxygen in all three films | yes | none (50 nm given for CoHCF only) | — |
| C-02 | NiHCF shows four reflections and all three films give cubic-type FFTs | yes, narrowed form kept | none | — |
| C-06 | Only Fe:Co ≈ 1 and homogeneity matter to the conclusions | no | severity lowered Major to Minor | Abstract and Sec. 4 claim homogeneous distribution, not stoichiometry; Table 2 gives Fe:Co 1.07 |
| C-08 | The 1 % refers to background subtraction only | partly | verdict Contradicted to Unsupported; severity Major to Minor | Sec. 3, p. 8 wording; no conclusion rests on the bound, and composition effects are rated under B-07 and F-08 |
| D-02 | Peak shifts are monotonic in the raw scans | yes | none | — |
| D-03 | Co to Ni follows divalent radii | yes | none | — |
| D-06 | Peak appears only in Co and Ni, as EELS oxidation does | yes (azimuth dependence; faint Fe bump) | none | — |
| D-07 | EELS shows surface oxygen | yes | none | — |
| F-02 | A charging offset moves both components; Raman shows mixed valence in FeHCF | no | verdict Unsupported to Partially Supported; severity stays Major | Fig. 10 (2150 and 2090 cm^-1) establishes the mixture, not the XPS energies or proportions |
| F-03 | Fits and Raman both favour Fe2+ | yes | none | — |
| F-04 | Raman alone shows the shift | yes | none | — |
| F-05 | K 2p energies carry no conclusion | no | severity lowered Major to Minor | Sec. 3, p. 11 bases the K+ argument on K 2s and composition; Fe assignments are rated under F-02 to F-04 |
| F-07 | Co and Ni films are largely reduced | yes (Strongest reading) | none | — |
| F-08 | Water is normal in these frameworks | yes | none | — |
| G-01 | Metal substitution does tune properties | yes (narrowed form) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-10 severity too high | Major to Minor; moved to section 4 of synthesis | group_B, synthesis, claims.json | B-10 | no (severity) |
| 2 | C-06 severity too high | Major to Minor | group_C, synthesis, claims.json | C-06 | no (severity) |
| 3 | C-08 read the 1 % as a bound on total error | Contradicted to Unsupported; Major to Minor; High to Medium | group_C, synthesis, claims.json | C-08 | yes |
| 4 | F-02 ignored the Raman support for mixed valence | Unsupported to Partially Supported; High to Medium | group_F, synthesis, claims.json | F-02 | yes |
| 5 | F-05 severity too high | Major to Minor; Fig. 11 caption swap of (e) and (f) noted | group_F, synthesis, claims.json | F-05 | no (severity) |
| 6 | SEM thickness range for FeHCF too narrow | 1.7-2.3 µm | group_B, extraction, synthesis | B-10 | no |
| 7 | Co shoulder lattice constant rounded wrongly | 9.95 Å | group_D, synthesis | D-02 | no |
| 8 | EDX C/N range wrong | 1.1-1.2 | group_B | B-09 | no |
| 9 | Synthesis gave C/N and K/Fe without naming EELS; "stated error" wording | named; wording follows the paper | synthesis | B-09, C-08 | no |
| 10 | B-03 defence not addressed | paragraph added | group_B | B-03 | no |
| 11 | C-009 quotation not verbatim | replaced | citations.json, synthesis | D-04 | no |
| 12 | C-018 year wrong; C-014 year missing | corrected | citations.json, synthesis | F-03, B-07 | no |
| 13 | Refs [31], [39], [41], [42], [63] mentioned without entries | added as C-023 to C-027, unverified | citations.json, synthesis | G-03, B-05, B-09, F-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-022 (Shannon radii): the ionic-radius ordering in D-03 and issue I-4. D-03 also rests on the paper's own Fe3+ assignment.
- C-023 (ref. [31]): the remark in G-03 on its title.
- C-024 to C-027 (refs. [39], [41], [42], [63]): descriptions in B-05, B-09 and F-03 of what the paper cites them for; no verdict depends on their content.
- Background not tied to a source: the K 2p splitting of about 2.8 eV, the 2:1 doublet ratio, hematite (104) spacing and sputter reduction of iron. No Contradicted verdict rests on them alone.
