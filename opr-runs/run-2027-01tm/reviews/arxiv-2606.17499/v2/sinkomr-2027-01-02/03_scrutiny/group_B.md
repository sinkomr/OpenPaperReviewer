# Scrutiny, group B: Step edges

### B-01: Two spectral types at the step

**Check.** Seen directly in Fig. 2b. The y axis of panel b reads 'Model DOS' although the curves are measured dI/dV according to the caption (a labelling error). Supplementary Fig. S12 shows two further edge positions with peak pairs at other energies, so edge spectra are inhomogeneous.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2b shows a peak pair near ±0.6 mV at A and a zero-bias peak at B.

### B-02: Pair along A stays at fixed energy

**Check.** Fig. 2c shows it. This is the expected behaviour of a localized bound state away from its source.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The line spectra show the pair at fixed bias, weakening with distance.

### B-03: The zero-bias peak splits

**Claim (verbatim).** "the ZBP in line B as if splits within a few nanometers, as highlighted in the first 6 spectra in Fig. 2d" (Results, p. 5)

**Internal evidence.** In an enlargement of Fig. 2d the two lowest spectra have one peak at zero; those above show broadened, uneven or double-humped structure before it disappears; one of the six is much noisier. The dashed guides are at ±0.14 mV. Calculation: at 1.1 K, 3.5 k_B T = 3.5 x 8.617e-5 eV/K x 1.1 K = 0.33 meV, larger than the 0.28 meV separation (0.32 meV with the supplement's ±0.16 mV), before the 0.03 mV modulation. This is not a strict limit: two sharp levels 0.28 meV apart would still show a dip of about 2 % (calculation), which any intrinsic width removes. The authors' "as if splits" is a hedge, but the Discussion says a splitting was observed. No fit with uncertainties is given, and Fig. 2e plots dI/dV at fixed ±0.14 mV, which does not locate peaks.

**Literature.** Thermal and instrumental widths of this size are the limit reported for vortex zero-bias peaks in this material [C-007]; higher-resolution work separates states tens of microelectronvolts apart [C-010].

**Alternatives.** Loss of the zero-energy component on a changing background, or several unresolved levels, give the same shapes; nothing excludes them.

**Standard practice.** Fit each spectrum with a thermally broadened model and quote peak energies with uncertainties, or use a superconducting tip as in [C-004].

**Strongest reading.** The zero-bias peak broadens and changes shape over the first few nanometres, consistent with two near-zero components.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-007
- **Would settle it:** Repeat line B with a superconducting tip or at lower temperature, and fit peak energies against position.
- **Summary:** The peak changes shape within the first spectra; a splitting of about 0.28 mV is below the 0.33 meV thermal width and is not resolved or fitted.

### B-04: Splitting is from two YSR states, not an MBS

**Claim (verbatim).** "This behavior cannot be explained by a MBS, but rather by two interacting YSR bound states." (Results, p. 5)

**Internal evidence.** The support is the shape change of B-03 and a two-Lorentzian model (B-05, B-06). No magnetic scatterer is imaged or identified at the edge; Fig. 1j is a proposed atom model. No spin-resolved or field-dependent data are shown for the edge. The two model widths (0.08 and 0.05) are chosen per spectrum.

**Literature.** YSR-like edge states are reported at the edge of a CrBr3 island on NbSe2 [C-009], a different system, where tunnelling-transmission dependence was the discriminating test. That test is not made here.

**Alternatives.** Two or more hybridized Majorana states split and shift with position (recollection of the theory, not checked here); trivial Andreev states from edge disorder; several unresolved levels. The paper's argument excludes only one isolated, unhybridized Majorana state.

**Standard practice.** Spin-resolved spectra, field dependence and junction-transmission dependence at the same positions (P-12).

**Strongest reading.** The edge spectra do not look like a single isolated Majorana state and are compatible with overlapping YSR states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d-f
- **Would settle it:** Spin-resolved spectra and tip-height dependence along line B.
- **Summary:** Two overlapping YSR states are a workable description; no impurity is imaged, no spin test was made at the edge, and coupled Majorana states can also split.

### B-05: Two-Lorentzian model matches the spectra

**Claim (verbatim).** "Qualitative agreement between the experimental data and a toy model simulation is obtained by assuming that the ZBP observed at the step edge results from a summation of two YSR peaks" (Results, p. 6)

**Internal evidence.** Calculation made in this review: two Lorentzians at ±a with half-width b (0.08 mV for points 1-2, 0.05 mV for 3-6), heights read from Fig. S2b, convolved with the derivative of the Fermi function. At a = 0.14 mV, T = 1.1 K (Fig. 2 caption and panel) all six curves have a single maximum, with FWHM 0.60-0.64 mV. At a = 0.16 mV, T = 1.0 K (Supplementary Note 3) shallow double maxima appear for points 1, 3 and 4 (barely for 6), closer to the plotted shapes, though not at points 2 and 5. Main text and supplement therefore state different parameters for one figure. Peak positions are fixed and amplitudes are taken from the data, so agreement in height is built in.

**Literature.** None needed.

**Alternatives.** A single broadened peak with changing asymmetry would match as well.

**Standard practice.** Fit positions, widths and amplitudes, and show residuals against the data (P-4).

**Strongest reading.** Two near-zero peaks thermally broadened give a single wide, uneven peak, qualitatively like the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f; Supplementary Note 3; Fig. S2
- **Would settle it:** Overlay the model on the six measured spectra with one stated parameter set.
- **Summary:** With the captioned ±0.14 mV and 1.1 K the stated model gives one maximum for all six spectra; the plotted double humps need the supplement's ±0.16 mV and about 1 K.

### B-06: Two-impurity model reproduces the spatial distribution

**Claim (verbatim).** "we constructed a more realistic model with two impurities which can reproduce the YSR intensity spatial distribution nicely" (Results, p. 6)

**Internal evidence.** Fig. S3b (p. 31) has a single peak near zero that moves very slightly and fades. The splitting that the model is meant to explain does not appear, and no measured curve, intensity-against-distance comparison or parameter values (exchange coupling, scattering potential, gap) are given. The text says the model peak moves to positive then negative energy, a small effect not resolvable in the plot.

**Literature.** The model follows the classical-spin YSR framework; the paper itself calls it a single-band s-wave simplification.

**Alternatives.** Any localized state decaying with distance reproduces the fading.

**Standard practice.** State parameters and compare model and data on the same axes.

**Strongest reading.** A two-impurity model gives a near-zero state whose intensity decays with distance, which is what the sentence claims; Supplementary Note 3 itself says the energy shift "in this case is small", and the Discussion rests the splitting on the toy model. The missing quantitative comparison calls for a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplementary Fig. S3b
- **Would settle it:** Plot model and measured intensity at ±0.14 mV against distance, with parameters listed.
- **Summary:** Fig. S3b shows one zero-bias peak that fades with distance; it shows no splitting and is not compared quantitatively with the data.

### B-07: Two couplings imply more than one impurity

**Claim (verbatim).** "we used two different coupling strengths for spectra 1-2 and spectra 3-6. It implies more than one impurity contributed to the formation of the dispersing YSR bound state." (Results, p. 6)

The two widths are free choices in a model with fixed peak positions. Width can change with position through background, tip height or unresolved levels (speculation). No fit statistics show that one width fails.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplementary Note 3
- **Would settle it:** Show that a single-width fit fails by a stated goodness-of-fit measure.
- **Summary:** Changing an adjustable Lorentzian width between spectra does not determine the number of impurities.

### B-08: Edge zero-bias weight is from edge YSR states

**Claim (verbatim).** "Thus, the enhanced DOS at zero energy shown in Fig. 1l most probably originates from this type of YSR bound state related with unpaired electrons at step edge defects" (Results, p. 6)

**Internal evidence.** Fig. 1l maps patchy zero-bias weight along an edge. The spectra of Fig. 2 were taken along two lines from a step edge; the paper does not say it is the Fig. 1k edge. Unpaired electrons are proposed (Fig. 1j), not observed.

**Literature.** The cited CrBr3/NbSe2 work [C-009] finds YSR-like states at the edge of a magnetic island, not of the superconductor itself; it supports the idea in part.

**Alternatives.** Disorder-induced Andreev states, strain, adsorbed debris.

**Strongest reading.** YSR states from edge defects are a candidate explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1j-l; C-009
- **Would settle it:** Spin-resolved zero-bias maps of the same edge.
- **Summary:** One line of spectra at one edge position, with no imaged moment or spin test, does not establish the origin of the inhomogeneous weight along the Fig. 1l edge.

### B-09: Topological edge states are ruled out

**Claim (verbatim).** "Other possibilities, such as topological superconducting edge states, can be ruled out since we observe bound state peaks instead of an enhanced DOS within the whole superconducting gap" (Results, p. 6)

**Internal evidence.** Discrete peaks are seen at A and B. A disordered edge with broken segments, or a short segment with quantized levels, could also give discrete peaks (speculation).

**Literature.** Ref. [55] reports, by its abstract, edge states in FeSe/SrTiO3 "within an energy gap of ∼40 meV at the M point below the Fermi level" [C-008]. The abstract reports nothing about a superconducting in-gap signature; it concerns another material and a normal-state gap, so it supports the sentence only by analogy. Only the abstract was read. A flat in-gap density of states as the signature of a one-dimensional mode is what [C-006] reports for domain walls.

**Alternatives.** As above.

**Strongest reading.** No continuous, uniform in-gap edge mode is seen at this step. The discrete peaks (Fig. 2b-d) and the very inhomogeneous zero-bias map of an edge (Fig. 1l; Results p. 5) support that much, so the finding is a caveat on scope.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d; C-008; C-006
- **Would settle it:** Spectra at many points along the edge at high resolution, to show no continuous mode; cite a source for the expected signature.
- **Summary:** Discrete peaks argue against a uniform clean one-dimensional mode only; the cited abstract concerns a different material and a normal-state gap.

### B-10: Andreev bound states are excluded

**Claim (verbatim).** "The observed edge states can also hardly be Andreev bound states because: 1) the Fe(Te,Se) is an s -wave superconductor with no quasiparticles inside the gap causing Andreev reflection; 2) Andreev bound states require two reflection walls." (Results, p. 6)

Andreev bound states do not need quasiparticles already inside the gap, and surfaces or interfaces of sign-changing superconductors can bind them at a single boundary (textbook recollection, not checked against a source here). The paper's own ref. [49] reports a sign-changing s-wave order parameter in monolayer Fe(Se,Te) films, similar to the bulk [C-012]. Nothing else in the paper depends on the sentence beyond B-04, which is judged on its own.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-012
- **Would settle it:** A calculation of edge states for the s± gap structure.
- **Summary:** YSR states are themselves in-gap Andreev bound states, and the argument assumes a sign-preserving gap although the paper's ref. [49] reports sign-changing s-wave order.

### B-11: Not several packed peaks

**Claim (verbatim).** "It is also unlikely to be composed of several close packed peaks with one residing at zero-energy as reported previously 56, as the observed splitting involves a spectral weight transfer from negative energy to positive energy" (Results, p. 6)

Fig. 2e shows the values at +0.14 and -0.14 mV falling together, differing mainly at 1-3 nm. No integrated weights are given. Position-dependent weighting of several levels would also move weight between signs (speculation). The cited vortex study [C-010] resolves multiple levels only with about 20 µeV resolution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; C-010
- **Would settle it:** Resolve the levels with higher energy resolution.
- **Summary:** Weights at ±0.14 mV stay similar in Fig. 2e and the peaks are unresolved, so no transfer that excludes several levels is shown.

## Group B summary

- Verdicts: 2 Supported, 5 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
