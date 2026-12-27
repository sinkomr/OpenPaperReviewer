# Group A: Device, spectra and QPI background

### A-01: Placement of the STM gate line on the transport phase diagram

**Claim (verbatim).** "we estimate that the gate-voltage trajectory accessed in our experiment follows the black line in Fig. 1e." (p. 3)

**Internal evidence.** The placement rests on the match between the range of spectral fluctuations in Fig. 1f (VG ≈ −3.4 to −1.1 V) and the resistance-fluctuation triangle of a different device (ED2), "and the evolution of other band features" (not shown). The density axis is checkable: the top axis of Fig. 1f gives about 0.33 × 10¹² cm⁻² per volt, so d/εr ≈ 17 nm (calculation, ±10 %). The electric-field axis is not: d, ε, n0 and E0 are never given, so E = E0 + VG/2d cannot be evaluated. With an assumed hBN out-of-plane εr of 3–4 (unverified), VG/2d would be about 7.5–10 mV/nm per volt, so the line would sit at |E| ≈ 25–34 mV/nm at the orange boundary and 8–11 mV/nm at the green one, against a triangle half-width of about 25 mV/nm at n = −1.15 and under 10 mV/nm near n = −0.4 (read from ED2, ±3 mV/nm). The trajectory therefore plausibly grazes the triangle's edges; E0 is unconstrained and could move it by a comparable amount.

**Literature.** Ref. 10 (C-001) supplies the phase diagram; it was read and does not describe the STM line.

**Alternatives.** The STM line could enter the triangle at a different place, or miss parts of it, depending on E0; nothing in the paper excludes this.

**Standard practice.** A single-gate STM experiment mapped onto another device normally states the gate geometry and an independent E-field calibration (P-5).

**Strongest reading.** The density scale is reliable to about 10 %; the line is consistent with crossing the electron-crystal region of the other device, but where along the field axis is not fixed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 1e, Fig. 1f, ED2; C-001
- **Would settle it:** the hBN thickness, ε, n0 and E0, or a transport measurement in the same geometry.
- **Summary:** density scale is checkable, field placement is an unconstrained estimate.

### A-02: Spectral fluctuations in the gate range

**Check.** Fig. 1f shows fluctuating dI/dV between the orange (≈ −3.4 V) and green (≈ −1.1 V) lines and a smooth map outside; ED1 repeats it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** visible in the map and reproduced in ED1.

### A-03: Fluctuations are intrinsic and not tip artefacts

**Claim (verbatim).** "These fluctuations are consistent across repeated measurements and are therefore intrinsic rather than measurement artifacts (Extended Data Fig. 1)." (p. 3)

**Internal evidence.** ED1a, b are taken "with different tips and on different sample locations" at 0.3 K and show fluctuations over a similar gate range. ED1c–f show the region shrinking with temperature, which a tip artefact would not do. Setpoints differ between panels (100 pA to 4 nA), so a pure setpoint artefact is also disfavoured.

**Literature.** Reproducibility of STS results is a recognised requirement (C-012, abstract only); two tips and two locations meet it.

**Alternatives.** Tip-induced gating or a common tip-independent artefact (the same device and gate sweep) would survive two tips; two tips and two spots on one device do not separate device-wide disorder from intrinsic physics, but intrinsic origin is what is claimed.

**Standard practice.** Reproduction with a second tip and location is the usual standard and is met (P-24).

**Strongest reading.** The fluctuations belong to the sample region and gate range, not to one tip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED1a–f
- **Summary:** two tips and two locations at 0.3 K, plus temperature dependence.

### A-04: Assignment of the three spectral peaks to layers

**Claim (verbatim).** "We assign the lower- and middle-energy peaks to the van Hove singularities of the top- and bottom-layer valence bands, respectively, while the highest-energy peak likely originates from the conduction band" (p. 3)

**Internal evidence.** The assignment rests on the gate dependence of the peaks (ED3a, b), the QPI dispersions (ED3c–f) and the relative strength expected from tip-to-layer distance; the atomic-scale images cannot separate layers (ED13). At −6.4 V the peaks are at −7.25 and +8.7 mV (ED13e).

**Literature.** Ref. 10 (C-001) gives the flavor-split two-layer band picture.

**Alternatives.** The two lower peaks could both belong to the same layer with different flavor; the layer label is inferred from relative intensity and the gate-field trend only.

**Standard practice.** Layer polarization is normally supported by the field dependence of the splitting, which the paper shows.

**Strongest reading.** The assignment is a reasonable inference, labeled "likely" for the conduction peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, ED3, ED13e–h
- **Summary:** inference from gate trend and QPI, stated with appropriate hedging.

### A-05: Mexican-hat valence band

**Check.** Fig. 1b and ED3c–f show the dispersion; this is the expected band of rhombohedral multilayers (refs 27, 29, 10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** observed dispersion matches the known band shape.

### A-06: QPI is circular or C3 symmetric at all gates

**Claim (verbatim).** "with no indication of spontaneous rotational symmetry breaking in the momentum-space electronic structure" (p. 4)

**Internal evidence.** Fig. 1c, d (VG = −1 V, outside the crystal), Fig. 2a, c, g. In the crystal range the QPI is barely visible in the FTs (ED7: faint "QPI" arrows at |q| ≈ 0.1–0.14 nm⁻¹, against crystal peaks at about 0.045 nm⁻¹, read ±0.01 nm⁻¹), so the statement for the crystal gate range rests on weak features.

**Literature.** Ref. 59 (C-002) reports two-fold transport anisotropy in the same triangular region of another device: a different probe and device, not a contradiction.

**Alternatives.** Weak anisotropy in the Fermi surface would be hard to see in weak QPI rings, and the tip sees the bottom-layer band at the Fermi energy poorly (ED3).

**Standard practice.** C3 symmetry of QPI should be shown with a symmetry-resolved analysis (P-26).

**Strongest reading.** At the gate voltages with clear QPI (outside the crystal range) the patterns are C3 or circular within what is shown; inside the crystal range only faint rings are shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, d; Fig. 2a, c, g; ED7; C-002
- **Summary:** true for the shown maps; weak QPI in the crystal range limits it.

### A-07: Topography shows no crystal contrast

**Claim (verbatim).** "Simultaneously acquired topographic images showed no discernible electron-crystal contrast, confirming setpoint effect is minimized." (Methods, p. 15)

**Internal evidence.** No topograph is shown. Indirect evidence for an electronic origin is strong: the pattern changes with gate, temperature and field at a fixed setpoint, and the setpoint (100 mV, 1–5 nA) integrates over a bias window where the modulation is absent.

**Literature.** Reproducible contrast that does not depend on the setpoint is a standard aim in STS (C-012, abstract only, states reproducibility as a central effort; the setpoint advice is the reviewer's own).

**Alternatives.** A height or setpoint artefact would not melt at 3–4 K or respond to 1.5 T in the way shown.

**Standard practice.** The topograph should be shown with the map (P-10, P-24).

**Strongest reading.** The contrast is electronic in origin (supported indirectly); the stated topographic check is asserted, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 15; Fig. 3, Fig. 4
- **Would settle it:** the simultaneously acquired topograph for Fig. 2d and f, and a map at two setpoints.
- **Summary:** electronic origin is well indicated; the topograph itself is not shown.

### A-08: Corbino trace shows metallic behavior

**Claim (verbatim).** "The resulting conductance trace (blue curve in Fig. 1f) confirms the correlated insulating state near VG ≈ 0 V and metallic behavior away from charge neutrality." (p. 4)

**Internal evidence.** The tip-contact conductance rises from 0 at VG = 0 to about 100 µS (read ±5 µS); inside the crystal range it lies at about 75–115 µS (re-read in Phase 7; an earlier draft said 35–110 µS). 100 µS is 10 kΩ, the stated tip–sample resistance (Methods p. 16), about 2.6 e²/h (e²/h = 38.7 µS; calculation). The conductance is therefore set largely by the contact and is a two-terminal quantity at one unstated temperature and excitation of 0.4 mV. It shows a non-insulating state; it does not show a temperature dependence that would separate a metal from a weakly activated conductor. ED2a (another device) shows Rxx of a few kΩ at most in the triangle, which supports the non-insulating reading.

**Literature.** The tip-contact method is from ref. 53 (record checked; not read).

**Alternatives.** A bad metal with strong disorder, or a hopping conductor with a small gap below the lock-in amplitude, would give a similar value.

**Standard practice.** "Metallic" normally needs dR/dT at fixed gate (P-6, P-13).

**Strongest reading.** The state is non-insulating at the measurement temperature and excitation, with conductance of order a few e²/h in a contact-dominated geometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; Methods p. 16; ED2a
- **Would settle it:** the Corbino conductance at several temperatures at fixed gate inside the crystal range.
- **Summary:** shows finite conductance, not a temperature trend, and the contact dominates.

### A-09: Prior transport "revealed strongly fluctuating resistance"

**Claim (verbatim).** "Previous transport measurements on a dual-gated device revealed strongly fluctuating resistance (Extended Data Fig. 2) within a triangular region of the" (p. 3)

**Internal evidence.** ED2b shows dRxx/dn fluctuations in the triangle; ED2a shows a smooth, high Rxx region.

**Literature.** Ref. 10 (C-001) was read in full: it reports orbital ferromagnetism in the triangular region but no resistance fluctuations or crystal. The fluctuation data are new in ED2b.

**Check.** An attribution mismatch with no effect on a conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: ED2b; C-001
- **Summary:** the fluctuations are shown in ED2b but are not in the cited earlier paper.

### A-10: The transport region corresponds to the crystal phases

**Claim (verbatim).** "This region likely corresponds to the electron crystal phases responsible for the spectral fluctuations observed here." (p. 3)

**Internal evidence.** The triangle spans n ≈ −0.5 to −1.8 × 10¹² cm⁻² near E = 0 (ED2a, ±0.1); the STM crystal range maps to n = −0.37 to −1.15 × 10¹² cm⁻² (Fig. 2i). The ranges overlap and the STM range is mostly inside the triangle; the field position is not fixed (A-01).

**Alternatives.** A coincidence of density ranges does not identify the same state; the transport triangle also hosts orbital ferromagnetism (C-001) and no real-space order has been shown there.

**Strongest reading.** The two ranges overlap, which makes the identification plausible as stated ("likely").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED2, Fig. 2i, Fig. 1f
- **Summary:** overlapping density ranges justify a hedged identification.

## Group A summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-06, A-08
- Registry changes made in this phase: none
