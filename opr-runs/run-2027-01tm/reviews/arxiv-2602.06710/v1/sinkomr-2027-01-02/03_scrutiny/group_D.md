# Phase 3: Group D: Interpretation and mechanism

### D-01: Circular current is exclusively a ratchet effect

**Claim (verbatim).** "To demonstrate that the circular photocurrent is caused by exclusively the ratchet effect" (Sec. II, p. 3; Title; Sec. V)

**Internal evidence.** The evidence is the contrast with one grating-free flake (B-05) and a model whose circular term needs Ξy (C-02, C-03). The grating asymmetry is never varied: the two combs TG1 and TG2 are separately contacted in Fig. 1, but their potentials are not stated or swept, and no mirrored or symmetric grating is measured.

**Literature.** Unpatterned tellurene itself gives helicity currents along c with a gate-dependent sign or minimum at neutrality [C-001]. In graphene-based ratchets the asymmetry is changed by gate voltages to establish the mechanism [C-004].

**Alternatives.** (1) Intrinsic tellurene photocurrent of this flake, not bounded by another flake. (2) Intrinsic mechanisms enhanced or made non-uniform by the grating's near field. (3) Contact or edge photocurrents under a grating-structured field. The paper tests none directly.

**Standard practice.** Bias the two combs to reverse Ξx; measure both directions; compare mirrored gratings (P-12).

**Strongest reading.** The grating device shows a large helicity current and one unpatterned flake showed very little, so the grating plausibly contributes. The rough conversion of [C-001] (B-05) is too uncertain to decide how much is intrinsic. That the whole current, or most of it, is a ratchet current set by Ξ is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. S1, Sec. III; C-001; C-002; C-004
- **Would settle it:** Reverse or null the grating asymmetry with TG1/TG2 bias and see whether J_circ follows.
- **Summary:** A grating contribution is suggested by one control; an exclusively ratchet origin is not established.

### D-02: Gate dependence follows from the theory

**Claim (verbatim).** "The gate voltage dependence of the circular ratchet amplitude presented in Fig. 4 follows from the theory presented above." (Sec. IV, p. 5-6)

**Internal evidence.** The argument is qualitative: J ∝ N while non-degenerate, then constant or saturating when degenerate. No calculated curve is put on the data, and Fig. 6 has arbitrary Fermi-energy units. Estimate (calculation): at |U_G| = 20 V, E_F ≈ 57-60 meV, only 2.3 k_BT, so the crossover region covers most of the measured range. A Boltzmann N in the gap does not vary linearly with U_G. The gate dependence of Ξ, of contacts and of τ is not considered.

**Literature.** [C-002] treats degenerate carriers and gives the Boltzmann comparison only as an order-of-magnitude estimate.

**Alternatives.** Any response that grows with carrier imbalance and saturates at high density would look alike, including the intrinsic current of [C-001].

**Standard practice.** Overlay a computed γ(U_G) with stated τ(E) and one scale factor (P-14).

**Strongest reading.** The rise from near neutrality and saturation at positive U_G is consistent with a Coulomb-scattering parabolic-band model with a fixed Ξ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 6, Sec. IV; C-002
- **Would settle it:** A computed gate dependence on the same axes as Fig. 4.
- **Summary:** Only a qualitative resemblance is shown; the regimes assumed are not established.

### D-03: Sign change explained by the cube of the charge

**Claim (verbatim).** "The theory also explains the observed change of the circular ratchet current sign upon variation of the gate voltage clearly seen in Fig. 4." (Sec. IV, p. 6)

**Internal evidence.** Eq. (1) writes the static force as -∇V, so V is the potential energy of a carrier. For a fixed electrostatic potential φ(x) from the structure, V = qφ changes sign with the carrier charge q. Then j ∝ γ(q³)·Ξ(∝ q∇φ) ∝ q⁴, which does not change sign between electrons and holes (derivation from Eqs. 1, 4, 8). A sign change needs either Ξ's electrostatic part to reverse with the back-gate voltage, or another mechanism. The paper states neither and does not say how V depends on U_G.

**Literature.** [C-004] writes that the direction of the ratchet current is set by both the sign of q and of ∇V, and that if both change the direction stays. [C-001] explains a q³ sign change for an intrinsic current, where no V enters.

**Alternatives.** (1) Back-gate charge screened periodically by the metal stripes gives a density modulation that reverses with U_G, so ∇V reverses and q³∇V changes sign in effective terms: possible, not shown. (2) An intrinsic q³ current of tellurene, as in [C-001].

**Standard practice.** State the origin of V and its gate dependence (P-14).

**Strongest reading.** The sign change could follow from the model if the grating potential is induced by the gate; that is not established here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (1), (4), (8), Sec. IV; C-004
- **Would settle it:** Electrostatic simulation of V(x) versus back-gate voltage, or TG1/TG2 bias control.
- **Summary:** q^3 alone does not give a sign change when the potential energy itself is proportional to q.

### D-04: Shift of the zero attributed to electrons

**Claim (verbatim).** "The slight shift of the zero point of the current from the CNP to negative gate voltages we attribute to the fact that electrons still substantially contribute to the current." (Sec. IV, p. 6)

**Internal evidence.** Using the paper's Eqs. (8) and (12), a carrier type in the Boltzmann regime contributes ∝ N τ²/m² ∝ N µ². Cancellation then needs n/p = (µp/µn)² = (520/200)² ≈ 6.8, an electron-rich condition. The resistance maximum lies near n/p = µp/µn = 2.6 (minimum of nµn + pµp at fixed np). So with the quoted mobilities and one Ξ for both carriers, the hole contribution should dominate at U_G = 0 and the zero should move toward positive U_G. The data show an electron-like current at U_G = 0 and the zero at -5 V (1.07 THz) and -9 V (2.02 THz). The second sentence of the passage ('electron's photocurrent prevails') restates the observation.

**Literature.** Not applicable.

**Alternatives.** Different Ξ for electrons and holes; mobilities near neutrality different from those quoted; a non-ratchet contribution; a CNP position that differs from the resistance maximum.

**Standard practice.** A two-carrier estimate (P-14).

**Strongest reading.** The zero is offset from the resistance maximum; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II mobilities, Eqs. (8), (12), Fig. 4
- **Would settle it:** A two-carrier calculation with measured n, p and mobilities near neutrality.
- **Summary:** With the quoted mobilities the model predicts the opposite shift.

### D-05: Frequency ratio for electrons

**Claim (verbatim).** "we get r ≈ 2 for electrons, which is close to the experimental value" (Sec. IV, p. 6; Fig. S6)

**Internal evidence.** Eq. (13) is printed inverted: r = J_circ(f1)/J_circ(f2) from Eqs. (7), (8) is ω2(1+ω2²τ²)/[ω1(1+ω1²τ²)]; the printed form gives 0.52. The correct form gives 1.92 (Eq. 8) or 1.96 (Eq. 9) with τ = 1.14×10⁻¹⁴ s, which is what µ = 200 cm²/Vs and m = 0.1 m0 give (the SI says 1.3×10⁻¹⁴ s). Fig. S6 shows r ≈ 2.2-2.8 at positive U_G. The comparison assumes the same Ξ at both wavelengths (280 and 148 µm) and equal power calibration; neither is stated or checked. At these small ωτ the ratio is close to f2/f1 = 1.9 for almost any Drude-like mechanism.

**Literature.** Not applicable.

**Alternatives.** A 1/f dependence from another mechanism, or a frequency-dependent near field, would change or mimic the agreement.

**Standard practice.** Near-field simulation at both frequencies and uncertainties on r (P-15, P-2).

**Strongest reading.** The measured ratio at positive U_G is roughly 2.5, within about 30 % of a Drude estimate that assumes a frequency-independent Ξ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (8), (13), Fig. S6, SI
- **Would settle it:** Correct Eq. (13) and compute the asymmetry parameter at both frequencies.
- **Summary:** The number is about right; Eq. (13) is inverted and the comparison assumes equal near fields.

### D-06: Hole ratio and valence-band nonparabolicity

**Claim (verbatim).** "The latter could be caused by nonparabolicity of energy dispersion of the valence band which might result in a larger values of τ than those used in our estimations." (Sec. IV, p. 6)

**Internal evidence.** With τ = 5.6×10⁻¹⁴ s, Eq. (8) gives r = 2.5 and Eq. (9) gives 3.1, so the quoted 3.2 needs the Coulomb formula, which the text does not say. Even τ → ∞ gives at most (f2/f1)³ ≈ 6.7 from Eq. (8), so reaching 5.5 would need τ several times larger (Eq. 8: ωτ ≫ 1). No estimate of the nonparabolicity effect is given. A frequency-dependent Ξ is an unmentioned alternative.

**Literature.** The 0.19 m0 mass is cited to [26] [C-007], of which only the abstract was reached.

**Alternatives.** Different near field at the two wavelengths; a second, non-ratchet contribution on the hole side.

**Standard practice.** Quantify the proposed correction.

**Strongest reading.** The hole-side ratio is not explained by the model as parameterized.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, SI S1
- **Would settle it:** τ at the relevant density from magnetotransport, and the near field at both frequencies.
- **Summary:** A suggested cause with no estimate; the needed change in tau is large.

### D-07: Theory describes the data at both signs of gate voltage

**Claim (verbatim).** "The obtained Fermi energy dependence of the circular ratchet current describes well the experimental data for both positive and negative gate voltages." (Sec. V; Abstract)

**Internal evidence.** No theoretical curve is compared with data. With the paper's parameters, and if |Ξ| is the same on both sides, Eq. (8) makes the hole-side |γ| about 4-11 times the electron-side value at 1.07 THz (the range covers τ_n = 1.14 or 1.3×10⁻¹⁴ s and whether the conduction-band spin degeneracy of 2 is applied), whereas the measured |J_circ| at -22 V is 0.8 of that at +22 V (0.4 at 2.02 THz). The sign change (D-03), the zero shift (D-04) and the hole-side frequency ratio (D-06) are not accounted for, and the direction needs Ξy (C-03).

**Literature.** [C-002] supplies the parabolic and graphene expressions; it does not address tellurene.

**Alternatives.** The intrinsic tellurene current [C-001] has a similar qualitative gate dependence.

**Standard practice.** A quantitative overlay with stated free parameters (P-14).

**Strongest reading.** The model gives a gate trend at positive U_G (rise then saturation) and an electron-side frequency ratio that resemble the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 6, Sec. IV; C-001; C-002
- **Would settle it:** Computed J_circ(U_G) at both frequencies overlaid on Fig. 4, with a stated potential V(x).
- **Summary:** Only a qualitative resemblance at positive gate voltages; sign, shift and hole-side size are not reproduced.

### D-08: Positive-gate current carried by Weyl fermions

**Claim (verbatim).** "In the former case, the current is carried by the chiral Weyl fermions, while in the latter case it is formed in the valence band with almost parabolic dispersion." (Sec. V, p. 6)

**Internal evidence.** The paper's own Sec. IV says that at high |U_G| 'both electrons and holes have almost parabolic energy dispersion', uses the parabolic formulas with m_n = 0.1 m0 for the electron-side ratio, and its linear-band curves (Fig. 6b) decrease at large Fermi energy, unlike the data at positive U_G.

**Literature.** [C-003] finds that the Weyl nodes of tellurene lie only several meV above the conduction-band minimum, that the ordinary band mass (0.097 m0) is preserved, and that the topological properties (Berry phase) carry over to a window of at least 50 meV (low-temperature magnetotransport). So conduction electrons in this gate range can carry Weyl character. Nothing there, or in this paper, shows that the present THz current depends on it: at 300 K (k_BT = 26 meV) the paper's description of it needs no node or spin texture.

**Alternatives.** The positive-gate current is carried by ordinary conduction-band electrons.

**Standard practice.** A calculation showing that the node contributes (P-14).

**Strongest reading.** At positive U_G the current is carried by conduction-band electrons of tellurene, whose band has Weyl nodes near its bottom. That their Weyl character carries or shapes the current is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV (parabolic dispersion at high U_G), SI S1; C-003
- **Would settle it:** Low-temperature, low-density measurements that resolve a node-specific signature.
- **Summary:** The band has Weyl nodes, but nothing shows the current depends on them; the model uses ordinary band forms.

### D-09: Fermi level regimes covered

**Claim (verbatim).** "The effect is demonstrated at various gate voltages when the Fermi level lies in vicinity of the Weyl point in the conduction band, in the band gap, and in the valence band" (Abstract, p. 1)

**Internal evidence.** The gate sweep from -22 to +28 V crosses the neutrality point (Fig. 1c). With a gap far above k_BT, neutrality puts the Fermi level in the gap, and about 5×10¹² cm⁻² at ±20 V puts it in the bands (Sec. II). At small positive U_G it passes the conduction-band edge, where the node lies (estimate: about 9 meV above the edge at +3 V for a degenerate parabolic band). No E_F(U_G) is given, and at 300 K the regimes are not sharply separated.

**Literature.** [C-003] places the Weyl nodes several meV above the conduction-band edge.

**Alternatives.** None that changes the assignment. Whether the Weyl character matters for the current is D-08.

**Standard practice.** Quantify E_F(U_G) (P-14).

**Strongest reading.** As written: the helicity current is observed with the Fermi level from the valence band through the gap to the conduction band near its Weyl node, within thermal smearing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Sec. II, Sec. IV, Fig. 4; C-003
- **Summary:** The gate sweep and cited band structure place the Fermi level in the stated regimes, thermally smeared.

### D-10: Chirality drives the current

**Claim (verbatim).** "Chirality Driven Ratchet Currents in Two-Dimensional Tellurene with an Asymmetric Grating" (Title)

**Internal evidence.** The Introduction says the chirality studied is extrinsic, produced by superimposing an asymmetrical grating, and Sec. I calls the device chiral because it has no mirror planes. In that sense helicity control (B-01) in a mirror-free device is shown. That the grating's chirality drives it as a ratchet current is not (C-02, D-01). The Abstract also stresses tellurium's helical chains, but the flake's handedness is not determined, no opposite flake is measured, and the isotropic model bands contain no crystal chirality.

**Literature.** [C-005] and [C-006] show that tellurene responses tied to crystal chirality change sign between left- and right-handed flakes, which is the standard test.

**Alternatives.** A grating or intrinsic low-symmetry response that does not depend on handedness.

**Standard practice.** Compare enantiomers (P-5).

**Strongest reading.** The current depends on the helicity of the light in a tellurene device without mirror planes; that the grating's structural chirality drives it, or that tellurium's handedness matters, is untested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. I, Sec. IV, SI; C-005; C-006
- **Would settle it:** J_circ on identical gratings on left- and right-handed flakes.
- **Summary:** Helicity control in a mirror-free device is shown; neither the grating's nor tellurium's chirality is tested as the driver.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-04
- Registry changes made in this phase: none
