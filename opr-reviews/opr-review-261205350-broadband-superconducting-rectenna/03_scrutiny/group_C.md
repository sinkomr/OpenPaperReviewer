# Group C: Mechanism and phase diagram

Re-read before this group: Sec. 2.1 (pp. 4–5), Fig. 2a, 2f, 2g and caption (zoomed). Read for this group: [14] (C-007), [40] (C-004), [39] (C-005, abstract).

### C-01: A BKT transition in the vortex regime

**Claim (verbatim).** "In the low-temperature vortex-motion regime (i), the system undergoes a Berezinskii-Kosterlitz-Thouless (BKT) transition" (Sec. 2.1, p. 4; Fig. 2g)

**Internal evidence.** No measurement that couples to a BKT transition is shown: no current–voltage curves with the V ∝ I³ criterion, no Halperin–Nelson fit of R(T) (P-39). TBKT enters only as a parameter of the inset fit in Fig. 2f, whose value is not given (Q-7). The BKT points in Fig. 2g sit at about 2 K, the lowest temperature measured, at 0 and 1 T.

**Literature.** For a 2D noncentrosymmetric superconductor in in-plane field, theory predicts a KT transition and γ ∝ (T − TKT)^−3/2 just above it [C-007]. That makes a BKT transition plausible here but does not show one.

**Alternatives.** The low-temperature rise of γ in Fig. 2f can arise from dividing a small R2ω by an Rω that goes to zero (P-16), with no BKT physics needed. A broad, inhomogeneous transition (Fig. 1d: onset 12.1 K, zero near 4 K) also gives a resistance tail that mimics BKT forms (P-42).

**Standard practice.** I–V exponents across the transition or a Halperin–Nelson analysis, with TBKT stated (P-39, P-41).

**Strongest reading.** The film's resistance vanishes near 2–4 K at low field; whether this is a BKT transition is not tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f inset, Fig. 2g (no TBKT value, no I–V data); C-007
- **Would settle it:** V–I curves at zero and 1 T between 2 and 5 K, with the temperature where the exponent reaches 3.

### C-02: Polarity from nonuniform topochemical reduction

**Claim (verbatim).** "The out-of-plane polarity potentially arising from nonuniform topochemical reduction can break inversion symmetry and may give rise to asymmetric vortex dynamics." (Sec. 2.1, p. 4)

**Internal evidence.** No structural or chemical depth profile of this film is shown (STEM, EELS, depth-resolved oxygen content) (P-34). The film has two different interfaces (LSAT below, two-unit-cell SrTiO3 above), which by itself breaks inversion symmetry; the paper does not separate that from nonuniform reduction.

**Literature.** [40] observed asymmetric residual oxygen at interfaces of La0.8Sr0.2NiO2 layers in LaAlO3/SrTiO3 superlattices by STEM and linked it to superconducting nonreciprocity [C-004]. [39] reports micron-scale inhomogeneity of superfluid density and Tc in Nd0.8Sr0.2NiO2 [C-005, abstract], which is lateral, not a vertical polarity. Both are other samples and, for [40], another compound and stacking.

**Alternatives.** Inversion asymmetry from the different top and bottom interfaces alone; a vertical strain gradient; a vertical temperature gradient (not an inversion-symmetry breaking of the film at all; see B-04).

**Standard practice.** A cross-sectional STEM or depth-resolved oxygen profile of the measured film (P-34).

**Strongest reading.** Nonuniform reduction is a possible source of inversion asymmetry, by analogy with [40]; it is not shown for this film.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, p. 4 (no structural data on the film); C-004; C-005
- **Would settle it:** cross-sectional STEM-EELS of the measured film giving the oxygen and Ni-valence profile from LSAT to cap.

### C-03: Scanning SQUID found inhomogeneous superfluid density

**Check.** The abstract of [39] states that Nd0.8Sr0.2NiO2 "shows inhomogeneous ρs0 and TC at the micron scale" from local susceptometry [C-005]. The citation is accurate. Only the abstract was read.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Asymmetric residual oxygen observed in La0.8Sr0.2NiO2 superlattices

**Check.** [40] reports by STEM "residual oxygen in La0.8Sr0.2NiO2 asymmetrically at top or bottom interfaces" of its superlattices [C-004, full text]. The citation is accurate; the paper correctly says "superlattices".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: j+ drives vortices through denser, more dissipative regions

**Claim (verbatim).** "For positive current (j+), vortices are driven through regions with higher vortex density and stronger dissipation, resulting in a larger resistance." (Sec. 2.1, p. 4; Fig. 2a)

**Internal evidence.** Stated and drawn (Fig. 2a) without calculation or measurement. No estimate links the size of R2ω/Rω (about 10^−3) to a vortex-density gradient. With B in-plane along y and current along x, the Lorentz force drives vortices along z, across the thickness; the picture is that of a ratchet across a polar film, but the paper does not derive its sign or size.

**Literature.** Theory gives vortex-regime nonreciprocity through current-modified friction and KT renormalization [C-007]; the paper does not connect its picture to that derivation.

**Alternatives.** Any mechanism with the same symmetry (B-04, B-10).

**Standard practice.** A model with a predicted sign and magnitude.

**Strongest reading.** A qualitative picture consistent with the symmetry of the data.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, p. 4; Fig. 2a; C-007
- **Would settle it:** a calculation of R2ω/Rω from a stated vortex-density gradient, compared with the measured magnitude and sign.

### C-06: Fits of γ(T) to vortex and paraconductivity forms

**Claim (verbatim).** "The inset of Figure 2f shows that the high-temperature response can be described by the paraconductivity contribution, while the low-temperature response is consistent with the vortex-motion contribution." (Sec. 2.1, p. 5; Fig. 2f inset)

**Internal evidence.** The inset at 1 T overlays γ ∝ (T − TBKT)^−3/2 on the low-temperature rise (about 2–3 K) and γ ∝ (1 − R(T)/RN)^2 on the high-temperature tail (about 8–12 K). Neither form is cited or derived at the point of use; TBKT, RN, the fitted ranges, prefactors, residuals and uncertainties are not given (P-41, P-50, P-51, P-53, P-54). Only one field is fitted. At low temperature Rω → 0 (Fig. 2b), so γ = √2R2ω/(BRωI) is a ratio of two vanishing quantities and diverges with any small offset in R2ω (P-16); the divergence is then fitted with a free TBKT. The second form, (1 − R/RN)^2, goes to zero as R → RN by construction, so agreement on the tail adds little.

**Literature.** Hoshino et al. derive γ ∝ (T − TKT)^−3/2 near TKT for vortices in in-plane field [C-007], which supports the low-temperature form. The same work expects γ ∝ (T0 − T)^−1 from vortex friction near the mean-field T0 and a "two-peak structure" of γ(T) from vortex physics alone [C-007]; a second feature in γ(T) is therefore not by itself a sign of paraconductivity. No source is given for the (1 − R/RN)^2 form.

**Alternatives.** Ratio divergence as Rω → 0; two vortex features as in [C-007]; inhomogeneous Tc (C-03) giving a shoulder.

**Standard practice.** State the forms with sources, the fixed and fitted parameters, fit ranges and residuals; test the forms at several fields (P-41, P-50–P-54).

**Strongest reading.** At 1 T, |γ|(T) has a low-temperature rise compatible with the predicted (T − TKT)^−3/2 form and a higher-temperature shoulder and tail; the assignment of the tail to paraconductivity rests on an unsourced form and is not tested against alternatives.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f inset; Fig. 2b; C-007
- **Would settle it:** fits at every field with sourced forms, stated TBKT, T0 and RN, residuals, and the R2ω offset level at the lowest temperatures.

### C-07: Crossover from vortex motion to paraconductivity

**Claim (verbatim).** "The temperature- and field-dependent nonreciprocal coefficient reveals a crossover from vortex-motion-dominated transport to fluctuation-induced paraconductivity, enabling a phenomenological nonlinear transport phase diagram." (Abstract; Sec. 2.1, p. 5; Sec. 3)

**Internal evidence.** Fig. 2f shows |γ|(T) at 1–9 T. At 1 T and 2 T, two descending segments appear (a sharp rise below about 3 K and a broad shoulder near 6 K); at 3–9 T |γ| falls monotonically from about 3–5 T⁻¹A⁻¹. This is a real feature of the data. The identification of the two segments with vortex motion and paraconductivity rests on C-06 and on the phase diagram C-08. The mean-field transition T0 that separates vortex and fluctuation regimes is not determined, and no independent probe (fluctuation conductivity analysis of Rω, Nernst, kinetic inductance) locates the crossover. The quantity γ also rests on an unstated excitation current (B-04).

**Literature.** Theory supports vortex-regime nonreciprocity below T0 and paraconductivity nonreciprocity above it [C-007]. The same theory expects two features of γ(T) within the vortex regime [C-007], so the two segments do not single out the proposed crossover.

**Alternatives.** As C-06; and the thermoelectric alternative of B-04, which would make γ a thermal rather than a transport coefficient.

**Standard practice.** An independent determination of T0 (for example from Aslamazov–Larkin analysis of Rω) and fits with sourced forms at all fields (P-40, P-41).

**Strongest reading.** |γ|(T, B) shows two regimes at low fields and one at high fields, phenomenologically compatible with vortex-dominated nonreciprocity at low temperature and a different contribution near Tc; the crossover is proposed, not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, 2g; Sec. 2.1, p. 5; C-007
- **Would settle it:** an Aslamazov–Larkin fit of Rω(T) at each field to locate T0, set against the field-dependent position of the change in γ(T).

### C-08: Constructing the phase diagram from |γ|

**Claim (verbatim).** "The evolution of |γ| with temperature and magnetic field allows us to construct the phenomenological nonlinear transport phase diagram shown in Figure 2g." (Sec. 2.1, p. 5; Fig. 2g)

**Internal evidence.** Fig. 2g has five point sets: BKT transition, vortex motion, paraconductivity, R2ω maximum and R2ω = 0. The last two can be read from Fig. 2c (for example, R2ω at 9 T peaks near 5 K and vanishes near 12 K), and the plotted positions are consistent with that. How the "vortex motion" points (about 2–3 K at 1–3 T) and "paraconductivity" points (about 3–7 K at 1–7 T) were extracted is not described (Q-8, P-2, P-14). The caption says the boundaries "are fitted using the 2D G-L formula", which imposes the same shape on all of them.

**Literature.** None specific.

**Alternatives.** Not applicable beyond those for C-06.

**Standard practice.** State the extraction criterion for each point set.

**Strongest reading.** The R2ω-maximum and R2ω = 0 lines are data-derived; the regime boundaries depend on unstated criteria.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g and caption; Fig. 2c
- **Would settle it:** the criterion used to place each VM and PC point, applied to the Fig. 2f curves.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07 (F-03)
- Registry changes made in this phase: none
