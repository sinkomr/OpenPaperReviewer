# Verification log

Done in a fresh context: yes
Web access: yes

Steps run: the record lookup (`verify_citations.py`: 5 of 5 records match) and the claim check (`build_claims.py --paper paper_plain.txt`: 26 of 29 claim texts exact, 3 not found, checked by hand in section 3). Sources were re-opened in this phase: C-001 (arXiv 1408.0379 PDF, full text), C-002 (arXiv 2008.03005 PDF, full text), C-003, C-004 and C-005 (Crossref records; C-005 also the Nature open-access page, full text searched). All numbers below were recomputed in a new script, not from the review's scratch calculations.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Ahmad et al., J. Phys.: Condens. Matter 32, 415606 (2020) | abstract (IOP full text refused, HTTP 403) | could not open (full text); record valid | none | kept as is: the review already says the verdict on its use in C-03 is Could not access and uses it only for what the abstract states (DFT of spin polarisation and half-metallicity of Co2FeAl under strain); C-03 does not rest on it alone (C-004, C-005) |

Valid: C-001, C-002, C-004, C-005 (4 sources), and C-003 as a record. Findings per source:

- C-001 (Gueye et al.): record matches (Crossref; arXiv 1408.0379v1). The quotation is in the abstract. Full text re-read: Ms ≈ 820 emu/cm³, E = 243 GPa, Kperp = 53 × 10⁴ erg/cm³ (= 5.3 × 10⁴ J/m³), λ ≈ 14 × 10⁻⁶ (13.8 × 10⁻⁶ by the direct fit), positive sign stated. One detail: the paper under review uses E_f = 234 GPa and cites this work for it; Gueye gives 243 GPa (a likely digit transposition, 4%, no effect on a finding). Added to the note of C-001.
- C-002 (Mahfouzi et al.): record matches; the quotation is in the abstract; Fig. 3b compares calculated λs with the experimental Co2FeAl value of Gueye et al. (its ref. 67). It does not state a sign for Co2FeAl that I could check in the text, so the review's D-01 literature line, which listed it as support for a positive λ, was corrected (see section 6).
- C-004 (Martinez Outomuro et al.): Crossref abstract re-read; Co/Pt multilayers on polyimide, anomalous Nernst effect "increasing by over 30% under compression while decreasing under tension" (a transport quantity). Not Heusler, not Ms. "Does not support" stands at abstract level.
- C-005 (Oh et al.): Nature page re-opened; no occurrence of Heusler, Co2FeAl, CoFeAl or Nernst; the passages on exchange, orbital hybridisation and magnetostriction (Sec. on electronic origins) give no Ms-against-strain trend for any alloy. "Does not support" stands at full-text level.
- Record fields for all five (authors, title, venue, year, identifier) match Crossref; the reference numbers [24], [25], [26], [47], [48] of the paper correspond to C-003, C-004, C-005, C-001, C-002.

## 2. Numbers

Figure values were read again from the cropped images (f4a, f4b, f4c, f5a, f5b, f3a) and SM Fig. S8 for the values on which a Critical or Major finding rests. Reading uncertainty is ± 0.05 × 10⁵ A/m (Ms), ± 0.01 × 10⁶ J/m³ (Ku), ± 0.02 (Mr/Ms), ± 2 units on the S8 field axis.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-3: Ms change at ±0.25% | −21.9% and +14.0% | −21.9% and +14.0% (+0.03: −0.3%, +0.12: −7.4%, −0.03: −1.8%, −0.12: +1.6%) | 7.98/10.22 − 1; 11.65/10.22 − 1 | yes |
| C-01, E-04: moment per formula unit | 5.08 µB at 0%, 5.8 µB at −0.25% | 5.075 and 5.785 µB (3.96 at +0.25%) | V = a³/4 = 5.69³/4 = 46.06 Å³; Ms·V/µB = 10.22 × 10⁵ × 46.06 × 10⁻³⁰ / 9.274 × 10⁻²⁴ | yes |
| C-01: ratio to the model's 1.98 µB | 2.6 times | 5.075/1.98 = 2.56 | | yes |
| C-01, I-3: moment per transition-metal atom | 2.7 µB (2.3–3.1 for ± 15% atomic volume) | 2.69 (2.29–3.09) | n = 0.471/(11.5 Å³); 10.22 × 10⁵/(n µB); with 9.78 and 13.22 Å³ for the range. At the model volume with 2 TM atoms per 4-atom cell: 2.54 | yes (the 11.5 Å³ is an assumption, stated in the review) |
| C-01, I-3: Gueye comparison | ≈ 1.36 µB per TM atom | 1.39 µB (4.16 µB/f.u.) | 8.2 × 10⁵ A/m, a = 5.73 Å, 4 f.u. and 3 TM atoms per f.u. | slightly: corrected to 1.39 (ratio 2.7/1.39 = 1.9, still "twice") |
| C-01, I-3: volume change for 0.25% uniaxial strain | ≈ 0.1% | 0.1% | ε(1 − 2ν) = 0.25 × 0.4 | yes |
| C-01, I-3, C-03: Co2FeAl DFT moment change over +5% (Fig. 5a) | 0.3%; "rises by 0.015 µB" | 5.000 to 5.021 µB: +0.4% (+0.02 µB) | read from f5a | no: corrected to 0.4% and 0.02 µB (the contrast with 14–22% stands) |
| C-01: Al2CoFe model slopes (Fig. 5b) | −25% per +1%, +59% per −1% | −25.3% and +58.6% | (1.48 − 1.98)/1.98; (3.14 − 1.98)/1.98 | yes |
| C-01 check 3, D-02: saturation fields in SM Fig. S8 | 13, 8, 15 mT; ≈ 1% of µ0Ms | 13, 8, 15 (± 2) on the axis as labelled; µ0Ms = 1.284, 1.003, 1.464 T; ratio 0.0101, 0.0080, 0.0102 | µ0Ms = 4π × 10⁻⁷ × Ms | numbers yes; interpretation changed (see section 5, D-02): the factor 100 at all three films points to a field axis in units of 100 mT |
| D-02: implied µ0Hs = 2Ku/Ms | 1.72, 1.40, 1.37, 1.25 T; 1.61, 1.48, 1.65 T | same | 2 × 0.88 × 10⁶ / 10.22 × 10⁵ = 1.72 T, etc. | yes |
| D-02: Ku/(µ0Ms²/2) | 1.34, 1.10, 1.16, 1.25, 1.28, 1.14, 1.13 | same | µ0Ms²/2 = 6.56, 6.52, 5.62, 4.00, 6.33, 6.77, 8.53 × 10⁵ J/m³ | yes |
| D-02: Ku from the printed S8 saturation fields | not stated before | 6.6 × 10³, 3.2 × 10³, 8.7 × 10³ J/m³ as labelled (mT); 6.6, 3.2, 8.7 × 10⁵ J/m³ if the axis is in units of 100 mT, against 0.88, 0.50, 0.96 × 10⁶ in Fig. 4b (24%, 36%, 9% lower) | ½ µ0Hs Ms | added to the review |
| D-02: Ku from in-plane MOKE hard-axis fields | 5–10 × 10³ J/m³ (0%), 2–6 × 10⁴ J/m³ (±0.25%); factor 15–170 | 7.7 × 10³ (15 mT, Ms 10.22 × 10⁵); 3.0 × 10⁴ (75 mT, 7.98 × 10⁵); 3.5 × 10⁴ (60 mT, 11.65 × 10⁵); Fig. 4b divided by these: 114 (0%), 17 (+0.25%), 27 (−0.25%); the review's 15–170 covers the reading range | ½ Ms µ0Hs | yes |
| D-02: share of the fall of Ku at +0.25% carried by the shape term | not stated | µ0Ms²/2 falls 6.56 → 4.00 × 10⁵ (−2.56 × 10⁵); Ku falls 0.88 → 0.50 × 10⁶ (−3.8 × 10⁵); ratio 0.67 | | added |
| D-03: stress values (ν = 0.3, E = 234 GPa) | 0.077, 0.309, 0.643 GPa | 0.0771, 0.3086, 0.6429 GPa (ν = 0.33: 0.0788, 0.3151, 0.6565) | σ = Eε/(1 − ν²) | yes |
| D-03: plotted stress (6.4, 25.7, 53.6) against the formula | ≈ 83 times; reproduced by E ε[%] (1 − ν²) | ratios 83.0, 83.3, 83.4 (ν = 0.3); E ε[%](1 − ν²) = 6.39, 25.55, 53.23 (plot reading 6.4, 25.7, 53.6) | 234 × 0.03 × 0.91 = 6.39, etc. | yes |
| D-03: slope in Fig. 4c | −4.5 × 10³ J/m³ per plotted unit | −4.51 × 10³ (least squares on the three points read; intercept 0.749 × 10⁶); −4.53 × 10³ from the fitted line (6.5, 0.72) to (53.5, 0.507) | | yes |
| D-03: λ if the unit is GPa | 4.5 × 10⁻⁶ (without 3/2), 3.0 × 10⁻⁶ (with 3/2) | 4.53 × 10⁻⁶ and 3.02 × 10⁻⁶ | 4.53 × 10³/10⁹; /1.5 | yes |
| D-03, I-5: λ with the stated formula | ≈ 2.5 × 10⁻⁴, negative sign; about 50 times larger | slope 4.53 × 10⁻⁶ × 83 = 3.76 × 10⁻⁴; /1.5 = 2.5 × 10⁻⁴; ratio to 4.8 × 10⁻⁶ = 52 | the plotted numbers are 83 times the GPa figures | yes |
| D-03 (new): strains that would make the plotted values true stresses | not stated | 2.5%, 10%, 21% | ε = σ(1 − ν²)/E with σ = 6.4, 25.7, 53.6 GPa | added (the "other unit" reply does not hold) |
| D-01, I-5: stress at −0.03% | 77 MPa | 77.1 MPa | 234 × 10⁹ × 3 × 10⁻⁴/0.91 | yes |
| D-01, I-5: λ needed to reverse the axis at −0.03% | ≳ 4–9 × 10⁻⁵, 9–18 times 4.8 × 10⁻⁶, 3–6 times 14 × 10⁻⁶ | 4.4–8.8 × 10⁻⁵; 9.2–18.4 and 3.2–6.3 times | K0 = ½ Ms µ0Hk = 5.1 × 10³ to 1.02 × 10⁴ J/m³ (Hk 10–20 mT); λ = K0/(1.5 σ) | yes |
| E-02, I-4: Table I site sums against Fig. 5b | up to 0.8 µB; +0.80 at 0%, −0.50 at −1%, −0.38 at −5%, −0.11/−0.02 at +1/+5% | Co+Fe: 1.179 (0%), 3.637, 3.616, 3.598, 3.561, 3.526 (−1 to −5%), 1.592, 1.885, 1.746, 1.654, 1.408 (+1 to +5%); Fig. 5b reading 1.98, 3.14, 1.48, 1.40, 1.39: differences +0.80, −0.50, −0.38 (−5%), −0.11 (+1%), −0.02 (+5%), and −0.49, −0.35, −0.26 at +2, +3, +4% | | yes; the tensile site sums are non-monotonic while Fig. 5b is flat from +2%: one sentence added to E-02 |
| E-02: Co2FeAl site sum | 5.30 against 5.000 | 2 × 1.169 + 2.964 = 5.302 | | yes |
| F-01, A-01: Co:Fe in the film | 1.57:1 | 28.8/18.3 = 1.574 | | yes |
| C-01 alt. (ii): −22% as thickness | 5.5 nm | 25 × (1 − 7.98/10.22) = 5.48 nm | | yes |
| E-04: DFT strain against experiment | 4–20 times | 1/0.25 = 4; 5/0.25 = 20 | | yes |

Every figure on which a Critical or Major finding or a Contradicted verdict rests was recomputed. Two corrections to values (0.3% to 0.4%, 0.015 to 0.02 µB; 1.36 to 1.39 µB) do not change a verdict. The stress, slope and λ calculations of D-03 are right under the SM's stated formula and values.

## 3. Quotations

The script matched 26 of 29 claim texts exactly. By hand, the three unmatched ones are verbatim in the PDF text and differ only by line-break hyphenation: B-01 ("hard-axis-" / "like response"), E-02 ("site-" / "projected"), E-08 ("crystal-" / "field"). All three are correctly located (p. 3 left column; p. 4 left column; p. 4 right column). A second pass matched every quotation of 25 or more characters in all phase files against the paper text, the SM source and the source texts (hyphens and spaces ignored). Not verbatim and corrected:

- 03_scrutiny/group_F.md, F-01: the paper reads "inverse-Huesler"; the review had silently corrected it inside a quotation. Now "[sic]".
- 03_scrutiny/group_E.md, E-08: "compression broadens, tension sharpens" was a paraphrase in quotation marks. Quotation marks removed.
- 03_scrutiny/group_C.md, C-03: "opposite to commonly reported" was a shortened quotation; now "opposite to the behavior commonly reported".
- 00_extraction.md: three paraphrases in quotation marks ("negative formation energy", "fundamentally alters", "U does not matter") reworded or corrected to the paper's words ("fundamentally alter").
- 06_synthesis.md I-2: DFT "reveals" corrected to "reveal" (the abstract's word).

No claim text is mislocated. B-01's registry location "Fig. 2b–d" differs from the paper's own "Fig. 2 (b) and (c)" (the paper's text has the panel letter wrong; panels b and d show the compressive loops); the review is right. The paper says "Table I in SM", but Table I is in the main text (p. 4); the review cites Table I as the paper's table, which is correct.

## 4. Consistency

Verdict, severity, confidence and tier of all 29 claims were compared between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (rebuilt from the blocks with `build_claims.py --write`): no difference before or after the corrections (29 rows compared by script, 0 mismatches). Group summaries recounted: Group D now 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted; Group E now 2 Supported, 5 Partially Supported, 3 Unsupported; Groups A, B, C, F unchanged. `claims.json` totals after the corrections: 12 Partially Supported, 9 Unsupported, 7 Supported, 1 Contradicted; severities 4 Critical, 10 Major, 8 Minor, 7 none. The headline table in the synthesis (Section 9) was updated for E-06.

## 5. Defence pass

Rated again on the rubric's tests alone. The rule on limitations that the paper states itself was applied to F-01, E-04, E-06, E-09 and A-02; the headline rule to the ten headline claims.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Critical) | Fig. 5a against 5b is a within-paper comparison of stoichiometric and Al-rich cases, and the intro cites [24–26] for the conventional trend; the contrast is stated as a trend "typically reported" | yes, in C-02 and C-03 (the DFT comparison is a calculation not an experiment; the cited sources do not report the trend) | none; Critical kept: no narrower form of "fundamentally modified in the Al-rich regime" has evidence, only one composition is measured (SM Fig. S5) | — |
| F-02 (Critical) | Same as C-02; DFT plus experiment together "demonstrate" tuning | yes | none; Critical kept | — |
| F-01 (Critical) | The paper says the models "do not represent the exact amorphous structure" and presents them only as representative of local motifs (p. 4, left column) | partly: the review quotes the limitation but did not apply the rule on limitations a paper states itself | answered with evidence: the rule does not lower the rating because the title, abstract and p. 6 summary go on to use the model's local order as the film's ("inverse-Heusler-like local order"); sentence added to F-01 and I-2. Critical kept (no narrower form with evidence) | p. 4, left column (limitation stated) against title and abstract (conclusion ignores it) |
| F-03 (Critical) | "A route toward" is aspirational; Table I shows sublattice compensation and bending changes the easy axis | yes (no repeated strain switching shown, compensation only in the model) | none; Critical kept: the narrower form that stands (bending rotates the easy axis) is B-01, and a route to programmable functionality has no evidence in any form | — |
| E-06 (was Critical) | p. 4: "The origin of this inversion can be traced to the instability of the antiparallel Co-Fe alignment"; Table I, Fig. S9 and the Landau model give the mechanism in the model | partly: the review's four-link chain covers the film link, the PDOS, Landau and U; its own strongest reading is a narrower form that stands | severity lowered to Major, verdict to Partially Supported (headline rule: a narrower form stands, the model-level origin via the Co-moment sign change; the named exchange-against-crystal-field competition and the link to the film remain unestablished) | p. 4, right column ("The origin of this inversion can be traced to…"); Table I; E-05 Supported |
| C-01 (Major) | Ms measured by SQUID after subtracting the substrate; the trend is monotonic and the sign opposite to expectation; SM S2 gives the deposition method | yes (separate depositions, no replicates; alternatives; the volume argument) | none for the rating; the review's third check (out-of-plane loops saturate at 1% of µ0Ms) was reinterpreted: a factor of 100 at all three films points to a mislabelled S8 field axis, so it no longer counts against Ms; the other checks (separate films, size against 0.1% volume change, 2.7 µB per TM atom) are unaffected | SM Fig. S8 (axis); SM S2, Table S1 and S7 (separate films) |
| A-02 (was Major) | The statement describes the deposition condition (p. 2; SM S1), and the models are explicitly not the amorphous structure | partly | severity lowered to Minor: no result of the paper (MOKE, SQUID, Table I) depends on the film being amorphous; its use as a premise for the ordered model is already carried by F-01 (Critical) and E-06 | p. 2, left column; SM S1; p. 4, left column ("do not represent the exact amorphous structure") |
| B-06 (Major) | SM S2: "all applied deformations are within the elastic limit of the substrate, ensuring reversible strain"; MOKE films are bent after deposition (Method 1), so release restores them | yes (no release data; Ms comes from separate films) | none; Major kept: the reversibility of Ms tuning, stated in the paper's summary, cannot follow from separate films, and it must be removed from the conclusion | SM S2 and Table S1 |
| C-03 (Major) | The conventional picture is textbook band theory (p. 1); [24] is a DFT study of Co2FeAl under strain whose full text may show moment trends | yes: [24] is marked Could not access; [25], [26] do not report a Heusler Ms trend | none; Major and Medium confidence kept, and the statement that rests on [24] stays marked as abstract-level in the synthesis | p. 1, right column (citation); C-003 abstract |
| D-02 (was Contradicted) | Ku came from the SQUID out-of-plane (hard-axis) saturation field "from the high-field region" (SM S7), not from the in-plane MOKE loops the review compared it with; the S8 axis label is a slip | partly: the review's Alternatives anticipated an out-of-plane quantity but called the high-field data "not shown", and compared against the S8 axis as printed without testing a label error | answered with evidence and verdict lowered to Partially Supported (Major kept): SM S7 supports "Ku from SQUID, hard axis, high field"; the only SQUID hard axis shown is out of plane; Ku/(µ0Ms²/2) = 1.1–1.34 at all seven points and the S8 saturation fields are 0.008–0.010 of µ0Ms, so a 100-fold axis error reproduces Fig. 4b within 9–36%. The plotted trend is as stated, so the claim as worded is not contradicted by the paper's data. What remains Major: the quantity is shape-dominated and follows Ms², it is not shown to be an in-plane magnetoelastic constant, and the label error is nowhere stated | SM S7 ("estimated from the SQUID data", "from the high-field region"); SM Fig. S8; Fig. 4b |
| D-03 (Contradicted) | The stress axis of Fig. 4c is in some other unit; Ku ∝ λσ is only meant to give the order of magnitude, 4.8 × 10⁻⁶ is of the order of the literature value | yes in part: the review states the 83-fold mismatch as an inference; the reply on units is now answered in the block | none; Contradicted and Medium kept. The basis is checkable from Fig. 4c and SM S2/S8: the plotted values equal E ε[%] (1 − ν²) to 1–2%, the true stresses are 77–643 MPa, and no unit maps one onto the other (a plotted stress read as GPa would need strains of 2.5–21%). With the stated formula |λ| ≈ 2.5 × 10⁻⁴ with negative sign. The 3/2 factor and the intercept do not change this. Nothing in the paper or SM supports a different unit | Fig. 4c; SM S2 (σ = Eε/(1 − ν²), E = 234 GPa, ν = 0.33) and S8 (ν = 0.3) |
| E-04 (Major) | The paper says only that the behaviour is consistent in sign; the models are not the film (p. 4) | yes (sign agrees; ranges, magnitude and shape differ) | none; Major kept (headline, narrower form stands) | p. 4, right column |
| E-07 (Major) | "Consistent with" is hedged | yes | none; Major kept (headline, narrower form stands: the calculation shows sublattice dependence) | — |
| E-08 (Major) | Compression broadens the near-EF features (panel d against e) as the text says; sharpening under tension is seen relative to compression (f against d) | yes (visual reading of SM Fig. S9, panel e is sharper than f) | none; Major kept: the sentence is the paper's "direct electronic mechanism" and the reading by eye is acknowledged; confidence Medium | SM Fig. S9 |
| E-10 (Major) | Hubbard values follow the literature [37–40]; robustness was tested but not shown | yes | none; Major kept: for a magnetic-state transition the robustness is itself a result, and an unshown test cannot support a claim | p. 2, right column |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 was Contradicted on the comparison of Fig. 4b with SM Fig. S8 as printed and with in-plane MOKE fields; the review did not weigh that SM S7 takes Ku from SQUID high-field data, nor the mislabelled-axis reading (factor 100 at all three films; Ku/(µ0Ms²/2) = 1.1–1.34) | D-02 rewritten: Partially Supported, Major, Medium; the Ku is a shape-dominated out-of-plane quantity; the axis reading and the strongest author reply are stated | 03_scrutiny/group_D.md, 06_synthesis.md (I-5, Appendix A), claims.json | D-02 | yes: Contradicted to Partially Supported (severity Major unchanged) |
| 2 | C-01 check 3 and I-3 counted the S8 saturation at ≈ 1% of µ0Ms against Ms | Reworded as a labelling inconsistency, not evidence against Ms; the absolute-scale argument now rests on the 2.7 µB per TM atom against 1.39 µB (C-001); summary paragraph, strongest reading and "would settle it" changed | 03_scrutiny/group_C.md, 06_synthesis.md (summary, I-3, Appendix C), 00_extraction.md (Q-4, Q-5), 05_methods.md (Topic 3) | C-01 (verdict and severity unchanged) | no |
| 3 | Fig. 5a change for Co2FeAl misread: "0.3% over 5%", "rises by 0.015 µB" | 5.000 to 5.021 µB, +0.4% (+0.02 µB) | group_C.md (C-01, C-03), 06_synthesis.md (I-3) | C-01, C-03 | no |
| 4 | C-001 per-atom moment 1.36 µB | 1.39 µB (a = 5.73 Å stated as assumed) | group_C.md, 06_synthesis.md | C-01 | no |
| 5 | E-06 was Critical although its own strongest reading is a narrower form that stands (headline rule) | Partially Supported, Major; sentence added to I-2; headline table and Appendix A updated | group_E.md, 06_synthesis.md, claims.json | E-06 | yes: Unsupported to Partially Supported; Critical to Major |
| 6 | A-02 was Major although no conclusion depends on the film being amorphous (its use as a premise is carried by F-01 and E-06) | Severity Minor; I-7 removed from the Major list and a bullet added in Section 4 of the synthesis; Section 8 item 6 relabelled | group_A.md, 06_synthesis.md, claims.json | A-02 | severity only: Major to Minor (verdict Unsupported unchanged) |
| 7 | F-01: the rule on limitations stated by the paper itself was not applied explicitly; quotation silently corrected ("inverse-Heusler" for "inverse-Huesler") | Sentence on the rule added to F-01 and I-2; "[sic]" added | group_F.md, 06_synthesis.md | F-01 (rating unchanged) | no |
| 8 | D-01 literature line listed C-002 as support for a positive λ; its sign for Co2FeAl was not checked; D-03 line on the y-axis overstated ("is not an in-plane anisotropy") | D-01 line corrected; D-03 line reads "is not shown to be"; D-03 gained the reply on units and the 2.5–21% strain check | group_D.md | D-01, D-03 | no |
| 9 | E-02: tensile site sums of Table I are non-monotonic and not flat like Fig. 5b (not noted) | sentence added | group_E.md | E-02 (Minor unchanged) | no |
| 10 | Paraphrases inside quotation marks and one silent correction (section 3) | corrected | 00_extraction.md, group_C.md, group_E.md, group_F.md, 06_synthesis.md | none | no |
| 11 | `citations.json` notes did not say that sources were re-opened or give the E = 243 GPa vs 234 GPa detail | notes updated; statuses, access levels, quotations and URLs unchanged (each re-checked) | citations.json | C-001 to C-005 | no |
| 12 | Header and record | `review.finished` set to the system date (2026-12-19) | run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source is marked error or removed; C-003 stays at abstract level and is listed above as unopened beyond the abstract. The searches for the old values ("0.015", "0.3%" for Fig. 5a, "1.36", "Contradicted" for D-02, "I-7", "Critical" for E-06 and A-02 "Major") in all phase files, the synthesis and `claims.json` returned no remaining use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none unverified as a source (all five were opened at the access level recorded). Limits that remain: C-003 (abstract only; the statement that [24] is not shown to report a magnetization-against-strain trend rests on the abstract, so C-03 keeps confidence Medium and the verdict on [24] is Could not access) and C-004 (abstract only; its subject, Co/Pt multilayers and anomalous Nernst transport, is stated in the abstract). Not verified at all: the mislabelled-axis reading of SM Fig. S8 (the paper does not state it; it rests on the factor of 100 at three films and on µ0Ms), the exact S8 saturation fields (read by eye), and the journal version of the paper (not read), which may correct the axis or the stress values.
