### B-01: robust Coulomb blockade

**Check.** Fig. 3b,d and 4a,b show regular peaks and closed diamonds; the deposited map has 32 peak spacings over -5 to 5 V with median 0.305 V (P-9). Some charge jumps are visible.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,d; Fig. 4a,b; C-001
- **Summary:** Regular Coulomb diamonds over a wide gate range.

### B-02: charging energy constant

**Check.** At fixed threshold, the zero-field diamond half-heights in the deposited map lie within 80-85 µV across 33 diamonds at 0.01 e²/h, so the diamond size does not drift with gate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; C-001
- **Summary:** Diamond size is uniform across the gate range.

### B-03: charging energy 95 µeV

**Claim (verbatim).** See registry (Sec. III).

**Internal evidence.** No definition (e²/2C_Σ or e²/C_Σ), no uncertainty and no procedure are given. The zero-field diamonds (Fig. 4a) reach about ±0.10 mV; at 0.6 T (Fig. 4b), where superconductivity is suppressed, about ±0.07 mV, although the electrostatic charging energy cannot depend on field. Recomputed from the deposited maps by fitting blockade width against bias: apex 78-107 µV at 0 T and 44-63 µV at 0.6 T, depending on the conductance threshold (the threshold makes absolute values soft; the difference persists).

**Literature.** Diamond height measures the addition energy [C-006]. For a superconducting island with normal leads, transport depends on the superconducting gap as well as on charging: its periodicity changes with bias relative to twice the gap [C-005]. That the suppression adds to the apparent diamond size here is read from the paper's own field dependence (Fig. 4a-c).

**Alternatives.** 95 µeV matches the zero-field half-height, which includes the superconducting suppression. In the normal state the diamond apex is eV = e²/C_Σ; with an apex of 44-70 µV (fit and Fig. 4b) that is e²/C_Σ of about 45-70 µeV, or e²/2C_Σ of about 22-35 µeV. Lifetime broadening, larger in the normal state, may also shrink the apparent diamond, so these are estimates.

**Standard practice.** Extract E_C from normal-state diamonds and state the convention (P-11, P-12).

**Strongest reading.** The charging-energy scale of the device is some tens of µeV; 95 µeV is the apparent zero-field diamond half-height, an upper estimate.

**Defence pass (Phase 7).** The paper's 'from the diamond size' fits the common convention E_C = e²/C_Σ applied to the zero-field map, so the order of magnitude stands (Partially Supported, not Unsupported). Neither the abstract nor Sec. IV uses the value; the p. 4 inference that the value is far below the simulated 360 µeV only grows stronger with a smaller value. The finding is a correction that leaves the conclusions standing: Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; C-001; C-005; C-006
- **Would settle it:** Fit of the normal-state diamond edges with the stated definition of E_C and an uncertainty.
- **Summary:** Order of magnitude holds; 95 µeV matches zero-field diamonds that include the gap, normal-state diamonds are smaller, and no definition is given.

### B-04: lever arm 4×10^-4

**Check.** SI Eq. 1 is given but no slopes or uncertainty. Apex over gate period from the deposited maps gives 2.5-3.5x10^-4 at 0 T and 1.3-1.9x10^-4 at 0.6 T (threshold-dependent). With a period of 0.30 V, α = 4x10^-4 means e/C_Σ = 120 µV, that is e²/C_Σ = 120 µeV, about 25 % above E_C = 95 µeV read as e²/C_Σ and well below the 190 µeV it would imply if E_C meant e²/2C_Σ. The order of magnitude holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; SI Eq. 1; C-001
- **Would settle it:** Report the two fitted slopes and their uncertainties.
- **Summary:** Order of magnitude holds; value is likely high and has no uncertainty.

### B-05: screening by the mask

**Claim (verbatim).** See registry (Sec. III).

**Internal evidence.** The COMSOL model omits the mask (SI p. 8), so it cannot test the proposed cause. The gap between 360 µeV and the data is a factor of four (more if the normal-state value of B-03 is right).

**Literature.** None cited.

**Alternatives.** Overlap capacitance of the Pt leads on the TI ends across about 1 nm of Al2O3: C = ε0·9.7·A/d = 8.85e-12 F/m × 9.7 / 1e-9 m = 0.086 F/m², so an assumed overlap of 200 nm × 50 nm gives about 0.86 fF. The total needed for e²/2C = 95 µeV is 0.84 fF, against 0.22 fF for 360 µeV. The overlap area is an assumption; the paper does not say whether the model included it.

**Standard practice.** Simulate the suspected screening structure (P-5).

**Strongest reading.** Added capacitance not in the model lowers the charging energy; the metal on the mask is one candidate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p. 8
- **Would settle it:** Simulation including the metal-covered mask and the lead overlap, compared term by term.
- **Summary:** The proposed cause is not modelled and junction capacitance is an untested alternative.

### B-06: island extends over the full trench

**Claim (verbatim).** See registry (Sec. III).

**Internal evidence.** The inference is: a smaller island would give a larger E_C, so a low E_C means a large island. It holds only if the extra capacitance is known. The same sentence block attributes a factor of four to capacitance missing from the model (B-05), which leaves island size undetermined by E_C.

**Literature.** None cited.

**Alternatives.** A smaller dot with large lead capacitance gives the same E_C.

**Standard practice.** The gate capacitance e/ΔV_G = 1.6e-19 C / 0.30 V = 0.53 aF can be compared with a calculated gate capacitance for different island lengths (P-5).

**Strongest reading.** The data do not require a sub-island dot.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 4
- **Would settle it:** Gate capacitance against simulation for full and partial islands.
- **Summary:** E_C alone cannot fix island extent when capacitance is unaccounted for.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
