# Scrutiny, group C: Helicity-dependent photocurrent

### C-01: Finite helicity-odd current

**Claim (verbatim).** "A robust finite CPGE is found over a wide range of electron densities and temperatures from ∼ 10 K down to 0.3 K" (Sec. II, p. 2)

**Internal evidence.** R- and L-CPL traces differ at 0.3, 4.2 and 10 K, by up to about 3.6 nA, and the difference curves at three temperatures agree in shape (Fig. 3h). The curves at different temperatures show distinct fine structure, as separate sweeps should. Fig. 1a matches the 4.2 K trace.

**Literature.** Not applicable.

**Alternatives.** Whether this helicity-odd current is a photogalvanic current is judged in C-03.

**Standard practice.** One device, no stated sweep count, no incident power, no error bars (P-3, P-12); the signal is far above the visible noise of about 0.1 nA.

**Strongest reading.** A helicity-dependent photocurrent is present over most of the filling range at all three temperatures.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,e-h
- **Summary:** The difference signal is large, repeated at three temperatures and visible in a map.

### C-02: Dichroic heating excluded

**Check.** A helicity-dependent absorption would rescale the thermoelectric current and reproduce the two-lobe, sign-changing map of Fig. 3a; Fig. 3c has a single central lobe. This excludes a pure dichroic rescaling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c
- **Summary:** The difference map does not have the thermal map's shape.

### C-03: Identification as CPGE

**Claim (verbatim).** "We therefore conclude that the measured ∆Iph is a circular photogalvanic current." (Sec. III, p. 4)

**Internal evidence.** Favourable: the difference map has one lobe unlike the thermal map (Fig. 3a,c), and the R and L curves coincide for -2.5 < nu < -1.5 while the unpolarized current there is non-zero (about -1.3 nA at nu = -2, 0.3 K). That null limits a power imbalance between the two states to about 0.1/1.3, or roughly 8 %. Missing: polarization at the sample, incident power, power dependence, and any wave-plate or half-wave-plate angle dependence.

**Literature.** The standard identification uses the dependence of the current on the quarter-wave-plate angle, which separates the circular term (sin 2 phi) from linear photogalvanic terms (C-008).

**Alternatives.** (i) Linear photogalvanic current from residual ellipticity: the two nominal states would have different linear components, and a D3 or lower structure allows an in-plane linear response. For the stated optics a retardance error of a few degrees gives only about 5 % residual linear polarization, so this is unlikely to supply 3 nA, but it is not measured and cold-optics birefringence is unknown. (ii) Beam displacement between states: it would give a signal proportional to the gradient of the thermal map, which is also a single central lobe; both states share one single-mode fibre, so a large shift is unlikely, and the lobe in Fig. 3c appears offset from the midpoint of the Fig. 3a lobes. The filling dependence also differs from the unpolarized trace. Neither is tested directly.

**Standard practice.** P-13 and P-14 are not met. A full demonstration would show the wave-plate dependence and linearity in power.

**Strongest reading.** A helicity-correlated current, spatially central, that is not a dichroic rescaling of the thermoelectric current, with ordinary optical artefacts argued to be small but not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, SM S1.b-c; C-008
- **Would settle it:** Photocurrent against half-wave-plate (or quarter-wave-plate) angle and against power at the plateau and off it, with the polarization measured at the sample position.
- **Summary:** Attribution to CPGE is likely but rests on unmeasured polarization purity and no angle or power dependence.

### C-04: Sign changes at 0 and 1

**Claim (verbatim).** "The CPG current changes sign at ν = 0 and ν = 1 and is relatively filling-independent for 1 < ν < 4." (Sec. III, p. 4)

**Internal evidence.** Fig. 3h and Fig. 1a show about +1 nA at nu = 1 with no sign change; the sign changes on the positive side are near nu = 0.05 and 0.3. For 1 < nu < 4 the 4.2 and 10 K curves are fairly flat but the 0.3 K curve rises from about 1.5 to 3 nA near nu = 3.6 and falls at 4.

**Literature.** Not applicable.

**Alternatives.** The sentence may refer to Fig. 1b, whose calculated curves do cross zero near nu = 1.

**Standard practice.** Text and figure should agree (P-10).

**Strongest reading.** Sign changes near nu = 0.05 and 0.3; weak filling dependence for 1 < nu < 3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a, Fig. 3h
- **Would settle it:** Correct the sentence.
- **Summary:** No sign change at nu = 1 appears in the data.

### C-05: Zero plateau

**Check.** |Delta I| is within about 0.2 nA of zero from about -2.5 to -1.5 at all three temperatures, against peaks of 3 nA; the unpolarized current is non-zero there, so the beam is not simply producing no signal. No numerical bound is quoted, a note only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a, Fig. 3h
- **Summary:** The plateau is clear at three temperatures.

### C-06: Sharp onset to 10 K

**Claim (verbatim).** "The zero-CPGE emerges as a sharp onset at ν = −1.5 which remains sharp even at 10 K" (Sec. II, p. 2)

**Internal evidence.** The difference signal leaves zero near nu = -1.5 at all three temperatures. It then rises gradually, roughly linearly, over about one unit of filling. This is a kink; no width or sharpness measure is given.

**Literature.** None cited.

**Alternatives.** Noise of about 0.1 nA limits how precisely an onset can be located.

**Standard practice.** A fitted onset and width at each temperature would be needed (P-3).

**Strongest reading.** The onset filling changes little between 0.3 and 10 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3h
- **Would settle it:** Fit of onset filling and width against temperature.
- **Summary:** Onset position persists; sharpness is not quantified.

### C-07: Energy scale of onset

**Claim (verbatim).** "suggesting a symmetry breaking effect associated with an energy scale > a few meV." (Sec. II, p. 2)

**Internal evidence.** kB x 10 K = 0.86 meV. Persistence to 10 K excludes only sub-meV-scale smearing; it does not give a scale above a few meV, and a band-structure feature (for example a Hartree-renormalized zero of the response) is just as temperature-independent without any broken symmetry.

**Literature.** None cited.

**Alternatives.** Single-particle band geometry, displacement field from single gating (A-03), or matrix-element cancellation.

**Standard practice.** A symmetry-breaking claim needs an order-parameter probe or a temperature at which the feature disappears (P-8).

**Strongest reading.** The plateau is robust up to 10 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Fig. 3h
- **Would settle it:** Measure up to tens of kelvin to find where the plateau closes.
- **Summary:** Temperature persistence to 10 K does not show symmetry breaking or its energy.

### C-08: Fermi-surface features

**Claim (verbatim).** "we do observe highly discernible features which are clearly associated with Fermi surface effects as we show in the comparison of the data to the longitudinal electrical resistivity" (Sec. II, p. 2)

**Internal evidence.** The steep step at nu = 0 coincides with the neutrality resistance peak. The marked dips at +1, +2 and +3 are a few tenths of a nanoampere, comparable with the point-to-point scatter and an isolated 0.5 nA spike near 2.3, and are less evident in the 0.3 K trace where correlations should be strongest. The arrow at -1 has no resistance peak.

**Literature.** None cited.

**Alternatives.** Correlation with resistance can also arise from how the current divides between device and preamplifier, or from filling-dependent screening, without Fermi-surface photophysics.

**Standard practice.** Repeat sweeps or a derivative analysis with uncertainties would show which features are reproducible (P-3).

**Strongest reading.** The CPGE has a sharp feature at charge neutrality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 3h
- **Would settle it:** Averaged repeat sweeps at each temperature with error bars.
- **Summary:** Only the neutrality feature is clearly tied to the resistance.

### C-09: Smearing at 10 K

**Check.** The 10 K photocurrent curves are visibly smoother. Ref. [4]'s preprint gives Curie temperatures of about 6.5 and 4 K (C-002). No 10 K resistance is shown, and a broad feature at -2 remains faintly in Fig. 3g.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g; C-002
- **Would settle it:** Rxx(nu) at 10 K.
- **Summary:** Photocurrent smearing is shown; 10 K resistive features are not.

### C-10: Same CPGE at 10 K

**Check.** The three difference curves have the same sign structure, plateau and onset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3h
- **Summary:** Fig. 3h shows it directly.

### C-11: Particle-hole asymmetry

**Check.** The curve is strongly asymmetric between electron and hole filling. Part of this could come from the filling-dependent displacement field (A-03); the claim of asymmetry itself stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 3h
- **Summary:** The asymmetry is evident in the data.

## Group C summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-05
- Registry changes made in this phase: none
