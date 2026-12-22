# Group F: Headline conclusions, citations, availability

### F-01: Deployment on both datasets

**Claim (verbatim).** "deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets from a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery" (Abstract)

**Internal evidence.** Backends, job layout, QPU times and output maps are given. The patterns actually inside the masks are 7,879 (SOFC) and 18,343 (battery), so 'ca. 10,000' is loose.

**Literature.** The released code contains IBM Runtime submission steps [C-004].

**Alternatives.** Job identifiers or raw counts, which would confirm hardware provenance, are not in the paper.

**Standard practice.** Backend, calibration date and job records.

**Strongest reading.** As written, apart from the rounded SOFC count.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Secs. 2.4, 2.7, Table 2; C-004
- **Summary:** The hardware runs and resulting maps are documented.

### F-02: Practical utility

**Claim (verbatim).** "We demonstrate the practical utility of this approach" (Abstract)

**Internal evidence.** Maps were produced. No classical model or Rietveld timing is run beside them, and several maps disagree with Rietveld (D-02 to D-05).

**Literature.** A 6-qubit state vector is trivial to simulate classically (timed in this review, E-03); a classical CNN already does a closely related task [C-005].

**Alternatives.** The classical heads and pattern maximum may carry the performance.

**Standard practice.** A baseline (P-15).

**Strongest reading.** The hybrid pipeline can be executed on tomography datasets and yields usable weight-fraction maps for most phases. It is not shown to be more useful than a classical route.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 1, Figs. 7-9
- **Would settle it:** Head-to-head with a classical network and exact simulation.
- **Summary:** Feasibility is shown; utility relative to anything else is not.

### F-03: Strong agreement with Rietveld

**Claim (verbatim).** "The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement" (Abstract)

**Internal evidence.** SOFC YSZ and NiO and battery LCO and graphite weight fractions have median errors of 3-6 %. LSM is 11 %, Cu 16 %, Al 28 %; scale factors for Al differ by about 67 %. No overall statistic is given.

**Literature.** No outside source needed.

**Alternatives.** Visual similarity is dominated by sample geometry, which the input intensity alone carries.

**Standard practice.** Per-phase quantitative agreement statistics.

**Strongest reading.** Strong agreement for the major weight fractions (YSZ, NiO, LCO, graphite, typical error a few percent); weaker for LSM and Cu; poor for Al and for Al scale factors.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 7-9
- **Would settle it:** A table of per-phase bias, RMSE and median relative error against Rietveld.
- **Summary:** Holds for major weight fractions, not for Al or several scale-factor maps.

### F-04: Evidence towards QPU utility

**Claim (verbatim).** "this study provides evidence towards the utility of physical quantum processors for processing large chemical imaging datasets" (Sec. 4)

**Internal evidence.** The evidence is that a 6-qubit circuit was run for 38,343 (battery) and additional SOFC patterns and a downstream MLP then produced maps. Nothing shows the processor contributes what a classical computer could not: exact noiseless simulation of this circuit for 38,343 inputs took 7-8 s here, and amplitude encoding needs a state-preparation circuit of order 2^n two-qubit gates [C-010]; the paper names data loading only as a general limit of QML (Sec. 4).

**Literature.** Cerezo et al. argue that many parametrised models that avoid barren plateaus can also be simulated classically, given some data collected from quantum devices [C-012]; benchmarks favour classical models [C-009]. The paper's own Sec. 4 cites limits of this kind.

**Defence.** The wording is hedged ('evidence towards'), Sec. 1 says the study does not claim superiority in speed or accuracy, and Sec. 4, just before this sentence, frames the result as feasibility. A narrower form, feasibility at dataset scale, is therefore established and is stated by the paper itself. By the rubric's headline rule this is Partially Supported and Major; the utility wording still needs to change.

**Alternatives.** The maps would follow from the classical heads acting on any informative 18 features.

**Standard practice.** A classical baseline and a resource comparison.

**Strongest reading.** Current hardware can execute this small circuit at the scale of one imaging dataset, with outputs a trained network can use. That is feasibility, not utility for data processing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 1, 2.1, 2.4, 4; C-012
- **Would settle it:** Show a task, cost or accuracy where hardware features beat their classical simulation or a classical network of equal inputs.
- **Summary:** Feasibility at dataset scale is shown; no benefit from the quantum processor is tested.

### F-05: Noise strategy attributed to refs 10, 11

**Check.** The abstracts read describe Hamiltonian-model learning on an NV centre [C-002] and readout-error correction by detector tomography [C-003]. Neither describes noisy-simulator pre-training with fine-tuning of a QNN.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Would settle it:** Cite work that tests this strategy, or present it as this paper's own untested design.
- **Summary:** Cited works address other problems.

### F-06: Hybrid QNN feature extractors, ref 9

**Check.** [9] as printed has a wrong journal, volume, pages and a DOI that does not resolve. The work found by title studies effective dimension and trainability of quantum against classical neural networks [C-001]; its abstract does not describe hybrid feature extraction with MLPs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Correct the record and cite a hybrid-pipeline study.
- **Summary:** Reference record is wrong and its abstract does not show the statement.

### F-07: Code availability

**Check.** The repository exists with training, submission and retraining scripts and configs [C-004]. No plotting, per-phase test-metric, relative-error or map-comparison code was found among the files read, and the config names backend ibm_pittsburgh and 2048 shots, unlike the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** Code is public; it does not cover the figures and its settings differ.

### F-08: First large-scale application

**Claim (verbatim).** "To the best of our knowledge, it represents the first direct application of physical quantum computing hardware to large-scale, real-world experimental materials characterisation data." (Sec. 1)

**Internal evidence.** Qualified by 'to the best of our knowledge' and 'large-scale'.

**Literature.** Earlier work ran a quantum kernel for experimental XRD patterns on IonQ hardware [C-006], on 20 experimental patterns, not tens of thousands. One web search found no larger precedent.

**Alternatives.** An unfound precedent.

**Standard practice.** Citation of the closest precedent.

**Strongest reading.** No earlier application at this scale was found; smaller hardware analyses of experimental XRD exist and are not cited.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-006; paper: Sec. 1
- **Summary:** No larger precedent found in a limited search; a smaller one should be cited.

### F-09: Circuit encodes structure, MLP recovers quantities

**Claim (verbatim).** "The parametrised quantum circuit effectively encodes non-linear structural relationships, allowing a lightweight downstream multi-layer perceptron to recover critical phase weight fractions and scale factors across extensive imaging datasets." (Sec. 4)

**Internal evidence.** The MLP does recover major-phase weight fractions and some scale factors. No experiment isolates what the circuit encodes; the observables are fixed quadratic forms of the normalised input, and the scale-factor head also receives the pattern maximum.

**Literature.** Small quantum models often do no better than classical ones in benchmarks [C-009].

**Alternatives.** Any 18 informative features of the 64 bins may serve as well.

**Standard practice.** Ablation of the circuit (P-15).

**Strongest reading.** Features measured after this circuit retain enough information for an MLP to recover major-phase weight fractions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. 2.1, 3; C-009
- **Would settle it:** Replace the circuit with a classical 18-feature map and compare.
- **Summary:** Recovery is shown in part; the claimed role of the circuit is not isolated.

## Group F summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-03
- Registry changes made in this phase: none
