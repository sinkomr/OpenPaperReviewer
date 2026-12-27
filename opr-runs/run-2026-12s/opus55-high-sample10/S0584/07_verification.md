# Verification log

Done in a fresh context: yes (a separate agent, given the phase files 00–06 but not the reasoning that produced them)
Web access: yes (through a proxy; link.springer.com, journals.aps.org and pubs.aip.org refuse requests from this network)

## 1. Sources

Step 1 collected every outside source cited in phases 1 to 6. Appendix B listed C-001 to C-027 (no C-014). The synthesis and the scrutiny blocks also name nine references of the paper that had no entry: [14]/[23], [17]/[39], [18], [19], [22], [34], [42], [46], [47]. They were added as C-028 to C-036. All 35 entries were then checked with `verify_citations.py`: 35 matches. For C-005 the arXiv record gave a year mismatch (2001 preprint against 2002 article), so the identifier was changed to the journal DOI, which matches. For C-013 and C-034 the titles were compared by hand and agree. The lookup reported publisher corrections on the records of C-008 (Kimata et al., Nature 566, E4 (2019)) and C-024. Phase 4 had recorded "none found" for C-008, and `04_references/ref_8.md` is corrected. Neither correction was opened, and no verdict rests on the corrected detail.

Sources opened in this phase:
- Re-opened because a Critical, Major or Contradicted finding rests on them: C-001 (arXiv full text; all four quotations found verbatim), C-002, C-004, C-008, C-011 (Europe PMC abstracts; quotations found verbatim), C-005 (arXiv full text, an upgrade from abstract; β = 0.3689(3)), C-006 and C-010 (Crossref abstracts; quotations found verbatim), C-007 (nature.com full text; the quotation was found, as were the T1 structure for L1₂ and the 45°-tilted structure for disordered films) and C-009 (the preprint text: no temperature in kelvin and no Néel temperature anywhere in it).
- Opened because Phase 4 recorded no URL for them: C-003 (abstract), C-012 (Europe PMC abstract, PMC5045270; the quotation in G-01 was found) and C-013. For C-013 the preprint arXiv:0808.3900v1 was found and read in full; its Keff = 10.42 meV per unit cell changes G-02 (see section 6).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 to C-036 | references of the paper (record checks) | metadata | could not open (publisher refused, or not attempted because no finding rests on the content) | — | kept as unverified; no Contradicted verdict or Critical severity rests on any of them |

Valid: C-001 to C-013, except C-014, which was never assigned (13 sources, all confirmed). No source was found to be misattributed, unsupported or nonexistent.

## 2. Numbers

The figures behind Critical and Major findings and Contradicted verdicts were all recomputed. Then five others were chosen at random (marked *).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-07, Topic 3: J for w = 1 µm | 6 × 10⁵ A/cm² | 6.25 × 10⁵ A/cm² | 10⁻⁴ A / (1.6 × 10⁻⁶ cm × 10⁻⁴ cm); with the 2 nm Ti, 5.6 × 10⁵ | yes |
| F-07: J for w = 1 mm | 6 × 10² A/cm² | 6.25 × 10² A/cm² | 10⁻⁴ / (1.6 × 10⁻⁶ × 0.1) | yes |
| F-07: width for 10⁷ A/cm² | ≈ 60 nm | 62.5 nm | 10⁻⁴ / (10⁷ × 1.6 × 10⁻⁶) cm | yes |
| F-07, I-1: precession cone | ≈ 17° | 16.9° | θ = (2 × 0.2/4.6)^½ = 0.295 rad | yes |
| F-07, I-1: AMR of the Fig. 6 sample | 4.6 Ω | ≈ 4.5 Ω | Fig. 6(c) at ≈ 1 kOe (514.4 Ω) minus Fig. 6(a) (≈ 509.9 Ω), read again from fig-005.png | yes, within reading |
| F-07: threshold at 70 versus 4.5 kOe | about eight times | 7.9 | (70 + 5)/(4.5 + 5) | yes |
| F-07, I-1: sweep time per period | 45–450 s | 45 s, 450 s | 4500 Oe / (100 or 10 Oe/s) | yes |
| E-01: ripple period and amplitude | 4.5 ± 0.5 kOe; 0.15–0.2 Ω | about 5 periods between 14 and 36 kOe in the Fig. 6(b) trace (≈ 4.4 kOe); ≈ 0.2 Ω | read again from fig-005.png | yes |
| F-06, I-4: 300 K resistances in Figs. 4(e) and 6 | ≈ 570 and ≈ 510 Ω | 567–576 Ω and 506–515 Ω | read again from fig-003.png and fig-005.png | yes |
| F-06 (added in Phase 7): visibility of a 0.2 Ω ripple in Fig. 4(e) | — | ≈ 3 px, against markers ≈ 8 px across | 12 Ω axis over ≈ 205 px gives 17 px/Ω; 0.2 × 17 ≈ 3.4 px | new statement |
| C-05, I-3, F-02: ratio of AMRs | ≈ 1700 | 1690 | 6.59 / 0.0039 | yes |
| E-02, I-3: relative size of the Pt excursions | 2 × 10⁻⁵ of R | 2.0 × 10⁻⁵ | 0.01 / 501.7 | yes |
| E-02, I-3: temperature drift | ≈ 0.02 K | 0.020 K | 2 × 10⁻⁵ / 10⁻³ K⁻¹ (assumed TCR, as stated) | yes |
| A-03, I-6: (100) superlattice reflection | 2θ ≈ 23.6° | 23.58° | 2 arcsin(0.15406 / (2 × 0.377)) | yes |
| B-03, I-5: model at 100 K and 75 K | 1.00 (3.00 as captioned); 0.94 at 75 K | 1.000 (3.000); 0.9375 | 2x − x², 2x + x² with x = T/100 K | yes |
| B-03, I-5: green line leaves the frame | near 64 K | ≈ 66 K | Fig. 2(d) read again (fig2d zoom): the line meets the top of the frame at ≈ 66 K. Neither stated form with T_N = 100 K produces such a line: 2x − x² never exceeds 1, and 2x + x² reaches 1.08 at 44 K. | yes, within reading |
| B-02, I-5: 3D Heisenberg β | 0.3689 | 0.3689(3) | C-005 full text | yes |
| B-06, I-5: Py drop at 300 K by Bloch law | ≈ 4%; data ≈ 20 times more | 3.9%; 21.8 times | 7.6 × 10⁻⁶ × 300^1.5 = 0.0395; 0.86 / 0.0395 | yes |
| B-04: E/k_B as printed | 2.1 × 10¹⁰ K | 2.08 × 10¹⁰ K | 28.7 × 10⁻⁷ / 1.38 × 10⁻¹⁶ | yes |
| B-04: E/k_B from Fig. 2(d) | ≈ 21 K (24, 22, 21) | 23.9, 22.3, 20.5 K | −T ln(value) at 50, 100, 400 K | yes |
| B-04*: E_in from E = 2.87 × 10⁻¹⁵ erg | 1.28 × 10⁻² erg/cm² | 1.276 × 10⁻² | 2.87 × 10⁻¹⁵ / 2.25 × 10⁻¹³ | yes |
| B-04*: side of the area | 4.7 nm | 4.74 nm | (2.25 × 10⁻¹³ cm²)^½ | yes |
| B-04*: barrier needed for stability to 380 K | ≈ 9500 K | 9500 K; ln(τ/τ₀) = 23.0–32.2 for τ₀ = 10⁻⁸–10⁻¹² s | 25 × 380 K | yes |
| B-05*: E_k | 2.91 × 10⁻² erg/cm² | 2.915 × 10⁻² | 776 × 6 × 10⁻⁷ × 62.6 | yes |
| B-06*: 0.62 T^0.06 at 50, 100, 300, 390 K | 0.78, 0.82, 0.87, 0.89 | 0.784, 0.817, 0.873, 0.887 | direct evaluation | yes |
| Topic 3: Joule power | ≈ 5 µW | 5.1 µW | (10⁻⁴ A)² × 510 Ω | yes |

## 3. Quotations

All 43 claim texts were matched against `paper_raw.txt` by `build_claims.py`: 41 exact. Two were checked by hand and are verbatim. In A-01 the extraction reads "Xray" where a line-break hyphen falls in "X-ray" (p. 3). In B-07 (Major) it reads "adjacentmaterial" where a line-break hyphen falls in "adjacent-material" (p. 5). All 82 quoted strings in the scrutiny blocks, `05_methods.md` and the synthesis were also matched mechanically, after normalizing case, punctuation and line breaks and splitting at ellipses. The only ones not found in the paper are quotations from outside sources: C-001 in F-07/I-2, and C-012 and C-013 in G-01/G-02. These were found verbatim in those sources (section 1). The remaining misses were text between two quotations, an artefact of the matching. No quotation was mislocated.

## 4. Consistency

`claims.json` was built with `build_claims.py --write` from the registry and the blocks. After the G-02 change, verdict, severity and confidence agree for all 43 claims across the blocks, Appendix A of the synthesis and `claims.json` (checked by script). The Group G summary line and the synthesis counts were updated. No other inconsistency was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-07 (Critical) | "We define the oscillations as a spontaneous periodic or quasi-periodic variation in the resistance under DC current (p. 14), and we state that the current sweep and geometry do not allow a critical current density (p. 14)." | yes, in F-07 and I-1. The Conclusion (p. 15) still asserts "sustained oscillations of the interfacial magnetization" and "spin-torque-driven dynamics", so the stated limitation is ignored by the conclusions. The definition on p. 14 does not make the R(H) ripple evidence of magnetization dynamics. A partial point for the authors was found: C-001 gives a roughly constant threshold for the bullet mode, which weakens the field-dependence argument. That caveat was added to F-07 and I-1; the other arguments stand. | none (caveat added) | — |
| F-01 (Critical) | "Fig. 6 at 300 K against Fig. 3 at 10 K shows the oscillations appear as the IrMn₃ moments evolve with temperature." | yes, in F-01: two temperatures at 0.1 mA; no measurement of the IrMn₃ moments; blocked by F-07, A-03, B-07 | none | — |
| F-03 (Critical) | "The phenomenon is new: nobody has reported such R(H) oscillations in IrMn₃ bilayers." | yes, in F-03: the novelty of a phenomenon that is not established (F-01) cannot be established | none | — |
| F-04 (Critical, Contradicted) | "Our method is new because it uses a DC resistance-versus-field sweep, not microwave spectroscopy; earlier work used MR only as a transducer for GHz signals." | yes, in F-04 and I-2. Read as written ("a new method for observing oscillations based on magnetoresistance measurements", p. 14), the claim is inconsistent with C-001, C-002 and C-004, which were opened. Read as the narrower DC-sweep variant, it would be new only if the sweep were shown to detect oscillations, and it is not (F-07). Neither reading stands. | none | — |
| F-05 (Critical) | "Py is ferromagnetic and IrMn₃ is non-collinear, so the MSHE must be the driver in Py, as in Kimata et al. [8]; Pt is non-magnetic, so the NMSHE dominates." | yes, in F-05: C-008 identifies the MSHE by its sign change with the magnetic order, and the paper reverses neither the order nor the current | none | — |
| F-02 (Major) | "The Py and Pt samples share the same IrMn₃ layer, so the difference must come from the interface." | yes, in F-02: the samples differ in bulk AMR by ~1700 times and in resistance, not only in the interface | none | — |
| F-06 (Major) | "The p. 14 caveat states that a systematic current study is needed; Fig. 4 at 0.05 mA shows no ripple and Fig. 6 at 0.1 mA does." | yes, in F-06 and I-4: the Conclusion states the scaling anyway, so the caveat does not cap the severity. Phase 7 adds that Fig. 4(e) is too coarse to show the absence of a 0.2 Ω ripple. The narrower statement was reworded. | answered with evidence (narrower statement reworded; verdict and severity unchanged) | — |
| F-08 (Major) | "Fig. 5 and the Fig. 2 analysis place the uncompensated Mn surface spins at the origin." | yes, in F-08: Fig. 5 is a schematic, and the Fig. 2 analysis fails (B-01 to B-07) | none | — |
| F-09 (Major) | "The Py/Pt comparison and the two currents show that the spin Hall effects control the oscillations." | yes, in F-09: no spin Hall parameter is varied on one device | none | — |
| E-02 (Major) | "The Pt excursions are 5–10 times the point scatter of Fig. 3(f), so they are real." | yes, in E-02: that scatter is from 10 K and a different scan; no 300 K noise floor or repeat is given | none | — |
| A-03 (Major) | "Growth at 570 °C on MgO gives L1₂ order, as is standard; the lattice parameter matches L1₂ IrMn₃." | yes, in A-03: growth temperature makes order possible but does not show it. C-007 (re-opened) gives a negligible lattice-parameter difference between the phases and a different, non-triangular structure for the disordered phase. Re-rated on the rubric's test, the MSHE interpretation of the headline claims needs evidence it lacks, so Major. | none | — |
| B-01 (Major) | "Ref. [31] and the steep rise of H_EB below 100 K establish the interfacial ordering." | yes, in B-01: C-009 (re-checked) contains no ordering temperature, and H_EB has no feature at 100 K | none | — |
| B-02 (Major, Contradicted) | "The listed values are reported in the literature for Heisenberg-type magnets (the Köbler classification of low-temperature exponents, cf. C-018)." | yes, in substance: the paper itself defines β as "a critical exponent" in M(T) = M(10 K)(1 − T/T_N)^β (p. 5). In that form the 3D Heisenberg value is 0.3689 (C-005, full text opened in Phase 7). Whether C-018 lists such low-temperature exponents was not checked (record only), and the verdict does not rest on it. | none | — |
| B-03 (Major, Contradicted) | "Fig. 2(d) shows the green line through the data near the transition." | yes, in B-03: re-read from the figure, the line leaves the frame at ≈ 66 K and matches neither stated form with T_N = 100 K | none | — |
| B-07 (Major) | "The three fits together reveal the interfacial antiferromagnetic behaviour." | yes, in B-07: each fit has fixed or unphysical parameters on an undefined quantity | none | — |

No severity was changed by the defence pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-02 was Cannot Evaluate because only the abstract of Ref. [2] had been read | Full text of the preprint arXiv:0808.3900v1 opened: Keff = 10.42 meV per L1₂ unit cell (one formula unit). G-02 Supported, severity none, confidence Medium (published version not reached). C-013 access raised to full_text. | 03_scrutiny/group_G.md, 06_synthesis.md (§2, §4, §6, Appendices A–C), claims.json, citations.json | G-02 | yes: Cannot Evaluate (Minor, Low) to Supported (none, Medium) |
| 2 | F-07 cited only the field-increasing threshold of the linear mode; the same source gives a roughly constant threshold for the bullet mode | Caveat added: this argument supports the others but is not decisive alone | 03_scrutiny/group_F.md, 06_synthesis.md (I-1) | F-07 | no |
| 3 | F-06 and I-4 said Fig. 4(e) shows "no ripple"; at its scale a 0.2 Ω ripple would be ≈ 3 px, under a marker | Reworded to "no ripple visible", with the resolution argument; narrower statement adjusted | 03_scrutiny/group_F.md, 06_synthesis.md (I-4) | F-06 | no |
| 4 | Nine references of the paper named in the review had no citation entry | Added as C-028 to C-036 (metadata, unverified) in citations.json and Appendix B | citations.json, 06_synthesis.md | — | no |
| 5 | Phase 4 recorded no notice for Kimata et al.; a Publisher Correction is on record | Noted in ref_8.md, citations.json and §6 of the synthesis | 04_references/ref_8.md, 06_synthesis.md, citations.json | — | no |
| 6 | C-005 read only at abstract level; C-001 and C-002 to C-011 records "to be confirmed in Phase 7" | C-005 full text opened; records confirmed by identifier | 04_references/ref_extra_detection_and_critical.md, ref_extra_chen2016.md, 06_synthesis.md | — | no |
| 7 | Appendix B statuses were "to be set in Phase 7"; Appendix C called the synthesis a draft | Final statuses set; last bullet of Appendix C replaced | 06_synthesis.md | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-015 (refs [20]/[35]): A-04, A-06, B-05, C-04. The review states that the source's title concerns 2D materials. Verdicts rest on the paper's data.
- C-016 to C-023, C-027 to C-030, C-035, C-036: record mismatches and subject-by-title remarks in the reference triage and §4 of the synthesis only.
- C-024 (ref [41]): C-06, which rests on the paper's AMR data, not on the source.
- C-025 (ref [43]): C-07, whose block says the source was not opened.
- C-026 (ref [40]): G-04 (Unsupported, Minor, Low), whose block says metadata only.
- C-031 (ref [19]): A-02, which rests on Fig. 1(b) and C-007.
- C-032 (ref [22]): C-02. C-033 (ref [34]): the M_S value used in B-05. C-034 (ref [42]): C-07.
- The judgement about the remanent field of the magnet (P-31) remains unverified, as Appendix C says.

No Contradicted verdict and no Critical severity rests on an unverified source.
