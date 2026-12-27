# Group E: Theory

### E-01: Mean-field calculations demonstrate finite-momentum excitons on top of a CDW state

**Claim (verbatim).** "Hartree-Fock level mean-field calculations demonstrate formation of finite-momentum excitons on top of a CDW state." (Introduction, p. 3)

**Internal evidence.** The SI (part G2) builds the interlayer particle-hole susceptibility (S13-S15), writes the instability condition 1 + V_inter(|Q|) Re Pi(Q, 0) = 0 (S16, S17) and plots the zero contour (Fig. S9), near-circular with radius close to the CB Fermi momentum, from continuum bands E_c = k^2 - 0.1 and E_v = -2k^2 - 0.2 with E_F = 0 (Fig. S7), kappa = 5 and d = 1.70 (lattice units). The calculation is a linear-response RPA criterion in a model without an intralayer CDW gap (the bands are "bare", SI G1). It is not a Hartree-Fock gap equation: no self-consistent order parameter is solved. The order parameter Δ_eff = 0.2 eV is an input ("we take", SI G3), the ordering vector is chosen by hand (Q = sqrt(0.1), θ_Q = 0, LO form "phenomenologically", Methods p. 11), and the exciton is "on top of a CDW" only in the sense that the CDW is not included in the same calculation. Because the VB top (-0.2 eV) is separated from the CB Fermi surface (0 eV) by a finite energy, the interband susceptibility has no divergence, so the instability needs V_inter above a threshold; the paper does not give that threshold, its dependence on kappa, or how far kappa = 5 lies from it. The main-text statement that the calculation shows "demonstrate formation" is therefore stronger than the SI.

**Literature.** [34] (Kaneko 2018) is cited for the tight-binding model; not opened [unverified]. C-006 reports that in an ab initio calculation the CDW gap hampers exciton formation in the CDW phase; the paper does not address it.

**Alternatives.** Without a gap equation the existence of the condensate at the stated parameters is open.

**Standard practice.** A mean-field demonstration solves the gap equation self-consistently and reports the gap against interaction strength and temperature (P-30, P-31); the benchmark [22] does so (C-002) and fixes the band parameters from earlier ARPES.

**Strongest reading.** In a two-band continuum model with an assumed screening, a linear-response condition for an interlayer excitonic instability at |Q| near k_F is met on a contour in momentum space.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. (S16, S17), Fig. S9 and its caption, SI G3; Methods p. 11
- **Would settle it:** the self-consistent gap equation with the CDW included, the gap against kappa and temperature, and the threshold.
- **Summary:** SI Fig. S9 shows the finite-Q instability criterion met in a CDW-free two-band model; no gap solution, CDW not included.

**Phase 7 change.** Verdict lowered from Unsupported to Partially Supported (severity stays Major, confidence High to Medium). The authors' reply is that Eq. (S17) is the linearised mean-field instability criterion and that Fig. S9 shows it satisfied at |Q| near the CB Fermi momentum at kappa = 5 (SI part G2: "The nearly circular contour indicates that the instability occurs at a finite ordering wave vector |Q|"). That is correct and it is the narrower statement the evidence establishes: an excitonic instability criterion at finite Q is met in a bare two-band continuum model without the CDW. "Demonstrate formation ... on top of a CDW state" still goes beyond it, because no gap equation is solved, the order parameter (0.2 eV) is an input and the CDW is not in the calculation, so the claim must be narrowed (Major: E-02 and E-04 lean on it).

### E-02: The model reproduces the characterised band structures

**Claim (verbatim).** "we reproduce the characterized band structures with spontaneous exciton formation" (Abstract; Results, pp. 8-9, Fig. 4e, f)

**Internal evidence.** Fig. 4e puts a calculated VB spectral function next to the 2L ARPES VB; Fig. 4f does the same for the CB. The calculation has these inputs fixed by hand: Δ_eff = 0.2 eV, Γ = 0.2 eV (exciton damping, in both propagators), η_c = 0.2 eV (CB broadening), kappa = 5, d = 1.70, Q = sqrt(0.1) with θ_Q = 0, and the band parameters of Fig. S7 (SI G1-G4). The CB and exciton damping are stated to be chosen "to account for the ARPES data" (SI G4: "we approximate ... by a constant phenomenological value and take Γ = 0.2 eV ... to account for the ARPES data"), and no independent determination is given. Fig. 4e: the calculated VB shows a sharp parabola with weak weight near its apex at about -0.33 eV (read, ±0.03 eV); the ARPES panel is a diffuse band with its top between -0.1 and -0.2 eV, so the apex energies differ by of order 0.1 to 0.2 eV and the calculated band is sharp where the data are diffuse (the broadening of the VB in 2L is part of B-02). The comparison is two images side by side with no residual, fit measure or common colour scale. The model has a k_F = sqrt(0.1) a^-1 = 0.089 Å^-1 for the CB (a = 3.54 Å), against about 0.25 to 0.3 Å^-1 measured (Fig. 2j, text p. 6) (Q-11), and the window of Fig. 4f (0.9 to 1.15 Å^-1) does not include the CB crossing at about 0.77 Å^-1 (M - 0.25 Å^-1). No other model (for example a CDW hybridization or a subband picture) is fitted to the same data to compare. The qualitative features the model does produce (reduced weight at the VB apex and a broad CB) follow from the imposed hybridization and damping.

**Literature.** C-002 sets the standard: the same type of model, with band parameters fixed from earlier ARPES, compared with measured spectral functions with the Fermi cutoff. [35], [36] (the group's own work) are cited for the damping; not opened [unverified].

**Alternatives.** A model with other mechanisms and equally many free parameters would give similar images.

**Standard practice.** Fixed independent parameters, a quantitative overlay (energy-resolved cuts) and a competing model (P-30, P-32, P-8).

**Strongest reading.** A two-layer model with hand-set exciton gap and damping gives a VB spectral function with reduced apex weight and a broadened CB spectral function qualitatively like the 2L images; the match is not a test of the exciton picture.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e, f; SI G3, G4 (Δ_eff, Γ, η_c inputs; "to account for the ARPES data")
- **Would settle it:** fixing the parameters independently (band parameters from the 1L and 3L data, Γ from a calculation), and comparing energy-resolved cuts of theory and 2L data with f(ω) applied.
- **Summary:** qualitative resemblance with inputs tuned to the data; apex energy and k_F differ; no alternative model.

### E-03: The CB spectral function agrees with 2L

**Claim (verbatim).** "A detailed computation leads to the spectra function of the CB shown in the left panel of Fig. 4(f), in accordance with the ARPES spectra of 2L CB shown in the right panel."

**Internal evidence.** The calculated CB broadening in Fig. 4f comes from η_c = 0.2 eV and Γ = 0.2 eV, which are inputs; SI G4 gives the one-loop electron-exciton self-energy (S32-S40) but says "a microscopic evaluation of the electron-exciton scattering rate is beyond the scope of the present analysis", so Γ is a constant set "to account for the ARPES data". The measured 10-90 % width at 10 K is about 0.14 eV and the input damping 0.2 eV produces a broader spectral function than the data. The calculated A(k, ω) in Fig. 4f is plotted without a Fermi factor and has strong weight at ω > 0 (up to +0.1 eV), while the right panel (ARPES) shows intensity at ω > 0 that, in equilibrium, would be multiplied by f(ω) (C-001, C-002, see C-05). The right panel is not on the same intensity scale and shows a hazy distribution over the window with no distinct band. The statement "in accordance" is therefore a comparison of a Lorentzian-damped parabola with an unstructured image.

**Literature.** C-001, C-002.

**Alternatives.** Any broadening of the same size would match.

**Standard practice.** P-24, P-30, P-32.

**Strongest reading.** A CB damped by 0.2 eV looks like a broad, structureless band; the data are also broad; no discriminating quantity is compared.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4f; SI G4 (Γ set to account for ARPES data); C-001
- **Would settle it:** the calculated I(k, ω) with f(ω) and the resolution, with η_c and Γ computed from the model, against the measured EDCs.
- **Summary:** the CB broadening is an input, and the theory panel lacks the Fermi factor needed to compare with data above E_F.

### E-04: Interlayer coupling leads to the odd-to-even switch

**Claim (verbatim).** "the interlayer inter-band coupling in TiSe2 plays a key role, which leads to an odd-to-even-layer switch of the excitonic state formation" (Abstract; Results, p. 10, Fig. 4g; Conclusions)

**Internal evidence.** The only calculation is for a bilayer (Fig. 4d-f; SI G). The parity argument is a cartoon, Fig. 4g: "for generic even layer cases, the interaction V_inter can always drive spontaneous excitons between two neighboring layers, forming 'paired bilayer'... for odd layer cases, the top layer would be left unpaired" (p. 10). Nothing is calculated for 3L or 4L. The interlayer interaction in the paper's own model is long-range (V_inter(q) = 2π e^2/(κ q) e^{-qd}) and acts between all layers, so the choice of which neighbouring layers pair, and why the unpaired layer of an odd stack is the top layer rather than the interface layer next to the doped substrate or the middle layer, is assumed. For 3L, layer 2 interacts with layers 1 and 3 equally, so a frustrated pairing is as natural as a "paired bilayer plus one monolayer". 1L has no partner and is consistent with the picture; the 5L and 6L data show a weaker contrast (C-08). The He I probing depth is not discussed beyond "mainly detects electronic states at the sample surface".

**Literature.** C-005 describes the 2L as "the two-dimensional limit for its 2 × 2 × 2 CDW order"; C-004 and C-002 find exciton-like order in bulk TiSe2 between bands, "rather than in different layers" (C-004). The bulk CDW has a two-layer period along c (paper p. 2), so an even-odd effect on the CDW stacking is the first alternative; the paper does not discuss it.

**Alternatives.** (i) 2 x 2 x 2 CDW commensurate with even thickness and frustrated for odd thickness. (ii) Interlayer hybridization (subband splitting) of the Γ-point VB with parity-dependent number of subbands. (iii) A parity-dependent interface effect from the doped substrate. (iv) Mixed-thickness averaging. None is tested.

**Standard practice.** A mechanism for a parity effect needs a calculation for the odd and even thicknesses shown, or a measurement that differs for the mechanism and the alternatives (a thickness-resolved CDW measurement, an interlayer-coupling measurement) (P-8, P-12, P-13).

**Strongest reading.** A bilayer interlayer-exciton model, with hand-set parameters, is compatible with the 2L spectra; that the same mechanism causes the odd-even contrast is a conjecture.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d-g; p. 10; C-005; C-004
- **Would settle it:** a model calculation for 3L and 4L with the long-range interaction between all layers, and a measurement of the CDW stacking for 2L to 4L.
- **Summary:** a bilayer calculation plus a cartoon; no 3L or 4L calculation and no test against a 2 x 2 x 2 CDW parity effect.

### E-05: CDW alone gives no spectral broadening

**Claim (verbatim).** "In principle, the formation of CDW mainly contributes to band structure renormalization without introducing the spectra weight broadening."

**Internal evidence.** Asserted. It is the step that removes the CDW as the source of the even-layer features: the paper uses it to argue the broadening and the notch are not CDW effects. Support offered is the 1L overlay of Fig. 4c, where the model has no broadening and the 1L data (no folding) are sharp. The 2L and 4L spectra show CDW folding (Fig. 2c, e) and the paper itself cannot extract the CDW gap "due the broadening VB and CB" (SI p. 7). In the bulk studies the CDW produces strong spectral-weight transfer between the VB at Γ and folded bands (C-002: spectral weight loss at Γ and gain in backfolded bands; C-003: a backfolded valence band that "mixes up with the conduction band" above Tc), and in the bulk a CDW with out-of-plane doubling couples the VB at Γ to the CB at L. In thin films with a different c-axis period, hybridization of the VB with folded states at the apex is exactly where a loss of apex weight would appear.

**Literature.** C-002, C-003, C-005.

**Alternatives.** The CDW itself is the alternative. The authors' strongest reply is that 3L also shows the folded VB (Fig. 2d, "folding" arrow) with a sharp, unnotched VB and sharp CB edge, so a CDW alone does not give the even-layer features. That removes a parity-independent CDW effect but not a parity-dependent one: the bulk order is 2 x 2 x 2 (paper p. 2), and the folded-band intensity and CDW gap by thickness are not measured (SI p. 7: gap cannot be extracted for 2L and 4L).

**Standard practice.** A measured thickness dependence of the CDW (diffraction, STM, folded-band intensity) next to the notch (P-8).

**Strongest reading.** A rigid CDW gap does not broaden a band in the simplest picture; weight transfer to folded bands near the apex is not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-e; SI p. 7; C-002; C-003
- **Would settle it:** the folded-band intensity and VB apex weight against thickness on the same films, and a calculation with the CDW included in the bilayer model.
- **Summary:** the main alternative to the exciton reading is dismissed by assertion.

### E-06: The 1L CDW-renormalised model quantitatively agrees with ARPES

**Claim (verbatim).** "Both the renormalized band structure and the Fermi energy quantitatively agree with the ARPES data of 1L TiSe2."

**Internal evidence.** Fig. 4c overlays the calculated CB and VB with a CDW gap on the 1L ARPES image. The agreement is read by eye; there is no residual or fit and the figure has no stated energy offset. The tight-binding bands come from [34], with the energy scale of E_F chosen to meet the data; "quantitatively" is a stronger word than the figure supports. The 1L ARPES has no folded band to compare the gap with.

**Literature.** [34] not opened [unverified].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** a residual between calculated and measured band positions with an uncertainty.
- **Summary:** Fig. 4c shows a visual overlay; "quantitatively" is not documented.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04
- Registry changes made in this phase: none
