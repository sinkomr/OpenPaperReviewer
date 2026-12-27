# Group E: Superconductivity versus localization

### E-01: No clear dependence of Tc on T0

**Check.** Fig. 8 (read off the plot, reading uncertainty about 0.05 K in Tc and about 10% in T0) has 17 films: 3 at 2.41 W/cm2 (T0 about 0.06 to 0.1 K, Tc 3.8, 3.45, 3.2 K), 11 at 3.29 W/cm2 (T0 about 2e-3 to 2.5e-2 K, Tc 2.2 to 3.5 K) and 3 at 4.39 W/cm2 (T0 about 0.1 to 0.12 K, Tc 2.1 to 2.2 K). Over the whole set the rank correlation of Tc with log T0 is about -0.07 (my reading of the plot), so there is no monotonic dependence. Tc spans 2.1 to 3.8 K, a factor of 1.8, over T0 of about 1.8 decades, as the text says. What the figure does show is a grouping by power density: at T0 of about 0.1 K the 2.41 W/cm2 film has Tc of 3.2 K and the 4.39 W/cm2 films about 2.2 K. Limits: no film has Tc below 2.1 K; the Tc criterion is not stated; Tc values repeat (2.9 K four times, 2.3 K four times), suggesting rounding to 0.1 K; the 17 films cannot be matched to Fig. 7's 25 (T0 of the 4.39 and 3.29 W/cm2 groups differ; Q-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** across 17 films in Fig. 8 Tc shows no trend with T0; the set is limited to Tc of 2.1 K and above.

### E-02: Decoupling of localization physics from the superconducting energy scale

**Claim (verbatim).** "Despite this strong correlation between T0 and disorder, Tc exhibits no systematic dependence on T0 , indicating a decoupling between localization physics and the superconducting energy scale." (Abstract; p. 5; Fig. 8)

**Internal evidence.** The observation (E-01) stands for the films shown. Four things stand between it and "decoupling". (1) T0 as a measure of localization depends on D-01, which fails. (2) The same abstract states that nitrogen flow suppresses Tc (C-01); Fig. 1 shows Tc falling from about 2.9 K to about 0.1 K and then to no transition as the films get more resistive, and T0 rises monotonically with R (D-03), so over the full disorder range Tc does depend on disorder. Fig. 8 includes no film with Tc below 2.1 K; most measurements stop at 1.68 to 1.8 K (Figs. 1, 4), and only "some" films were taken to 100 mK (p. 2), so the range where Tc changes fastest is absent. (3) Tc at fixed T0 differs by about 1 K between power-density groups (E-01), so another growth variable controls Tc. (4) T0 spans 1.8 decades in Fig. 8 against four in Fig. 7. The paper's own explanation (E-04, E-05) says the resistive transition marks phase coherence across the column boundaries, which are also what sets the hopping; that ties Tc to the same network as T0 and is against decoupling. No uncertainties are given on Tc or T0.

**Literature.** None opened for this; the comparison with the usual suppression of Tc by disorder is general knowledge and is not used as a basis.

**Alternatives.** A Tc set by composition or power density, with T0 a fit to a small upturn; a selection effect from the Tc floor; real decoupling.

**Standard practice.** For a tier-3 claim, the full range of disorder with Tc down to zero, a stated Tc criterion, uncertainties, and a test that holds growth power fixed (P-12, P-8, P-20).

**Strongest reading.** Among 17 films with Tc of 2.1 K or above and fitted T0 of 2e-3 to 0.12 K, Tc shows no monotonic dependence on T0 and does depend on power density. Decoupling of Tc from localization over the whole disorder range is not shown, and Fig. 1 and the abstract's own C-01 point the other way.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Figs. 1, 7, 8; C-01; D-01
- **Would settle it:** Tc and T0 (or the log-derivative) for films across the full range including those with Tc below 1.8 K, at fixed growth power, with the Tc criterion stated.
- **Summary:** no Tc-T0 trend among films with Tc of at least 2.1 K; decoupling over the full disorder range is not shown and sits against Fig. 1.

### E-03: xi much smaller than the columnar width confines the order parameter within columns

**Check.** The comparison is numerically right: xi(0) of 5.0 to 7.2 nm (F-07) against columnar widths of 21 to 34 nm (Fig. 3d), a ratio of about 3 to 7. The step from xi smaller than a column to the order parameter being "confined well within individual columns rather than averaging across the boundary network" is an inference: a coherence length smaller than the grain size does not stop Josephson or proximity coupling across boundaries, which is what sets the resistive Tc of a granular film. The 25 nm figure is not tied to the film of Fig. 4 (sample not identified).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-07
- **Basis:** paper: Fig. 3d; Fig. 4b; p. 4
- **Would settle it:** a measurement of the coupling between columns (for example resistive transition width, critical current, or Hc2 anisotropy) on the same film.
- **Summary:** xi is several times smaller than the columns, but the confinement conclusion is an inference.

### E-04: T0 and Tc probe spatially distinct regions

**Check.** No measurement distinguishes the regions; the claim is an argument from E-03 and D-01. It is against the paper's own E-05 (the resistive transition marks phase coherence across the column array, so Tc depends on the same boundaries that govern hopping). It also depends on T0 being a hopping parameter (D-01), which fails. A simpler account that the paper does not test is that Tc is set by composition or growth power (E-02, point 3) and T0 is a fit to a weak upturn.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02, D-01
- **Basis:** paper: p. 5 (E-05 text); D-01; E-02
- **Would settle it:** local probes (scanning SQUID or STM) or transport on patterned bridges that resolve column interiors from boundaries.
- **Summary:** the two-region picture is argued, not measured, and conflicts with the paper's own account of the resistive transition.

### E-05: Field-induced broadening consistent with a granular film

**Check.** Fig. 4a shows the transition broadening with field, as stated. Field broadening of a resistive transition is expected in uniform films from fluctuations and vortex motion as well, so it does not discriminate a granular film; the paper offers no test of granularity (no normal-state intergrain resistance, no transition-width analysis).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Fig. 4a
- **Summary:** broadening is seen but does not distinguish a granular from a uniform film.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (G-01)
- Registry changes made in this phase: E-04 changed from headline to non-headline in the registry (the abstract states the decoupling, E-02, not its mechanism).
