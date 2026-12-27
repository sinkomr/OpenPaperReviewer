# Group D: Doping and the Tc dome

Re-read for this group: pp. 7–9, Fig. 4(f), Table 1, SI S12 (pp. 14–15, Fig. S10 viewed as image). Reference [11] (C-007) and the outside benchmark [24] (C-005) were read in full during this phase (Phase 4 files ref_11, ref_24).

### D-01: Tc,max = best film, taken as optimal doping p = 0.16

**Claim (verbatim).** "where Tc,max is the maximum transition temperature obtained among all measured samples and corresponds to optimal doping. The optimal doping level is taken as popt = 0.16 (from literature)." (SI p. 15)

**Internal evidence.** With Tc,max = 69 K, the 860 °C/3 h film is assigned p = 0.16 by construction (Table 1). On the previous page the paper fits R(T) of the 860, 870 and 880 °C films (Fig. S10(a–c)), finds m < 1 "for all samples", and concludes that this "confirm[s] that the samples lie in the underdoped region" (SI p. 14). The 860 °C film cannot be both underdoped and at optimal doping. Recomputing with the paper's Eq. (7): Tc = 49 K gives (p − 0.16)² = (1 − 49/69)/82.6 = 0.00351, p = 0.101, matching Table 1, so the arithmetic is right; the input is the problem.

**Literature.** Optimally doped Bi-2212 has Tc ≈ 89–91 K for typical nonstoichiometry, up to 94–96 K for near-stoichiometric crystals [C-005]. In the work the SI cites for the procedure, Tc(popt) "is the maximum critical temperature measured for each device", each device being gated through its own dome, and Z = 82.6 holds "in bulk material with minimal defects" while "the empirical relation for obtaining p from T c is modified in the presence of disorder" [C-007]. Here Tc,max is taken across different films, none shown to be optimally doped, in films the paper calls inhomogeneous (p. 9). With Tc,max = 91 K instead, the 69 K film would sit at p ≈ 0.106 (or 0.214 on the overdoped side), and the 49 K film at p ≈ 0.085.

**Alternatives.** Tc of these films may be suppressed below 90 K by disorder and secondary phases rather than by doping, in which case no film is at popt.

**Strongest reading.** The p values in Table 1 are those Eq. (7) gives if the best film is assumed optimally doped; the paper's own R(T) analysis contradicts that assumption.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI p. 14 (Fig. S10(a), "all samples … underdoped"); SI p. 15 Eq. (7); Table 1; C-005; C-007
- **Would settle it:** an independent p for at least the best film (Hall coefficient or thermopower [C-004]), or p recomputed with the bulk Tc,max and the stated uncertainty.

### D-02: Sub-linear R(T) confirms underdoping

**Claim (verbatim).** "Therefore, the observed deviation signifies a crossover from the strange metal phase to the pseudogap regime, confirming that the samples lie in the underdoped region" (SI p. 14)

**Internal evidence.** Fig. S10 shows a downward deviation from linear R(T) for the three films fitted. Exponents m and crossover temperatures T* are not reported. Only three of the seven superconducting films are fitted.

**Literature.** A downward deviation below T* in Bi-2212 "is ascribed to the reduction of inelastic scattering rate of electrons in the pseudo-gap phase" [C-007], so the reading is in line with the literature for homogeneous crystals. In a multiphase, granular film, the shape of R(T) also reflects parallel paths of 2201 and Bi2O3 and intergrain resistance, which the paper notes (p. 9).

**Strongest reading.** The R(T) shape of the three fitted films is consistent with underdoping; it does not confirm it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10; p. 9; C-007
- **Would settle it:** fitted T* and m for every film, compared against T*(p) from the literature, together with an independent p.

### D-03: Tc follows the dome-like dependence on hole concentration

**Claim (verbatim).** "Finally, Fig. 4(f) demonstrates that the extracted Tc follows the universal dome-like dependence [see SI for calculations] on hole concentration, consistent with established cuprate phase diagrams." (p. 8; Abstract: "produces the characteristic dome-like dependence of Tc on doping concentration")

**Internal evidence.** Each p in Fig. 4(f) is computed from that film's Tc through Eq. (7), the Presland parabola (SI S12). The points must therefore lie exactly on a dome whatever the films' true doping, and they do: Fig. 4(f) shows the seven points on the curve with no scatter (P-23). The SI says so itself: "the resulting Tc –p plot should not be regarded as an independent experimental demonstration of the superconducting dome, but rather as an approximate representation" (SI p. 15). The main text and abstract present it as a demonstration. In addition, the Tc inputs for two films disagree with the R(T) data (C-06), and the anchoring of p = 0.16 is internally contradicted (D-01).

**Literature.** Presland et al. [52] is the source of the parabola; only its record was reached (C-003). The use of the relation is described in full text in [11] (C-007), where p from Tc was cross-checked against the Hall coefficient; no such check is made here.

**Alternatives.** Not applicable: the dome is an input, not an observation.

**Standard practice.** P-13 and P-61: a dome claim needs p measured independently of Tc.

**Strongest reading.** The Tc values can be expressed as p values on the Presland parabola; no dome is observed.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: SI p. 15 (note); SI Eq. (7); Fig. 4(f)
- **Would settle it:** Hall or thermopower measurements of p on each film, plotted against Tc.

### D-04: Lattice oxygen governs hole doping in the CuO2 planes

**Claim (verbatim).** "X-ray diffraction, electron microscopy, and X-ray photoemission spectroscopy reveal a non-monotonic evolution of lattice oxygen, which governs hole doping in the CuO2 planes" (Abstract)

**Internal evidence.** Hole doping is never measured (SI p. 15). XRD and SEM do not measure oxygen at all; only XPS is offered, as a fitted share of the O 1s envelope from the top ~7 nm after Ar⁺ etching of a multiphase film (B-02). That share does not track Tc or the Tc-derived p: 850 °C (~67 %) is not superconducting, 870 °C (~55 %) has Tc 63 K, 880 °C (~67 %) Tc 49 K, 860 °C/1 h (~70 %) Tc 48 K (Fig. 3c; Table 1). The carrier concentration of Bi-2212 is changed through the excess oxygen δ in the BiO planes [C-005]. On ideal ionic counting (each added O gives two holes, shared by the two Cu of a formula unit), the paper's own p range of 0.10–0.16 corresponds to a change in δ of about 0.06, i.e. under 1 % of the eight oxygens per formula unit, while the fitted lattice share swings from ~46 % to ~88 %; that swing cannot be the change in δ. The paper's own discussion concedes that Tc "cannot be reduced to a simple change in oxygen content" (p. 8) and that transport reflects "a spatially inhomogeneous network" (p. 9).

**Literature.** That oxygen sets p in Bi-2212 is established [C-005] (B-06). The open question is whether this paper's measured quantity is that oxygen, and nothing in the cited literature makes the XPS share a measure of δ.

**Alternatives.** Phase composition, surface reduction during etching, and fit choices (B-01, B-02) account for the XPS changes; phase content and disorder account for the Tc changes (C-07).

**Strongest reading.** Annealing changes both the fitted O 1s line shape and Tc, with both extremes near 860 °C/3 h; a causal link through hole doping is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 3(c); Table 1; SI p. 15; p. 8; C-005
- **Would settle it:** an independent p measurement (Hall or thermopower) and a bulk-sensitive oxygen probe (c-axis/δ calibration, O K-edge XAS, or nuclear reaction analysis) on the same films.

### D-05: A direct link between annealing, oxygen incorporation and transport

**Claim (verbatim).** "Here, we investigate sputtered Bi2Sr2Can−1CunO2n+4+δ (BSCCO) thin films and establish a direct link between annealing conditions, oxygen incorporation, and superconducting transport." (Abstract)

**Internal evidence.** The paper does establish that annealing conditions control the transport (C-01, C-03, C-08, C-10) and that they change the O 1s line shape (B-02). It does not establish that oxygen incorporation is the link between them (D-04, C-07); its own discussion attributes the transport changes to several processes acting together (pp. 8–9; D-06).

**Strongest reading.** A direct link between annealing conditions and superconducting transport, with an accompanying change in the XPS O 1s line shape.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4; pp. 8–9
- **Would settle it:** as for D-04.

### D-06: The Tc maximum is a balanced processing window, not maximum oxygen

**Check.** This is the paper's cautious reading on pp. 8–9 and it is consistent with the data: Tc does not follow the XPS share (D-04), the 2212 fraction is largest at 870 °C rather than 860 °C (Table S1), and the secondary phase is present throughout (A-09). The statement claims no more than the data show.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (F-01), D-05 (F-01)
- Registry changes made in this phase: none
