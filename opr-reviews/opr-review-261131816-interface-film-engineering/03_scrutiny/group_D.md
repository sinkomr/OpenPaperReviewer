# Group D: Interpretation and mechanism

### D-01: The Ti improvement comes from reduced intermixing and/or spin impedance matching

**Claim (verbatim).** "The improvement can have two origins: the Ti layer prevents CoFe from intermixing with GeTe [31], and it can additionally limit spin impedance mismatch at the interface [32]." (p. 8)

**Internal evidence.** Samples 1 and 2 differ by the Ti layer (Table 2), and the output triples (3.2 → 9.8 mΩ, C-05). No measurement distinguishes the two proposed origins or tests either: no STEM of sample 1 (B-06), no interface resistance with and without Ti (B-07). The sentence is put as possibilities, so as written it is hard to test.

**Literature.** [31] (C-002) found no signal in Sb2Te3 devices without a TiOx barrier and Fe in Sb2Te3 where the barrier broke, supporting the intermixing route in a related material. [32] (C-003) shows that a resistive, spin-asymmetric interface can raise the signal for FM/Pt; it does not involve Ti. [47] (C-009) shows Ti has an orbital Hall effect and gives orbital torque in Ti-based heterostructures, a third route by which a Ti layer next to CoFe could add a signal of its own.

**Alternatives.** (i) Conversion in the Ti layer itself (orbital/spin Hall, C-009); (ii) a change in current distribution and AHE between samples with and without Ti; (iii) Ti vs TiOx ambiguity (B-01) changes interface resistance; (iv) fabrication-run differences between samples (not stated whether one run). None is excluded.

**Standard practice.** P-7, P-9, P-26, P-37: STEM of the no-Ti device; interface resistance; a Ti thickness series; a Ti-only control (CoFe/Ti on TiN without GeTe).

**Strongest reading.** Inserting 2 nm Ti(Ox) is associated with a threefold larger output; the cause is not identified. Testable form: "with Ti, Co/Fe interdiffusion into GeTe is below X and the interface RA rises to Y, and the signal scales with Y".

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; Fig. 3; C-002; C-003; C-009
- **Would settle it:** Ti-thickness series with interface resistance and STEM-EDX of the no-Ti device, plus a CoFe/Ti/TiN control without GeTe.

### D-02: Correlation between larger output and GeTe2

**Check.** With the Ti stack held, GeTe2 devices give 19.8 ± 4.8 mΩ (N = 3) against 9.8 ± 2.5 mΩ (N = 4) for GeTe1 (Welch t ≈ 3.3, p ≈ 0.05), and the ordering holds at 250 nm (Fig. 4d). A correlation is what is claimed, and the data show one, with one GeTe2 sample and few devices.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: The structural difference "can play a major role" on conversion efficiency

**Claim (verbatim).** "We will show hereafter that such structural difference can play a major role on spin-charge conversion efficiency." (p. 3)

**Internal evidence.** What is "shown hereafter" is that the GeTe2 recipe gives about twice the output (D-02). The output 2ΔR is not an efficiency: in this geometry it scales with the resistivities and dimensions of the layers ([38], C-001: "ΔR(I)SHE = G × λeff", with G built from the layer resistivities), and GeTe2 is 3.1× more resistive than GeTe1 (Table 1). The S4 extraction (D-05) attributes the gain to θSHE (15% → 30%), but its inputs are not given; if the Table 1 resistivities apply, the implied spin Hall conductivity θ/ρ falls from about 630 to about 405 (ħ/e) S cm−1 from GeTe1 to GeTe2. Composition also differs (A-05).

**Literature.** C-001 for the dependence of the signal on resistivity.

**Alternatives.** Higher GeTe resistivity, different composition, different residual Sb2Te3 or interface after processing; none is separated from domain orientation.

**Standard practice.** P-9, P-25, P-34: device-level resistivities fed into the model, and a variable that changes texture alone.

**Strongest reading.** The GeTe2 growth recipe roughly doubles the output; whether through domain orientation, resistivity or composition is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; Table 2; S4; C-001
- **Would settle it:** Measured resistivities of the 10 nm device films and an extraction of λeff or θSHE that uses them, for both recipes.

### D-04: Interface quality and film crystallinity are "key levers"

**Claim (verbatim).** "identify interface quality and film crystallinity as key levers for optimizing their performance" (Abstract)

**Internal evidence.** Two interventions raise the output: the Ti layer (×3) and the GeTe2 recipe (×2) (C-05). That these act through "interface quality" and "crystallinity" rests on D-01 (Unsupported) and D-03/A-06 (Partially Supported).

**Literature.** As in D-01, D-03.

**Alternatives.** As in D-01 and D-03.

**Standard practice.** P-9, P-12: conclusions in the abstract matched in scope to results.

**Strongest reading.** Adding a Ti interlayer and changing the GeTe growth recipe are levers that raise the output; that the operative variables are interface quality and crystallinity is not isolated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; Fig. 1d; Table 1; Fig. 3
- **Would settle it:** The controls listed under D-01 and D-03.

### D-05: Spin Hall angles of 15% and 30%

**Claim (verbatim).** "we extract spin Hall angles of 15% and 30% for the GeTe1 and GeTe2 nanodevices respectively." (S4)

**Internal evidence.** Fig. S6b reads the simulated 2ΔR(θSHE) curve at 13 mΩ and 24 mΩ, i.e. at the single best devices (C-03, C-04), not the means (9.8, 19.8 mΩ), which would give lower angles. λ = 9 nm is fixed from [S2]; the FEM inputs (resistivities of GeTe, TiN, CoFe; CoFe polarization; interface resistance; AHE inclusion) are not stated (P-2, P-34, P-40). No uncertainty is given (P-21, P-22), and θSHE and λ are correlated in such models (only their product enters [38]'s λeff).

**Literature.** [S2] could be reached only as an abstract (C-006), which concerns anisotropic Gilbert damping in Fe/GeTe and does not mention a spin diffusion length; the value 9 nm could not be checked.

**Alternatives.** Different λ, resistivities or interface parameters would change the extracted θ in proportion.

**Standard practice.** P-40: fixed parameters justified and varied.

**Strongest reading.** Under unstated FEM assumptions and λ = 9 nm, the best devices correspond to θSHE ≈ 0.15 and 0.30.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S4, Fig. S6b; C-006
- **Would settle it:** The full FEM parameter set and the extraction repeated on the mean values with λ varied over a plausible range.

### D-06: Role of scaling, growth and spin-injection barrier "evidenced"; "large" signals

**Claim (verbatim).** "We have further evidenced the role of device scaling, growth conditions and spin injection barrier in optimizing the output, reporting large room-temperature interconversion signals." (Conclusions)

**Internal evidence.** Scaling (C-07) and growth recipe (D-02) correlate with the output; the Ti layer raises it (C-05), but its action as a "spin injection barrier" is not shown (D-01, B-07). "Large" is relative: the paper's own comparison to Pt does not hold (E-02), and the signals are about 3.6 orders of magnitude below the target (E-04).

**Literature.** C-001.

**Alternatives.** As in D-01.

**Standard practice.** P-12.

**Strongest reading.** Smaller devices, the GeTe2 recipe and a Ti interlayer each give larger output.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; Table 2
- **Would settle it:** As for D-01.

### D-07: SHE and Rashba-Edelstein cannot be separated

**Check.** In this geometry both bulk inverse spin Hall and interfacial inverse Rashba-Edelstein conversion give a transverse voltage odd in in-plane magnetization; no thickness dependence is available to separate them. The statement is correct and appropriately cautious.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03 (for D-04, E-03)
- Registry changes made in this phase: none
