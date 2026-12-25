# Group B: Josephson effect at zero field

### B-01: Josephson effect over 2 µm

**Check.** Fig. 3 shows zero differential resistance that disappears on warming, and Figs. 4-5 show suppression by field. The 2 µm is the lead separation. Whether the superconducting link is itself 2 µm long is a separate question (B-07). A shorter local link between the leads would also give zero resistance; this bears on B-07 and D-03, not on the observation between the two contacts. P-12: the number of junctions measured is not stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Zero resistance, temperature and field suppression are shown for leads patterned 2 µm apart.

### B-02: Temperature range

**Check.** Fig. 3(b): zero resistance at 3.4 K, small finite value at 4.1 K, a dip at 7.3 K, flat at 11.3 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3(b) shows this sequence.

### B-03: Temperature independence below 1.2 K

**Check.** The four curves in Fig. 3(a) agree in zero-resistance width and main peak positions. The offsets prevent a finer comparison. The paper attributes this to the Nb critical temperature; for a long junction Ic also depends on the Thouless energy, so that explanation is incomplete.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The offset curves coincide in zero-resistance width and peak positions.

### B-04: Device stability

**Claim (verbatim).** "Both the zero-resistance region and the resonant peaks’ positions well coincide at 30 mK – 1.2 K, demonstrating also the stability of our Nb-Ti2MnAl-Nb devices." (III, p.3; Figs. 3, 4, 5)

**Internal evidence.** The curves within Fig. 3(a) agree. Across figures they do not: zero-resistance half-width about 0.19 mA and resistance about 9 Ω (30 mK, Fig. 3a) against about 0.09 mA and 18-20 Ω (1.4 K, Fig. 3b; Fig. 4 gives the same 0.085-0.09 mA). A 0.2 K step cannot plausibly halve Ic and double the normal resistance when 30 mK to 1.2 K changes nothing. The figures therefore show a different device, contact pair or cooldown state, which the paper does not say. In addition smoothed Ic at zero field is about 52 µA in Fig. 5(a) and 80 µA in Fig. 5(b).

**Alternatives.** Different cryostats or cooldowns (dilution fridge below 1.2 K, p.3) could explain it; the device would then not be stable between cooldowns, or the data are from different junctions. Fig. 3's caption names one junction.

**Standard practice.** P-2, P-5: each panel needs its device and cooldown identified.

**Strongest reading.** The curves coincide, and the device is stable, within the 30 mK to 1.2 K run (Fig. 3(a)).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 3b, Fig. 4, Fig. 5
- **Would settle it:** Device and cooldown labels for Figs. 3-5, and zero-field curves repeated between field orientations.
- **Summary:** Stable within the 30 mK-1.2 K run only; Fig. 3(a) gives about twice the zero-resistance current and half the resistance of the 1.4 K data.

### B-05: Resonances as multiple Andreev reflection

**Claim (verbatim).** "The dV /dI(I) resistive branches demonstrate a set of resonances, which usually belong to multiple Andreev reﬂection59." (III, p.3; Fig. 3(a))

**Internal evidence.** Integrating Fig. 3(a) roughly: at 0.75 mA with about 9 Ω beyond a 0.19 mA supercurrent the voltage is about 5 mV, while 2Δ/e is about 2.7 mV (Δ = 1.76 kB x 9 K = 1.37 meV).

**Alternatives.** Vortex motion, local critical currents of the Nb film, or magnetic excitations (the interpretation of ref. 37) can give dV/dI peaks.

**Standard practice.** P-10: plot against V and index the peaks at 2Δ/ne.

**Strongest reading.** Resonances exist; only those below 2Δ/e could be MAR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** dV/dI against V with peak indexing.
- **Summary:** Resonances are shown, but many sit at voltages above 2Δ/e, where subharmonic gap structure does not occur.

### B-06: No Nb short

**Claim (verbatim).** "it is diﬃcult to expect the parasite shorting of Nb leads for 2 µm distances. If the Nb short circuit existed, Ic would be almost independent of the magnetic ﬁeld within the given range28" (IV, p.5)

**Internal evidence.** Zero resistance vanishing above about 3.4 K (Nb Tc 9 K) and by about 1 T excludes a continuous Nb strap. But eIcRn is about 1.6 meV (0.19 mA x 9 Ω, or 0.09 mA x 18 Ω), about 1.2 Δ. A diffusive long junction has eIcRn = 10.82 E_Th at T=0 with E_Th much smaller than Δ [C-016]. Reaching 1.6 meV needs E_Th of order 0.15 meV or more, i.e. D = E_Th L^2/ħ of order 0.9 m^2/s for L = 2 µm, far above what a disordered metal gives. For a ballistic channel E_Th = ħv/L is about 0.07-0.3 meV for v = 2e5-1e6 m/s. Both are estimates; a parallel normal path only lowers the device IcRn.

**Literature.** Ref. 67, cited for the asymmetry a short would produce, is a SnTe nanowire study in which no such statement was found [C-012]; ref. 28 (Mn3Ge junctions) does state that a short would leave Ic nearly field-independent, the test used here [C-014].

**Alternatives.** A short constriction, a metallic protrusion or an interdiffused region bridging part of the 2 µm gap under the pressed flake would give large IcRn and field and temperature dependence.

**Standard practice.** P-6, P-14: a length series across the eight leads or a reference gap without flake.

**Strongest reading.** There is no continuous superconducting Nb short.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4; C-016; C-012
- **Would settle it:** Ic and Rn for several gap lengths on the same lead pattern, or imaging of the gap after lift-off of the flake.
- **Summary:** A continuous Nb bridge is disfavoured by the field and temperature data; a short or local weak link is not, and IcRn points to one.

### B-07: No bulk Josephson current

**Claim (verbatim).** "one cannot expect the bulk Josephson current for 2 µm long Nb-Ti2MnAl-Nb junctions68,69, because of much smaller bulk coherence length ξ << L." (IV, p.5)

**Internal evidence.** ξ << L is asserted. Refs 68 and 69 are general SNS theory and Nb-Cu-Nb experiment [C-016]; they carry no number for Ti2MnAl. The statement is plausible for a disordered bulk metal, but it is the step that assigns the supercurrent to the surface.

**Literature.** Ref. 69 gives the long-junction law in terms of E_Th = ħD/L^2 [C-016].

**Strongest reading.** Bulk transport over 2 µm is expected to be weak if the bulk is strongly diffusive.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: IV, p.5; C-016
- **Would settle it:** Measured resistivity and Hall density giving D and ξ, or a thickness or bulk-etch comparison.
- **Summary:** No coherence length, resistivity or mean free path is given for these crystals.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06
- Registry changes made in this phase: none
