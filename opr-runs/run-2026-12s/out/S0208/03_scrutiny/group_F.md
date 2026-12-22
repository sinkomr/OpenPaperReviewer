# Group F

### F-01: Initial AFE-dominated state

**Claim (verbatim).** "The line-profile analysis shows a near-zero SHG intensity across the channel, confirming an initial centrosymmetric antiferroelectric-dominated state." (p. 11, Fig. 5c)

**Internal evidence.** Fig. 5c (log to 1e4) has bright bands at 1e3-1e4 over roughly 40 percent of the flake width, bridging both electrodes; the line profile runs through the dark part (about 5 counts, one 40-count peak).

**Literature.** None.

**Alternatives.** Paraelectric, disordered or cancelled regions are equally dark.

**Standard practice.** Report where spectra were collected and the state of the whole channel (P-5).

**Strongest reading.** At 0 V the probed part of the channel is SHG-dark, beside SHG-active bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** Full-channel maps at each bias.
- **Summary:** The sampled line is dark, but the same map shows strongly SHG-active bands running from contact to contact, and darkness does not confirm AFE.

### F-02: Threshold and unipolar hysteresis

**Check.** Fig. 5e and 5f agree with the description. On the return sweep the signal is still above background at 0 V and reaches it at zero or slightly positive bias. One device; sweep rate, order and repeats are not given (P-15).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e, 5f
- **Summary:** The loops show flat response to 9 V and a negative-bias hysteresis from 11 V, in one device.

### F-03: Critical field of about 20 kV/cm

**Claim (verbatim).** "These results indicate a threshold switching voltage of ~10 V, corresponding to a critical AFE-to-FE field of ~20 kV/cm" (p. 12; abstract; conclusion)

**Internal evidence.** 10 V / 5.0 um = 20 kV/cm; with the bare segment read from Fig. 5c (about 5.5 um), 18 kV/cm. The paper itself proposes that contacts concentrate the field near one electrode, so the local field is unknown. The onset is where signal leaves a noise floor. No current or contact voltage drop is reported.

**Literature.** Ref 40 simulates 0.006-0.01 V/A (600-1000 kV/cm) for a shear-strained monolayer [C-003], 30-50 times higher.

**Alternatives.** Field concentration at a contact, injected charge or ion drift would set an onset voltage unrelated to a bulk critical field.

**Standard practice.** Field distribution measured or modelled, and several gap lengths to test V proportional to L (P-13, P-17). Estimate with assumed P = 0.1-0.3 C/m2 and 85 A^3 per formula unit: P V E at 2e6 V/m = 0.1-0.3 meV per formula unit, against a simulated FE-AFE difference near 2 meV [C-003]. A nearer degeneracy would allow a lower field.

**Strongest reading.** SHG appears in this device above a bias of about 10 V, a nominal 20 kV/cm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e; p. 12; C-003
- **Would settle it:** Onset voltage versus channel length, with Kelvin probe mapping.
- **Summary:** About 10 V over a gap near 5 um is a nominal average field at signal onset, not a measured critical field for a phase transition.

### F-04: Contact asymmetry explains polarity

**Claim (verbatim).** "A likely origin is an asymmetry of the two graphene/NbOCl2 contacts, which concentrates the field near one electrode." (p. 12)

**Internal evidence.** No electrical characterization is shown.

**Literature.** Ref 28 (abstract) reports ion-migration memristive switching along c and no hysteresis along b [C-008].

**Alternatives.** Trapped or injected charge, ion migration, Schottky asymmetry.

**Standard practice.** Swap source and ground; measure I-V (P-20).

**Strongest reading.** A possible explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12
- **Would settle it:** Electrode swap and I-V.
- **Summary:** The explanation is offered without a measurement; the paper calls it likely and the origin unresolved.

### F-05: Reversible field-induced SHG

**Check.** Fig. 5e shows return to the initial level at the end of each cycle. The field value is judged in F-03 and the interpretation in F-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d-f
- **Summary:** The signal appears under negative bias and returns to background within a cycle, in one device.

### F-06: Switching from antiferroelectric to ferroelectric

**Claim (verbatim).** "consistent with switching from the centrosymmetric antiferroelectric state (SHG-silent) to the non-centrosymmetric ferroelectric state (SHG-active)." (abstract; p. 11-12, 12)

**Internal evidence.** Fig. 5e, return sweep: at 0 V the SHG is still above the floor of about 4 counts (about 30-35 counts at |Vmax| 15 V, near maximum; about 7-25 in the other loops) and reaches the floor at or just beyond zero bias. An antiferroelectric returns to its antipolar state on field removal unless its back-switching field is near zero. The claim is worded "consistent with", and p. 12 notes the departure from a double loop and that ion migration is not excluded, but the conclusion also states an "induced AFE-to-FE phase transition" without that hedge. The induced counts (tens) are far below the 1e3-1e4 of native bright bands in Fig. 5c; acquisition settings may differ.

**Literature.** A double polarization loop is the defining signature [C-001]. Ref 40 predicts a double loop with small hysteresis for strained monolayers [C-003].

**Alternatives.** Field-induced SHG (EFISH) from trapped or injected charge that persists at 0 V; ion migration (ref 28 sees none along b in its devices, which weighs somewhat against it [C-008]); growth of residual ferroelectric domains from the bright bands. None is tested.

**Standard practice.** Electrical P-E or displacement current, both polarities and swapped electrodes, sweep-rate dependence, Raman P1 under bias (P-18, P-20).

**Strongest reading.** A hysteretic, unipolar, reversible SHG response under bias (F-05).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-10
- **Basis:** paper: Fig. 5e, 5c; C-001
- **Would settle it:** Raman P1 under bias and after return to 0 V, with swapped electrodes and measured current.
- **Summary:** The induced signal is still present at zero bias and appears for one polarity only, unlike a double loop, and charge-driven alternatives are not excluded.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02
- Registry changes made in this phase: F-05 split into F-05 (response) and F-06 (interpretation)
