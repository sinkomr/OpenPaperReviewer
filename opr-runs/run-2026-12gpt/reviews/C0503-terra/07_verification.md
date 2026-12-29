# Verification log

Done in a fresh context: yes. Phases 0–6 were written in another session; this checker did not have that session's reasoning. No subagents were used, as instructed.
Web access: yes. Six records were looked up together with `verify_citations.py`: six matches; the two automated title warnings for C-005 and C-006 were checked against the source titles and reflect text normalization. Sources were reopened in this session. The source reference for C-001 uses the published title, while the opened arXiv version has a slightly different title.

## 1. Sources

No source could not be opened and no source was found to be misattributed or unsupported for the claims actually made. C-003 was opened as the published full text in PubMed Central after the prior nature-hosted URL failed; C-006 was opened using the indexed APS full-text rendering after a direct download failed. C-001 and C-002 were read as the recorded arXiv versions, not as published full texts. C-004 is a general CPR review, not a proof of uniqueness for this particular device; C-002 is the specific inverse-problem source. Related ZrTe5 spectroscopy in C-005 and C-006 is evidence in different samples. Records, versions, quotations and URLs are in `citations.json`.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

## 2. Numbers

| Where in review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods Topic 9 and synthesis I-2, Dev 1 | effective area ~3.0 ± 0.4 µm² | 2.95 ± 0.42 µm² | (2.0678×10⁻¹⁵ Wb)/(0.7×10⁻³ T) ×10¹² = 2.95; first-order uncertainty 2.95×0.1/0.7 = 0.42 | yes, rounded |
| Same, Dev 2 | ~2.1 ± 0.2 µm² | 2.07 ± 0.21 µm² | (2.0678×10⁻¹⁵)/(1.0×10⁻³) ×10¹² = 2.07; uncertainty 2.07×0.1/1.0 = 0.21 | yes, rounded |

Fig. 4a,b were re-examined at page scale: roughly 17 oscillations over 12 mT and eight over 8 mT give about 0.7 and 1.0 mT. These are approximate visual readings, not fitted periods; both area calculations assume one flux quantum per period and cannot verify that assumption. No additional independently derived numerical figures were found in the review. Values such as 70 meV and 139 K are reported paper values, not new calculations.

## 3. Quotations

`build_claims.py --paper` matched all 26 registry claim texts exactly, with no word-only or unmatched cases. A separate normalized search of every straight or curly quotation in the other phase Markdown files, excluding outside-source quotations and the user prompt, found each in the paper text; no unmatched quotations. Source quotations were checked against the opened sources with line-break normalization. Locations were compared to the relevant paper passages, in particular the Major findings in Results pp. 5–8, the Fig. 4 caption, the abstract and Discussion pp. 8–9. The symbol in the original C-004 quotation was corrected to CFR.

## 4. Consistency

C-03 originally had the same rating in its block and synthesis, but the defence pass changed it as described below. Its block, group count, headline assessment, synthesis table and generated `claims.json` now agree. All other ratings and confidences agree in the synthesis table and generated claims. The generated file has 26 entries: 10 Supported, 11 Partially Supported, 1 Unsupported and 4 Cannot Evaluate; 10 Major and 6 Minor findings.

## 5. Defence pass

| Finding | Strongest reply from the paper | Answered in review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | The gapped terrace and step-edge enhancement together resemble WTI boundary states. | Yes: I-1 and scrutiny explain compatibility and sample-specific ambiguity. | Keep Major. | — |
| B-02 | All three datasets have high-temperature exponential fits in Fig. 3d. | Yes: I-3 accepts selected fits but notes the restricted range and lack of fit uncertainty and alternatives for the unqualified claim. | Keep Major. | — |
| B-04 | The fitted temperature dependence suggests ballistic channels and Supplementary Note 2 estimates a short bulk mean free path. | Yes: I-1/I-3 identify the inaccessible estimate and the remaining trivial-channel possibilities. | Keep Major. | — |
| C-02 | The minima are stated to have integer flux spacing, with quantitative analysis in Note 5. | Yes: I-2 explains why the missing calibration and geometry prevent checking the numerical assertion. | Keep Major, Cannot Evaluate. | — |
| C-03 | The paper explicitly calls these reconstructed profiles and displays two peaks; it cautions about width. | The old block treated the fact of reconstruction as a reason to discount the claim, although the claim describes that very reconstruction. | Change Partially Supported/Major/Medium to Supported/none/High; retain inversion caveats under C-04. | Results pp. 6–7 and Fig. 4d,e: the reconstruction itself shows the stated peaks; p. 7 acknowledges finite-window limits. |
| C-04 | The reconstruction and two devices locate two projected peaks, consistent with opposite side facets. | Yes: I-1/I-2 accept the projected structure but explain why 3D facet identity does not follow uniquely. | Keep Major. | — |
| C-07 | The same device has contrasting patterns for the two field orientations. | Yes: I-1 accepts the difference while noting geometric and trivial-channel alternatives. | Keep Major. | — |
| C-08 | The paper gives three reasons against trivial channels: replication, orientation contrast and temperature fit. | Yes: I-1/I-3 discuss why those observations do not uniquely exclude trivial channels. | Keep Major. | — |
| D-02 | Fig. 5 compares measured sharp lobes with sinusoidal and sawtooth simulations, and Ic(T) supplies another signature. | Yes: I-3 recognizes both signatures as compatible but notes the restricted simulations and lack of direct CPR measurement. | Keep Major. | — |
| D-04 | The abstract proposes a platform, not an observation of higher-order superconductivity, and Introduction p. 2 calls it an experimental setting for exploration. | Yes: I-4 explicitly treats higher-order superconductivity as prospective; the asserted established facet-resolved platform still relies on the unresolved facet/topology identification. | Keep Major for the headline as asserted; no claim that future superconductivity must already have been observed. | — |
| D-05 | Multiple devices, field directions and transport/spectroscopy support a coherent WTI picture. | Yes: I-1 accepts the coherent picture but explains that the current pattern does not uniquely read out bulk topology. | Keep Major. | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 treated a model-dependent reconstruction as though the paper had claimed direct imaging. | Rate the displayed reconstructed peaks as Supported; interpretation remains qualified separately. | group_C.md, 06_synthesis.md, claims.json | C-03 | yes: Partially Supported to Supported; Major to none; Medium to High. Results pp. 6–7 and Fig. 4d,e explicitly label and show the reconstruction. |
| 2 | Prior C-003 access description was not available via its old URL in this session. | Opened published full text in PMC and recorded the actual version and URL. | ref_24.md, citations.json, 06_synthesis.md | A-07 | no |
| 3 | C-004 quotation transcribed the abbreviation incorrectly. | Corrected to the source's CFR. | ref_44.md, citations.json | none | no |
| 4 | Phase 7 and citation statuses were pending. | Completed source audit, run metadata and generated machine-readable records. | run.json, 06_synthesis.md, citations.json, claims.json | all | no |

Final sweep: no source is marked as an error. The prior title difference between published C-001 and its arXiv version is a legitimate version difference, not a misattribution. No error source remains in use.

## 7. Outcome

Citation verification: all. All six outside sources cited by the review were opened and support the qualified statements attached to them; no review source remains unverified. This does not mean every reference in the paper or every correction notice has been checked. Supplementary Notes 2–7, figures S1 and S7, Table S1, raw data, numerical fit inputs and code, sample-matched topology, and direct CPR remain unavailable. The review remains an AI-assisted draft for expert checking.
