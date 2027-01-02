# Group C: RMCD and magnetic order

### C-01: Zero-field RMCD tracks the AHE hot spot

**Check.** Fig. 2D and S8A show a zero-field RMCD patch where Rxy is finite. Temperatures differ (1.6 K against below 0.1 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two maps agree in location.

### C-02: Field-induced RMCD along the vHS arc

**Check.** Fig. 2E,F and S8 show RMCD growing along an arc within tens of mT, as "consistent with" an enhanced susceptibility. The arc resembles the calculated vHS line.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The arc-shaped susceptibility enhancement is directly seen.

### C-03: Regime not governed by magnetization alone

**Claim (verbatim).** "Combined transport and reflective magnetic circular dichroism measurements indicate that this regime is not governed by magnetization alone" (Abstract)

**Internal evidence.** The argument (p.4) is that at finite field RMCD spreads along the arc while Rxy stays in the hot spot. Both maps are shown. The comparison is of a Hall resistance with a magnetization proxy. Rxy ≈ σxy·ρxx² when the Hall angle is small, and Rxx differs by about a factor of ten between the hot spot (≈10 kΩ) and much of the arc (≈1 kΩ; Fig. 2A, S6). At equal σxy, Rxy outside the pocket would be up to about 100 times smaller, below a ±2 kΩ colour scale.

**Literature.** The anomalous Hall resistivity depends on ρxx as well as M [C-010]. A Hall signal that is not proportional to M also arises from inhomogeneous AHE [C-001].

**Alternatives.** The ρxx weighting above; the temperature difference (1.6 K against below 0.1 K, P-13); sign-compensating Berry curvature in a polarized metal. None is excluded. No σxy map is shown.

**Standard practice.** Compare σxy, not Rxy, with M at one temperature (P-11, P-13).

**Strongest reading.** Rxy is not proportional to RMCD across the D–ν plane. At zero field the two hysteretic regions agree (C-01).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2A,B,D–F, p.4; C-010
- **Would settle it:** σxy(ν, D) maps at 20 and 100 mT, with RMCD and transport at the same temperature.
- **Summary:** Different phase boundaries in Rxy and RMCD follow partly from Rxx and do not show a second order parameter.

### C-04: Hysteresis window and TC

**Check.** S9 shows RMCD hysteresis between about -0.95 and -0.88, with TC from 1.7 to 2.4 K and error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loops and TC extraction are shown with the criterion.

### C-05: Negative Curie-Weiss temperature near ν = -1

**Claim (verbatim).** "Near ν = −1, TCW is negative, indicating antiferromagnetic interactions between local moments." (p.4)

**Internal evidence.** Fig. 2H and S10E give TCW ≈ -0.1 ± 0.15 K at ν = -1.00 (read from the plot), which includes zero; it is +0.1 K at -0.99. It is clearly negative only below about -1.01, down to -1.3 K at -1.06, and again above about -0.87. Fits use T from 1.7 to 14 K, so |TCW| ≈ 0.1 K is a long extrapolation. The fit window is not stated and no variation of it is shown (P-2, P-6). Some curves in S10D bend at low T.

**Literature.** The method follows refs. [15, 44, 45]; not opened.

**Alternatives.** A non-interacting or itinerant paramagnet (TCW ≈ 0); a temperature-independent RMCD background, which shifts the intercept; a temperature-dependent optical resonance, since RMCD is read at one photon energy.

**Standard practice.** State the window, subtract or fit a constant term, and show the spread of TCW over windows.

**Authors' reply.** "Near ν = −1" covers -1.06 to -1.01, where the error bars exclude zero, and the S10 caption says TCW is negative "up to ν ≈ −1". The AFM reading of that side stands with a caveat at -1.00.

**Strongest reading.** TCW is negative for |ν| above about 1.01 and indistinguishable from zero at ν = -1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2H, S10D,E
- **Would settle it:** TCW for several fit windows with a constant term χ0, and data below 1.7 K.
- **Summary:** At ν = -1 itself the plotted TCW is consistent with zero.

### C-06: Positive TCW coincides with onset of hysteresis

**Claim (verbatim).** "Upon doping away from ν = −1, TCW becomes positive and coincides with the onset of RMCD hysteresis" (p.4)

**Internal evidence.** TCW changes sign between ν = -1.00 and -0.99 (S10E). S9A–C show no hysteresis at -0.98 or -0.96; it first appears at about -0.95. RMCD stops at 1.7 K, but transport at base temperature also shows none beyond about -0.95 (S14D).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** The two onsets should be compared with their uncertainties (P-9).

**Strongest reading.** Hysteresis appears within the range of positive TCW, some 0.04 in filling beyond its sign change.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S9A–D, S10E
- **Would settle it:** A statement of both onset fillings with uncertainties.
- **Summary:** The sign change and the hysteresis onset differ by about four filling steps.

### C-07: Correlated intervalley-coherent antiferromagnetic state

**Claim (verbatim).** "but instead emerges from a correlated intervalley-coherent antiferromagnetic state" (Abstract)

**Internal evidence.** Near ν = -1: Rxy = 0 and RMCD linear through zero at zero field (Fig. 4B,C), a field-driven step in Rxy with Rxx maxima (Figs. 3A,B, S14E) that fades by a few kelvin (S15G–I), and TCW near zero (C-05). No measurement is sensitive to intervalley coherence, three-sublattice order or a wavevector (P-14). Hartree-Fock finds an intervalley-coherent solution, at D/ε0 = 300 mV/nm and with parameters not tied to the device.

**Literature.** Models of tWSe2 and tMoTe2 find 120° intervalley-coherent states [C-005, C-006]. This makes the state a candidate; it does not show it in this device.

**Alternatives.** A paramagnetic correlated metal with a field-induced metamagnetic or Lifshitz-type transition; a trivial insulator or semimetal with valley-balanced filling; another compensated order (stripe, valley-balanced density wave). The zero-field observations do not separate them. The fading field-induced feature does show that some low-temperature correlation is involved.

**Standard practice.** Tier 3 needs a probe of the order parameter: local spin or valley texture, magnon or superlattice-sensitive signatures, or at least a thermodynamic phase boundary (P-7).

**Strongest reading.** A low-temperature state without net moment near ν = -1, separated from a polarized state by a field-driven transition; IVC-AFM is a theoretically motivated candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2H, 3A,B, 4B,C, S10, S15; C-005, C-006
- **Would settle it:** A measurement sensitive to in-plane 120° order or intervalley coherence (for example a moiré-scale local probe or magnon transport) at ν = -1.
- **Summary:** A compensated state is shown; its intervalley-coherent antiferromagnetic character is inferred from theory.

### C-08: 3 K onset consistent with antiferromagnetic ordering

**Claim (verbatim).** "The temperature dependence of the low-field Hall response (Supplementary Fig. S15) shows an onset scale around ~3 K, consistent with antiferromagnetic ordering." (p.5)

**Internal evidence.** S15I shows the field-induced Rxy fading smoothly with T; no sharp onset and no criterion for 3 K.

**Literature.** The cited tWSe2 work reads AFM from transport in a similar way [C-007].

**Alternatives.** Any correlation scale of a few kelvin, including ferromagnetic fluctuations (TC ≈ 2 K nearby).

**Standard practice.** A stated criterion, and a probe of order (P-14).

**Strongest reading.** The low-field features disappear on a scale of a few kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S15
- **Would settle it:** A defined onset temperature and an order-sensitive measurement.
- **Summary:** The temperature scale does not identify the kind of order.

### C-09: Doping gives a canted phase

**Claim (verbatim).** "that evolves with doping into a canted phase" (Abstract)

**Internal evidence.** For -0.95 < ν < -0.88 there is a small remanent RMCD (about 2.5 % against about 15 % at 1 T, Fig. 4C) and AHE hysteresis; TCW ≈ +1 K. Canting of a 120° state is not observed; no in-plane component is measured.

**Literature.** Hartree-Fock for tMoTe2 finds canted valley-polarized/coherent states [C-006], there as a function of displacement field.

**Alternatives.** Weak or partial valley ferromagnetism in a metal; phase coexistence of polarized and unpolarized regions, which the nanoSQUID maps allow (E-04).

**Standard practice.** In-plane field dependence or a local probe to distinguish canting from coexistence (P-14).

**Strongest reading.** Doping away from ν = -1 produces a weakly ferromagnetic state with a small remanent moment.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Figs. 4C, S9, S16
- **Would settle it:** Evidence of coexisting in-plane order and out-of-plane moment in the same region of the sample.
- **Summary:** A small remanent moment is shown, not that it arises from canting.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07, C-09
- Registry changes made in this phase: none
