# Group D: In-situ reactions

### D-01: Performance on in-situ data

**Claim (verbatim).** "performs well when applied to time-resolved in-situ XRD data from solid-state reactions" (Abstract)

**Internal evidence.** Figs. 5b, S6, S7 give plausible sequences: oxides or carbonate, then intermediates, then product. No independent assignment (manual refinement, ex-situ check or replicate) is given, and no fit residuals. The series contain visible failures: at 550 deg C Fe2O3 is 0 wt% (acknowledged); at 575 deg C Bi2O3 is 0 and Fe2O3 about 45 wt%; at 275 deg C in Fig. S6 rutile is 0 and CaCO3 100 wt% between normal neighbours.

**Literature.** Bi25FeO39 as intermediate agrees with [C-004].

**Alternatives.** Phase calls could be chosen by chemistry restriction and refinement alone; no DARA-only comparison is made for in-situ data. gamma-Bi2O3 is isostructural with Bi25FeO39 [C-004].

**Standard practice.** P-9, P-10: no ground truth, no refinement statistics, no mass-balance check.

**Strongest reading.** The pipeline produces broadly plausible qualitative reaction sequences for three reactions, with isolated gross refinement failures.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; Fig. S6; Fig. S7; C-004
- **Would settle it:** Compare with expert Rietveld analysis of the same patterns, report R factors per temperature, and check element balance.
- **Summary:** Plausible qualitative sequences, not validated, with unflagged failures.

### D-02: Quantitative weight fractions

**Claim (verbatim).** "evaluates combinations of these phases against the full diffraction pattern to determine the final phase assignments and quantitative weight fractions" (Workflow, p. 4)

**Internal evidence.** No comparison of refined with weighed fractions is reported, although weighed 1-20 wt% mixtures were made. Fe balance in Fig. 5b (computed): w(Fe2O3 equivalent) = w_Fe2O3 + 0.407 w_Bi2Fe4O9 + 0.255 w_BiFeO3 + 0.0135 w_Bi25FeO39; stoichiometric feed 159.69/625.65 = 25.5 %. Values: 50 C about 24; 550 C 0.6; 575 C 45 + 0.0135 x 55 = 46; 600 C 30; 625 C 26; 800 C 11.0 + 13.8 + 0.3 = 25.0. Fig. S6 has a 100 wt% CaCO3 point at 275 C.

**Literature.** DARA searches and reports phase combinations [C-003]; it does not guarantee correct fractions. Refinement guidelines cover judging fit quality [C-009].

**Alternatives.** Amorphous or volatile material could shift crystalline fractions, but not by a factor of two between adjacent 25 C steps and back.

**Standard practice.** P-10: not met.

**Strongest reading.** The pipeline outputs weight fractions that are often reasonable but are unvalidated and at some temperatures wrong by tens of per cent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; Fig. S6; Methods 8.3
- **Would settle it:** Tabulate refined versus weighed fractions for the prepared mixtures, and flag in-situ points that violate element balance.
- **Summary:** Fractions unvalidated; element balance fails at some temperatures.

### D-03: Precursor persistence and onset

**Check.** The Bi25FeO39 band starts near 500 C in Fig. 5b, but Bi2O3 is still about 56 wt% at 550 C and Fe2O3 is present to about 700 C, so neither stops at 475 C. The sentence is right only as the onset of the intermediate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** Reword as onset temperature.
- **Summary:** Intermediate onset is right; precursors persist well beyond 475 C.

### D-04: Agreement with literature BiFeO3 pathway

**Check.** [C-004] reports the Bi25FeO39 intermediate; Bi2Fe4O9 coexistence is known [C-005, sol-gel]. [C-004] also warns that Bi25FeO39 and gamma-Bi2O3 cannot easily be separated by XRD; the paper does not address this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; C-004; C-005
- **Would settle it:** Quench experiments or lattice-parameter analysis separating the two sillenite phases.
- **Summary:** Sequence matches the cited route; isostructural gamma-Bi2O3 not excluded.

### D-05: BiFeO3 fraction at 800 C

**Check.** Fig. 5b gives BiFeO3 about 54 wt% at 800 C (boundary at 46.3 wt%, +-1), against 47.8 in the text; 11.8 at 625 C matches. With 47.8 the plotted phases would not sum to 100 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** The refined values as a table.
- **Summary:** Figure shows about 54 %, not 47.8 %.

### D-06: 550 C dropout as overlap artifact

**Check.** The dropout is certainly an artifact (element balance, D-02). Overlap as its cause is not tested. A second violation at 575 C, with Bi2O3 at zero, is not mentioned.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; p. 12
- **Would settle it:** Refit 550 and 575 C with Fe2O3 and Bi2O3 fixed in the model and compare residuals.
- **Summary:** Artifact yes; cause untested and a second bad point unmentioned.

### D-07: Pathways in the two Ca reactions

**Check.** Figs. S6, S7 show carbonate decomposition and product growth consistent with the heatmaps. No independent reference analysis; rutile vanishes at 275 C in S6; small CaTiO3 and Ca4Ti3O10 fractions could be refinement additions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S6, S7
- **Would settle it:** Expert refinement of the same scans with residuals.
- **Summary:** General trend plausible; correctness not independently checked.

### D-08: Intermediates consistent with literature

**Check.** The only citation concerns thermodynamics of calcium titanates by its title and could not be read [C-006].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 12; C-006
- **Would settle it:** A cited diffraction study of the CaCu3Ti4O12 reaction path.
- **Summary:** The cited support could not be read.

## Group D summary

- Verdicts: 0 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
