# Group B: Tunneling spectroscopy

### B-01: 1T2H c-axis gap smaller than BCS

**Claim (verbatim).** "In the case of 1T2H the observed gap with the half-peak-to-peak distance is about ∆p = 0.25−0.3 meV while the BCS gap should amount approximately to 0.62 meV." (p. 4)

**Internal evidence.** Fig. 4b peaks sit at ±0.27 ± 0.03 mV against ±0.67 mV for the gray curve. 1.764 kB × 4.1 K = 0.62 meV. Recomputed and consistent.

**Literature.** Not needed.

**Alternatives.** A surface layer with altered doping or proximity-weakened pairing; not excluded, but the claim is only about what is measured.

**Standard practice.** Number of locations and the normalization are not stated (P-4, P-7).

**Strongest reading.** As written, for the spectra shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Four spectra show a gap far narrower than the BCS reference.

### B-02: Gap filling 50% to 80%

**Check.** Zero-bias values in Fig. 4b are 0.41 to 0.67 of the normal value, and 0.68 in Fig. 4e, so "50% to 80%" does not match the plotted curves (about 40-70%). Other, unshown spectra may cover the quoted range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,e
- **Would settle it:** A histogram of zero-bias conductance over all spectra.
- **Summary:** Large filling is shown; the quoted range differs from the plotted 40-70%.

### B-03: 1T1H c-axis gap "0.2 meV" against BCS "0.23 meV"

**Claim (verbatim).** "the half of the peak-to-peak distance equal to about 0.2 meV while the BCS gap should amount to about 0.23 meV and be almost fully opened around zero-bias." (p. 4)

**Internal evidence.** 1.764 kB Tc is 0.182 meV for 1.2 K and 0.198 meV for 1.3 K; 0.23 meV needs Tc = 1.5 K. The measured half peak-to-peak (±0.23 mV) is close to the gray curve's (±0.25 mV). So the c-axis peak position is not below the BCS expectation; the difference is the depth (zero bias 0.68).

**Literature.** [12] and [11] state that the top NbSe2 layer of cleaved 1T1H receives only half the bulk doping [C-001, C-002].

**Caveat on the surface layer.** [11] likens the half-doped surface layer to 1T2H, whose Tc is higher, so half doping alone does not predict a smaller gap; the point is only that this layer is unlike the bulk whose Tc sets the reference.

**Alternatives.** A BCS-size gap on part of the tunneling weight plus an ungapped background reproduces the depth roughly (a one-third weight of Δ = 0.19 meV gives zero bias 0.68). This is a consistency check, not a fit.

**Standard practice.** A Dynes or two-gap fit with temperature and parameters would give Δ (P-2, P-4).

**Strongest reading.** The c-axis spectrum is strongly filled; its energy scale is comparable to BCS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d,e; Sec. II B
- **Would settle it:** Fits of the 1T1H c-axis spectra returning Δ and broadening, with the Tc of the probed crystal.
- **Summary:** The filling is shown, but the peak position does not indicate a gap smaller than BCS for Tc 1.2-1.3 K.

### B-04: c-axis tunneling probes mainly Γ

**Claim (verbatim).** "c-axis tunneling probes mainly the states close to Γ point and as the inner pocket Fermi surface shrinks close to Γ, it will dominate the tunneling." (p. 4)

**Internal evidence.** The k∥ decay argument (states at large k∥ decay faster into vacuum) is standard. No tunneling weight is calculated. Fig. 5 shows the inner Γ contour; its orbital character is not given.

**Literature.** For 2H-NbSe2, [19] (abstract) reports the opposite mapping: a large gap dominant along c, a smaller one along a/b, with large gap assigned to K, small to Γ, and a Se pocket essential to the tunneling [C-003]. [12] reports that the Se 4pz inner Γ pocket is absent in the doped misfit [C-001]. Calculations for monolayer NbSe2 find that the Γ sheet has on average the larger Se pz weight, which favors the paper's reading, but also that hot spots along K-M on the K sheets should have the largest tunneling probability [C-005].

**Alternatives.** Orbital matrix elements (Se pz) can favor K-contour states; the surface layer of 1T1H differs from bulk.

**Standard practice.** Orbital- and k-resolved tunneling weight, or quasiparticle interference (P-8).

**Strongest reading.** Vacuum decay, and on average the Se pz weight [C-005], weight c-axis tunneling toward Γ states. That narrower statement is established; dominance to the point of a negligible K contribution is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II B; C-001; C-003; C-005
- **Would settle it:** Calculated k-resolved STM matrix elements for the terminated surfaces, or QPI showing which pocket carries the gap.
- **Summary:** A weighting toward Γ is plausible; its dominance is not calculated, and cited prior work on 2H-NbSe2 maps gaps the other way.

### B-05: Side geometry favors K

**Claim (verbatim).** "In this configuration, the tunneling selectivity is more favorable to the K or K’ direction, since there are some states with k∥ = 0 at EF around K and K’ pockets for this orientation." (p. 4)

**Internal evidence.** By the same criterion, any closed Γ-centred contour also has states with zero transverse momentum on every edge face, so the side geometry does not exclude Γ. If Γ carried a filled, small gap, some of it should appear in the side spectra; Fig. 4c is hard to within the noise.

**Literature.** [19] finds a smaller gap, assigned to Γ, along a/b in 2H-NbSe2 [C-003].

**Alternatives.** The difference between geometries may come from the surfaces themselves (A-03, B-03).

**Standard practice.** P-8.

**Strongest reading.** K states gain weight in edge tunneling relative to c-axis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II B, Fig. 4c
- **Would settle it:** Tunneling-weight calculation for edge versus basal faces.
- **Summary:** Edge tunneling adds K weight but does not isolate K from Γ.

### B-06: 1T1H side gap "much larger and full"

**Claim (verbatim).** "the resulting tunneling spectra reveal much larger and full gap, as expected for a BCS tunneling conductance (gray curve)." (p. 4)

**Internal evidence.** Fig. 4f is deep (zero bias about 0.05) and follows the gray curve at low bias: full, as claimed. Peaks are at -0.31 and +0.28 mV against ±0.23 mV along c: 1.3 times (about 1.5 times the paper's quoted 0.2 meV), not "much larger", and the low-bias slope matches a Δ near 0.2 meV. The curve is V-shaped at 0.46 K, so a small residual or anisotropy cannot be excluded.

**Alternatives.** Different surface quality rather than a different band.

**Standard practice.** Show several spectra and locations (P-7).

**Strongest reading.** The side face shows a deep BCS-like gap of about the BCS size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e,f
- **Would settle it:** Fitted Δ for both geometries with uncertainties.
- **Summary:** The side gap is far deeper but only about 1.3 times wider.

### B-07: 1T2H hard gap matches BCS 4 K

**Check.** Fig. 4c peaks (-0.66, +0.68 mV) coincide with the gray curve; the gap is hard. The data rise earlier than the gray curve on the inner flanks, so "perfectly" overstates it slightly. The flake's orientation on the tip and its own Tc are not verified (P-2, P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Peak positions and hard gap agree with a 0.62 meV BCS gap.

### B-08: Small Γ gap, hard K gap (conclusion)

**Claim (verbatim).** "We find a small and fragile gap around the Γ pockets while the K and K’ pockets exhibit a well developed hard gap with a width in accordance with the critical temperature." (p. 7)

**Internal evidence.** What is measured: basal-surface spectra with filled gap-like features, and edge spectra that are deep (1T1H) or hard (1T2H). No measurement resolves momentum; "Γ" and "K" rest on B-04 and B-05. "Fragile" is not defined or tested (no temperature, field or disorder dependence of the c-axis gap). For 1T2H the width differs by a factor of about 2.5 between geometries; for 1T1H by about 1.3.

**Literature.** See B-04. The half-doped top layer of 1T1H [C-001, C-002] is a direct alternative for its c-axis spectrum.

**Alternatives.** Weakened or different superconductivity in the cleaved top layer (both compounds lose a neighbour: the LaSe half-layer in 1T1H, the van der Waals partner layer in 1T2H); different crystals, tips and laboratories; contamination of the basal surface. None is excluded.

**Standard practice.** P-3, P-8, P-9.

**Strongest reading.** The tunneling spectrum depends on which face is probed, strongly so in 1T2H, consistent with direction- or surface-dependent gaps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 4; C-001; C-002; C-003
- **Would settle it:** QPI or k-resolved tunneling on one surface showing two gaps on identified pockets, or basal spectra on a bulk-like (buried-doping) layer.
- **Summary:** Face-dependent spectra are shown; assignment to Γ and K pockets is not established.

## Group B summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06, B-07, B-08
- Registry changes made in this phase: none
