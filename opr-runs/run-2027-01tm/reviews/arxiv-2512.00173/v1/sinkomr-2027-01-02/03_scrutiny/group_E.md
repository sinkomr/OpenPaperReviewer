# Phase 3: Group E, Tight-binding model

### E-01: Model captures magnetism and Weyl points with doping

**Claim (verbatim).** "We develop a model that captures the evolution of Stoner magnetism and topological Weyl points as a function of doping." (Abstract, p.1)

**Internal evidence.** Fig. 4a: m falls from about 2.5 at n = 2.8 to 1.65 at n = 3.2, monotonically, nonzero throughout. Fig. 2d: M is zero at x = 0, about 0.3 µB/f.u. at 20-30 % and zero again near 80 %. Ru doping lowers n.

**Literature.** The dome and critical concentration are reported by Pospíšil et al. [C-005].

**Alternatives.** The model window may correspond to part of the dome only; the paper gives no mapping of n to x and notes an order-of-magnitude scale mismatch (p.8).

**Standard practice.** A fitted model is compared with the quantity it is said to capture (P-23); no such overlay is given.

**Strongest reading.** The model produces a Stoner splitting that varies with filling and Weyl points that appear and move. It does not reproduce the material's M(x).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a vs Fig. 2d
- **Would settle it:** Overlay of model M against measured M(x) with a stated n(x) mapping.
- **Summary:** The model has filling-dependent magnetization and Weyl points, but its magnetization rises monotonically over the plotted range, unlike the measured dome.

### E-02: Bands matched to 0.2-0.3 eV U-5f bands

**Claim (verbatim).** "were selected to match the narrow 0.2-0.3 eV U-5f electronic bands [18]" (Sec. V, p.12)

**Internal evidence.** C(k) = εc - 2tc Σcos kξ spans 12 tc = 2.4 eV for tc = 0.2. A+ = ε - 2tΣcos + γcos kz with γ = 2t spans 8t = 2.4 eV, and A- = -ε + 2tΣcos + γcos kz spans 16t = 4.8 eV. Fig. 5 shows the black band moving by about 0.8 eV along kz alone. The values 0.3 and 0.2 eV are the hoppings (the supplement calls them widths).

**Literature.** Supplement p.2 states widths of 0.3 and 0.2 eV.

**Alternatives.** The authors may mean hopping amplitude; then the bandwidths are about ten times those intended to be matched.

**Standard practice.** P-23.

**Strongest reading.** The hopping amplitudes are 0.2-0.3 eV; the model bands are not narrow on that scale.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), p.12; supplement p.2
- **Would settle it:** State the bandwidths, or rescale the hoppings and recompute.
- **Summary:** With the stated hoppings the three bands are 2.4 to 4.8 eV wide.

### E-03: Weyl energy and separation reproduced

**Claim (verbatim).** "reproduce the energy (EF + 26 meV) and separation (0.06 1/Å) of the Type-1.5 Weyl points identified by the DFT calculation." (Sec. V, p.12)

**Internal evidence.** Fig. 5 at n = 3.00 places the crossings at kz = ±0.47 1/Å (a = 1 Å), a separation of 0.94 1/Å; at 2.95 about 1.46. The pair is born near n = 3.03 with zero separation, where E_Weyl - E_F is about 0.02 eV. So 0.06 1/Å and 26 meV can hold only within about 0.001 in filling of onset, where sigma_xy in Fig. 4b is near zero. At the alpha_xy maximum, n = 3.013, interpolating between Fig. 5 and onset gives about 0.8 1/Å (interpolation by the reviewer).

**Literature.** The DFT table of Asaba et al. has a set at +26 meV with kz = ±0.0196 (2π/c), about 0.061 1/Å [C-001].

**Alternatives.** The authors may intend the values at onset; they do not give the filling at which the match is made.

**Standard practice.** P-23.

**Strongest reading.** The model can be tuned to pass through the DFT energy and separation at one filling, not over the region where its AHC and ANC are computed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b, Fig. 5; C-001
- **Would settle it:** Quote the filling at which both are matched and the separation at n = 3.01.
- **Summary:** Both values can only occur together at the onset of the Weyl points; where the model's signals are large the separation is about 0.8-0.9 1/Å.

### E-04: Closed forms for the Weyl energy and position

**Check.** With t = 0.3, ε = -0.27 and m = 1.65-2.5 (Fig. 4a), (t + ε + m)/t = 5.6-8.4. The energy formula gives about 2.5 eV at n = 3.0 against 0.53 eV in Fig. 4a. The formulas or the definition of m differ from what was computed. Would settle it: corrected expressions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.12, Fig. 4a
- **Summary:** For the stated parameters and plotted m the arccos argument exceeds 5, so no real k results.

### E-05: Weyl onset and motion

**Check.** The green curve of Fig. 4a ends at n of about 3.03 (circle) and falls monotonically as n decreases while m rises.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4a shows E_Weyl starting near n = 3.03 and falling as n decreases.

### E-06: E_F pinned between n = 3.1 and 3.0

**Check.** Fig. 4a: E_F = 0.69 eV at n = 3.10, 0.59 at 3.03, 0.51 at 3.01, 0.43 at 3.00. It is nearly constant only above about n = 3.08, where there are no Weyl points. Would settle it: a figure showing constant E_F - E_Weyl.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** E_F falls from 0.69 to 0.43 eV across that interval, mostly where the Weyl points exist.

### E-07: DOS peak holds E_F

**Check.** In Fig. 5(b) the DOS at the dashed E_F line is about 0.1 st./eV, and the only large peak is near 1.7 eV. Would settle it: the DOS on an enlarged energy scale showing a peak at E_F.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5 shows no DOS peak at or near E_F; at n = 3.0 E_F sits near a DOS minimum.

### E-08: Model coefficients peak together

**Claim (verbatim).** "As a function of doping, both quantities peak around n ∼ 3.01, in the middle of the “Fermi-surfing” region, appearing to violate the Mott relation just as in the experimental measurement." (Sec. II, p.8, Fig. 4b)

**Internal evidence.** Fig. 4b at 600 dpi: sigma_xy is largest at n = 3.000; alpha_xy is largest at 3.013-3.014, where sigma_xy is about 950 (80 % of maximum); at n = 3.000 alpha_xy is about 0.52 (55 % of its maximum). Between 3.00 and 3.02 alpha_xy is positive while the filling derivative of sigma_xy is negative.

**Literature.** No outside source.

**Alternatives.** Not applicable to a computed curve; the question is what it shows.

**Standard practice.** P-13.

**Strongest reading.** The claim says "around n ∼ 3.01": both maxima (3.000 and 3.013) lie within 0.011 of it, and alpha_xy is positive where sigma_xy falls with n, which is what the apparent violation needs (Sec. II, p.8, Fig. 4b). The offset is a precision caveat that leaves this standing. The text's "middle of the “Fermi-surfing” region" is loose: 3.01 is near the lower edge of the gray box (3.0-3.1), though mid-way through the window with Weyl points.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Quote both peak positions and the width.
- **Summary:** Both maxima lie near n = 3.01 (3.000 and 3.013), and alpha_xy is positive where sigma_xy falls with filling, as the claim says.

### E-09: alpha_xy agrees with the energy derivative

**Claim (verbatim).** "plotting as a function of energy (Fig. 4c,d,e) reveals good agreement between αxy and the energy derivative of σxy (green dashed lines), though the latter is narrower due to the lack of a temperature broadening parameter." (Sec. II, p.8, Fig. 4c-e)

**Internal evidence.** In Fig. 4c-e (600 dpi, line centres) the alpha_xy peak has a full width at half maximum of about 0.055-0.07 eV and the dotted derivative curve about 0.01 eV; heights differ as well. At 10 K the thermal window of the exact formula is about 3.5 k_BT = 3 meV wide.

**Literature.** At finite T, alpha(μ) is the convolution of sigma(ε) with (ε-μ)/T times -df/dε [C-002, Eq. (8)]. For features tens of meV wide at 10 K it equals the Mott derivative to well within a few per cent.

**Alternatives.** A coarse or smoothed derivative, a different temperature or broadening in the alpha_xy integration, or limited k-grid convergence could cause the gap. The paper shows no convergence test.

**Standard practice.** The identity should close numerically; it is the natural code check (P-21).

**Strongest reading.** The two curves share sign changes and peak positions approximately; quantitative agreement is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c-e; C-002
- **Would settle it:** Convolve the computed sigma_xy(E) with the 10 K kernel and overlay alpha_xy.
- **Summary:** Signs and positions agree roughly, but widths differ about five times or more, which 10 K thermal broadening cannot produce.

### E-10: Magnetization rises and sigma_xy grows

**Check.** From n = 3.03 down to 3.00 sigma_xy rises from zero to about 1200 while m rises; below 3.00 it falls again while m still rises, so the link is only over that interval, which the sentence's 'gradual increase' can be read to mean.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4a shows m rising and Fig. 4b sigma_xy rising as n falls toward 3.00.

### E-11: Qualitative match with experiment

**Claim (verbatim).** "The computed values of σxy and αxy from the model qualitatively match the experiment as shown in Fig. 2." (Sec. III, p.8)

**Internal evidence.** Ru doping lowers n. Model, decreasing n: alpha_xy is negative (to -0.95) just after onset, then positive, then flat at about 0.3; sigma_xy rises from zero to 1200 and stays about 870 at n = 2.975. Experiment, increasing x: alpha_xy rises from zero, peaks and turns negative at 62 %; sigma_xy falls to 315 at 62 % and zero at 70 %. The negative lobe is on the opposite side.

**Literature.** No outside source.

**Alternatives.** The authors argue the onset-side features would be compressed away with a realistic DOS (p.8). That does not produce a negative alpha_xy at high doping; reversing the sign convention would move the negative values onto the main maximum instead.

**Standard practice.** An overlay with a stated n-to-x mapping (P-14, P-23).

**Strongest reading.** The model reproduces the existence of maxima of both coefficients at nearby fillings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b vs Fig. 2c
- **Would settle it:** Overlay model and data on a common doping axis.
- **Summary:** A rise and fall of sigma_xy and a positive alpha_xy maximum are matched; the high-doping sign change, the fall of sigma_xy to zero and the magnetization dome are not.

### E-12: Quantitative agreement of the AHE peak

**Check.** Model maximum about 1200 Ω⁻¹cm⁻¹ against about 1160 measured. The model value is a one-pair result times three (p.7), including background Berry curvature, on a cubic lattice with a = 1 Å rather than the material's lattice constants. Would settle it: a computation with the material's cell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7, Fig. 4b
- **Summary:** 1200 against 1160 agrees, after a factor of three that is applied to the whole computed signal.

### E-13: Origin of the negative lobe

**Check.** The negative extremum is at n = 3.028, at the onset of the Weyl points, with E_F at the sharp feature of sigma_xy(E) (Fig. 4e). No separation of sources is shown. Would settle it: a k-resolved Berry-curvature contribution at that filling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,e
- **Summary:** No decomposition of the Berry curvature is shown, and the lobe sits where E_F is at the Weyl onset.

### E-14: Cause of the doping-scale mismatch

**Check.** More states per eV need more electrons for the same energy shift, so the direction is right. The DFT values (7.5-27 st./eV in Fig. S6) are per three formula units and the model values (about 0.1-2) per model site; no per-cell comparison or predicted factor is given. Would settle it: that estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 4b; supplement Fig. S6
- **Summary:** A larger density of states does stretch the doping scale, but no estimate shows it accounts for the factor.

### E-15: Such a model reproduces transport under doping

**Check.** The premise (matching magnetism and E_F with doping) is not met here (E-01), and the transport match is partial (E-11), so the demonstration claimed does not exist. Ru is also not a magnetic dopant in the usual sense. Would settle it: a model that fits M(x) and then predicts sigma_xy(x) and alpha_xy(x).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01, E-11
- **Basis:** paper: Fig. 4a vs 2d; Fig. 4b vs 2c
- **Summary:** The model does not match the measured magnetization and does not reproduce the measured doping dependence.

### E-16: Explains the behaviour with Mott satisfied

**Claim (verbatim).** "demonstrate how this explains the unusual doping-dependent behavior of the anomalous Hall and anomalous Nernst conductivities in this material, while the Mott relation is in fact satisfied at each doping level." (Abstract, p.1)

**Internal evidence.** The energy-resolved Mott check exists only for the model, where it follows from Eq. (2). The material has no energy-resolved data. The mechanism invoked (pinning) fails in the model (D-03) and the match to data is partial (E-11).

**Literature.** The Mott relation for the intrinsic anomalous coefficients is an identity of the Berry-phase formulas [C-002].

**Alternatives.** Non-rigid magnetization, disorder and extrinsic scattering could each produce the measured alpha_xy(x); none is tested.

**Standard practice.** P-9: a single toy model with no measurement of the proposed quantity.

**Strongest reading.** In a mean-field toy model the filling derivative of sigma_xy need not follow alpha_xy when bands and E_F both move with filling.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Figs. 4, 5
- **Would settle it:** Composition-resolved calculations or spectroscopy of E_Weyl - E_F, with extrinsic contributions separated.
- **Summary:** A toy model shows how a filling derivative can differ from alpha_xy; neither the explanation nor the Mott relation is established for the material.

## Group E summary

- Verdicts: 3 Supported, 7 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06, E-07, E-13
- Registry changes made in this phase: none
