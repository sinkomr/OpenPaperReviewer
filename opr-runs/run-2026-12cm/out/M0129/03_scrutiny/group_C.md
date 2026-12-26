# Group C: Polarization switching and tensor analysis

### C-01: Mode-selective switching exists

**Claim (verbatim).** "Here, we demonstrate mode-selective Raman polarization switching in the layered Mott insulator VOCl." (Abstract)

**Internal evidence.** Fig. 3 shows XX polar data for three modes at four energies. At 1.96–2.41 eV the maxima are sharp, sampled at many angles, and the A1g and A3g lobes rotate by about 90° while A2g does not. Figs. S7 and S8 repeat the pattern at 300 K and on a flake.

**Literature.** The same kind of effect, one mode of three rotating by 90° with excitation energy, is reported in CrSBr [C-001].

**Alternatives.** A rotation of the laboratory frame or of the sample between laser lines would move all modes together; A2g stays at 122–123° (Fig. 3), which excludes it. A polarization-dependent instrument or substrate response at one laser line would also act almost equally on modes separated by 25 meV; it cannot give different behaviour for A1g and A3g.

**Standard practice.** Polarization-resolved data in two channels at several energies, repeated on a second sample: done (P-12).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, S7, S8; C-001
- **Summary:** Raw polar data show mode-dependent rotation with a built-in A2g reference.

### C-02: A1g rotation

**Check.** Fig. 3 labels 32° and 119° (87°), and the lobes are visibly orthogonal; S7 gives 28°→123° at 300 K and S8 23°→117° in the flake. The bracket is between adjacent laser lines. Which crystal axis each direction is remains unidentified (P-14).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in raw polar data in three data sets.

### C-03: A3g rotation

**Check.** Fig. 3m–o and S7 (28°, 33°, 125°) show it. In the flake the 2.21 eV panel is absent, so the narrower interval rests on the bulk crystal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in bulk at 5 K and 300 K.

### C-04: A2g does not rotate

**Check.** Labels 123°, 123°, 123°, 122°; the data follow. S7 gives 118–123° and S8 116–120°.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stable across energies and data sets.

### C-05: XY cannot show switching

**Check.** Eq. S1 is proportional to sin²ϑ cos²ϑ, which has a 90° period.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. S1.

### C-06: Fitted tensor ratios

**Claim (verbatim).** "the fitted ratio |Raa /Rbb | decreases from 2.27 to 0.56 between 1.96 eV and 2.21 eV for A1g , and from 2.00 to 0.44 between 2.21 eV and 2.41 eV for A3g , whereas it remains below unity for A2g" (p. 3, Table S2)

**Internal evidence.** Recomputed from Table S2: 2.27, 0.564; 2.004, 0.44; A2g 0.36, 0.38, 0.32, 0.57. At 1.96–2.41 eV the squared magnitudes and the predicted XY maxima (a² + b² − 2ab cos Δφ)/4 agree with the plotted radii of Figs. 3 and S6 within reading error.

**Literature.** The XY form (Eq. S1) follows algebraically from a diagonal complex tensor; the paper cites [2] for it (record only).

**Alternatives.** Anisotropic absorption and birefringence rescale |a/b|; the paper says the values are effective ones.

**Standard practice.** Fit uncertainties are given; they are statistical and omit the diagonal approximation and optics.

**Strongest reading.** As effective ratios, as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2; Figs. 3, S6
- **Summary:** Ratios recompute and match the plotted data at the three energies concerned.

### C-07: One parameter set for XX and XY at 3.06 eV

**Claim (verbatim).** "A common set of effective diagonal Raman tensor parameters, including |Raa |, |Rbb |, and the relative phase ∆φµ , was used for both polarization configurations." (S8, p. 16)

**Internal evidence.** Calculation from Table S2 and Eq. S1: the XY maximum is (a² + b² − 2ab cos Δφ)/4. At 3.06 eV this gives 1.05 for A1g and 27.7 for A2g. The plotted fit curves in Fig. S6h and S6l reach about 6.9 ± 0.3 and 53 ± 2 (measured on 400 dpi renders), and data points about 11 and 62. No phase closes the A1g gap: the largest value its two magnitudes allow, (a + b)²/4, is 5.2 ± 0.5. For A2g the bound is 50 ± 2, so the plotted 53 sits at its edge and would need a phase near 180°, not the tabulated 92°. A3g at 3.06 eV agrees (2.9 against ≈2.5), as do all modes at the other three energies.

**Literature.** No outside source is involved.

**Alternatives.** A different intensity scale for the 3.06 eV XY data, or parameters in Table S2 from a different fit than the plotted curves, would each give this. Either way the table does not describe the figure.

**Standard practice.** Tabulated parameters regenerate every plotted fit (P-15).

**Strongest reading.** One parameter set describes both channels at 1.96, 2.21 and 2.41 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S2; Fig. S6h,l; Eq. S1
- **Would settle it:** The fit input and output for the 3.06 eV XX and XY data, with their intensity scales.
- **Summary:** At 3.06 eV the tabulated A1g and A2g parameters cannot produce the plotted XY curves.

### C-08: Common angular offset

**Claim (verbatim).** "For a fixed sample orientation, θ0 is taken to be common to all phonon modes and excitation energies" (S8, p. 16)

**Internal evidence.** Calculation: with x = cos²ϑ, Eq. S4 is a quadratic in x with leading coefficient a² + b² − 2ab cos Δφ ≥ 0, so its maximum is at x = 0 or 1. With one θ0 every XX maximum must therefore lie at θ0 or θ0 + 90°. The maxima marked in Fig. 3, taken modulo 90°, range from 25° (A3g, 2.21 eV) to 40° (A1g, 3.06 eV), and 33°, 32° elsewhere.

**Literature.** No outside source is involved.

**Alternatives.** The marked angles may be read from the data or from separate free fits, which the paper does not say. A real 8° offset of A3g at 2.21 eV would point to an off-diagonal element, allowed in the monoclinic phase, which the model omits.

**Standard practice.** The fitted θ0 is reported, with how marked maxima were obtained and the fit residuals.

**Strongest reading.** Most maxima are consistent with one θ0 near 32–33°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Eq. S4; S8
- **Would settle it:** The fitted θ0 and a free-θ0 fit of each panel.
- **Summary:** Some marked maxima differ by up to about 8° from what a single θ0 allows; θ0 is not reported.

### C-09: Mechanism: anisotropic resonances

**Claim (verbatim).** "Optical absorption measurements and complex Raman-tensor analysis indicate that these distinct switching intervals are consistent with mode-dependent coupling to anisotropic electronic resonances." (Abstract; p. 6)

**Internal evidence.** Two lines are offered. (1) Absorption: the Methods give no polarizer, so the curve cannot show anisotropy of any transition; above 2.38 eV it is flat at its maximum, so it shows no resonance at 2.41 eV or higher. (2) Tensor analysis: it re-expresses the same polar data as |a|, |b| and Δφ and is not an independent test; a sharp change of phase is not tied to a switch (A2g's phase goes 93°, 72°, 23°, 92° with no switch).

**Literature.** Energy-dependent tensor elements from resonant coupling explain 90° switching in CrSBr [C-001]. The paper cites [18] for in-plane optical anisotropy of VOCl; its abstract reports polarized Raman shapes, not optical constants [C-011]. A study it does not cite reports polarization-dependent absorption and reflection in VOCl (abstract only; no spectral values seen) [C-010]. So in-plane anisotropy is established, but not its size at the four laser energies; it also offers an optical route to a changing |a/b|.

**Alternatives.** Anisotropic absorption and birefringence also change |a/b| with energy. Calculation: if such a factor is common to all modes at one energy, it cancels in each mode's ratio divided by that of A2g. A1g/A2g is then 6.3, 1.5, 0.91, 1.08 and A3g/A2g 18.5, 5.3, 1.4, 1.5 at 1.96–3.06 eV. The quotients change with energy, so the modes do differ. They do not give the intrinsic ratios, because A2g's intrinsic ratio is unknown, so the energy at which an intrinsic |Raa/Rbb| crosses one is not fixed. As an illustration only: were A2g's anisotropy wholly optical, A1g would cross between 2.21 and 2.41 eV and A3g not at all. The intervals are therefore properties of the measured response, not yet of the Raman tensor. Assumption: the up to 23 meV difference in scattered photon energy between modes changes the optics little.

**Strongest reply.** The abstract says only 'consistent with'; p. 5 states that individual resonances cannot be identified and that propagation effects are not separated; p. 1 cites in-plane anisotropy [18]. The reply covers identification and optics, but not that the absorption measurement offered as support has no stated polarizer and is flat above 2.38 eV, which the paper nowhere says.

**Standard practice.** Attributing intervals to resonances needs polarized optical constants, correction of the Raman data with them, and more excitation energies (P-13, P-17).

**Strongest reading.** The Raman data themselves indicate that the three modes couple differently to the excited states as the energy changes. The absorption data do not show that the resonances are anisotropic or tie either interval to one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 9; Fig. 2b; Table S2; C-001; C-010; C-011
- **Would settle it:** Polarized reflectance or ellipsometry along both in-plane axes, used to correct the Raman tensor elements.
- **Summary:** Mode-dependent coupling is indicated by the Raman data; anisotropic resonances are not shown by unpolarized, saturating absorption.

### C-10: Switching intervals against absorption features

**Claim (verbatim).** "the switching of A1g between 1.96 eV and 2.21 eV occurs near the optical absorption feature at approximately 2.1 eV" (p. 4, Fig. 2b)

**Internal evidence.** The A1g bracket, 1.96–2.21 eV, contains the 2.1 eV peak; the A3g bracket, 2.21–2.41 eV, contains the steep rise (2.2–2.37 eV). Both are arithmetic facts. With four lasers about 0.25 eV apart and features at 1.87, 2.1 and 2.3 eV, almost any bracket lies near a feature.

**Literature.** No outside source is needed.

**Alternatives.** Coincidence; a smooth change of the tensor elements across a broad edge.

**Standard practice.** A switching energy is located with finer excitation steps.

**Strongest reading.** Each bracket overlaps an absorption feature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Tunable-laser profile through 1.96–2.41 eV.
- **Summary:** The overlap is real but is too coarse to associate a switch with a feature.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-04
- Registry changes made in this phase: none
