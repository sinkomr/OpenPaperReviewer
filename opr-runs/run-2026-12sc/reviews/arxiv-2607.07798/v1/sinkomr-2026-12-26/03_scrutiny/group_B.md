# Group B: Isolating the coupling in spectroscopy

### B-01: Capacitive drive signal vanishes at frustration

**Check.** Enlarged at 600 dpi: in Fig. 2e the line is missing in one flux column at 0.500; in Fig. 2b a wider pale band (higher power) sits at the same place.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b,e
- **Summary:** A gap at half flux is visible in both capacitive-drive panels.

### B-02: Gate drive signal survives at half flux

**Claim (verbatim).** "we can detect a signal even at exactly half a flux quantum (red circle in Fig. 2c)."

**Internal evidence.** Fig. 2c shows a weaker but continuous band through 0.500. Fig. 2d gives the independent check: at 0.500 the gate-line |S21| rises from about -37.9 dB to -35.9 dB over -36 to -15 dBm, while the drive-line value stays near -38 dB (rising about 0.2 dB at the top).

**Literature.** None needed.

**Alternatives.** Power broadening of neighbouring-flux signal into the centre column: excluded by the drive-line data at the same powers, which show the gap.

**Standard practice.** Single scan, no repeat (P-1); the contrast between lines is large compared with point scatter (about 0.1-0.2 dB).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d
- **Summary:** The band continues through half flux and grows with gate power while the drive-line signal stays near baseline.

### B-03: Signal is due to flux-charge coupling alone

**Claim (verbatim).** "This is the signature of transition between states of the same parity through solely flux-charge coupling."

**Internal evidence.** Selection rule (A-05), capacitive null (B-01), gate-line signal (B-02), and loss of the signal at a second working point (B-05).

**Literature.** Parity rule at the fluxonium sweet spot [C-008].

**Alternatives.** (i) Parasitic capacitive drive: odd, forbidden. (ii) Ac flux from gate-line current: couples to phi, odd, forbidden. (iii) Flux offset from half flux: would also show in the drive-line data taken at matched power. (iv) Two-photon or ladder processes: the drive is at f02, not resonant with f01 (about 0.74 GHz) or f12, and the drive line would show them too. (v) Higher junction harmonics cos(2 phi): also even and also gate modulated, so they change the form of the operator, not the conclusion that the gate acts on the junction energy.

**Standard practice.** Met (P-6).

**Strongest reading.** As written, with "cos phi" understood as the leading term of a gate-modulated current-phase relation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b-f; C-008
- **Summary:** Parity excludes capacitive and flux drives at half flux, and the drive-line control shows the null.

### B-04: Parity selection isolates the coupling

**Claim (verbatim).** "we isolate the flux-charge coupling from other parasitic capacitive contributions"

**Internal evidence.** Three kinds of drive-line null (spectroscopy at two working points, the ChIVE point, and pulsed Rabi) against gate-line signals.

**Literature.** [C-008] for the rule.

**Alternatives.** The isolation is by symmetry and holds only at exact half flux. Away from it the parasitic term dominates the gate response (B-05, D-03). The paper says so.

**Standard practice.** Met (P-6).

**Strongest reading.** As written, at half flux.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3c,f, 4a,b
- **Summary:** At exact half flux the parasitic capacitive part cannot drive the transition.

### B-05: Flat working point suppresses the coupling

**Claim (verbatim).** "where the junction energy depends less on the gate voltage (∂EJ /∂VG ≈ 0), the spectroscopy signal at frustration fades out because the flux-charge interaction is suppressed"

**Internal evidence.** Fig. 2f shows a one-column gap at 0.500, like the capacitive panel 2e. The small dEJ/dVG is read from the flatness of f02 against VG at 0.48 flux (Fig. 2a). No zero-flux f01 map is shown for this gate range, and C-06 shows that a flat f02 can occur with dEJ/dVG far from zero.

**Alternatives.** A flat f02 from df02/dEJ = 0 would not suppress the gate-driven signal, so the observed gap argues against it. That argument uses the mechanism being tested.

**Standard practice.** An f01(zero flux) sweep over 0.70-0.80 V would fix EJ(VG) independently (P-3).

**Strongest reading.** At the flat-f02 point the gate-line signal vanishes at half flux, consistent with a small dEJ/dVG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,f
- **Would settle it:** f01 at zero flux versus VG over the Fig. 2a window.
- **Summary:** The signal gap at the flat point is real; that dEJ/dVG is near zero there is inferred, not measured.

### B-06: Power dependence differs only at frustration

**Check.** Fig. 2d as described. The two 0.48-flux curves coincide over 35 dB of source power, so the total effective drive per unit source power is similar for the two lines there. For the gate line that total includes both the n and cos phi terms (used in D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Curves coincide at 0.48 flux and separate completely at 0.5.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
