# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review, not the reasoning behind it)
Web access: yes

Mechanical checks run first: `verify_citations.py` on `citations.json` (13 records: 13 match; for C-004, C-006 and C-008 the title is not compared by the script because the record title carries markup, compared by hand: all three agree), and `build_claims.py` with the paper text (40 claim texts: 39 exact, 1 not found: F-03, checked by hand below). The published records of refs. [19] and [45] of the paper (doi:10.1103/PhysRevB.111.L161113 and doi:10.1103/PhysRevB.111.174505) and the paper's own related DOI (doi:10.1002/advs.77431) were also looked up and match; the publisher pages are blocked.

## 1. Sources

Sources behind the Critical and Major findings and the paper itself were opened again in this phase: arXiv:2502.12416v1 (C-001), arXiv:1011.4746 (C-002) and arXiv:2405.08633v1 (C-003) in full text; C-004, C-005, C-006, C-007 and C-008 as OpenAlex bibliographic abstracts (the publisher full texts cannot be reached); the arXiv landing page of the paper (journal reference "Advanced Science 2026", no notice).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Binder and Young 1986 | metadata | could not open (record matches) | n/a | stays unverified; only a benchmark for checklist item P-27, no finding rests on it |
| C-010 | Mao, Xu, Bell 1986 | metadata | could not open (record matches) | n/a | stays unverified; benchmark for P-31 only |
| C-011 | Akahama and Kawamura 2006 | metadata | could not open (record matches) | n/a | stays unverified; benchmark for P-31 only |
| C-012 | Dudarev et al. 1998 (ref. [61]) | metadata | could not open (record matches) | n/a | stays unverified; method reference for P-34 only |
| C-013 | McMillan 1968 (ref. [47]) | metadata | could not open (record matches) | n/a | stays unverified; the formula was recomputed instead (section 2) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Each recorded quotation was found in the source (C-001 to C-003 in the full text; C-004 to C-008 in the OpenAlex abstract) and supports the statement the review attaches to it, with one repair: the quotation recorded for C-005 (impurities destroy nodal superconductivity) did not directly support the statement it is used for (non-magnetic disorder suppresses Tc, in C-01 and G-01); it was replaced by the abstract's sentence on the suppression of Tc and Hc2 by electron-irradiation disorder. Limits that stay: C-004 is read at abstract level; it gives γ ≈ 0.42 J/mol K² "for a transition metal compound" per mole of the compound LiV2O4, and the 7-atom formula unit is the standard reading, not something the abstract states (D-04 keeps Medium confidence). The published versions of C-001 and C-003 were not opened (arXiv v1 was), and the supplementary notes of C-001 were not seen.

## 2. Numbers

Values read off plots were re-read at 600 dpi. Where the first reading differs from mine by more than its stated uncertainty it is listed.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-2: Hall n_e, x = 0 | 0.47 × 10^27 m^-3 | 0.468 × 10^27 | n = B/(eρyx) with ρyx = 12 µΩ cm = 1.2 × 10^-7 Ω m at 9 T: 9/(1.602 × 10^-19 × 1.2 × 10^-7) | yes |
| C-03: Hall n_e, x ≥ 0.27 | 2.8 × 10^27 (plotted 2.4-2.5) | 2.25-2.81 × 10^27 | same, ρyx = 2.0-2.5 µΩ cm (Fig. 2b reads 2.3: 2.44 × 10^27) | yes |
| C-03: electrons per cell, x ≥ 0.27 vs x ≤ 0.10 | 2.3-2.7 vs 0.5, +1.9 | 2.2-2.7 vs 0.4-0.5, +1.9 to +2.0 | V = (9.916 Å)^3 = 975 Å^3 (Z = 2); 2.45 × 10^27 × 9.75 × 10^-28 = 2.39; 0.47 × 10^27 × 9.75 × 10^-28 = 0.46 | yes |
| C-03: electron count change for 0.27 Fe | -0.54 per cell, so +1.9 is 3-4 times larger and of opposite sign | -0.54; ratio 3.5 | 0.27 Fe per f.u. × 2 f.u. = 0.54 Fe per cell, one valence electron fewer than Rh; 1.9/0.54 = 3.5 | yes (the lattice constant 9.911 Å first quoted came from recollection; the value from [C-003], 9.916 Å, is now used; 0.05 % effect) |
| E-05, I-1: moment per formula unit | 1.6 × 10^-4 µB | 1.6 × 10^-4 (1.8 × 10^-4 for 4.4 × 10^-4 emu/g) | M_w = 17 × 102.906 + 15 × 32.06 = 2230.3 g/mol; 4 × 10^-4 × 2230.3/(6.022 × 10^23 × 9.274 × 10^-21) = 1.60 × 10^-4 µB; per Rh 9.4 × 10^-6 | yes |
| E-05, I-1: iron-metal equivalent | 0.5-2 ppm | 0.3-2 ppm | 4 × 10^-4/218 = 1.8 ppm (4.4 × 10^-4: 2.0 ppm); remanence 0.6 × 10^-4/218 = 0.28 ppm | corrected to 0.3-2 ppm (the lower bound 0.5 was not derived) |
| E-05: Fig. 3e readings | M(2.5 kOe) ≈ 4 × 10^-4 emu/g, remanence ≈ 0.6 × 10^-4 | 4.4 × 10^-4; remanence 0.5-0.6 × 10^-4 | 50 px per 10^-4 on the 600 dpi crop: right-hand end at (347-128)/50 = 4.4 | within the reading uncertainty (10 %); both values now stated |
| E-05 (new, defence pass): dilution by added Fe | up to 1.4 (x = 0.27), 1.9 (x = 0.67) | same | C = µeff²/8 = 0.195 emu K/mol Oe per Fe (1.25 µB, [C-002]); 0.67 × 0.195 / (300 + 25.5) = 4.0 × 10^-4 emu/mol Oe; × 2000 Oe / 2230 g/mol = 3.6 × 10^-4 emu/g; (4 + 3.6)/4 = 1.9; x = 0.27: 1.45/4 → 1.4 | new calculation, assumptions flagged |
| D-04, I-3: per atom | 9.8 vs 60; per metal atom 18 vs 210 | 9.75 vs 60.0; 18.4 vs 210; factors 6.2 and 11.4 | 312/32, 420/7, 312/17, 420/2 | yes |
| D-02, I-2: spin-glass entropy | 3.9 J/mol K; C/T 0.18-0.28; x = 0.27: 0.19-0.29 | 3.86; 0.184-0.276; 0.192-0.288 | S = 0.67 × 8.314 × ln 2 = 3.86; divided by 2 Tf and 3 Tf = 14 and 21 K; x = 0.27: 1.556/(5.4, 8.1) | yes; excess 0.312 - 0.113 = 0.199 and 0.087 also agree |
| D-03, I-2: m* | 31, 31, 49 vs printed 28, 31, 45 | 30.8 / 31.2-31.4 / 49.0-49.4 (32.5 for x = 0 with the plotted n = 0.4 × 10^27) | m* = 3ħ²γ_v/(k_B²(3π²n)^(1/3)), γ_v = γ × 2/(975 Å^3 × N_A); x = 0.67: γ = 0.312, n = 2.45 × 10^27 | yes; agreement is 10-15 %, not "about 10 %" (corrected in the synthesis and Topic 8) |
| D-08, I-2: T_F | 89, 251, 171 K | 82-91 (x = 0, n = 0.40-0.47 × 10^27), 251, 171 | T_F = (ħ²/2k_B m*)(3π²)^(2/3) n^(2/3) with printed m* 28, 31, 45 | yes within the reading of n |
| D-07, B-02: McMillan λ | 0.574 (x = 0) | 0.574; 0.556, 0.465, 0.462, 0.466 for x = 0.10 to 0.48 | ln(472/(1.45 × 5.3)) = 4.117; (1.04 + 0.13 × 4.117)/((1 - 0.0806) × 4.117 - 1.04) = 1.575/2.745 | yes |
| B-02: DFT ratio | 3.2; about 2.0 after 1 + λ | 3.21; 113/(35.2 × 1.574) = 2.04 | | yes |
| Methods Topic 4: Θ_D from β | 0.59 mJ/mol K^4 gives 472 K; 0.61 gives about 468 | 472.4; 467.2 | (12π⁴ R r/(5β))^(1/3) with r = 32 | yes |
| F-07: Pauli limit | 8.28 T; ratio 1.20 | 8.28 T; 1.196 | 1.84 × 4.5; 9.9/8.28 | yes |
| E-06: Curie-Weiss | 0.665 µB per f.u., 0.16 µB per Rh, 15 % of f.u. as spin 1/2 | 0.665; 0.161; 0.147 | sqrt(8 × 0.0553); /sqrt(17); 8C/3 | yes |
| C-04: upturn | 1.6 %, 3.7 µΩ cm, 0.54 decades | 1.66 %; 3.7; 0.544 | (227.1 - 223.4)/223.4; log10(35/10) | yes |
| A-01, C-06: Fe content | 0.3, 0.8, 2.1 at%; 5.5 × 10^20 cm^-3 | 0.31, 0.84, 2.09 at%; 5.5 × 10^20 | x/32; 0.54/(975 Å^3) | yes |
| D-01: spread of earlier γ | about ±6 % | 113 is 7.6 % above 105, 4.2 % above 108.4, 3.5 % below 117.1 | | corrected to "within about 8 %" |

Plot readings that findings rest on, re-looked at in this phase: Fig. 2b (ρyx at 9 T: -12, -10.6, -2.3 µΩ cm) and Fig. 2c (n_e 0.4, 0.5, 2.5, 2.5, 2.4, 2.45) agree with the review; Fig. 2g (the x = 0.67 fit runs 2-15 K, the data lie below it from 2 to about 6 K; the other fits end at 10 K) agrees; Fig. 3a (Tf = 7.0 K for x = 0.67) agrees; Fig. 4c (resistance at 300 K and 10 K falls by a factor 2.1-2.2 between 75 and 90 GPa, where SC II appears) agrees. One reading differs beyond its stated uncertainty: the onset Tc of the x = 0.27 crystal in the high-pressure phase (Fig. 4c) was read as 3.5-4.5 K; it is about 3.9 K at 80 GPa and rises to about 5.0 K at 100-120 GPa (47.5 px per K on the crop). This lowers no verdict; it strengthens the remark that Tc at 100-130 GPa hardly depends on Fe content (pristine 5.3 K [C-001], x = 0.27 about 5 K, x = 0.67 about 4.5 K).

## 3. Quotations

All 40 claim texts were compared with the paper text. 39 match exactly. F-03 does not match only because the PDF text layer breaks "high-pressure" across a line ("high-" / "pressure"; the raw text has "highpressure"); read by hand against the PDF, the sentence is verbatim (p. 10). D-08 is verbatim but its "≤" defeated the page matcher; checked by hand (p. 8). Every double-quoted passage in the review files (scrutiny blocks, synthesis, reference files) was also matched against the paper and the three opened sources: all were found except three that were not verbatim and are now corrected: "strongly indicates local moments" (E-06 summary, paper: "strongly indicates the formation of local magnetic moments"), "highest Tc among natural superconductors" (ref_17, paper: "clinches the highest superconducting Tc (= 5.0 K) among all naturally occurring superconductors"), "comparable to f-electron heavy fermions" (synthesis, paper: "comparable to that of f-electron heavy-fermion materials"). The quotations that carry LaTeX or special symbols in the OpenAlex abstracts (C-004, C-006, C-008) were compared by hand: verbatim.

Locations: the page numbers are PDF pages. Corrected: B-02 is on p. 5, not p. 4 (registry, block); the Introduction items LiV2O4 "spinel-type", natural mineral, Hall sign change and the Ni3In/CaNi2 mention are on p. 3, not p. 2 (G-02, methods Topic 2, ref_17, ref_18, checklist file, extraction Q-12). All other claim locations were mechanically matched (page of the claim text found by search).

Misattributions to outside sources found and corrected: the earlier γ = 105 mJ mol-1 K-2 was described as "the paper's own earlier work, [C-001]" (it is quoted there from earlier work, and in the paper's Introduction); the Hc2 of [C-003] was described with a Tc of 5.4 K (it uses zero-resistance Tc, 5.0 K, and says "twice as large as the weak-coupling BCS Pauli limit"); [C-002] samples are polycrystals (not recorded before); "the v1 of [C-001] has none" (XRD under pressure) was overstated: its main text has none, its supplementary notes were not seen.

## 4. Consistency

For all 40 claims the verdict, severity and confidence are the same in the scrutiny block, in the Appendix A table of `06_synthesis.md` and in `claims.json` (checked row by row by a program, and `claims.json` rebuilt from the blocks with the script after the corrections). The headline table (section 9 of the synthesis) agrees with the blocks. Counts: 24 Partially Supported, 8 Supported, 5 Unsupported, 3 Cannot Evaluate; 1 Critical, 13 Major, 18 Minor, 8 none; 10 headline claims. No difference found. Block length: after this phase E-05 is within the 600-word headline limit; blocks C-03, C-04, E-01 and E-07 were already above the rubric's 350-word limit before this phase (C-03 was trimmed but remains over); no content depends on them being shorter.

## 5. Defence pass

Severity re-rated on the rubric's tests alone for every Critical and Major finding.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 (Critical) | A ferromagnetic impurity should not weaken when more Fe is added; MOKE is a second probe; the earlier work [19] excluded impurities (XRD/EDX, unchanged Tc, 4 crystals, "unphysical" moment per impurity) | partly: the review said the loops are normalised and the bias direction undetermined; the "more Fe" reply was not met head-on | answered with evidence (block E-05, I-1): the added Fe is substituted while a contaminant is uncontrolled; dilution by added paramagnetic Fe is up to 1.4-1.9, which does not explain a linear loop, so a real decrease is plausible but speaks of the Fe effect, not of the pristine origin; severity kept Critical: the claim "confirms intrinsic" does not stand in any narrower form its evidence supports (the supported form, "the loop decreases with Fe", is not the claim) | p. 9 ("This observation also confirms ... intrinsic rather than arising from magnetic impurities"), with Fig. 3e,f; [C-001] "data not shown here" |
| B-03 | The text says only that the flat bands "suggest" strong correlations and the abstract that γ is "characterized by" enhancement; the 3× excess over DFT is shown | yes (B-02, B-03: the DFT γ already contains the flat-band DOS; no calculation or measurement links topology to γ; half of the 3.2 is electron-phonon) | none | p. 4-5, Fig. 1b,c; abstract: "arising from the flat topological band and many-body correlations" |
| C-03 | n_e = 1/(eR_H) is the stated, standard estimate; [19] bounds the multiband error at a factor 10 and m* depends on n^(-1/3) only weakly | partly (cancellation of the n_e step against γ was noted; the factor-10 bound was not) | answered with evidence (block C-03, I-2): a factor 10 changes m* by 2.2, but the five-fold step alone (1.7 in m*) equals the printed change of m* over the series; severity kept Major (derived m*, T_F and the Uemura points must be narrowed) | p. 6 (Fig. 2b,c); [C-001] "As a crude estimate ... not expected to exceed by a factor of 10" |
| C-06 | The sentence describes the Kondo regimes of the schematic (Fig. 2f); the abstract says only "possible heavy-fermion features"; T* = 7 K is analogous to CeCoIn5 and CeCu6 | partly | answered with evidence (block C-06, I-5): the Results go on to state "We therefore identify T* = 7 K as the coherence temperature" and the title says "heavy electrons"; a single 1.6 % resistivity feature is the only evidence; kept Major | p. 7 and Fig. 2e,f |
| D-02 | γ is a fit coefficient reported as such; Tf for x ≤ 0.48 is at the window edge; the fit ranges are in the SI; the Fe moments may be small | yes (entropy estimate with its factor 2-3 uncertainty, the x = 0.67 data below the fit, the earlier Fe sample [C-002] with 1.25 µB per Fe, below the 1.73 µB of spin 1/2, so the spin-1/2 assumption is not an overestimate) | none | p. 8, Fig. 2g,h; recalculated in section 2 |
| D-03 | m* follows from the standard one-band relation of [19, 24, 45] and is called "estimated" | yes | none | p. 8, Fig. 2h; reproduced to 10-15 % |
| D-04 | γ per mole of formula unit is the convention used for LiV2O4; 312 < 420 is true as stated | yes (per-atom and per-metal-atom values; no survey behind "among all d-electron heavy fermions") | none; kept Major | abstract and p. 8 ("only preceded by LiV2O4 ... among all d-electron heavy fermions") |
| E-02 | The Introduction ties the glass to the competition of the ferromagnetic hysteresis of the parent and the antiferromagnetic Curie-Weiss exchange (θ = -41.8 K in [19]) | yes (no θ or μeff for any doped sample; random-RKKY frustration [C-002] fits equally) | none | abstract; p. 9 and p. 4 ("due to the competition between ferromagnetic and antiferromagnetic interactions") |
| E-07 | The cited works are method precedents for DFT+U; the U needed is stated openly | partly: the review's remark that two of three references "do not concern the topic" was unfair to [61] and [63], which are DFT+U method papers | answered: wording corrected (only [62], a cuprate model, has no bearing); verdict Unsupported and severity Major kept, they rest on the tuned U and on comparing an ordered DFT moment with a paramagnetic effective moment | p. 12 ("a large Coulomb U of ~6 eV is required"); text of E-07 |
| F-01 | Reentrance is shown for x = 0.27; for x = 0.67 the text itself says "despite the absence of superconductivity ... at ambient pressure"; the pristine case is in [19] | yes | none | abstract; p. 10 |
| F-03 | The evidence is Fig. S17 and the earlier work on the parent phase | yes (not available; resistance falls by a factor 2.1-2.2 at the pressure where SC II appears) | none; severity kept Major, since a structural transition would turn the "reentrant" superconductivity of the same phase into that of a new phase | p. 10 (Fig. S17 cited); Fig. 4c,k |
| F-06 | Zero resistance, field suppression of Tc and critical-current steps are the usual DAC evidence | yes (they show a path, not a volume fraction) | none | p. 10, Fig. 4g,h |
| G-01 | The sentence is hedged ("suggest", "likely", "may") and the Introduction says "may be closely associated with" spin fluctuations | no | answered with evidence (block G-01, I-8): "likely" needs a measurement and the only pairing-relevant pattern, Tc falling as moments freeze, is what pair breaking gives; kept Major | abstract; p. 4 ("which may be closely associated with spin fluctuations") |
| G-02 | The statement is about geometric frustration, which needs a triangular motif; Rh17S15 has none, unlike LiV2O4 (triangular motif) and CaNi2 (pyrochlore) | yes (cubic symmetry does not exclude frustration; the paper's own comparison compounds are cubic; the pristine θ is -41.8 K) | none; severity kept Major (a substantial interpretive conclusion in the abstract and Discussion); this is the weakest of the Major ratings and would be Minor if the descriptor were read as a bare label | abstract; p. 12 ("highly symmetric cubic structure, disfavoring any geometric frustration") |

No severity and no verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Iron-metal equivalent "0.5-2 ppm": lower bound not derived | "about 0.3-2 ppm", with its derivation; Fig. 3e re-read (4.4 × 10^-4) | 03_scrutiny/group_E.md (E-05), 06_synthesis.md (summary, I-1), 05_methods.md (Topic 5) | E-05 | no |
| 2 | E-05 did not meet the authors' "more Fe would raise an impurity signal" reply | reply and dilution estimate added; block shortened to the length limit | group_E.md (E-05), 06_synthesis.md (I-1) | E-05 | no |
| 3 | x = 0.27 high-pressure Tc read as 3.5-4.5 K; Fig. 4c gives 3.9 K at 80 GPa rising to 5.0 K | corrected | group_F.md (F-01, F-02), 00_extraction.md, 06_synthesis.md | F-01, F-02 | no |
| 4 | Misattributed values: γ = 105 as "the paper's own earlier work"; spread "about 6 %"; Tc 5.4 K and "factor 2.1" for [C-003] | corrected to the sources | group_D.md (D-01), 06_synthesis.md, group_F.md (F-07) | D-01, F-07 | no |
| 5 | Page numbers: B-02 on p. 5 (not 4); Introduction items on p. 3 (not 2) | corrected | 02_claims_registry.md, group_B.md, group_G.md, 05_methods.md, 04_references (ref_17, ref_18), 01_checklist_and_references.md, 00_extraction.md | B-02, G-02 | no |
| 6 | Three quotations not verbatim | made verbatim | group_E.md (E-06), 04_references/ref_17.md, 06_synthesis.md | E-06, D-05 (minor list) | no |
| 7 | E-07 and I-6 called two of three references off-topic; [61] and [63] are DFT+U method papers | only [62] (cuprate model) is off-topic; summary and synthesis reworded | group_E.md (E-07), 06_synthesis.md (I-6) | E-07 | no |
| 8 | "the v1 of [C-001] has none" (XRD under pressure) overstated | "main text of v1 ... supplementary notes were not seen" | group_F.md (F-03), 06_synthesis.md (I-7), citations.json (C-001) | F-03 | no |
| 9 | Earlier Fe-substituted sample's form not recorded | polycrystals noted | 04_references/ref_uncited_naren2011.md, citations.json (C-002) | C-04, D-02 | no |
| 10 | Lattice constant 9.911 Å not from an opened source; m* reproduction "within about 10 %" | 9.916 Å calculated in [C-003]; "10-15 %" | group_C.md (C-03), 06_synthesis.md, 05_methods.md | C-03, D-03 | no |
| 11 | Defence replies not met: [C-001] bound on the multiband error of n; the hedging of C-06 and G-01 | added with the passages that answer them | group_C.md (C-03, C-06), group_G.md (G-01), 06_synthesis.md (I-2, I-5, I-8) | C-03, C-06, G-01 | no |
| 12 | Quotation recorded for C-005 did not directly support the statement it is used for; notes of C-001 to C-004 and C-006 refined | quotation replaced, notes updated, status stays confirmed | citations.json | C-01, G-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: no source was found to be misattributed, unsupported or nonexistent; the only repairs concern a replaced quotation (C-005) and wording about C-001, C-002 and C-003 (item 4, 8, 9), and the old wordings ("0.5-2 ppm", "3.5-4.5 K", "(the paper's own earlier work", "has none", "two of the three references") no longer occur.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Binder and Young: the standard of spin-glass evidence in P-27 and E-01), C-010 and C-011 (pressure-scale benchmarks in P-31), C-012 (DFT+U method, P-34) and C-013 (McMillan formula, recomputed independently). No Critical or Major finding and no Contradicted verdict rests on them. Statements marked as the reviewer's recollection (typical 4d U values, Fe metallic radius, f-electron γ values, the 7-atom formula-unit reading of the LiV2O4 abstract) carry no weight in a verdict; the Supporting Information of the paper was not available to the review or to this check.
