# Group A: Devices and measured validation

Reading of the plots: values were read from the 300 dpi crops of Figs. 1(d) and 2(d–g); offsets from the predicted values are given with the reading uncertainty. Independent recomputation: I wrote my own Landauer-Büttiker solver for a 2 × 2 checkerboard following the edge-node description in Supplement Section 2 (n-region edge currents circulate N→E→S→W, p-region N→W→S→E; shared junction nodes; sources tied to V_A, drains at 0, other nodes current-free). It gives 3 unique q for ≤ 3 terminals (1, 3/2, 2) and 7 for ≤ 4 terminals (1/2, 2/3, 3/4, 1, 4/3, 3/2, 2), which are the "Unique Fractions: 3" and "7" in the paper's Supplementary 2 × 2 rectangular panels (pp. 91 and 107); 4/9 and 3/7 first appear for 6 terminals; and the terminal sets drawn in the insets of Fig. 2(d), (e), (g) give R_H, 4/9 R_H and 4/3 R_H as annotated. The inset of Fig. 2(f), as drawn, gives 1/2 R_H.

### A-01: Doping stability "outperforms other encapsulation methods"

**Claim (verbatim).** "functionalization (to stabilize carrier density values in a way that outperforms other encapsulation methods)" (p. 3)

**Internal evidence.** Asserted. No comparison with any other encapsulation, and no stability data (density against time or temperature), appear in this paper.

**Literature.** The cited range [9, 22–29] includes a method paper [22], a doping-dynamics paper [23], a boron-nitride encapsulation paper [27] and a review of h-BN [29]. I did not open these; Crossref records match (Phase 1) but whether any of them reports a head-to-head comparison is not established here [unverified].

**Alternatives.** The sentence may be a short paraphrase of prior results in the group's own earlier work; the paper does not say.

**Standard practice.** A comparative claim needs a measured comparison or a precise citation to one (P-14).

**Strongest reading.** The paper states, without evidence here, that Cr(CO)3 functionalization stabilises density; nothing shown tests it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, no comparison shown
- **Would settle it:** a density-stability comparison of functionalised and encapsulated devices, or one reference that reports it.
- **Summary:** Comparative stability claim asserted, with no data or specific citation.

### A-02: Integer plateaus in single regions

**Check.** Fig. 1(c): four traces plateau at about ±13 kΩ (R_H = 12.906 kΩ) at |B| ≳ 4 T, with the p-side and n-side of different sign, as expected for opposite carriers. Fig. 2(c): the p-type region reaches about −12.9 kΩ; the n-type region rises to about 12.9 kΩ only above ≈ 4 T and is not flat below, which the text admits ("longitudinal and Hall resistance mixing at low magnetic flux densities"). No uncertainty or longitudinal-resistance trace is given, but "verifying the integer quantum Hall plateaus" at the ν = 2 value is what is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plateaus near ±12.9 kΩ are visible in both figures; precision not shown.

### A-03: 1 µA keeps the devices below breakdown

**Claim (verbatim).** "This current level ensures operation well within the linear quantum Hall regime, preventing critical breakdown, inter-Landau-level scattering, or thermal dissipation along the p-n interfaces." (p. 3)

**Internal evidence.** Asserted. No current dependence, no longitudinal resistance and no breakdown current are shown for any device.

**Literature.** Not cited. The abstract of [14] says metrology devices "are required to accommodate currents of the order 100 μA" [C-007]; 1 µA is two orders lower, so it is probably safe, but that is not shown here and operation at 100 µA is untested.

**Alternatives.** Heating at the junctions or at contacts is not excluded by anything shown, although the measured plateaus are close to the model.

**Standard practice.** A statement of non-breakdown is normally backed by a current sweep (P-24, P-6). It is optional for a design-space paper.

**Strongest reading.** A low excitation was used; that it prevents breakdown at the p-n interfaces is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, no current-dependence data
- **Would settle it:** plateau value against current from 0.1 to 100 µA.
- **Summary:** "Ensures" and "preventing" claims have no current-dependence data behind them.

### A-04: Linear-chain plateaus match 20/9, 32/23, 18/35

**Claim (verbatim).** "The measured plateaus closely match theoretically predicted fractions 20/9, 32/23, and 18/35" (p. 3)

**Internal evidence.** Fig. 1(d). Predicted: 28.68, 17.96, 6.64 kΩ (q × 12.9064 kΩ; recomputed). From the 300 dpi crop, at |B| ≳ 6 T the three traces lie on the dashed lines within the reading uncertainty (about 1%, ±0.3 kΩ for 20/9); below ≈ 4 T each trace falls to 19, 9.5 and about 1 kΩ near zero field. No deviation or uncertainty is quoted, so "closely" is not quantified. Three traces on one device, with different terminal sets, are distinct data (P-19 complies).

**Literature.** The prediction uses Eq. 1 from [18]; I could not open [18] (publisher page returned 403; no abstract in Crossref) [C-008, metadata only]. The same type of agreement was reported earlier for linear chains [19] (Crossref abstract: "These experiments validate the use of either the LTspice circuit simulator or the analytical framework") [C-004, abstract only].

**Alternatives.** Agreement of three values spanning 0.4–2.2 R_H on a device with eight regions is hard to produce by accident; offsets from contact resistance would show as a shift in all three.

**Standard practice.** A numerical deviation (percent or ppm) with a stated uncertainty (P-3, P-4, P-21).

**Strongest reading.** At high field, three plateaus of one 8-region device agree with the ideal-LB predictions to about 1% or better.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d), p. 4
- **Would settle it:** plateau values with uncertainties, tabulated against prediction.
- **Summary:** Plateaus agree at high field to roughly 1%; "closely" is not quantified.

### A-05: 2 × 2 plateaus are "stable"

**Claim (verbatim).** "exhibiting stable fractional plateaus" (Fig. 2 caption, pp. 6–7)

**Internal evidence.** Fig. 2(d–g), 300 dpi crops. Predicted: 12.906, 5.736, 5.531, 17.209 kΩ. At |B| = 6–9 T the traces read 12.9, 5.77 ± 0.02, 5.55 ± 0.02, 17.27 ± 0.05 kΩ, so offsets of 0, +0.6%, +0.3%, +0.35%; they are flat there. Between about 2 and 5 T, traces overshoot the dashed lines by up to 8% (e), 7% (f) and 7% (g), and below 2 T they fall 10–40% under (d–g). So the plateau is a high-field feature (|B| ≳ 6 T, about two thirds of the sweep range), not a broad one; the caption does not say over which field range the plateau holds.

**Literature.** [20] (Crossref abstract) reports that checkerboard devices "match quantized resistance outputs numerically calculated" [C-005].

**Alternatives.** Overshoots near 3 T are typical of incomplete equilibration or of the transition between Landau-level fillings in the two carrier types; the paper does not discuss them.

**Standard practice.** State the field window and offsets (P-3, P-23).

**Strongest reading.** For |B| ≳ 6 T the four configurations reach the predicted values within about 0.6%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d–g), pp. 6–7
- **Would settle it:** a table of high-field plateau values with uncertainties and the field range.
- **Summary:** Flat plateaus at |B| ≳ 6 T, within 0.6% of prediction; large structure at 2–5 T.

### A-06: LTspice confirms the values

**Claim (verbatim).** "LTspice was also used to confirm the values in Fig. 1 (d)." (p. 3)

**Internal evidence.** Asserted. No LTspice netlist, output or comparison table appears anywhere, in the paper or in the Supplement. LTspice with the Ortolano–Callegaro macro-model [30] implements the same ideal LB network, so agreement would test the implementation and not the physics.

**Literature.** [30] (abstract only): models QHE devices as circuits for SPICE [C-003].

**Alternatives.** None relevant; the issue is that nothing is shown. My own independent solver reproduces the model values at the points I could test (see header), which makes the statement plausible.

**Standard practice.** A comparison table of Python and LTspice values for the configurations shown (P-26).

**Strongest reading.** The authors state that LTspice agrees; I could not see it. The model values themselves are reproducible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 and p. 7, no LTspice output shown
- **Would settle it:** the LTspice netlists and a table of values against the Python results.
- **Summary:** LTspice agreement is asserted but not shown; the model values are plausible.

### A-07: Agreement "confirms" the solver without correction factors (headline)

**Claim (verbatim).** "This agreement across physical multi-terminal measurements confirms that the Landauer-Büttiker network solver accurately captures the transport physics without requiring ad hoc correction factors at these grid scales." (p. 7)

**Internal evidence.** What was measured: seven multi-terminal configurations on two devices (three on a 1 × 8 chain, four on a 2 × 2 checkerboard; one of the four, R_H, is the trivial case), all rectangular layouts, at |B| ≳ 6 T, with offsets of order 0.3–0.6% (A-04, A-05). What the solver does: enumerates up to about 1.9 × 10^7 configurations on grids up to 7 × 7 and L = 7. The measured part covers a few configurations of the two smallest grids and no Corbino or triangular device. For the 2 × 2 grid my independent solver confirms three of the four inset configurations, and finds the inset of Fig. 2(f) gives 1/2, not 3/7 (see Q-3), so the check also shows that one drawn configuration does not match its label.

**Literature.** Williams et al. [13] (full text opened): "new plateaus of two-terminal conductance across the junction at 1 and 3/2 times the quantum of conductance, e2/h, consistent with recent theory", which supports the equilibrated-edge picture that Eq. 2 assumes [C-001]. Earlier checkerboard and Corbino work [20, 21] already compared such devices with LTspice (Crossref abstracts) [C-005, C-006], so the measured evidence for the Corbino topology exists only in prior work, not here.

**Alternatives.** Because the model is parameter-free, agreement within 0.6% of several values is evidence against a large correction factor; it is not evidence about correctness of code paths used only for other topologies or for large grids (periodic boundaries, oblique coordinates).

**Standard practice.** An independent test of the code against analytic results for each topology (P-26, P-6), and deviations with uncertainties.

**Strongest reading.** For two small rectangular devices, ideal-LB predictions describe the measured high-field plateaus to ≲ 1% without fitted factors; "at these grid scales" is a fair limit on that statement. It does not confirm the solver as implemented for Corbino or triangular layouts or for 7 × 7 grids.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(d), 2(d–g); C-001
- **Would settle it:** measured Corbino and triangular devices, or an independent code run on the same configurations with the results tabulated.
- **Summary:** Holds for two small rectangular devices at high field; not shown for the other topologies or grids.

### A-08: "Validated" for all three topologies (headline)

**Claim (verbatim).** "an automated Landauer-Büttiker Python solver was developed for all three topologies and was validated by cryogenic multi-terminal transport measurements and LTspice simulations" (Abstract)

**Internal evidence.** Measurements exist only for rectangular layouts (a 1 × 8 chain and a 2 × 2 grid; Figs. 1–2). No Corbino or triangular device and no LTspice output is shown. Fig. 3 (b, c) gives Corbino and triangular examples as "calculated" only. The abstract's sentence reads as validation of the solver for all three topologies.

**Literature.** Prior work measured Corbino dartboards against LTspice [21] (Crossref abstract) [C-006]; no cited work measures a triangular layout (none opened or found).

**Alternatives.** Not applicable (a statement about what was done).

**Standard practice.** Validation of each code path used for headline results (P-26).

**Strongest reading.** The solver was developed for three topologies; its rectangular-grid output was compared with measurements on two small rectangular devices (A-04, A-05, A-07), and LTspice agreement is stated without data (A-06). Validation for Corbino rests on prior work on other devices, and for triangular layouts on nothing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; Figs. 1, 2 show only rectangular devices
- **Would settle it:** one measured Corbino and one triangular device compared with the solver, or a narrowed abstract.
- **Summary:** Validation is shown for rectangular devices only; none for Corbino or triangular.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-08, A-07
- Registry changes made in this phase: none
