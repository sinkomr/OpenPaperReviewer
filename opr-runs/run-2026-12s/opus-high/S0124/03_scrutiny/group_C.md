# Group C: Magnetic volume and dead layers

Passages re-read: Sec. 3.2–3.2.1 (pp. 4–7), Figs. 6, 7, Table 1, Eq. (2). Fig. 7a was read by pixel position at 300 dpi (±5 emu cm⁻³); the refits are in `05_methods.md`, topic M-3.

### C-01: MS rises from ≈ 550 to ≈ 1250 emu cm⁻³

**Check.** Fig. 7a at 175 K reads 558 (2 nm) and 1252 (10 nm), matching Table 1 (558, 1253) and the 6 kOe levels of Fig. 6a. (A separate disagreement for the 4 nm stack, which this claim does not quote, is under C-06.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values agree between Fig. 6a, Fig. 7a, Table 1 and text.

### C-02: Temperature variation of MS

**Check.** From Fig. 7a, MS falls between 175 and 380 K by 2.2% (10 nm), 0.9% (6 nm), 1.6% (4 nm) and 11% (2 nm, 558 → 496). The claim is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Fig. 7a: < 3% for ≥ 4 nm, 11% for 2 nm.

### C-03: Thin or discontinuous Co in the 2 nm stack

**Check.** An 11% MS drop over 175–380 K and slow approach to saturation (Fig. 6) are the usual signatures of a reduced-Tc or weakly coupled fraction; the claim is worded as a suggestion and cites [52] for thickness-reduced Tc. It also, correctly, qualifies the "continuous layers" picture for this stack.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hedged inference from two shown observations.

### C-04: M0 = 1422 emu cm⁻³, consistent with bulk Co

**Check.** A least-squares refit of MS·tCo against tCo with Fig. 7a values at 300 K gives a slope M0 = 1427 ± 100 emu cm⁻³ (1σ, 2 degrees of freedom), reproducing 1422 and consistent with the cited bulk range 1400–1450. The paper gives no uncertainty (P-31); the agreement holds within it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7a, 7c; p. 7
- **Summary:** Refit reproduces M0 = 1427 ± 100 emu cm⁻³, consistent with bulk.

### C-05: Systematic increase of δ from 0.768 to 0.778 nm

**Claim (verbatim).** "A small but systematic increase in δ of ∼0.768 nm at 175K to 0.778 nm at 380K is observed." (Sec. 3.2.1, p. 7; Fig. 7b)

**Internal evidence.** Refitting Eq. (2) to the Fig. 7a values gives δ = 0.79 ± 0.19, 0.80 ± 0.18, 0.80 ± 0.17 and 0.80 ± 0.17 nm at 175, 250, 300 and 380 K (1σ; four points, two parameters). The residuals are large and systematic (2 and 10 nm above the line, 4 and 6 nm below, by up to 0.6 nm in thickness). The 0.010 nm change the paper reports is about one twentieth of the fit's standard error, and the four fits share the same samples, so the change is not resolved. Most of it comes from the 11% drop in the 2 nm stack's MS. Fig. 7b plots δ to 0.001 nm with no error bars.

**Literature.** Not needed.

**Alternatives.** The apparent trend follows from the temperature dependence of one sample (C-03) rather than from the dead layers.

**Standard practice.** A fitted parameter is quoted with its standard error (P-3, P-23, P-31); a trend smaller than that error is not reported as observed.

**Strongest reading.** δ is ≈ 0.8 ± 0.2 nm at every temperature; any change between 175 and 380 K is below the resolution of the fit. The paper's use of δ as temperature-independent is unaffected.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7a, 7b; Eq. (2)
- **Would settle it:** The fit's standard errors on δ at each temperature, or more thicknesses.
- **Summary:** The 0.01 nm change is ~20 times smaller than the refitted standard error of ≈0.18 nm.

### C-06: 2.6 nm of inactive Co in each stack

**Claim (verbatim).** "Each stack thus contains tin ≈ 2 × 0.75 + 1.1 = 2.6 nm of inactive Co, out of 4–20 nm of Co" (Sec. 3.2.1, p. 7)

**Internal evidence.** Three problems, all within the paper. (i) The number does not follow from the fit. The paper's M0 equals bulk Co only if MS is normalised to the total Co volume 2tCo (M-3). With that normalisation Eq. (2) means each stack lacks 4δ of magnetic Co, and the intercept already contains every inactive nanometre, oxide included: the fit gives 4δ ≈ 3.0–3.2 nm per stack. Adding tox = 1.1 nm to 2δ = 1.5 nm counts the oxide-consumed Co once and drops half of the fitted dead layer. Fig. 7b says the fits used "tox = 1.1 nm", but Eq. (2) has no tox term, and the reported δ values (0.77–0.78 nm) are what a fit without tox gives. (ii) Per stack, 2tCo(1 − MS/M0) with Table 1 values gives 2.4, 3.1, 3.9 and 2.4 nm (2.6, 3.4–3.5, 4.0, 2.7 nm at 300 K from Fig. 7a). (iii) The 4 nm stack's MS(175 K) is 863 emu cm⁻³ in Table 1 and Fig. 6a but ≈ 814 ± 5 in Fig. 7a, a 6% difference larger than the reading uncertainty, so it is unclear which value entered the fit. The XRR excess of the 2 and 4 nm stacks (A-05) adds an unquantified normalisation uncertainty.

**Literature.** Eq. (2) is cited to [14] (record only); the arithmetic does not depend on it.

**Alternatives.** If MS were normalised in some other way, (i) would change, but the paper states no normalisation, and the only one that reproduces M0 ≈ bulk is the total-Co volume.

**Standard practice.** State the normalisation volume, fit the model actually used, and quote the uncertainty of the intercept (P-2, P-31).

**Strongest reading.** Every stack lacks 2.4–3.9 nm of magnetic Co (mean ≈ 3.0 nm, from Eq. (2) or per stack); 2.6 nm describes the 2 and 10 nm stacks only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 7a–c; Eq. (2); Fig. 6a
- **Would settle it:** The MS normalisation volume and the actual fit model, with per-stack inactive thickness and uncertainties.
- **Summary:** The fit itself implies ≈3.0 nm, not 2.6 nm, per stack; per-stack values span 2.4–3.9 nm; Table 1 and Fig. 7a differ for 4 nm.

### C-07: 2 and 10 nm stacks lack ≈ 2.6 nm

**Check.** 2tCo(1 − MS/M0) with Table 1 MS and M0 = 1422 gives 2.43 nm (2 nm) and 2.38 nm (10 nm); with M0 anywhere in 1400–1450, 2.1–2.7 nm. "About 2.6 nm" is accurate for these two stacks. That the test leaves out the 4 and 6 nm stacks, which do not pass it, is judged under B-04 and C-11.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; p. 7
- **Summary:** Recomputed 2.4 nm for both stacks, within the stated "about 2.6 nm".

### C-08: Top layer loses 1.85 nm, bottom 0.75 nm

**Claim (verbatim).** "the top layer loses δ + tox ≈ 1.85 nm, mainly through oxidation, whereas the bottom layer loses only δ ≈ 0.75 nm." (Sec. 3.2.1, p. 7)

**Internal evidence.** The split is not measured. Magnetometry gives only the total missing moment of each stack. The partition rests on two things: tox measured on the 10 nm stack (B-03), and the assumption that the Si/Co interface is sharp while each Co/Ir interface carries δ (B-06). The value of δ itself is not what the fit gives once the oxide is counted correctly (C-06): with 4δ ≈ 3.0 nm total and tox = 1.1 nm, about 1.9 nm is left for the other interfaces.

**Literature.** None opened that bears on Co/Ir or Si/Co dead layers.

**Alternatives.** A dead layer at Si/Co (expected in the paper's own Introduction), unequal Co/Ir and Ir/Co dead layers (Co on Ir vs Ir on Co), or different oxide on different stacks would each give a different split from the same totals.

**Standard practice.** Layer-resolved magnetometry (e.g. polarized neutron reflectometry or element- and depth-sensitive XMCD), or single-layer references, would establish such a split (P-32).

**Strongest reading.** The top layer loses about 1.1 nm of Co to oxidation (10 nm stack); how the rest of the inactive Co divides between the layers is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04, B-06
- **Basis:** paper: Sec. 3.2.1, p. 7; Table 1; Sec. 3.1.3, p. 4
- **Would settle it:** Single-layer Si/Co(t) and Ir/Co(t)/oxide reference films, or a depth-resolved magnetic probe.
- **Summary:** The per-layer split rests on the untested sharp-Si/Co assumption and on tox from one stack.

### C-09: Top layer magnetically ≈ 1.1 nm thinner

**Claim (verbatim).** "making the top layer’s magnetic thickness about 1.1 nm smaller than the bottom layer’s" (Abstract; Sec. 3.2.1; Conclusion)

**Internal evidence.** The 1.1 nm is tox from the overlayer model on the 10 nm stack (B-03), applied to all stacks (B-04) and set equal to the top–bottom difference by the assumption that only the oxide distinguishes the layers (B-06, C-08). No measurement in the paper resolves the two layers magnetically. The total-moment data cannot test the difference, and for the 4 and 6 nm stacks the totals do not match the model (B-04, C-06).

**Literature.** [C-001] supports the overlayer method, not the layer partition.

**Alternatives.** A dead layer at Si/Co would reduce the asymmetry to ≈ 0.35 nm; thickness-dependent oxidation would make it vary from stack to stack. Different growth templates (HF-etched Si vs polycrystalline Ir) can also make the layers inequivalent without any difference in magnetic thickness.

**Standard practice.** An asymmetry that the whole interpretation depends on would normally be measured by a layer-resolved probe or bracketed with capped and single-layer references (P-6, P-13, P-32).

**Strongest reading.** In the 10 nm stack, about 1.1 nm (≈ 0.8–1.3 nm) of the top layer's Co is consumed by the native oxide. That the top layer is therefore ≈ 1.1 nm magnetically thinner than the bottom layer, in every stack, holds only if the Si/Co interface is magnetically sharp and the oxide is the same on all stacks, neither of which is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1.3, p. 4; Sec. 3.2.1, p. 7; Introduction, p. 1; Table 1
- **Would settle it:** A capped reference series, or a depth-resolved magnetic measurement of one stack, giving each layer's magnetic thickness.
- **Summary:** The oxide's consumption of ≈1.1 nm of top Co is shown for one stack; equating it with the layer asymmetry rests on two untested assumptions.

### C-10: 2 nm stack top layer ≈ 0.15 nm

**Check.** The arithmetic 2 − 0.75 − 1.1 = 0.15 nm is correct, but it is a difference of numbers each uncertain by a few tenths of a nanometre: tox in 0.8–1.3 nm alone moves it from 0.45 to −0.05 nm (M-2), and the oxide on this stack was not measured. The total moment (≈ 1.6 nm of magnetic Co) is consistent with the claim but equally with other splits.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04, B-06
- **Basis:** paper: Table 1; Sec. 3.2.1, p. 7
- **Would settle it:** XPS on the 2 nm stack.
- **Summary:** A small difference of unmeasured, uncertain inputs; the oxide on this stack was not measured.

### C-11: Nearly constant, temperature-independent inactive thickness

**Claim (verbatim).** "this removes a nearly constant, temperature-independent thickness of magnetic Co from each stack" (Conclusion, p. 10)

**Internal evidence.** Temperature: from Fig. 7a, the missing Co changes by ≤ 0.15 nm between 175 and 380 K in every stack (2 nm: 2.43 → 2.6 nm); the refitted δ is flat within error. Thickness: missing Co per stack is 2.4, 3.1, 3.9, 2.4 nm (Table 1, M0 = 1422) — a spread of 1.5 nm, non-monotonic, peaking at 6 nm. The fit residuals are systematic, not random (C-05). Without stated MS uncertainties, the spread cannot be called consistent with a constant; a ±5% MS error would correspond to about ±0.4 nm (4 nm) and ±0.6 nm (6 nm).

**Literature.** Not needed.

**Alternatives.** Thickness-dependent oxidation or roughness, the unexplained XRR excess of the 4 nm stack, or sample-to-sample variation (one film per thickness).

**Standard practice.** The constant-dead-layer model is tested by the linearity of MS·t vs t with error bars and by more than four thicknesses (P-23, P-31).

**Strongest reading.** The inactive thickness is temperature-independent to within ≈ 0.15 nm between 175 and 380 K; across the series it is 2.4–3.9 nm, not shown to be constant.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 7a, 7c
- **Would settle it:** MS uncertainties (moment, area, measured thickness) for each stack, and at least two more thicknesses.
- **Summary:** Temperature independence holds; constancy across stacks does not (2.4–3.9 nm).

### C-12: Reduced active volume rather than reduced moment per atom

**Check.** The MS·t slope equals bulk Co (C-04), which is what a constant inactive thickness with bulk-like moment in the rest predicts; a uniformly reduced moment per atom would lower the slope. The statement is worded as "consistent with" and the data support that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Bulk-like slope is what the reduced-volume reading predicts.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-08, C-09, C-10
- Registry changes made in this phase: none
