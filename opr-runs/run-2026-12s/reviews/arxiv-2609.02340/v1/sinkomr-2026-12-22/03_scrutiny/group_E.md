# Group E: the spectral model

### E-01: calculated potential depth

**Claim (verbatim).** "The resulting potential with ∼450 meV depth is shown in Fig. 3b and features two local minima" (p. 4)

**Internal evidence.** Fig. 3b, c show about 0.46 eV with two minima. Inputs (strain per registry, deformation potentials) come from ref. 46 [C-008].

**Literature.** Ref. 4, cited in the paper, reports a local band-gap modulation of about 0.15 eV measured on rotationally aligned MoS2/WSe2 [C-001]. Ref. 15 gives an upper bound of 200 meV for the trap in this system [C-002].

**Alternatives.** Exciton binding-energy variation across the cell and lattice reconstruction can change the depth.

**Standard practice.** Compare with measured values (P-14).

**Strongest reading.** The calculation with these inputs gives about 450 meV and two minima.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-001; C-002
- **Would settle it:** a comparison of the calculated depth with scanning-tunnelling gap maps and an explanation of the factor of two to three.
- **Summary:** A model result, two to three times larger than values in the paper's own cited sources.

### E-02: model describes the measured energies

**Claim (verbatim).** "theoretical model that describes the observed moiré IX energies" (p. 2)

**Internal evidence.** The six lowest calculated levels (Fig. 3d, 3e) are at about 0.065, 0.084, 0.113, 0.122, 0.131 and 0.150 eV: spacings 20, 28, 10, 9 and 19 meV. The fitted R-type resonances (Fig. 1e) are at about 0.935, 0.968, 0.994, 1.024, 1.063 and 1.097 eV: spacings 33, 26, 30, 39 and 34 meV (reading ± 3 meV). With a free offset the three lowest levels fall within about 10 meV of X1 to X3. Taken in order, E4 to E6 miss X4 to X6 by tens of meV. Fig. 3 shows higher levels that could be assigned instead, but the paper gives no assignment or selection rule, and Fig. 3f has no feature at the X4 position.

**Literature.** Not needed.

**Alternatives.** An assignment that skips dark or weak levels could match more resonances; with many levels in the window such a match would test little.

**Standard practice.** A table of calculated against measured energies (P-27).

**Strongest reading.** After an overall offset, the three lowest calculated levels lie within about 10 meV of the fitted X1 to X3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; Fig. 3e, 3f
- **Would settle it:** a level-by-level assignment with oscillator strengths.
- **Summary:** Only the lowest three levels match, after a free offset; no assignment covers the higher resonances.

### E-03: phonon bottleneck at E3

**Claim (verbatim).** "excitons predominantly accumulate on an intermediate level (E3 in Fig. 3d) where phonon-assisted relaxation to lower-energy states is blocked by this bottleneck." (p. 4)

**Internal evidence.** Fig. 3e shows the model population peaking at E3. The bottleneck depends on the phonon density of states and its cut-off ΔE_phonon, neither given in the main text; Fig. 3d draws 19 meV transitions as allowed and 28 meV as blocked, so the outcome hinges on where the cut-off lies. Coupling g, decay rates and pump vector are also only in Supplementary Section VIII.

**Literature.** Ref. 15 reports cascade transitions between moiré levels [C-002].

**Alternatives.** State-dependent radiative rates and degeneracy (C-04).

**Standard practice.** Parameters stated and their effect on the result shown (P-2, P-27).

**Strongest reading.** A rate model with a suitable cut-off can place the population maximum at an intermediate level.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d, 3e; p. 4
- **Would settle it:** Supplementary Section VIII and the result as a function of the cut-off.
- **Summary:** The bottleneck depends on an unstated cut-off given only in unsupplied material.

### E-04: model captures all features

**Claim (verbatim).** "We provide a theoretical model that captures all experimentally observed features, including the unconventional spectral shape of the moiré exciton emission." (Abstract)

**Internal evidence.** Fig. 3f has a dominant intermediate maximum resembling Fig. 1e, with γ = 40 meV chosen to fit and an overall energy offset applied. It matches level energies only for the lowest resonances (E-02), its stated equations are linear in pump power (E-05), it is computed only for R-type although the power data are H-type, and its strain version is assembled from two contributions whose mapping to indentation is set by hand (F-06).

**Literature.** Not needed.

**Alternatives.** Other choices of cut-off, degeneracy and radiative rates could give a similar envelope.

**Standard practice.** Independent predictions, not parameters tuned to each feature (P-27).

**Strongest reading.** With chosen parameters the model gives an R-type envelope with a dominant intermediate peak.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e, 3e, 3f, 4b; Eq. 3
- **Would settle it:** a model with stated parameters that predicts energies and power dependence.
- **Summary:** The model reproduces a qualitative envelope, not all observed features.

### E-05: model accounts for power dependence

**Claim (verbatim).** "The same underlying population dynamics accounts for the power-dependent energy shift of moiré exciton peaks in the PL spectrum." (p. 5)

**Internal evidence.** Eq. 3 is linear: the unknowns n_i appear to first order, with rates independent of n and the pump entering only as P_i, so scaling the pump scales every population. As written it gives no saturation, no change of peak ratios and no shift with power. The authors' reply is p. 6: saturation follows from finite occupancy of the levels and phase-space filling, on top of preferential filling of X3. That is a verbal argument; no blocking or interaction term appears in the equations and no power series is calculated.

**Literature.** Not needed.

**Alternatives.** A non-linear version may exist in Supplementary Section VIII, which was not supplied; the main text defines the system as linear.

**Standard practice.** Calculated power series compared with Fig. 2 (P-27).

**Strongest reading.** A qualitative argument links preferential filling of one level to earlier saturation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 3, p. 4; p. 5
- **Would settle it:** a model with blocking and interaction terms, run against the power series.
- **Summary:** The shift and saturation are argued in words; the stated linear rate equations cannot produce them and no power series is calculated.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-03, E-05
- Registry changes made in this phase: none
