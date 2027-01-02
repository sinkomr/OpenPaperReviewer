# Group A: devices, calibration and signals

### A-01: Andreev molecule in one nanotube

**Claim (verbatim).** "we realize an Andreev molecule in its minimal form using a single carbon nanotube hosting two strongly interacting quantum-dot Josephson junctions coupled through a common superconducting electrode." (p. 1)

**Internal evidence.** Device T shows two families of resonance lines with avoided crossings (Figs. 3a, 4a, S5), the signature of two coupled dots, and a flux dependence of the left-junction signal set by the right junction (Fig. 3d).

**Literature.** Ref [45] describes the fabrication [C-001]. It also reports a metallic-nanotube "device B" in the Fabry-Pérot regime with U ≪ Γ, so the quantum-dot description is not automatically true of device B (see D-04).

**Alternatives.** One dot spanning both junctions would not give two distinct line slopes; Fig. 3a excludes it for the region shown.

**Standard practice.** Charging energies and couplings are not given (P-14). Optional for this claim.

**Strongest reading.** Device T is a nanotube double dot with superconducting contacts and interjunction coupling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3d, S5
- **Summary:** Device T shows double-dot stability diagrams with a flux-dependent nonlocal signal; the dot description of device B is less secure.

### A-02: ballistic transport

**Check.** Fig. S1a shows regular conductance oscillations (period about 0.11 V) and a checkerboard pattern at 3.5 K. Over the range the two share (-27.27 to -26.73 V) it reproduces the data of ref [45] Fig. 3c for its device B (read as arXiv:2405.19192v2, at 3.6 K; pixel correlation of the rendered panels 0.99) [C-001]; Fig. S1a extends further, to -26.3 V, and the paper does not say that the data were shown before.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1a; C-001
- **Summary:** Regular Fabry-Pérot oscillations indicate ballistic transport in device B.

### A-03: cavity length agrees with lithography

**Claim (verbatim).** "yields L ≈ 700 nm for ∆E ≈ 2.5 meV. This value is in good agreement with the lithographic separation between the superconducting contacts." (p. 9)

**Internal evidence.** L = hv_F/(2ΔE) with v_F = 8.1×10⁵ m/s gives (4.14×10⁻¹⁵ eV s × 8.1×10⁵ m/s)/(5×10⁻³ eV) = 6.7×10⁻⁷ m, consistent with 700 nm (v_F is not given in the paper; the value is the one in ref [45]). The lithographic separation is stated nowhere.

**Literature.** Ref [45] gives 1 µm as "our design" for its devices [C-001]; whether that applies to this device is not stated.

**Alternatives.** None apply to a stated number.

**Standard practice.** State the separation being compared with (P-7).

**Strongest reading.** The Fabry-Pérot spacing implies a cavity of about 0.7 µm.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; C-001
- **Would settle it:** the designed or imaged contact separation of device B.
- **Summary:** The lithographic separation that the length is compared with is not given.

### A-04: loop inductance negligible

**Check.** L_J = φ0/I0 = 3.29×10⁻¹⁶ Wb / 10⁻⁸ A = 33 nH, about 270 times L_g = 120 pH. Ref [45] (preprint) reports switching currents up to 8 nA, not 10 nA [C-001]; a smaller current only enlarges the margin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2); C-001
- **Summary:** The inductance ratio exceeds 100, so the flux sets the right-junction phase.

### A-05: one flux period for both devices

**Claim (verbatim).** "the nonlocal Josephson response exhibits a periodic modulation with a flux-line current period of ∆IδR = (150 ± 10) µA for both devices." (p. 6)

**Internal evidence.** Least-squares sinusoid fits to the plotted points (vector coordinates in the PDF) give: device T, Fig. 3d 129.7 and 130.1 µA, Fig. 4b 130.6 and 129.2 µA; device B, Fig. 2c 159.6 and 160.9 µA, Fig. 4e 165.6 ± 6 and 161.3 ± 2 µA, Fig. S4b 166 ± 3 µA (read from the raster). The quoted 140-160 µA band does not contain device T (about 130 µA). The device B values (160-166 µA) lie at or just above its upper edge, and the two Fig. 2c fits are compatible with 160 µA. The difference is visible by eye: minima are 130 µA apart in Fig. 3d and 160 µA apart in Fig. 2c.

**Literature.** Not applicable.

**Alternatives.** A mislabelled current axis in one set of panels would also produce this; the paper gives nothing to decide. Different line-to-loop coupling in the two devices would explain two periods, which the text excludes by giving one.

**Standard practice.** A period per device with its uncertainty (P-2, P-10).

**Strongest reading.** Each device is periodic in the flux-line current, with periods near 130 µA (T) and 160 µA (B).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 3d, 4b, 4e, S4b
- **Would settle it:** the fitted period and the current calibration for each device.
- **Summary:** The plotted traces give about 130 µA for device T and 160 µA for device B, not 150 ± 10 µA for both.

### A-06: period equals one flux quantum

**Claim (verbatim).** "The observed period corresponds to one superconducting flux quantum Φ0 = h/2e threading the loop" (p. 3)

**Internal evidence.** Eq. (3) is the flux of an infinite straight wire, ΔΦ = (µ0 ΔI/2π) ℓ ln[(d+w)/d]. With d = 2 µm and the 65 µm side along the line (ℓ = 65 µm, w = 9.5 µm): (2×10⁻⁷ H/m)(150×10⁻⁶ A)(65×10⁻⁶ m)(ln 5.75 = 1.75) = 3.4×10⁻¹⁵ Wb (1.65 Φ0). With the sides exchanged (ℓ = 9.5 µm, w = 65 µm): (2×10⁻⁷)(150×10⁻⁶)(9.5×10⁻⁶)(ln 33.5 = 3.51) = 1.0×10⁻¹⁵ Wb. Neither gives the printed 2.0×10⁻¹⁵ Wb. The quoted ±0.1 (5%) is no larger than the current uncertainty alone (10/150 = 7%) and so includes nothing for d or the line geometry. Scaling the printed value to the measured periods would give 1.7×10⁻¹⁵ Wb (T) and 2.1×10⁻¹⁵ Wb (B).

**Literature.** h/2e periodicity is what a phase-biased loop gives.

**Alternatives.** A finite, bent line with return currents and flux focusing by the superconductor could change the estimate by tens of percent; the paper does not model this. A period of 2Φ0 or Φ0/2 would be surprising for this geometry.

**Standard practice.** Show the geometry used, or calibrate the period independently (P-10).

**Strongest reading.** The response is periodic in flux, and identifying one period with Φ0 is physically expected and of the right order; the geometric estimate as described does not demonstrate it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Eq. (3), Methods B
- **Would settle it:** the line-loop geometry actually used in the integral, with a field simulation.
- **Summary:** Φ0 periodicity is expected, but the stated geometry and formula do not reproduce the quoted flux.

### A-07: zero-bias conductance as Josephson proxy

**Claim (verbatim).** "Throughout the main text, the amplitude of this conductance is therefore used as a proxy for the local Josephson response and its nonlocal modulation" (p. 11)

**Internal evidence.** Peaks sit at charge degeneracies (Fig. S2c) and the value is flux periodic (Figs. 3d, 4b). No I-V curve is fitted to a phase-diffusion form and no Ic is extracted. The averaged conductance reaches about 0.6 e²/h in Fig. 4a, against 0.03 e²/h peaks in Fig. S2c, while the flux-dependent part in Fig. 4b is about 10%.

**Literature.** Ref [20] extracts Ic by fitting the whole I-V curve to a phase-diffusion model with a junction resistance [C-002]; it does not use the zero-bias value alone. For small E_J/k_BT that model gives a zero-bias conductance that scales as Ic² (derivation: I = Ic Im[I_{1-iη}(x)/I_{-iη}(x)], x = ħIc/2ek_BT, linear in x for x ≪ 1), so contrasts in G and in Ic are not directly comparable.

**The paper's reply.** Supp. II gives phase diffusion as the natural interpretation and notes that the signal is flux periodic. Within that model the conductance rises monotonically with Ic, so the sign of a modulation is preserved even without a fit; what is not shown is that the model applies.

**Alternatives.** Zero-bias conductance through a resonant Andreev or quasiparticle level also depends on flux if flux moves the level. This needs phase coherence and superconductivity but is not a supercurrent amplitude. Nothing shown separates the two.

**Standard practice.** Fit I-V curves at representative gates (P-11).

**Strongest reading.** The signal is superconductivity-related, phase-coherent transport that senses δR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S2, 4a, 4b; C-002
- **Would settle it:** bias traces at the "+" and "-" points against flux, fitted to extract Ic and background.
- **Summary:** Flux dependence shows phase-coherent superconducting transport, but not that the zero-bias conductance measures the supercurrent.

### A-08: pulsed switching agrees with I-V analysis

**Claim (verbatim).** "The modulation contrast extracted from these switching measurements is fully consistent with that obtained from the direct analysis of the current-voltage characteristics used throughout the main text." (p. 13)

**Internal evidence.** Fig. S4b is taken at Vg = -12.2742 V. No I-V-derived trace or contrast at that gate voltage is shown, and no numbers are given.

**Literature.** Ref [57] is the method reference; not needed to judge the comparison.

**Alternatives.** Not applicable.

**Standard practice.** Overlay both extractions at one gate voltage (P-12).

**Strongest reading.** Pulsed measurements also show a flux-periodic switching current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Would settle it:** Isw(I_δR) from both methods at the same gate voltage.
- **Summary:** The agreement is asserted; no side-by-side data are shown.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05, A-07
- Registry changes made in this phase: none
