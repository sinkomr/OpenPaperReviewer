# Verification log

Done in a fresh context: yes
Web access: yes (sources were re-checked against the copies downloaded in this run; record lookup run again)

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-011 (11 sources). Record lookup: see section 3. Passages re-read in this phase: C-001 (abstract, device description, lifetimes), C-002 (Eq. 11), C-003 and C-004 (grAl fluxonium), C-005 (area density, junction chain, citation of C-001), C-006 and C-007 (no passage on memory or history dependence found by search), C-010 (two further passages added to its note, because the recorded quotation did not cover the use for A-04 and B-08). The reference-list numbers mentioned in passing in the scrutiny blocks ([1–15], [17–19], [23–26], [29]) are the paper's citations; no verdict rests on their content.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08, I-2 | Eq. 4 too small by (2π)⁶ | (2π)⁶ = 6.15×10⁴ | Yu Eq. 11 with Δ = hΔ0, ε = hf gives (2π)² γ²SΔ0²f/(ρħ); printed γ²SΔ0²f/((2π)⁴ρħ) | yes |
| C-08 | at most 19 s⁻¹ at 4.5 GHz | 19.0 s⁻¹ | Table S1 values, Δ0 = f | yes |
| A-02 | ≈1.7 photons, ≈4.5×10³ s⁻¹, about 17 dB | 1.74, 4.5–4.7×10³, 16.9 dB | 10^((−146−56+204.4)/10); × 2.6–2.7×10³ s⁻¹ (Fig. S3b); ÷ 95 s⁻¹ | yes; XY line in Fig. S1 has no directional coupler, so the rest would be cable and filter loss |
| A-02, I-1 | Quantum curve Q ≈ 2.8×10⁶ | 2.7×10⁶, constant across the band | pixel reading of Fig. 2c, decade = 78 px | corrected to 2.7 |
| A-02, I-1 | Γ↓ points above Total by 1.2–1.5 | 30 of 39, median 1.36; median Γ↓/(ω/1.6×10⁶) = 1.02 | circle matching on the same crop | stated as "about 1.4" |
| C-07, I-3 (old) | re-run does not reproduce Fig. S5 with any rescaling of g | wrong: g × 1/4 gives peaks near 80, 34, 29, 10 ms⁻¹ (figure ≈65, 30, 27, 10); heights within about 15 % for panels c–e, 30 % for b | numpy rate equations S6–S8 | no, corrected |
| C-09, I-5 (old) | 100→1000 µs adds only about 10 % in every panel | 10 % at the peak only; 1.4–3 times at 1 ms⁻¹ | same re-run; panels b–d of Fig. S5 at 500 dpi show about 2 times | no, corrected |
| B-05 | T1 change too small for the count drop | P1,max falls 5–30 % from T1,q 100 to 67 µs | same re-run | yes, wording updated |
| B-04, B-06, B-07, B-09 | χ² 1.5; 43.6/GHz; 0.44 and 0.20; 8.8 % | same | (1+9+1+9)/13; 109/2.5; 44/100 µm²; 1.5×10⁴⁴ × 6.63×10⁻²⁵ × 2×10⁻⁹; 44×0.002 | yes |

## 3. Quotations

All 43 claim texts were matched by `build_claims.py`. B-04 had dropped the word "frequency" and A-11 wrote T_eff for Teff; both fixed in the registry. Claims still matched only ignoring symbols, or not at all, are equations, symbols or hyphenation at line breaks (A-08, B-03, B-06, B-07, C-03, C-05, C-08); C-05 (Major) and C-08 (Contradicted) were compared by hand. `verify_citations.py` was run on the citations table.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the rebuild. The synthesis header and `run.json` said citation verification "partial" while no citation was unverified.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The two-sided rates are the spectrum up to coupling factors, written in the Fig. 2c inset | partly | none to verdict or severity (no S(f) or uncertainty; a narrowed headline claim is Major); confidence lowered to Medium | — |
| A-02 | Modelling is stated openly; instrument noise is measured; 17 dB is ordinary cable loss | partly | answered with evidence in the block and I-1 | — |
| A-07 | Near 5–5.5 GHz the classical curve alone supplies Γ↑, a real comparison | no | verdict lowered, Unsupported to Partially Supported; severity kept | Fig. 2c, negative side near −5.5 GHz; Sec. IV: the term comes from a measured spectrum. It stays narrowed because the cable loss is not given |
| A-09 | Same high-frequency excess is an observation | partly | confidence lowered to Medium | — |
| B-08 | The fall above 4.5 GHz is disclosed; density agrees with Ref. [22] | partly; "by construction" overstated | severity kept (headline claim narrowed, and the summary states agreement without the limit); reasoning rewritten; confidence Medium | — |
| C-05 | Fig. S5 includes the pump and probe times and shows weak coupling suppresses slow TLSs | no | verdict lowered, Unsupported to Partially Supported; severity kept | Sec. VIII, Fig. S5: supports a contribution; fit cut and threshold are not in it, so exclusivity is not shown |
| C-06 | The paper applies a model relation and says so in the text | yes | none | — |
| C-07 | Fig. S5 shows reduced visibility at 1 ms⁻¹ and can be re-run | no; the review's re-run claim was wrong | verdict lowered to Partially Supported; severity Major to Minor | Sec. VIII and Fig. S5 (p. 11): the curves fall towards 1 ms⁻¹. What remains is wording (visibility, not counts) and an unstated coupling convention; the causal conclusion is carried by C-05 and C-06 |
| C-09 | The slow-TLS signal does rise from 100 to 1000 µs | no; the review used the peak | verdict raised to Supported | Fig. S5b–d, slow side |
| D-02 | The earlier transmon had engineered phonon protection; conclusions do not depend on priority | partly | severity Major to Minor; verdict kept Contradicted | p. 4 ("not specific to fluxonium … rather a general feature") and p. 5 Summary: the conclusion stands, and is supported, once the sentence cites the transmon work |
| D-05 | Memory is measured and 9 % of the band is affected, so history dependence follows | yes, partly | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. S5 said to be irreproducible | reproduced with g/4 | group_C, 05, 06 | C-07 | yes |
| 2 | "Saturation" of the T1 effect | true at the peak only | group_C, 00, 05, 06 | C-09, B-05 | C-09 yes |
| 3 | Fig. 2c numbers | Q ≈ 2.7×10⁶; 30 of 39; 1.4 | group_A, 06 | A-02 | no |
| 4 | Missing credit to the classical model at high frequency | added | group_A, 06 | A-07, A-09 | A-07 yes |
| 5 | Density match called circular outright | outside comparison with [22] acknowledged; flat range 3–4.75 GHz | group_B, 06 | B-08 | no |
| 6 | Slow-TLS cause rated Unsupported despite simulation | Partially Supported | group_C, 06 | C-05 | yes |
| 7 | D-02 severity | Minor; moved to section 4; Major issues renumbered I-1 to I-4 | group_D, 06 | D-02 | no (severity) |
| 8 | "partial" verification with nothing unverified | "all", with the preprint caveat | 06, run.json | — | no |
| 9 | Two claim texts not verbatim | fixed | 02 | A-11, B-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as preprints or arXiv versions, not as published. C-009 is confirmed for what the preprint reports; D-08 stays Cannot Evaluate because the published text of Ref. [9] was not opened. The Fig. S5 re-run and the figure readings are the reviewer's own.
