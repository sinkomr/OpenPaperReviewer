### A-01: Adiabatic path in the model

**Check.** Fig. 1D shows the |1,0⟩ branch continuously connected to |0,L⟩ and separated from its neighbours. It is a statement about the simulated spectrum, which Fig. S1B compares with spectroscopy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1D, Fig. S1B
- **Summary:** The model spectrum shows the stated connection.

### A-02: Model matches spectroscopy

**Check.** The dashed model energies in Fig. S1B follow the measured lines over α from -0.8 to 0.8 Φ0. The fit parameters are not listed, so the match cannot be repeated (P-6), and the text calls 1% junction asymmetry an input.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1B
- **Summary:** The overlay shows the model reproducing the measured spectrum.

### A-03: Swap anticrossing size

**Check.** Fig. 1D, read at 600 dpi, gives a branch splitting of about 3.1 ± 0.5 GHz at the arrow marked 'swap gap' (α ≈ 0.61 Φ0), not 1-2 GHz. The adiabatic exchange of character is what the model shows. If the text means the coupling g rather than the splitting 2g, the two agree; the paper should say which.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1D, p. 2
- **Would settle it:** A stated value of the fitted coupling.
- **Summary:** The quoted size disagrees with the plotted splitting by about a factor of two unless it means half of it.

### A-04: Width of the Δ window and flux-drift robustness

**Check.** In Fig. 2B the |1⟩ curve is above 0.95 from about 0.6 to 8.3 mΦ0, while the |0⟩ curve drops below 0.01 only above about 3.5 mΦ0, so both states are read to about 1% over roughly 5 mΦ0, half the quoted ∼10 mΦ0 (which matches the MRT window of Fig. S2A, about 12 mΦ0). A window of a few mΦ0 is still wide for a static flux bias. No drift record is shown (P-4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, Fig. S2A
- **Would settle it:** SPAM error against Δ on a log scale, and a repeat over days.
- **Summary:** The window is wide, but the part with about 1% error is near 5 mΦ0, not 10.

### A-05: Idle hybridization is harmless

**Check.** Calculation (two-mode dispersive estimate; assumes the FQ Q of about 2×10^5 from Appendix C holds at the idle frequency). With f_FQ ≈ 18.5 GHz, f_CQ ≈ 6.8 GHz, detuning 11.7 GHz: FQ T1 = Q/(2π f) ≈ 1.7 µs. For g = 1.5 GHz (Fig. 1D) the FQ participation (g/detuning)^2 ≈ 0.016 gives a Purcell limit T1 ≈ 110 µs; for g = 0.75 GHz (text) ≈ 420 µs. Against the measured CQ T1 = 50 µs that is roughly 10-50% of the total decay rate. The detuning reduces the loss; 'any' is not shown (P-4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1D, Appendix C, Fig. S2
- **Would settle it:** CQ T1 on nominally identical devices with and without the FQ.
- **Summary:** Detuning limits the loss to the FQ but an estimate does not make it negligible.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: splits or merges, or none: none
