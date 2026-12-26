# Group C: field dependence and memory

### C-01: FMR anticrossing

**Check.** Features appear where a Kittel curve crosses the mode, and move to higher field for the 6.5 GHz resonator (Figs. 3, S2), as expected for FMR. The paper words it as "presumably".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Field scaling with frequency supports the assignment.

### C-02: Features at ±20 mT for 7 GHz design

**Check.** Fig. S2a,b place the lines and frequency peaks near ±27 mT, and the Kittel formula with the paper's values gives about 29 mT for 6.5 GHz. The supplement repeats ±20 mT.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Would settle it:** state the field read from the data.
- **Summary:** The figure shows about 27 mT, not 20 mT.

### C-03: Meff matches standard Co value

**Claim (verbatim).** "The obtained numerical value of the magnetization is consistent with the standard value for cobalt thin films [45]." (p. 4)

**Internal evidence.** µ0Meff = 1.8 T comes from fixing γ = 28 GHz/T, and is about the bulk Co saturation magnetization.

**Literature.** For 1.5-2.5 nm sputtered Co the cited work gives µ0Meff of about 1.1-1.35 T and g ≈ 2.36 [C-002]. With γ = 33 GHz/T, the 4.69 GHz crossing at 15.4 mT gives µ0Meff ≈ 1.3 T (reviewer's calculation).

**Alternatives.** The 1.8 T compensates the low γ. The neighbours in [45] are Cu, not Nb.

**Standard practice.** Fit γ and Meff with their correlation stated (P-20).

**Strongest reading.** The crossing fields fit a Kittel law with plausible Co parameters if g is above 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-002
- **Would settle it:** broadband FMR on a co-deposited film.
- **Summary:** The cited source does not give 1.8 T at these thicknesses.

### C-04: Jump consistent with thin-layer reversal

**Claim (verbatim).** "Both the switching field and the hysteretic behavior are consistent with the magnetization reversal of the thinner cobalt layer." (p. 4)

**Internal evidence.** The sweep-direction dependence at ±2.5 mT (Fig. 3c, about 0.7 MHz) fits this. The alternating-pulse run fits only in part: the 0.7 MHz jump between 2.5 and 3 mT appears after negative pulses as well as positive ones, although a negative 3 mT pulse should return a reversed thin layer to parallel (Fig. 5a). A polarity-dependent part of about 0.3 MHz remains.

**Literature.** The field scale matches the antiparallel window in similar stacks [C-001].

**Alternatives.** Irreversible domain nucleation beginning near 2.5 mT.

**Standard practice.** Minor-loop magnetometry (P-18).

**Strongest reading.** The field-sweep feature is compatible with thin-layer reversal; the pulse data show that most of the jump does not toggle back as a simple two-state layer would.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 5a
- **Would settle it:** repeated ±3 mT toggling with zero-field readout.
- **Summary:** Sweep hysteresis agrees; alternating pulses do not.

### C-05: AP state 4 MHz above P

**Claim (verbatim).** "In the antiparallel state, fres is 4 MHz higher than in the parallel state." (p. 4)

**Internal evidence.** The two zero-field curves of Fig. 4a have minima at 4.6943 and 4.6973 GHz, about 2.9 MHz apart. Figs. 4b, 6a and 7a give about 3.6-3.7 MHz for comparable states. The "antiparallel" state is the one after 30 mT, which p. 5 describes as containing domain states.

**Literature.** See C-001.

**Alternatives.** A domain state.

**Standard practice.** Quote the value from the data shown, with repeatability (P-3, P-18).

**Strongest reading.** The state after 30 mT is 3-4 MHz above the state after -80 mT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, p. 5
- **Would settle it:** magnetometry of the 30 mT remanent state and repeated readings.
- **Summary:** The shift is 3-4 MHz and the state is not shown to be antiparallel.

### C-06: Saturation above 80 mT

**Check.** Fig. 4b returns to about 4.6908 GHz on both sides beyond 80 mT. This is the 4.7 GHz resonator only; the 6.5 GHz one is still 4.5 MHz high at 80 mT (Fig. 7a), where its data end.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds for the resonator of Fig. 4.

### C-07: Domain states explain the gradual rise

**Claim (verbatim).** "We attribute this gradual increase to the formation of magnetic domain states in one of the ferromagnetic layers." (p. 5)

**Internal evidence.** Growth that ignores pulse polarity (Fig. 5a) is what demagnetization into domains would give, and the text is frank that it is an interpretation. No magnetometry or imaging shows domains, or which layer. The offered check, build-up over many pulses, is consistent with other irreversible processes too.

**Literature.** Polydomain states occur in similar Nb/Co stacks, where their stray fields also create vortices [C-001].

**Alternatives.** Stray-field vortices; non-collinear remanent alignment.

**Standard practice.** MFM, magnetometry or neutron reflectometry (P-18).

**Strongest reading.** An irreversible magnetic state, probably non-uniform, is responsible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 5; C-001
- **Would settle it:** magnetometry or MFM after the same pulse train.
- **Summary:** Domains are plausible but not observed.

### C-08: No effect below 1.5 mT

**Check.** Fig. 5a rises from 4.69095 GHz (0.5 mT) to about 4.6911 (1 mT) and 4.6914 (1.5 mT): about 0.2 MHz strictly below 1.5 mT and 0.5 MHz up to it. That is small beside the 4 MHz total, so "negligible" holds in that sense, but it is not small beside the 0.5 MHz assigned to the thin layer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** repeatability of the zero-field reading.
- **Summary:** Changes below 1.5 mT are small beside 4 MHz but not zero.

### C-09: 0.5 MHz offset from the thin layer

**Claim (verbatim).** "the ∼ 0.5 MHz offset between the two curves is attributed to the contribution of the thin-layer magnetization reversal" (p. 5)

**Internal evidence.** The red-blue offset in Fig. 5a is about 0.25-0.3 MHz from 5 to 20 mT (pixel reading). Near 3 mT single pairs give about 0.1 MHz, but the common rise is steep there; averaging the offsets to the neighbouring points gives about 0.3 MHz again. The 0.7 MHz jump named in the caption occurs in both polarities, so it is not this offset.

**Alternatives.** The offset could include drift between successive readings.

**Standard practice.** Error bars or repeated runs (P-3).

**Strongest reading.** A polarity-dependent part of about 0.3 MHz exists.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** the difference record with repeatability.
- **Summary:** The plotted offset is about 0.3 MHz, not 0.5 MHz.

### C-12: 4 MHz from domain formation

**Claim (verbatim).** "while the contribution from the formation of the domain structure is larger, amounting to ∼ 4 MHz." (p. 5)

**Internal evidence.** The rise common to both polarities is about 3.8 MHz (Fig. 5a). That it comes from domains is not observed (C-07).

**Literature.** Polydomain states occur in similar stacks [C-001].

**Alternatives.** Other irreversible states, stray-field vortices.

**Standard practice.** Magnetometry or imaging (P-18).

**Strongest reading.** About 3.8 MHz of the change does not depend on pulse polarity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-001
- **Would settle it:** magnetometry or MFM after the same pulse train.
- **Summary:** The size of the polarity-independent part holds; its domain origin is not observed.

### C-10: Memory up to Tc

**Check.** Fig. 6 shows the two states apart from 2.5 to about 4.15 K, against the quoted Tc of 5.55 K; the narrower statement holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6, p. 3
- **Would settle it:** data up to Tc, or "up to 4.15 K".
- **Summary:** Shown from 2.5 to 4.15 K only, not up to Tc.

### C-11: AP higher in f and Q

**Check.** In Fig. 6 the state labelled AP lies above P in fres and Qi at every measured temperature, 2.5 to 4.15 K. The label itself is treated under C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True over the measured range.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: C-05 and C-07 marked non-headline (they restate or explain A-02); C-09 split into C-09 and C-12 in Phase 7
