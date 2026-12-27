# Group D: Calculation and mechanism

### D-01: DFT enthalpy change under a-axis tension and compression

**Check.** The values in the text (−0.0164, −0.0175, −0.0145 eV/f.u.) agree with Table 1 (p. 15). In kbar, ±2.0 kbar is ±0.2 GPa. From the table: compression of a (and tension of b) changes ΔH by +1.9 meV/f.u. (+12 %); tension of a changes it by −1.1 meV/f.u. (−7 %) (my arithmetic: −0.0145 − (−0.0164) = +0.0019 eV; −0.0175 − (−0.0164) = −0.0011 eV). The paper's sign convention for stress is not stated but is consistent with the rows. The method (VASP, PBE, PAW, 500 eV, k-meshes 18×18×6 and 18×6×3, forces < 1 meV/Å, Eu f electrons in the core) is reported adequately for the main point, but there is no spin–orbit coupling, van der Waals correction or Hubbard U, no convergence test, and no uncertainty on energy differences of 1–2 meV/f.u., which is small compared with typical functional-dependent errors for such structural differences; the same functional is applied to both phases, so partial cancellation is expected. The strain values behind the stresses (Note 4) are not given, and the CDW phase is the commensurate "primitive" approximant of an incommensurate modulation, as the paper itself says (p. 2). The paper adds that simplified first-principles calculations cannot fully capture the thermopower of this compound (that is in [38], not here).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the numbers are consistent between text and Table 1; the calculation cannot be independently reproduced from the main text, and no accuracy is stated.

### D-02: Strain sensitivity "provides a possible microscopic basis" for the reconfiguration

**Claim (verbatim).** "This strain sensitivity provides a possible microscopic basis for mechanically induced domain reconfiguration in EuTe4."

**Internal evidence.** Table 1 compares the CDW state with the non-CDW state under ±0.2 GPa a/b stress. What variant selection needs is the energy difference between the a-polar and the b-polar variants under the same strain. By the a↔b symmetry of the parent phase this is implied by the table (the b-polar variant under a-tension has the energy of the a-polar variant under a-compression), giving a splitting of ≈ 3.0 meV/f.u. at 0.2 GPa (−0.0175 vs −0.0145 eV/f.u.), but the paper does not state this nor compute a barrier. For scale, k_BT at 300 K is 25.9 meV, so 3 meV/f.u. is 0.12 k_BT per formula unit; domain-scale bias needs the sum over a volume, and the paper does not carry the estimate through. The wedges are up to ≈ 7 µm long, where the elastic stress of an indenter is far below 0.2 GPa (B-07). The paper itself says the stress needed to "strongly destabilize" the CDW is several GPa (D-03) and that the mechanism "may not fully explain" the wide-region change (p. 6).

**Standard practice.** Computing both variants under the actual strain tensor, plus a barrier (P-25).

**Strongest reading.** At ±0.2 GPa the CDW stability changes by 7–12 % and, by symmetry, the two polar variants split by ≈ 3 meV/f.u., so anisotropic stress can in principle bias variant selection near the contact. The claim says "possible", which the calculation supports.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, p. 15; p. 6
- **Would settle it:** the variant-resolved energy and barrier under the strain tensor of a finite-element indentation model.
- **Summary:** Table 1 supports strain sensitivity of ΔH; the variant energy difference and barrier are not computed, and the far-field stress is much smaller than tested.

### D-03: Stress to "strongly destabilize" the CDW is "several GPa"

**Check.** The main text gives no calculation for this number. A linear extrapolation of Table 1 (compression slope: +1.9 meV per 0.2 GPa from ΔH = −16.4 meV) gives ΔH → 0 at ≈ 1.7 GPa (my calculation); "several GPa" is plausible if the dependence is sublinear but is not shown. It is from the unavailable Note 4, or an unreported calculation.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Table 1 gives ±0.2 GPa only
- **Would settle it:** ΔH versus stress over 0–5 GPa.
- **Summary:** the estimate is not shown in the main text; a linear extrapolation of Table 1 gives about 1.7 GPa.

### D-04: The reconfiguration "may involve both" flexoelectric bias and ferroelastic-like reconfiguration

**Claim (verbatim).** "The observed reconfiguration may involve both strain-gradient-induced flexoelectric bias and stress/strain-induced ferroelastic-like reconfiguration of CDW-coupled structural domains."

**Internal evidence.** The paper states that its experiments "do not quantitatively determine the local strain-gradient magnitude, flexoelectric field, switching barrier, or stress distribution, and therefore do not uniquely isolate either contribution" (p. 6). Evidence offered: the radial pattern near the tip (qualitative), the crystallographic and scan dependences (C-04, C-05), Table 1 (D-02). No measurement distinguishes the two, or either from a mechanical-damage origin. A flexoelectric bias also meets the conducting nature of the crystal: carriers with ρ ≈ 0.05–0.2 Ωcm and an assumed ε_r of 10–100 relax a free charge in about 4×10⁻¹⁴–2×10⁻¹² s (my calculation, τ = ε₀ε_rρ: 8.85×10⁻¹² F/m × 10 × 5×10⁻⁴ Ω m = 4.4×10⁻¹⁴ s to 8.85×10⁻¹² × 100 × 2×10⁻³ = 1.8×10⁻¹² s), so any electrostatic part of a flexoelectric field would be screened (speculation, sensitive to the assumed ε_r). Flexoelectric "pseudo-fields" in metals act on the lattice directly [C-003], but the paper does not discuss this point.

**Literature.** [6] [C-004] (trailing flexoelectric field from a scanning tip in BiFeO3), [47] [C-005] and [15] [C-006] (tip-driven switching in vdW ferroelectrics at low force) support the flexoelectric idea in insulating ferroelectrics, with a scanning-probe tip under controlled scan (the abstracts of [6] and [47] give no force or radius; [15] reports PFM readout and µN-range tip forces; the nanometre tip size is from recall for [6] and [47]); [46] (D-05) supports the stress idea.

**Strongest reading.** Both mechanisms are conceivable; neither is supported over the other, or over non-domain effects, by a discriminating measurement. The claim "may involve both" cannot be falsified by the data shown.

- **Headline:** no (the paper itself disclaims determining the mechanism)
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6 (limitation stated in the paper); C-004
- **Would settle it:** dependence of wedge size and threshold on tip radius, load and scan direction compared with finite-element strain and strain-gradient maps.
- **Summary:** hedged to the point of not being testable; the paper states that it cannot isolate either mechanism.

### D-05: Uniaxial stress realigns the CDW direction in rare-earth tritellurides

**Check.** Ref. [46] (Straquadine, Ikeda & Fisher, PRX 12, 021046 (2022)). Phase 4 reached only the record (the APS page was refused) and found no arXiv version; in Phase 7 the arXiv version (arXiv:2005.10461v2, same title and authors, DOI given) was found and read [C-007]. Its abstract reports that "modest tensile stress parallel to the in-plane a-axis can reversibly switch the direction of the ordering wavevector between the two in-plane directions" in ErTe3 and TmTe3, which is what the paper says it shows. It concerns bulk crystals under controlled uniaxial stress, a different regime from a local indenter, and not EuTe4; the paper uses it only for the sensitivity of CDW order to anisotropic strain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** the opened source reports stress-induced switching of the CDW wavevector direction in RTe3.

### D-06: Strain-gradient fields near cracks or indentations induce local polar-domain responses

**Check.** [6], [15] and [47] (abstracts opened: [C-004], [C-006], [C-005]) report tip-induced local domain responses in a BiFeO3 film (scanning-probe tip), in CuInP2S6 ("nano-tip imprinting") and in suspended vdW ferroelectrics (ultralow tip force). [48] (BaTiO3 thin films) was not opened. "Near crack or indentation regions" is a fair general description of tip-loaded regions, though these sources use scanning-probe tips with controlled scan, in insulating ferroelectrics (the readout by piezoresponse force microscopy was confirmed for [15] only; for [6] and [47] it is recall). The paper's use is general background and is within what the sources report.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-005; C-006
- **Summary:** three of the four cited sources (abstracts) report tip-induced domain responses; the regime differs (insulators, nanometre tips).

### D-07: Flexoelectric coupling can induce or control polar distortions in metallic or conducting systems

**Check.** [25] (abstract opened [C-002]): first-principles theory of flexoelectric switching in the polar metal LiOsO3, with a critical bending radius estimated. [26] ([C-003] abstract): flexoelectric fields polarise the metal SrRuO3, from heteroepitaxial strain gradients. [27] ([C-017], abstract read in Phase 7): dipolar vortices induced by twisted bilayer stacking in metallic SrRuO3 membranes "despite the presence of free charge", correlated with flexoelectricity from shear strain gradients. So the statement is borne out by [25] (theory), [26] and [27] (experiment). It says "theoretical and experimental", which matches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-017
- **Summary:** [25] (theory), [26] and [27] (experiments, abstracts) support it.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02 (D-04), D-01 (D-02)
- Registry changes made in this phase: none
