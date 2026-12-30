# Verification log

Done in a fresh context: yes. Phases 0–6 were written in another session; this session performed Phase 7 without subagents. Web access: yes.

## 1. Sources

Searched Phases 1–6 for citation IDs, identifiers and URLs. Four sources underpin substantive discussion; the remaining numbered references in the checklist are the paper's triage inventory, not additional sources used to substantiate review findings. Added the record for paper reference 50 because the triage reports its metadata check. Identifier lookup matched all five; C-004's HTML chemical subscript caused an automated title-comparison warning, resolved against the publisher record. Source text was opened again for C-001–C-004. Their supporting passages and version URLs are in `citations.json`; C-004's author-hosted copy was opened through its indexed PDF page. Published versions of the three preprints were not read. No notice was reported by the record checker, which does not guarantee completeness of notice checking.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Mei et al. (paper ref. 50) | metadata | could not assess content; not opened as full text | — | Unverified; bibliographic triage only, not a finding's evidence. |

Valid: C-001, C-002, C-003, C-004 (4 sources). C-001 demonstrates fluctuation-dominated STM in Pb; C-002 calculates a symmetry-dependent continuum response in a cuprate, including signed versus magnitude current; C-003 demonstrates theoretical feasibility of nodeless d wave in a model with SOC; C-004 discusses FeSe structure and interface variability. None independently establishes the FeSe experiment's sign structure.

## 2. Numbers

No numerical estimate derived by the review is necessary for the five Major findings: those turn on qualitative map comparison, the squared observable, incomplete controls and missing supplement. Checked the following other values in Methods Topic 3 and synthesis, including the estimate relevant to junction interpretation. The equal-gap calculation is illustrative only and does not infer the actual asymmetric-junction current.

| Where | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods 3, synthesis | 375 kΩ | 375 kΩ | 0.030 V / (80×10⁻⁹ A) | yes |
| Methods 3 | 2.67 μS | 2.667 μS | 1/(375,000 Ω) | yes |
| Methods 3 | 500 kΩ, 2 μS | 500 kΩ, 2 μS | 0.005 V/(10×10⁻⁹ A); reciprocal | yes |
| Methods 3, synthesis | 5.9 nA | 5.864 nA | π(1.4×10⁻³ V)/(2×375,000 Ω) | yes |
| Methods 3, synthesis | 0.14 K | 0.1398 K | ℏ(5.864×10⁻⁹ A)/(2e kB) | yes |

## 3. Quotations

`build_claims.py --paper` matched all 23 registry claim texts exactly against the supplied text; the same quotations are present in the scrutiny blocks and their stated locations were checked against the corresponding passages. The two short sample descriptions and data-availability quotation in extraction also match the paper's abstract, conclusion and data-availability section (line wrapping ignored). No unmatched claim quotations. Text extraction can obscure symbols, but the mechanical check reported no unmatched claims requiring a hand exception.

## 4. Consistency

Compared all 23 claim verdicts, severities and confidence levels in the scrutiny blocks, generated `claims.json`, and synthesis Appendix A: no discrepancies. Counts: 11 Supported, 8 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate; five Major, seven Minor, no Critical or Cosmetic. Six headline claims. The Cannot Evaluate headline concerns missing evidence, not a demonstrated failure.

## 5. Defence pass

| Finding | Strongest reply for the authors from the paper | Answered in the review? | Action | Passage and assessment |
|---|---|---|---|---|
| B-01 | Fig. 2 provides site-resolved maps and line profiles, and the text reports robust positions across measurements. | Yes, synthesis 2 and I-2. | Retain Partially Supported / Major. | pp. 4–5, Fig. 2 and Supplementary Fig. 4: the shown pattern is clear, while claimed repeatability is assigned to missing material and exact zero has no stated threshold. |
| C-03 | Fig. 3 compares both maps and line profiles and specifies principal spatial features, not a fitted parameter. | Yes, I-2 acknowledges qualitative geometry. | Retain Partially Supported / Major. | p. 6, Fig. 3a,c,d and Methods p. 17: principal geometry agrees but normalized current and squared-current conductance are different observables; close quantitative correspondence is not shown. |
| D-02 | Mirror symmetry requires cancellation of opposite-sign bond contributions, and the computed map and NbSe2 control agree with the interpretation. | Yes, I-1 and synthesis 2. | Retain Partially Supported / Major. | pp. 5–7, Figs. 2–4: ideal cancellation is persuasive conditional evidence; the conductance does not directly reveal sign, and the different-material control does not eliminate all FeSe-specific alternatives. |
| D-04 | The fully gapped spectrum, spatial nodes, d-wave model, and calculated competing s-wave states collectively identify the fingerprint. | Yes, I-1 and limits. | Retain Partially Supported / Major. | pp. 5–7 and Supplementary Figs. 1, 5: combined evidence supports the candidate, while unavailable alternative-state calculations and non-phase-referenced conductance limit uniqueness. |
| D-05 | The movable s-wave tip and symmetry-enforced cancellation make the response phase-sensitive even without directly measuring its sign. | Yes, I-1 and synthesis 2. | Retain Partially Supported / Major. | pp. 6–7, Fig. 4: the proposed technique is phase-sensitive under its model assumptions; the present evidence does not establish an unqualified local phase identification. |

Each Major concerns narrowing a headline conclusion, not merely an optional control; the paper acknowledges tip-dependent intensity (p. 4) but continues to assert robust nodal positions and identification. No Critical finding rests on an unverified source; no Contradicted verdict was assigned.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Phase 7 was pending and citations lacked a machine-readable table. | Created citations and generated claims from registry and blocks; recorded independent source checks and limits. | citations.json, claims.json, 06_synthesis.md, run.json | all | no |
| 2 | Metadata-only reference 50 was not represented in the citation table. | Added C-005 as unverified, with metadata-only scope. | citations.json, 06_synthesis.md | none | no |
| 3 | Finish date and verification model/context were incomplete. | Recorded UTC finish date, separate context and user-supplied Phase 7 model and effort. | run.json | none | no |

Final sweep: no source is marked as an error, so there is no remaining erroneous source to remove. No severity or verdict changed.

## 7. Outcome

Citation verification: partial. C-005 remains unverified beyond metadata and supports only the triage record statement. The paper's other references, apart from the four opened substantive sources, were not individually verified for content; notice checks remain incomplete. The supplement, raw maps and model inputs are unavailable, limiting evaluation of calibration, replication and competing-state calculations.
