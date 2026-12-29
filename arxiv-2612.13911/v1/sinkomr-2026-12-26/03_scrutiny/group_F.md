# Phase 3: Group F

### F-01: Lasing near 1.31 eV

**Check.** Fig. 4c–e: line at about 1.304 eV appears above threshold, FWHM falls from 55 to 3 meV, output slope rises about fivefold. Coherence, end-facet emission and mode spacing are not shown (P-16); they would strengthen it. Shown for one wire.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One wire shows a kink, linewidth collapse and a polarized narrow line.

### F-02: Threshold 444 µJ/cm2

**Claim (verbatim).** "…with threshold as low as around 444 uJ/cm2…" (Abstract)

**Internal evidence.** Fig. 4e is annotated 459; the text says 460; abstract, introduction and conclusion say 444. Between 375 and 500 µJ/cm2 there is no data point, so the threshold is bracketed only to that interval. Calculation: at fixed pulse energy F ∝ 1/d², so reading 1.2 µm as FWHM of a Gaussian, 1/e² diameter or top-hat changes F by up to about a factor of 2.

**Defence (Phase 7).** The conclusion gives 444 as the lowest value "across the NWs measured", and p. 10 calls the plotted wire representative. 444 is 3% below 459, far less than the interval (375–500) that brackets the fit. "Around 444" therefore stands to the precision of the data. The 444/459 mismatch and the undefined spot size are caveats to report, not a failure of the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; p. 11; Conclusion
- **Would settle it:** Show the L-L data for the 444 wire, the thresholds of all wires measured, and the measured spot profile.
- **Summary:** The plotted wire gives 459, within 3% of "around 444"; the 444 data are not shown and the spot definition is not stated.

### F-03: Q factor 408

**Claim (verbatim).** "…and highest Q factor being 408…" (Abstract)

**Internal evidence.** 1.305 eV / 3.2 meV = 408 (text also gives 406). Fig. 4e shows about 3.0 meV at 640 µJ/cm2 (±0.5), so 408 is not clearly the maximum even for this wire. No distribution over wires and no spectral resolution is given.

**Alternatives.** The width above threshold is affected by carrier density, heating and mode competition, so it is not the passive cavity linewidth (p. 11 calls it a "cavity Q factor").

**Defence (Phase 7).** The Fig. 4 caption and p. 11 define the number: E/ΔE of the 3.2 meV lasing line at 790 µJ/cm2, and the conclusion says Q factors reach 408 "across the NWs measured". The arithmetic holds. A narrower point elsewhere (about 3.0 meV) would only raise Q. No conclusion of the paper depends on 408 being a passive cavity Q or an exact maximum, so these are caveats.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,e; Conclusion
- **Would settle it:** Linewidth statistics over several wires with instrument resolution, and the linewidth just below threshold.
- **Summary:** 408 follows from the 3.2 meV lasing line; it is an above-threshold emission Q, with no spectral resolution or multi-wire data given.

### F-04: Anisotropy tuned by the cavity

**Claim (verbatim).** "…with polarization anisotropy tuned by the geometric optical cavity." (Abstract)

**Internal evidence.** Fig. 4f shows two different patterns for one wire. There is no second geometry, no mode calculation and no dimensions for this wire.

**Alternatives.** Mode confinement factor, Ag-surface proximity and the wire's dielectric anisotropy could each set the direction.

**Strongest reading.** The lasing line is linearly polarized with an orientation different from the spontaneous emission.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f
- **Would settle it:** Polarization of lasing wires with different widths and on both substrates, with mode simulations.
- **Summary:** SE and lasing polarizations differ in one wire; no cavity geometry was varied or modelled.

### F-05: Which emission is along the wire

**Claim (verbatim).** "…spontaneous emission … maximum intensity with polarization along the NW length. … lasing … preferred polarization orthogonal to the NW length." (p. 11)

**Internal evidence.** Caption: 0° is parallel to the NW. Lasing radii are 161 and 145 at 0° and 180° against 42 and 51 at 90° and 270° (degree of linear polarization about 0.5). Spontaneous emission is 96 and 69 at 0° and 180° against 134 and 151 at 90° and 270°. The scan runs from 0° to 360° (half-wave plate 0–180°), so 0° and 360° are the same analyser state: lasing reads 161 and 110, SE 96 and 68, a drift or noise of 30–40%. The pattern survives it: every lasing value along the wire (110–161) is above those across it (42–54), and every SE value along it (68–96) is below those across it (134–151).

**Alternatives.** A swapped legend or a 90° offset in the angle axis would reconcile text and figure; the paper does not let a reader decide which.

**Strongest reading.** The two emissions have roughly perpendicular to strongly differing preferred axes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4f and caption
- **Would settle it:** Republish Fig. 4f with the wire orientation measured in the lab frame; correct the text, legend or caption.
- **Summary:** Fig. 4f with its caption shows the reverse: lasing is strongest along the wire, spontaneous emission across it.

### F-06: TE-like mode

**Claim (verbatim).** "…transverse-electric-like, with preferred electric along the width of the NW." (p. 11)

**Internal evidence.** The inference takes the direction stated in the text, which the figure does not show. A guided mode's far-field polarization through a 0.65 NA objective also needs modelling.

**Literature.** Reference 19 studies lead halide wires [C-001] and cannot fix the mode here.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: Fig. 4f and caption
- **Would settle it:** Correct orientation data plus a mode simulation for the wire's cross-section on SiO2/Ag.
- **Summary:** As captioned, Fig. 4f puts the lasing field along the length, not the width.

### F-07: Lasing only on silver

**Check.** Fig. 4a shows no line to 790 µJ/cm2 on SiO2/Si (b to 1080), above the 460 threshold on Ag. That is one wire each; the substrate-level statement is not established by it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Report how many wires on each substrate were pumped and how many lased.
- **Summary:** Shown for one wire each; the number of wires tried is not given.

### F-08: Proposed cause: smoother surface

**Claim (verbatim).** "The smoother SiO2/Ag surface could favor … NWs with fewer defect densities and smoother facets…" (p. 11)

**Internal evidence.** Nothing measured. Heat removal through 100 nm SiO2 to metal versus 300 nm SiO2 is a further, unmentioned difference (speculation).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** AFM roughness of both substrates and lifetimes of wires on each; transfer wires from one substrate to the other.
- **Summary:** No roughness, facet or defect measurement; the statement is offered as a possibility.

### F-09: Multi-exciton states

**Claim (verbatim).** "…broadening and blue shifting … suggests the activation of multi-exciton states…" (p. 11)

**Internal evidence.** The lasing-line width rises only from about 3 to 4 meV. Heating [C-004], carrier-induced index change and mode competition give the same trend.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e; C-004
- **Would settle it:** Repetition-rate and time-resolved measurements.
- **Summary:** No measurement separates multi-exciton states from heating or carrier-density effects.

### F-10: Low-fluence PL energies

**Check.** Room-temperature 1.33 eV minus 0.35 meV/K × 290 K [C-004] gives about 1.23 eV, close to 1.24. Reference 29 itself was not accessible. On SiO2/Ag the low-fluence band is broad and flat-topped, so "1.26" is approximate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 1.24 eV fits the known CsSnI3 gap shift with temperature.

## Group F summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-05
- Registry changes made in this phase: none
