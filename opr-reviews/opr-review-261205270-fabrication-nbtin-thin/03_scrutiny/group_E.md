# Group E: Superconductivity and its correlation with defects

Re-read before this group: §2 Tc paragraph; §3 pp. 9–10; Fig. 5(a, g, h); Conclusion. Tc read from Fig. 5(h): ≈ 14.4, 14.0, 13.6, 13.3, 12.8, 11.8 K for the six pressures in ascending order.

### E-01: Tc decreases with deposition pressure

**Check.** Fig. 5(h) shows a monotonic fall from ~14.4 K to ~11.8 K. Each step is larger than the plotted error bars, except 7.0 → 9.0 × 10⁻³ mbar, where the bars nearly touch. One film per pressure (P-17). The error bars are not explained (P-21), and no transition widths are given (A-06), but a 2.6 K fall over the series is far outside any plausible measurement error. The values lie within the range reported for reactively sputtered NbTiN on oxidised Si; Yu et al. report Tc rising "from 12 K for films prepared on unheated substrates to over 16 K" at 450 °C [C-013] (P-13).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Defect evolution correlates with Tc decrease

**Check.** τav, S and I2 rise and Tc falls monotonically across the same six films (Fig. 5(a, f, g, h)). As a statement of co-variation within this series, the claim is plainly shown. No correlation coefficient or uncertainty-weighted analysis is given (P-18). With six points, each monotonic in pressure, any pair of pressure-monotonic quantities will correlate, including the lattice parameter (C-03), the texture (C-01) and the peak width (C-05). That limits what the correlation can mean (E-03), not whether it exists.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: Confirming an inverse relationship between vacancy-type defects and superconducting performance

**Claim (verbatim).** "confirming an inverse relationship between vacancy-type defects and superconducting performance in DCMS-grown NbTiN films" / "This inverse correlation suggests that vacancy agglomerates and, in general, higher open volumes or larger defect concentration are detrimental to the superconducting properties." (Abstract; §3 p. 9)

**Internal evidence.** The evidence is one series of six films, one per pressure (P-17, P-43), in which a single control variable moves everything at once: morphology (B-02), texture (C-01), lattice parameter (C-03), peak width (C-05), the PAS parameters (group D) and Tc (E-01). The abstract says "confirming", which reads as establishing that defects lower Tc. The body says "suggests" and "correlation". There is no measurement in which defects change while the other properties stay fixed, or the reverse (P-7). "Superconducting performance" is represented only by Tc: no resistivity, RRR, critical field, critical current or RF data.

**Literature.** The authors' earlier HiPIMS study reports that higher Tc goes with "a preferred (200) orientation of NbTiN", and also that "We also found cases where T c improved even in the presence of higher defect concentrations, as long as the films exhibited dense microstructure and well-connected grains" [C-001] (abstract only). In the present series the texture switches from (200) to (111) along with the defect signals. Ref. [24], also cited by the paper, reports that off-stoichiometric N "results in a decrease in critical temperature" [C-003]. That is relevant because the N₂ partial pressure rises 3.6-fold across this series (A-01). The cited background on defects and Tc [26]–[29] concerns irradiated cuprates and correlated superconductors (F-04).

**Alternatives.** Each would give the same Tc trend:
1. **N or Ti stoichiometry** changing with the N₂ partial pressure: not measured (P-26). The lattice-parameter shift (C-03) is compatible with it.
2. **Texture change** from (200) to (111): the authors' own earlier work links (200) to higher Tc [C-001]. Not separated.
3. **Grain coupling or porosity** at column boundaries (B-02): this is partly what the authors propose (E-04), but it is a microstructural, not specifically vacancy-type, cause.
4. **Oxygen** uptake in more open films (A-04): not measured.
5. **Stress/strain** (C-04): not measured.
Nothing in the paper excludes any of these (P-9).

**Standard practice.** To attribute a Tc change to vacancy-type defects, a careful study varies the defects at fixed composition and texture: by post-annealing one film, by irradiation, or by a second series varying another parameter. It measures composition on every film and reports replicate films (P-7, P-9, P-17, P-44, P-45).

**Strongest reading.** Within this single DCMS pressure series, the positron indicators of open volume increase while Tc falls. That inverse correlation is established. That vacancy-type defects cause, or are the main cause of, the lower Tc is not established, because composition, texture, strain and grain coupling co-vary and are not controlled.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; Fig. 3; §2 (fixed 9% N₂ fraction, no composition); C-001; C-003
- **Would settle it:** Quantitative composition (N/(Nb+Ti), Ti/Nb, O) for all six films, plus a control series (e.g. post-anneal of one high-pressure film) that changes the PAS signals at fixed composition and texture, with Tc remeasured.

### E-04: Mechanism: columnar growth, grain-boundary volume, reduced connectivity, lower Tc

**Claim (verbatim).** "This reduces adatom mobility and promotes a more columnar microstructure with increased grain-boundary volume. As a result, open-volume defects become more pronounced, reducing film connectivity and leading to a lower Tc." (§3, p. 9)

**Internal evidence.** No measurement of grain-boundary volume or film connectivity is reported: no normal-state resistivity, RRR, or transition width (A-06). The crystallite size reportedly *increases* with pressure (C-05), which, if it tracks grain size, would mean less grain-boundary volume, against the proposed mechanism. The paper does not address this. "Reduced connectivity" would normally show up as a higher normal-state resistivity and a broader inductive transition, and neither is reported.

**Literature.** The structure-zone picture of more open column boundaries at higher pressure [C-006] supports the first step, not the link to Tc.

**Alternatives.** As E-03 (stoichiometry, texture, oxygen).

**Standard practice.** Resistivity and RRR versus pressure, and transition widths, are the usual evidence for grain-coupling arguments (P-45).

**Strongest reading.** The high-pressure films are more distinctly columnar and contain more open volume. Whether this reduces connectivity, and whether that lowers Tc, is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: §3 p. 9; §3 p. 8 (crystallite size); §2 (no transport)
- **Would settle it:** Normal-state resistivity and RRR, together with inductive transition widths, for all six films.

### E-05: Inverse correlation between average defect size and superconducting performance

**Claim (verbatim).** "This confirms an inverse correlation between the average size of vacancy-type defects and superconducting performance in DCMS-grown NbTiN films." (Conclusion, p. 10)

**Internal evidence.** The quantity correlated with Tc is τav. The paper itself defines τav as reflecting "defect size convoluted with defect concentration" (p. 3), so τav does not isolate average size. τ1 (Fig. 5(c)) is the closest to a size measure, and it does rise while Tc falls, but it carries the model dependence described in D-04. The same Conclusion paragraph speaks of "higher open-volume defect concentration" (D-08), so the paper attributes the correlation to size and to concentration in successive sentences.

**Literature.** None needed: the paper's own definition of τav (p. 3) settles the point.

**Alternatives.** As D-08: a higher concentration at fixed size gives the same τav trend.

**Standard practice.** As D-08 (AH-1).

**Strongest reading.** An inverse correlation between τav (size and/or concentration of open volume) and Tc in this series (E-02).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §1 p. 3; §4 p. 10; Fig. 5(c, g, h)
- **Would settle it:** Trapping-model separation of size and concentration (AH-1).

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03 (F-01, F-02)
- Registry changes made in this phase: none
