# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the saved sources, but not the reasoning that produced the review)
Web access: yes (arxiv.org, export.arxiv.org, api.crossref.org and www.nature.com; Elsevier hosts are refused by the proxy and were not tried again)

Mechanical checks run first, in this order: `verify_citations.py` (17 records, 17 matches; 18 of 18 after C-018 was added), `build_claims.py --write` (35 claims; 32 claim texts matched exactly, 3 to check by hand), `validate_review.py`.

## 1. Sources

Collected by searching every phase file for citation ids, DOIs, arXiv identifiers and bracketed reference numbers used with a statement about their content. One source had no entry: reference [41], whose title the C-04 block uses. It was added as C-018 (correction 9). References that appear only in the Phase 1 triage table with a record check ([25], [29], [37] and the background references) are not given ids, following the review's own rule in Appendix B.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | [38] Rao et al., Thin Solid Films 805, 140503 (2024) | metadata | could not open | — | Kept as unverified. Elsevier host refused by the proxy; the Crossref record has no abstract. Only the title is used (C-01, C-06), marked as unread. |
| C-014 | [32] De Vasconcellos Neto et al., ACS Appl. Nano Mater. 9, 8227 (2026) | metadata | could not open | — | Kept as unverified. The Crossref record has no abstract; the publisher host was not tried. A-02 says it was not read. |
| C-016 | [39] Stoeffler and Gautier, Phys. Rev. B 44, 10389(R) (1991) | metadata | could not open | — | Kept as unverified. Record matched by the lookup script; no open copy was looked for. C-04 says it was not opened. |
| C-017 | [40] Basumatary et al., Micro and Nanostructures 174, 207491 (2023) | metadata | could not open | — | Kept as unverified. Elsevier host refused by the proxy; the Crossref record has no abstract. C-04 says it was not opened. |
| C-018 | [41] Zhao et al., Phys. Rev. B 60, 1216 (1999) | metadata | could not open | — | Added in this phase and kept as unverified. Record confirmed on Crossref; no abstract. C-04 uses its title only and now says so. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013, C-015 (13 sources).

No source was found to be misattributed, unsupported or nonexistent.

How each valid source was checked in this phase:

- Records: all 18 identifiers resolve to the reference as given (script lookup). For the nine sources read on arXiv (C-001 to C-006, C-008 to C-010) the arXiv record was fetched again: title, authors and the DOI of the published version agree with the reference in every case. Two arXiv titles differ slightly from the published ones (C-002 "trilayers" for "trilayered hybrids"; C-005 "Spin-Hall effects" for "Spin Hall effect"); the review already notes the second.
- Sources behind the Critical finding and the Contradicted verdict, opened and read at the passages used:
  - C-001 (E-01, E-02, E-06, E-08, F-01): full text. The source reports an Ic asymmetry that reverses with the EuS magnetisation, hysteresis in Ic "which resembled the magnetic hysteresis of the EuS film", the same effect in V/EuS and Nb/EuS without Pt and in Nb/Al2O3/EuS, and a fringing-field and screening-current explanation. The quotation is verbatim. The review's statement matches.
  - C-002 (E-01, E-08): full text. 1000 % (∆R/Rmin) below Tc in trilayers and "only minor" in bilayers (8 % of the normal resistance, 70 % of Rmin) are as the review says; the review limits its use to trilayers.
  - C-003 (A-04): full text, section C "Multilayer transversal structures". The junction is "translation invariant in the (x, y) plane", carries Rashba and Dresselhaus constants α and β (Eqs. 65-66), and the long-range component is generated "for any value of α and β" when all components of the exchange field are finite. The mechanical match missed the quotation because of a footnote mark ("Ho layers5"); it is verbatim.
  - C-004 (A-04, A-05): full text; all four quotations found.
- Sources behind Major findings:
  - C-005 (E-03, E-04): full text. "The electric voltage across the junction is set to zero. Hence, the supercurrent is provided by the phase difference between two electrodes." is verbatim (missed mechanically because of a line-break hyphen).
  - C-006 (D-10, E-03, C-06): full text. Nb(160nm)/Pt(5nm)/Ni(20nm)/Nb(160nm), 4.8 K, ±150 µA, and X-ray reflectivity are as stated. Its Fig. 4(c) was looked at again: |ΔR| reaches about 1 to 1.7 mΩ.
  - C-008 (B-02): full text; quotations found.
  - C-010 (B-02, E-07): full text; "Control samples of Nb/Pt and Nb/Co/Pt" and "a clear, rapid Tc suppression of 40 mK" found; the supporting quotation is in the abstract.
  - C-009 (B-02, E-05): abstract, with the first paragraph of the introduction. The sentence quoted under E-05 is in the introduction, not the abstract (correction 6).
  - C-013 (E-02): abstract, fetched again from Crossref; the quotation is there.
- Others: C-007 and C-012, abstract level; quotations found in the saved publisher pages. C-015: the Crossref record carries an abstract, which was read in this phase; its status went from unverified to confirmed (correction 7).

## 2. Numbers

Figure values behind the Critical finding were read again from the embedded images of Fig. 4(a), Fig. 4(d), Fig. S1 and Fig. S2, and from Fig. 4(c) of [34]. My readings: Fig. 4(a) forward sweep 0.61 Ω at −150 mT, 0.02 Ω at +37 mT, 0.27-0.30 Ω after the step, 0.08 Ω at +150 mT; reverse sweep 0.12 Ω at +150 mT, 0.67-0.68 Ω at −37 mT, 0.43 Ω after the step, 0.63 Ω at −150 mT; smooth device 0.070-0.072 Ω. Fig. 4(d): +0.40 to +0.43 Ω and −0.32 Ω at 2 K, about 0.08 Ω at 4 K. Fig. S2(c): +0.26 and −0.13 Ω. Fig. S1: 0.076 and 0.069 Ω. All agree with the review's readings within its stated reading uncertainty.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01; synthesis 1, 3.1 | step is six times the smooth barrier resistance | 6.0 | 0.42 Ω / 0.07 Ω | yes |
| Group E numbers; E-01 | background slope −3.15 and −2.94 mΩ/mT, mean about −3.0 | −3.16, −2.94; mean −3.05 | (0.02 − 0.61) / 187 mT; (0.125 − 0.675) / 187 mT | yes |
| Synthesis 3.1 and E-01 item 3, as first written | R falls "from 0.61 Ω at −150 mT to about 0.1 Ω at +150 mT, a slope of about −3.0 mΩ/mT" | −1.7 mΩ/mT between those two end points | (0.1 − 0.61) Ω / 300 mT | no: −3.0 mΩ/mT is the slope within one branch, not between the end points. Wording corrected (correction 1) |
| E-01; synthesis 3.1 | 140 mT between branches, ± 70 mT | 140 mT (138 mT with the mean slope 3.05) | 0.42 Ω / 3.0 mΩ/mT | yes |
| E-01; synthesis 3.1 | ΔV even 0.37 Ω·\|I\|, odd 0.05 Ω·\|I\| | 0.37, 0.05 | (0.42 + 0.32)/2; (0.42 − 0.32)/2 | yes |
| Group E numbers | Fig. S2(c): 0.195 and 0.065 Ω·\|I\| | 0.195, 0.065 | (0.26 + 0.13)/2; (0.26 − 0.13)/2 | yes |
| E-01; synthesis 3.1 | stray field 40-60 mT | 40-60 mT | N = 20/300 to 20/200 = 0.067 to 0.10; × 0.6 T | yes (µ0Ms of Ni is a recalled value, as the review says) |
| Consistency of the offset picture (my own check) | — | 0.59 Ω at −150 mT, 0.11 Ω at +150 mT | midline R = 0.35 Ω − 3.0 mΩ/mT × µ0H, shifted by ∓ 70 mT: 0.35 + 3.0 × 0.080; 0.35 − 3.0 × 0.080 | yes, against 0.61 and 0.125 Ω read |
| D-10; synthesis 3.2 | factor 250-400; "2.6 orders of magnitude" | 235 to 420; 2.6 | 400/1.7, 420/1.7 = 247, 400/1, 420/1; log10(400) | yes, to rounding |
| D-10 | factor above 200 within the paper | 210 | 0.42 / 0.002 | yes |
| E-07 | effect "some hundred times larger" than in [42] | about 150 | 6 K / 0.040 K | yes |
| Others, chosen at random: B-01 | trilayers 0.17 to 0.39 K below the bilayer | 0.17, 0.39 | 8.10 − 7.93; 8.10 − 7.71 | yes |
| B-02 | 0.09 K, "a quarter to a half of the effect" | 0.09 K; 0.23 to 0.53 | 7.93 − 7.84; 0.09/0.39, 0.09/0.17 | yes |
| D-07; synthesis 2 | about fivefold between 2 K and 4 K | 5.3 | 0.42 / 0.08 | yes |
| C-01 | RMS at most 0.55 nm on a 1.1 nm range | 0.55 nm | 1.1 / 2 | yes |
| E-07; synthesis 3.2 | two to three times the normal-state resistance | 1.9 to 3.2 | 14.2/7.4, 14.2/5.3, 16.7/7.4, 16.7/5.3 | yes |

One reading in the synthesis disagreed with the review's own scrutiny block: section 3.1 said the rough devices' R(T) "is still falling at 2 K (Fig. S2(a), (b))". In Fig. S2(b) the resistance is flat near 0.33-0.35 Ω below about 3.5 K, as the D-03 block already says. Corrected (correction 2).

## 3. Quotations

All 35 claim texts and every other quoted string in the phase files (223 strings) were compared mechanically with the paper's text and with the saved copies of the sources.

- Claim texts: 32 matched exactly. The three not matched were checked by hand and are verbatim: A-03 and E-01 (the text extraction drops the hyphen at a line break: "inplane", "spinvalve"), and D-01 (the sentence runs across the Fig. 3 caption at the page break on pp. 3-4). Locations are right for all three.
- Quotations from sources: all found, four of them by hand (C-003, C-005, C-010 and C-013, defeated by a footnote mark, a line break, a spaced hyphen and spaced symbols).
- Quoted strings that are not in the paper, none belonging to a Critical or Major finding: `"controlled by bias current"` in the registry's tier note for D-06, `"delayed transition"` in `04_references/ref_42.md`, and two role descriptions in the Phase 1 triage table that were set in quotation marks. All four were paraphrases; the quotation marks were removed or the paper's words restored (correction 8).
- "Nb(40nm)/Pt(d_Pt)/Ni(100nm) trilayer structure" in `00_extraction.md` differs from the paper only in how the subscript is written.

## 4. Consistency

After the corrections, `claims.json` was rebuilt with `build_claims.py --write` and compared by program with Appendix A of the synthesis: 35 claims, 35 rows, no difference in verdict, severity or confidence. Before the corrections the first build gave 1 Critical and 13 Major, the same claims that Appendix A then listed, and the blocks of those 14 claims, read in full, agreed with the table.

One structural point: the E-03 block listed "Blocked by: E-01", while the registry makes E-01 depend on E-03 and gives E-03 no dependence on E-01, and E-03 fails on its own evidence. The line was removed (correction 5).

Each of the 13 Critical or Major claims appears in exactly one issue heading of section 3: I-1 (E-01, E-02, E-03, E-04, E-06, F-01), I-2 (E-05, E-08, D-10), I-3 (C-06, C-04, A-04), I-4 (B-02).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | The rough barrier is not the smooth barrier, so 0.07 Ω is the wrong yardstick; and a valve next to a superconductor acts by changing the superconducting state, so its step is not bounded by a barrier resistance. The Ni stray field is present in the smooth devices too, and they show nothing. | In part: the stray-field point is answered in E-08 and I-2 (a fully superconducting device has no resistive part for the field to act on); the scale point was in `05_methods.md` Topic 8 but not in the block. | answered with evidence: the same rough device falls to 0.02 Ω at +37 mT (Fig. 4(a)), so the steps are not a term added to a normal barrier; the review's conclusion that the step is a change of superconducting state stands, and the paper offers no test that separates a triplet valve from a stray-field shift of the field-odd background. Wording tightened (corrections 1 to 3). Severity re-rated Critical: the attribution is the title claim and no narrower form of it is supported; the observation is judged separately in D-04. | — |
| E-02 (Major) | With one moment fixed, a valve gives exactly this: one step per sweep, in opposite directions. | yes, in E-02 (the fixed second moment is the thing to be shown) | none | — |
| E-03 (Major) | [18] ties the polarisation to the current, and [34] found the bias-dependent asymmetry before. | yes, in E-03 ([34] is the same inference; [18] is for in-plane supercurrent; no in-plane direction is selected for a perpendicular current) | none to the verdict; "Blocked by" line removed (correction 5) | — |
| E-04 (Major) | Supercurrent flows in the proximitised Pt near each Nb interface whether or not the two electrodes are coupled, so the prediction should carry over. | yes, in E-04 (the source sets the voltage to zero and treats in-plane flow; the extension is a hypothesis) | none | — |
| E-05 (Major) | Roughness sets the Rashba coupling and with it the conversion; rough against smooth is the dependence. | yes, in E-05 and I-2 (two growth conditions; efficiency never measured; electrode state differs) | none | — |
| E-06 (Major) | Fig. 4(d) shows both controls: the field switches the state and the bias reverses the step. | yes, in E-06 (narrower statement kept; no switching at fixed field) | none | — |
| E-07 (Major at the start) | The sentence says "could be"; it is offered as a possibility and nothing is concluded from it. | no | severity lowered to Minor; verdict unchanged | Discussion, p. 5: "This delayed superconducting transition … could be a signature of the significant drainage of singlet cooper pairs". The paper states the reading as a possibility, and its conclusion paragraph (p. 5) does not use the delayed transition. Correcting the sentence leaves the paper's conclusions where they were; the confound it points to is carried by E-08 and E-05, which stay Major. |
| E-08 (Major) | The null in smooth devices is what the mechanism predicts, with the same Ni layer and the same stray field. | yes, in E-08 | none | — |
| F-01 (Major) | Whatever the mechanism, the devices show a new, large, controllable resistance contrast. | yes, in F-01 (the contrast is acknowledged; the claim is about using triplet pairs) | none | — |
| D-10 (Major) | Rough and smooth devices of the same nominal stack at the same 2 K differ by more than 200, so the comparison is like for like inside the paper. | yes, in D-10 (the two families differ in the growth pressure of the Nb and in their superconducting state) | none | — |
| C-04 (Major) | A magnetisation that follows a wavy layer has local out-of-plane components; the later saturation shows it, and [39], [40] report it. | In part: the block gives the in-plane alternatives and the missing out-of-plane loop. It read the title of [41] as "an in-plane mechanism" without having opened it. | wording corrected (correction 9); verdict unchanged, because an in-plane loop cannot show the component and [39], [40] remain unread | — |
| C-06 (Major) | The roughness is shown, and the two consequences follow from it by known physics. | yes, in C-06, A-04 and C-04 | none | — |
| B-02 (Major) | A Pt spacer should shield Nb from the Ni exchange field and raise Tc; it lowers it, which points to an extra drain. | yes, in B-02 (ordinary proximity to Pt and interface transparency; no Nb/Pt film) | none | — |
| A-04 (Major, Contradicted) | The term meant is the one for the drift momentum of the bias current; and [28] found no triplets in flat junctions, as the premise would have it. | yes: the first in A-04 (Alternatives, Strongest reading); the second in A-04 and A-05 ([28] keeps α ≠ 0 for flat junctions, expected triplets, and gives other possible reasons for its null) | none. Checked against C-003 section C: Eqs. (65)-(66) are a Rashba term with its axis along the current in a structure translation invariant in the plane. | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The slope −3.0 mΩ/mT was attached to the fall between −150 and +150 mT, which is −1.7 mΩ/mT; −3.0 is the slope of each branch up to the Ni reversal. | Sentence rewritten to give the per-branch slope with its end points. | `06_synthesis.md` (3.1), `03_scrutiny/group_E.md` (E-01 item 3) | E-01 | no |
| 2 | The synthesis said both rough devices' R(T) is still falling at 2 K; Fig. S2(b) is flat near 0.33 Ω below 3.5 K, as D-03 says. Related phrases said the transition runs "to below 2 K". | Reworded: neither device reaches 0.07 Ω; one is still falling, one levels off. | `06_synthesis.md` (1, 3.1), `03_scrutiny/group_E.md` (E-01 item 2), `03_scrutiny/group_C.md` (C-06), `05_methods.md` (Topic 1) | E-01, C-06 | no |
| 3 | "Spin-dependent scattering cannot change a resistance by more than the resistance of the layers it happens in" was stated as a rule and measured against the smooth devices only; and "The attribution does not [hold]" read as stronger than Unsupported. | The scale argument now also uses the rough device's own minimum of 0.02 Ω (Fig. 4(a)); "is not established" replaces "does not". E-01 summary reworded. | `06_synthesis.md` (1, 3.1), `03_scrutiny/group_E.md` (E-01) | E-01 | no |
| 4 | E-07 was rated Major although the paper offers the reading as a possibility and concludes nothing from it. | Severity Minor. Removed from the heading of I-2, kept in its text as a Minor point, added to section 4, Appendix A updated. | `03_scrutiny/group_E.md`, `06_synthesis.md`, `04_references/ref_42.md`, `claims.json` | E-07 | severity only |
| 5 | E-03 listed "Blocked by: E-01" against the registry's dependencies. | Line removed. | `03_scrutiny/group_E.md`, `claims.json` | E-03 | no |
| 6 | A sentence of [36] quoted under E-05 was labelled as from the abstract; it is in the introduction. | Label corrected; note added to C-009. | `03_scrutiny/group_E.md`, `citations.json`, `06_synthesis.md` (Appendix C) | E-05 | no |
| 7 | [33] was recorded as unread; its abstract is in the Crossref record. | Abstract read; C-015 now abstract, confirmed, with a quotation. A-02 says what the abstract supports (an explanation of magneto-transport data, not a magnetization measurement). | `citations.json`, `03_scrutiny/group_A.md`, `06_synthesis.md` (4, 6, Appendix B, Appendix C) | A-02 | no |
| 8 | Four paraphrases stood in quotation marks. | Quotation marks removed or the paper's words restored. | `02_claims_registry.md`, `04_references/ref_42.md`, `01_checklist_and_references.md` | none | no |
| 9 | Reference [41] was used by title in C-04 without an entry, and its title was read as "an in-plane mechanism" without the source having been opened. | C-018 added (metadata, unverified); the sentence now says the source was not opened and what its title names. | `citations.json`, `03_scrutiny/group_C.md`, `06_synthesis.md` (6, Appendix B, Appendix C) | C-04 | no |
| 10 | The synthesis said notices were not checked for [32], [33], [41]. | Their Crossref records were fetched in this phase and carry no notice; the two lines were updated. | `06_synthesis.md` (6, Appendix C) | none | no |
| 11 | Appendix B wrote the access level as "full text". | Written as the rubric's value, `full_text`. | `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.

Final counts over the 35 claims: 14 Supported, 10 Partially Supported, 10 Unsupported, 1 Contradicted, 0 Cannot Evaluate; severities 1 Critical, 12 Major, 8 Minor, 14 none.

Sources still unverified and the statements that rest on them:

- C-011 ([38]): only its title is used, in C-01 and C-06, to note that the cited work also concerns the electrical properties of Nb films. Marked as unread.
- C-014 ([32]): named in A-02 as not read. No statement rests on it.
- C-016 ([39]) and C-017 ([40]): named in C-04 as not opened; the review describes them by their records only. The verdict on C-04 rests on the paper's Fig. 2(c), not on them.
- C-018 ([41]): its title is quoted in C-04, marked as not opened.

No Contradicted verdict and no Critical severity rests on an unverified source: E-01 rests on locations in the paper and on C-001 and C-002, and A-04 on C-003 and C-004, all four read in full text at the passages used.

One value remains recalled and not verified, as Appendix C of the synthesis says: µ0Ms ≈ 0.6 T for Ni, used only for the order of magnitude of the stray field.
