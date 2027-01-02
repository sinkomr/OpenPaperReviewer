# Phase 3: Group B, GISAXS structure

### B-01: P1 spacing

**Check.** 2π/1.11 nm⁻¹ = 5.66 nm, and Fig. 3c shows the peak at 1.11. No uncertainty or refraction correction is stated (at αi = 0.35° the correction is expected to be small but is not quantified); a caveat only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Peak position and conversion agree.

### B-02: Coffee ring leads to bilayers

**Claim (verbatim).** "The in situ Grazing Incidence Small-Angle X-ray Scattering (GISAXS) results show that the formation of a coffee ring in a sessile droplet leads to the self-organization of lipids into bilayers during the evaporation step." (Abstract)

**Internal evidence.** A sharp out-of-plane peak at 1.11 nm⁻¹ appears where lipid is deposited and is absent from the bare substrate (Fig. 3b,c). That establishes periodic order normal to the surface at a bilayer-like spacing. Only one film type was measured: 5.5 mM on PLL-g-PEG, which Fig. 2b shows dries into multiple rings, not a single coffee ring.

**Literature.** Formation of stacked bilayers on solvent removal is standard (the paper's refs [19], [22], not opened).

**Alternatives.** Stacking results from solvent removal wherever lipid is left, ring or not. No measurement compares films with and without a ring, so 'coffee ring formation leads to' bilayers is not isolated. A second lamellar order, which would strengthen the assignment, lies outside the plotted range (P-13).

**Standard practice.** Two lamellar orders, or a comparison with a known lipid reference; a control without a ring for a causal statement (P-4).

**Strongest reading.** The dried lipid deposit contains periodic structure normal to the substrate, period about 5.7 nm, consistent with stacked bilayers.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; Fig. 2b
- **Would settle it:** GISAXS or XRR of a uniformly dried (ring-free) film alongside the ringed one, with a second peak order.
- **Summary:** Lamellar-like order in the dried deposit is shown; that coffee-ring formation causes it is not tested.

### B-03: P1 intensity reflects deposited mass

**Claim (verbatim).** "The increase in intensity here is solely due to more deposited material in the inner part of the droplet compared to the rim." (GISAXS section, p. 6)

**Internal evidence.** The scan moves the beam while the droplet dries, so each frame differs in both position and time, which the paper states. No independent thickness measurement along the scan line accompanies the data. A ring deposit would also normally hold more material at the rim.

**Literature.** None.

**Alternatives.** Improving order with time, changing footprint, or absorption and refraction changes with thickness.

**Standard practice.** Separate position and time (static-position time series, or a thickness profile of the same film).

**Strongest reading.** P1 intensity varies along the scan.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 3c
- **Would settle it:** A thickness profile of the scanned film, or a time series at fixed position.
- **Summary:** Position and time are confounded and no thickness profile backs the mass explanation.

### B-04: Origin of P2

**Claim (verbatim).** "This second peak stems from a well-ordered vertical structure or a thicker nanostructure, where the specular reflected beam serves as a secondary source and is scattered at this nanostructure" (GISAXS section, p. 6)

**Internal evidence.** The specular position at αi = 0.35°, 12 keV is qz = (4π/λ) sin αi = 0.743 nm⁻¹. P1 − SB = 0.367 and P2 − SB = 0.707 nm⁻¹, a ratio of 1.93, which matches the paper's 'roughly double'. A ratio near 2 does not by itself assign the channel: if P2 is an ordinary (direct-beam) Bragg peak its spacing is 2π/1.45 = 4.33 nm, a second lamellar period; no calculation of the reflected-channel geometry that would tie P2 to the 5.66 nm period is given.

**Literature.** Ref [38] not opened.

**Alternatives.** A coexisting lamellar phase with smaller spacing (for example a drier or compositionally different phase), not excluded.

**Standard practice.** Index peaks in both scattering channels, or vary αi: reflected-channel peaks move with αi.

**Strongest reading.** A second weak peak grows late in drying.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 3b,c
- **Would settle it:** Measure at two incident angles or index both channels.
- **Summary:** The reflected-beam assignment is asserted; a second spacing of 4.33 nm is not excluded.

### B-05: P2 grows linearly

**Claim (verbatim).** "The intensity of P2 as a function of time grows nearly linearly in time" (GISAXS section, p. 6; Fig. 3d)

**Internal evidence.** In Fig. 3d (cropped from the source figure) the points span only t ≈ 46–73 s, a factor of 1.6, and rise from about 0.016 to 0.035, a factor of 2.2. The implied exponent is ln 2.2 / ln 1.6 ≈ 1.7 (about 1.3–2.1 for ±10 % reading errors). The drawn line has slope 1 on the log-log axes and the points cross it. Time is also tied to beam position (P-6); fit errors are absent (P-2).

**Literature.** None.

**Alternatives.** Linear growth with a delayed onset: I ∝ (t − t0) with t0 ≈ 25 s passes through both end points, and the paper says P2 appears much delayed (p. 6). Also a different exponent or position dependence.

**Standard practice.** A fitted exponent with uncertainty over at least a decade.

**Strongest reading.** P2 intensity rises, compatibly with linear growth after a delayed onset. Proportionality to t, as the drawn line shows, does not fit, and the range is too short to fix a law.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Fit of the exponent and time origin with errors, from a fixed-position time series.
- **Summary:** The points fit linear growth only with a delayed onset, not the drawn proportional law, and span too little time to fix a growth law.

### B-06: 3D growth of 5.66 nm structures

**Claim (verbatim).** "We attribute this to agglomeration of structures of preformed size (≈ 5.66 nm, a typical lipid bi-layer thickness), as the peak position P2 stays constant" (GISAXS section, p. 6–8)

**Internal evidence.** 5.66 nm is the spacing of P1 (1.11 nm⁻¹). The argument is about the constant position of P2 at 1.45 nm⁻¹, which as a direct Bragg peak is 4.33 nm. The link to 5.66 nm rests on the reflected-beam assignment of B-04, which is not shown. The volume-growth argument also uses the linear law of B-05, which is only loosely constrained. The bilayer claim of the abstract rests on P1 alone (Fig. 3c), so it is unaffected.

**Literature.** None.

**Alternatives.** Growth in the number or order of domains of a 4.3 nm phase; a change in footprint as the beam moves.

**Standard practice.** Peak-width analysis or indexing before assigning a size.

**Strongest reading.** The P2 position is constant while its intensity grows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: p. 6–8, Fig. 3c,d
- **Would settle it:** Indexing of P2 and a fitted growth exponent.
- **Summary:** The growth picture ties a 4.33 nm-equivalent peak to a 5.66 nm size through an assignment that is not shown.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
