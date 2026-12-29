# Group E: broadband

### E-01: storage modulus exceeds loss modulus

**Check.** Fig. 4B shows G' above G'' over 1-100 rad/s for all four, and G' falling with mix ratio.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direct measurement shown.

### E-02: master curves

**Claim (verbatim).** "The resulting master curves extend the accessible linear viscoelastic response to reduced angular frequencies of approximately 103 –104 rad/s" (Results, p. 8)

**Internal evidence.** SI Fig. 9 reaches 10^3 to 10^4 rad/s. But it disagrees with the direct sweeps at the same 80 °C (Fig. 4B): at 1 rad/s, 17.5:1 G' about 0.23 against 0.127 MPa and G'' 0.012 against 0.0044; 10:1 G'' about 0.22 against 0.020, with a loss peak and a fall in G' that Fig. 4B lacks. The 12:1 aT values flatten above 75 °C and its WLF residual is 0.31 decade.

**Literature.** Bruning et al. also used superposition on Sylgard 184 to reach above 10^5 rad/s [C-001].

**Alternatives.** Specimen-to-specimen variation, continued cure during a sweep from -5 to 115 °C, or a plotting error.

**Standard practice.** P-19.

**Strongest reading.** Shifted data extend to those frequencies; their agreement with the 80 °C response is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4B; SI Fig. 9
- **Would settle it:** Overlay SI Fig. 9, Fig. 4B and the model on one plot; state the specimens and the temperature order.
- **Summary:** The master curves disagree with the direct 80 °C sweeps by up to about tenfold in loss modulus.

### E-03: rheometry model agrees with measurements

**Claim (verbatim).** "the combined and rheometry-derived models nearly coincide and agree with the measured moduli" (SI Sec. 9)

**Internal evidence.** Table 2's rheometry branches give G'' at 1 rad/s of 0.042, 0.050, 0.040, 0.0073 MPa, matching the symbols of Fig. 4D and SI Fig. 8. Fig. 4B's sweeps read 0.020, 0.0068, 0.0044, 0.0024 MPa: lower by 2, 7, 9 and 3 times. G' agrees to about 40%.

**Literature.** None needed.

**Alternatives.** Fig. 4B may show single specimens that differ from the geometric mean of 5 to 7; a ninefold difference would be a very large outlier.

**Standard practice.** P-12. No residuals or per-specimen data.

**Strongest reading.** The model agrees with the plotted mean symbols; those symbols disagree with the sweeps shown in Fig. 4B.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B, 4D; SI Fig. 8; Table 2
- **Would settle it:** Plot every specimen's sweep with the mean, and say which specimen Fig. 4B shows.
- **Summary:** Loss moduli of the fitted model and its plotted data lie 2 to 9 times above the Fig. 4B sweeps.

### E-04: broadband reconstruction

**Claim (verbatim).** "we reconstruct frequency-dependent storage and loss moduli over widely separated time scales" (Abstract)

**Internal evidence.** Fig. 4C-E evaluates Eqs. 1-2 with branches from two experiments. Nothing is measured between about 10^2 rad/s and the EIC range, about 10^5 rad/s, except the master curves, which are not overlaid: for 10:1 at 6×10^3 rad/s the model G'' is 0.040 MPa against about 0.17 in SI Fig. 9, and at 10^3 it is 0.018 against about 0.13 and falling where the data rise. High-frequency parameters inherit D-03 and D-04.

**Literature.** Bruning et al. obtained µ = 1.7 MPa and η = 8.5 Pa·s at 10 to 40 kHz in 10:1 Sylgard 184 from the same kind of oscillation [C-001], the same order as the 10:1 EIC branches.

**Alternatives.** The dip and second peak of G'' can come from leaving a gap between two sets of branches.

**Standard practice.** P-19, P-20. The paper says the gap and peak shape are model-dependent.

**Strongest reading.** Model curves from two separate fits; data support the 1-100 rad/s window and an effective response near 10^5 rad/s for the stiffer formulations.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 4; SI Fig. 9; Table 2
- **Would settle it:** Fit one spectrum jointly to the master curves and the R(t) histories.
- **Summary:** The curves between and above the two windows are not established, and the paper's master curves disagree with the dip.

### E-05: unified constitutive description

**Claim (verbatim).** "complementary measurements across widely separated time scales can provide a unified constitutive description of viscoelastic solids" (Abstract)

**Internal evidence.** A unified model must reproduce both data sets. Branches 3-5 have τ of 9 ms or more, so over an EIC event they stay unrelaxed and add G3+G4+G5 (0.225 MPa for 10:1, against G = 0.47 MPa) that was absent when branches 1-2 were fitted. Integrating the five-branch model for the Fig. 1 event gives a first peak of 673 µm (data 725) and a final radius of 627 µm (data 668); the two-branch model gives 715 and 668. The conclusion holds for Rc from 505 to 525 µm and for fast branches scaled by 0.5 to 1.5. The plateau is set by the slow branches, so no fast-branch values restore it.

**Literature.** None needed.

**Alternatives.** A refit of branches 1-2 cannot move the late plateau: a static balance at 515 µm pre-nucleation radius gives 627 µm with no fast-branch values at all. It would reach 668 µm if the stress-free reference radius were about 723 µm, with slow creep afterwards; but the low-speed camera reads 668 µm after the pop (Fig. 1E), long after the slowest branch (about 0.9 s) has relaxed. Different specimen moduli would need slow branches near zero.

**Standard practice.** P-9, P-10, P-20. The Discussion says combination 'does not automatically ensure' reproduction and suggests forward simulation; the abstract's conclusion does not carry that limit.

**Strongest reading.** Two descriptions, each tied to its own experiment; the published combined model does not describe the transient data.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1F; SI Eqs. 29-42; Table 2; Discussion p. 11-12
- **Would settle it:** Refit the transients with branches 3-5 fixed, and show all curves against both data sets.
- **Summary:** The published five-branch model misses the measured 10:1 cavity radius it was partly fitted to, by about 40 µm at late times.

### E-06: stiffening of compliant formulations

**Claim (verbatim).** "This difference is particularly pronounced for the 17.5:1 and 25:1 PDMS formulations, which exhibit lower equilibrium moduli but substantially greater predicted frequency-dependent stiffening" (Results, p. 10)

**Internal evidence.** Rests on G1, G2 of 2 to 17 MPa for 17.5:1 and 25:1, with scatter as large as the values, τ mostly below 1 µs (D-04), from the closure of D-03. The plateau above 10^7 rad/s is far above any rate reached.

**Literature.** Varner and Cohen find Sylgard 184 modulus falls as the base ratio rises [C-008]; that is for low-rate data and neither confirms nor excludes a reversal at high rate.

**Alternatives.** Creasing, the closure, and non-identifiability each produce large apparent moduli in the most collapsed cavities.

**Standard practice.** P-11, P-17. The paper notes the variability but draws the conclusion.

**Strongest reading.** Not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Table 2; SI Eqs. 40-42; Fig. 4C
- **Would settle it:** Independent data above 10^5 rad/s, or identifiable fits with a physical closure.
- **Summary:** The predicted stiffening comes from unresolved parameters fitted with an unphysical closure.

### E-07: viscosity tail

**Check.** Follows from Eqs. 1-3: G' tends to a constant and G'' to zero, so |η*| goes as 1/ω. A property of the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebraic property of the model.

### E-08: fast times beyond master curves

**Check.** Master curves end near 10^4 rad/s; 1/τ for the fast branches is 5×10^4 to 3×10^6 rad/s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Table 2 and SI Fig. 9.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
