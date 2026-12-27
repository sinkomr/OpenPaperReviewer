# Group B: pump and incident-energy dependence

### B-01: larger anti-Stokes response for 0.25 eV

**Claim (verbatim).** "Yet the 0.25 eV pump produces a much larger low-energy anti-Stokes response." (p5)

**Internal evidence.** Fig. 2a (read at 300 dpi): the 0.25 eV difference is larger than the 1.20 eV one, but it peaks at about 0 eV (the elastic line), with half of it at positive loss, and is near zero below about −0.15 eV. It shows an elastic/quasi-elastic increase, not a resolved magnon anti-Stokes feature. No error bars are drawn.

**Literature.** Not needed.

**Alternatives.** Different spot sizes (74×91 vs 205×201 µm against a 20×100 µm probe), durations and collinearity for the two pumps change overlap; a shift or increase of the elastic line spreads to negative loss through the 79 meV resolution.

**Standard practice.** Matched overlap, error bars and a decomposition of elastic and inelastic change (P-19).

**Strongest reading.** Under the stated conditions, the 0.25 eV pump gives a larger change of intensity around zero energy loss than the 1.20 eV pump.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Methods p12
- **Would settle it:** fitted elastic, 1M and 2M changes with uncertainties for both pumps at matched excitation conditions.
- **Summary:** The larger difference sits on the elastic line, not on a resolved magnetic anti-Stokes feature.

### B-02: transient set by the absorption channel

**Claim (verbatim).** "The size of the transient is thus determined by the absorption channel, as expected for resonant excitation of the phonon-assisted two-magnon absorption." (p5)

**Internal evidence.** Two pump energies, one fluence each, at one probe energy (858.4 eV), where Fig. 2c gives an integrated anti-Stokes weight of only ≈1.7±0.8 (nearest bar, ≈858.5 eV) against ≈4.7 at 857.5 eV. The absorbed-fluence estimate (16 vs 58 µJ/cm²) recomputes from α=40 and 270 cm⁻¹ and d=120 nm.

**Literature.** α values are taken from [C-002], not opened.

**Alternatives.** Overlap differences; field- or lattice-driven effects of a mid-infrared pulse (phonon or heating response) not specific to two-magnon absorption; no below-gap off-resonance pump energy.

**Standard practice.** A pump-photon-energy scan across the 0.25 eV band, or at least one off-band mid-infrared energy, and fluence dependence (P-8, P-17).

**Strongest reading.** Mid-infrared pumping changes the spectrum more than 1.2 eV pumping does at these fluences.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Fig. 2a,c; Methods p12
- **Would settle it:** transient amplitude against mid-infrared photon energy across and off the two-magnon absorption band.
- **Summary:** One on-band and one above-d-d energy cannot show that the absorption channel sets the size.

### B-03: no charge-transfer-exciton signature

**Check.** Fig. S2 shows no energy-gain peak out to −1.0 eV. The cited work reports such a peak at −0.75 eV only at its XAS pre-edge ("The EG peak at -0.75 eV appears only at 0.3 ps.") about 1.2 eV below the main line [C-004]; the present probe is 0.9 eV below its maximum, close to but not equal to that condition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No energy-gain peak in the covered range.

### B-04: resonance profile of the anti-Stokes weight

**Claim (verbatim).** "the pump-induced anti-Stokes weight peaks 0.9 eV below the Ni L3 absorption maximum so it differs from both the X-ray absorption spectrum (XAS) and the equilibrium Stokes 2M signal." (p5)

**Internal evidence.** Fig. 2c shows a maximum at 857.5 eV. The integration window is 0 to −0.4 eV, so it contains the energy-gain half of the elastic line and the whole 1M region; it is not a two-magnon quantity. The comparison curve is the Stokes 2M component (Fig. S3, 857.5–858.9 eV only).

**Literature.** [36] not opened beyond its record [C-008].

**Alternatives.** An incident-energy dependence of the elastic-line change, of the edge position after pumping, or of a broad background would give the same bars.

**Standard practice.** Profiles of the 2M window alone, or of fitted components (P-20).

**Strongest reading.** The pump-induced weight between 0 and −0.4 eV is largest near 857.5 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c caption p6; Fig. S3
- **Would settle it:** the same profile integrated only over −260 to −160 meV, with elastic and 1M contributions removed.
- **Summary:** The profile is of a window that includes elastic and one-magnon weight.

### B-05: assignment to intersite bimagnons

**Claim (verbatim).** "Together with the pump-wavelength selectivity, this contrast supports assigning the transient to intersite bimagnons rather than to single-site double magnons." (p5)

**Internal evidence.** Rests on B-01 and B-04, neither of which isolates the 2M window. The argument also assumes that a different resonance profile from the equilibrium Stokes signal means a different excitation; by the same argument the anti-Stokes 1M weight, at an energy (857.5 eV) where Stokes 1M is weak (≈0.29 of its maximum, Fig. S3), would not be magnons. If bimagnons were pumped, their Stokes counterpart is part of the equilibrium 2M signal, so the comparison needs a calculated profile.

**Literature.** The single-site ∆MS=±2 assignment of the equilibrium 2M signal is cited to [C-008], not opened.

**Alternatives.** Uncorrelated magnon pairs, broad background, resolution tails, lattice excitations. The selection rule (the pump conserves total Sz) is a theoretical argument that does favour ∆MS=0 for directly created pairs, but not after scattering, and does not identify the signal.

**Standard practice.** Calculated RIXS resonance profiles for both excitations, or polarisation or Q dependence (P-8, P-20).

**Strongest reading.** If the transient is magnetic and directly created by the pump, selection rules favour ∆MS=0 pairs; the data shown do not test this.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Figs. 2a,c, S3; p5
- **Would settle it:** a calculated anti-Stokes incident-energy profile for ∆MS=0 and ±2 compared with a measured 2M-window-only profile.
- **Summary:** Neither supporting observation isolates the two-magnon feature.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
