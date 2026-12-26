# Phase 3: Group E: Extrinsic explanations and reproducibility

### E-01: ac excitation

**Claim (verbatim).** "The saturation resistance shows no dependence on the ac measurement excitation amplitude down to 500 pA" (Methods p. 7)

**Internal evidence.** No figure shows it. Measurements used 0.5-1 nA, so 500 pA is the lower end of the range used.

**Literature.** [C-002] shows that current drive and unfiltered radiation each produce saturation.

**Alternatives.** Self-heating by the excitation. The flat zero-bias region at a few nA in Fig. 3 makes this unlikely at 0.5 nA where critical currents are about 10 nA.

**Standard practice.** R(T) overlaid at several excitations (P-14).

**Strongest reading.** Probably linear response; not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 7
- **Would settle it:** R(T) at three excitation amplitudes at one AM point.
- **Summary:** No excitation-dependence data are shown.

### E-02: Noise argument

**Claim (verbatim).** "any source of external non-equilibrium excitation should affect both regions comparably, yet one reaches zero resistance and the other does not" (Methods p. 7)

**Internal evidence.** The premise is that Tc is a proxy for robustness. The paper's own data show that the two states differ strongly in critical perpendicular field (4 vs 300 mT at one point) and in critical current, so they need not respond alike to a given noise power. A related point does hold: in Fig. 1b the SC point (Tc ≈ 45 mK) reaches zero while the AM point saturates from about 110 mK, so a common electron-temperature floor is not the cause.

**Literature.** [C-002] found that filtering removed the metallic saturation in two superconductors, and that response to the same radiation differed greatly between systems; its authors attribute this to how each electronic state absorbs and sheds energy.

**The authors' best reply.** The difference runs their way at first sight: the superconducting state has the smaller field scale (4 mT against 300 mT in Fig. 4a-b) and, at the Fig. 1 points, the lower Tc (about 45 against 110-130 mK) and the smaller critical current (several nA against about 35 nA, Fig. 1e,h), yet it is the one that reaches zero. Those scales mark where the resistance drop disappears. They do not measure how easily phase coherence is disturbed, which in a weak-link network is set by a coupling energy that may be far smaller, and [C-002] finds that the response depends on how each state absorbs and sheds energy.

**Alternatives.** Stray high-frequency radiation acting through phase fluctuations or weak links that exist in one state and not the other.

**Standard practice.** Compare with and without additional filtering, or in a second filtered setup (P-13). The stated 10 kΩ / 1 nF stage has a nominal cut-off near 16 kHz (1/2πRC); its GHz attenuation is not given, and no other filtering is described.

**Strongest reading.** Simple electron heating is unlikely; radiation-induced dissipation is not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 7; Fig. 1b; Fig. 4a-b; C-002
- **Would settle it:** Repeat one AM and one SC R(T) with microwave filters added.
- **Summary:** Similar Tc does not make two states equally sensitive to radiation, and no filtering test is shown.

### E-03: Percolation

**Claim (verbatim).** "It is hard to construct a picture in which percolation through random domains would yield identical gate-dependent regions of SC and AM for different regions of the sample" (Methods p. 8)

**Internal evidence.** ED Fig. 1c-g shows close agreement on three pairs of the primary device. ED Fig. 11 shows the same footprints but values that differ greatly in the second device.

**Literature.** [C-001] also judges classical percolation inadequate for anomalous metals in general.

**Alternatives.** A mesoscale inhomogeneity finer than the probe spacing would average the same way on all pairs.

**Standard practice.** A local probe or size dependence (P-6).

**Strongest reading.** Random, probe-scale percolation is disfavoured; finer-scale inhomogeneity is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Figs. 1, 11; C-001
- **Would settle it:** Local imaging or devices of different widths.
- **Summary:** Footprints repeat, but second-device resistances differ strongly between pairs.

### E-04: SNS junctions

**Claim (verbatim).** "Any such SNS junction should therefore be driven into a dissipationless state at sufficiently low temperature, rather than exhibit an extended regime of saturated resistance" (Methods p. 8)

**Internal evidence.** ξN grows as T falls, but no vF, junction width or Josephson energy is estimated, so "sufficiently low" is not shown to be above 11 mK.

**Literature.** [C-003], by overlapping authors, reports saturating resistance together with Fraunhofer oscillations consistent with "a spatially extended weak link" in a related device. The paper does not mention this.

**Alternatives.** Weak links with small Josephson energy whose phase fluctuates at base temperature.

**Standard practice.** A Fraunhofer search in the AM region (P-6); Fig. 4a shows a single diamond in B⊥ without oscillations at one point, which argues against a simple junction there.

**Strongest reading.** A single wide normal strip is disfavoured; weak-link networks are not excluded by this argument.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 8; C-003
- **Would settle it:** A numerical estimate of EJ/kB against 11 mK.
- **Summary:** The limit holds in principle; no estimate shows base temperature is low enough.

### E-05: Contacts

**Claim (verbatim).** "The stability of the measurements against changes to the contact doping strongly suggests that they do not explain the AM behavior" (Methods p. 8; ED Fig. 1b)

**Internal evidence.** The AM plateau is unchanged over 30 V of silicon gate (ED Fig. 1b) and across three probe pairs.

**Literature.** Not needed.

**Alternatives.** Common-mode artefacts would be expected to vary with contact resistance.

**Standard practice.** Adequate for "suggests".

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 1b, 1c
- **Summary:** Contact gate and probe pair leave the AM plateau unchanged.

### E-06: Same (n, D) region

**Claim (verbatim).** "The SC and AM phase boundaries appear in nearly identical regions of the (n, D) phase diagram" (Methods p. 8)

**Internal evidence.** ED Figs. 9-11 are in gate voltages; the second device's pockets lie at Vb ≈ -1.8 to -2.4 V against -3 to -4.2 V. No capacitances or (n, D) axes are given for either conversion.

**Literature.** Not needed.

**Alternatives.** Different hBN thicknesses would explain the voltage offsets.

**Standard practice.** Overlay the two devices in (n, D) (P-10).

**Strongest reading.** The pocket shapes in gate voltage resemble each other.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 9
- **Would settle it:** An (n, D) map of the second device.
- **Summary:** The second device is never converted to n and D.

### E-07: Second-device behaviour

**Claim (verbatim).** "with similar critical temperatures, a similar hierarchy of critical field scales, and the same non-monotonic current response documented in the main device" (Methods p. 8; ED Figs. 9-10)

**Internal evidence.** ED Fig. 9d-i shows comparable onset temperatures and a small inner and large outer field scale. ED Fig. 10a shows two-feature current structure, but the traces in ED Fig. 10f do not reach zero at finite bias in the finite-resistance state.

**Literature.** Not needed.

**Alternatives.** Greater inhomogeneity, as the authors state.

**Standard practice.** Adequate as qualitative replication (P-12).

**Strongest reading.** Onset temperatures, field hierarchy and two-step current structure reproduce.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Figs. 9-10
- **Would settle it:** State which current features reproduce.
- **Summary:** Temperatures and field hierarchy repeat; reduction of dV/dI to zero in the AM does not.

### E-08: Intrinsic boundaries

**Claim (verbatim).** "the SC and AM boundaries are set by the band structure at a given filling and displacement field, rather than by artifacts of a particular sample" (Methods p. 8)

**Internal evidence.** Footprints agree across probes and resemble each other across devices. In the second device one pair shows AM resistance above the normal state (ED Fig. 11b), attributed to current distribution.

**Literature.** Not needed.

**Alternatives.** Both devices share the material, WSe2 interface and process, so a disorder mechanism common to the recipe would also repeat.

**Standard practice.** Two devices are a reasonable replication (P-12).

**Strongest reading.** The pocket footprints are not an accident of one contact pair or device; the filling-and-field statement waits on E-06.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Figs. 1, 9, 11
- **Would settle it:** An (n, D) overlay of both devices.
- **Summary:** Footprints repeat; resistance values and the AM signature depend on probes in one device.

### E-09: Constraints on extrinsic causes

**Claim (verbatim).** "The tunability and reproducibility of ultra-clean rhombohedral graphene place strong constraints on extrinsic explanations" (Abstract; pp. 7-8)

**Internal evidence.** Gate selectivity, saturation from about 110 mK, several probes and a second device are real constraints. The second device is less uniform (ED Fig. 11).

**Literature.** [C-002] shows that external radiation can produce temperature-independent metallic resistance in clean as well as disordered films, controlled by filtering.

**Alternatives.** Radiation (E-02), weak links (E-04) and fine-scale inhomogeneity (E-03) each remain possible; the paper says it cannot exclude that the AM reaches zero at lower temperature or excitation (p. 5).

**Standard practice.** A filtering or electron-temperature test at the sample (P-13) is the usual way to exclude radiation, and is absent.

**Strongest reading.** A common heating floor, contact artefacts and probe-specific percolation are strongly constrained. External radiation is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods pp. 7-8; ED Fig. 11; C-002
- **Would settle it:** Filtered versus unfiltered R(T) at paired SC and AM points.
- **Summary:** Heating and probe artefacts are constrained; radiation and fine-scale inhomogeneity are not.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
