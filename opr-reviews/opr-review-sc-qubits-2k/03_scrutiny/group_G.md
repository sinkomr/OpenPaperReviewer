# Group G: Comparison with the Al reference

Re-read before this group: Sec. 6 pp. 17-18, Fig. 7 (page image viewed), S5 and Fig. S4 (page image viewed), Fig. 5.

### G-01: Al reference punchout degrades by 500 mK

**Check.** Fig. 7 shows a clean punchout at 50 mK (≈7.2885 → ≈7.287 GHz) and 100 mK, a weaker one at 250 mK, and at 500 mK a broad, faint feature near 7.284-7.285 GHz with no clear high-power line; the 500 mK panel's frequency window is shifted down (7.282-7.286 GHz), i.e. the resonance has moved by roughly 3-4 MHz. The description matches the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### G-02: Al degrades by 500 mK while the Nb device keeps a signature to 2 K

**Claim (verbatim).** "The Al reference device therefore exhibits substantial degradation of its power-dependent dispersive response by 500 mK, whereas the Nb-based multilayer device retains an identifiable dispersive signature up to 2 K." (Sec. 6, pp. 17-18)

**Internal evidence.** G-01 and D-04, measured in the same cryostat and set-up. One device of each kind (P-17, P-47).

**Literature.** Not needed for the comparison of observations.

**Alternatives.** Not applicable to the comparison as stated (it is about observations); the cause is G-03.

**Standard practice.** More devices of each kind would show that the difference is not device-specific; with a fourfold difference in temperature and a physical reason for it (an Al junction cannot work above Al's Tc), one of each is enough for the statement.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 7

### G-03: The difference reflects the larger gap of the Nb-based electrodes

**Claim (verbatim).** "This behaviour is consistent with the larger superconducting energy gap of the Nb-based electrodes compared with Al." (Sec. 6, p. 18)

**Internal evidence.** The two devices differ in more than the junction electrodes: the Al device has an Al resonator at 7.29 GHz and a qubit at 4.215 GHz (Fig. S4) from a different fabricator; the Nb device has a Nb-based circuit, resonator at 5.77 GHz and qubit at 8.755 GHz. The large shift of the Al resonance at 500 mK (G-01) is what quasiparticles in an Al resonator produce at T/Tc ≈ 0.4, so part of the degradation is the resonator, not the junction. Qubit thermal population does not explain the difference: for the Al qubit at 500 mK, hfq/kBT = 0.202 K/0.5 K = 0.40 and n = 1/(e^0.40 − 1) ≈ 2.0, whereas the Nb qubit at 2 K has hfq/kBT = 0.21 and n ≈ 4.3, yet keeps its signature. So the comparison does point to superconducting materials.

**Literature.** For Nb trilayer junctions, reduced quasiparticle sensitivity relative to Al junctions above 160 mK was shown in [22] [C-002].

**Alternatives.** Al resonator loss and kinetic-inductance shift (not separated from junction effects); qubit frequency (argued against above); fabrication differences (not controlled).

**Standard practice.** Isolating the junction would need an Al-junction qubit with a Nb resonator, or a Nb-junction qubit with an Al resonator.

**Strongest reading.** The difference is consistent with the larger gaps of the Nb-based circuit as a whole; the data do not separate the junction electrodes from the resonator material.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. S4, Fig. 5; C-002
- **Would settle it:** a reference qubit with Al junction and Nb resonator measured over the same temperatures.

### G-04: Al qubit T1 = 14.8 µs, T2* = 6.3 µs

**Check.** Fig. S4c-d shows the decays with these fit values; the spectroscopy lines in Fig. S4b give α = 3.99 − 4.215 ≈ −225 MHz, consistent with the two-photon line at (4.215 + 3.99)/2 ≈ 4.10 GHz.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group G summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-02 (H-07)
- Registry changes made in this phase: none
