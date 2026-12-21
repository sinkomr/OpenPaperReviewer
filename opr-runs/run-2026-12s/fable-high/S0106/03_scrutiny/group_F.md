# Group F: Scope, novelty and significance

Passages re-read for this group: Abstract, Introduction (pp. 1–2), Sec. 2.1, 2.3–2.5, 2.7, Conclusions (pp. 11–12), Table 2 and Figs. 5–9.

### F-01: A hybrid framework that extracts weight fractions and scale factors without iterative refinement

**Claim (verbatim).** "We introduce a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement." (Abstract)

**Internal evidence.** Sec. 2 and Figs. 1–3 describe the framework end to end: binning to 64 points, amplitude encoding into six qubits, a 36-parameter circuit, 18 expectation-value features, and two classical towers that output weight fractions and scale factors. Inference on a pattern is a single forward pass with no refinement loop. The framework was run and produced the outputs shown in Figs. 5–9. Rietveld refinement is still used once per dataset, on the mean pattern, to centre the synthetic libraries (Sec. 3.1); the claim concerns per-pattern analysis and is not affected.

**Literature.** The design follows the paper's earlier classical network [C-004], which does the same job with a convolutional network; the new element is the circuit in place of the convolutional feature stage.

**Alternatives.** Not applicable: this is a statement of what was built. How well it extracts the parameters is judged in F-04, and what the quantum stage contributes in F-06.

**Standard practice.** The description leaves gaps that would hinder re-implementation from the text alone (the state-preparation circuit, the measurement schedule, optimiser settings; `05_methods.md`, Topics 2 and 7). A code repository is named; it could not be opened in this run (P-2).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.1–2.5; Figs. 1–3
- **Summary:** The pipeline is described end to end and was run; inference needs no per-pattern refinement.

### F-02: Noise-aware pre-training plus fine-tuning ensures stability against decoherence

**Claim (verbatim).** "The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence." (Abstract)

**Internal evidence.** The first half is a description and is consistent throughout (Sec. 2.3, 2.5, Fig. 2). The second half, that this combination ensures stability, has one kind of evidence behind it: with both ingredients in place, heads fitted to hardware features reach the test-set accuracy of Fig. 5 (B-03) and give the maps of Figs. 7–9. Nothing shows what happens without either ingredient, so the result cannot be attributed to them (P-6):

- no result for heads trained on simulator features and applied to hardware features before recalibration, which would show how large the hardware distortion is;
- no result for a circuit pre-trained without noise injection and then recalibrated in the same way;
- no result on exactly computed features, which would show how much accuracy the hardware costs.

"Stability" is also not measured in the sense of repeatability: there is one hardware run per dataset, no repeat on another day or after a device recalibration, and no error rates or coherence times for the processors (P-5, P-19). Where two processors were used (SOFC), the paper does not describe how the calibration carried over (C-04, A-07).

One further point bears on what the noise model covered. Fig. 1 and Sec. 2.3 describe noise injected after the gates of the 36-parameter circuit, which has 12 CX gates. Preparing an arbitrary 64-amplitude state on six qubits takes many more two-qubit gates than that: up to 2⁷ − 12 = 116 CNOTs by the construction in [C-010], before routing on a linear qubit path. At the paper's own simulated two-qubit error rate of 5 × 10⁻³, the chance of no two-qubit error is 0.995¹² = 0.94 for the variational layers and 0.995¹²⁸ = 0.53 with state preparation by that construction included (0.995⁴¹ = 0.81 at the theoretical lower bound, which the same source puts a factor of four below its construction). The paper does not say how the state is prepared on hardware or whether the simulated noise included it (P-23), so whether the pre-training noise resembles the hardware noise is unknown.

**Literature.** The two references given for the strategy do not report it (A-04; C-002, C-003).

**Alternatives.** Retraining the heads on 16,000 hardware-feature examples may by itself absorb any fixed distortion of the features, whatever noise was or was not injected during pre-training. This is the ordinary explanation and nothing excludes it (P-8).

**Standard practice.** An ablation for each ingredient, and a repeat run.

**Strongest reading.** A pipeline that includes noise-injected pre-training and head recalibration on hardware features produces usable predictions from a noisy processor in one run per dataset. That the two ingredients are what ensure this, and that the result is stable over time or across devices, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, 2.5, 2.7; Fig. 1; Fig. 5; C-010
- **Would settle it:** Test metrics for the four combinations (with and without noise injection; with and without head recalibration), plus exact-feature results and one repeat hardware run.
- **Summary:** The pipeline works with both ingredients present, but no ablation, noiseless reference or repeat run shows that they are what ensure stability.

### F-03: Practical utility demonstrated by deployment on an IBM quantum computer

**Claim (verbatim).** "We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets" (Abstract)

**Internal evidence.** The deployment is documented as far as a paper can: named processors, the replication and shot scheme, pattern counts and processor times that are mutually consistent between the two datasets (C-01), and maps from the hardware features (Figs. 7–9). 26,222 experimental patterns were processed (D-01). That is a demonstration of feasibility at scale, and it stands.

"Practical utility" is a stronger thing. The paper's own account limits it: the approach is not claimed to be faster or more accurate than classical methods (F-09), end-to-end time is about 0.66 s per pattern before queueing against 0.5 ms for the classical network the work is modelled on (C-03, C-004), and the scale-factor outputs are biased for three of four phases (E-05). No task is shown that the quantum stage makes possible, cheaper or better. The paper states the first of these limits itself (Introduction, p. 2; Conclusions, p. 11), and a limitation a paper states would normally call for no more than a caveat. Here the paper goes on to assert utility all the same: in the abstract, in Sec. 3.3 ("demonstrates the practical utility of parametrised quantum circuits for processing noisy chemical imaging data") and in the Conclusions ("provides evidence towards the utility of physical quantum processors").

The quantum stage is also replaceable in principle by a short classical calculation. With amplitude encoding of a real unit vector x and a fixed trained circuit U, each feature is f_j = ⟨ψ(x)|U†P_jU|ψ(x)⟩ = xᵀA_j x, where A_j is the real symmetric part of the fixed 64 × 64 matrix U†P_jU. The 18 features are thus 18 fixed quadratic forms of the 64-bin pattern, each costing about 64² ≈ 4 × 10³ multiplications; this is what the simulator computes during pre-training. The processor returns the same quantities with shot noise (0.02–0.04 per feature, A-03) and gate noise added.

**Literature.** Whether a classical model can replace a given quantum one is, in the words of the paper's own reference [C-011], "crucial in assessing the true potential of quantum algorithms". The paper's Conclusions cite this literature as a caution but make no such comparison for this model (P-22).

**Alternatives.** Not applicable.

**Standard practice.** A utility claim is normally tied to a comparison with the alternative a user would otherwise choose.

**Strongest reading.** The pipeline can be run end to end on current hardware for tens of thousands of experimental patterns and returns weight-fraction maps close to Rietveld for the majority phases. This is the "proof-of-concept" and "baseline" that the Introduction and Conclusions also call it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; Sec. 2.4; Introduction p. 2; Figs. 7–9; C-004; C-011
- **Would settle it:** The same heads trained on the exactly computed features, and on a classical 18-feature reduction, compared with the hardware result.
- **Summary:** Feasibility on hardware for 26,222 experimental patterns is shown; utility is not, since the processor returns a noisy version of 18 classically computable quadratic features, more slowly.

### F-04: Quantitative maps in strong agreement with Rietveld refinement

**Claim (verbatim).** "The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement" (Abstract)

**Internal evidence.** The paper supports this with Figs. 7–9 and verbal bounds for the weight fractions ("typically below 5–10%", "well below 5%"; D-03, E-02); it gives no statistic for the agreement on experimental data, and no figure of any kind for the scale factors (P-3, P-24). Read from the figures (method and tables in `00_extraction.md`; medians of |HQNN − Rietveld|/Rietveld over pixels where the phase is present):

| Output | Phases in close agreement | Phases not in close agreement |
|---|---|---|
| SOFC weight fractions (Fig. 7) | YSZ 0.06, NiO 0.04 | LSM 0.105 |
| Battery weight fractions (Fig. 8) | LCO 0.03, graphite 0.04 (with a tail: about a quarter of bulk pixels above 0.10) | Cu 0.165, Al 0.28 |
| Battery scale factors (Fig. 9) | Cu 0.07 | LCO 0.15, graphite 0.20, Al 0.67; totals low by 15%, 27% and 47% |

Morphology agrees in every panel (D-02, E-01), and phase totals of the weight-fraction maps agree within 2% except for Al. So the weight-fraction maps of the majority phases are in good agreement with Rietveld, the minor and thin phases less so, and the scale-factor maps, which the abstract names as one of the two quantities extracted, are not in strong agreement for three phases of four. The text describing Fig. 9 says otherwise and is contradicted by the figure (E-06).

**Literature.** For scale, the classical network this work is modelled on reported "less than 2% difference in Rwp" from Rietveld on experimental XRD-CT data [C-004]; the present paper reports no comparable figure of merit.

**Alternatives.** Part of the weight-fraction agreement is easy to obtain. Many pixels hold essentially one phase; there both the softmax output and the refinement return close to 100 wt.%, and agreement tests classification of the pixel more than regression (E-02).

**Standard practice.** The reference deserves the same scrutiny as the method (P-25). For the battery the mean-pattern fit has Rwp = 28.1% (B-02), the window holds one reflection each for Al and Cu, and nothing is said of preferred orientation in rolled foils or of the per-pixel refinements. Agreement with this reference is what the claim asserts, and it is judged as such; it should not be read as accuracy of the phase fractions. There is no second, independent check of the experimental maps (P-12).

**Strongest reading.** HQNN weight-fraction maps agree with Rietveld maps to a typical 3–6% of the value for the majority phases of both samples and to 10–30% for the thin or minor phases; scale-factor maps agree in shape but are biased low by 15–47% for three of four phases.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 7–9 (digitised); Fig. 4; Sec. 3.1
- **Would settle it:** Per-phase scatter plots and error histograms of HQNN against Rietveld over all masked pixels, for weight fractions and scale factors, with the Rietveld uncertainties.
- **Summary:** Weight-fraction maps of the majority phases agree with Rietveld to a typical 3–6%; Al and Cu do not, and scale factors are biased low by 15–47% for three of four phases.

### F-05: First application of quantum hardware to large-scale experimental characterisation data

**Claim (verbatim).** "To the best of our knowledge, it represents the first direct application of physical quantum computing hardware to large-scale, real-world experimental materials characterisation data." (Introduction, p. 2)

**Internal evidence.** The scale is documented: 26,222 experimental patterns (D-01, C-01).

**Literature.** Two web searches in this run found no earlier hardware study at this scale. They found one earlier, smaller one that the paper does not cite: a quantum-kernel study that used experimental X-ray diffraction patterns from an Fe–Ga–Pd composition spread on a trapped-ion processor, with 20 experimental patterns in the hardware part [C-006]. The paper's next sentence, contrasting its work with "isolated toy datasets of a few dozen spectra", is consistent with such precedents existing. The qualifier "large-scale" therefore carries the claim.

**Alternatives.** A search of this size cannot establish a negative; an earlier large-scale study may exist that it missed.

**Standard practice.** Priority claims are normally accompanied by the nearest prior work; citing C-006 would let a reader see what "first" is measured against.

**Strongest reading.** As written, with "large-scale" doing the work: not the first use of quantum hardware on experimental diffraction data, but the first found at tens of thousands of patterns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Table 2; C-006
- **Summary:** No earlier hardware study at this scale was found; an uncited smaller one (20 experimental XRD patterns on a trapped-ion device) exists.

### F-06: The circuit effectively encodes non-linear structural relationships

**Claim (verbatim).** "The parametrised quantum circuit effectively encodes non-linear structural relationships, allowing a lightweight downstream multi-layer perceptron to recover critical phase weight fractions and scale factors across extensive imaging datasets." (Conclusions, p. 11)

**Internal evidence.** What is shown is the output of the whole pipeline (Figs. 5–9). No experiment isolates the circuit's contribution (P-6, P-22): there is no comparison with an untrained or random circuit, with the circuit removed, or with a classical reduction to 18 numbers. The related statements in the results are of the same kind: that the Fig. 5 results "confirm" the features preserve subtle signatures (B-04), that the LSM ring "demonstrat[es]" preservation of "subtle, localised diffraction signals" (D-04; the ring is up to 100 wt.% LSM), and that Fig. 8 "confirm[s]" the feature space "captures multi-phase structural interference" (E-04).

What the circuit computes can be written down (F-03): each feature is a fixed quadratic form xᵀA_j x of the normalised pattern. That is non-linear, but it is one fixed degree-two map from 64 numbers to 18, chosen by training 36 angles. The regression itself, including everything that distinguishes phases and enforces Σw = 1, is done by the classical towers. Those are not especially light: by the layer sizes in Sec. 2.1 each tower has two shared 64-unit layers and, per phase, a 64 → 64 → 64 → 32 → 1 branch, which comes to several tens of thousands of weights against 36 circuit parameters.

For scale factors the features cannot be sufficient on their own account, because the input is normalised before encoding; absolute intensity reaches the heads only through the classical pattern maximum (E-07).

**Literature.** A benchmark study [C-009] reported that "removing entanglement from a quantum model often results in as good or better performance" on small tasks, which is the control missing here. The paper's own cited caution [C-011] points the same way.

**Alternatives.** Any 18 well-spread projections of a 64-bin pattern from a three- or four-phase mixture may carry the same information; the heads, trained on 16,000 examples, would then do equally well. Nothing in the paper excludes this, and it is the ordinary explanation (P-8).

**Standard practice.** An ablation of the circuit and a classical baseline of matched feature dimension.

**Strongest reading.** Eighteen expectation values of the trained circuit, as measured on hardware, are a sufficient input for classical networks to recover weight fractions to the accuracy of F-04, and, with the pattern maximum added, scale factors for some phases. That the circuit encodes structural relationships better than, or differently from, a generic 18-dimensional reduction is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1; Eq. (4); Figs. 5–9; C-009
- **Would settle it:** The same heads trained on features from a random circuit, on 18 principal components and on the raw 64 bins, with test metrics beside those of Fig. 5.
- **Summary:** The features suffice for the classical heads, but no ablation or classical baseline shows what the trained circuit, a fixed quadratic map, contributes.

### F-07: Hundreds of thousands to millions of patterns per beamtime

**Check.** Reference [1] was opened in full [C-005]. It reports Rietveld analysis of reconstructed XRD-CT data of ">2 × 10⁶ diffraction patterns" from one experiment, which supports the upper end of the stated range directly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** Ref [1], read in full, reports more than two million diffraction patterns analysed from one experiment.

### F-08: The data flow will require paradigms beyond von Neumann architectures

**Claim (verbatim).** "managing this flow of physicochemical information will eventually require novel data processing paradigms that transcend the scaling limits of standard von Neumann architectures" (Introduction, p. 1)

**Internal evidence.** None is offered. The neighbouring sentences say that GPU-based learning needs "a lot of computing resources" and operates "within the constraints of classical bits", without a figure.

**Literature.** The paper's own classical reference [C-004] reports about 20,000 patterns analysed in about 10 s, a rate at which the 10⁶ patterns of a beamtime (F-07) take under ten minutes. The same reference [C-005] that supplies the data volume says the analysis of more than 2 × 10⁶ patterns "is now possible on reasonable timescales". Both point away from a hard classical limit for this task.

**Alternatives.** Not applicable.

**Standard practice.** A statement of necessity needs a scaling argument or a measured bottleneck.

**Strongest reading.** Large diffraction datasets motivate faster analysis; that they will require non-classical computing is an opinion. The paper's results do not depend on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Introduction p. 1; C-004; C-005
- **Would settle it:** A quantified classical bottleneck for this analysis at the stated data rates.
- **Summary:** No evidence is given, and the paper's own references report classical analysis of such volumes in seconds to reasonable timescales.

### F-09: No claim of superiority in speed or accuracy

**Check.** The statement matches the paper's evidence. Table 2 and Sec. 2.4 give about 0.1 s of processor time and 0.56 s of compilation per pattern, slower than the cited classical network [C-004] at about 0.5 ms per pattern (C-03), and no accuracy comparison with a classical model is attempted. The Conclusions repeat the disclaimer. A few sentences in the results read more strongly than this scope allows (C-03, F-03); the scope statement itself is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Introduction p. 2; Table 2; C-004
- **Summary:** The paper's timings and the absence of any accuracy comparison are consistent with its statement that it claims no advantage.

### F-10: Cited cautions about quantum advantage for variational models

**Check.** The abstracts of the cited works were read. [25] [C-012] reviews barren plateaus, where the "parameter optimization landscape becomes exponentially flat and featureless as the problem size increases". [26] [C-013] shows that quantum kernel values "can be exponentially concentrated (in the number of qubits)". [29] [C-011] and [30] [C-014] treat dequantisation of variational models. These support the cautions as the paper states them. [27], [28] and [31] in the same passage were not opened beyond their records, except the abstract of [31] [C-015], which matches the paper's description of quantum oracle sketching.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-011; C-012; C-013; C-014
- **Summary:** The abstracts of refs [25], [26], [29] and [30] state the limitations the paper attributes to them.

## Group F summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
