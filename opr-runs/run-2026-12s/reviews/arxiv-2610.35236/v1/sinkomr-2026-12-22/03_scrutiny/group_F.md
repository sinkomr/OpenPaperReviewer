# Group F: Tunnelling spectroscopy

### F-01: STS gap of 1.25 eV agrees with optics

**Claim (verbatim).** "This yields a bulk band gap of Eg ≈ 1.25 eV, which agrees well with optical absorption measurements [6, 35, 36, 37]" (Sec. 2.5, p. 13)

**Internal evidence.** Onsets read by eye at +0.15 and -1.1 V; no onset criterion or uncertainty.

**Literature.** Bossini et al. [37] use Eg = 1.41 eV at 25 K in the fit shown, and give a range 1.27-1.46 eV [C-007]. Ferrer-Roca et al. [36] report 1.272 ± 0.013 eV at room temperature and an additional blueshift of up to 0.1 eV below TN (abstract) [C-008].

**Alternatives.** Tip-induced band bending and onset choice shift STS gaps by 0.1 eV or more.

**Standard practice.** Stated onset procedure (P-17). (P-17, P-12)

**Strongest reading.** The STS gap is within about 0.2 eV of optical values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Would settle it:** State the onset criterion and compare with the 4-25 K optical gap.
- **Summary:** The low-temperature optical gap is about 1.41 eV; 1.27 eV is the room-temperature value.

### F-02: faint in-gap tail on (2×2)

**Claim (verbatim).** "we observe a faint non-zero LDOS above zero with a tail that extends to about -300 meV (see inset), which we associate with the surface band observed by ARPES" (Sec. 2.5, p. 13)

**Internal evidence.** The brown curve has a near-constant floor of about 0.3 nS across the whole gap, also where no state should exist; the inset has no vertical labels.

**Literature.** None needed.

**Alternatives.** Lock-in offset, defect states, valence-band tail.

**Standard practice.** Zero calibration of the lock-in and several spectra. (P-17)

**Strongest reading.** The (2×2) spectrum has little or no resolvable in-gap weight.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 2.5, p. 13
- **Would settle it:** Show spectra on a log scale with the noise floor.
- **Summary:** A weak slope is visible in the inset; its separation from the instrumental background is not shown.

### F-03: InTe in-gap peak explained by a smaller InTe gap

**Claim (verbatim).** "This we attribute to the thin InTe surfactant layer that is expected to exhibit a smaller band gap than MnTe [38, 39]" (Sec. 2.5, p. 14)

**Internal evidence.** The in-gap hump itself is visible on both InTe surfaces (Fig. 6a). Sec. 2.3 proposes the rock-salt form of InTe for the layer.

**Literature.** Kriener et al. find NaCl-type InTe metallic [C-003]. [38] studies bulk InTe crystals of another structure (title and record only here) [C-009]; [39] was not opened.

**Alternatives.** Surface states of the strained InTe/MnTe system, as ARPES suggests (E-03).

**Standard practice.** Slab DFT of the InTe/MnTe surface. (P-7)

**Strongest reading.** The hump is associated with the InTe-covered surfaces; its origin is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Projected DOS from a slab calculation.
- **Summary:** The paper proposes rock-salt InTe, which is metallic; a small gap of tetragonal InTe does not transfer.

### F-04: gap rises from 1.2 to 1.6 eV at dislocations

**Claim (verbatim).** "around the dislocations the MnTe band gap is significantly increased to 1.6 eV compared to the 1.2 eV measured in between" (Sec. 2.5, p. 14)

**Internal evidence.** At about 7 nm the map shows no valence-band signal up to the 0.4 V edge, and the 1.6 eV arrow ends at that edge. So the figure 1.6 eV is where the plotted window ends, not a located onset, and what counts as no signal depends on the colour threshold. Even read as a lower limit it would show a variation but not fix its size. The correlation with lines is uneven: the large gap lies between two lines 2.7 nm apart, at the line near 15.8 nm the onset is visible near 0.1-0.2 V, and a wide gap also appears at 0-1 nm where no line is marked. One line, about 18 nm, on a striped region near a step; no setpoint, onset criterion or repeat.

**Literature.** None needed.

**Alternatives.** Constant-current stabilization changes tip height over corrugation and composition, which shifts apparent onsets; local In content; tip-induced band bending.

**Standard practice.** Spectra with stated setpoint, a threshold-independent onset fit and several lines (P-17). (P-16, P-17, P-9)

**Strongest reading.** The valence-band side of the spectrum varies along a line crossing dark lines, with a larger apparent gap near some of them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6c
- **Would settle it:** A dI/dV grid over several cells with a wider bias window and stated onset fit.
- **Summary:** A change in the valence-band onset is visible on one line, but 1.6 eV is where the plotted bias window ends.

### F-05: strain causes the modulation

**Claim (verbatim).** "Most likely, this modulation is caused by the strong strain concentration at the dislocation cores" (Sec. 2.5, p. 14)

**Internal evidence.** The text offers two mechanisms (deformation potential or suppression of surface states) and tests neither.

**Literature.** None cited.

**Alternatives.** Composition variation, setpoint effect, quantum confinement of the surface states.

**Standard practice.** Order-of-magnitude estimate: a 0.4 eV shift needs a deformation potential times strain of that size. (P-7)

**Strongest reading.** The variation is spatially near the line network.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.5
- **Would settle it:** DFT of strained InTe/MnTe, or strain mapping compared with local gaps.
- **Summary:** No strain map, deformation potential or estimate is given.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-04
- Registry changes made in this phase: none
