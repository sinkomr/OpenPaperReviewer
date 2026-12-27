# Group E: Ca-YBCO demonstration

### E-01: Chains and bonding bands seen

**Check.** Fig. 11(a) shows straight and curved Fermi sheets. The assignment matches that used for cleaved YBCO [C-007]. The coloured curves in Fig. 11(b) are not identified as calculation, fit or guide, and chains are drawn along the X direction, opposite to the usual a/b labelling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 11(a)
- **Summary:** The map shows straight and curved sheets as described; band assignment follows established YBCO features.

### E-02: Single structural domain

**Check.** A twinned area would show chain sheets in two orthogonal directions; Fig. 11(a) shows one. This supports predominantly one domain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 11(a)
- **Summary:** Chain sheets appear along one direction only.

### E-03: k_z values of the photon energies

**Claim (verbatim).** "photon energies of 270 and 305 eV correspond to approximately kz = 8.0G001 and 8.5G001 , respectively" (Sec. 5.2)

**Internal evidence.** Recomputed: k_z = 0.5123 Å⁻¹ × sqrt(E_kin + V0), E_kin ≈ hν − 5 eV, V0 = 15 eV (not stated), c = 11.7 Å. At 270 eV k_z = 8.57 Å⁻¹ = 15.96 × 2π/c; at 305 eV 9.09 Å⁻¹ = 16.9 × 2π/c. The quoted 8.0 and 8.5 match only a unit of 4π/c. Changing V0 by ±5 eV moves k_z by about ±0.1 × 2π/c. The text says 270 eV and the caption 275–305 eV.

**Literature.** Free-electron final-state formula; no source needed.

**Alternatives.** A different definition of G001 (4π/c) would make the numbers right but then 8.5 G001 is a zone centre of the 2π/c lattice, not Z.

**Standard practice.** State V0 and G001 and place Γ and Z at their photon energies. (P-17)

**Strongest reading.** The scan changes k_z by about one 2π/c period.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.21, Fig. 11(c,d)
- **Would settle it:** The inner potential used and the photon energies of the Γ and Z planes.
- **Summary:** With G001 = 2π/c the values are about 16.0 and 16.9, a span of nearly a full period rather than half.

### E-04: Weak k_z dependence at E_F

**Check.** Fig. 11(c) shows similar sheets at all k_z; (d) changes visibly. The scan covers about one period (E-03), which does not weaken this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 11(c,d)
- **Summary:** The sheets keep their shape across the stacked maps while the 0.6 eV maps change.

### E-05: Loss features above the elastic reference

**Claim (verbatim).** "the Ca-YBCO signal shows additional spectral weight at energy losses of a few hundred meV and between approximately 1 and 3 eV" (Sec. 5.2, Fig. 11(e))

**Internal evidence.** Fig. 11(e): strong dd weight and a shoulder/peak near 0.2 eV above the reference. The reference curve is perfectly smooth, unlike the data, so it appears to be a fitted line shape, though the caption calls it a spectrum from carbon tape; the excess does not depend on that.

**Literature.** None needed.

**Alternatives.** Phonon or elastic-tail weight in the low region: possible, which is why this claim is only about excess weight.

**Standard practice.** Show the reference data points. (P-6, P-18)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11(e)
- **Summary:** Both excesses are plain in the raw spectrum.

### E-06: Magnon at 200–300 meV

**Claim (verbatim).** "Fig. 11(f) reveals a low-energy magnon feature at approximately 200–300 meV and the broader Cu dd-excitation manifold" (Sec. 5.2, Fig. 11(f))

**Internal evidence.** The raw spectrum, Fig. 11(e), has a local maximum near −0.2 eV, distinct from the elastic reference at zero. Fig. 11(f) has a single peak near −0.2 eV and no elastic peak; its deconvolution settings are not given.

**Literature.** An energy of this size is in the range reported for YBCO-family paramagnons [C-006, abstract only].

**Alternatives.** Elastic or phonon weight merged into the peak would pull it toward zero, not away. A non-magnetic origin is not tested (one momentum, no polarization analysis).

**Standard practice.** Settings, a fit including an elastic component, and a second momentum (P-11). (P-9, P-11, P-24)

**Defence.** The raw data in Fig. 11(e) (p.22) already show the feature, so the energy scale does not depend on the deconvolution. What remains is to state settings and fit uncertainty.

**Strongest reading.** A loss feature near 0.2 eV, consistent with a magnetic excitation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 11(e,f)
- **Would settle it:** Deconvolve with stated settings and fit elastic and magnon jointly, with uncertainties.
- **Summary:** A loss feature near 0.2 eV is visible in raw data; its magnetic assignment and exact energy are not tested by a stated fit.

### E-07: Agreement with earlier YBCO RIXS

**Claim (verbatim).** "the magnon energy scale agrees with previous Cu L3 -edge RIXS measurements on YBCO-related compounds (Cava et al., 1987; Magnuson et al., 2014; Minola et al., 2015)" (Sec. 5.2)

**Internal evidence.** No earlier value is quoted.

**Literature.** Cava et al. abstract: single-phase synthesis, transport and Meissner data [C-004]. Magnuson et al. abstract: XAS/RIXS study of charge transfer in YBCO6.9, no magnon energy mentioned [C-005]. Minola et al. abstract: dispersive spin excitations in YBa2Cu3O6+x [C-006].

**Alternatives.** None.

**Standard practice.** Quote the earlier energy at matching H and doping. (P-16)

**Strongest reading.** The energy scale is compatible with published YBCO spin-excitation work (Minola et al.).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005; C-006
- **Would settle it:** Replace the Cava citation and give the earlier value at H ≈ 0.34.
- **Summary:** Cava et al. 1987 reports synthesis of the 91 K superconductor, not RIXS.

### E-08: Correlating electronic structure and excitations

**Claim (verbatim).** "combined ARPES and PAX-RIXS measurements on the same Ca-doped YBa2 Cu3 O6.45 sample demonstrate the capability of the instrument to correlate electronic structure and collective excitations" (Abstract)

**Internal evidence.** Fig. 11 shows ARPES and one PAX spectrum from one crystal. No quantity from one is compared with or used to interpret the other. The doping quoted is the nominal bulk composition.

**Literature.** Hossain et al.: the cleaved YBCO surface is polar and self-doped; as-cleaved YBCO6.5 showed a surface Fermi surface with p = 0.28 per Cu, heavily overdoped, "almost irrespective of the nominal bulk doping" [C-007]. ARPES here probes that surface; RIXS at 932 eV probes much deeper. The paper does not cite or discuss this.

**Alternatives.** The crystal here has Ca substitution and may differ in surface state; the Fermi-surface area in Fig. 11(a) would tell, and is not analysed.

**Standard practice.** For correlating the two, determine the surface doping from the Fermi-surface area (P-27). (P-12, P-27)

**Defence.** The claim is of a capability, and co-acquisition without transfer (Sec. 6) shows that much. It does not show that the surface ARPES measures and the bulk RIXS measures are in the same electronic state.

**Strongest reading.** The instrument acquires both ARPES and a RIXS-like spectrum from one crystal; it can in principle relate them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.2, Fig. 11; C-007
- **Would settle it:** Extract the hole doping from the Fermi-surface areas in Fig. 11(a) and compare with bulk.
- **Summary:** Both data types were taken on one crystal, but no correlation is made and the ARPES surface doping is neither checked nor mentioned.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05, E-06
- Registry changes made in this phase: none
