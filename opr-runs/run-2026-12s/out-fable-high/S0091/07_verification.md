# Verification log

Done in a fresh context: yes. A separate agent did this phase. It had the phase files, the paper and the copies of the sources, and not the reasoning that produced phases 0 to 6.
Web access: yes (arxiv.org, api.crossref.org, api.openalex.org, www.nature.com; the publisher sites of APS, ACS and Science refuse automated requests).

Mechanical checks, run first:

- `verify_citations.py` on `citations.json`: 12 of 12 records match (first author, year and title; for C-003 and C-005 the title was compared by hand because the record carries markup).
- `build_claims.py --paper paper_plain.txt --write`: 53 of 53 claim texts found exactly in the paper's text; 0 problems, 0 warnings. Run again after the corrections of section 6, with the same result.
- Collection: a search of phases 1 to 6 for citation ids, DOIs, arXiv ids, URLs and "et al." found no outside source without an entry in the citations table. The paper's references [33], [35] and [36] are named in the Phase 1 triage with a record check only and are not used for any statement, so they have no entry. Two files in the working copy of sources (arXiv:1208.6319 and s41598-017-04103-y) are cited nowhere in the review.

## 1. Sources

All twelve sources were opened again in this phase: the eight full texts from the copies made earlier in the run (their first pages checked against the recorded titles and authors, and each recorded quotation searched in the text), and the four abstract-only sources (C-001, C-002, C-008, C-009) fetched again from their OpenAlex records. The OpenAlex record of C-003 lists arXiv:2106.10837 as a copy of the journal article, which confirms that the preprint with the different title is the same work.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | [34] Shao et al., Nano Lett. 24, 1231 (2024), as arXiv:2106.10837 | full text | error | unsupported | Patched in place. The review gave the breakdown fields of the source's LSMO-based stack as 12 to 18 MV/cm and concluded that the scans "operate where even the most robust comparable stack breaks down". The source gives 10 MV/cm ("the 10 MV/cm EBD of the LSMO/HZO/TiN heterostructure"), and 12 and 18 MV/cm with reduced polarization, defines breakdown by a leakage current density of 10 A/cm², and says the stack's ferroelectricity stays "relatively stable after applying a 10 MV/cm electric field". The quotations themselves are verbatim. Statements rewritten in B-05, E-05, the methods, the reference note and the synthesis; the argument of E-05 survives (section 5). |
| C-010 | Yin et al., arXiv:2508.21023 | full text | error | unsupported | Patched in place. The review used the 2.1% expansion as an upper bound ("up to 2.1%", "at most 0.5–0.6 nm"). The source gives it for one annealed film that kept the perovskite structure and does not call it a maximum. Reworded as a scale in E-03, the methods, the reference note and the synthesis. The direction (oxygen deficiency expands, so oxidation contracts) is what E-03 rests on, and the source states it. |
| C-001 | [37] Varela et al., Phys. Rev. B 79, 085117 (2009) | abstract | error | unsupported | Patched in place. `05_methods.md` attributed to the abstract the statement that "the ratio varies linearly with Mn valence". The abstract says that "several features" of the Mn L2,3 edge and the O K edge "change linearly with Mn nominal valence"; it does not name the L3/L2 ratio. The sentence now says what the abstract says and takes the ratio's scale from C-011. The use in D-06 already matched the abstract. |

Valid: C-002, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012 (9 sources).

Notes on valid sources:

- C-007: the review said the source "recommends" cross-sectional microscopy after bias-induced changes. The source says such changes "are readily detected via comparison of topographic images before and after surface modification, or via chemical imaging tools such as … focused ion beam milling and scanning transmission electron microscopy". The wording is now "names". Not counted as an error.
- C-012: the quoted clause is a general statement about the L3/L2 ratio method that the source takes from its own reference [23]. D-06 said "In another Mn oxide"; it now says "A study of another Mn oxide notes". The methods file said "in some Mn oxides", which mixed two clauses of the source, and was corrected.
- C-005: the quotation in F-02 ("at 5 C/min …") is as the text extraction gives it; the source prints a degree sign that the extraction drops.
- C-009, C-008, C-002: every phrase quoted from these abstracts is in the abstract as fetched in this phase.
- C-011: the quotation is verbatim apart from the subscript in "L23".

## 2. Numbers

Values read from Fig. 5D and 5G were read again from the 300 dpi crops in this phase; all 30 agree with the Group D table within its stated reading uncertainty of ±0.02.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Group D table, PF | mean 2.78, SD 0.09 | 2.780, 0.089 | mean and sample SD of the nine values | yes |
| Group D table, F | mean 2.39, SD 0.27 (0.09 without R2) | 2.387, 0.269 (0.089) | as above | yes |
| Group D table, PL | mean 2.42, SD 0.27 (0.16 without R1) | 2.418, 0.270 (0.156) | as above | yes |
| Group D table, L | mean 2.56, SD 0.28 | 2.560, 0.282 | as above | yes |
| D-05 | pristine mean 0.67 below 3.45; scanned mean 0.52 below 2.91; change 0.54 against 0.39 | 0.67; 0.52; 0.54 and 0.39 | 3.45 − 2.780; 2.91 − 2.387; 3.45 − 2.91; 2.780 − 2.387 | yes |
| D-05 | more than thirty times the reading uncertainty, three times the text's | 34; 3.0 | 0.67 / 0.02; 0.67 / 0.22 | yes |
| D-06 | Mann–Whitney U = 9 of 81, two-sided p = 0.004 | U = 9; p = 0.0039 | exact enumeration of the 48,620 splits of 18 values into 9 and 9; 190 are as extreme or more | yes |
| D-09, I-3 | variance ratio 9.2; about 60% from R1; 3.1 without R1 | 9.23; 61%; 3.09 | var(PL)/var(PF); (2.89 − 2.418)² over the sum of squares; var(PL without R1)/var(PF) | yes |
| D-08, I-3 | LSMO (001) at 23.04° gives c = 3.857 Å; 3.92 Å would be at 22.67°; difference 0.06 Å (1.6%) | 3.857 Å; 22.67°; 0.063 Å (1.6%) | d = λ/(2 sin θ), λ = 1.5406 Å | yes |
| D-02 | 2.80 nm (8.3%) | 2.80 nm, 8.3% | 36.45 − 33.65; 2.80/33.65 | yes |
| D-11 | range 0.57 Å or 15% | 0.57 Å, 14.5% | 4.25 − 3.68; 0.57/3.92 | yes |
| Group E header | 2.77 × 10²² formula units per cm³; 55.4 O per nm³; 554 and 388 O per nm² | 2.769 × 10²²; 55.4; 554; 388 | 9.68/210.49 × 6.022 × 10²³; × 2 /10²¹; × 10 nm; × 7 nm | yes |
| E-03, I-2 | 0.5–0.6 nm for 25–30 nm of LSMO | 0.53–0.63 nm | 0.021 × 25; 0.021 × 30 | yes |
| E-03 | 28–40% strain if taken up by the YHO | 28%, 40% | 2.8/10; 2.8/7 | yes |
| E-03, I-2 | oxygen needed: 21, 43, 106 per nm²; 3.8%, 7.7%, 19% of the YHO's oxygen | 21, 43, 106; 3.8%, 7.7%, 19.2% | 25 nm / 0.0588 nm³ = 425 formula units per nm²; × Δδ; / 554. The cell volume 0.0588 nm³ is 3.905² × 3.857 Å³ | yes |
| E-05, I-4 | 9–13 MV/cm; 40% more field in a 7 nm film | 9.0–12.9 MV/cm; 43% | 9 V/10 nm; 9 V/7 nm; 10/7 | yes |
| E-06, I-1 | 7.2 × 10⁹ electrons, 1.2 nC; 7 × 10⁷ for 1% | 7.20 × 10⁹, 1.15 nC; 7.2 × 10⁷ | 2 × 554 × 6.5 × 10⁶ nm²; × 1.602 × 10⁻¹⁹ C | yes |
| E-06, I-1 | 30 nA is 1.9 × 10¹¹ electrons per second; 0.04 s; 0.4 ms | 1.87 × 10¹¹; 0.038 s; 0.38 ms | 30 × 10⁻⁹ / 1.602 × 10⁻¹⁹; 7.2 × 10⁹ / 1.87 × 10¹¹; one hundredth of that | yes |
| E-06 | 60 s at 1–2% conducting: of order 10¹¹ electrons, more than ten times the film's oxygen and more than a thousand times a 1% loss; a tenfold faster scan leaves a hundredfold | 1.1–2.2 × 10¹¹; 16–31 times; 1,560–3,120 times; 156–312 times | 1.87 × 10¹¹ × 60 × 0.01 (or 0.02); / 7.2 × 10⁹; / 7.2 × 10⁷; / 10 | yes |
| E-06, strip area | 5 µm × 1.3 µm = 6.5 µm² | 5 µm × 1.1–1.6 µm = 5.3–8 µm² | box height against the 1 µm scale bars of Fig. 2I, 2J and 2K (the three panels differ) | yes, within ±25%, which does not matter to an order-of-magnitude estimate |
| E-06, added in this phase | supply about fourfold larger with the LSMO's oxygen | 3.8 times | (554 + 3 × 30/0.0588) / 554 = 2,085/554 | new |
| E-06, I-1 | 130 µC cm⁻² is 8 electrons per nm², 4 O per nm², 0.7% of the film's oxygen; about a hundred cycles | 8.1; 4.1; 0.73%; 137 cycles | 130 × 10⁻⁶ / 1.602 × 10⁻¹⁹ / 10¹⁴; / 2; / 554; 554/4.06. The 130 is the vertical span of the loop in Fig. S2A (−65 to +65), read again | yes |
| F-05, I-5 | 10 of 10: 95% interval 69–100% | lower limit 69.2% | 0.025^(1/10), exact two-sided binomial | yes |
| F-05, I-5 | Fisher exact, 10/10 against 6/8: p = 0.18; against 4/9: p = 0.011 | 0.183; 0.0108 | two-sided, sum of tables no more probable than the observed one | yes |
| A-04 (other) | 29.80° gives 3.00 Å, not 2.98 Å | 2.996 Å (2.98 Å would be at 29.96°) | Bragg's law, λ = 1.5406 Å | yes |
| F-02 (other) | thirty times the pressure | 30 | 300 mbar / 10 mbar | yes |
| Synthesis §6 (other) | [8] reports about four times the remanent polarization | 4.2 | 36 µC/cm² in the preprint / 8.5 | yes |
| C-05, Fig. 4C | point sweep to about ±13 V | about ±14 V | read again from the crop of Fig. 4C | yes for the argument (higher than any scan bias); the value is nearer 14 than 13 |
| E-05, added in this phase | capacitors cycled to 6–8.5 MV/cm | 6 and about 8.5 MV/cm | field axes of Fig. S2A and S2B, read in this phase (±0.3) | new |

Not recomputed: the 42% of C-02 and the count of nine text-against-figure differences in Methods Topic 7; neither bears on a Major finding.

Figure checks for Major findings, besides the values above: Fig. 2A and 2E (scan 5 is at −9 V and its lower part is roughened), Fig. 2H (about 3 Å at scan 5, 15 Å at scan 6, 22 Å at scan 9), Fig. 2K (current streaks only inside the box; scale 0 to 55 nA), Fig. 3H (1.24 Å rising to about 3.6 Å at scan 14), Fig. 5H (horizontal bands). All are as the review describes.

## 3. Quotations

All 53 claim texts match the paper's text exactly (mechanical check). Every other quoted string of three words or more in the synthesis, the methods, the checklist, the scrutiny blocks and the reference notes (155 strings) was matched mechanically against the paper's text, the source texts and the abstracts fetched in this phase, ignoring spacing and punctuation. Sixteen were not matched. Each was checked by hand: seven are text lying between two quotations that the pattern paired wrongly, and one is the review's own phrase "Established in part"; four are titles of sources; one is the figure label "Scan 5 (-9 V)", confirmed on the image of Fig. 2E; and three are quotations from sources that a line break or markup in the copy hides (the C-001 abstract, and two clauses of C-012), each confirmed by reading the passage. No quotation from the paper was found to be altered or mislocated.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The validator found no claim whose verdict, severity or confidence differs between its block, the synthesis table and `claims.json`. Each of the ten Major claims appears in exactly one issue heading of section 3.2. Two differences between files were found and fixed: `run.json` said citation verification was `partial` while the synthesis said `all`; and the review's end date was 2026-12-20 in `run.json` and 2026-12-21 in the synthesis (the system clock read 2026-12-21 at the end of this phase).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 (I-1), Major | Fig. 2K is its own control: the fresh strip and the previously roughened areas are in one frame with one tip, so a worn tip cannot explain the missing current; and blisters are local, so the tip still touches attached film between them. | In part. The block listed tip wear as open. | Answered with evidence: the block and the synthesis now say the tip still conducts (same frame). The finding stands, because what is not shown is that the film "reverts to an insulating state" and that device leakage is transient: current never flows on attached film at this bias except at the moment of deformation, the blistered spots are lifted off the electrode (Fig. 5C, S7A), and the capacitors "remained leaky" (p. 5). Severity re-rated: the abstract's "leakage which is transient" must be narrowed to one c-AFM map, and survives so: Major. | — |
| E-06 (I-1), Major | The sentence says "contributes", not "is"; and oxygen could come from the LSMO as well as the YHO. | Yes for the first (the block sets "contributes" against the abstract's "produces leakage"). No for the second. | Answered with evidence: the LSMO's oxygen raises the supply 3.8 times, which leaves the shortfall at more than a hundredfold for a 1% loss. Added to the block and the synthesis. Severity re-rated: the abstract's statement survives only as the coincidence of current and deformation: Major. | — |
| C-05 (I-2), Major | The body says "suggest"; the capacitors do show wake-up (Fig. S5) and the PFM loop appears only after scanning. | Yes: the block grants the hypothesis and sets it against the abstract's "Devices exhibiting wake-up show a spatially uniform increase in surface height", for which no device was measured. | None. A stated hedge would make this Minor only if the conclusions kept it; the abstract and conclusion do not. Major. | — |
| E-03 (I-2), Major | The paper does not say the LSMO lattice expands. It ties the height to the new interfacial layer: "This interfacial contrast correlates well with the bias-induced topographical evolution" (p. 10). | In part. The block already says the height must come from the interfacial layer, but the synthesis opened with "The mechanism has the wrong sign", which answers a statement the paper does not make. | Answered with evidence and reworded: the synthesis now says that oxidation cannot itself be the source of the height and that the paper links the height to the layer. The finding stands: the claim says the oxidation is "manifested" as the height, the layer is uncharacterized, and the capacitor case is untested. The abstract's "arising from homogeneous oxidation of the LSMO electrode" survives as a co-occurrence: Major. | — |
| D-12 (I-3), Major | Two independent indicators (EELS scatter and lattice-parameter spread) point the same way in both samples. | Yes: one lamella and one image per sample, the difference in means, the row bands of Fig. 5H (seen again in this phase), no measurement on the optimized film. | None. A headline causal claim that survives as a two-sample association: Major. | — |
| E-04 (I-3), Major | Leakage is a weakest-link property: one oxygen-rich spot under an electrode could make it leak, so nothing "averages out". | No. The block and the synthesis argued only from averaging. | Answered with evidence: with variation on the scale of a lamella (one region in six differs in Fig. 5G), every 30–150 µm electrode holds many regions of each kind, so on either reading all capacitors of a film should behave alike. Block, summary and synthesis reworded. Severity re-rated: the explanation of device-to-device variability, the subject of the title, has no device-level evidence; a substantial conclusion lacks its evidence: Major. | — |
| E-05 (I-4), Major | The ferroelectric region took the same protocol to 10 V and stayed at the ångström scale, so field alone is not the cause; the paper's capacitors run at up to 8.5 MV/cm (Fig. S2B) and reference [34] reports an LSMO stack that survives 10 MV/cm. | In part. The review answered the first point (one region each, thickness of each region not given, the ferroelectric region also starts to roughen). On the second it overstated: "where even the most robust comparable stack breaks down", and in the summary "expected in any case". | Answered with evidence and reworded (see C-003 in section 1). The finding stands on the paper's own data: onset at −9 V sample bias (Fig. 2A, 2E), when the written oxidation would run at the tip; a 40% field difference between 7 and 10 nm; no polarity series. The headline survives as interfacial blistering consistent with gas evolution: Major. Severity not lowered: the passages that answer the overstatement (Fig. S2B; reference [34]) do not show that the blistering is specific to the LSMO's oxygen state. | — |
| F-03 (I-5), Major | The uniform Mn state is shown in Fig. 5D for a ferroelectric sample, and the optimized film is ferroelectric. | No. | Answered with evidence: Fig. 5D belongs to the sample from which the mechanism was inferred, before the process change, and the paper does not say it was grown with the modified cooling. Sentence added to the block. The link between remedy and mechanism has no data: Major. | — |
| F-05 (I-5), Major | "Reproducibly" refers to the ten devices, all ferroelectric. | Yes: the block gives the interval for ten of ten (69–100%) and the comparison with 6 of 8 (p = 0.18), and notes that the earlier films show one film does not predict the next. | None. Survives as one film with ten of ten: Major. | — |
| F-06 (I-6), Major | STEM confirms that the two surface responses reflect different interfacial changes, and the method was used as feedback for a process that worked. | Yes: the block grants the first and notes that the optimized film was never scanned and that the regions were chosen with the device result known. | None. Survives as a strong contrast between two regions: Major. | — |
| D-05, Contradicted, Minor | The sentence cites no figure, and the next begins "Furthermore … (Figure 5D)", so 3.45 and 2.91 may come from other spectra. | In part ("The text may summarize other data; the paper indicates none"). | Answered with evidence: the block and the synthesis now state the possibility. The verdict stands, since the stated values are inconsistent with the only data the paper shows for the same quantity on the same sample states (no point of Fig. 5D is within 0.3 of 3.45). Basis is the paper. Minor, since the direction stands. | — |

No verdict and no severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Breakdown fields of reference [34] given as 12–18 MV/cm; "the scans operate where even the most robust comparable stack breaks down"; "at or above the breakdown fields"; summary: breakdown "expected in any case" | 10, 12 and 18 MV/cm; the scans are above the value for typical Hf0.5Zr0.5O2 and within the range for the LSMO-based stack; the paper's capacitors run at 6–8.5 MV/cm; electroforming "is not excluded" | `03_scrutiny/group_E.md` (E-05, with Fig. S2 added to its basis), `03_scrutiny/group_B.md` (B-05), `05_methods.md`, `04_references/ref_34.md`, `06_synthesis.md` (summary, I-4), `citations.json` (C-003) | E-05, B-05 | no |
| 2 | 2.1% expansion of LSMO used as an upper bound | used as a scale, for a strongly deficient perovskite film | `03_scrutiny/group_E.md` (E-03), `05_methods.md`, `04_references/ref_C-010.md`, `06_synthesis.md` (I-2), `citations.json` (C-010) | E-03 | no |
| 3 | "The mechanism has the wrong sign" answered a statement the paper does not make | "Oxidation of the LSMO cannot itself be the source of the height"; the paper's own link between the layer and the height is acknowledged | `06_synthesis.md` (I-2) | E-03, C-05 | no |
| 4 | Methods attributed "the ratio varies linearly with valence" to the abstract of reference [37] | sentence follows the abstract; ratio scale taken from C-011; C-012 clause restated | `05_methods.md`, `03_scrutiny/group_D.md` (D-06), `citations.json` (C-001, C-012) | D-06 (wording only) | no |
| 5 | Device-to-device argument rested on averaging only | restated to hold for a weakest-link reading as well | `03_scrutiny/group_E.md` (E-04 text and Summary), `06_synthesis.md` (I-3), `claims.json` (rebuilt) | E-04 | no |
| 6 | Tip wear listed as an open alternative although Fig. 2K excludes a non-conducting tip | stated in the block and the synthesis; "fresh-tip scan" dropped from the list of missing controls in the synthesis | `03_scrutiny/group_B.md` (B-05), `06_synthesis.md` (I-1) | B-05 | no |
| 7 | Charge balance counted only the YHO's oxygen; "encloses" for the span of the loop | LSMO's oxygen added (about fourfold); "spans" | `03_scrutiny/group_E.md` (E-06), `06_synthesis.md` (I-1) | E-06 | no |
| 8 | D-05 did not say that the sentence cites no figure | stated, with the reason the verdict stands; "Direction and size … agree" changed to the direction only | `03_scrutiny/group_D.md` (D-05), `06_synthesis.md` (section 4) | D-05 | no |
| 9 | F-03 did not address Fig. 5D as possible evidence | sentence added | `03_scrutiny/group_F.md` (F-03) | F-03 | no |
| 10 | "recommends" for what C-007 names as a way to detect changes | "names" | `05_methods.md`, `06_synthesis.md` (section 2), `citations.json` (C-007 note) | none | no |
| 11 | `run.json`: `citation_verification` was `partial`, `finished` was 2026-12-20 | `all`; 2026-12-21, from `date -u +%F` | `run.json` | none | no |
| 12 | Appendix B and Appendix C of the synthesis | statuses of C-001, C-003 and C-010 set to corrected; two limits added (the reading of the bias convention; what Phase 7 did) | `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the statements corrected above ("12–18", "up to 2.1%", "at most 0.5–0.6 nm", "at or above", "most robust", "average out", "recommends", "expected in any case", "ratio varies linearly"). No source was marked as nonexistent or misattributed, and none was removed. The phrase "wrong sign" remains once, in `04_references/ref_C-010.md`, where it describes the lattice response of LSMO to oxidation and is correct.

## 7. Outcome

Citation verification: all.

Nine sources are confirmed and three are corrected (C-001, C-003, C-010). None is unverified.

Sources still unverified and the statements that rest on them: none. Four sources were read as abstracts only (C-001, C-002, C-008, C-009), and the statements attached to them are limited to what the abstracts say; in particular, whether the paper's EELS procedure matches reference [37] was not checked. C-003 to C-007 were read as preprints, not in their published versions.

Still doubtful after this phase:

- The polarity argument of E-05 reads the Methods sentence ("a DC bias was applied to the sample through the grounded conductive AFM tip, while the LSMO bottom electrode served as the electrical contact") and the axis label "Sample Voltage" as a bias on the LSMO with the tip grounded. The sentence is not cleanly worded; if the convention were the reverse, the onset would fall on the scan at which the LSMO is the anode, and that part of I-4 would fall away. The rest of I-4 would stand.
- The charge balance of E-06 depends on the scan time and on the fraction of the strip that conducts, neither of which is in the paper. It is an order-of-magnitude statement and is labelled so.
- The strip in Fig. 2I–K measures 1.1 to 1.6 µm high depending on the panel; the review uses 1.3 µm.
