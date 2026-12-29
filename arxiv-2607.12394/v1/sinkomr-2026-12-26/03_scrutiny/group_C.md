# Phase 3: Group C

### C-01: Electrode superconductivity

**Claim (verbatim).** "The resistivity transition near Tc shows the complete suppression of resistivity to zero, confirming the onset of superconductivity in both electrodes" (Sec. 2.4, p. 16, Fig. 4a)

**Internal evidence.** Read from Fig. 4a: ρ ≈ 80 mΩ·cm at 80 K, 30 at 50 K, 10 at 30 K, 2 at 10 K. The marked "Tc" is the onset kink. By the paper's own 50% midpoint definition the transition would be near 62 K, not 91.5 K, and the zero-resistance definition is not met above 10 K. Normal state ≈100 mΩ·cm. The separate SI R(T) of a standalone electrode does show a transition near 90 K.

**Literature.** An optimally doped YBCO film has ρab(300 K) = 185 µΩ·cm [C-006].

**Alternatives.** Oxygen-deficient or damaged electrodes, or a geometry or unit error; none excluded.

**Standard practice.** Four-probe ρ(T) of each layer down to zero (P-7).

**Defence considered.** The standalone electrode of SI Fig. S5 is a different sample from the layers of Fig. 4a, so it does not show that the device electrodes were superconducting.

**Strongest reading.** The electrodes show a resistance change near 91 K; the plot does not show them superconducting in the range where Josephson data are reported.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4a; C-006
- **Would settle it:** Four-probe R(T) of both electrodes in the junction device, on a log scale, with geometry.
- **Summary:** In Fig. 4a resistivity falls smoothly from 91 K and reaches near zero only around 10 K, with a normal-state value hundreds of times that of YBCO films.

### C-02: Zero-voltage branch

**Claim (verbatim).** "The junctions exhibited a pronounced zero-voltage supercurrent branch" (Abstract; Sec. 2.5, p. 17, Fig. 4b)

**Internal evidence.** Fig. 4b: at 10 K, ±75 µA at ±0.5 mV (R ≈ 6.7 Ω); at 40 µA the voltage is ≈0.27 mV, far above the ±1 µV criterion. The dashed ±40 µA lines and the "Zero-Voltage Plateau" label have no plateau under them. The SI V(I) plot shows a plateau, but with a slope of 1.5 µV per 80 µA (≈19 mΩ), about 350 times smaller than Fig. 4b; its 1 µV threshold is crossed near 93 µA, not 40 µA.

**Literature.** None.

**Alternatives.** A filamentary short or superconducting path would give a zero-voltage branch in the SI plot; offsets or series resistance would give the lines of Fig. 4b.

**Standard practice.** I-V on the stated scale showing the branch, with Rn (P-14).

**Strongest reading.** Two incompatible I-V data sets are presented; neither establishes the branch for this junction.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 4b, SI p. 53
- **Would settle it:** Raw four-probe V(I) files at 10 K for the device of Fig. 4b.
- **Summary:** The junction I-V curves of Fig. 4b are straight lines through the origin with no zero-voltage branch at any temperature.

### C-03: Ic(T) trend

**Claim (verbatim).** "With increasing temperature, Ic decreases systematically, and the zero-voltage plateau becomes less pronounced" (Sec. 2.5, p. 17)

**Internal evidence.** Fig. 4f "No Field": ≈88 (10 K), ≈100 (40-50 K), then falls. Text: 40 µA at 10 K, 35 µA at 20 K, and also "98.07 μA at 50 K". The text gives Ic ∝ √(1−(T/Tc)²) on p. 17 and (Tc−T)² on p. 24, and later calls the low-temperature rise physical.

The paper does note a slight rise at 10-30 K in Fig. 4f and calls it physical (p. 26); that does not reconcile the two Ic values or supply the plateau.

**Literature.** None.

**Alternatives.** Different devices or criteria; not stated.

**Standard practice.** One criterion and device throughout (P-7).

**Strongest reading.** Ic falls above about 55 K in Fig. 4f.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Fig. 4b, Fig. 4f
- **Would settle it:** Ic(T) with one criterion from the raw I-V curves.
- **Summary:** The zero-field Ic in Fig. 4f rises from about 88 µA at 10 K to about 100 µA at 40 K and is twice the 40 µA quoted from the I-V data.

### C-04: Fraunhofer pattern

**Claim (verbatim).** "Ic(B) displayed the characteristic Fraunhofer interference pattern" (Abstract; Sec. 2.5.1, p. 19, Fig. 4c)

**Internal evidence.** Fig. 4c has ideal |sin x/x| side lobes (0.22, 0.13, 0.09, 0.075) reaching zero, peak heights exactly 1.0, 0.8, 0.6, 0.4, 0.2 at 10-90 K, and a 0.5 mT period. Fig. 4f gives Ic(30 K)/Ic(10 K) > 1 and Ic(50 K)/Ic(10 K) ≈ 1.1, not 0.8 and 0.6. The field is stated as out of plane, normal to the barrier, so for an ideal, aligned stacked junction it threads no flux through the barrier; misalignment or flux focusing could modulate Ic, but then Φ0 over the overlap area would not give the period. The SI map (p. 54) shows no field lobes (C-06).

**Literature.** Navarro et al. describe Fraunhofer modulation for stacked junctions with the flux quantum penetrating the junction, minima about 30 Oe apart [C-001].

**Alternatives.** Misalignment or vortex effects could modulate Ic with an out-of-plane field; a calculated curve plotted as data would give the ideal form. Neither is addressed.

**Standard practice.** Raw points from individual I-V curves with field in plane (P-13, P-14).

**Strongest reading.** A sinc-like curve is shown; it is not demonstrated to be a junction measurement consistent with the other data.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 4c, Fig. 4f, SI p. 54
- **Would settle it:** Raw I-V curves at each field, both in-plane orientations.
- **Summary:** The stated field geometry should not modulate a c-axis trilayer junction this way, and the curves disagree with the other Ic data and with the SI field map.

### C-05: Period estimate

**Claim (verbatim).** "the theoretical periodicity of the magnetic interference pattern is estimated as ΔB=Φ0/A≈26 G … This value closely matches the lobe spacing" (Sec. 2.5.1, p. 19)

**Internal evidence.** 2.07×10⁻¹⁵ Wb / 8.0×10⁻¹¹ m² = 2.6×10⁻⁵ T = 0.26 G. Fig. 4c period ≈0.5 mT = 5 G. So the estimate is 100 times too large and does not match the data either way. The relevant area for in-plane field is width × (barrier + penetration), not the overlap area: with 4 µm × ≈0.14 µm (assumed magnetic thickness) ΔB ≈ 3.7 mT.

**Literature.** Standard geometry, as in [C-001].

**Alternatives.** None.

**Standard practice.** Period from the field-threaded cross-section (P-8, P-14).

**Strongest reading.** No agreement between the estimate and the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: p. 19, Fig. 4c
- **Would settle it:** A period computed from the in-plane cross-section and compared with in-plane data.
- **Summary:** Φ0 divided by 4 µm × 20 µm is 0.26 G, not 26 G, and the plotted period is 5 G.

### C-06: Resistance map

**Claim (verbatim).** "resistance mapping revealed alternating high- and low-dissipation lobes, providing strong evidence of coherent Josephson tunneling" (Abstract)

**Internal evidence.** SI R(Bz, I): horizontal bands repeating about every 80 µA from −400 to +400 µA, each fading monotonically with |B|. Its colour scale runs to 0.5 kΩ, against about 6.7 Ω for Fig. 4b and 19 mΩ for the SI V(I). A Fraunhofer map has a boundary |I| = Ic(B) with zeros along B. The central envelope is several mT wide against ±0.5 mT in Fig. 4c.

**Literature.** None.

**Alternatives.** A plotting or model-generated pattern, or heating; not addressed.

**Standard practice.** dV/dI(I,B) with Ic(B) boundary (P-9).

**Strongest reading.** Resistance varies with current and decreases with |B|.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: SI p. 54
- **Would settle it:** The raw dV/dI matrix and acquisition description.
- **Summary:** The map is periodic along the current axis, with no lobes along the magnetic field.

### C-07: Intrinsic coupling through 40 nm

**Claim (verbatim).** "These results demonstrate intrinsic Josephson coupling across the ferroelectric BNT barrier" (Abstract)

**Internal evidence.** Depends on C-02 and C-04, which fail. Estimate: transparency ≈ exp(−2κd), κ = √(2m φ)/ħ; with m = m_e and d = 40 nm it is 10⁻⁴⁰ for φ = 0.05 eV and 10⁻¹²⁶ for φ = 0.5 eV. These are direct-tunnelling estimates with assumed barrier height and mass; hopping or resonant transport through defect states, which the paper suggests but does not show, would raise the transparency.

**Literature.** Josephson coupling in stacked cuprate/BaTiO3 junctions disappears above 2 nm [C-001]. A review of high-Tc SNS junctions with noble-metal or oxide-metal interlayers found little evidence for a conventional proximity effect in most devices [C-004]. The paper cites [51] for long-range transport; only its abstract was read and it does not show this.

**Alternatives.** Microshorts or pinholes through the barrier; a superconducting path around the junction. No measurement excludes them.

**Standard practice.** A thickness series, Rn·area scaling and in-plane Fraunhofer (P-11, P-15).

**Strongest reading.** Not established in any form.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02, C-04
- **Basis:** paper: Figs. 4b, 4c; C-001; C-004
- **Would settle it:** A barrier-thickness series with Ic, Rn and in-plane Ic(B).
- **Summary:** The evidence for a supercurrent is self-contradictory, and direct Cooper-pair tunnelling through 40 nm of insulator is negligible.

### C-08: Defects excluded

**Claim (verbatim).** "Atomic force microscopy and X-ray reflectivity confirmed smooth surfaces and sharp interfaces, excluding defect-mediated transport" (Abstract)

**Internal evidence.** AFM probes the BNT surface and XRR the laterally averaged profile; neither detects a few nanometre-scale filaments in an 80 µm² junction. The SEM and EDS images conflict with the description (A-07, A-09).

**Literature.** Delin and Kleinsasser conclude conventional proximity interpretations are mostly unsupported in high-Tc SNS junctions, whose interlayers are metals or oxide metals, not ferroelectrics [C-004].

**Alternatives.** A single filament of nm size could carry hundreds of µA.

**Standard practice.** Electrical tests: thickness and area scaling (P-6, P-15).

**Strongest reading.** The films are reasonably smooth.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-07
- **Basis:** paper: Figs. 1d, 1e; SI pp. 50, 51; C-004
- **Would settle it:** Area and thickness scaling of Rn and Ic, conducting-AFM of the bare barrier.
- **Summary:** Surface roughness and reflectivity average over large areas and cannot exclude sparse conducting defects.

## Group C summary

- Verdicts: 0 Supported, 0 Partially Supported, 2 Unsupported, 6 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04, C-07
- Registry changes made in this phase: none
