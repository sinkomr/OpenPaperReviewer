# Scrutiny, group C: Quantum-dot spectroscopy

### C-01: Addition energies

**Check.** Fig. S12 gives 1.3 to 0.8 meV. N is relative; faint lines below VG1 = 3.62 V suggest earlier charge transitions, so absolute occupation is not fixed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S12
- **Summary:** S12 shows 1.3 falling to 0.8 meV.

### C-02: Gap of up to 80 µeV

**Claim (verbatim).** "Coulomb blockade and finite-bias spectroscopy reveal a proximity-induced superconducting gap of up to 80 µeV" (Abstract, p. 1)

**Internal evidence.** Fig. S9a shows dot peaks at ±83 µV; Fig. 2d and S8 give 85 ± 5 µeV; Fig. 3e shows the tips closing with field. The abstract's 80 is a rounding of these.

**Literature.** Gap-induced displacement of diamond tips is the established signature [C-002].

**Alternatives.** Coulomb blockade or series resistance would not close at about 8 mT.

**Standard practice.** Two methods and a field control (P-4, P-8). One device. (P-2, P-4, P-8)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2d, 3e, S9a
- **Summary:** Two methods give about 83 to 85 µeV at FG1, and the feature closes with field.

### C-03: Dot and tunneling values agree at FG1

**Check.** At FG1 and the same gate setting the dot and tunneling values are 83 and 85 µeV. Both probe the same lead, by different regimes of the same gate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** 83 and 85 µeV at FG1 agree within 5 µeV.

### C-04: BCS-like field curve

**Check.** The guide with 80 µeV and 8 mT follows the points; the dense series falls about 15 µeV below it near 3 mT. The paper claims only a reasonable description. In the notebook the tunneling series is set to zero by hand outside -10 to +9 mT (raw field axis), so its closure there is partly imposed [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; C-001
- **Summary:** The curve follows the trend within the stated qualification.

### C-05: Colour assignment in Fig. 3f

**Check.** The legend gives black = 3.520 V and blue = 3.707 V; the caption gives the reverse. The notebook takes the black points from the dot series and the blue ones from the FG1 tunneling map, so the caption is right [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption and legend; C-001
- **Would settle it:** A corrected legend.
- **Summary:** The in-plot legend assigns the two gate voltages the opposite way to the caption.

### C-06: Origin of the finite-bias resonances

**Claim (verbatim).** "These resonances originate from a discrete spectrum of the finite proximitized BLG lead segment probed by the dot, rather than from ordinary QD excited states [57]." (Results, p. 5-6)

**Internal evidence.** Lines run parallel to one diamond edge at both bias signs (Fig. 3e) and look similar at three charge transitions (Fig. S11c).

**Literature.** Escott et al. note that asymmetric barriers give lines in one direction only, for dot excited states as for reservoir features; they identify reservoir states by gating the reservoir or by how lines move in field relative to the edge, and say such features do not split when g-factors match [C-007].

**Alternatives.** Dot excited states with the S* barrier rate limiting give the same slope. Phonon or environment resonances are not discussed. The similarity across transitions favours the lead.

**Standard practice.** Tune the lead density (back or split gate) or follow line positions against the diamond edge in field (P-15). (P-5, P-15)

**Strongest reading.** The resonances are probably features of the left lead's density of states, since they recur across charge transitions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3e, S11c; C-007
- **Would settle it:** Lines shown to move with a gate acting on the S* segment and not with the dot.
- **Summary:** Lead origin is plausible, but the slope argument does not exclude dot excited states and the reservoir was not tuned.

### C-07: Coherent Andreev states

**Claim (verbatim).** "The observation of well-defined resonances is consistent with coherent Andreev states arising from finite-size quantization in the proximitized BLG segment." (Results, p. 6)

**Internal evidence.** The paper says the lines do not move with the gap and remain at 10 mT and 16 mT. Then they are not shown to need superconductivity. A 1D Andreev ladder with the paper's own v = 5.2e4 m/s and x = 0.3 µm would be spaced by πħv/2x = 180 µeV, not the observed 55 µeV (more transverse or longer paths would be needed).

**Literature.** Cserti et al. show that ballistic billiards have DOS singularities set by path lengths [C-009]; this is a model, not a test on these data.

**Alternatives.** Normal-state size quantization of the lead, or dot excited states (C-06), explain lines that survive the loss of the gap.

**Standard practice.** A resonance that changes with the superconducting state would be needed (P-5). (P-5, P-8, P-19)

**Strongest reading.** Discrete levels, plausibly from size quantization of the lead, are seen with and without superconductivity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3e, 3g; p. 6
- **Would settle it:** Levels that move or pair about zero energy as the gap is opened by lowering the field or temperature.
- **Summary:** The resonances persist when the gap is gone, so nothing ties them to Andreev reflection.

### C-08: Size of the confining region

**Claim (verbatim).** "we obtain a characteristic linear dimension of √A ≈ 300 nm, in agreement with the lithographic dimension of the device." (Results, p. 6)

**Internal evidence.** 4/(0.8 per eV nm² x 55 µeV) = 9.1e4 nm², 300 nm: the arithmetic is right. Fig. S16 takes the DOS within about 1.5 meV of the band edge. The lever arm of S2 gives n ≈ 1.4e12 cm^-2 at VBG = -2.4 V, about 50 meV into the band, far from the edge.

**Literature.** Parabolic BLG has DOS 2m*/(πħ²) = 0.28 per eV nm² with m* = 0.034 me [C-017], giving √A ≈ 510 nm.

**Alternatives.** A lower local density than the lever arm implies would raise the DOS again.

**Standard practice.** State the density used (P-18). (P-11, P-18)

**Strongest reading.** The level spacing is consistent with a confining region of a few hundred nanometres, which the paper itself calls order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S8, Figs. S3, S16; C-017
- **Would settle it:** The local carrier density in the S* segment from an independent measurement.
- **Summary:** The DOS used belongs to the band edge; at the channel density implied by the lever arm it is about 3 times smaller.

### C-09: Valley splitting

**Claim (verbatim).** "the number of visible excitations increases with small out-of-plane B-field, which is consistent with a possible lifting of the valley degeneracy associated with a sizable valley g-factor" (Results, p. 6)

**Internal evidence.** Fig. S15 shows more structure at higher field. S8A takes 30 µeV at 16 mT: 30/(57.9 µeV/T x 0.016 T) = 32, which recomputes.

**Literature.** Möller et al. report valley g-factors of roughly 15 to 40 in the larger BLG dots [C-010]. Escott et al. expect features of a reservoir with the dot's g-factor not to split [C-007]; lead and dot g-factors can differ.

**Alternatives.** Noise, field-dependent tunnel coupling and dot excited states.

**Standard practice.** Line positions followed continuously in field (P-15). (P-2, P-15)

**Strongest reading.** Additional structure appears with field and is compatible in size with valley splitting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S15; C-007; C-010
- **Would settle it:** A fine field sweep showing two lines separating linearly.
- **Summary:** The splitting is picked out by eye on noisy traces; no field evolution is fitted.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-06
- Registry changes made in this phase: none
