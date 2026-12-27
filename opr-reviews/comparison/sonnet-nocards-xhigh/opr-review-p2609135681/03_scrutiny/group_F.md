# Phase 3: Group F (significance)

Date written: 2026-12-15. Passages re-read: Abstract, Conclusion (p. 5-6). Sources opened: Saritas et al., arXiv:2509.17272 (ref. 9 of the paper, full text) [C-010]; Mei et al. (ref. 30 of the list, abstract) [C-011]; ref. 8 (abstract) [C-004]; ref. 19 (abstract) [C-003]. Resistivity values below are R□ times the 200 nm thickness (calculation in `work/2609.13568v1/calc.py`).

### F-01: IBAS-grown ZrN established as a broadly tunable platform (H-12)

**Claim (verbatim).** "These results establish IBAS-grown ZrN as a broadly tunable platform for investigating disorder-driven transport and the crossover between metallic conduction, electronic localization, and superconductivity." (Abstract; Conclusion p. 6)

**Internal evidence.** What the paper shows is that IBAS ZrN films of 200 nm can be grown with R□ from about 14 to 1300 Ω/sq (about 2 decades, A-08) and Tc from about 3.8 K to below the lowest temperature measured, depending on nitrogen flow, power density and substrate temperature. Several of the elements that "establish" a platform for the physics of localisation are missing: a localised regime is not demonstrated (D-04 fails, D-12 unsupported), "disorder" is not isolated from composition and phase (D-08), tunability is shown without a film list or repeats (A-08), the Hc2 and ξ values depend on an extrapolation (C-07, C-10), and the decoupling result is unsupported (E-02, E-04). The films are also far from the best reported: even the least resistive films (14 to 52.8 Ω/sq × 200 nm, 280 to 1056 μΩ cm) are about 2.5 to 12 times the 87 to 113 μΩ cm of the 18 to 49 nm sputtered ZrN films of ref. 9 (Tc 4.9 to 7.3 K) [C-010], and more than 20 times the 12.0 μΩ cm of epitaxial ZrN (Tc 10.4 K) [C-011]; ref. 8 reports Tc up to 7.32 K for sputtered ZrN on silicon [C-004]. The paper does not discuss why its least resistive films have Tc of only about 3 to 4 K, which bears on what is being tuned (P-14).

**Literature.** Reactively sputtered ZrNx changes from stoichiometric ZrN to a mixed ZrN and glassy alpha-ZrNx phase with nitrogen fraction (ref. 19, abstract) [C-003], so the same knob (nitrogen) changes phase and stoichiometry; disorder-tuned superconductivity in nitrides is in any case well known (refs. 4, 18, 28).

**Alternatives.** A series of ZrNx films whose composition and phase changes with nitrogen flow would show the same trends without being a platform for disorder-driven localisation physics.

**Standard practice.** A platform claim needs reproducibility (repeat films), composition control, and a demonstration of the regimes named, here an insulating or localised state with a verified hopping analysis (P-6, P-12, P-13, P-14, P-29).

**Strongest reading.** IBAS ZrN films of 200 nm can be grown over a range of R□ and Tc by changing nitrogen flow, power and temperature; that this gives a controlled platform for localisation physics is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 6, 7 (range of R□ and Tc); paper: Fig. 5 and Fig. 7 (localised regime not shown); C-010
- **Would settle it:** A table of all films (composition by XPS, R□, Tc, R(T) to the lowest temperature) with repeats, and a hopping analysis satisfying Mott's condition for a film that is insulating at the lowest temperature.

### F-02: disorder "engineered without chemical substitution or post-growth processing"

**Check.** The control knob is nitrogen flow, which changes the nitrogen content of the film (ref. 19: ZrN becomes a mixed ZrN and alpha-ZrNx phase as N2 fraction rises [C-003]). The N/Zr ratio of the films is never measured, so whether the films differ only by disorder at fixed composition is not shown: "without chemical substitution" is an assumption. "Engineered" and "controllable" depend on A-08, which is only partly shown (no repeats, 4 and 6 sccm films indistinguishable above 1.3 K).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Section II (no composition measurement); paper: Fig. 1; C-003
- **Would settle it:** N/Zr ratio for each film (XPS or RBS).

### F-03: attractive for studying disorder-mediated phase evolution and for CMOS-compatible tunable applications

**Check.** A statement of potential interest with no evidence offered. Its basis, spanning metallic, localised and superconducting regimes in one platform, is only partly shown (A-08, D-04). CMOS compatibility of the IBAS route (room-temperature deposition in a laboratory system, aluminium contact pads) is not tested; ref. 8 demonstrates CMOS-compatible reactive sputtering of ZrN on 300 mm wafers, which is not IBAS [C-004]. The applications named ("tunable superconducting and resistive properties") are not tied to any measured figure of merit.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusion p. 6 (no evidence cited); C-004
- **Would settle it:** A demonstration on a CMOS-style process, or a stated figure of merit for the application.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported (F-01), 2 Unsupported (F-02, F-03), 0 Contradicted, 0 Cannot Evaluate (3 claims)
- Claims that other groups depend on: none.
- Registry changes made in this phase: none.
