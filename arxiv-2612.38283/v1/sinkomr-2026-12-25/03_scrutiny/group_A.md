# Phase 3: Group A, Architecture and model

### A-01: dual-Tc layer gives a new, more mobile vortex regime

**Claim (verbatim).** "This architecture introduces a unique vortex dynamics regime circumventing strong vortex pinning by relying on an auxiliary superconducting layer with both a higher transition temperature and enhanced vortex mobility" (Abstract, p. 1)

**Internal evidence.** Table S2 gives the two transition temperatures (NbN ~14 K, Nb ~8.9 K). Figs. 1 and 3-6 show that current pulses move vortices in a NbN film while the Nb lines above are superconducting or not part of the pinned film. No measurement compares vortex mobility or depinning current in the NbN layer with that in a Nb film or circuit stack, so 'enhanced vortex mobility' is asserted. Figs. 3-5 show that clearing needs a narrow temperature window, and the captions report localized pinning sites (scratches), so pinning in the NbN layer is not absent.

**Literature.** Pinning physics is consistent with a window near Tc; Shapoval et al. measured pinning forces in NbN films [C-009].

**Alternatives.** Vortices are moved because the drive is large enough near Tc in any film, whether or not NbN is more mobile than Nb; nothing in the paper separates the two.

**Standard practice.** A comparison device (single-Tc Nb plane, same geometry) or a measured depinning current for both films (P-6). The claim needs this for the word 'enhanced'.

**Strongest reading.** An auxiliary higher-Tc NbN plane can be swept by current pulses within a current-temperature window while the Nb layers are not yet the pinned medium.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3, 4; p. 4; Table S2
- **Would settle it:** Depinning current against reduced temperature for the NbN plane and for a Nb plane of the same geometry.
- **Summary:** Vortices in NbN move under pulses in bounded windows; enhanced mobility and a regime free of strong pinning are not measured.

### A-02: free-energy calculation gives a translating force

**Check.** The calculated profiles show the force following the driven line; inputs are stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e-g; C-003
- **Summary:** The calculated profiles show the force following the driven line; inputs are stated.

### A-03: moat retention barriers

**Check.** Consistent with the profiles of Fig. 2c,d, within an ideal London model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2d
- **Summary:** Consistent with the profiles of Fig. 2c,d, within an ideal London model.

### A-04: current density stays below depairing

**Check.** Recomputed: J_GL = Phi0/(3√3 π μ0 λ² ξ) ≈ 1.15e10 A/m² for λ = 868 nm, ξ = 11.6 nm, giving 0.12.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp. 6-7
- **Summary:** Recomputed: J_GL = Phi0/(3√3 π μ0 λ² ξ) ≈ 1.15e10 A/m² for λ = 868 nm, ξ = 11.6 nm, giving 0.12.

### A-05: pinning model reproduces the current-temperature trend

**Claim (verbatim).** "The resulting intersections reproduce the diagonal current-temperature trend of the experimental operating map and lie near, but generally below, the lower boundary of the low-vortex-count band in Figure 5." (Results, pp. 10-11; Figs. 2h, 5)

**Internal evidence.** The computed thresholds in Fig. 5 fall with temperature as the band does. The pinning strength is an assumed defect-induced suppression (shaded range in Fig. 2h), not a measurement, and the model takes Tc = 12.75 K while Table S2 gives ~14 K for NbN. The temperatures printed on the image series (Figs. S5-S9) are about 1.3 K below those plotted for the same currents (see C-05); if the printed ones were right, the simulated points would lie above the measured band, not below.

**Literature.** References [44, 45] are cited for a potential set by condensation-energy loss; Thuneberg et al. 1982 report that quasiparticle scattering outweighs that volume effect for small defects [C-008].

**Alternatives.** Any mobility that rises towards Tc gives a falling threshold, so the slope alone does not select this pinning model.

**Standard practice.** Independent pinning-strength input and a stated temperature calibration (P-4, P-25).

**Strongest reading.** A weak-pinning threshold with an assumed strength gives a falling current-temperature line of the observed sense.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Figs. 2h, 5, S2, S5-S9; C-008
- **Would settle it:** The thermometer calibration applied to each data set, and a measured pinning force for this NbN film.
- **Summary:** The trend follows, but the pinning strength is assumed and the temperature axis of the data is uncertain by about 1.3 K.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
