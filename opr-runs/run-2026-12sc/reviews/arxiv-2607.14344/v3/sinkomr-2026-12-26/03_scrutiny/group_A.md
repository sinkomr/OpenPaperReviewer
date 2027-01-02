# Phase 3: Group A: Design and resilience of the circuit

### A-01: free of detrimental unwanted transitions

**Claim (verbatim).** "In this work, we engineer a transmonresonator system free of any detrimental unwanted transitions." (Abstract)

**Internal evidence.** Fig. 3 shows the line tracked over the whole range and Fig. 4 shows the sign reversal. The paper's own data also show transitions: transfers near n = 1.5e3, 5.5e3 and 9e3 (Fig. 4b), and Fig. 19 (CD1). Read from Fig. 19 at about ±0.03: P(0|0) is about 0.99 below n = 9e3, about 0.75 at 12e3 and as low as 0.6 beyond; P(1|1) (about 0.94 at low power) is about 0.8 at 5.5e3, 0.7 at 9.5e3, 0.4 to 0.6 near 12e3 and about 0.35 at its lowest just past 12.3e3. CD2 also loses 20 to 30% by 12e3.

**Literature.** The authors attribute most labelled dips to extrinsic modes, following the classification of Dai et al. [C-003].

**Alternatives.** That every loss is extrinsic or a Landau-Zener effect of the collapse itself would explain their origin, not make them absent or harmless to an operation at high power.

**Standard practice.** A statement of resilience would give the population retained against power with a stated threshold for 'detrimental' (P-8, P-14, P-30).

**Authors' best reply.** App. G closes by saying that the observed transitions cost a small amount of QND fidelity and that the population loss after their diabatic traversal "is so weak that they do not spoil the observation", and it attributes most labelled dips to extrinsic modes. That reading supports 'not detrimental to this observation', the narrower form. It does not support 'free of any': the dips at 5.5e3 and 9.5e3, below the collapse, take 15 to 25 points off P(1|1), which is not small, and the abstract states the wider form without the condition. How much loss counts as detrimental is a judgement, hence Medium confidence.

**Strongest reading.** No intrinsic multi-excitation resonance or other transition prevented observing the collapse and sign reversal. The system is not shown free of losses that would matter for control or readout.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Fig. 19; App. G; C-003
- **Would settle it:** A table of retained population against n for both preparations, with the criterion for 'detrimental', or the narrower wording.
- **Summary:** Fig. 19 shows losses of tens of percent; only 'does not prevent the observation' is shown.

### A-02: multi-excitation resonances scarce or suppressed

**Claim (verbatim).** "Those infamous multiexcitation resonances are scarce in the computed spectrum, and the remaining ones are either canceled by the coupling symmetry, or heavily suppressed in our parameter regime" (Implementation, p. 3)

**Internal evidence.** Floquet spectrum (Fig. 2b, Fig. 11) with selection rules in App. B and the Landau-Zener estimate of Fig. 12. Computed for d = 0; the paper bounds d < 0.03 and states that asymmetry-induced gaps stay below 1 MHz.

**Literature.** High-frequency readout suppression [C-004] and the sparser spectrum of cosine-cosine coupling [C-002] agree in direction. Ref. 29 also says such coupling alone does not necessarily suppress drive-induced transitions in realistic devices.

**Alternatives.** Spurious modes can create transitions absent from a single-mode Floquet calculation; the paper says so.

**Standard practice.** Floquet analysis at the operating parameters is the normal check (P-31).

**Strongest reading.** Within the single-mode model, intrinsic resonances are few and weak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 11, Fig. 12; C-002; C-004
- **Summary:** Computed spectrum supports the statement within the single-mode model.

### A-03: drive amplitude from p and φzpf

**Claim (verbatim).** "Populating n photons in the resonator effectively flux-drives the transmon with θac = pφzpf" (Implementation, p. 3)

**Internal evidence.** Text gives pI = pL = 0.49 and φzpf = 0.09, so pφzpf = 0.0216, which gives θac = 2.405 at n = 12.3e3. Recomputed from Eq. (C9) with Table II (pI = 0.49, Izpf = 70 nA) and LS = 270 pH (App. C 3): (2π/Φ0) × 0.49 × 270 pH × 70 nA = 0.0279, 1.29 times larger, which would put the collapse near n = (2.405/0.0279)² = 7.4e3. The released Fig. 3 notebook derives pφzpf = 0.02165 from χz [C-011].

**Literature.** No outside source bears on the device values.

**Alternatives.** LS, Izpf and pI in App. C are electromagnetic-simulation design values, so a 30% difference from the device could be ordinary design-to-device error; the paper does not say. The reviewer's reading of the symbols may also differ from the authors'. Hence Medium confidence.

**Standard practice.** Design and measured coupling values would be compared openly (P-18, P-27).

**Strongest reading.** The product used is consistent with χz and Eq. (C19). Its stated design origin is not consistent with the circuit values in App. C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II, Eq. (C9), Eq. (C19); C-011
- **Would settle it:** A statement of which inputs give pφzpf, and reconciliation with Table II.
- **Summary:** The value used follows from χz; Appendix C simulated circuit values give a coupling 1.3 times larger.

### A-04: χz = −122 kHz

**Claim (verbatim).** "it translates into a non-perturbative cross-Kerr interaction with amplitude χz /2π = −122 kHz in the small n limit." (Implementation, p. 3; Table I)

**Internal evidence.** Stated in the text and listed in Table I as a measured parameter. No measurement, data, method or uncertainty for χz is given. It equals Eq. (C19) evaluated with pφzpf = 0.0216 (121.6 kHz), and the released notebook uses it to derive pφzpf [C-011], hence the photon-number axis.

**Literature.** None needed.

**Alternatives.** χz may have been measured by the standard qubit-state-dependent resonator shift and simply not reported; or it may be a design value. The paper does not say.

**Standard practice.** A quoted device parameter that sets a calibration carries its measurement and uncertainty (P-3, P-26).

**Strongest reading.** A value of this size is used; its provenance is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; C-011
- **Would settle it:** The low-power measurement of χz with its uncertainty.
- **Summary:** A parameter that fixes the photon scale is given without measurement or uncertainty.

### A-05: unique feature near 12.3e3 photons

**Check.** The computed spectrum (Fig. 2b) shows charge sensitivity returning and levels closing where θac = 2.405. Recomputed: (2.405/0.0216)^2 = 1.24e4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Computed feature follows from the stated parameters.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (C-04, B-03)
- Registry changes made in this phase: none
