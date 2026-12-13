# Group C: Magnetic-field interference

Re-read: p.4 right – p.5 left, Eq. (2), Fig. 4 and caption, and Fig. 3 for comparison. Fig. 4 was cropped from a 400-dpi rendering; values below were read from the axes (B: 20.45 px per mT; I: 36.6 px per µA in the crop).

Readings of Fig. 4 used in this group: the dashed Ic(B) envelope has a central lobe from ≈ −3.9 to ≈ +4.8 mT (width ≈ 8.7 mT, apex Ic ≈ 7.0 µA) and one side lobe each side, from ≈ −11.3 to −3.9 mT and from ≈ +4.8 to +12.3 mT (widths ≈ 7.4–7.5 mT, apex Ic ≈ 4.6 µA). No further lobes appear out to ±20 mT. Inside the lobes the colour is blue (a few ohms), not the black assigned to 0 Ω; outside, dV/dI is ≈ 12 Ω (green) rising to ≈ 20–25 Ω (orange–red) at |I| ≈ 9–10 µA.

### C-01: periodic modulation, central maximum, nodes near ±4 mT

**Claim (verbatim).** "the differential resistance exhibits a clear periodic modulation with a central maximum around B ≈ 0 and nodes near B ≈ ±4 mT." (p.4 right)

**Internal evidence.** The first minima of Ic are at ≈ −3.9 and +4.8 mT, so "nodes near ±4 mT" is a fair reading. The maximum near B ≈ 0 is a maximum of Ic; the differential resistance has a minimum there. "Periodic" rests on three lobes; the central lobe is only ≈ 1.2 times as wide as the side lobes and no lobes appear beyond ±12 mT.

**Literature.** Not needed.

**Alternatives.** Not applicable to a reading of a figure.

**Standard practice.** Ic(B) extracted with a stated criterion and plotted with the fit (P-14, P-16); the dashed lines are smooth guides whose construction is not described.

**Strongest reading.** Ic(B) has a central lobe with minima near −4 and +5 mT and one side lobe on each side, extending to about ±12 mT.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; p.4 right
- **Would settle it:** Ic(B) extracted point by point with a stated voltage criterion over a wider field range

### C-02: well-defined interference pattern, direct evidence of Josephson coupling

**Claim (verbatim).** "This supercurrent is further accompanied by a well-defined magnetic-field-induced quantum interference pattern, providing direct evidence for genuine Josephson coupling." (Abstract)

**Internal evidence.** A critical current that falls to minima and recovers in side lobes is the ordinary signature of a phase-coherent Josephson supercurrent: a superconducting short or a filament would be suppressed monotonically. To that extent Fig. 4 supports Josephson coupling. But (i) the pattern is not the Fraunhofer pattern the paper names (p.2 left, Eq. (2)): for Eq. (2) the central lobe is twice as wide as the side lobes and the first side lobe is ≈ 0.22 of the central maximum; here the width ratio is ≈ 1.2 and the height ratio ≈ 0.66; (ii) inside the lobes dV/dI is not zero on the colour scale; (iii) the Fig. 4 data do not match the Fig. 3 device in Ic or resistance (C-05), so whether the interference belongs to the junction of Fig. 3 is in doubt; (iv) the period check offered for it fails (C-03).

**Literature.** Patterns with side lobes comparable to the central lobe are the signature of current concentrated at the edges (SQUID-like), as in [40], [41] (records only; not opened). That reading is the paper's own (C-04).

**Alternatives.** Interference in a different junction or a different current path from the one in Fig. 3; flux trapping or remanent field in the magnet (no sweep direction or hysteresis shown, P-20).

**Standard practice.** Ic(B) for both sweep directions, a stated effective area with λ_L, and the same device as the R(T) and I–V data (P-6, P-33).

**Strongest reading.** Fig. 4 shows a field-modulated critical current with side lobes, consistent with Josephson coupling in some junction; it is not a Fraunhofer pattern, and it is not shown to come from the device of Fig. 3.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Eq. (2); Fig. 3(b), Fig. 3(c)
- **Would settle it:** Ic(B), R(T) and I–V measured on the same junction in one cooldown, with both field-sweep directions

### C-03: expected period ΔB ≈ 8 mT agrees with the pattern

**Claim (verbatim).** "Using the junction geometry, we obtain an expected oscillation period of ∆B ≈ 8 mT, consistent with the experimentally observed interference pattern in Fig. 4." (p.4 right – p.5 left)

**Internal evidence.** In Eq. (2), Ic vanishes at Φ = nΦ0, so the first nodes lie at B = ±ΔB. The paper itself places the nodes at ±4 mT (C-01), which by Eq. (2) means ΔB ≈ 4 mT, not 8 mT. A period of 8 mT matches the width of the side lobes (≈ 7.5 mT) and the separation of the two first nodes (≈ 8.7 mT), but in Eq. (2) that separation is 2ΔB. So the quoted period and the stated node positions cannot both fit Eq. (2). The area S "using the junction geometry" is not given. For a rough check: with W ≈ 1.1 µm (Fig. 3(a)) and the bare gap L = 150 nm, Φ0/(W·L) ≈ 2.07×10⁻¹⁵ / (1.1×10⁻⁶ × 1.5×10⁻⁷) ≈ 12.5 mT; including 2λ_L of the Nb [C-001 uses (2λ_L + d_s)w] or flux focusing lowers it, so 8 mT may be reachable, but the paper does not show the calculation.

**Literature.** C-001 defines the effective flux area of a similar lateral Nb junction as (2λ_L + d_s)w; the paper does not say whether λ_L was included.

**Alternatives.** The authors may have compared 8 mT with the node-to-node spacing; that is a factor-of-two error with respect to Eq. (2), not an alternative explanation.

**Standard practice.** P-33: area stated with λ_L and flux focusing; node positions compared with nΔB.

**Strongest reading.** The minima near ±4 mT imply ΔB ≈ 4 mT under Eq. (2); the stated 8 mT agrees only with the side-lobe width. The paper's own numbers are inconsistent with the claimed agreement.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2); p.4 right ("nodes near B ≈ ±4 mT"); Fig. 4
- **Would settle it:** the junction area used, with λ_L, and a fit of Eq. (2) (or of a non-uniform current model) to the extracted Ic(B)

### C-04: enhanced side lobes from SOC-driven edge currents

**Claim (verbatim).** "The enhancement of the firstorder side lobes may be associated with a nonuniform current distribution arising from strain-induced spinorbit coupling effects, which can redistribute the supercurrent toward the junction edges [39–42]" (p.4 right)

**Internal evidence.** The side lobes are indeed strong (≈ 0.66 of the central maximum) and the lobes nearly equal in width, which is what edge-concentrated current gives. No Dynes–Fulton reconstruction of the current density [38] is done, and the link to strain-induced SOC is asserted through the AHE (A-07), which is itself only partly supported.

**Literature.** [39]–[42] are edge-supercurrent studies in MnBi2Te4, HgTe quantum wells, MoTe2 and Bi2Te3 (records matched; not opened). They show that edge currents produce such patterns, not that strain-induced SOC in CrSb does.

**Alternatives.** Non-uniform thickness or interface transparency along the junction width; current crowding at lithographic edges; flux focusing by the wide Nb strips; parallel paths at the channel edges (relevant given B-03). None excluded.

**Standard practice.** Fourier/Dynes–Fulton inversion of Ic(B) and a comparison of junctions of different widths.

**Strongest reading.** The pattern suggests a non-uniform, possibly edge-weighted, supercurrent; its cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; p.4 right
- **Would settle it:** a current-density reconstruction from Ic(B) for junctions of several widths

### C-05: Fig. 4 shows the strained junction at 250 mK

**Claim (verbatim).** "Figure 4 presents the differential resistance map R(B, I) of the strained CrSb junction as a function of external magnetic field B and applied current I at 250 mK." (p.4 right)

**Internal evidence.** The paper describes one strained junction (Fig. 3). At 250 mK and B ≈ 0 that junction switches at ≈ 42 µA (Fig. 3(c)) and has R_N ≈ 0.27 Ω (Fig. 3(b)) and a normal-branch slope of ≈ 0.4 Ω. Fig. 4, at the same temperature, shows Ic(B ≈ 0) ≈ 7 µA, i.e. six times smaller, and dV/dI outside the superconducting region of ≈ 12–25 Ω, i.e. 40–90 times larger; inside the lobes dV/dI is a few ohms, not zero. A series lead resistance in a two-terminal measurement could add a constant offset, but would not reduce Ic by a factor of six. The paper gives no explanation (different device, cooldown, configuration or field history).

**Literature.** Not applicable.

**Alternatives.** Fig. 4 may come from a different strained device, a different cooldown or a different measurement configuration. If so, the text is wrong in identifying it; if not, the two figures are inconsistent.

**Standard practice.** P-3, P-6: quantities agree across figures, or the differences are explained.

**Strongest reading.** Fig. 4 cannot show the same junction, in the same state, as Fig. 3 without an explanation the paper does not give.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. 3(c), Fig. 4
- **Would settle it:** the device, configuration and cooldown of Fig. 4, with an I–V at B = 0 from the same data set

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05 (for B-03, E-03)
- Registry changes made in this phase: none (C-05 added in Phase 2)
