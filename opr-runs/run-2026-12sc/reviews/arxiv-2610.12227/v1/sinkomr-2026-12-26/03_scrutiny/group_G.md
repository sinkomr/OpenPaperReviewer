# Group G: Conclusions and significance

### G-01: landscape engineering raises resilience

**Claim (verbatim).** "These results suggest that engineering the quasiparticle energy landscape beyond the junction can substantially increase qubit resilience" (Abstract)

**Internal evidence.** B-06 and C-03 show the Nb chip is far more resilient than the Al chip. The chips differ in base metal and its thickness, Au cap, bandage-to-base interface, etch, fabrication date (12 months), qubit frequency and realized critical current (Table I implies about 1.5× in EJ).

**Literature.** Ref. [30] cautions that higher-gap pads would undo junction gap engineering unless a further barrier is added [C-001]; the low-gap bandages are meant to prevent that. An infrared study finds base metal alone changes quasiparticle tunnelling (Nb against Ta) [C-011].

**Alternatives.** Fewer quasiparticles generated or surviving because the large films are Nb/Au (fast recombination, large gap, Au trapping), with no role for a designed gap landscape; a weak Al reference (B-03). No device separates these.

**Standard practice.** Vary the design element with the rest fixed (P-3).

**Strongest reading.** Replacing the all-Al base with Nb/Au, keeping Al junctions on Al bandages, greatly raises optical tolerance in this device pair. Which part does it is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, App. A; C-001
- **Would settle it:** Same Nb/Au chip with and without bandages (or with bandage gap varied), fabricated together.
- **Summary:** The material change helps; the landscape design as cause is not isolated.

### G-02: bandages trap quasiparticles

**Claim (verbatim).** "… are expected to preferentially relax into the lowest-gap Al regions, here the thick Al bandages away from the tunnel barrier." (Fig. 1 caption)

**Internal evidence.** The step from the 100 nm lead to the 300 nm bandage is 900(1/100 − 1/300) = 6 µeV. kBT is 4.3 µeV at 50 mK, so the Boltzmann factor is exp(−6/4.3) ≈ 0.25 per state: weak confinement. The step to the 18 nm lead is 47 µeV, which is substantial. No measurement locates quasiparticles.

**Literature.** Gap traps are an established idea; no source here shows trapping at a 6 µeV step.

**Alternatives.** Protection of the junction could come from the thin lead alone, or from lower density overall.

**Standard practice.** A device without the trap, or with a deeper one (P-3).

**Strongest reading.** Bandages are expected to hold some excess quasiparticles; the thin lead is the effective barrier.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. A thickness model; Fig. 1
- **Would settle it:** Vary bandage thickness or material and measure δωq and T1 against power.
- **Summary:** The expected trapping is shallow and untested.

### G-03: extension to radiation bursts

**Claim (verbatim).** "… not only to radiation-induced error bursts, but also to nearby optical fields." (Abstract)

**Internal evidence.** Only optical illumination was applied; no radiation source, coincidence or time-resolved burst data. The optical half is covered by G-01. It is treated as non-headline because no result of the paper depends on it.

**Literature.** Ref. [32] shows bursts act through phonon-mediated densities and MHz-scale shifts [C-003]; Ref. [31] finds the chip phonon bath limits gap engineering after a burst [C-005].

**Alternatives.** Impacts deposit energy in the substrate in microseconds; steady 1550 nm light absorbed largely at surfaces is a different source distribution.

**Standard practice.** Time-resolved monitoring for bursts on the device itself (P-4).

**Strongest reading.** Radiation resilience is a reasonable hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp.1–5; C-005
- **Would settle it:** Burst monitoring on Al and Nb devices side by side.
- **Summary:** No radiation-burst measurement was made.

### G-04: additional error channels

**Check.** Dephasing and SPAM errors grow (C-07). Whether these are new physical channels is open: readout drift with the moving resonator (D-03) and residual quasiparticle or optical effects were not separated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 3e
- **Would settle it:** Per-power readout recalibration and echo measurements.
- **Summary:** Extra errors are seen; their nature and independence from calibration are not.

## Group G summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
