# Phase 3: Group A

### A-01: Moiré density and twist angle

**Check.** theta = a*sqrt(sqrt(3)*nM/2) with nM = 5.85e16 m^-2 and a = 0.352 nm gives 4.54°. The -1, -2/3 and -1/2 peaks are mutually consistent and the C = 1 fan at nu = -1 has the slope this density predicts. No uncertainty on nM or theta is quoted (P-3); no conclusion depends on the second decimal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods; ED Fig. 3
- **Summary:** Density from commensurate resistance peaks; the angle recomputes to 4.54°.

### A-02: Continuum-model parameters attributed to Ref [4]

**Claim (verbatim).** "We take the model parameters 𝑎 = 3.52 Å, 𝑚∗ = 0.62 𝑚- , 𝑉 = 11.2 meV, 𝜓 = 91.0∘ , 𝑤 = 11.3 meV from Ref[4]" (Methods)

**Internal evidence.** Asserted by citation.

**Literature.** Reddy et al. Table I (arXiv v3) gives phi = -91°, V = 11.2 meV, w = -13.3 meV, m = 0.62, a0 = 3.52 Å [C-003]. The signs can be absorbed by layer and gauge conventions; the magnitude of w cannot.

**Alternatives.** A typographical slip in the text, or a calculation run with 11.3 meV. Recalculating the first band from Eq. (1) at 4.54° gives a bandwidth of 32.9 meV (w = 11.3) and 33.1 meV (w = 13.3), both matching the quoted 33 meV. The Uz = 0 van Hove filling is -0.80 and -0.75; Fig. 1b reads -0.78, so the figure does not decide which was used.

**Standard practice.** Parameters should match the cited source or the change be stated (P-19).

**Strongest reading.** The parameters are those of Ref [4] except w, which differs by 2 meV with little effect on the single-particle bandwidth.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods; C-003
- **Would settle it:** The value of w in the code used for Fig. 1b and Fig. 3g-i.
- **Summary:** Ref [4] tabulates w = -13.3 meV, not 11.3 meV.

### A-03: Rxx and Rxy of device D1

**Claim (verbatim).** "Figures 1c and 1d show the longitudinal resistance Rxx and the Hall resistance Rxy of device D1" (p. 3)

**Internal evidence.** ED Fig. 2b: current enters at contact 21 and leaves at contact 2; the only voltmeter is between contacts 1 and 3, on either side of the drain, and is labelled Vxx,xy. No other voltage pair is drawn. The text says maps are symmetrized (Rxx) and antisymmetrized (Rxy) at ±10 mT.

**Literature.** No outside source needed.

**Alternatives.** If this is the only pair, "Rxx" and "Rxy" are the field-even and field-odd parts of one signal. For a fully quantized chiral state this still gives Rxy = h/(C e^2) and Rxx = 0, because one probe sits at source and the other at drain potential. For dissipative states (nu = -1/2 at zero field, activation data, the 4 T state near -2/3) the two parts are not the sheet resistances rho_xx and rho_xy, and the mixing depends on geometry. Separate pairs may have been used and not drawn.

**Standard practice.** Rxx and Rxy from separate, appropriately placed pairs, or a statement of the mixing and a second configuration (P-17).

**Strongest reading.** The field-odd and field-even parts of V13/I; quantized values are meaningful, non-quantized magnitudes are not established as longitudinal and Hall resistances.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 2b
- **Would settle it:** A statement of the probes used for each figure, and one repeat with a standard Hall-bar pair.
- **Summary:** The wiring shows one voltage pair straddling the drain, labelled as both Rxx and Rxy.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (B-08, C-04)
- Registry changes made in this phase: A-03 added in this phase
