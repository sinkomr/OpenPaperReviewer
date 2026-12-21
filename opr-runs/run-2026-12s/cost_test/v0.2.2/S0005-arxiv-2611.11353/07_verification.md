# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the phase files and the paper but not the reasoning that produced them. It re-opened the four sources the review reported as read, re-ran the identifier lookup on every source with an identifier, recomputed the review's numbers, matched the quotations mechanically and by hand, re-read Fig. 2 at 300 dpi (own file names in the work folder), and ran its own scripts for Table I, Eq. 6, the zeros and charges and the moment estimate. The agent that ran this phase is the same model as the one that wrote the review.

## 1. Sources

Only sources whose result is error or could not open are listed; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Ishikawa et al., Solid State Commun. 19, 525 (1976) [7] | metadata (doi.org to the publisher refused; record confirmed with Crossref) | could not open | – | stays unverified; H-01 stays Cannot Evaluate; C-02 and E-01 do not rest on it |
| C-006 | Ishida et al., J. Phys. Soc. Jpn. 54, 2975 (1985) [8] | metadata (publisher host not resolvable/refused) | could not open | – | stays unverified |
| C-007 | Grigoriev et al., Phys. Rev. B 74, 214414 (2006) [9] | metadata (publisher page returned an access refusal) | could not open | – | stays unverified; the C-02 verdict rests on the symmetry argument of S5B |
| C-008 | Matsunaga et al., J. Phys. Soc. Jpn. 51, 1153 (1982) [27] | metadata (publisher host refused) | could not open | – | stays unverified; B-10 stays Cannot Evaluate |
| C-009 | Plumer and Walker, J. Phys. C 15, 7181 (1982) [36] | metadata (publisher page refused) | could not open | – | stays unverified; B-04 rests on the symmetry argument only |
| C-011 | Hamilton, Acta Cryst. 18, 502 (1965) | metadata (IUCr refused) | could not open | – | unverified benchmark; no verdict rests on it |
| C-012 | McCusker et al., J. Appl. Cryst. 32, 36 (1999) | metadata (IUCr refused) | could not open | – | unverified benchmark |
| C-013 | Pérez-Mato et al., Annu. Rev. Mater. Res. 45, 217 (2015) | metadata (publisher refused) | could not open | – | unverified benchmark |
| C-014 | JCGM 100:2008 (GUM) | none (no identifier; not opened) | could not open | – | unverified benchmark |
| C-015 | Campbell et al., J. Appl. Cryst. 39, 607 (2006) [18] | metadata | could not open | – | new entry (cited in Phase 1, P-32, with no table entry); unverified benchmark |
| C-016 | Rodríguez-Carvajal, Physica B 192, 55 (1993) [17] | metadata | could not open | – | new entry (cited in Phase 1, P-26, with no table entry); unverified benchmark |

Valid (opened in full in this run, quotation verbatim and supporting the statement attached to it): C-001, C-002, C-003, C-004 (the four sources the review reported as read; I re-fetched each from arXiv or nature.com, access level full text) and C-010 (opened by Phase 7, arXiv:1810.01328; Phase 1 had left it unopened) — 5 sources.

Notes on the four sources the review reported as read:

- C-001 (arXiv:1605.00936): "A phase shift φ between the moments in the two orbits may exist, the value of which is not provided by the analysis." and "a magnetic moment of m = 0.4 µB per Mn atom at low temperature" are verbatim; the fit table gives m = 0.385(1) µB and φ = −2.04(11)°; "compatible with published neutron diffraction results" is verbatim. The 0.4 µB in [11] is attributed there to a 1966 magnetization study (its ref. 9), not to neutron work; the review's wording was corrected in ref_7, ref_11 and E-01.
- C-002 (arXiv:2209.15468): "the cell parameters a, b, c = 4.7776(1), 4.7823(1), 4.7854(1) Å" and "the R3 crystal metrics fails to describe the experimental peak shapes and thus the rhombohedral solution can be excluded" are verbatim; (c − a)/mean = 1.63 × 10⁻³ recomputed.
- C-003 (arXiv:1606.00154): the abstract sentence and "are situated on an otherwise very steep slope" are verbatim. Its Fig. 1 (20–40 K only) shows the length falling on warming to about 31 K and rising above; the review's remark that it says nothing for or against a maximum near 10 K stands, and the added detail was entered in ref_28, B-09 and B-10.
- C-004 (Sci. Rep. 6, 29109): the quotation is verbatim; the prompt gamma activation result "consistent with a stoichiometric composition within the estimated error of 1.5 at.%" is also present.

Look for unknowable attributions to unopened sources: the review states of [7], [8], [27] only what the paper says they contain (labelled as the paper's description, "not read"); no verdict rests on their content. In ref_9 (Phase 4) the review had written what a web-search snippet "describes" about [9] and concluded that it "concerns the field-applied state, not the zero-field satellites the paper cites it for". That is content of an unopened source and was removed (ref_9.md now says only that nothing was read and that the title indicates an applied-field study). ref_7 had said that [11] "takes the same 0.4 μB … from earlier neutron work"; [11] takes it from a magnetization study; corrected. Record fields (authors, title, venue, year, identifier) of all fifteen entries with an identifier were confirmed with `verify_citations.py` (14 first pass; C-002 flagged "year" because the arXiv posting is 2022 and the PRB paper 2023; the published DOI matches). DOIs for C-011 to C-013 (not in the review): 10.1107/S0365110X65001081, 10.1107/S0021889898009856, 10.1146/annurev-matsci-070214-021008; all match. The review's description of [18] as ISODISTORT is loose: the cited record is the ISODISPLACE paper, which the paper cites for the software suite.

Missing entry added: C-015, C-016 (Phase 1 benchmarks without an entry); C-010 now confirmed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, 06 §3.2 | 0.4371(27) μB, 0.5354(33) | 0.43713(269); 0.53538(330) | weights 1/σ² of 0.4410(56), 0.4426(59), 0.4335(36); mean × √1.5 | yes |
| 0.5354 = √1.5 × 0.4371 | 0.5354 | 0.5353 with the rounded 0.4371, 0.5354 with 0.43713 | 1.224745 × 0.4371 | yes (rounding) |
| E-04 | 2 × 0.4371 = 0.8742; 0.874(5) | 0.8743(54); rms √6 m1k/2 = 0.5354 | 2 × 0.43713; 2 × 0.00269 | yes |
| E-01, Table II values | 0.4391(25); 0.5378(31) | 0.43906(254); 0.53774(312) | weights from 0.4410(56), 0.4426(57), 0.4372(33) | yes |
| A-05, E-02 | weighted mean 0.4388(25); deviations 0.4σ, 0.7σ, −0.5σ; χ² 0.84 | 0.4391(25); 0.3σ, 0.6σ, −0.6σ; χ² 0.82 | as above | **no, corrected** (A-05, E-02, synthesis; small) |
| A-05, I-1 | DMC − HRPT = 5.6σ; intensity ratio 1.16 | 0.0338/0.00615 = 5.5σ; (0.4729/0.4391)² = 1.160 | √(0.0056² + 0.0025²) = 0.0061 | **no for σ (5.5), corrected**; ratio yes |
| E-01 | DMC → 0.579 μB, 8 % higher | 0.4729 × √1.5 = 0.5792; 0.5792/0.5378 = 1.077 (8.2 % above 0.5354) | – | yes |
| E-01 | 34–39 % above 0.4 / 0.385; ×1.8 in intensity | 0.535/0.4 = 1.34; 0.535/0.385 = 1.39; 1.34² = 1.79 | – | yes |
| B-03 | σa/a = 5.5 × 10⁻⁶ | 0.000025/4.552745 = 5.49 × 10⁻⁶ | – | yes |
| B-03 | offset 1.65 × 10⁻³ Å, 3.6 × 10⁻⁴, 66 × | 4.552745 − 4.55109 = 1.655 × 10⁻³ Å; /4.552745 = 3.64 × 10⁻⁴; /0.000025 = 66.2 | – | yes |
| B-05 | ε_sens 6.8 × 10⁻⁵ (paper 6.9); 23 × | (π/180)√(3.4 × 10⁻⁴/(32 ln 2)) = 6.83 × 10⁻⁵; 1.63 × 10⁻³/6.9 × 10⁻⁵ = 23.6 | – | yes |
| B-05, ref_13 | MnGe spread 1.63 × 10⁻³ | (4.7854 − 4.7776)/4.7818 = 1.631 × 10⁻³ | – | yes |
| C-01 | 1.66σ; 1.64σ; 2σ limit 0.014 | 46.9/28.3 = 1.657; 0.0064/0.0039 = 1.64; 0.0064 + 2 × 0.0039 = 0.0142 | – | yes |
| C-04, Topic 3 | ΔS = 41.2, 74.0, 81.8, 60.3 | 1810.00 − 1768.77 = 41.23; 1921.48 − 1847.52 = 73.96; 1617.44 − 1535.62 = 81.82; 1935.06 − 1874.72 = 60.34 | Table S5 | yes |
| C-04 | 2.3 %, 3.9 %, 5.1 %, 3.1 % of S | 2.28, 3.85, 5.06, 3.12 % | ΔS/S_ideal | yes |
| C-04 | scaled 39, 67, 80, 54; ≈ 4σ, 9σ, 11σ, 6σ | 39.1, 67.1, 79.8, 54.0 (ΔS/χ²_free); (x − 17)/√34 = 3.8, 8.6, 10.8, 6.3 | χ² with 17 d.o.f.: mean 17, sd 5.83 | yes |
| C-05 | χ² 1.0685, 1.0547, 1.0683, 1.0258 | 1810.00/1694 = 1.0685; 1768.77/1677 = 1.0547; 1617.44/1514 = 1.0683; 1535.62/1497 = 1.0258 | Table S5, N − npar | yes |
| A-06 | 2θ 11°–96° at 2.45 Å → Q 0.49–3.81; satellites 1.38–3.38 | 0.4916; 3.8117; 2π/4.551 = 1.3806; 2π√6/4.551 = 3.3818 | 4π sin θ/λ | yes |
| G-01 | Q = 2.229 for 39.08° at 1.886 Å | 2.2285 | – | yes |
| G-04 | 0.5333(75) μB; 7.4σ and 4.9σ below 30 | √1.5 × 0.4354 = 0.5333; (30 − 7.75)/2.99 = 7.4; (30 − 11.79)/3.72 = 4.9 | – | yes |
| E-05 | χ² of four amplitudes ≈ 14 | 13.5 (weighted mean 0.4575) | Table S8 amplitudes | yes |
| E-06 | ΔS = 15.6 for six parameters, ≈ 2.7σ | 0.0092 × 1692 = 15.57; (15.6 − 6)/√12 = 2.8 | – | yes (2.8 against 2.7) |
| B-09 (Fig. 2 reading) | fall 10 K → 29 K = 3.4 × 10⁻⁴ Å (7.5 × 10⁻⁵) | 4.55117 → 4.55086 = 3.1 × 10⁻⁴ Å (6.9 × 10⁻⁵); to the minimum at 36–39 K 3.4 × 10⁻⁴ (7.5 × 10⁻⁵) | read at 300 dpi, ticks 142.1 px per 10⁻⁴ Å | **partly: 3.4 × 10⁻⁴ is to the minimum, not to 29 K; corrected** |
| B-09 (Fig. 2 reading) | rise 3 K → 10 K = 5–8 × 10⁻⁵ Å, "2–3 bin errors"; error "± 0.00003 Å near 10 K" | 4.55108 ± 0.00001 (3.8 K) and 4.55110 ± 0.00001 (2.7 K) → 4.55117 ± 0.00001 (9.7 K): 7–9 × 10⁻⁵ Å, 5–8 combined bin errors; the 10 K bar is ≈ ± 0.6 × 10⁻⁵ | markers and caps located in the 300 dpi image | **no, corrected** (drives the re-rating of B-09, section 5) |
| B-09 | step 6 × 10⁻⁵ Å between 17 K and 18 K | 4.55111 → 4.55105 | – | yes |
| E-01 independent moment | 0.52–0.58 μB (0.57, 0.58, 0.55, 0.52) | my own script (below): 0.566, 0.579, 0.551, 0.516 μB for {110}, {111}, {210}, {211} from the mean Table S6 ratios; per dataset 0.50–0.60 | all 8 powder-group members × four arms × two signs, Mn P2₁3 sums, b_Mn = −3.73 fm, b_Si = 4.149 fm, p = 2.695 fm/μB, Mn²⁺ ⟨j₀⟩ form factor (0.772, 0.683, 0.542, 0.485), (1 + (Q̂·k̂)²) summed over the four ⟨111⟩, domain fraction 1/4, nuclear sum from the same x_Mn, x_Si, no Debye–Waller | agree within 3 % of the review's values and within 8 % of 0.535 |
| D-03 (Table I) | 144 products close; ΔΣ 0 for 1, 2, 11, 12; 2/3 for 3, 4, 5, 7; 1/3 for 6, 8, 9, 10 | my own script, operators transcribed from the table: 0 of 144 products fail; sums 0, 0, 2/3, 2/3, 2/3, 1/3, 2/3, 1/3, 1/3, 1/3, 0, 0; sum-preserving set {1, 2, 11, 12} closed | exact fractions, modulo integer translations in all seven coordinates | yes |
| E-03, F-01 (Eq. 6) | Eq. 6 = sum of four helices to 4 × 10⁻¹⁵; mean |m|² = 5.99, max 3.999 | Eq. 5 versus Eq. 6: max difference 4–5 × 10⁻¹⁵ at α0 = 0, 0.003, 0.1, 0.37; ⟨|m|²⟩ = 6.000, max |m| = 4.000 (60³ grid); each arm vector has |v|² = 3/2 and is orthogonal to its k | – | yes |
| F-02 | zeros at (π/2)(1 + 2n); charges (−1)^(nx+ny+nz) | |m| ≤ 9 × 10⁻¹⁶ at all eight points; charge by numerical integral of Eq. 7: +1 for n sum even, −1 odd | – | yes |
| F-03 | zero line lifted: 0.08 at α0 = 0.02 rad; eight points stay zero | 0.0799; |m| < 10⁻¹⁵ at the eight π(nx, ny, nz) | – | yes |

I did not reproduce: the reading of Fig. 8 areas (G-02; not a Major or Contradicted basis) and the FullProf-dependent items (Table S7, S5 sums are taken from the printed tables).

## 3. Quotations

All 44 claim texts were matched with `build_claims.py --paper paper_flow.txt`: 41 exact, 3 matched only without numbers and symbols (A-06, B-03, B-09); I checked those three by hand against p. 16, p. 3 and p. 4 of the PDF and they are verbatim. All quoted passages of the paper in `03_scrutiny/` and `06_synthesis.md` (about 60 quotations longer than four words) were matched mechanically against the paper text, supplement included; the unmatched strings were parsing artefacts of the checker (text between two quotation marks) or the review's own words, and one footnote marker inside a quotation of C-010.

Locations: the claim texts are correct but several page numbers were off by one and were corrected everywhere: the conclusions (A-05, A-06, B-08, D-04, HC-9, Q-10) are on p. 16, not 17; the sentence of B-06 is on p. 17, not 18; D-05 and D-06 are on p. 7, not 8; B-03 is on p. 3, not 4; Sec. VII with the ⟨M_iM_j⟩ passage is on p. 16 (not 16–17); "a few coarse grains" and "impurity-related nuclear scattering" are on p. 14, not 15; the 0.4 µB statement (E-01 basis) is on p. 1, not p. 2; Q-11 is on p. 15; [29] is listed on p. 17. No claim text was mislocated by section.

Values read off figures: Fig. 2 re-read in this phase (section 2; two misreadings corrected). Fig. 3b: the ideal curve is below the free curve at the three {110} maxima by about 6–12 % (review: "about 10 %") — agrees. Fig. 8 not re-read.

## 4. Consistency

`build_claims.py --write` was re-run after all corrections. Before the corrections claims.json (the draft built by the script) and the blocks agreed (0 problems). After the changes: verdicts 34 Supported, 8 Partially Supported, 2 Cannot Evaluate; severities 2 Major, 7 Minor, 1 Cosmetic, 34 none; the synthesis Appendix A table was updated for B-09 and C-03 and now agrees with the blocks and claims.json for all 44 claims. Differences found before editing: none in verdict, severity or confidence; location strings differed from the corrected pages (fixed in the registry and claims.json). Synthesis text referred to "I-1 to I-4" and "four Major"; updated to two Major (E-01, B-06).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Major in the draft) | The sentence is a conditional: if both {100} groups are extinct, then within the eight-parameter mLD2 family the helix is ideal. We say so ("Within the model of Sec. IV B"), we say the data "cannot exclude small departures", and the abstract goes on to say the data "support this ideal limit". | Partly: the review quoted the p. 9 sentence but still rated the abstract wording Major | verdict lowered to Supported (none), confidence Medium; the unquantified bound on departures stays as H-02 (Minor) | Sec. IV C, p. 9: "Within the model of Sec. IV B, simultaneous extinction of both groups selects an ideal transverse circular helix" and "The measurements are consistent with the exact extinction predicted by the ideal helix, but cannot exclude small departures that produce intensities below our detection limit"; S6A last sentence "Finite experimental sensitivity defines a bound about this ideal limit, not a proof of exact zero intensity"; Sec. IV D, p. 12. The conclusion survives because the claim is correct as a conditional and the paper's conclusions state "ideal-helix limit", not an exact helix. |
| E-01 | The error is stated as formal and conditional in S6B; Table II lists the DMC amplitude separately and says it is "a complementary comparison"; the 0.4 μB came from magnetization, a different quantity from the neutron Fourier amplitude. | Yes: Topic 4, E-01 and A-05 give the DMC difference (5.5σ, 8 %), the form-factor gap and the excess over 0.385–0.4 μB; the paper does not discuss the excess or say the error is statistical outside S6B | none; Major kept | The statistical-only wording is in S6B only, while the abstract and Sec. IV C give 0.535(3) without it, and Sec. I quotes 0.4 μB without comparing it; so the paper's conclusions do not carry the limit. Rubric: Major (the headline quantity must be given a wider uncertainty and a comparison, and survives). |
| B-06 | Sec. III states that distinguishing the models "requires comparing the theoretically predicted magnetostrictive distortion with a quantitative experimental detection limit"; Sec. VII says that equal populations of single-arm domains give the same isotropic tensor and that the lattice parameter "does not, by itself, select the number of coherently coexisting arms"; the abstract says only "structural motivation". | Yes: the block quotes these passages and then shows that Sec. VIII (p. 17) states an "argument in favour" among "models giving comparable diffraction fits" without them | none; Major kept | Sec. III p. 3 and Sec. VII p. 16 state the limit, but the conclusion drops it while the set of comparable models includes equally populated single-arm domains, for which Sec. VII says the metric does not discriminate. The rubric's "limit stated by the paper is at most Minor" does not apply because the conclusion goes on to ignore it. |
| B-09 (Major in the draft) | The scan is "consistent with a nonmonotonic lattice response"; we say it does not establish a transition near 10 K and that wavelength variations are not in the pointwise errors; the abstract quotes only the formal precision; and the 3–10 K rise is 5–8 bin errors, not 2–3. | No: the draft misread Fig. 2 (2–3 bin errors; ± 0.00003 Å at 10 K) | answered with evidence (Fig. 2 re-read: 7–9 × 10⁻⁵ Å, 5–8 bin errors) and verdict lowered to Supported (none), confidence Medium | Sec. III, p. 4: "Our diffraction scan is consistent with a nonmonotonic lattice response, but does not resolve this small discontinuity or establish a separate transition near 10 K. Small variations of instrumental wavelength can also affect changes of this size and are not included in the pointwise refinement errors." and Fig. 2. What remains is a limitation the paper states; the scan-order and wavelength controls remain under "Would settle it". |

Re-rating on the rubric tests alone: after the pass there are no Critical findings, two Major (E-01, B-06) and seven Minor (A-05, B-05, B-10, D-04, G-03, H-01, H-02) and one Cosmetic (A-06). H-01 and B-10 are Minor with Cannot Evaluate because the sources were not opened (they could not be raised or lowered by the passage test).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2 misread: 3–10 K rise "2–3 bin errors", "± 0.00003 Å near 10 K"; the 10→29 K fall given as 3.4 × 10⁻⁴ Å | rise 7–9 × 10⁻⁵ Å = 5–8 bin errors; 10 K error ± 0.6 × 10⁻⁵ Å; fall 3.1 × 10⁻⁴ Å (3.4 × 10⁻⁴ to the minimum) | 00_extraction, 03_scrutiny/group_B, 04_references/ref_28, 05_methods, 06_synthesis | B-09 | yes: Partially Supported/Major → Supported/none (defence pass, section 5) |
| 2 | C-03 rated Major although the paper states the scope and the detection limit itself (rubric: stated limitation is at most Minor, and the conclusions do not ignore it) | verdict Supported, none, Medium; concern moved to the note and H-02 | 03_scrutiny/group_C, 06_synthesis, claims.json | C-03 | yes: Partially Supported/Major → Supported/none |
| 3 | HRPT weighted mean 0.4388(25), deviations 0.4/0.7/−0.5σ, χ² 0.84, DMC 5.6σ | 0.4391(25), 0.3/0.6/−0.6σ, 0.82, 5.5σ | 03_scrutiny/group_A (A-05), group_E (E-02), 06_synthesis | A-05, E-02 | no |
| 4 | Page numbers off by one for Sec. VIII, Sec. VII, Table I text, B-03; p. 15 for p. 14; p. 2 for p. 1 | corrected as in section 3 | 00_extraction, 02_claims_registry, 03_scrutiny/group_A, group_B, group_D, group_E, 05_methods, claims.json | A-05, A-06, B-03, B-06, B-08, D-04, D-05, D-06, E-01 | no |
| 5 | ref_9: attributed to the unopened source what a web-search snippet "describes" and drew a conclusion about its relevance | removed; only the record and the title are stated | 04_references/ref_9 | C-02 (unchanged, rests on S5B) | no |
| 6 | ref_7: said [11] takes the 0.4 µB "from earlier neutron work"; [11] takes it from a 1966 magnetization study | corrected in ref_7, ref_11, E-01 | 04_references/ref_7, ref_11, 03_scrutiny/group_E | E-01 | no |
| 7 | "web search" statements for sources that were not opened (ref_7, ref_27) | replaced by "only the bibliographic record was confirmed" | 04_references/ref_7, ref_27 | – | no |
| 8 | [12] left unopened although the arXiv version is reachable | opened; confirmed (C-010); new ref_12.md | 04_references/ref_12, 06_synthesis, citations.json | H-01 (still Cannot Evaluate: priority rests on [7]–[9]) | no |
| 9 | Phase 1 benchmarks [17], [18] had no entry in the sources | C-015 and C-016 added (metadata, unverified) | citations.json, 06_synthesis (App. B) | – | no |
| 10 | Synthesis: C-ids listed in the wrong order for [9] and [27]; "I-1 to I-4"; summary with four Major; sources-not-opened list | corrected; two Major; list updated | 06_synthesis | – | no |
| 11 | ref_28: said the source "does not address" the 10 K region without noting that its Fig. 1 starts at 20 K and shows the contraction to about 31 K | added | 04_references/ref_28, 03_scrutiny/group_B (B-09, B-10) | B-10 stays Cannot Evaluate ([27] not opened) | no |

Final sweep: after corrections, a search of every phase file for the old values ("0.4388", "5.6σ", "2–3 bin errors", "± 0.00003", "p. 18", "web search snippet", "Partially Supported … Major" for B-09 or C-03) and for any use of a source marked as an error found none still in use. No source was marked as an error (citation errors: none); the unsupported content was the snippet-based statement on [9], now removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-005 [7]: the paper's historical account (satellites, 180 Å period, plane inferred from magnetization, 0.4 µB), the SANS premise for excluding mLD1 (C-02), H-01.
- C-006 [8]: background for H-01.
- C-007 [9]: the small-angle premise for excluding mLD1 (C-02 rests also on S5B, so it stays Supported, Medium).
- C-008 [27]: the comparison of the a(T) curve with Matsunaga et al. (B-10, Cannot Evaluate).
- C-009 [36]: the magnetoelastic framework (B-04, B-06; the B-06 finding does not depend on its content).
- C-011 to C-016: benchmarks for checklist items P-25, P-26, P-28, P-30, P-31, P-32; no verdict rests on them.
- [29] (private communication) cannot be read.
