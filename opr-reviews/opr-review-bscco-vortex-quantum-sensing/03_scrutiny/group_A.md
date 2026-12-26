# Group A: Samples and measurement

Re-read before judging: Sec. II (p. 2); Methods I, III, IV, V, XI (Methods pp. 1-3, 8-9); Table I; Ext. Data Figs. 2-4, 13.

### A-01: Flakes, NV depth and wide-field imaging

**Check.** The stack and imaging are described (Methods I, III; Ext. Data Fig. 2). NV depths of "approximately" 120 nm (100 keV) and 100 nm (85 keV) are given from implantation energy, without a measured depth distribution or uncertainty, and flake thickness (~500 nm) comes from optical contrast against an AFM database without a per-flake value (P-24). These are ordinary for the claim, which is a description of the setup. The fixed z0 = 100 nm and d_f = 500 nm in the fit (Methods X) inherit this imprecision; see F-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Shallow NVs quenched under BSCCO

**Check.** Ext. Data Fig. 3a shows near-complete PL quenching under flakes for 3 keV NVs; Fig. 3b,c show recovery with a 10 nm dielectric spacer. Charge-state change is the ordinary reading and is the one cited ([59], record matches). No charge-state spectroscopy (NV0/NV− emission ratio) is shown, so the interpretation rests on PL in the NV− band plus ODMR contrast; adequate for a methods choice (P-45). Charge stability of the 100-120 nm NVs actually used is not separately shown, but ODMR contrast in Fig. 1c and Γ1, Γ2 data imply a working NV− population.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Tc of the two samples

**Claim (verbatim).** "For the sample of Figs. 1 and 2, 𝑇𝑐 = 86.4 K is the midpoint of Meissner screening ... For the sample of Figs. 3 and 4, 𝑇𝑐 = 95.39 K is the midpoint of Meissner screening as well." (Methods V; Table I)

**Internal evidence.** For the first sample, Ext. Data Fig. 13c shows the zero-field ODMR linewidth vs T with midpoint 86.4 K (Dec 2025) and 87.5 K (Oct 2026). For the second sample, no screening curve is shown; Table I gives 95.39 K (midpoint), 96.75 K (end of screening at 0 G) and 94.50 K (90.9 G). No uncertainty is given for any Tc, although 95.39 K is quoted to 0.01 K and is held fixed in the fit (Methods X). The thermometer, its location and calibration are not described (P-53), nor is the effect of ~30 mW of 532 nm light over 20 µm × 20 µm on the flake temperature (P-27, P-54; Methods I).

**Literature.** The paper calls the material "optimally doped" (Sec. I). The bulk crystals in the sources read here have Tc ≈ 91.2 K [C-002] and 86 K (slightly underdoped) [C-003]. A 95.4 K midpoint is above these; this is not a contradiction (Tc definitions and crystals differ) but it is not discussed.

**Alternatives.** An offset between thermometer and flake (laser heating, thermal gradient across the diamond) would shift all temperatures; nothing in the paper measures it. A 9 K difference between two "optimally doped" flakes from the same grower suggests different doping or different thermal conditions; doping is not measured (Methods XI).

**Standard practice.** A transition temperature quoted to 0.01 K normally comes with its uncertainty, the curve it was read from, and the thermometry (P-21, P-23, P-53, P-54). The curve for the 95.39 K sample and a statement of thermometry are needed; an independent Tc check (e.g., resistive or SQUID) would be good to have.

**Strongest reading.** The Figs. 1-2 sample shows a screening midpoint at 86.4 K on the cryostat's temperature scale (Ext. Data Fig. 13c); the Figs. 3-4 sample's 95.39 K is asserted without its curve, and neither value has an uncertainty or a stated relation to the true flake temperature.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods V, Table I, Ext. Data Fig. 13c, Methods I; C-002; C-003
- **Would settle it:** The zero-field screening curve of the Figs. 3-4 sample with the thermometer location, calibration and a laser-power series showing the transition does not move with illumination.

### A-04: Ageing attributed to oxygen loss

**Claim (verbatim).** "We believe that the change in sample properties is consistent with a change in oxygen doping in BSCCO." (Methods XI, p. 9)

**Internal evidence.** Ext. Data Fig. 13: defect fraction 27% → 15%, stronger Bragg peaks, Tc 86.4 → 87.5 K. The account requires that the sample started overdoped ("we might be in an slightly over-doped regime"), which is not measured. The text is internally inconsistent about the timeline: "measured in late 2025", stored "≈ 7 months", "After 10 months", "11 months apart" (Ext. Data Fig. 13a caption), "September, 2025" and "October, 2025" for the first maps, and "December, 2025" for the first Tc curve (P-3, P-51).

**Alternatives.** Thermal cycling, surface degradation or strain relaxation of the exfoliated flake could change pinning; for an underdoped starting point, oxygen loss would lower Tc, not raise it. None is excluded.

**Standard practice.** Ageing claims normally state the storage conditions and dates precisely and add a doping-sensitive measurement (P-51). The dates need reconciling; a doping measurement is good to have.

**Strongest reading.** The same flake, re-measured months later, shows fewer lattice defects and a 1.1 K higher screening midpoint; oxygen loss from an overdoped state is one consistent account among several.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods XI; Ext. Data Fig. 13
- **Would settle it:** A doping estimate (e.g., from Tc against a known dome, or Raman/ARPES on a sister flake) before and after storage, with the measurement dates stated once.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (all temperatures and comparisons in E and F)
- Registry changes made in this phase: none
