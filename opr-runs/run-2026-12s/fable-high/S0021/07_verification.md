# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the method, but not the reasoning that produced the review)
Web access: yes, through an allowlist: arxiv.org, api.crossref.org and api.openalex.org were reachable; publisher sites, SSRN and PubMed were blocked

Mechanical checks run first: `verify_citations.py` on `citations.json` (8 records, 8 match, no notice on any); `build_claims.py --paper --write` (43 claim texts, 43 found exactly in the paper text; 0 problems, 0 warnings). `build_claims.py` was run again after the blocks changed.

## 1. Sources

Collection: a search of phases 1 to 6 for citation ids, DOIs, arXiv identifiers and URLs found eight outside sources that the review cites for content, C-001 to C-008, and each has an entry in `citations.json`. The paper's other references appear in the review only as bibliographic records checked in Phase 1 ("by its record title"); they are listed in `01_checklist_and_references.md` and are not relied on for any verdict. Two of those record titles used inside Major blocks were looked up again here and agree: [33] "Grain Boundary Engineering for Achieving High Thermoelectric Performance in n‐Type Skutterudites" (doi:10.1002/aenm.201602582) and [34] "Contributions of chemical potential to the diffusive Seebeck coefficient for bulk semiconductor materials" (doi:10.1140/epjp/s13360-020-00480-y).

All eight sources were opened again in this phase as far as the network allowed, because seven of them are cited inside Critical or Major blocks.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Tan et al., J. Mater. Chem. A 2, 17302 (2014) | abstract | error | unsupported | patched in place: E-03, E-04 and the synthesis said the abstract gives "ZT of 0.6 at 873 K" for "Ag-doped polycrystalline SnS"; the abstract gives "its high ZT of 0.6" with no temperature (873 K belongs to the Seebeck coefficient and thermal conductivity it quotes) and does not say polycrystalline. Statements rewritten; the argument (film ZT of 0.8 to 1.0 exceeds 0.6) survives. Status: corrected |
| C-006 | Li and Yang, Physica E 145, 115521 (2023) | metadata | could not open | | stays unverified; Crossref and OpenAlex hold no abstract, and the only open copy listed is on SSRN (blocked). D-05 stays Cannot Evaluate |

Valid: C-001, C-003, C-004, C-005, C-007, C-008 (6 sources).

What was confirmed for the valid sources:

- C-001 (abstract, OpenAlex): "Here, we report the temperature-dependent interplay of three separate electronic bands in hole-doped tin sulfide (SnS) crystals." and "This enhanced the power factor from ~30 to ~53 microwatts per centimeter per square kelvin (μW cm-1 K-2 at 300 K)". Both statements the review attaches to it (hole-doped crystals; about 30 at 300 K before Se alloying) are in the abstract. The Crossref record holds only the editor's summary. Access level abstract is the level that can be reached.
- C-003 (full text, arXiv v3): abstract quotation verbatim; "a strong enhancement of PFopt in 1D and 2D systems when the ratio L/Λ is smaller than one (L < Λ)" and Λ = 32 nm (Bi), 4.5 nm (Si), 5 nm (PbTe) are in the text; Eq. (5) gives Λ = (2πħ²/k_B T m*)^1/2 as the review uses it.
- C-004 (full text, arXiv): "at room temperature heat is mainly carried by phonons with MFPs ranging from 1 to 30 nm and the MFP values corresponding to 50% κL accumulation are only ~ 5 nm" (Sec. II D, stated for both SnSe and SnS); abstract: "The cross-plane lattice thermal conductivity κL is 40-60% lower than the in-plane values" and "nanostructuring would be difficult to further decrease κL". It also gives hole effective masses for SnS of 1.35, 0.21 and 0.36 m0 along a, b and c, which this phase added to B-04 in place of an unsupported assumption.
- C-005 (full text, arXiv): "In this case, the TDTR signals are most sensitive to the thermal properties in the through-plane direction (Kz and G)."; "For thermally thin films … the measurements of Kz of the film would be challenging due to the low sensitivity to Kz."
- C-007 (abstract, OpenAlex): quotation verbatim; the abstract does not mention energy filtering. Full text (publisher) blocked.
- C-008 (abstract, Crossref): quotation verbatim; article number 78.

All recorded quotations are within the 40-word limit.

## 2. Numbers

Figure values behind the Critical and Major findings were checked against the embedded bitmaps of Figs. 3, 5, 7 and 8 (extracted with `pdfimages`, enlarged three times): every value listed at the head of the group B, C, D and E files agrees with the figures within the stated reading uncertainty. Fig. 1 was looked at for "granular thin films, columnar thick ones": agrees.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-07, F-01: PF change, 813 to 82 nm | −32 %, −34 % (300, 600 K) | −32.5 %, −34.3 % | 23.3/34.5 = 0.675; 13.8/21.0 = 0.657 | yes |
| I-1, D-07: κ change, 813 to 82 nm | −28 %, −29 % (300, 600 K) | −27.6 %, −28.6 % | 2.1/2.9 = 0.724; 1.0/1.4 = 0.714 | yes |
| D-07: "At no thickness or temperature checked is the power factor reduced less" | only 300 and 600 K were checked | 82 nm: PF −32 to −46 %, κ −17 to −29 % at the seven temperatures, PF more every time. 199 nm: PF −14, −13, −8, −8, −21, −36, −27 %; κ −14, −13, −14, −11, −6, −16, −14 % | ratios to the 813 nm values of Figs. 5 and 7 at 300 to 600 K | incomplete: for the 199 nm film at 400 and 450 K PF falls less than κ. Block and synthesis rewritten (correction 1) |
| D-07, F-01: ZT of 82 nm against 813 nm | "lowest at four of seven", "from 500 K both thinner below both thicker" | 0.33/0.36, 0.40/0.49, 0.52/0.57, 0.55/0.67, 0.62/0.93, 0.71/0.91, 0.83/0.90: below at all seven; 82 nm lowest of four at 300, 350, 450, 500 K | Fig. 8 values | yes; "below at every temperature" added |
| F-01: "best film at most temperatures is one of the two thickest" | most | four of seven (300, 500, 550, 600 K); tie at 350 K; 199 nm leads at 400 and 450 K | Fig. 8 maxima per temperature | imprecise; reworded (correction 2) |
| I-1: ZT ranges from 500 K | thin 0.62 to 0.83; thick 0.90 to 1.02 | thin 0.62, 0.71, 0.83, 0.78, 0.69, 0.76; thick 0.92, 1.02, 0.91, 0.93, 0.91, 0.90 | Fig. 8 | yes |
| I-2, B-04: films "9 to 190 times too thick" | 9 to 190 | 8.5 to 189 | Λ = h/(2π m* k_B T)^1/2 = 4.30 nm (m* = m0), 9.62 nm (0.2 m0) at 300 K; 82/9.62 = 8.5; 813/4.30 = 189 | yes |
| I-2, F-02: "lowest subband spacing … under 0.3 meV" | < 0.3 meV | E1 = h²/(8 m* d²) = 0.056 meV (m0) to 0.28 meV (0.2 m0) for d = 82 nm; spacing E2 − E1 = 3E1 = 0.17 to 0.84 meV | h = 6.626e-34, m0 = 9.109e-31 | the number is the subband energy, not the spacing; reworded (correction 3). Conclusion unchanged: both are far below k_BT = 25.9 meV |
| B-04: factor 90 to 460 | 90 to 460 | 92 to 462 | 25.85/0.280; 25.85/0.056 | yes |
| I-2, B-08: rise of S, 300 to 600 K | curve +52 %; films +14 to +28 % | +51.7 %; +13.9, +20.7, +27.7, +28.0 % | 320/211; 303/266, 373/309, 406/318, 402/314 | yes |
| B-03: σ falls by 2.2 to 2.9 | 2.2 to 2.9 | 2.20, 2.82, 2.90, 2.69 | 33/15, 31/11, 34.2/11.8, 35/13 | yes |
| I-3, B-02: PF of the comparison curve at 300 K | 30.7 μW cm⁻¹ K⁻² | 30.7 | (211e-6)² × 6.9e4 = 3.07e-3 W m⁻¹ K⁻² | yes |
| I-3, E-03: thick-film ZT over the curve | 12 to 27 % below 500 K; 27 to 54 % from 500 K | 12 to 27 %; 27 to 53 % | Fig. 8 values over the curve interpolated to 350 … 550 K (0.389, 0.457, 0.529, 0.608, 0.667) | yes, within reading uncertainty |
| I-3, E-03: 82 nm ZT over the curve | 1.07, 1.04, 1.14, 1.04, 1.02, 1.07, 1.17 | 1.06, 1.03, 1.14, 1.04, 1.02, 1.06, 1.17 | 0.33/0.31 … 0.83/0.71 | yes |
| I-3, C-07: 199 nm PF over the curve | below at three of seven | 0.95, 1.03, 1.08, 1.11, 1.12, 0.86, 0.96 | 29.6/31 … 15.3/16 | yes |
| C-07: thick-film PF over the curve | 9 to 46 % | 8.6 to 45.8 % | 27.7/25.5 = 1.086; 27.7/19 = 1.458 | yes |
| I-4, E-01, E-04: ZT of the 616 nm film at 550 K | 1.02 | 1.016 | 27.7e-4 × 550 / 1.5 | yes |
| I-4, E-02, E-04, methods Topic 4: ZT uncertainty | 15 to 20 %; "1.0 ± 0.15 or more" | 13.2 to 15.0 % in quadrature; 22 to 25 % as a plain sum | [(2×5)² + 5² + 7²]^1/2 = 13.2; [(2×5)² + 5² + 10²]^1/2 = 15.0, with the 5 % on S and σ that the block assumes | no: under its own stated assumptions the figure is 13 to 15 %. Corrected (correction 4) |
| I-5, D-03, methods Topic 3: series-resistance fit at 300 K | κ0 = 3.0, R = 1.3e-8; returns 2.04, 2.52, 2.84, 2.88 | κ0 = 3.02, R = 1.31e-8; 2.04, 2.52, 2.84, 2.88 | least-squares line through d/κ against d for the four films | yes |
| I-5: "within 0.1 at 300, 400, 500 and 600 K" | max deviation ≤ 0.1 | 0.06, 0.09, 0.02, 0.05 at those four; 0.05 at 450 and 550 K; 0.22 at 350 K | same fit at each temperature | yes for the four stated; the other three were not reported. Added (correction 5) |
| I-5: interface conductance | about 80 MW m⁻² K⁻¹ | 76 | 1/1.31e-8 | yes |
| I-5, D-02: κ of 82 nm below the curve | 23 to 36 % | 23 to 36 % | 1.0/1.3 = 0.77; 2.1/3.3 = 0.64 | yes |
| D-06: effective mean free path needed | 47 nm; 6 % for Λ = 5 nm | 46 nm; 5.7 % | 1/(1 + Λ/d) = 0.636 gives Λ/d = 0.57; 1 − 1/(1 + 5/82) | yes |
| Other (B-10): intrinsic carriers at 600 K | 6e14 cm⁻³ | 6.5e14 | 2.5e19 × 2^1.5 × exp(−1.2/(2 × 0.0517)) | yes |
| Other (C-02): σ·exp(S/86.2) ratio | 1.5 | 1.46 | 3.2e4 × e^3.596 / (6.9e4 × e^2.448) | yes |
| Other (D-01): κ_e at 300 K | 0.15 to 0.24 | 0.149 to 0.242 | (1.5 to 2.44)e-8 × 3.3e4 × 300 | yes |
| Other (E-05): rise of PF/κ, 300 to 600 K | 1.24, 1.08, 1.23, 1.26 | 1.24, 1.08, 1.23, 1.26 | (13.8/1.0)/(23.3/2.1) and likewise | yes |
| Other (E-04): 813 nm "32 % thicker" | 32 % | 32 % | 813/616 = 1.32 | yes |

## 3. Quotations

Claim texts: all 43 were matched mechanically against the paper's text (43 exact). Quotations from the paper inside the Critical and Major blocks and in the synthesis were compared by hand with the text: all are verbatim (with marked omissions).

Locations: each claim text was matched against the PDF page by page. Seven recorded pages were wrong and one quotation used in the Critical finding was mislocated:

- A-06: text on p. 4 (Fig. 2 is on p. 5); B-11: p. 8, not 9; C-01: p. 8, not 9; C-02: pp. 8-9; C-06: p. 9 (Fig. 5 is on p. 10); C-09: pp. 9-10; D-07: p. 11, not 12.
- "more closely resemble those of bulk materials" is on p. 8, not p. 9 (F-01, B-04, synthesis I-1).

All corrected (correction 6). No quotation was found that is not in the paper.

## 4. Consistency

After the rebuild, verdict, severity and confidence agree for all 43 claims between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (checked by script). Each of the 17 Critical or Major claims appears in exactly one issue heading of section 3. The verdict counts stated in the synthesis (13, 14, 13, 2, 1 of 43) are right. No headline claim breaks the headline rule; no blocked claim is Supported.

One malformed entry: the Basis line of D-05 read "C-006 (not accessible); C-004", which `build_claims.py` turned into the basis "paper: C-006 (not accessible)". Rewritten as "paper: Sec. 3, p. 12 (by citation of [56] only); C-006; C-004".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | "Low-dimensionalization" means film against bulk, not thinner against thicker; every film point in Fig. 8 lies at or above the bulk curve, and the paper itself reports a thickness optimum | yes: block F-01, "Films against bulk"; synthesis I-1 and I-3 | answered with evidence (one sentence added: read this way the claim reduces to E-03, where only the two films the paper calls bulk-like clearly exceed the curve). Severity re-rated: no narrower causal statement is supported, so Critical by the headline rule | — |
| F-02 (Critical) | The mechanisms are offered as interpretation, consistent with the literature the paper cites | yes: the abstract says "primarily attributed" and the conclusion "primarily stems from", p. 13 says "has been proven"; block F-02 shows no measurement targets any mechanism and [C-003] excludes confinement at these sizes | none. Critical by the headline rule | — |
| D-07 (Contradicted, Major) | "Not compromised to the same extent" compares films with bulk: against the curve the 82 nm film's κ is reduced more than its PF, so every film's ZT is above the curve. Within the series, the 199 nm film at 400 and 450 K loses less PF than κ, and the κ error bars cover the 300 and 600 K differences | no: the block checked only 300 and 600 K and called alternatives "not applicable" | answered with evidence and confidence lowered High to Medium. The verdict stays: the sentence says "thickness modulation", and Fig. 8 has the 82 nm film below the 813 nm film at all seven temperatures (PF −39 to −46 % against κ −19 to −29 % at 450 to 550 K, beyond the error bars) | p. 11, the preceding sentence ("significantly lower than the bulk value and decreases markedly with reduced film thickness"), and Figs. 5, 7 at 400 and 450 K for the 199 nm film: these make the comparator and the generality a matter experts may weigh differently, which is what Medium means; they do not rescue the claim for the thinnest film |
| C-08 (Major) | The films' higher S and lower σ than the curve do combine to a higher PF for the thick films | yes: block C-08 grants the arithmetic; the two causal attributions are what is unsupported | none | — |
| B-03 (Major) | Higher S with lower σ than bulk is the usual signature of energy filtering in polycrystalline films | yes: the paper's own Eqs. (4) and (5) give the same signature for a lower carrier concentration, and the reference is hole-doped [C-001] | none | — |
| B-04 (Major) | Confinement is meant at grain-boundary states "similar to those in quantum dots" (p. 6), not across the film thickness | yes: block B-04, "Alternatives" (Fig. 1 shows no nanometre-scale structure; checked on the figure) | none to the verdict; the effective-mass range was an unsupported assumption and now cites the SnS hole masses in [C-004] | — |
| B-08 (Major) | The sentence concerns the films, where grain boundaries exist | yes: the crystal curve in the same figure rises more steeply; Conclusion 2 states the attribution as a finding | none | — |
| B-02 (Major) | "Generally higher" is what Fig. 3 shows; the label of the reference is a detail | yes: the label decides the interpretation, since lower doping alone raises S | none | — |
| C-07 (Major) | Two films are above the curve everywhere and the 199 nm film at four of seven temperatures: "generally" is fair | partly: the narrowing alone would be Minor; the block's weight is that power factors equal to hole-doped crystals need the ordinary explanations excluded | none. Re-rated Major: a substantial result needs evidence it lacks | — |
| E-03 (Major, headline) | All 28 film points lie above the curve; a doped reference makes the comparison conservative | yes: "markedly" fails for the 82 nm film (within 2 to 7 % at five temperatures); a doped comparator makes the film values exceptional, not conservative | none. Major by the headline rule | — |
| E-01 (Major) | The films are polycrystalline (p. 11), hence isotropic on average; combining in-plane and through-plane values is common for films | yes: polycrystalline is not randomly oriented; the thick films are columnar in Fig. 1 and no diffraction is shown | none | — |
| E-02 (Major, headline) | ZT spans 0.62 to 1.02 across thicknesses at 500 to 550 K | yes: narrower statement given. The uncertainty estimate was overstated (correction 4); the gap at 500 and 550 K is one to two times the corrected estimate, at 600 K comparable to it | text corrected; verdict and severity unchanged (Major by the headline rule) | — |
| E-04 (Major) | The value and the ratio are reproduced from the paper's own figures | yes: block grants both; single point, no error bar, mixed directions, doped comparator | uncertainty corrected to ±0.13; the source statement on [8] corrected (correction 7). Severity kept: the paper gives no passage that answers the objection | — |
| D-03 (Major) | The paper says TDTR determines "interfacial thermal conductance" (p. 5) and that its error analysis covers "each sample layer" (p. 6), so interfaces were in the model | partly: the block said only that the paper does not say whether conductances were fitted | answered with evidence: the reply is now stated in the block, with the tutorial's caution on thermally thin films [C-005]; no conductance is reported, so the two readings still cannot be told apart | — |
| D-05 (Cannot Evaluate, Major) | The numbers are taken from a published calculation | cannot be answered either way: [56] could not be opened | none. Stays Cannot Evaluate, Low | — |
| D-06 (Major) | With the mean free paths of [56], an 82 nm film must truncate the dominant phonons | yes: premise unverified; the bulk study opened gives about 5 nm median [C-004]; interface resistance fits as well | none | — |
| A-04 (Major, headline) | EDS shows Sn and S, the films are p-type and the thick films' κ sits on the SnS curve | partly | answered with evidence: one sentence added (these are consistent with SnS but give neither phase fraction nor Sn:S ratio). Major by the headline rule | — |

No severity was changed. One confidence was lowered (D-07).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 compared PF and κ at 300 and 600 K only, said "at no thickness or temperature checked", dismissed alternatives, and was rated High | all seven temperatures given; the 199 nm exception at 400 and 450 K and the bulk-comparator reading stated; Fig. 8 ordering added; confidence Medium; summary and basis rewritten | `03_scrutiny/group_D.md`, `06_synthesis.md` (I-1, Appendix A), `claims.json` | D-07, F-01 | no (confidence High to Medium) |
| 2 | F-01: "the best film at most temperatures is one of the two thickest" | "at four of seven temperatures (the 199 nm film equals or leads at 350 to 450 K)"; synthesis summary "above 500 K" to "from 500 K" | `03_scrutiny/group_F.md`, `06_synthesis.md` | F-01 | no |
| 3 | "lowest subband spacing … under 0.3 meV" is the subband energy | "lowest subband energy under 0.3 meV (spacing to the next subband under 0.9 meV)"; B-04's mass range tied to [C-004]; bound "0.003 electron masses" changed to "0.01" | `03_scrutiny/group_F.md`, `03_scrutiny/group_B.md`, `06_synthesis.md`, `citations.json` (C-004 used for B-04) | F-02, B-04 | no |
| 4 | ZT uncertainty "15 to 20 %", "±0.15 to ±0.2", "1.0 ± 0.15 or more" did not follow from the stated assumptions | 13 to 15 % in quadrature (22 to 25 % as a sum); ±0.13; comparison with the thick-thin gap restated per temperature | `03_scrutiny/group_E.md`, `05_methods.md` (Topic 4), `06_synthesis.md` (I-4), `claims.json` (E-04 summary) | E-02, E-04 | no |
| 5 | series-resistance check reported at four of seven temperatures | the other three added: within 0.05 at 450 and 550 K, within 0.22 at 350 K; R range and conductance range updated | `05_methods.md` (Topic 3), `03_scrutiny/group_D.md`, `06_synthesis.md` (I-5) | D-03 | no |
| 6 | seven claim locations and one quotation location gave the wrong page | pages corrected (section 3 above) | `02_claims_registry.md`, `03_scrutiny/group_B.md`, `group_C.md`, `group_D.md`, `group_F.md`, `00_extraction.md`, `04_references/ref_32.md`, `06_synthesis.md`, `claims.json` | A-06, B-04, B-11, C-01, C-02, C-06, C-09, D-07, F-01 | no |
| 7 | statement attached to C-002 went beyond its abstract ("0.6 at 873 K … Ag-doped polycrystalline SnS") | rewritten to what the abstract says; C-002 status corrected, error unsupported | `03_scrutiny/group_E.md`, `04_references/ref_08.md`, `06_synthesis.md` (I-3), `citations.json` | E-03, E-04 | no |
| 8 | D-05 basis line malformed | rewritten | `03_scrutiny/group_D.md`, `claims.json` | D-05 | no |
| 9 | D-03 and A-04 did not state the authors' strongest reply | reply and answer added | `03_scrutiny/group_D.md`, `03_scrutiny/group_A.md` | D-03, A-04 | no |
| 10 | run record and header | `review.finished` set from the system clock (2026-12-21); synthesis date and citation-verification paragraph updated; verification notes added to each entry of `citations.json` | `run.json`, `06_synthesis.md`, `citations.json` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The corrected source, C-002, is now cited only for "ZT of 0.6", the 1.2 eV gap and "relatively wide", all in its abstract. A search for "0.6 at 873 K" and "polycrystalline SnS" finds the old wording only in the notes that record the correction (`04_references/ref_08.md`, `citations.json`); the remaining mentions of 873 K are the abstract's own values for the Seebeck coefficient and thermal conductivity, and the 873 K of [C-001].

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-006 (the paper's reference [56], Li and Yang 2023): record confirmed only. It is the source of the paper's phonon mean-free-path numbers. Claim D-05 is Cannot Evaluate for this reason. D-06 and the phonon part of F-02 are judged on the paper's own data and on [C-004], not on this source.

Read at a lower level than full text, with verdicts held at Medium confidence for that reason: C-001 (abstract; the sample, doping level and crystal direction behind the digitized comparison curves could not be checked against the source's figures), C-002 (abstract), C-007 (abstract), C-008 (abstract).

Not checked in this phase: the Minor and Cosmetic blocks beyond the mechanical checks and the five numbers sampled in section 2; the paper's references that the review describes by record title only, apart from [33] and [34].
