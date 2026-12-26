# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-011 (11 sources). `verify_citations.py`: 11 records match (the C-009 reference was given without its subtitle; added). Recorded quotations for C-001 to C-006, C-008 and C-011 matched against the read copies; the abstracts behind C-007, C-009 and C-010 re-fetched from OpenAlex. The statements resting on C-002 (metal–air participation 40–60 times smaller) and C-005 (TiN-seed Qi 0.91×10^6 with 2 sccm N2; 0.13×10^6 for Ta on TaN, second batch; distorted line in Si; 600 °C film mostly α-Ta) were read in the source text. C-011 carries a publisher correction, not read; only circle fitting rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-1 (old) | quoted QTLS,0, nc plus constant: max deviation 35 %, 65 %, 16 % | at least 18 %, 21 %, 15 % (TaN, TaN/Ta, buffered) | curves re-digitised from the embedded 744-px image; constant chosen to minimise the maximum deviation, 6 GHz. The old values used the mean residual loss as the constant, not a best fit | no; replaced |
| B-05 | square-root law, all parameters free (not computed before) | max 8.5–13 %, rms 3.8–6.6 % | least squares on log Qi, QTLS,0, nc, constant free | new |
| B-05 | free exponent: 0.5–2.5 %, β 0.13–0.17 | rms 1.0–1.6 %, max 4 %, β 0.14–0.18 | same, β free | close; restated |
| B-06 | F·δ within 10–20 % of quoted | 1.63, 1.32, 10.3×10^5 against 1.64, 1.36, 9.06×10^5 (1–14 %) | free-exponent fit, 6 GHz | roughly; restated |
| B-07 | nc ≈ 500, 560, 3 | 425, 590, 3.6 | free-exponent fit | roughly; restated |
| B-07 | (not tested before) quoted QTLS,0, nc held, exponent free | max 4.6–7.4 % at 4 GHz, β 0.15–0.30; 5–13 % at 6 GHz | β and constant free | new: the quoted values are largely compatible with a free-exponent law |
| A-06 | 34–37 µΩ·cm | 34.4–36.8 µΩ·cm | 3.55 Ω × 2.36 (2.41) × 300 µm × 205 (215) nm / 1500 µm | yes |
| A-06 | TaN 776 µΩ·cm | 775 µΩ·cm | 255 Ω × 0.76 × 300 µm × 200 nm / 1500 µm | yes |
| C-01 | TaN ≈18 nm, Ta ≳470 nm (a); TaN ≈33 nm, buffer ≈68 nm (b) | ≈19, ≈480; ≈33, ≈70 nm | scale bars 41 px in both overviews; bands 8, 196, 27, 57 px | yes |
| C-01 | 10 nm panels: TaN ≈4 nm, buffer ≈9 nm | 3.8–4.5 nm, 8.5 nm | bars 78–79 px | yes |
| B-03 | ratio 3.8–4.2 | 3.84, 4.17 | 5.88/1.53, 5.88/1.41 | yes |
| A-05 | factor about 70 | 72 | 255/3.55 | yes |

The Fig. 3(a)/(b) fringe difference (crossed against mainly one set) was checked on an enlargement.

## 3. Quotations

All 35 claim texts matched against the plain-text extraction: 34 exact; C-03 was broken by the column layout and was checked by hand (correct). D-04's quotation had omitted the paper's opening words "This lets us assume that"; restored in the registry and the block.

## 4. Consistency

Scrutiny blocks, Appendix A and `claims.json` agree after the changes below; `claims.json` was rebuilt with `build_claims.py`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | A saturation law with free exponent and residual loss was fitted; Eq. (1) is the textbook short form. The Qi results do not use it | partly | severity lowered Major → Minor; verdict stays Contradicted | Abstract, Fig. 2 caption and §IV rest on single-photon Qi (1.53, 1.41, 5.88×10^5), not on the fits, so every conclusion stands once the law is stated |
| B-06 | The quoted QTLS,0 follow from such a fit and the ordering is what matters | partly | severity lowered Major → Minor | §IV states no QTLS,0; Fig. 2 points show the ordering directly |
| B-07 | nc of the buffered stack is far lower in any such fit | no | verdict Unsupported → Partially Supported; severity Major → Minor | Fig. 2 (buffered curve rises from the lowest photon numbers while the others plateau); §IV and Abstract do not use nc |
| D-04 | The paper offers it only as an assumption | no | severity lowered Major → Minor; verdict stays Unsupported | §III.B "This lets us assume …" and "we hypothesize"; neither Abstract nor §IV repeats the metal–air attribution |
| C-03 | Fig. 3 caption and the earlier inverse-FFT work [35] support disorder | yes (disorder), lattice defects not identified | none (headline claim holds in narrower form: Major) | — |
| C-05 | No mottling is visible with the buffer | yes, I-1 | none | — |
| C-06 | The TaN-only film has the same interface by construction (§III.C, early stages of growth) | now stated | answered with evidence; verdict kept, since it was not imaged and the claim says TEM and EELS show it | — |
| D-01 | Paired design: the buffer changes the metal–substrate side only; Ta on TaN was low on a second batch [C-005] | partly | batch replication added; none | — |
| D-02 | Equal Qi for very different films and top surfaces rules out bulk | yes: bulk is disfavoured, the interface is inferred | none | — |
| D-05 | Wording is "suggests", with a caveat on direct proof (§IV) | now stated | none: the conclusion goes on to name nitrogen-related defects and recommends preventing them | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Deviations of 35/65/16 % came from a constant that was not a best fit, and overstated the mismatch | replaced by best-fit values; overlay figure redrawn | group_B.md, 06, 05, figures | B-05 | no |
| 2 | "Quoted nc values do not stand / are not reproducible" was too strong: a free-exponent law largely recovers the quoted QTLS,0 and the contrast in nc | B-06, B-07 restated; issue moved to Minor; summary rewritten | group_B.md, 06, 05 | B-05, B-06, B-07 | B-07 yes |
| 3 | D-04 quoted without the paper's hedge | quotation extended; severity Minor | 02, group_D.md, 06 | D-04 | severity only |
| 4 | D-03, D-04 listed as blocked although each fails on its own | Blocked-by lines removed | group_D.md | D-03, D-04 | no |
| 5 | Replies from the paper and [35] not recorded | added to C-06, D-01, D-05 and the synthesis | group_C.md, group_D.md, 06 | C-06, D-01, D-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. A-08 stays Cannot Evaluate because only the abstract of [30] (C-007) could be read; several sources were read as preprints, as noted in `citations.json`.
