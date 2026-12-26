# Group E: high-power depolarization

### E-01: build-up of polarization

**Check.** Fig. 2c (0–0.25 T) shows ρ0 rising to about 0.9–0.97 inside the bistable range. It starts near 0.1–0.2, not zero, and the maximum falls with field (about 0.75 at 1 T, 0.55 at 1.25 T).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** the polarimeter noise floor, and wording limited to low field
- **Summary:** holds at low field, apart from the non-zero starting value

### E-02: precession, limit cycles and switching in the condensate

**Claim (verbatim).** "At higher condensate populations, the spin no longer remains at a fixed point but follows complex precessional trajectories on the Poincaré sphere, including circulation along limit cycles and noise induced switching" (p. 3)

**Internal evidence.** Stated in the experimental section as what the condensate does. All measurements are integrals over 1 ms shots; the trajectories in Fig. 4c–e are simulations.

**Literature.** Spin flips in such condensates have been resolved in time [C-002], which supports switching as a possibility in a similar device, not limit cycles in this one.

**Alternatives.** Loss of time-integrated polarization from incoherent or multimode emission, spatial averaging of different polarizations, or heating during the 1 ms pulse. None is tested (P-8).

**Standard practice.** Time-resolved polarization or polarization correlations.

**Defence.** The sentence points to "the theoretical analysis below" and the abstract says a model "relates" the loss to fluctuations; the sentence itself and the summary still state the dynamics as fact.

**Strongest reading.** A model with these dynamics gives a fall of time-averaged polarization like that observed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results p. 3, Fig. 4; C-002
- **Would settle it:** time-resolved Stokes traces or g2 cross-polarization correlations at high power
- **Summary:** model trajectories are stated as observed behaviour

### E-03: bimodality vanishes and polarization falls at high power

**Check.** Fig. 2b,c shows the two branches ending at higher power with ρ0 falling (to about 0.1 at 0 T), and Fig. 1e agrees. At 0.75–1.25 T the surviving single branch has ρc ≈ +0.4 to +0.8 and ρ0 recovers toward 0.5, so depolarization is strong mainly at low field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** shown directly, most strongly at low field

### E-04: temporal averaging as the cause of the lower ρ0

**Claim (verbatim).** "Temporal averaging over changes in the polarization direction within a single shot leads to a reduction in ⟨ρ0⟩." (p. 3)

**Internal evidence.** Averaging a rotating Stokes vector does reduce ρ0; that this is what happens here rests on the model only. The abstract words it more cautiously than this sentence. Fig. 4a also shows points that do not follow the model's signature (E-05).

**Literature.** As E-02.

**Alternatives.** As E-02.

**Standard practice.** As E-02.

**Strongest reading.** Temporal averaging is a possible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Results p. 3, Fig. 4
- **Would settle it:** time-resolved polarization at high power
- **Summary:** cause asserted from a model without a time-resolved test

### E-05: linear polarization vanishes and ρc ≈ ρ0 in the data

**Claim (verbatim).** "the linear polarization degree vanishes under time averaging while ρc ≈ ρ0. This agrees with the data from the pump power sweep" (p. 4)

**Internal evidence.** If linear polarization vanished, high-power points in Fig. 4a would lie on ρc = ±ρ0. The highest-power (red) points sit at ρc ≈ 0.1–0.19 with ρ0 up to about 0.36, well inside the dashed lines, implying a linear component √(ρ0² − ρc²) of up to about 0.3. Fig. 2c at 0 T agrees: at the top ρ0 ≈ 0.19 with ρc ≈ 0.1. The intermediate-power branches are closer to the lines (|ρc|/ρ0 about 0.85–0.9 for ρ0 > 0.4) but still lie inside them, which leaves a linear component of 0.25–0.4. The simulation (Fig. 4b) puts its points on the lines; the experiment does not.

**Defence.** The sentence concerns the limit-cycle regime, not the highest powers. The model has limit cycles at 1.24 Pth, inside the measured range, and the measured points there also keep a linear component.

**Literature.** Not applicable.

**Alternatives.** A polarimeter noise floor or residual instrumental linear polarization could explain the offset; then the data still do not show ρc ≈ ρ0, and the floor would need stating.

**Standard practice.** Sx and Sy shown against power (P-10).

**Strongest reading.** The branches of intermediate power lie near ρc = ±ρ0, mostly the negative one; the highest-power points do not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 2c
- **Would settle it:** Sx, Sy, Sz against power with the noise floor
- **Summary:** highest-power data keep a linear component

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
