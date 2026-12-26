# Group C: Neutron powder diffraction

Re-read before this group: Sec. 2.4, Sec. 3.4 (pp. 9–12), Fig. 5, Fig. 6, Fig. S4 (page images viewed at 100 dpi).

### C-01: 30 K Echidna data fit Amam + minor NiO

**Check.** Fig. 5(a, b) show Rietveld fits over 10–160° with difference curves that are small compared with the strong reflections, although with visible residuals at the strongest peaks (~45°, ~65°, ~95°). No agreement indices, refined parameters or excluded regions are given (P-44), so "well fitted" rests on the plots. No unindexed reflections of other phases are visible at 30 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Extra peaks grow on cooling

**Claim (verbatim).** "Using the high-intensity diffractometer Wombat and 2.4153 Å neutron beam, we observed enhancement of three extra peaks with cooling" (Sec. 3.4, p. 11)

**Internal evidence.** The insets of Fig. 5(a, b) overlay ~30 K and ~3 K patterns: extra intensity appears as a doublet near 29–31° and a weaker feature near 48° (red arrows), in both samples. Fig. 5(c, d) show the integrated area of the doublet rising on cooling, with error bars said to be smaller than the symbols. Converted to d-spacing, the doublet centre (30°) is at d ≈ 4.67 Å and the 48° feature at d ≈ 2.97 Å; at the Echidna wavelength these fall at 2θ ≈ 25.3° and 40.3°, which is where the 8 T difference patterns (Fig. 6, Fig. S4 at 8 K) show negative dips. Two instruments therefore see the same d-spacings, which supports a real sample signal. The features are weak (a small fraction of the nearby nuclear peaks), and the counting statistics are not stated (P-23).

**Literature.** None needed.

**Alternatives.** Instrument or cryostat spurions would not change between 30 K and 3 K, nor be suppressed by field; temperature dependence argues against them (P-36). An empty-can or background measurement is not reported (optional).

**Standard practice.** Temperature difference patterns (3 K − 30 K) with error bars would show the extra intensity directly (P-10). Optional for this observation.

**Strongest reading.** As stated: additional scattering at d ≈ 4.4–4.9 Å and ≈ 3.0 Å grows on cooling in both samples.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 insets, Fig. 5(c, d), Fig. 6(b), Fig. S4

### C-03: Long-range magnetic order below ~13 and 11 K (headline)

**Claim (verbatim).** "additional magnetic peaks in neutron diffraction patterns indicate that both samples develop long-range magnetic order below ~13 and 11 K, respectively." (Abstract; Sec. 3.4; Sec. 5)

**Internal evidence.** Three kinds of data point to magnetic order: χ(T) anomalies at 13.2 and 10.7 K (B-05), a field response that vanishes above TN (B-06), and extra neutron scattering that grows on cooling (C-02) and is suppressed by 8 T (C-07). That is two independent techniques (P-13), and together they show a magnetic state forming at low temperature in both samples.

What the neutron data do not show:
1. *Long range.* The doublet components have FWHM 1.21(1)° and 1.42(1)°, fitted as temperature-invariant. The instrumental resolution of Wombat at this angle is not stated, and no comparison with nuclear peak widths is made; in the insets the nuclear reflections at ~27° and ~37° look narrower than the magnetic doublet. Magnetic peaks broader than resolution would indicate a finite correlation length, i.e. short-range order. "Long-range" is therefore asserted, not measured (P-24).
2. *Onset temperatures.* For Tb, Fig. 5(c) shows the area rising steadily from ~21 K down to 3 K without a visible break at 13 K. For Dy, Fig. 5(d) has points from 3 to ~13 K and one at 30 K, so the onset between 13 and 30 K is not sampled (C-06). The 13 and 11 K values come from χ, not from the neutron intensity.
3. *Order parameter.* No propagation vector, magnetic structure, ordered moment or ordered volume fraction is given (P-33, P-34). With only three weak peaks the paper says further conclusions are prohibited. Without an ordered moment, the data cannot show that the bulk of the sample orders (P-30).
4. *Samples.* The NPD samples come from different batches than the VSM samples; their own χ(T) is not shown (P-52).

No heat-capacity measurement is reported (P-30).

**Literature.** [44] (C-010) interprets the anomalies of a sample of the same nominal composition as a spin glass. A spin glass does not give magnetic Bragg peaks, so the extra neutron peaks here favour static order over a canonical spin glass, but peak widths beyond resolution would also fit short-range or cluster order. Spin-glass tests (frequency-dependent ac χ, aging; C-005) were not done.

**Alternatives.** (a) Short-range or cluster order of the Ln moments (not excluded: widths not compared with resolution). (b) Order in a minority phase (see C-09). (c) Spin-glass freezing at TN′ coexisting with short-range correlations above it.

**Standard practice.** For a claim of long-range magnetic order from powder data one expects resolution-limited magnetic peaks, an indexed propagation vector and a refined structure with an ordered moment, and the temperature dependence of a magnetic peak through the transition (C-004; P-24, P-28, P-33, P-34). The paper's own conclusions say "apparent long-range magnetic order" and leave the structure unresolved.

**Strongest reading.** Both unannealed samples develop static (on the neutron time scale) magnetic correlations of the Ln moments at low temperature, giving extra Bragg-like scattering that grows on cooling and that χ places at ~13 and ~11 K. That the order is long-range, and that the neutron intensity itself sets in at those temperatures, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 5 insets and (c, d) with caption FWHM values; C-004; C-010
- **Would settle it:** The magnetic peak widths compared with the measured instrumental resolution (e.g. against nearby nuclear peaks), with the intensity measured in finer temperature steps through 10–25 K.

### C-04: Magnetic structure is incommensurate

**Claim (verbatim).** "These peaks cannot be indexed by the nuclear structures of Amam La3Ni2O7 and therefore suggest that the magnetic structure due to the respective Dy or Tb magnetic moments is incommensurate" (Sec. 3.4, p. 11)

**Internal evidence.** That the peaks are not at nuclear positions means the propagation vector is not zero (or the magnetic cell breaks the A-centring). It does not distinguish an incommensurate k from a commensurate k ≠ 0, e.g. a doubling of a cell axis. No propagation-vector search (k-search) is reported, and with three peaks the paper concedes the data are sparse.

**Literature.** Standard magnetic-structure work starts by identifying the propagation vector and then the symmetry-allowed models (C-004); that step is missing.

**Alternatives.** Commensurate k ≠ 0 structures; not tested.

**Standard practice.** A k-search over commensurate and incommensurate candidates, stating which fit the observed d-spacings (P-33).

**Strongest reading.** The magnetic order has a non-zero propagation vector; whether it is commensurate is not determined.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.4, p. 11; C-004
- **Would settle it:** A propagation-vector search on the 3 K − 30 K difference pattern, reporting all candidate k vectors that index the peaks.

### C-05: Peaks do not match Dy2O3, Tb2O3, Tb4O7

**Check.** The structural part is supported by the Echidna refinements, which leave no unindexed peaks of these oxides at 30 K (C-01). The comparison with their calculated magnetic peak positions is asserted; the positions are not shown (P-10). The magnetic structure of Tb4O7 is complex and poorly determined, which makes such a comparison less clean. The claim stands for the structural peaks and is plausible for the magnetic ones; with the ordering-temperature argument (B-08) the named oxides are an unlikely source.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a, b), Sec. 3.4 p. 11
- **Would settle it:** A figure marking the calculated nuclear and magnetic reflections of each oxide on the 3 K Wombat pattern.

### C-06: Neutron intensity increases below 13 K (Tb) and 11 K (Dy)

**Claim (verbatim).** "the integrated double-peak area vs. temperature plots are given in Figs. 5 (c, d) for the Tb and Dy samples before annealing, showing a marked increase as the possible AFM order develops below 13 K and 11 K" (Sec. 3.4, p. 11)

**Internal evidence.** Fig. 5(c) (Tb, read from the plot): the area is flat from ~30 K to ~23 K, then rises gradually from ~21 K, with no change of slope at 13 K; most of the increase is below ~15 K. Fig. 5(d) (Dy): points from 3.5 to 13 K fall on a near-straight line, plus one point at 30 K; there are no data between 13 and 30 K, and nothing marks 11 K. The y axes are in arbitrary units without zero offset information, and the area includes any temperature-dependent background in the 28.25–31.50° window (P-22). The peak widths were fixed as temperature-invariant, a choice that can bias the area near the onset (P-11).

**Literature.** None needed.

**Alternatives.** Short-range correlations building above TN would give the gradual Tb rise; a sloping background would add a linear term.

**Standard practice.** Order-parameter curves with fine temperature steps through the transition and a fit (e.g. power law) giving TN with an uncertainty (P-28, P-31).

**Strongest reading.** The magnetic scattering increases on cooling in both samples and is largest at the lowest temperatures; the neutron data are consistent with, but do not themselves locate, onsets at 13 and 11 K, and for Tb some intensity grows from ~20 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c, d)
- **Would settle it:** Dy data between 13 and 30 K, and a fit of both curves giving TN with an uncertainty.

### C-07: 8 T suppresses extra reflections and enhances nuclear positions

**Check.** Fig. 6(b) and Fig. S4 (8 K) show negative differences near 25° and 40° (the d-spacings of the Wombat magnetic peaks, see C-02) and positive differences at several nuclear positions (~32°, ~36°, ~65°). At 15 K (above TN, Fig. S4) the positive differences remain and the dips are absent, as expected for a field-induced moment without the zero-field order. The dips are only a few error bars deep. Reversibility is stated, but the figure shows the average of the before and after zero-field patterns, not each separately; and Fig. S4 is not referred to in the main text. The derivative-like features at the strongest peaks (~93–98°) could partly reflect small peak shifts. The observation as stated is supported by the difference patterns.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: Field reduces the AFM component and adds a uniform one

**Check.** This is the standard reading of such difference patterns, and the claim is worded as "consistent with". The 15 K comparison in Fig. S4 supports the field-induced ferromagnetic component. One alternative, field-induced reorientation of powder grains (texture), would alter nuclear intensities; reversibility argues against it, though how the powder was fixed is not stated. The wording matches the evidence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: The order is antiferromagnetic and belongs to the Amam-327 phase (headline)

**Claim (verbatim).** "our observations support the interpretation that the low-temperature magnetic ordering is antiferromagnetic and associated with the Amam-327 phase rather than an unidentified magnetic impurity phase." (Sec. 3.4, p. 12)

**Internal evidence.** In favour: (1) PXRD and Echidna NPD detect no Tb or Dy oxide and only ~1.1 wt% NiO (A-01, C-01); (2) the ordering temperatures and peak positions do not match Tb2O3, Tb4O7 or Dy2O3 (B-08, C-05); (3) the magnetic peaks are suppressed by field, and the field-induced moment appears at 327 Bragg positions (C-07). Point (3) shows that the Tb moments of the 327 lattice polarise in field, which any Tb in the 327 phase would do whether or not the zero-field order is in that phase; it is consistent with, not proof of, the association.

Against or missing: (a) No ordered moment is extracted, so it cannot be checked that the magnetic intensity corresponds to the Ln content of the whole 327 phase rather than a small fraction of it (P-34). Tb is ≈7.3 wt% of La2.7Tb0.3Ni2O7; 1 wt% of an undetected Tb-rich phase would contain about 12% of the Tb, which could carry a weak ordered signal of the size seen. (b) The detection limits of PXRD and NPD are not stated (P-42). (c) No composition mapping (EDS) was done to show the Tb and Dy are uniformly distributed; Ln clustering within the 327 phase would still be "the 327 phase" but not the bulk order claimed (P-26). (d) After annealing, the Tb and Dy samples are still ~77% and ~87% Amam (Fig. 2(d)), yet the magnetic signatures nearly vanish (E-08); if the order were a robust property of the Amam phase, a larger fraction of it would be expected to survive, unless annealing also changed the Amam phase itself. (e) The antiferromagnetic character rests on B-07, which is Partially Supported.

**Literature.** [55] (C-011) confirms the Tb oxide ordering temperatures used in the exclusion.

**Alternatives.** A minority Ln-rich phase below detection; Ln clustering; order in the 327 phase but only in Ln-rich regions. The binary Ln oxides are reasonably excluded; the others are not tested.

**Standard practice.** A magnetic refinement or at least an estimate of the ordered moment per Ln compared with the expected value, and stated detection limits (P-25, P-34, P-42).

**Strongest reading.** The magnetic signal is not from the binary Tb or Dy oxides or from NiO, and it is consistent with order of the Ln moments in the 327 phase; that it is a bulk property of the 327 phase, and that it is antiferromagnetic, is plausible but not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2(d), 5, 6, 8(b); C-011
- **Would settle it:** An ordered moment per Ln from the magnetic intensities normalised to the nuclear peaks, compared with the free-ion or crystal-field moment.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-09
- Registry changes made in this phase: none
