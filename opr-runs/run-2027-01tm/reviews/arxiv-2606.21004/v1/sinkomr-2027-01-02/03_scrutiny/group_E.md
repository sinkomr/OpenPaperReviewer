# Phase 3: Group E, Doped insulator, abs(v) > 1

### E-01: Ferromagnetism only on the over-doped side

**Claim (verbatim).** "The RMCD hysteresis only emerges at doping slightly above v = -1 and vanishes for the underdoped regime." (p. 4, Fig. 3; abstract)

**Internal evidence.** Fig. 3a shows no loop at -1 and loops at -1.2 to -1.4. Fig. 3b,c stop at v = -1, so absence for abs(v) < 1 rests on the D = 0 row of Fig. 1c and on ED Fig. 1b, which extends to -0.9.

**Literature.** Kinetic asymmetry about a triangular insulator is known [C-006].

**Alternatives.** Inhomogeneity could smear the onset; it does not create the asymmetry.

**Standard practice.** Second device replicates (P-13). Extending Fig. 3b to abs(v) < 1 would show the control directly (P-5).

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; Fig. 1c; ED Fig. 1b
- **Summary:** Loops open beyond v = -1 in two devices; the underdoped side is covered by the map, not by Fig. 3b.

### E-02: Dome in coercive field and Curie temperature

**Check.** Fig. 3b,c,e show the dome. The text gives a maximum Tc of ~3.5 K and the captions of Fig. 3c and ED Fig. 2b ~3.8 K (P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c,e
- **Summary:** Dome with maximum near -1.2 is clear; the quoted maximum Tc varies between 3.5 and 3.8 K.

### E-03: Four observables with the same dependence

**Claim (verbatim).** "Remarkably, these four independent observables exhibit the same doping dependence." (p. 5, Fig. 3e)

**Internal evidence.** In Fig. 3e the Tc axis is not zero-based: 4, 3 and 2 K tick positions put the bottom of the plot near 1.7 K, just above the 1.6 K base temperature, where the other curves have their zero. This maps Tc - 1.7 K, not Tc, onto the normalized signals. Read at v = -1.1, Tc is about 3.0 K (0.77 of its maximum of about 3.9 K), against about 0.59 for saturated RMCD, 0.43 for ΔRMCD and 0.38 for the coercive field; (Tc - 1.7 K)/(max - 1.7 K) is 0.60. The coercive field is narrower and has a shoulder near -1.3.

**Literature.** None.

**Alternatives.** A common offset and normalization makes any set of domes with shared endpoints look alike.

**Standard practice.** All four come from RMCD on one device, so they are not independent measurements (P-8). Plot Tc from zero or state the offset (P-7).

**Reply considered.** Tc cannot be read below the 1.6 K base temperature, so that floor is a natural baseline; but the difference at -1.1 is far from the floor, and the paper does not state the offset.

**Strongest reading.** All four rise from about v = -1, peak near -1.2 and fall toward -1.4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** Replot Tc/Tc,max from zero with uncertainties beside the other three.
- **Summary:** All four peak near -1.2, but Tc is drawn with an offset axis and the coercive field has a different shape.

### E-04: A single energy scale

**Claim (verbatim).** "these observables are governed by a common underlying energy scale that sets the intrinsic stability of the ferromagnetic state." (p. 5; Fig. 3 caption)

**Internal evidence.** The only support is E-03.

**Literature.** None.

**Alternatives.** Saturated and remanent RMCD also track the magnetized fraction and optical response at the probe wavelength; coercivity depends on anisotropy and domains. Their co-variation is expected without a single energy scale.

**Standard practice.** A scaling test (for example loops collapsing in H/Hc and T/Tc) would be needed (P-6).

**Strongest reading.** The observables are correlated across the dome.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 3e
- **Would settle it:** A scaling collapse of M(H,T) across fillings using Tc(v) alone.
- **Summary:** Similar dome shapes, partly produced by the axis offset, do not establish one energy scale.

### E-05: Weak exchange at v = -1

**Claim (verbatim).** "yields a nearly vanishing Curie-Weiss temperature. This indicates a very weak exchange interaction between the local moments." (p. 5, Fig. 3d)

**Internal evidence.** A least-squares line through the 18 points recovered from the Fig. 3d image gives θ = 0.1 ± 0.2 K (standard error).

**Literature.** Ref 37 reports abs(θ) about 2 K for a related triangular Mott insulator [C-002], so near zero is small but not implausible.

**Alternatives.** An RMCD slope proportional to susceptibility assumes a temperature-independent optical response.

**Standard practice.** Fit range and weighting should be stated (P-16).

**Strongest reading.** Exchange below the resolution of about 0.5 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Refitting the plotted points gives 0.1 ± 0.2 K.

### E-06: 120 degree order at v = -1

**Claim (verbatim).** "at 𝜈 = −1 the system likely forms a frustrated 120 degree frustrated antiferromagnetic state" (p. 5, Fig. 3d inset)

**Internal evidence.** ED Fig. 2c shows linear RMCD at 3-9 K; θ is about 0 (E-05). Lowest temperature 1.6 K.

**Literature.** 120 degree order is the textbook ground state of the triangular Heisenberg model; not checked against refs 27, 28.

**Alternatives.** A paramagnet of nearly free moments fits the data equally.

**Standard practice.** Order cannot be shown by susceptibility alone (P-8).

**Strongest reading.** Hedged expectation from theory; nothing later depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; ED Fig. 2c
- **Would settle it:** A spin-sensitive probe below the exchange scale, or present it as expectation.
- **Summary:** No measurement probes spin order, and the measured exchange is consistent with zero.

### E-07: Added holes in the outer layers

**Claim (verbatim).** "At 𝐷/𝜖$ = 0, we find that the added holes reside predominantly in the top- and bottom-layer states rather than in the middle-layer Hubbard band" (p. 5, ED Fig. 6)

**Internal evidence.** ED Fig. 6 (left): a second branch appears at the high-energy resonance near v = -1 and grows on further doping.

**Literature.** Layer-selective exciton sensing is used the same way in ref 19 [C-005].

**Alternatives.** Screening of the outer-layer exciton by middle-layer carriers would shift it without outer-layer doping; a distinct trion branch argues against that.

**Standard practice.** "Predominantly" is not quantified (P-19).

**Strongest reading.** Holes beyond v = -1 go largely to outer-layer states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 6; C-005
- **Summary:** The outer-layer resonance develops a trion near v = -1 while the middle-layer response barely changes.

### E-08: Double-exchange-like mechanism

**Claim (verbatim).** "double-exchange-like ferromagnetism for | 𝜈 | > 1" (abstract; p. 5)

**Internal evidence.** The argument is: holes occupy outer layers (E-07), so single-band Nagaoka ferromagnetism is excluded, so double exchange is favoured. No exchange calculation, layer-resolved magnetization or coupling estimate is given.

**Literature.** Nagaoka-type kinetic magnetism is what ref 31 reports in a single triangular band [C-006].

**Alternatives.** RKKY or Kondo-lattice coupling between outer-layer carriers and middle-layer moments, a Stoner instability of the outer-layer bands, and mixed-layer bands all give a dome on doping. Double exchange needs a ferromagnetic on-site coupling large compared with the itinerant bandwidth; between different layers neither is shown.

**Reply considered.** "Double-exchange-like" and "favored" (p. 5) hedge, and might cover any carrier-mediated coupling. The Fig. 3 title and the section heading state double exchange outright, and the exclusion given addresses only Nagaoka ferromagnetism.

**Standard practice.** A mechanism claim normally estimates the coupling or tests a distinguishing dependence (P-6).

**Strongest reading.** Ferromagnetism on doping with itinerant holes mainly outside the moment-carrying layer; the exchange mechanism is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 6; p. 5; C-006
- **Would settle it:** Estimate the interlayer exchange and bandwidths from the model, or measure layer-resolved magnetization and its D dependence.
- **Summary:** Carriers in other layers plausibly mediate the order; the data do not single out double exchange.

### E-09: Layer-selective charge-transfer insulator

**Check.** If the gap edge on the hole-adding side lies in the outer layers while the moments sit in the middle layer, the label follows. The wording is hedged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 6
- **Summary:** Follows, as a suggestion, from holes entering other layers beyond the gap.

## Group E summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
