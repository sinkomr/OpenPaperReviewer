# Phase 3: Group F, Framing, comparison and significance

### F-01: SMBO protocol demonstrated

**Claim (verbatim).** "Here, we demonstrate an active learning protocol based on Sequential Model-Based Optimization (SMBO) designed specifically for the closed-loop MBE of such compounds." (Abstract)

**Internal evidence.** Four growths are reported as guided by the algorithm. Growth and characterisation are manual (Sec. IV lists automation as future work). Nothing specific to such compounds appears beyond the score definition.

**Literature.** RF as surrogate with EI-type acquisition is established [C-011].

**Alternatives.** The four conditions could have been chosen by a person from the same cluster.

**Standard practice.** Baseline (P-12). Checklist: P-6, P-12.

**Strongest reading.** An RF/EI suggestion step was used for four manually executed growths.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III D; paper: Fig. 4(a); C-011
- **Would settle it:** Show the proposals, the decisions made by people, and gain over a baseline.
- **Summary:** A four-iteration suggest-grow-retrain loop is reported; neither closed-loop autonomy nor benefit is shown.

### F-02: Continuous BO struggles

**Claim (verbatim).** "Existing approaches for ML-assisted thin film growth predominantly rely on continuous Bayesian optimization (BO) models that assume smooth parameter landscapes. Consequently, they struggle to capture the abrupt crystallographic phase boundaries" (Abstract)

**Internal evidence.** Asserted.

**Literature.** GP-based BO with treatment of failed growths was demonstrated for SrRuO3 MBE [C-003]; GP with anisotropic kernels is competitive with RF [C-011].

**Alternatives.** Not applicable.

**Standard practice.** Fair account of prior methods. Checklist: P-10.

**Strongest reading.** A standard GP assumes some smoothness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-011
- **Would settle it:** Cite and compare with BO methods that treat failed growths.
- **Summary:** GP-based BO is common, but methods handling failed growth exist and anisotropic GPs perform well.

### F-03: Prior work is single-element

**Claim (verbatim).** "Existing proof-of-principle demonstrations based on BO have been restricted to structurally simple, single-element thin films (e.g., Ag or TiN)[18, 24] with typically low-dimensional optimization landscapes." (Sec. I, p. 1)

**Internal evidence.** The sentence before the claim (Sec. I) is about end-to-end pipelines that "completely remove human intuition from the loop", and Sec. IV restates the claim for closed-loop work, as "singleelement or pseudo-elemental" films that are "predominantly" simple. Read that way, the BO-MBE of SrRuO3 and SrTiO3 that the paper cites [17, 19, 20] is not a counter-example.

**Literature.** [18] is BO closed-loop MO-MBE of TiN [C-002]; [17] and [19] optimise three SrRuO3 parameters by BO-MBE [C-001, C-003]; [20] does SrTiO3 [C-004]; [24] is an autonomous system that deposits Ag from an effusion cell onto glass in ultra-high vacuum, with GP regression, and calls this physical vapour deposition [C-005]; it is not epitaxial growth.

**Alternatives.** "Based on BO" alone would include the perovskite work; the context favours the closed-loop reading.

**Standard practice.** Accurate prior art. Checklist: P-6.

**Strongest reading.** The fully closed-loop demonstrations the paper cites are on simple films, Ag and TiN; TiN is a binary compound, so "single-element" is wrong for it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-003; C-004; C-002; C-005
- **Would settle it:** Say closed-loop demonstrations and drop "single-element" for TiN.
- **Summary:** Closed-loop examples cited are simple films, but TiN is a binary compound, not single-element.

### F-04: Run counts of prior BO

**Claim (verbatim).** "when standard GPR-based Bayesian optimization has been applied outside an active learning framework to more complex functional materials, such as perovskite oxides (e.g., SrRuO3 and SrTiO3 ), convergence typically demanded 24 to 44 experimental iterations [17, 19, 20]." (Sec. IV, p. 8)

**Internal evidence.** Asserted by citation.

**Literature.** Sources report 24 [C-001], 35 [C-003] and 44 [C-004] MBE runs. Each picks the next growth from a model updated with new data, which is active learning in the usual sense. The paper may mean a loop with no human in it (Sec. I), but its own growth and characterisation are also manual (Sec. IV), so that does not separate its work from these.

**Alternatives.** Different targets (RRR, optical absorption), parameter counts, starting data and success criteria.

**Standard practice.** Like-for-like comparison (P-12). Checklist: P-12.

**Strongest reading.** Those studies used 24–44 runs to reach their own targets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-003; C-004
- **Would settle it:** Compare on the same task with the same stopping criterion.
- **Summary:** The counts 24, 35 and 44 are right, but those studies also update a model after each growth, and their targets differ.

### F-05: New benchmark

**Claim (verbatim).** "The performance of this RF-driven active learning framework sets a new benchmark for data-efficient optimization of complex materials within closed-loop synthesis." (Sec. IV, p. 8)

**Internal evidence.** 17 of the 21 growths were chosen by people; the four loop growths did not improve the best result; the model does not beat the mean.

**Literature.** The cited runs [C-001, C-003] reached stated film-quality targets from a start with few points; no equivalent target is defined here.

**Alternatives.** The result reflects the human-guided set.

**Standard practice.** Controlled benchmark (P-12). Checklist: P-4, P-6, P-12.

**Strongest reading.** A 21-growth campaign is reported.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01, C-05, F-04
- **Basis:** paper: Fig. 4(a); C-001; C-003; C-011
- **Would settle it:** Head-to-head comparison against random, human and GP-BO on the same material over repeated campaigns.
- **Summary:** No gain over any baseline is shown; 21 runs, 17 human-chosen, is not comparable with the cited counts.

### F-06: Paves the way

**Claim (verbatim).** "This data-efficient framework paves the way for the autonomous discovery and thin-film synthesis of functional quantum materials." (Abstract)

**Internal evidence.** Outlook.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A testable statement. Checklist: P-6.

**Strongest reading.** The authors propose automation as a next step.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Sec. IV
- **Would settle it:** State a testable target, such as fewer runs than a baseline to reach a given film quality.
- **Summary:** Outlook statement without a testable criterion.

### F-07: Open data and code

**Claim (verbatim).** "all data and custom Python algorithms developed for this workflow have been open-sourced." (Data and code availability, p. 8–9)

**Internal evidence.** A repository link is given. The request to add it to the session was refused, so its contents were not seen.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Data and code availability (P-1). Checklist: P-1.

**Strongest reading.** A link is provided.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Data and code availability
- **Would settle it:** Open the repository and check that the 21-growth table and scripts are there.
- **Summary:** The repository was not opened in this run.

### F-08: Small initial set

**Check.** Sec. II A states 17 historical and four further growths; 21 points appear in Figs. 3(b) and 4(a).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II A
- **Summary:** The methods state 17 historical growths followed by four.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-04
- Registry changes made in this phase: none
