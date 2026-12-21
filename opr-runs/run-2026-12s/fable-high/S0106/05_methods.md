# Phase 5: Methods deep-dive

## Topic 1: XRD-CT data and reduction to 64 bins

**What the paper does.** Two XRD-CT slices are acquired with stated energy, beam size, step, number of projections, detector and calibrant (Sec. 2.6), reconstructed (parallax-Net for the SOFC, filtered back projection for the battery) and reduced to 64 bins over a narrow window: linear interpolation of 294 points for the SOFC, max-pooling of 680 points for the battery (Sec. 2.7). Each 64-bin vector is divided by its Euclidean norm before encoding (Eq. 4). Inference is restricted to a mask of 7,879 or 18,343 pixels (Table 2).

**What standard practice requires.** Each step from measured data to the analysed vector described well enough to repeat, and the effect of processing choices on the result examined (checklist P-9, P-11).

**Assessment.** Sound in its description of acquisition and binning, with gaps. The acquisition parameters are complete and the reason for max-pooling (narrow peaks would be attenuated by interpolation) is given. A check from the paper's own numbers supports the stated geometry: at 90 keV (λ = 12.398/90 = 0.1378 Å) NiO with a = 4.18 Å (Table 1) has d₁₁₁ = 2.41 Å and d₂₀₀ = 2.09 Å, giving 2θ = 3.27° and 3.78°, where Fig. 4 puts the two NiO markers. Gaps: how the masks were drawn is not stated; the two datasets use different reduction methods with no test of either choice; and no result is shown for another bin count or window. For the battery, the window 1.79–4.70° at 73.3 keV (λ = 0.1691 Å) spans d = 5.4 to 2.06 Å, which contains one reflection of Al (111, d ≈ 2.34 Å) and one of Cu (111, d ≈ 2.09 Å), as the single Al and Cu markers in Fig. 4 confirm; the Al reflection lies one to two bins (0.045° each) from LCO reflections on either side.

**Claims affected.** E-03, E-05 (the Al results); D-01 (mask counts); none changes verdict.

**What would close it.** The mask rule; results for a second bin count or window, in particular one that separates Al from LCO.

## Topic 2: The quantum stage: encoding, circuit resources, measurement and shot noise

**What the paper does.** The normalised 64-bin vector is amplitude-encoded on six qubits; two layers of single-qubit rotations and ring CX follow; ⟨X⟩, ⟨Y⟩, ⟨Z⟩ are measured on each qubit (Sec. 2.1, Fig. 1). On hardware, 18 copies of the circuit run side by side on disjoint qubit paths, 28 shots each, in four parts (Sec. 2.4). Compiling the 38,343 battery circuits took about 6 hours.

**What standard practice requires.** The full circuit that ran, with its two-qubit gate count and depth after transpilation, the shots behind each observable, device error rates at run time, and a comparison with noiseless simulation (P-23). For state preparation the cost is known to be large: an arbitrary n-qubit state needs up to 2^(n+1) − 2n CNOT gates, and restriction to nearest-neighbour gates raises counts by almost an order of magnitude [C-010].

**Assessment.** Gap. Fig. 1 shows only the 36 rotations and 12 CX gates of the variational layers. The state-preparation circuit, which differs for every pattern and is why each pattern needs its own compilation, is neither shown nor costed. For six qubits the bound above is 2⁷ − 12 = 116 CNOTs before routing on a linear path, roughly ten times the 12 CX gates drawn. At the two-qubit error rate the paper itself uses in simulation (5 × 10⁻³), the probability of an error-free circuit falls from 0.995¹² = 0.94 to about 0.995¹²⁸ = 0.53; even at the theoretical lower bound, which the same source puts a factor of four below its construction (about 29 CNOTs), it is 0.995⁴¹ = 0.81. State preparation, not the drawn circuit, is then the main source of gate error, and the paper does not say whether the pre-training noise model covers it.

The measurement schedule is also unstated: three Pauli settings per qubit are needed, so each feature rests on either 2016 pooled records (standard error up to 0.022) or 672 (up to 0.039), depending on a choice the paper does not give. The Fig. 2 graphic says 2,048 where the text says 2016 (A-03). No device error rates, job dates or identifiers are given.

Two consequences follow from the encoding, both derivable from the description. First, each feature is a fixed quadratic form of the normalised pattern, f_j = xᵀA_j x with A_j the real symmetric part of U†P_jU, so the features can be computed exactly on a classical computer in a few thousand multiplications each (F-03). Second, sensitivity to a weak phase is limited: if a weak phase adds a component of relative amplitude a to the vector, a feature changes by at most about 2a + a² (the eigenvalues of A_j lie between −1 and 1). For the trace components the synthetic data are built to include (mixture coefficient up to 0.02, Sec. 2.2) the change is at most about 0.04, the same size as the shot noise of one feature. This is an upper bound under the stated assumptions, not a measurement; it suggests that trace phases are near the single-pattern noise floor of the features.

**Claims affected.** A-03, B-04, F-02, F-03, F-06.

**What would close it.** The transpiled circuit statistics (two-qubit gate count and depth, median over patterns), the measurement schedule, backend error rates on the run dates, and the test-set metrics obtained with exactly simulated features.

## Topic 3: Noise-aware pre-training, head recalibration, and the missing controls

**What the paper does.** The circuit is pre-trained on a simulator with Pauli errors injected after each gate and finite-shot sampling (Sec. 2.3); it is then frozen, hardware features are acquired for 20,000 simulated patterns, PMN statistics are fixed from 16,000 of them, and the classical heads are retrained (Sec. 2.5). Experimental patterns go through the same steps for inference. For the SOFC, calibration and inference were on different processors (Sec. 2.7).

**What standard practice requires.** For each ingredient said to produce a result, a comparison in which it is absent (P-6, P-8), and for a quantum model a classical reference of matched size: a benchmark study found classical models generally as good or better on small tasks, and that removing entanglement often did no harm [C-009]; the paper's own reference frames replaceability by a classical model as "crucial" [C-011].

**Assessment.** Gap, and the most consequential one. The design itself is orderly: labels never come from experimental data (A-06), PMN statistics come from the training subset only, and a test subset is held out. What is absent is every control that would say why the pipeline works:

1. heads trained on simulator features, tested on hardware features before recalibration (size of the hardware distortion);
2. pre-training without noise injection, then the same recalibration (value of noise-aware training);
3. the same heads on exactly computed features (cost of the hardware);
4. the same heads on features from an untrained circuit, on 18 principal components, and on the 64 bins (value of the trained circuit);
5. for the scale-factor tower, the pattern maximum alone (value of the features for an absolute quantity, given Eq. 4 removes absolute intensity from them).

Without these, the statements that the training strategy ensures stability (F-02), that the features preserve subtle signatures despite noise (B-04) and that the circuit encodes structural relationships (F-06) are attributions without a test. The SOFC cross-processor step is not described (C-04, A-07).

**Claims affected.** F-02, F-03, F-06, B-04, E-04, E-07, A-07, C-04.

**What would close it.** The five comparisons above on the existing 2,000-pattern test sets. Items 3 to 5 need no further processor time.

## Topic 4: The Rietveld reference

**What the paper does.** The mean pattern of each dataset is refined in TOPAS v7 with Rwp = 13.6% (SOFC) and 28.1% (battery) (Sec. 3.1, Fig. 4). The top rows of Figs. 7–9 are per-pixel "Rietveld refinement" maps; nothing is said about how they were made.

**What standard practice requires.** A refinement report covers the background, the peak-shape function, the refined profile and structural parameters and the interpretation of R values [C-008]. Weight fractions follow from scale factors through the scale × cell mass × cell volume relation, which assumes all phases are identified and crystalline [C-007]. A reference used to grade another method should come with its own uncertainty (P-4, P-25).

**Assessment.** Gap. No refinement model is given for the mean patterns or the per-pixel fits: which parameters were refined, the background and peak shape, any preferred-orientation correction, the angular range, per-pixel agreement indices or standard uncertainties. The battery fit is loose (Rwp = 28.1%, with the largest residuals on the strongest LCO and Cu peaks), and within the window Al and Cu weight fractions rest on one reflection each. For such phases a scale factor from a single reflection is sensitive to texture and grain statistics, and the resulting weight fractions are relative numbers more than compositions. The paper compares HQNN with Rietveld and claims agreement, not accuracy, and the review judges it on that; but the "relative error" maps treat the Rietveld value as exact, and where it is small or uncertain the ratio means little (D-06, E-03). How the scale factors of both methods were normalised to 0–1 for Fig. 9 is not stated.

**Claims affected.** F-04, D-03, D-06, E-02, E-03, E-05, E-06, B-02.

**What would close it.** The refinement input (or a parameter table) for the per-pixel fits, per-pixel Rwp and standard-uncertainty maps, and the normalisation used for scale factors.

## Topic 5: Synthetic data and the test protocol

**What the paper does.** Single-phase libraries are generated over stated ranges of lattice parameters and crystallite size (Table 1), split 80:20 before mixing, combined by Eq. (1) with stated sampling probabilities, labelled by Eq. (2), and given Poisson and Gaussian noise without a background term (Sec. 2.2). Hardware features of 20,000 simulated patterns are split 16,000/2,000/2,000 (Sec. 2.5). Test results are shown for SOFC weight fractions (Fig. 5) and battery scale factors (Fig. 6).

**What standard practice requires.** A held-out test set from data not used in training or model selection (P-7); every output evaluated and the selection of what is shown disclosed (P-20); labels from the standard relation [C-007].

**Assessment.** Sound in design, with gaps in reporting. Splitting the single-phase libraries before mixing prevents the same simulated pattern from appearing in training and test mixtures, the labels follow the standard relation (B-01), and the test subset is separate from validation. Gaps: the battery weight-fraction model, which produces Fig. 8, has no test-set result; the noise levels, peak-shape model and instrument function of the synthetic patterns are not given; and how far the synthetic patterns resemble the experimental ones (a sim-to-real check) is shown only through the final maps.

**Claims affected.** B-03, B-05; none changes verdict.

**What would close it.** Test-set plots for every tower and phase, and the simulation settings.

## Topic 6: How agreement is quantified and reported

**What the paper does.** Test-set agreement is given as R² and RMSE in panel titles (Figs. 5, 6). Agreement on experimental data is given as "relative error" maps on a 0–1 colour scale (Figs. 7–9) and described in words: "typically below 5–10%", "well below 5%", "slight edge deviations".

**What standard practice requires.** Defined metrics with units, values that can be recomputed, and error distributions rather than adjectives (P-3, P-16, P-17). The classical precedent reported a figure of merit against Rietveld and an uncertainty map [C-004] (P-24).

**Assessment.** Gap, with errors. (1) The metrics are undefined and two of the printed sets cannot be right as standard quantities: R² = 0.963 with RMSE = 9.9 wt.% would need a target variance of 2649 wt.%² on a 0–100 scale whose maximum possible variance is 2500 (B-03); and one pair, R² = 0.943 and RMSE = 0.1%, is printed over four panels whose scatter differs severalfold and whose residuals are of order 0.05–0.2 on a 0–1 axis (B-05). (2) The relative error is not defined; digitising shows it is |HQNN − Rietveld|/Rietveld. (3) No statistic of the experimental comparison is given anywhere. When the maps are digitised, two of the verbal descriptions hold up reasonably (D-03; the medians in E-02) and one is contradicted by its own figure (E-06). (4) A colour scale running to 1.0 makes errors of 5% and 10% indistinguishable from zero in print, so the maps cannot show the reader what the text asserts.

The review's digitised numbers are themselves approximate (reading uncertainty a few hundredths; about 17–20% of masked pixels hidden by insets and annotations). They are offered as a check on the text, not as replacements for statistics the authors can compute exactly from their arrays.

**Claims affected.** B-03, B-05, B-06, D-03, E-02, E-03, E-05, E-06, F-04.

**What would close it.** Definitions; corrected per-phase test metrics; and, for each phase and each output, a scatter plot and histogram of HQNN against Rietveld over all masked pixels.

## Topic 7: Replication and uncertainty

**What the paper does.** Each result comes from one trained model and one hardware acquisition per dataset; two samples are studied.

**What standard practice requires.** The number of independent units behind each result, and the spread across them (P-19); uncertainties on reported quantities (P-3).

**Assessment.** Gap, of the ordinary kind for a proof of concept. No seed-to-seed variation, repeat hardware run, or uncertainty on any metric is given, and optimiser settings are not listed. The one internal cross-check available comes out well: the two independent acquisitions give the same processor time per pattern, 0.100 s and 0.102 s (C-01). Because the feasibility claims need only one successful run, this gap bears mainly on the stability claim (F-02), which is about behaviour under changing hardware conditions and so needs more than one run.

**Claims affected.** F-02, A-07.

**What would close it.** A repeat acquisition of the 2,000 test patterns on another day or after recalibration, and metrics over several training seeds.

## Topic 8: Timing accounting

**What the paper does.** Table 2 separates pre-training, processor time, head retraining and head inference, and its caption states that queueing, compilation and download are excluded from the processor time; Sec. 2.4 gives about 6 hours of compilation for the battery jobs.

**What standard practice requires.** A cost statement that covers the pipeline or says what it leaves out (P-13).

**Assessment.** Sound. The exclusions are stated where the numbers are given, the compilation time is disclosed, and the Introduction says plainly that the hardware is slower than classical methods (F-09). The only overreach is the sentence that draws "practical throughput" from the head-inference time alone (C-03). From the paper's numbers the end-to-end cost is about 0.66 s per pattern before queueing, against about 0.5 ms for the classical network [C-004].

**Claims affected.** C-03.

**What would close it.** An end-to-end per-pattern figure in Table 2.

## Topic 9: Availability of data and code

**What the paper does.** It names a GitHub repository for the code and two Zenodo DOIs for the data (p. 12).

**What standard practice requires.** Data and code in a repository with an identifier (P-1, P-2).

**Assessment.** Sound as stated; not examined. Both Zenodo DOIs resolve at doi.org to zenodo.org records. This run could not open zenodo.org or the GitHub repository, so whether the deposits contain the hardware features, the per-pixel Rietveld results and the predictions behind Figs. 5–9 is not known. If they do, every digitised number in this review can be replaced by an exact one.

**Claims affected.** None.

**What would close it.** Confirmation that the deposits include the per-pixel arrays behind Figs. 7–9 and the test predictions behind Figs. 5–6.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | complies (as stated; deposits not opened) | Topic 9 |
| P-2 | Code and analysis detail | not enough detail to tell (repository named but not opened; text alone is insufficient) | Topic 9; F-01 |
| P-3 | Uncertainties on reported quantities | departs | Topics 6, 7; B-03, D-03, E-02 |
| P-4 | Uncertainty carried through | departs | Topic 4; A-03; D-06 |
| P-5 | Calibration of instruments and processors | departs (detector calibrant stated; no processor error data) | Topic 2; C-04 |
| P-6 | Control comparisons | departs | Topic 3; F-02, F-06 |
| P-7 | Protection against expectation | complies | Topic 5; A-06 |
| P-8 | Alternatives tested | departs | Topic 3; B-04, E-07, F-06 |
| P-9 | Processing steps described | departs (masks, error definition, scale-factor normalisation, state preparation unstated) | Topics 1, 2, 4, 6 |
| P-10 | Unprocessed data available | not enough detail to tell | Topic 9 |
| P-11 | Robustness to processing choices | departs | Topic 1 |
| P-12 | Independent lines of evidence | departs (Rietveld is the only check on experimental maps) | F-04; Topic 4 |
| P-13 | Conclusions matched to results | departs | C-03, E-06, F-02, F-03, F-06 |
| P-14 | Values beyond established limits | departs (R² and RMSE pairs) | B-03, B-05; Topic 6 |
| P-15 | Same counts and values everywhere | departs (shots, pattern count, pre-training time, processors) | A-03, D-01, C-02, C-04 |
| P-16 | Numbers that can be recomputed | departs for Figs. 5–6; complies for shot and timing arithmetic | B-03, B-05; A-03, C-01 |
| P-17 | Figures show what the text says | departs (Fig. 5 label; Fig. 6 titles; Fig. 9 against its description) | B-03, B-05, E-06 |
| P-18 | Separate panels, separate data | complies (Rietveld and HQNN panels differ pixel by pixel; Figs. 8 and 9 differ) | Group D and E reading notes |
| P-19 | Units of replication | departs | Topic 7 |
| P-20 | Analysis choices disclosed | departs (which test results are shown; inset choice) | Topic 5; D-04 |
| P-21 | Scatter fits the measurement | departs (identical statistics over four unlike panels) | B-05 |
| P-22 | Classical comparison for the quantum model | departs | Topic 3; F-03, F-06 |
| P-23 | Circuit resources and noiseless comparison | departs | Topic 2 |
| P-24 | Quantitative per-pattern comparison and uncertainty measure | departs | Topic 6; F-04 |
| P-25 | Rietveld reference documented | departs | Topic 4 |
| P-26 | Standard weight-fraction relation | complies | B-01 |

## Effect on verdicts

No verdict changed.
