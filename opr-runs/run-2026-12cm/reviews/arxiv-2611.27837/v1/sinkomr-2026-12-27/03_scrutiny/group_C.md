# Group C: Observed coupling

### C-01: a cavity-magnon material with 0.1-1 GHz coupling

**Claim (verbatim).** "...establishing magnon-photon interaction with coupling rates in the order of 0.1-1 GHz." (abstract)

**Internal evidence.** STO-side maps show clear avoided crossings (Figs. 4a,b, 5e,f, S13) that move with the cavity modes as temperature changes; Fe-side maps show slope and intensity modulations at cavity frequencies (Fig. 3, S18). The crossing widths in Fig. 5f are of order 1 GHz.

**Literature.** The phenomenology matches established coherent and dissipative coupling [C-002], [C-003].

**Alternatives.** Cavity-background distortion of the line shape can mimic weak features but not the large STO-side anticrossings.

**Standard practice.** A fit would give better values (P-11); the order of magnitude does not need it.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5, S13; C-002
- **Summary:** Anticrossings of order 1 GHz at cavity frequencies are plainly visible.

### C-02: linewidth excess

**Claim (verbatim).** "...the linewidth of these resonance curves (µ0 ∆H0 ≈ 34 mT) is substantially larger than for the reference sample (µ0 ∆H0 ≈ 4 mT)." (p. 6)

**Internal evidence.** 4 mT is the reference value at 300 K (Fig. 2e). The maps being discussed are at 50, 30 and 5 K, where the reference is 8-9 mT. No linewidth data or temperature are given for the 34 mT. Lines in Fig. 3 are clearly much broader than in Fig. 2f.

**Strongest reading.** The STO/Fe lines are several times broader than the reference (about 4 times if 34 mT is a low-temperature value, not 8).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e, sec. 4.1
- **Would settle it:** both linewidths against temperature on one plot.
- **Summary:** Broadening is real, but the reference value quoted is the 300 K one, about half its low-temperature value.

### C-03: attribution to cavity radiative damping

**Claim (verbatim).** "...this can be attributed predominantly to an additional radiative magnon decay rate induced by the STO resonant cavity" (p. 6)

**Internal evidence.** The sole evidence is the comparison with a film on a different substrate (C-02), whose anisotropy appears to differ (B-04). "Identical except for the substrate" therefore includes the film's strain, mosaic and magnetic inhomogeneity. The excess is in mu0 dH0, the zero-frequency intercept; no dependence of the width on the cavity mode positions is shown.

**Literature.** Yao et al. [C-001], the cited source, writes the linewidth as inhomogeneous broadening mu0 dH0 plus Gilbert damping plus a separate radiative term proportional to the photon density of states at the frequency. It supports the existence of the mechanism in a YIG-sphere waveguide cavity, not the assignment of an intercept excess to it.

**Alternatives.** Inhomogeneous broadening on the bulk crystal (STO is tetragonal and twinned below about 105 K, recalled and not verified here; surface quality); eddy-current and CPW-proximity broadening differences from mounting. None is tested.

**Standard practice.** Linewidth against frequency showing maxima at cavity modes, or the same film with the cavity suppressed (P-12).

**Strongest reading.** The film on bulk STO has broader lines; cavity radiative damping may contribute an unknown part. The abstract and sec. 6 do not use the attribution; coupling rests on Figs. 3-5.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: sec. 4.1, Fig. 2e,f; C-001
- **Would settle it:** dH(f, T) resolved across cavity modes, plus VSM/XRD of both films.
- **Summary:** A different-substrate comparison cannot isolate cavity damping from inhomogeneous broadening; the cited source treats them as separate terms.

### C-04: slope suppressions at cavity modes

**Check.** In Fig. 3d-f the slope minima align with the cavity dips within about 0.2 GHz at 50, 30 and 5 K. The slope-extraction procedure is not described (P-7), but the features are large and also visible in the maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d-f
- **Summary:** Slope minima line up with the independently measured cavity dips.

### C-05: predominantly dissipative interaction (Fe side)

**Claim (verbatim).** "...forming an open cavity system that exhibited predominantly dissipative interaction." (p. 13)

**Internal evidence.** The slope is suppressed, not enhanced, at each cavity frequency and the two branches' intensities peak on opposite sides of it (Figs. 3, S18). For weak coupling with magnon width above photon width, an eigenvalue calculation gives a slope reduction for imaginary coupling and a slight increase for real coupling, so the sign favours a dissipative component. No level coalescence is seen, and no spectrum is fitted to separate J from Gamma.

**Literature.** Dissipative coupling produces level attraction and is described by J - i Gamma [C-002], [C-003].

The paper's simulation with a dissipative term (Fig. 5a) reproduces a local slope suppression, which supports the sign but is not a fit.

**Alternatives.** Phase mixing between the CPW signal and the cavity background (the paper itself notes multiple reflections and asymmetric lines, p. 11) can shift the apparent resonance near each mode. Not excluded.

**Standard practice.** Complex S21 fits with a line-shape phase, giving J and Gamma with uncertainties (P-5, P-10).

**Strongest reading.** Fe-side features are consistent with a dissipative component; that it predominates is indicated, not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S18, sec. 5; C-002
- **Would settle it:** complex line-shape fits, or a control that varies the radiative coupling and follows J and Gamma.
- **Summary:** Slope suppression is consistent with dissipative coupling, but line-shape distortion is not excluded and no fit separates the terms.

### C-06: avoided crossings (STO side)

**Check.** Figs. 4a,b, 5e,f and S13 show clear anticrossings at the cavity frequencies from 20 K to 300 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5, S13
- **Summary:** Anticrossings are directly visible and track the cavity modes.

### C-07: rates exceed mode spacing at low temperature

**Check.** With the paper's own eps(T) the bare thickness-mode spacing is 2.2 GHz at 5 K, above g = 0.8 GHz and about equal to kappa_m = 2 GHz. The observed STO-side spacing at 20 K is smaller (about 1.4-1.5 GHz, ± 0.3, read from Fig. S13c), so a damping rate of 2 GHz can exceed it, but a coupling of 0.8 GHz does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S13, sec. 4.3, Fig. 2d
- **Would settle it:** measured spacings and widths against temperature.
- **Summary:** Damping can exceed the observed spacing; the quoted coupling rate does not.

### C-08: fading as evidence of cavity-mediated excitation

**Claim (verbatim).** "...the intensity reduction provides indirect evidence that the excitation of ferromagnetic precession in the Fe film for this configuration is mediated by the STO cavity resonances" (p. 8)

**Internal evidence.** The intensity drops below 20 K (Fig. S13a,b). The anticrossings themselves show cavity involvement.

**Alternatives.** Temperature-dependent STO loss, Fe or Ti resistivity, or redistribution of the microwave field in a medium of permittivity near 19000 would also change a directly driven signal. None is measured.

**Strongest reading.** The fading is compatible with cavity mediation and does not by itself show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: sec. 4.2, Fig. S13
- **Would settle it:** the same film on a non-resonant spacer of equal thickness measured against temperature.
- **Summary:** A temperature-dependent loss or field redistribution would give the same fading.

### C-09: Nb sharpening above Tc

**Check.** At the same 10 K, above Tc = 8.7 K, the Nb sample (Fig. S14a) shows much stronger lines than STO/Fe (Fig. S13b). The two are different samples (the Nb one has no Ti cap), one of each.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S13b, S14a
- **Summary:** Stronger modes are seen with Nb already in the normal state.

### C-10: sheet resistance as the cause

**Check.** No sheet resistance of either stack is measured; an 85 nm Nb layer probably lowers it, but the two samples also differ in cap and processing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: sec. 4.2
- **Would settle it:** four-probe sheet resistance of both stacks at 10 K.
- **Summary:** No resistance data; other sample differences are possible.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-05, C-06
- Registry changes made in this phase: none
