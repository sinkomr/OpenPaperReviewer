# Group B: R(T), I–V and BKT

Re-read: pp. 3–4, Eqs. 1–7, Fig. 1(d–f) at 250 dpi, SI §2–4, Fig. S3, Table S3. References read: [24] (ref_24.md), [34] (ref_34.md).

### B-01: SF fit values for B18

**Claim (verbatim).** "The combined SF fit yields 𝑇𝑐 = 76.19 K, with extracted scattering time 𝜏 = 2.83 × 10−15 s and phase-coherence time 𝜏𝜙 = 2.06 × 10−9 s." (p. 3)

**Internal evidence.** Fig. 1(d) shows a good fit of Eq. 6 to R(T). The model has eight adjustable quantities (R0, A, A_AL, A_MT, A_DOS, Tc, τ, τφ); R0 and A are said to come from a separate linear fit, leaving six free. No uncertainty is given for any of them (P-3, P-50). τφ = 2.06 × 10⁻⁹ s lies above the stated constraint range "∼ 10⁻¹¹ to 10⁻⁹ s" (Q-5). On p. 5 the paper quotes different values "extracted from the 𝑅(𝑇) analysis", τ ≈ 1.8 × 10⁻¹⁵ s and τφ ≈ 2.4 × 10⁻¹⁰ s, without naming a sample (Q-6). τ enters Eq. 5 only inside a double logarithm, and τφ only through ln(kBTτφ/ħ) multiplied by a free amplitude, so both are weakly determined and strongly correlated with A_DOS and A_MT (P-46).

**Literature.** The one cited Bi-2212 transport study [C-004] found τφ ≈ 1–3 × 10⁻¹² s, which its authors call the largest ever observed in Bi-2212, and τ ≈ 2 × 10⁻¹⁴ s. The paper's τφ is about 10³ times larger, and its τ about 10 times smaller.

**Alternatives.** With free amplitudes, the logarithmic MT and DOS terms can trade against each other and against τφ and τ, so other parameter sets may fit equally well.

**Standard practice.** Fitted parameters with uncertainties and correlations, and a test of how they change with the fit window and bounds (P-45, P-46, P-49).

**Strongest reading.** A mean-field Tc ≈ 76 K describes the B18 transition. τ and τφ are not determined in a physically interpretable way.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 5, Fig. 1(d); C-004
- **Would settle it:** a table of all fitted parameters with uncertainties and correlation coefficients, and the fit repeated with τφ fixed at values from the MC analysis.

### B-02: R(T) in 78–100 K governed primarily by SF

**Claim (verbatim).** "The good agreement between experiment and the SF fit indicates that transport in the range 78–100 K is governed primarily by SF." (p. 3)

**Internal evidence.** The fit is stated to cover 78–88 K, but the conclusion is drawn for 78–100 K (Q-4). Fig. 1(d) shows the red curve following the data to 100 K. At 78 K the measured R ≈ 90 Ω, against ≈200 Ω extrapolated for the normal state. The fluctuation conductance is then comparable to the normal conductance, which is at the edge of the Gaussian (perturbative) regime that Eqs. 3–5 assume (P-54). The amplitudes are free, and their values are not reported (B-03).

**Literature.** Fluctuation conductivity above Tc in Bi-2212 is established by transport [C-004], so an SF contribution at 78–88 K is expected.

**Alternatives.** A distribution of local Tc values (inhomogeneity, P-33) also rounds R(T) above Tc. A flexible sum of 1/ln and ln terms with free amplitudes can follow a smooth curve. Nothing in the paper separates the two.

**Standard practice.** Fixed theoretical prefactors (in sheet-conductance units, with the number of conducting layers) or reported amplitudes compared with theory. An analysis of excess conductivity against ε on log scales is normal.

**Strongest reading.** R(T) of B18 between 78 and 88 K is consistent with an SF contribution on top of a linear normal state.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 1(d)
- **Would settle it:** the excess conductance Δσ(ε) on log–log axes with the theoretical AL slope and amplitude, per CuO2 bilayer, overlaid.

### B-03: amplitudes consistent with previous analyses

**Check.** The amplitudes A_AL, A_MT and A_DOS are not reported anywhere in the paper or the SI, so the comparison cannot be checked (P-2). Asserted without evidence.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** the fitted amplitudes with uncertainties, next to the theoretical values.

### B-04: Halperin–Nelson fit and vortex unbinding

**Claim (verbatim).** "Applying this model over ≈ 68–78 K yields 𝑇BKT = 66.85 K. An excellent fit to the model implies that the transition is because of vortex-antivortex pairing and unbinding [40]" (pp. 3–4)

**Internal evidence.** The HN window (68–78 K) reaches above the fitted mean-field Tc = 76.19 K. Eq. 7 describes only TBKT < T < Tc, and the paper itself assigns the region above 76 K to amplitude fluctuations. TBKT for B18 is 66.85 K here, "66.15 K" in SI §2 and 67 K in Table S3 (Q-1). In Fig. 1(d) the TBKT arrow sits near 72 K (read from the axis), and R appears to reach zero near 70 K, above either value. No uncertainty is given (P-3, P-32).

**Literature.** Venditti et al. [C-007, abstract] show that mesoscopic inhomogeneity can reproduce BKT-like signatures. A good HN fit is therefore not by itself diagnostic.

**Alternatives.** An inhomogeneity-broadened transition (P-33) and current or thermal smearing. Neither is tested.

**Standard practice.** The HN fit restricted to TBKT < T < Tc, with TBKT checked against an independent quantity such as superfluid stiffness or kinetic inductance (P-30, P-57).

**Strongest reading.** The resistive tail of B18 follows the HN form with a TBKT of about 66–67 K. This is consistent with, not proof of, vortex unbinding.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3–4, Fig. 1(d), SI §2, Table S3; C-007
- **Would settle it:** the HN fit repeated over windows below Tc, with the resulting spread in TBKT.

### B-05: I–V exponent confirms a BKT transition (headline)

**Claim (verbatim).** "The intersection of the experimentally determined 𝛼(𝑇) curve with the universal line 𝛼 = 3 yields a BKT transition temperature of 𝑇BKT𝛼 ≈ 66.06 K. This value is in close agreement with 𝑇BKT = 66.85 K obtained independently ... further confirming the occurrence of a BKT transition" (p. 4; abstract: "signatures consistent with ... (BKT) correlations")

**Internal evidence.** Fig. 1(f) (B18 only) shows α falling smoothly from ≈3.3 at 64.5 K to ≈1 at 80 K, with no jump. α stays above 1 up to ≈76 K, about 10 K above TBKT. In Fig. 1(e, left) the 65–68.5 K traces are curved on log–log axes, and the black power-law lines fit only their high-current ends (≈0.8–2.3 mA, with V up to 0.1 V, i.e. ≈0.2 mW). The current window, the current density and any heating check are not stated (P-28). The two TBKT estimates come from one sample's data. Each depends on a chosen window and carries no uncertainty, so "independently" and "close agreement" cannot be weighed. The second film with a TBKT (B08D, 39.9 K) has TBKT/Tc ≈ 0.60, against ≈0.88 for B18, and has no I–V data. That difference is not discussed.

**Literature.** Weitzel et al. [C-002, full text] stress that "power-law exponents obtained in this regime are unrelated to BKT-physics" for high-power V(I) above TBKT, and that heating mimics power laws. Venditti et al. [C-007] show that inhomogeneity reproduces nonlinear I–V. The paper cites both, but tests neither concern.

**Alternatives.** (i) Heating at mA currents. (ii) Inhomogeneous superconductivity giving a gradual α(T). (iii) Current-driven pair dissociation above TBKT. Nothing in the paper rules these out.

**Standard practice.** Exponents taken from the low-power regime; a sharp α jump or a superfluid-stiffness check (kinetic inductance or two-coil); several samples (P-30, P-31, P-56).

**Strongest reading.** In B18, R(T) and I–V are consistent with BKT-like phenomenology, with concordant TBKT ≈ 66–67 K. That matches the abstract's "consistent with" but not "confirming".

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e, f), p. 4, SI §3; C-002; C-007
- **Would settle it:** low-current I–V with stated current density and a heating test, plus an independent superfluid-stiffness measurement on the same film.

### B-06: explanation of the 0.8 K difference

**Claim (verbatim).** "This minor temperature discrepancy (≈ 0.8 K) between the two experimental approaches originates from fundamental differences in the vortex excitation mechanisms inherent to each measurement protocol" (p. 4)

**Internal evidence.** No uncertainty is given for either TBKT, and the SI's own HN value for the same sample (66.15 K) differs from 66.85 K by 0.7 K. The 0.8 K may simply be within fit uncertainty. The proposed mechanism (edge penetration vs homogeneous nucleation) is not tested by any measurement.

**Alternatives.** Fit-window sensitivity; heating during the I–V ramps.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; SI §2
- **Would settle it:** uncertainties on both TBKT values; if they overlap, no explanation is needed.

### B-07: α ≈ 1 attributed to Joule heating

**Claim (verbatim).** "In the high-current regime, Ohmic dissipation, dominated by Joule heating, results in a linear 𝐼–𝑉 response with finite resistance [right panel of Fig. 1(e)], corresponding to 𝛼 ≈ 1 for 𝑇 > 77 K [24]." (p. 4)

**Internal evidence.** α ≈ 1 above ≈77 K (Fig. 1f) is shown. That is where the film is resistive (R ≈ 60–100 Ω), so a linear response is expected from free vortices and normal carriers, whatever the heating.

**Literature.** The cited source [C-002] says the reverse: "In the thermodynamic limit, a linear voltage response regime exists above TBKT only", and heating "leads to non-linear V(I)" that can mimic a power law. It does not attribute Ohmic response to Joule heating.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: Fig. 1(f)
- **Would settle it:** I–V at several sweep rates or bath couplings, showing whether α depends on dissipated power.

### B-08: TBKT = 39.9 K for B08D

**Claim (verbatim).** "The BKT analysis of the 𝑅(𝑇) data yields a transition temperature of 𝑇BKT ≈ 39.9 K (see SI)." (p. 6)

**Internal evidence.** Fig. S3(c) fits the HN form over 55–65 K and extrapolates TBKT to 39.9 K, 15–25 K below the fit window. In Fig. S3(b, c) and Fig. 2(h), R is already ≈0 below ≈55 K. So the data between 40 and 55 K cannot constrain TBKT, and the "BKT regime" shaded from 40 to 66.5 K in Fig. 2(h) is mostly a zero-resistance region. Table S3 gives TBKT = 33 K for the same sample (Q-1, Q-22). No uncertainty, no I–V.

**Alternatives.** A broad, inhomogeneous tail fitted with a three-parameter form, giving a weakly constrained TBKT.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(b, c); Fig. 2(h); Table S3
- **Would settle it:** I–V exponents for B08D, and the HN fit with confidence intervals on TBKT.

### B-09: quasi-2D transport demonstrated via BKT (headline)

**Claim (verbatim).** "Furthermore, the results demonstrate a quasi two-dimensional transport as observed via the BKT transition in our thin films." (Conclusion, p. 7)

**Internal evidence.** The BKT evidence is B-04 and B-05 (one sample, Partially Supported) and B-08 (Unsupported). The other argument offered (p. 5) is ℓφ ≫ thickness at 68 K. That is the criterion for 2D quantum interference, not for 2D superconducting fluctuations, and in the WAL window ℓφ (22–35 nm) is about equal to the 35-nm thickness (C-03). B06C (100 nm) is said to confirm "the two-dimensional nature" from an HN fit alone (Fig. S4a).

**Literature.** Bi-2212 is a strongly anisotropic layered superconductor, and BKT-type behaviour in it is reported in the literature the paper cites ([19] [C-010], [20] [C-011]; records only, not opened). Quasi-2D behaviour is therefore plausible a priori, but this paper does not demonstrate it independently.

**Alternatives.** 3D anisotropic (Lawrence–Doniach) fluctuations with a 2D-like R(T). An inhomogeneous transition imitating HN behaviour.

**Standard practice.** Fluctuation conductivity analysed against the Lawrence–Doniach crossover, angle-dependent Hc2, or superfluid-stiffness jump measurements (P-30).

**Strongest reading.** One film shows BKT-consistent R(T) and I–V, in line with Bi-2212's known quasi-2D character.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 1(d–f), Fig. S4(a)
- **Would settle it:** the excess conductivity ε-dependence compared with 2D AL and Lawrence–Doniach forms, plus a stiffness measurement.

## Group B summary

- Verdicts: 0 Supported, 5 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05 (C-13, F-01, F-04)
- Registry changes made in this phase: none
