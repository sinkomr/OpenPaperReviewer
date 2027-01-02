# Group B: Pumped spectra and dynamics

### B-01: Suppression at resonance

**Check.** Fig. 2(d) shows intensity minima near −0.17 eV on both branches, absent in Fig. 2(a), and a weaker feature near +0.2 eV. The wording "VB intensity ... in the VB and CB" is garbled but the observation is visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Breaks in intensity are visible at the arrowed energies at 0 fs and absent at −200 fs.

### B-02: Replicas appear

**Check.** Fig. 2(i) and trace S3 show intensity one photon energy above the valence band, present only near time zero. Whether it is Floquet–Bloch or Volkov in origin is a separate question (D-01); the paper itself labels S2 and S3 "Floquet-Volkov".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Replica intensity one photon energy from the valence band is visible near time zero.

### B-03: Conduction-band dynamics

**Check.** Read from trace P1: onset before zero, maximum near +40 fs, about half the signal left at 400 fs. One box at one energy; no time constant is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Trace P1 shows the rise, the peak near +40 fs and a decay still unfinished at 400 fs.

### B-04: Picosecond relaxation near E_F

**Claim (verbatim).** "for electrons near EF , the relaxation time can extend to a few picoseconds, as revealed by time-resolved photoemission electron microscopy42" (Results, p. 4)

**Internal evidence.** Asserted by citation; the present data stop near 400 fs.

**Literature.** The abstract of ref. 42 reports layer-dependent relaxation and says monolayer electrons relax much faster than thicker samples; it gives no picosecond figure (C-006). The full text was not reached.

**Alternatives.** Not applicable to an imported statement.

**Standard practice.** No checklist item applies.

**Strongest reading.** Relaxation in graphite can be slower than in monolayer graphene.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** The passage or figure of ref. 42 that gives the time near E_F.
- **Summary:** The cited abstract does not state a picosecond time near E_F, and the full text could not be opened.

### B-05: S3 confined to overlap

**Check.** The S3 points follow one peak centred at zero delay, FWHM about 115 fs from the dashed copy in Fig. 4(l). Scatter off overlap is visible but small beside the peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** S3 is a single peak centred on zero delay.

### B-06: Scattering versus Floquet formation

**Claim (verbatim).** "This shows that photo-excited carrier scattering occurs on a much longer timescale than the formation of Floquet states." (Results, p. 4)

**Internal evidence.** P1 decays over hundreds of fs; S3 lasts as long as pump and probe overlap. This establishes that the population outlives the pulses. S3 has the instrument width, so it gives no formation time, only an upper bound.

**Literature.** Population decay is the slowest step. Electron–electron redistribution in graphene takes place within about 25 fs (C-003), and graphite films reach intraband equilibrium within 30 fs (C-004).

**Alternatives.** Fast scattering with slow energy loss gives the same two traces.

**Standard practice.** P-11: only a population lifetime is considered.

**Strongest reading.** Photo-excited population persists much longer than the replicas, which follow the pulse overlap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(n); C-003; C-004
- **Would settle it:** A measured or independently sourced momentum-scattering or dephasing time at the resonance energies, compared with the 10 fs drive period.
- **Summary:** The traces compare a population decay with an instrument-limited replica pulse; neither a formation time nor a scattering time is measured.

### B-07: Two-component fit of S2

**Check.** The sum curve follows the S2 points. Fit parameters, shared widths and errors are not reported (P-4), so the split is descriptive; nothing quantitative is drawn from it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted two-component curve follows the points.

### B-08: Two components of G4 suppression

**Claim (verbatim).** "the suppression of VB intensity at the resonance points k at time zero is not solely due to charge depletion, i.e., photo-excitation of electrons from the VB to the CB leaving holes behind in the VB" (Results, p. 4–5; Fig. 2(n), G4)

**Internal evidence.** G4 dips more sharply near zero than it recovers. The decomposition draws a Gaussian plus a depletion term whose shape differs from trace P1 (it is largest before +50 fs).

**Literature.** None cited.

**Alternatives.** Transient depletion, linewidth broadening or intensity moving into replicas can each deepen a dip at zero delay; no off-resonance trace is shown for comparison.

**Standard practice.** P-3, P-4: no control box; constraints not given.

**Strongest reading.** G4 has a fast part that coincides with the pulses, consistent with gap opening.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(n)
- **Would settle it:** G4 fit parameters with errors, whether the Gaussian width was fixed to S3, and the same trace at an off-resonance momentum.
- **Summary:** The G4 split into two components is one unreported fit; the EDC splitting supports the point more directly.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-05
- Registry changes made in this phase: none
