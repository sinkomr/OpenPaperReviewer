# Group B: Spatial band shifts

### B-01: periodic shift at full filling (device B1)

**Claim (verbatim).** "the flat-band position exhibits a pronounced site-dependent energy shift. Specifically, it shifts downward at both the CBN and CN sites, revealing a spatial oscillation that faithfully follows the moiré periodicity" (p. 4, Fig. 2B–D)

**Internal evidence.** Fig. 2B–D: the peak moves between about −25 and −37 mV over two repeats of a ~50 nm line; minima at the C_BN dots (about −37 mV) and shallower ones at C_N (about −31 mV), maxima at C_B. The repeat of about 22–25 nm fits √3 × 14.2 nm. The error bars in D are far smaller than the shift, and the polynomial 'fit' does not follow the points near 20 nm. The same device and listed settings give a flat-band peak near −60 mV in Fig. 4B, which is 20–35 mV away; the paper does not explain this.

**Literature.** Site-dependent spectra on an RG/hBN moiré have been reported for trilayer [C-013].

**Alternatives.** The tip acts as a local gate [C-013]; if its effect varies with topography it could contribute (an inference of this review). This is not discussed (P-13). A periodic shift of this size in phase with the moiré is hard to obtain from noise or drift.

**Standard practice.** One line cut on one device; no second bias setpoint or second tip (P-9).

**Strongest reading.** In device B1 the flat-band peak shifts by about 12 mV with the moiré period, lowest at C_BN.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2A–D
- **Summary:** Two moiré repeats show a clear periodic shift.

### B-02: same behaviour when the band is empty (device B2)

**Claim (verbatim).** "nearly identical behavior was also observed when the flat band is fully unoccupied ... the effect is robust regardless of filling polarity." (pp. 4–5, Fig. 2F–I)

**Internal evidence.** Fig. 2I is one step: about 89 mV from 0 to 8 nm, then about 70 mV from 10 to 22 nm. The peak does not return to the higher value within the line. One repeat along this direction is about √3 × 12.1 = 21 nm and the line is 22 nm, so it cannot show periodicity by itself. The levels do match B1's site dependence (high near C_B, low near C_BN and C_N). The data were taken at 77 K with 10 mV modulation, unlike the other panels. Fig. 2G shows an abrupt jump near 9 nm.

**Literature.** None needed.

**Defence.** The remote band at empty filling differs between sites by about 22 mV (Fig. 2J), and maps of a second empty-band R5G device (B3, 0.67 deg) show moiré-periodic contrast around the flat-band peak (Fig. 4D–F, pp. 6–7). The modulation at empty filling therefore stands, although Fig. 2I does not show it as periodic.

**Alternatives.** A local doping step, a domain boundary, a tip change or a strain feature would each give a single step.

**Standard practice.** Two or more periods, or a 2D map of peak energy (P-3, P-9).

**Strongest reading.** In device B2 the empty flat band sits about 20 mV lower over half of one line cut that includes the C_BN and C_N dots than over the part that includes the C_B dot.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2F–J; Fig. 4D–F
- **Would settle it:** A line cut over several periods, or a peak-energy map, on an empty flat band.
- **Summary:** The line cut shows one step over one repeat; periodicity at empty filling rests on the maps of Fig. 4D–F.

### B-03: about 15 meV

**Check.** Read from the plots, the swing is about 12 mV in Fig. 2D and about 20 mV in Fig. 2I (a step, see B-02); Fig. 2O plots 12.2 mV (14.2 nm) and 15.7 ± 2.9 mV (12.1 nm). '15' is a mean of two values that differ by more than their plotted errors, and the other R5G points run from 4.3 to 21.3 mV. The error bars are not defined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2D, I, O
- **Would settle it:** A stated definition of the offset, with uncertainty, for each device.
- **Summary:** The two named samples give about 12 and 16–20 mV.

### B-04: comparable to the calculated moiré potential

**Claim (verbatim).** "comparable in magnitude to the calculated moiré potential of graphene/hBN system" (p. 5)

**Internal evidence.** The measured shift is on the top layer.

**Literature.** The continuum moiré potential used for RG/hBN is about 15 meV, applied to the graphene layer in contact with hBN [C-013]; [C-011, C-012] are ab initio treatments of monolayer graphene on hBN, also a contact-layer quantity. An STM study of trilayer RG/hBN finds that a top-layer potential of at least 30 % of the contact value is needed [C-013].

**Alternatives.** A top-layer value equal to the full contact-layer value, three or four layers away, is a different and stronger statement than an order-of-magnitude match.

**Standard practice.** State which layer each number refers to (P-16).

**Strongest reading.** The measured shift has the same order of magnitude as the contact-layer moiré potential.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011; C-012; C-013
- **Would settle it:** A calculation of the top-layer potential in the four- and five-layer stacks.
- **Summary:** Order of magnitude agrees, but the calculated value refers to a different layer.

### B-05: remote bands follow

**Check.** Fig. 2E: +RB at about 300 (C_BN) and 315 mV (C_B); Fig. 2J: −RB near −290 (C_BN) and −268 mV (C_B). Both move the same way as the flat band by 15–22 mV, comparable to the flat-band swing. One spectrum per site and broad −RB shoulders leave a few mV of uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Remote bands move with the flat band.

### B-06: shift read as local doping

**Claim (verbatim).** "the observed energy shifts ... reflect a moiré-modulated variation of the local chemical potential. In other words, the moiré effect induces spatial inhomogeneity in local doping" (p. 5)

**Internal evidence.** A common shift of flat and remote bands (B-05) indicates a site-dependent electrostatic potential at the top layer, or a site-dependent tip effect. No local density, filling factor or compressibility is measured.

**Literature.** Not needed.

**Alternatives.** A rigid shift of all bands occurs for a local potential whether or not charge moves: for a fully filled or empty flat band, the flat-band occupation does not change at all. Tip gating [C-013], if it varies from site to site, would also shift all bands.

**Standard practice.** Extract a local filling from gate dependence at different sites, and repeat at several tip heights (P-13).

**Strongest reading.** The spectra show a site-dependent, nearly rigid energy offset at the top surface.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2E, J, p. 5
- **Would settle it:** Gate-dependent spectra at C_BN and C_B giving the gate voltage offset at which each site begins to fill.
- **Summary:** A local potential offset is indicated; local doping is not measured.

### B-07: moiré-modulated renormalization visualized

**Claim (verbatim).** "we visualize moiré-modulated spatial renormalization of flat bands in rhombohedral pentalayer and tetralayer graphene/hBN superlattices." (Abstract; p. 2)

**Internal evidence.** Fig. 2A–D shows it directly for R5G (B1), Fig. 4A–C gives energy-resolved maps of the same device, and Fig. 3A–E shows a modulated splitting (R5G, B4). For R4G the main text gives only two non-zero points in Fig. 2O (10.5 and 13.6 nm); the spatial data are in figs. S5–S7, not available.

**Literature.** An STM study of trilayer RG/hBN had already reported site-dependent spectra on the top surface [C-013]; that bears on novelty (G-05), not on whether the modulation is seen here.

**Alternatives.** Tip effects (P-13) could change the size of the modulation but are unlikely to produce the energy-dependent contrast of Fig. 4C from nothing.

**Standard practice.** Topography, line spectroscopy and maps agree for device B1.

**Strongest reading.** Moiré-periodic modulation of flat-band spectra is seen on R5G/hBN, and reported as numbers for R4G/hBN.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4
- **Summary:** Shown directly for R5G; R4G rests on two plotted values and unseen supplementary data.

### B-08: hierarchical filling observed

**Claim (verbatim).** "We observe spatially hierarchical filling, manifested as periodic energy shifts of the flat bands at the moiré scale" (Abstract)

**Internal evidence.** Periodic energy shifts are shown on B1 (B-01). 'Filling' is not measured: no site-resolved filling factor or gate sweep appears in the main text, and the B1 shift is measured with the band fully occupied, where all sites are equally filled.

**Literature.** The gate-swept STM study of RG/hBN infers layer and site potentials by comparing with a model, not a filling sequence [C-013].

**Alternatives.** The same shifts follow from a static potential landscape, or partly from site-dependent tip gating, without a demonstrated filling order.

**Standard practice.** A filling sequence would be shown by following each site's spectrum through the gate range where the band fills (P-5).

**Strongest reading.** The flat band shifts periodically in energy; if the same potential persists at partial filling, sites would be expected to fill in a sequence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 4; pp. 5–7
- **Would settle it:** Site-resolved dI/dV versus gate voltage across the filling of the flat band.
- **Summary:** Periodic shifts are seen; sequential filling is an inference that was not tested.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05, B-08
- Registry changes made in this phase: none
