# Group E: Layer polarizability scheme

### E-01: The double-resonator scheme

**Claim (verbatim).** "we propose an advanced, multiplexed double-resonator readout scheme capable of simultaneously measuring top and bottom gate capacitances to extract the layer polarizability of the system." (Abstract; Sec. VI)

**Internal evidence.** Fig. 5a shows two resonators on the two gates; Eqs. 5-6 give CdT, CdB and Π in the same network as Eq. 4; SM Table S1 gives circuit values for a second resonator (Cc2 = 1 pF, L2 = 108 nH, Cp2 = 780 fF), which with the first (686 MHz) put the second at about 362 MHz (recomputed from f = 1/(2π sqrt(L2 (Cc2 + Cp2 + CdB))), CdB ≈ 10 fF assumed). SM Fig. S10 shows that each resonator presents ZGND ≲ 200 Ω at the other's resonance. Compared with the gate-capacitance impedances at 686 MHz (21.5 kΩ for 10.81 fF, 26 kΩ for 8.93 fF, 48 kΩ for Cpen = 4.84 fF; calculation), 200 Ω is a 0.4-1% perturbation, a fraction of a percent of a 5-10 fF signal, so the grounding assumption is sound in the lumped model. No measurement of CdB or Π is shown, and the paper says it "proposes" the scheme; the abstract's "capable of" rests on this circuit calculation. The noise on ΔC needed to read Π (which is of order 0.1-0.5, Fig. 5c) is not estimated.

**Literature.** The layer-resolved capacitance comparison of two gates is the approach of C-006 (bridge measurement) and C-001.

**Alternatives.** Not applicable to a proposal; the lateral RC cutoff of B-09 would act on both resonators.

**Standard practice.** A proposal would normally be accompanied by an estimate of the sensitivity; it is not required for the claim as worded (a scheme that is capable in principle).

**Strongest reading.** A two-resonator layout with the shown values can, in the lumped model, read CdT and CdB independently, from which Π follows by Eq. 6; this is a design with circuit calculation, not a demonstrated measurement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, Eq. 5-6, SM Fig. S10, Table S1; C-006
- **Summary:** The scheme is a stated proposal and its independence condition holds in the lumped model; no measurement or sensitivity estimate exists.

### E-02: Outside the gap the polarizability opposes the polarization

**Check.** The relation Π ∝ -P outside the gap comes from the model of C-001, which states that the top-gate capacitance preferentially samples the near layer and that layer population asymmetry shows up in the capacitance asymmetry; Fig. 5c and S11d,a show Π and P with opposite sign. I did not recompute the compressibility matrix; the sign is consistent with the stated physics, and the paper shows its calculation. It is a model result for a clean, zero-disorder bilayer, and the paper itself notes that impurities smooth the transitions (p. 5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A model result consistent with the cited theory; not tested against data.

### E-03: Π ≈ 0 in the charge-neutrality region

**Check.** For CT0 = 10.81 fF and CB0 = 8.93 fF and CBLG0 = 434 fF, Eq. S39 in the gap (ν = 0) gives Π = (8.75 - 10.55)/(8.75 + 10.55) = -0.093 (recomputed). SM p. 20 says Π "takes a finite negative value in the gap" for these gate capacitances (Fig. S11a), and Fig. 5c shows about -0.1 at n ≈ 0, yet the Fig. 5 caption says "In the charge neutrality region Π ≈ 0" with the experimental capacitances. A value of -0.09 on a scale of ±0.5 is small but it is an artefact of unequal gate capacitances, which the SM explains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SM p. 20, Fig. S11a; Fig. 5c
- **Summary:** Π is about -0.09 in the gap for the measured gate capacitances; the caption says about 0.

### E-04: Opens a way to direct charge-flavor measurements

**Check.** "Opens a way" is a hedged statement about future work. What the paper shows is the model Π(n, D) and the condition that the two resonators can be separated. It does not show that Π can be resolved against the noise of this readout, against the RC cutoff of B-09, or against the impurity broadening seen in Fig. 4b. The statement is plausible and untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** An estimate of the capacitance resolution and a measurement of CdB.
- **Summary:** A reasonable prospect resting on calculation, with no sensitivity estimate.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (E-02, E-04, F-01)
- Registry changes made in this phase: none
