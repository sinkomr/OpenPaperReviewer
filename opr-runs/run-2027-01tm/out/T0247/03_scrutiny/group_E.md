# Phase 3: Group E, Transport

### E-01: Linear MR

**Claim (verbatim).** "Both the positive and negative MR from 350 K down to 5 K display nearly linear behavior without saturation, which is typical in Weyl semimetals [36, 37, 38]." (Sec. 2.4, pp. 9–10)

**Internal evidence.** Fig. 7a: 325 K and 300 K traces are curved over 0–50 kOe; the text on p. 9 itself says the slope increases or decreases with field. MR amplitudes are below about 1 %.

**Literature.** WTe2 MR is close to quadratic [C-006]; TaAs MR is quadratic at low field and its negative MR needs B ∥ I [C-007]; SrRuO3 does show linear positive MR [C-008].

**Alternatives.** Negative linear MR in a ferromagnetic metal commonly comes from suppressed spin-disorder scattering.

**Standard practice.** Quantify linearity and state field-current geometry.

**Strongest reading.** MR is small, unsaturated to 50 kOe, and roughly linear below about 200 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7a; C-006
- **Would settle it:** dMR/dH plotted against field at each temperature.
- **Summary:** The 300–350 K curves in Fig. 7a are visibly curved, and refs. [37] and [38] report quadratic low-field MR, not a linear signature of Weyl nodes.

### E-02: AHC sign and size

**Claim (verbatim).** "Experimentally, we observed a reversal in the sign of the AHC and a twofold increase in its maximum magnitude at low temperatures, as shown in Fig. 7d and Supplementary Fig. 5b" (Sec. 3.3, p. 15)

**Internal evidence.** Suppl. Fig. 5b: 350 K about +14 at low field (11.5 at 50 kOe) and 100 K about −26 at 50 kOe for positive H. Recomputed from Fig. 8: 0.6 µΩ cm / (152 µΩ cm)² = 26 (Ω cm)⁻¹. Ratio 1.9 (2.2 at 50 kOe). Two samples are said to agree; one is shown.

**Literature.** Ref. [25] found about 17 (Ω cm)⁻¹ and a sign change with temperature in polycrystalline Mn3Ga [C-003].

**Alternatives.** None that removes the sign change; its interpretation is E-03.

**Standard practice.** Uncertainty from geometry and second-sample data would be usual.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Suppl. Fig. 5b
- **Summary:** Opposite signs and maxima of 13.7 and 25.8 (Ω cm)⁻¹ are visible; the ratio compares a low-field 350 K maximum with the 50 kOe value at 100 K.

### E-03: Transport as proof of Weyl reconstruction

**Claim (verbatim).** "Transport measurements reveal a sign reversal of the anomalous Hall conductivity alongside a significant enhancement in its magnitude below the MST, providing experimental proof on the redistribution of the Berry curvature and a corresponding reconstruction of the Weyl-node manifold." (Sec. 1, p. 4)

**Scope.** This block judges the "experimental proof" part; the sign reversal and size change are E-02.

**Internal evidence.** The paper models ρ_A at 100 K as S_A ρxx² M (conventional, ∝ M), so the larger σ follows the larger M. Fig. 5 shows no enhancement at E_F (D-05). It does not give the calculated Hall vector's sign relative to the net moment for both phases, so it neither predicts nor excludes the sign change. No quantity measured is sensitive to node positions.

**Literature.** Ref. [25] saw the sign change and interpreted it without Weyl nodes [C-003].

**Alternatives.** A change of net moment and magnetic order, extrinsic (skew or side-jump) scattering, and powder-averaging of domains all change sign and size of ρ_yx.

**Standard practice.** Single crystals, direction-resolved σ compared with calculation, or spectroscopy (which the paper lists as further work).

**Strongest reading.** The AHE changes sign and size across the transition, which is compatible with a changed electronic and magnetic state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5b,d, 8c,d, Sec. 3.4
- **Would settle it:** ARPES on both phases, or single-crystal tensor-resolved AHC compared with converged DFT.
- **Summary:** A polycrystal Hall signal cannot identify Weyl nodes; the calculation as reported shows no enhancement and does not fix the sign change, and the low-temperature AHE is fitted as proportional to magnetisation.

### E-04: AFM Hall term at 350 K

**Claim (verbatim).** "the low-field nonlinearity and sign reversal of ρyx vs M are attributed to an additional, unconventional AHE component, ρAF yx , which is intrinsically coupled to the nearly 120◦ triangular AFM order." (Sec. 2.4, p. 10)

**Check.** Fig. 8a shows a saturating step of about 0.65 µΩ cm at M near 0.5 emu/g, far larger than the M-linear term. The same behaviour is reported for Mn3Ge [C-016] and polycrystalline Mn3Ga [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A large Hall step of sign opposite to the small magnetisation term is the known signature of this order.

### E-05: Where humps occur

**Claim (verbatim).** "Notably, a pronounced hump-like feature emerges at moderate fields (< 10 kOe) below ∼ 150 K and vanishes at higher fields" (Sec. 2.4, p. 11)

**Internal evidence.** Fig. 7c: sharp peaks of both signs at 200, 250 and 300 K, where the step changes sign. Suppl. Fig. 5c shows only one field-sweep half.

**Literature.** Ref. [25] reports the hump below 100 K [C-003].

**Alternatives.** The 200–300 K peaks look like two opposite-sign AHE steps with different switching fields.

**Standard practice.** Analyse every temperature with one procedure and show both branches.

**Strongest reading.** A low-field non-monotonic excess over the M-linear fit is present at 100 K and below.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c
- **Would settle it:** The same decomposition at all temperatures.
- **Summary:** Small humps appear at 100 K and below, but Fig. 7c shows larger low-field peaks at 200–300 K, which the text does not discuss.

### E-06: Topological Hall effect

**Claim (verbatim).** "accompanied by dramatic variations in the anomalous Hall effect and appearance of topological Hall effect." (Abstract)

**Internal evidence.** ρ_T = ρ_yx − R0 H − S_A ρxx² M, with R0 and S_A fitted above 26 kOe and not given; ρ_T vanishes at high field by construction. At 350 K the same paper needs a further M-independent AF term; at 100 K it is set to zero without a test. The zero-field structure is coplanar, so spin chirality vanishes; canting is proposed, not measured. Fig. 7c shows two competing Hall signs at 200–300 K.

**Literature.** Opposite-sign AHE components mimic topological Hall features [C-004] [C-005], both cited by the paper for the "hallmark". Ref. [25] reported a topological-like signal [C-003], with the same method.

**Alternatives.** (1) Two AHE channels (residual hexagonal or AF-type response plus the ferromagnetic one) with different switching fields; (2) mixed crystallites or phases; (3) ρ_A not linear in M in a powder of anisotropic grains. None is excluded by a measurement.

**Standard practice.** Minor loops, first-order reversal curves, or a two-component fit, and independent evidence of chirality (P-10).

**Strongest reading.** Below about 150 K the Hall resistivity has a low-field part that is not proportional to M. That is an observation (E-05), not a narrower form of a topological Hall effect, whose content is the spin-chirality origin.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 7c, 8; C-004; C-005
- **Would settle it:** Hall and M minor loops with a two-component fit, and in-field neutron scattering for non-coplanarity.
- **Summary:** The term is a fit residual; an AF-type or two-component AHE, including the one the paper uses at 350 K, is not excluded, and no non-coplanar spin structure is observed.

### E-07: Chiral phase

**Claim (verbatim).** "Thus, an anomalous phase with spin chirality exists at low fields below approximately 150 K in Mn3 Ga." (Sec. 3.2, p. 14)

**Internal evidence.** No in-field diffraction, susceptibility anomaly or phase boundary is shown.

**Literature.** [C-005] describes why a Hall residual alone does not establish chiral textures.

**Alternatives.** As for E-06.

**Standard practice.** Independent probe of the phase.

**Strongest reading.** A Hall anomaly exists; no phase is demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Sec. 3.2; C-005
- **Would settle it:** In-field neutron or Lorentz-microscopy evidence.
- **Summary:** Rests only on the Hall residual of E-06; no structural or thermodynamic evidence for a separate phase is shown.

### E-08: Hall decomposition fit

**Claim (verbatim).** "Since the high-field region can be well described by R0 H + SA ρ2xx M , we determine the coefficients R0 and SA by fitting the high-field data" (Sec. 2.4, p. 11)

**Internal evidence.** Suppl. Fig. 5d: fitted points span Mρ²/H of about 0.07–0.13 (units 1e-10), the line is applied to 0.78 and the data leave it.

**Literature.** The procedure follows ref. [25], which tabulates R0 and S_A [C-003].

**Alternatives.** Different fit windows would change the residual.

**Standard practice.** Report coefficients, errors and window sensitivity.

**Strongest reading.** The high-field data are consistent with the linear form.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Suppl. Fig. 5d
- **Would settle it:** Coefficients for several fit windows.
- **Summary:** The fit covers only 26–50 kOe and extrapolates about sixfold; R0, S_A, their uncertainties and the range dependence are not reported.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
