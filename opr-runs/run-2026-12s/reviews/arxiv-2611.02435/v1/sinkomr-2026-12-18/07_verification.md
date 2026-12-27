# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the phase files and the review folder but not the reasoning behind them. It re-opened the sources behind the Major findings (arXiv PDFs of C-001 and C-002), re-ran the reviewer's scratch models (`model.py`, `finite.py`) and rebuilt the corner-impedance calculation independently from Fig. 1(a) of the paper (own code, own indexing).

## 1. Sources

No source was found to be misattributed, unsupported or nonexistent. Two sources could not be opened beyond their bibliographic record.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Tian et al., PRB 107, 094107 (2023) (paper's [59]) | metadata | could not open (publisher page blocked; no arXiv version found by title search) | none | stays `unverified`; the statement attached to [59] (G-01) stays marked unverified, the physics is carried by C-002 |
| C-007 | Wu et al., PRB 105, 195127 (2022) (paper's [58]) | metadata | could not open (same) | none | stays `unverified`; G-02 rests on [57] (C-003) and [55] (C-010) for what was checked; novelty relative to [58] stays unassessed |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-009, C-010, C-011 (9 sources). Record lookup (`verify_citations.py`): 11 of 11 records match on first author, year and title.

What was found when the sources were opened (details and quotations in `citations.json`):

- C-001 (Imhof et al., full text, arXiv:1708.03647): supports every use. The negative control the review points to is there: "our choice of boundary termination renders one corner topologically non-trivial … and the opposite corner trivial". Also confirmed: grounding of edge and corner sites so the Laplacian diagonal vanishes at ω0, and corner-resonance height limited by the inductors' DC resistance.
- C-002 (Luo and Zhang, full text, arXiv:1903.02448v3): supports the use (F-01, A-02, G-01). One nuance the review states correctly in G-01 but F-01 words as "on-site loss": the source uses staggered gain/loss on a different lattice, and is theory only. Not a change of verdict, since a uniform decay is a global shift.
- C-003, C-005: confirmed at full text. C-004: the review had read the abstract; the full text was opened and confirms the use (the arXiv title has no "-like", the journal title in Crossref does).
- Upgraded from `unverified` (metadata) to `confirmed` because the source could be opened in this run: C-008 (Lee et al., full text, arXiv:1705.01077), C-009 (Schomerus, full text, arXiv:1908.06312), C-010 (Wetter et al., abstract, arXiv:2303.07346). The arXiv pages name the same DOIs.
- Added C-011 (Benalcazar et al., Science 357, 61, paper's [15], full text arXiv:1611.07987) because A-01 names it as the standard result; the review had it as a Crossref record only.

## 2. Numbers

All inputs from the paper: C1 = 10 nF, C2 = 100 nF, L1 = 200 nH (RLC board); C1 = 100 nF, C2 = 10 nF (LC board); R = 6.61 mΩ and 100 mΩ; fref = 1.05 MHz.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03; I-1 (Major) | γ̄c = 19.8 | 19.799 | 2√(10² − 2) = 2√98 = 2 × 9.8995 | yes |
| A-02 (supports I-1) | gap closes at γ̄c, reopens | gap < 0.005 at γ̄ = 19.8 only, 1.414 above | independent Bloch Hamiltonian from Fig. 1(a), minimum \|Re ε\| over a 41×41 k grid, γ̄ scanned 15–25 in steps of 0.05 (`/tmp/claude-0/s/349003624585/scratchpad/v7/indep.py`) | yes |
| A-06; I-1 (Major) | fc = 1.027 MHz | 1.0273 MHz | ωc = [(2C1 + C2)L1]^(−1/2) = (120 nF × 200 nH)^(−1/2) = 6.455×10⁶ s⁻¹; /2π | yes |
| A-06 | γ̄ = 2.3×10³ at 6.61 mΩ | 2344 at fc; 2293 at fref | 1/(ωc R C1) = 1/(6.455×10⁶ × 6.61×10⁻³ × 10⁻⁸) = 1/(4.267×10⁻⁴) | yes |
| A-06 | γ̄ = 1.5×10² at 100 mΩ | 154.9 at fc; 151.6 at fref | same formula with R = 0.1 Ω | yes |
| I-1 (Major) | loaded points 7.6 and 118 times above γ̄c | 7.58 (1.5×10² / 19.8), 118.4 (2344 / 19.8) | with the exact 154.9 or 151.6 the first factor is 7.8 or 7.7 (Topic 2 of `05_methods.md` uses 7.8); same statement within rounding | yes |
| I-1; A-06 | R_c = 0.78 Ω | 0.7825 Ω | 1/(ωc C1 γ̄c) = 1/(6.455×10⁶ × 10⁻⁸ × 19.8) = 1/1.278 | yes |
| F-01 block (Major) | isolated corner \|Z\| = 363 Ω and 24 Ω | 363.1 and 24.0 Ω | Schur complement of one C2 bond to a node grounded through R: Z = 1/(ω²C2²R); ωC2 = 0.6455 S, (ωC2)² = 0.4167; × 6.61×10⁻³ → 0.002754 → 363.1; × 0.1 → 24.0 | yes |
| C-03, F-01 block | modelled corner \|Z\| 355 Ω at γ̄ = 2343; measured ≈ 44 Ω, "about 8 times" | 354.8 Ω from the independent 4×4 model (η = 10⁻³, ωc); 355/44 = 8.07 | `indep.py`: J = iH + ηI in units of 1/(ωc C1) = 15.49 Ω | yes |
| D-02 | model corner/lossless-noncorner 4.4 at γ̄ = 152, 750 at 2343 | 4.5 at 154.9 (Z 24.0 Ω, lossless mean 5.31 Ω); 750.3 at 2343.7 | `indep.py`; the review's 23.5 Ω uses γ̄ at fref with the unit at fc, a 2 % difference, no effect | yes |
| D-01, D-02 (D-02 headline) | 7.671/3.870 = 1.98; 2.677/1.452 = 1.84; contrast factor 2.7 | 1.982; 1.844; 3.870/1.452 = 2.665 | division | yes |
| D-01 | upper bound 2.07 for grounded-node inflation | 2.067 | 124/(124 − 64) = 124/60 | yes |
| D-03 (random 1) | damping λ²/γ̄ = 0.0427 and 0.67 | 0.04268 and 0.6667 | 100/2343.7 and 100/150; the scratch models give −0.0427 (finite.py) and −0.67 (model.py) | yes |
| A-06 (random 2) | LC board fc = 0.777 MHz | 0.7766 MHz | ωc = (210 nF × 200 nH)^(−1/2) = 4.879×10⁶ s⁻¹ | yes |
| A-05 (random 3) | parasitic γ̄ of order 10⁻³ | 6.5×10⁻⁴ | ωC1 = 0.06455 S; loss per bond ωC1 × (ωC1 × 10 mΩ) = 4.2×10⁻⁵ S; divided by ωC1 | yes (order of magnitude) |
| E-02 (random 4) | ≈ 6.1 on the lossless-only denominator | 6.06 | 12.007 / 1.982 (inflation taken from Fig. 4(d) values; an estimate) | yes |
| C-01 (random 5) | loss ratio falls from 15.1 to 9.1 with 5 mΩ added | 15.13 to 9.04 | 100/6.61; 105/11.61 | yes (9.0 versus 9.1: rounding of 11.6) |

Figure readings that Major finding F-01 rests on were looked at again on the 300-dpi page 1: markers in Fig. 1(b) at (λ, γ̄) = A (0.1, 0), B (10, 0, open circle), C (10, about 150), D (10, about 2200); no marker between γ̄ = 0 and 150 (log axis calibrated on the 100, 1000 and 3000 ticks: C reads 156, D 2200, the λ = 10 diamond 31). The printed ratios 2.677, 7.671, 1.452, 3.870 were not re-read from the maps; they are the paper's own numbers.

Not recomputed (not behind a Critical or Major finding, and not drawn at random): the e³ ≈ 20 peak-height ratio and the P̃ baseline ratios read off Fig. 2(c), 3(e), 4(a).

## 3. Quotations

- `build_claims.py`: 24 of 31 claim texts match the paper's text exactly; 5 match as words only (A-03, A-06, B-05, C-01, D-03) and 2 were not found (A-04, B-02). No Critical claim exists. All seven were compared by hand with the TeX source (`electric_qqi_v22.tex`) and the page images: the differences are symbols, a line-break hyphen ("edge-dominated" is split as "edgedominated" in the reading-order text) and spacing ("f , and g"). All seven are verbatim. A-03 joins two sentences of p. 2 with a marked ellipsis (the omitted sentence is the one on the gap closing at Γ); both parts are verbatim and correctly located.
- Every double-quoted passage of the paper in the scrutiny blocks, the methods file and the synthesis (about 60) was matched mechanically against the paper text; all match except one wording slip, repaired (section 6, #3). Locations of the quotations used in the Major finding were checked on the pages: "characterizes response visibility, not the bulk topological invariant" is on p. 5; "We have experimentally realized loss-induced quadrupole topology" on p. 6; "Both lie above γ̄c in the predicted quadrupole regime" on p. 5.
- Quotations from outside sources (Imhof, Luo and Zhang, Gao, Wang, Benalcazar) were matched against the PDFs opened in this run; all found.
- Not matched: none that belong to the Major finding.

## 4. Consistency

Verdict, severity, confidence and tier of all 31 claims were compared between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (built by the script from the registry and the blocks). No difference. Counts: 23 Supported, 4 Partially Supported, 4 Cannot Evaluate; 2 Major, 6 Minor; 6 headline claims. The citation-verification header (`partial`) agrees with `citations.json` (9 confirmed, 2 unverified) and with `run.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Major, headline) | "The same λ = 10 board was measured at γ̄ = 0 (marker B, trivial, no corner response) and at two losses above γ̄c (C, D, quadrupole, corner response); Fig. 1(b) codes them unresolved and resolved. That is the loss-induced transition, observed on one lattice. We never claim the bulk invariant was measured: the criterion 'characterizes response visibility, not the bulk topological invariant', and the maps are 'consistent with' the predicted phase. A boundary response in a lattice whose bulk phase is computed is the standard evidence in topolectrical work (Imhof et al.)." | Partly: I-1 already says the data are a before/after comparison on one board and gives the narrower statement that stands. The review's checklist answer for P-26 ("departs") did not say that the board does cross the predicted boundary between B and C. | answered with evidence; severity kept Major. The block now records the reply. | The reply holds for the narrower claim (loss switches on a corner response on one board, in the region the model assigns to q_xy = 1; Fig. 1(b) markers, p. 5). It does not remove the shortfall: the abstract and conclusion state realization of the topology ("We have experimentally realized loss-induced quadrupole topology", p. 6), while no gap, invariant or point nearer than 7.6 times γ̄c was measured (Fig. 1(b)), and the strong-loss response at γ̄ = 118 γ̄c is the isolated-corner limit (independent calculation: 1/(ω²C2²R) = 363 Ω, model 355 Ω). The paper's own caveat covers the metric, not the title. A narrowing of the headline is still needed, so Major stands; Critical is not met because the narrower claim stands. |
| F-04 (Major, headline, blocked by F-01) | "'Connect' is what Fig. 1(b) does: markers A–D on the computed phase diagram, coded by the observed corner enhancement. The sentence does not say the transition was observed, and the paper words the link as 'consistent with'." | Partly: the block gives the narrower reading (consistency). | considered a lowering to Minor and kept Major: the reply holds for the narrower statement only, the sentence sits beside the abstract's "we experimentally realize loss-induced quadrupole topology" and inherits its gap, and the validator's rubric check requires Major for a headline claim judged Partially Supported. Block gets a defence note. | Abstract; Conclusion p. 6 ("consistent with the predicted quadrupole phase"); Fig. 1(b) caption; p. 5 ("not the bulk topological invariant"): these answer the objection for the narrower statement, which the review already states. |

No Critical findings and no Contradicted verdicts exist, so nothing else is subject to the pass. A-02, an unflagged headline claim rated Supported, was also read against the same reply and needs none: the review already states that the transition is a calculation.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Defence-pass reply to F-01 and F-04 was not recorded in the blocks (the review did not say that markers B–D do straddle the predicted boundary) | Authors' reply and why Major stands added to the F-01 block; defence note added to the F-04 block; I-1 text names the reply | `03_scrutiny/group_F.md`, `06_synthesis.md` | F-01, F-04 | no |
| 2 | Four sources were marked unverified/abstract-only although they could be opened: C-004 (abstract), C-008, C-009, C-010 (metadata); [15] had no entry | Opened and recorded: C-004 full text, C-008 and C-009 full text, C-010 abstract; C-011 added. Synthesis header sentence, section 6, Appendix B and C and the G-02 and D-03 blocks updated; Phase 7 note in `ref_61.md` | `citations.json`, `06_synthesis.md`, `03_scrutiny/group_G.md`, `03_scrutiny/group_D.md`, `04_references/ref_61.md` | G-02, G-03, D-03, A-01 | no |
| 3 | Quotation of the paper not verbatim: "measured mean resistance 6.61 mΩ" (the paper has "… resistance R = 6.61 mΩ") and "component-based estimate" (paper: "estimates") | Restored the exact words | `05_methods.md`, `06_synthesis.md` | C-01 | no |

Remaining notes, not errors and not changed: the I-1 factor "7.6" uses the paper's rounded 1.5×10² (7.7–7.8 with the exact value); the F-01 literature line says "on-site loss" for C-002, which uses staggered gain/loss.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), and no remaining statement that C-004, C-008, C-009 or C-010 is unverified or abstract-only.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 (paper's [59], Tian et al.): the attribution of the "distinct route" sentence to [59] (G-01, Supported with Medium confidence on the strength of C-002); also named by the paper for the Wilson-loop method (A-02).
- C-007 (paper's [58], Wu et al.): the "second-order topology induced by resistances in electric circuits" precedent (G-02 partly) and the unassessed novelty of the experiment relative to it (Appendix C).
