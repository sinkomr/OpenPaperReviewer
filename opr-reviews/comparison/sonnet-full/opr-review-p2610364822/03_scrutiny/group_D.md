# Phase 3: Scrutiny, Group D: Quantitative analysis

Claims with two-digit ids (C-05) are claims; three-digit ids (C-003) are citations in `citations.json`. Checklist items P-n are in `01_checklist_and_references.md`.

### D-01: BCS coherence length xi of about 1220 A

**Check.** With the inputs given (v_F = 10^8 cm/s, Tc = 8.2 K) I get ξ0 = 1.7 × 10^-5 cm = 1700 Å, not 1220 Å (the paper's "ξ·Tc ≈ 1 µm K" gives 1220 Å; the same inputs give 1.4 µm K). Direct measurement of clean Nb gives ξ0 = 39.9(25) nm = 399 Å (C-010, abstract); so 1220 Å is about three times larger than the measured clean-Nb value and a free-electron v_F is the reason. No uncertainty is given, and no measured ξ of these samples.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 6-8 recomputed; C-010
- **Would settle it:** A coherence length from Hc2(T) near Tc for these samples, with uncertainty.

### D-02: GL coherence lengths xi(2 K) = 187.5 A and xi_J = 1248 A

**Claim (verbatim).** "Thus, in the region H C 2 ( T =2 K ) we haveξ J ( T =2 K ) =1248 Å" (Sec. II.II, Eqs. 11-14)

**Internal evidence.** Φ0/(2π Hc2) gives ξ = 148 Å for 15 kOe and 1285 Å for 199.25 Oe; the paper's 187.5 and 1248 Å are of the same size but the extra temperature factor is not given in a way that reproduces them. The relation is for a homogeneous superconductor's upper critical field; Hc2J is the field where intergranular coupling ceases, and applying it to find a coherence length of the coupling is an assumption. Also ξ(2 K) = 187.5 Å is 6.5 times smaller than ξ(0) = 1220 Å (D-01) for the same sample, while the GL coherence length should grow with temperature.

**Literature.** [36], [37] are textbook sources for the GL relation, not opened.

**Alternatives.** Different definitions of the critical fields (irreversibility versus true Hc2).

**Standard practice.** Use of the correct field criterion and a consistency check between ξ(0) estimates (P-17). (checklist: P-4, P-17, P-16)

**Strongest reading.** Order-of-magnitude values from the GL relation; the interpretation of ξ_J as a coupling coherence length is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 8 vs Eq. 13-14 recomputed
- **Would settle it:** A single, stated criterion for Hc2 and a consistent ξ(0).

### D-03: Penetration depth lambda0 = 535 A

**Check.** The free-electron estimate from Eq. 15 recomputes to 531 Å for n = 10^22 cm^-3, not 600 Å; the mean with a Table 2 value is then an average of an estimate and a literature value, not a measurement of λ for these samples. Eq. 17 prints "53,594 nm" for 53.594 nm. The measured clean-Nb London depth is 29.1(10) nm (C-010, abstract), against 53.5 nm used.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 15 recomputed; Table 2; C-010
- **Would settle it:** A measurement of λ on the samples (low-field susceptibility or muon spin rotation).

### D-04: Small differences from pure Nb in lambda, xi and kappa

**Claim (verbatim).** "there are very small differences in the values ofλ ( T ) ξ ( T )and κ ( T )" (Sec. II.II, after Eq. 18)

**Internal evidence.** κ = 535.94/187.5 = 2.858 is reproduced. No values for pure Nb are given in the comparison (Table 2 lists only λ0). The paper's own ξ(2 K) is 187.5 Å, and its ξ(0) is 1220 Å (D-01); λ is an input average (D-03), so κ is not derived from measured data.

**Literature.** For clean Nb, an abstract-level source reports λ_L = 29.1 nm, ξ0 = 39.9 nm and κ = 0.70 (C-010), and another reports that clean Nb is intrinsically type I with disorder driving it to type II (C-009). Disordered Nb can have κ well above the clean value, so κ = 2.86 is not implausible, but it differs by a factor of four from the clean value, not "very small".

**Alternatives.** Disorder or strain raising κ; or the estimates are not accurate.

**Standard practice.** Quote the pure-Nb values used for comparison, with sources (P-15). (checklist: P-15, P-17)

**Strongest reading.** κ ≈ 2.9 is calculated from an assumed λ and a ξ that is inconsistent with the paper's own ξ(0); the comparison with pure Nb is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02, D-03
- **Basis:** paper: Eq. 18; D-01 vs D-02; C-009; C-010
- **Would settle it:** Values for pure Nb quoted with a source, and a κ measured on the samples.

### D-05: Josephson coupling energy from k_B T_cJ

**Claim (verbatim).** "For to estimate the coupling energy, we need just do k B T =E J" (Sec. III, Eqs. 31-37)

**Internal evidence.** Setting E_J = k_B T_cJ defines E_J by the temperature at which coherence is lost, so it is a restatement of T_cJ, not an independent estimate. The paper's own Eq. 30 gives E_J = Φ0 I_J/(2π); with I = 156 mA that is 5 × 10^-17 J for the whole sample, about 5 × 10^5 times larger, and the per-junction critical current is not known. The numbers in Eqs. 32-35 recompute correctly; the value of k_B written with MeV should read meV.

**Literature.** Standard Josephson-array literature defines the transition where k_B T is of order E_J, with a numerical factor; nothing is opened for this claim.

**Alternatives.** Not applicable.

**Standard practice.** A junction-level estimate of I_J (or R_N and the gap) and the corresponding E_J (P-4). (checklist: P-4, P-17)

**Strongest reading.** k_B T_cJ ≈ 10^-22 J is the thermal energy at T_cJ; this is not an independent measure of E_J.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Eq. 30 vs Eq. 31 recomputed
- **Would settle it:** A per-junction I_J and the resulting E_J.

### D-06: R/lambda about 1.5 is typical for granular superconductors

**Claim (verbatim).** "value considered to be typical forgranular superconductors (mainly based on Nb grain)" (Sec. III, Eqs. 46-52)

**Internal evidence.** With R = 0.1 cm and the ratio R/λ_c set at 1.5, λ_j = 0.06 cm is derived from the assumption, then the ratio is called typical, which is circular. Eq. 48 as printed defines the constant ζ by ζ ≈ γ_s H ≈ 2.7 (R/λ_j)(H/H_1) ≈ 0.065, whose right side depends on H, so it is not a constant as written. Reading ζ as the constant in sin(ζH) of Eq. 54 (ζH = γ_s), ζ = 2.7 (R/λ)/H_1, and ζ = 0.065 needs H_1 ≈ 62 Oe for R/λ = 1.5, while H_1 is given as 15 Oe in one place (ζ = 0.27) and as Hc1J = 99.93 Oe in another (ζ = 0.041). On that reading, with H in Oe, sin(ζH) has a period 2π/ζ = 97 Oe, not 24 Oe. The text writes R = w/2 = L/2 and L = 2R = 2w in the same passage. A λ_j of 0.6 mm is a macroscopic Josephson depth set by the sample size, not by grains.

**Literature.** [23] (C-003) gives the model; the paper's use of it is within the general idea (central peak, coherence penetration depth) but the parameters are not tied to measurement.

**Alternatives.** Not applicable.

**Standard practice.** Fit parameters stated with uncertainties and their sources (P-43). (checklist: P-41, P-43, P-17)

**Strongest reading.** Eq. 48-52 as written are not self-consistent and the "typical" ratio is assumed.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: Eqs. 48-52 recomputed; paper: Sec. III, H_1 = 15 Oe vs 99.93 Oe
- **Would settle it:** The fit with the value of H_1, R and λ_c stated, with parameter uncertainties.

### D-07: Junction diameter 1.05 um agrees with the SEM spacing

**Claim (verbatim).** "it's at excellent agreement with the results measured for this distance in the scanning electron microscopy experiments" (Sec. III, Eqs. 57-62)

**Internal evidence.** The arithmetic of Eq. 59 is correct (8.6 × 10^-9 cm²). Eq. 61 divides by π and omits the square root (it prints 0.52368 × 10^-5 m; the correct value is 0.52 µm = 0.52 × 10^-6 m), and the end value of 1.0475 µm is right. The flux-quantum area is the area of a loop between grains, but the paper equates it with the diameter of a contact circle between grains and then compares with the grain spacing d_m = 1.2 µm; these are different quantities. The 13 % difference is not placed against any uncertainty of either number, and the SEM numbers are inconsistent (A-07). A period of 24 Oe also corresponds to loops of 0.86 µm² and any area within a factor of about 2 would count as in agreement with the grain spacing.

**Literature.** [23] and related work (C-003, C-005) treat a random 3D network in which the interference pattern is averaged; no grain-scale area period appears in the abstracts read.

**Alternatives.** A period of that size could correspond to many loop areas in a network; agreement of one derived length with one structural length is weak evidence.

**Standard practice.** An uncertainty on the period and on the SEM spacing; a model of loop areas in the network (P-47). (checklist: P-47, P-17, P-4)

**Strongest reading.** Given a 24 Oe period, a loop area of 0.86 µm² follows; that this matches grain geometry is a coincidence of order of magnitude, not a test.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06, A-07
- **Basis:** paper: Eqs. 57-62 recomputed; paper: Sec. II.I d_m, D_m
- **Would settle it:** A loop-area distribution from the SEM images and its predicted Ic(H) response.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07
- Registry changes made in this phase: none
