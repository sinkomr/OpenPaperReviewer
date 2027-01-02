# Group E: mechanism

### E-01: SOC is the dominant mechanism

**Claim (verbatim).** "Proximity-induced SOC is likely the dominant mechanism by which WSe2 modifies the magnetic properties and gate-induced switching in tMBG." (p. 5; abstract "We attribute this effect to...")

**Internal evidence.** SOC is detected (A-01). The link to switching is a model: Ising SOC locks spin to valley so spin moment enters the competition. SOC strength is not varied systematically, and no calculation compares with and without SOC (E-03).

**Literature.** Ising SOC proximity is established [C-007]. Theory for tMBG finds small SOC changes the spin character of correlated states [C-009].

**Alternatives.** Twist angle and hetero-strain, which control ν = 3 switching in pristine tMBG [C-005]; substrate-induced changes of disorder or band structure. Nothing excludes the first two.

**Standard practice.** A causal attribution needs a knob on the cause (in-plane field, WSe2 angle, WSe2 on the monolayer side) (P-5).

**Strongest reading.** SOC is a plausible contributor, consistent with the WSe2 devices' behaviour.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: p. 5, SI sec. III; C-005
- **Would settle it:** A device with WSe2 on the monolayer side (weak SOC in the conduction band), or an in-plane-field or spin-resolving test, at matched θ.
- **Summary:** SOC is present, but its role in the switching is argued by a model that other causes are not excluded against.

### E-02: SOC removes the ν = 3 reversal

**Claim (verbatim).** "The magnetization reversal point at ν = 3 in tMBG devices (f) is removed by spin-valley locking induced by Ising SOC (g)." (Fig. 2 caption)

**Internal evidence.** Fig. 2f,g are schematics. The SI calculates only 1 < ν < 2; there is no magnetization calculation at ν = 3. Whether a 1 μB spin term cancels the orbital sign change across the gap depends on the orbital magnetization values, which are not given for ν = 3. The sign λI > 0 is, in the SI's words, "a non-trivial assumption".

**Literature.** The gap jump of orbital magnetization is CE_gap e/(2πħ) [C-006]; whether it changes sign is parameter dependent.

**Alternatives.** As E-01.

**Authors' reply.** The main text calls Fig. 2f,g a "possible scenario" and a "simple model" (p. 5), a stated caveat. The caption and the abstract's "establish" go further than that caveat, so the finding stays Major.

**Standard practice.** Compute M(μ) across the ν = 3 gap with and without the spin term (P-11).

**Strongest reading.** SOC could remove the reversal for one sign of λI and a suitable orbital magnetization.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f,g; SI sec. III
- **Would settle it:** Hartree-Fock orbital magnetization across the ν = 3 gap at the experimental D.
- **Summary:** Only a schematic supports the removal of the ν = 3 reversal.

### E-03: calculations support the scenario

**Claim (verbatim).** "We perform microscopic magnetization calculations to support this scenario (SI)." (p. 5)

**Internal evidence.** In Fig. S3, M_orb^K − |M_spin| changes sign at 1 < ν < 2 in all seven curves, so a reversal with SOC is reproduced. But M_orb^K alone also becomes negative in all seven. Without SOC both competing states keep the same spin, and by the paper's own argument (p. 5) reversal occurs when M_orb^K changes sign. Interpolating the plotted points (my reading, ±0.03 μB):

| θ, ΔV (meV) | M_orb = 0 (no SOC) at ν | M_orb = 2−ν (SOC) at ν |
|---|---|---|
| 1.23°, 40 | 1.44 | 1.26 |
| 1.23°, 50 | 1.70 (marginal) | 1.59 (marginal) |
| 1.23°, 60 | 1.72 | 1.58 |
| 1.23°, 70 | 1.58 | 1.52 |
| 1.37°, 60 / 65 / 70 | 1.51 / 1.47 / 1.42 | 1.44 / 1.35 / 1.32 |

So, if the plotted M_orb also holds without SOC, the model shifts the reversal down by 0.06-0.18 in ν; it does not create it. The SI does not state the λI used for Fig. S3; the paper expects WSe2 to change M_orb only slightly otherwise. The paper's own formula ΔV = 2Dd/ε with ε = 4 gives about 79 meV at D = 0.47 V/nm, above the 1.23° scan; ε is stated to be poorly known.

**Literature.** Not needed.

**Alternatives.** The HF ground state without SOC might differ (spin or intervalley order); no such calculation is shown.

**Standard practice.** A no-SOC control calculation (P-11).

**Authors' reply.** With the spin term the crossings (ν ≈ 1.26-1.59) move toward the observed ν ≈ 1.25, and the text says SOC makes reversal "easier to stabilize". That supports a contribution, not the absence of a reversal without SOC.

**Strongest reading.** The model allows a metallic reversal with or without SOC, at somewhat lower filling with it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; p. 5
- **Would settle it:** HF at λI = 0 showing the ground state and reversal condition in pristine tMBG.
- **Summary:** The plotted orbital moment changes sign even without the spin term, so the calculation does not explain why pristine tMBG lacks the reversal.

### E-04: spin polarization with Rashba SOC

**Check.** Fig. S1 shows the band structure with λI = 4 meV with and without λR = 10 meV as nearly identical, with out-of-plane spin locked to valley.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The single-particle calculation shows it for the stated parameters.

### E-05: SOC sign and magnitude tunable by alignment

**Claim (verbatim).** "The magnitude and sign of proximity-induced SOC can be tuned by the rotational alignment between graphene and the TMD [51]." (p. 5)

**Internal evidence.** No WSe2 angle is reported for any device.

**Literature.** [51] measures the twist dependence of |λI| in BLG-WSe2 and notes that its quantum-oscillation method is insensitive to the sign [C-007]; it discusses cancellation of opposite-sign contributions near 30° theoretically.

**Alternatives.** Not applicable.

**Standard practice.** Cite a sign measurement or theory for the sign.

**Strongest reading.** Magnitude tuning is measured; sign tuning is a theoretical expectation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** A sign-sensitive measurement of λI against angle.
- **Summary:** The cited work measures magnitude, not sign.

### E-06: a new way to engineer switchable states

**Claim (verbatim).** "Our findings establish proximity-induced SOC as a new way to engineer magnetic properties and switchable magnetic states in graphene-based systems." (abstract)

**Internal evidence.** Rests on D-05 and E-01. No SOC parameter is tuned and its effect followed.

**Literature.** SOC-stabilized magnetism in graphene moiré [C-009] and QAH in SOC-proximitized rhombohedral graphene [C-008] precede it; the paper cites the former kind of work but not [C-008].

**Alternatives.** As E-01.

**Standard practice.** A design rule needs controlled variation and prediction (P-5).

**Strongest reading.** WSe2 devices show switching behaviour different from that reported without WSe2, plausibly through SOC.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05, E-01
- **Basis:** paper: abstract; p. 5
- **Would settle it:** Switching tracked against measured SOC strength or sign at fixed θ.
- **Summary:** An encouraging correlation, not yet an established engineering principle.

## Group E summary
- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: E-02 text changed to the Fig. 2 caption sentence
