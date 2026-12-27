# Verification log

Done in a fresh context: no. The run had no tool for spawning sub-agents (only remote-session tools, which are not sub-agents of this run), so the whole method, including this phase, was run in one agent as SKILL.md allows. To compensate, every source was re-opened or re-queried in this phase rather than checked from memory of earlier phases, and the record check was re-run with `scripts/verify_citations.py` on the citations table. The run was not resumed: the output folder did not exist at the start.
Web access: yes

## 1. Sources

No source returned an error or could not be opened.

Valid: C-001 to C-022 (22 sources). Record check with `verify_citations.py` on all 22 identifiers: 22 matches, no correction or retraction reported. Each supporting quotation in `citations.json` was compared against the text opened in this run (arXiv full texts for C-001 to C-006 and C-008; OpenAlex abstracts for the rest). Seven sources were read as arXiv versions rather than the published versions (noted in Appendix C of the synthesis). C-022 (O'Mahony et al.) is not cited by the paper; its authors and volume were re-checked against the OpenAlex record.

The 31 paper references with identifiers were also checked in Phase 1 (31 matches); identifiers were assigned by the reviewer because the paper gives no DOIs. Ref. 28 (no identifier) was not checked and is not relied on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07 | ν0 = c/(4L) ≈ 27.8 GHz | 27.8 GHz | 2.998e8 / (4 × 2.7e-3 m) = 2.776e10 Hz | yes |
| D-01, A-04 | implied means 43.9 and 52.7 meV | 43.9, 52.7 | 0.869/0.0198 = 43.89; 0.780/0.0148 = 52.70 | yes |
| D-04 | 2 % gap change gives ~4 % change in gJ | 4 % | gJ ∝ Ic² ∝ Δ²; (1.02)² = 1.040 | yes |
| C-03, Topic 4 | gJ ratio < ~0.1 bounds Ic ratio at ~0.3 | 0.32 | √0.1 = 0.316 | yes |
| C-03 | noise ~±1 nS vs 10–16 nS | read from Fig. 3b, ED Figs 3b, 4b | 1/10 to 1/16 | yes (reading) |
| C-01, Topic 4 | map pixel pitch ~0.038 nm, ~40 pixels across | 11.8 image px per map pixel over 470 px for 1.51 nm | 470/11.8 = 39.8 px; 39.8/1.51 = 26.4 px/nm; 26.4² = 697 px/nm² vs 703 stated | yes |
| Topic 4 | map 40 × 31 pixels | 31 | 1.17 nm × 26.5 px/nm = 31 | yes |
| C-03 | moderate pixels within ~0.08 nm = 2–3 map pixels of the diagonal | 2.1 | 0.08/0.038 | yes |
| C-02, Topic 3 | Fig. 3a NN Cu markers 0.42–0.49 nm, NNN 0.60 nm vs 0.38/0.54 nm | 0.42, 0.485, 0.60 | scale 0.5 nm = 143 px at 300 dpi crop: 121/287, 139/287, 173/287 nm | yes (reading) |
| A-02 | ~6.6 supermodulation periods in Fig. 1b | 6.6 | 17.14/2.6 | yes |
| Synthesis | totals 27 / 6 / 0 / 1 / 0 | 34 claims | from claims.json | yes |

## 3. Quotations

All 34 claim texts were compared by script with the paper's extracted text (whitespace-normalized). 31 matched exactly. E-01, E-02 and E-04 contain mathematical symbols that pdftotext garbles; they were compared by eye with the rendered page 8–9 images and are verbatim (E-01 transcribes the displayed equation). Locations were spot-checked for all headline claims. Quotations from the paper inside the scrutiny blocks (for example "almost vanishes", "Schematic", "Cu sites (blue)") were checked against the PDF.

## 4. Consistency

Verdict, severity and confidence were compared for every claim across the scrutiny blocks, Appendix A of the synthesis and `claims.json` (the JSON was generated from the registry and the scrutiny files and then compared with Appendix A). No differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-03 (Major) | Fig. 4 shows the signal vanishing along a full diagonal, and every Cu and hollow spectrum in three fields is flat. | yes, in C-03: the points and one diagonal are credited; what is missing is quantification, more than one marked line, and a larger field | none |
| E-06 (Major) | ED Fig. 6 shows identical quasiparticle spectra at all sites, so the constant-current setpoint places the tip at equivalent conditions; hollow sites are also suppressed, which a setpoint effect would not do; Pb control is uniform. | yes, in E-06 and Topic 2: these points are credited and are why the verdict is Partially Supported rather than lower; ED Fig. 6 used a different tip and setpoint, and no setpoint or second-tip test is shown | none |
| F-01 (Major) | Ref. 23 applies the same method to several superconductors of different symmetry. | yes, in F-01 and ref_23.md: credited as partial support, not independent or refereed | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 literature line first described Kimura et al. (abstract only) beyond what the abstract says | Rewritten to quote the abstract ("a surprising inverse correlation") and draw no further inference | 03_scrutiny/group_D.md | D-04 | no |
| 2 | Registry header and post-Phase-2 note gave 30 claims | Corrected to 34 | 02_claims_registry.md | none | no |
| 3 | F-02 said ref. 23 was posted ten days before the paper | Corrected to eleven days (28 Oct vs 8 Nov 2026) | 03_scrutiny/group_F.md | F-02 | no |
| 4 | run.json had citation_verification "partial" from Phase 0 | Set to "all" after every relied-on source was confirmed | run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was so marked).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Seven deep-dive sources were confirmed from their arXiv versions, and 15 from abstracts only; their statuses are confirmed for the statements the review attaches to them.
