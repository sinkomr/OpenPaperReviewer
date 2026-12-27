# Phase 3, Group B: Re O2 edge

Passages re-read: pp. 5–7, Fig. 2 (panels cropped at 300 dpi), Supp. Notes 3–4, Figs. S2, S4.

Lattice heating at this density (calculation, used below):
- Absorbed energy density: n·hν = 4.1 × 10²¹ cm⁻³ × 3.1 eV = 2.0 kJ cm⁻³.
- Excess above the gap, released to the lattice as carriers cool: n·(hν − Eg) ≈ 4.1 × 10²¹ × 1.6 eV = 1.05 kJ cm⁻³.
- Dulong–Petit heat capacity with 16 atoms per cluster: 1.73 J cm⁻³ K⁻¹ for the measured cell [C-009], 2.23 J cm⁻³ K⁻¹ for the paper's DFT cell.
- Hence ΔT ≈ 470–610 K once carriers have cooled, before diffusion, and up to ≈ 900–1,200 K after recombination.
- The energy reaches the phonon bath on the carrier-cooling time (~1 ps). Thermal expansion of the lattice is slower: the parent method places it at "10’s to 100’s of picoseconds" in oxides [C-007]. So the hot-phonon contribution to the spectra, not expansion, is what is at issue within 2 ps.
- Assumptions: the paper's density; Eg = 1.5 eV [C-001]; no heat diffusion in the first few ps. ΔT scales linearly with n, so the conclusion that heating is hundreds of kelvin holds unless n is overstated by about an order of magnitude.

### B-01: ~45 eV feature blueshifts and weakens

**Check.** In Fig. 2a the positive band's low-energy edge moves up in energy over ~1 ps, and in Fig. 2b the 0.07 ps maximum (≈ 44.6–46.3 eV) gives way to a 1.7 ps maximum at ≈ 46.25 eV, with the ~45 eV part reduced. The ΔOD is a reflectivity change (A-09), so "shift" refers to the reflectivity feature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The blueshift and loss of the ~45 eV positive signal are visible in Fig. 2a and 2b.

### B-02: ~47.8 eV negative feature does not shift or decrease

**Check.** In Fig. 2a the negative band at ≈ 47.3–48.3 eV stays at the same energy over 0–1.8 ps. In Fig. 2b it is present at both delays, and it is clearer at 1.7 ps. Its amplitude fluctuates (darker patches near 0.4 and 0.9 ps) but shows no decrease. Lineouts are normalized, so amplitudes between delays cannot be compared exactly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No shift or decay of the ~47.8 eV bleach is visible within the 1.8 ps window, though amplitudes are only qualitative.

### B-03: 44–46.5 eV increase is due to holes

**Check.** In the BSE state filling (Fig. 2c top, S4a), holes produce positive ΔOD at ≈ 44–46 eV, and electrons (Fig. 2c bottom) produce negative ΔOD at 40–43 and 48–49 eV. This rests on A-09 and A-10. Agreement at Re is good in the ground state. The assignment follows from the model, and is consistent with hole-induced opening of 5p → 5d (VB) transitions [C-012 uses the same logic for Si].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, S4a; C-012
- **Summary:** The BSE hole and electron responses place positive hole signal at 44–46 eV, consistent with the data.

### B-04: 0.8 ± 0.2 ps timescale and ~0.4 eV shift

**Claim (verbatim).** "The spectral shift associated with hole thermalization in the VBs occurs on a timescale of 0.8 ± 0.2 ps, with an energy shift of ~0.4 eV (Fig. 2d)." (p. 7)

**Internal evidence.**
- Fig. 2d is an amplitude trace at fixed energy (44–45 eV), not a shift trace. It decays from ≈ 9 to ≈ 3 × 10⁻⁴ with τ = 0.8 ± 0.2 ps on an offset.
- Point-to-point scatter is ≈ 1 × 10⁻⁴; the quoted error is plausible for that scatter.
- The fit function, IRF and the meaning of ± are not stated (P-3, P-23).
- The ~0.4 eV shift has no figure, no method (peak, centroid or edge) and no uncertainty.

**Literature.** Comparable XUV work extracts shifts from a fitted peak position against delay, with the IRF stated [C-006, C-012].

**Alternatives.** At fixed energy, a loss of signal at 44–45 eV can come from:
- a shift (the claim);
- a population loss (Auger at > 1 pair per cluster [C-008], A-02; or diffusion out of the near-surface probed layer);
- lattice heating of ≈ 500 K over the same ~1 ps (calculation above), which is not modelled;
- a dispersive reflectivity contribution (A-09).

The fixed-energy trace cannot separate these.

**Standard practice.** Peak or centroid position against delay with a fit and IRF (P-9, P-23).

**Strongest reading.** The 44–45 eV hole signal decays with τ ≈ 0.8 ps. That this is the timescale of a ~0.4 eV shift is plausible but not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, p. 7
- **Would settle it:** Fitted peak or centroid energy of the hole feature against delay, with the IRF-convolved fit and the stated meaning of ±.
- **Summary:** Fig. 2d shows a 0.8 ps amplitude decay at fixed energy; the ~0.4 eV shift and its timescale are not shown directly.

### B-05: BSE "agrees well" at 0.07 ps

**Claim (verbatim).** "This theoretical assignment agrees well with experimental spectra immediately following photoexcitation, suggesting that transitions are being probed from deep VBs into CBs near the CBM." (p. 6)

**Internal evidence.**
- In Fig. 2b (0.07 ps) the theory (Eh = 3.1, Ee = 2.0 eV) has two peaks, at ≈ 44.0 and ≈ 45.9 eV, with a minimum at ≈ 44.9 eV. There the experiment has its maximum.
- The experiment is a broad plateau at ≈ 44.6–46.3 eV.
- Lineouts are normalized and offset, and the cutoffs were chosen from a coarse set (1.5, 2.0, 2.5, 3.1 eV), with no metric (P-28, P-7).

**Literature.** None needed.

**Alternatives.** The low-energy theory peak sits ≈ 0.6 eV below the experiment's. Excitonic or many-body shifts not in the model, the PBE gap error (A-03) and dispersive reflectivity (A-09) could each contribute.

**Standard practice.** A residual or a scan over Eh and Ee with a goodness-of-fit measure.

**Strongest reading.** The theory reproduces the energy span and sign of the early signal. The detailed line shape is not reproduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** A residual or χ² over a finer Eh × Ee grid for the 0.07 ps lineout.
- **Summary:** The theory captures the span and sign but has a dip at ~44.9 eV where the data peak; "agrees well" is qualitative.

### B-06: Holes thermalize at the Re edge

**Claim (verbatim).** "This suggests that there is significant thermalization of holes at the Re O2 edge following photoexcitation" (pp. 6–7)

**Internal evidence.**
- The low-energy (deep-hole) part of the positive band weakens and the band's weight moves up (B-01).
- The BSE hole spectra (Fig. 2c top) show that lowering Eh from 3.1 to 2.0 eV removes the ≈ 44 eV peak and keeps the ≈ 46 eV peak, which is the measured trend.
- This specific signature is why the hole interpretation is reasonable.
- Uncertainties are missing for the cutoffs (P-3).

**Literature.** Sub-picosecond hot-carrier cooling after above-gap excitation is the ordinary behaviour of semiconductors, and XUV studies resolve it [C-006, C-012].

**Alternatives.**
1. Population decay: Auger [C-008] or transport out of the probed depth. This would reduce the whole band; preferential loss of the low-energy part argues against it as the only cause.
2. Heating of the phonon bath by up to ≈ 500 K as carriers cool (calculation above). Its spectral effect is not modelled, although the parent method treats thermal effects as a separate contribution [C-007].
3. Dispersive reflectivity (A-09).
4. BGR recovery (B-10).

None is excluded by a measurement (P-8). Hole cooling is still the most direct reading of the line shape change.

**Standard practice.** A fluence series and a thermal (heated-ground-state) reference spectrum would be expected; both are missing. The verdict does not depend on them, because the deep-hole signature is specific.

**Strongest reading.** The Re-edge hole signal changes as a hole-cooling model predicts, on ≈ 1 ps. Heating and dispersive contributions remain unquantified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b, 2c, S4a
- **Summary:** The loss of the deep-hole feature with retained near-edge signal matches the BSE hole-cooling signature on ~1 ps.

### B-07: Minimal electron thermalization at the Re edge

**Claim (verbatim).** "but minimal thermalization of electrons. Further, the blueshift observed experimentally at ~45 eV in Figure 2a is well described by BSE theory modeling hole thermalization at the Re O2 edge, with no electron thermalization modeled." (p. 7)

**Internal evidence.**
- Both delays are modelled with Ee = 2.0 eV (Fig. 2b), and the ≈ 47.8 eV bleach does not shift (B-02).
- The Re-edge electron model is strongly sensitive to Ee (Fig. 2c bottom, S4b): near 40.5 eV the electron-only ΔOD goes from ≈ −1 × 10⁻⁴ (Ee = 1.5 eV) to below −8 × 10⁻⁴ (Ee = 3.1 eV), and over 41–43 eV it stays at ≈ −2 to −7 × 10⁻⁴ for Ee = 3.1 eV, where the hole-only spectra are near zero. The data show no such negative signal at any delay.
- In the model, then, electrons above ≈ 2.0 eV from the VBM (≈ 0.8 eV above the DFT CBM) are absent already at 0.07 ps, although a 3.1 eV pump can place them up to ≈ 1.9 eV above the CBM (Fig. 2e arrows).
- So the data show no change after 0.07 ps. They cannot tell "electrons never hot" from "electrons cooled within the ≈ 0.1 ps rise" (Fig. 2d, 4a).
- The Se edge needs Ee = 3.1 eV for the same delays (C-04, C-06). No single electron distribution satisfies both edges in this model.

**Literature.** Shih & Berkelbach find a heavier electron than hole at the band edges (m*e = 1.26, m*h = 0.61 m0 [C-003]). That makes slower electron than hole cooling plausible but does not show it.

**Alternatives.**
- Electron cooling faster than the first delay.
- Model insensitivity or error in the CB response, given that the ground-state Se mismatch above 57 eV (A-10) is in the CB region.
- Electron features masked by the stronger hole and BGR signals (component 2 + 3 is ~10× weaker than component 1, Supp. Note 3).

**Standard practice.** One distribution fitted jointly to both edges (P-27); fits with stated uncertainty on Ee (P-28); delays inside the rise.

**Strongest reading.** At the Re edge, no change in the electron-sensitive features is resolved between 0.07 and 1.7 ps. Whether electrons thermalize little, or fast, is not decided.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c, S4b, 2e; paper: p. 8 (Se cutoffs)
- **Would settle it:** A joint fit of both edges with a single Ee(t), Eh(t) per delay, including delays below 70 fs, with uncertainties on the cutoffs.
- **Summary:** No electron change is resolved after 70 fs, but the model already excludes hot electrons at 70 fs and conflicts with the Se-edge cutoff.

### B-08: 1.7 ps hole cutoff value

**Claim (verbatim).** "This lineout was modeled with a state-blocking Ee and Eh of 2.0 eV." (p. 6)

**Internal evidence.** The Fig. 2b caption says holes are filled "1.5 eV below the CBM (1.7 ps, orange dashed line)", while the text gives 2.0 eV. Orange is the 2.0 eV colour in Fig. 2c, which favours the text. The difference feeds the "0.6 eV higher hole cutoff" comparison (D-02).

**Alternatives.** A caption typo.

**Standard practice.** One value throughout (P-16).

**Strongest reading.** Probably 2.0 eV, but the paper gives both.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b caption, p. 5; paper: p. 6
- **Would settle it:** Correct the caption or the text.
- **Summary:** The caption gives 1.5 eV and the text 2.0 eV for the same 1.7 ps hole cutoff.

### B-09: SVD components assigned to holes, BGR and electrons

**Claim (verbatim).** "The first component is best described by hole thermalization in the VBs, as demonstrated by our BSE theory in Figure 2c (top). The second and third components are well described by band gap renormalization (BGR) and absorption by electrons in the CBs." (p. 7)

**Internal evidence.**
- Supp. Note 3 retains three components, but components 2 and 3 "are combined in a weighted average" (Fig. S2b), with the weights unstated (P-9). So they are not shown separately.
- Each SVD component is rank one, a fixed spectrum times a time profile (calculation). It can change amplitude but cannot represent a spectral shift.
- So "component 1 … described by hole thermalization", which the paper itself defines as a blueshift (pp. 6–7), cannot be a property of component 1 alone. A shift has to appear as a derivative-shaped admixture of later components, which is what Fig. S2b shows (+ at ≈ 44.7, − at ≈ 46.5 eV).
- The SVD is used without rotation or a target model (P-29).

**Literature.** SVD components are mathematical; physical spectra are usually obtained afterwards with a kinetic or target model, as in [C-006] (Eq. 1).

**Alternatives.** Components 2 and 3 may carry the hole blueshift itself, core-exciton screening [C-013], heating, or dispersive reflectivity, as well as or instead of BGR and electrons.

**Standard practice.** A target or global analysis with physically constrained spectra (P-29); separate display of components 2 and 3.

**Strongest reading.** Three singular values are needed. The dominant one has the hole-dominated spectral shape, and the weak remainder is derivative-like. The physical labels of the components are not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Note 3, Fig. S2; paper: pp. 6–7
- **Would settle it:** Global target analysis with BSE-derived basis spectra (hole, electron, rigid shift, heating), with components 2 and 3 shown separately.
- **Summary:** Unrotated SVD components are assigned to processes, and a rank-one component cannot carry the hole blueshift attributed to it.

### B-10: BGR observed around ~46.5 eV

**Claim (verbatim).** "In addition to photoexcited electron and hole dynamics, SVD reveals that BGR is observed around ~46.5 eV. Microscopically, photoexcitation modifies the Coulomb screening, reducing the band gap.35" (p. 7)

**Internal evidence.** The only evidence is the weighted 2 + 3 component, a derivative shape of ≤ 5 × 10⁻⁵ (Fig. S2b), an order of magnitude below component 1. The paper's p. 5 description has the ~46.5 eV feature blueshifting with time, which is consistent with a recovering redshift but not specific to it. There is no fluence dependence and no BSE model of BGR.

**Literature.** Rossi et al. [C-013] show photo-induced Coulomb screening of core excitons (ZnO K-edge), a related but different effect: a core-exciton shift, not a valence band gap reduction. It supports a screening-induced edge shift in general.

**Alternatives.** As in B-09: the hole blueshift itself, core-exciton screening, lattice heating (≈ 500 K, see top), dispersive reflectivity. None is tested (P-8).

**Standard practice.** A density-dependent shift and a model of the shifted spectrum.

**Strongest reading.** A weak derivative-like component near 46.5 eV indicates a small edge shift of unidentified origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Fig. S2b, p. 7; C-013
- **Would settle it:** The shift amplitude against fluence, and a BSE spectrum with a rigid gap reduction compared with component 2 + 3.
- **Summary:** A weak derivative-like SVD residue is labelled BGR without a test that separates it from hole shifts, screening or heating.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-07 (D-02, D-04, D-07, D-08), B-09, B-10 (F-03)
- Registry changes made in this phase: none
