# Group A: Device, circuit and coupler spectrum

The circuit calculations below use the paper's own coupler Hamiltonian, Eq. (D1); the recipe and code are in `05_methods.md`, Topic 2.

### A-01: Device realised

**Claim (verbatim).** "We experimentally realize a transmon-C-shunt-transmon (TCT) device in which a flux-tunable, three-junction capacitively shunted flux-qubit coupler connects two transmon data qubits." (Abstract)

**Internal evidence.** The micrograph (Fig. 1b), the spectroscopy showing a flux-tunable branch with a minimum near half flux and avoided crossings with two fixed transitions (Fig. 2b,c), and the gate data all support it. In this review's diagonalisation of Eq. (D1), with the charging energy set so the minimum is 4.00 GHz, the branch is 6.5 GHz at Φ/Φ0 = 0.44 and 4.15 GHz at 0.49, matching Fig. 2(b) within reading error.

**Literature.** C-shunt flux qubits of this circuit type are established [C-003].

**Alternatives.** Another flux-tunable element with a minimum at half flux would look similar; the fitted junction ratio and fabrication description make the three-junction loop the natural reading.

**Standard practice.** Spectroscopy with a model overlay is what is normally shown (P-10).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Spectroscopy and micrograph support a C-shunt-coupled two-transmon device.

### A-02: Positively anharmonic coupler spectrum

**Claim (verbatim).** "The C-shunt coupler provides a flux-tunable, positively anharmonic spectrum for tailoring the interactions between the data qubits." (Abstract)

**Internal evidence.** No anharmonicity is measured. The one value, 703 MHz (Table I), comes from the circuit model and is the half-flux value (A-05). Evaluating the same model (Eq. D1, Table II) at the coupler frequencies the paper uses gives a negative anharmonicity: about -0.23 GHz at a coupler frequency of 5.55 GHz, -0.36 GHz at 6.10 GHz and -0.42 GHz at 6.63 GHz. It changes sign near 5.0 GHz (Φ/Φ0 ≈ 0.470) and is positive only closer to half flux. At a coupler frequency of 5.55 GHz it is negative (-0.07 to -0.53 GHz) for every αJ = 0.40-0.49 and EJ/h = 10-250 GHz tried with the 4.00 GHz minimum, so the sign does not depend on the fitted values.

**Literature.** The C-shunt flux qubit's large positive anharmonicity is reported at the flux degeneracy point [C-003]. The theory proposal cited by the paper states that "positive anharmonicities always occur along with low frequencies in the coupler" and therefore idles the coupler below the qubit frequencies [C-005]. Here the coupler idles and gates above the qubits.

**Alternatives.** Table I lists the coupler at 4.03 GHz, near half flux, where α_c is positive; that is not the idle bias of Sec. IV B or of Fig. 4(c). The fit could use a different circuit; the paper gives only this one. The flux axis of the model agrees with Fig. 2(b), so a calibration offset does not remove the sign change.

**Standard practice.** The anharmonicity should be given at the bias where it is used (P-18).

**Strongest reading.** The coupler is flux tunable, and its modelled anharmonicity is positive near half flux (below about 5 GHz). It is negative at the idle and gate biases.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (D1), Table II, Fig. 2(b); C-003; C-005
- **Would settle it:** Two-tone spectroscopy of the coupler 1-2 transition at Φ/Φ0 = 0.44-0.50.
- **Summary:** Modelled anharmonicity is positive only near half flux; negative at idle and gate frequencies.

### A-03: Large positive anharmonicity near idle

**Claim (verbatim).** "In the present device, this combination produces a flux-tunable mode with a large positive anharmonicity near idle." (Sec. II)

**Internal evidence.** The idle bias is Φ/Φ0 ≃ 0.46 (Sec. IV B), where the coupler is above both qubits. Diagonalising Eq. (D1) with Table II values gives an anharmonicity of about -0.23 GHz at 0.460; variants, including fits that put the resonance at 0.47 or reproduce 703 MHz at half flux, give -0.1 to -0.4 GHz (-0.3 to about 0 at 0.464). The paper's 703 MHz is reproduced only at half flux (with αJ = 0.450).

**Literature.** As for A-02 [C-003, C-005].

**Alternatives.** The idle could sit nearer half flux than stated (Table I gives the coupler frequency as 4.03 GHz); the sign would turn positive only above Φ/Φ0 ≈ 0.470, where the model coupler is below both qubits, contrary to Fig. 4(c)'s idle coupler at 6.630 GHz.

**Standard practice.** P-18.

**Strongest reading.** A large positive anharmonicity exists in the model near half flux, not near idle.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (D1), (D2), Table II, Sec. IV B; C-005
- **Would settle it:** A measured coupler 1-2 transition frequency at the idle bias.
- **Summary:** The paper's own circuit model gives negative coupler anharmonicity at the idle bias.

### A-04: Fitted couplings

**Claim (verbatim).** "The fit gives a minimum coupler frequency near 4.00 GHz, qubit-coupler coupling strengths of g1c /2π ≃ 101 MHz and g2c /2π ≃ 105 MHz, and a direct qubit-qubit coupling strength of g12 /2π ≃ 7.5 MHz." (Sec. III A)

**Internal evidence.** The three fitted branches follow the data in Fig. 2(c). No uncertainties are given, and the couplings are treated as flux independent (App. D says this is local).

**Literature.** Standard three-mode fit.

**Alternatives.** g12 is weakly constrained by avoided crossings set mainly by g1c and g2c; the paper shows no covariance.

**Standard practice.** Uncertainties would be expected (P-3); no conclusion turns on their size.

**Strongest reading.** As written, as approximate values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Model curves follow the measured avoided crossings; no uncertainties given.

### A-05: Coupler anharmonicity 703 MHz

**Claim (verbatim).** "whereas the coupler value αc /2π ≃ 703 MHz is derived from the circuit model fitted to the measured spectra" (Sec. III A)

**Internal evidence.** It is labelled as model-derived. The flux at which it is evaluated is not stated, and the circuit's total coupler capacitance (including junction capacitance) is not given. This review obtains 0.65 GHz at half flux with αJ = 0.443 and 0.703 GHz with αJ = 0.450, so the number is a half-flux value, and it matches αJ = 0.450 rather than the measured 0.443 of Table II. It has no uncertainty.

**Literature.** Consistent in size with C-shunt devices at degeneracy [C-003].

**Alternatives.** Not applicable to a model value.

**Standard practice.** State the bias and the sensitivity to fitted parameters (P-4, P-18).

**Strongest reading.** About 0.6-0.7 GHz at half flux, in the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Appendix D
- **Would settle it:** Stating the flux of the value and plotting α_c against flux.
- **Summary:** A half-flux model value, quoted without its bias or an uncertainty.

### A-06: Qubit capacitance in Table II

**Claim (verbatim).** "The qubit capacitance C1 is obtained by fitting the qubit spectroscopy data" (Appendix B; 8.335 fF)

**Internal evidence.** A transmon's anharmonicity is about -e²/(2C_Σ)/h. With |α1/2π| = 256 MHz (Table I), C_Σ ≈ e²/(2h × 256 MHz) = 76 fF. C1 = 8.335 fF with C1c of a few fF (needed for g1c ≈ 101 MHz) does not reach this, unless C1 denotes something other than the qubit shunt capacitance, which the paper does not say (App. C: C_Σi = Ci + Cic + C12, node capacitances include junction contributions).

**Alternatives.** A typo or a different definition of C1.

**Standard practice.** P-11, P-13.

**Strongest reading.** C1 is some capacitance in the design; the value cannot be the total qubit capacitance.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I anharmonicity, Table II, Appendix C
- **Would settle it:** The full capacitance matrix used in the fit.
- **Summary:** 8.3 fF is incompatible with the measured 256 MHz transmon anharmonicity.

### A-07: Sign of the quartic coefficient

**Check.** Expanding Eq. (C8) at f = π gives U = U0 + EJ(1-2α)φ² + EJ(8α-1)φ⁴/12, and first-order perturbation theory gives Eq. (C10); both recomputed here and consistent with [C-003]. The statement is about f = π (half flux) only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Expansion at half flux is correct.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05
- Registry changes made in this phase: none
