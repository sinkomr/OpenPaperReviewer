# Phase 3: Group E, Film stress

### E-01: Water shifts stress toward compression

**Claim (verbatim).** "Adsorption of water in the pores of evaporated films is known to shift their stress toward compression [57]" (§3.5, p. 9)

**Internal evidence.** No measurement in the paper separates the water contribution.

**Literature.** [57] abstract: MgF2 films "are found to be under large tensile stress following exposure to water vapour", varying reversibly with adsorption [C-013]. Compressive shifts with humidity are, from recollection, known for evaporated SiO2; that was not checked here.

**Alternatives.** Thermal stress is tensile, so the measured compression needs another origin; swelling by hydroxycarbonate is a candidate.

**Standard practice.** P-12.

**Strongest reading.** Water adsorption can change film stress; the sign depends on the material and is not shown for Gd2O3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-013
- **Would settle it:** Stress measured before and after air exposure on these films; or a source showing a compressive shift in oxide films.
- **Summary:** The one source cited reports that water vapour exposure leaves MgF2 films under large tensile stress, the opposite direction.

### E-02: Compression from expansion after deposition

**Claim (verbatim).** "Evaporated oxide films without ion assistance usually grow under tensile intrinsic stress [56], so the compressive values point to an expansion of the porous films after deposition." (§3.5, p. 9)

**Internal evidence.** Only one post-deposition stress per film is reported, at an unstated time. Compression in porous films is measured; its origin is not.

**Literature.** [56] abstract surveys evaporated films and does not say that oxide films are usually tensile [C-014]; see E-01 for [57].

**Alternatives.** Intrinsic compressive growth stress at 280 °C; impurity incorporation; post-deposition reaction (the authors' view).

**Standard practice.** P-4, P-12.

**Strongest reading.** Post-deposition swelling is a plausible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: §3.5; C-014; C-013
- **Would settle it:** In-situ or immediately-after-venting curvature, followed over days, on an unassisted and a 100 V film.
- **Summary:** The mechanism rests on two general premises the cited sources were not shown to support, with no stress measured before air exposure.

### E-03: Stress sequence with ion assistance

**Claim (verbatim).** "The film stress changes from compressive in the porous films to low tensile at 100 V and 10–15 sccm O2, and becomes compressive again at higher ion energy and discharge power" (Abstract)

**Internal evidence.** Values given: porous −159 to −434 MPa; S10 +73, S7 +141; S13 −206, S12 −85, S9 −680, S15 −444 MPa. S1–S6, S8, S11, S14 appear only as ranges. The stated uncertainty (half the stripe difference, ≤ 2.6 %) is repeatability on one run. These are total stresses on Si, not on the optical substrate.

**Literature.** None needed.

**Alternatives.** Run-to-run variation; time since venting.

**Standard practice.** P-2, P-9, P-12: stress on fused silica would differ. Review estimate (speculative; film biaxial modulus M = 100–200 GPa assumed, result linear in M; substrate expansion values 3.0e-6 and 0.55e-6 /K taken from recollection; the film's own expansion cancels in the difference): extra tensile on silica = M × (α_Si − α_silica) × ΔT ≈ M × (3.0e-6 − 0.55e-6) × 255 K ≈ +60 to +125 MPa.

**Strongest reading.** On Si, the porous films measured were compressive, two 100 V films at 10 and 15 sccm were tensile, and the 120 V films and S13 were compressive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.5
- **Would settle it:** A stress table with uncertainties for all 15 films, and repeats of S7, S10 and S13.
- **Summary:** The signs are reported for one deposition per condition with no printed values for several films and no run-to-run uncertainty; the low-tensile window rests on two films.

### E-04: Sign follows discharge voltage

**Claim (verbatim).** "At 100 and 120 V, the films are dense and free of carbonate (Section 3.2), and the sign of their stress follows the discharge voltage UD rather than the bias voltage." (§3.5, p. 9)

**Internal evidence.** Tensile: UD 100, 114 V; compressive: 115, 120, 125, 130 V. S12 (115 V) and S7 (114 V) differ by 1 V but by 226 MPa. UD is not set independently; it co-varies with flow and bias.

**Literature.** None.

**Alternatives.** O2 flow (the paper says it also affects stress), or scatter between runs.

**Standard practice.** P-4, P-9.

**Strongest reading.** The data are consistent with a role for discharge power but do not isolate it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, §3.5
- **Would settle it:** Vary discharge power at fixed bias and O2 flow.
- **Summary:** Among six films only S13 separates discharge voltage from bias, and S13 is also the highest-flow film at 100 V.

### E-05: Atomic peening above 115 V discharge

**Claim (verbatim).** "Above UD ≈ 115 V, the ion flux becomes high enough for atomic peening to make them compressive during growth." (§3.5, p. 9)

**Internal evidence.** S12 at UD = 115 V is only −85 MPa; S15 at 130 V is less compressive than S9 at 125 V, which the paper notes.

**Literature.** Windischmann [58], abstract read, attributes compressive stress in dense sputtered films to atomic peening [C-023]. Davis [59] had no abstract [C-015].

**Alternatives.** Densification shutting off a post-deposition term; Ar incorporation.

**Standard practice.** P-4.

**Strongest reading.** Atomic peening is a reasonable hypothesis for the compressive dense films.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.5
- **Would settle it:** Ion current density at the substrate (Faraday probe) and stress against ions per deposited atom.
- **Summary:** The threshold is read off six points with other variables moving; no ion flux was measured.

### E-06: 10 sccm is the most robust flow

**Claim (verbatim).** "At 10 sccm, the stress remains within ±85 MPa at both 100 and 120 V, which makes this flow the most robust choice for stress-balanced multilayers with SiO2" (§3.5, p. 9)

**Internal evidence.** S10 +73 and S12 −85 MPa. Small magnitude in two runs does not measure sensitivity to drift.

**Literature.** None.

**Alternatives.** Coincidence of UD values near the crossover.

**Standard practice.** P-9.

**Strongest reading.** The two 10 sccm dense films happened to have low stress magnitude.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.5
- **Would settle it:** Repeated depositions at 10 sccm, 100 and 120 V.
- **Summary:** Robustness is inferred from two films, one deposition each, at different discharge voltages.

### E-07: Matching to compressive SiO2

**Claim (verbatim).** "it can be matched to compressive SiO2 in multilayers" (Abstract)

**Internal evidence.** The arithmetic is sound in principle: a tensile layer offsets compressive partners. No SiO2 stress from this chamber is given, so no thickness ratio can be matched.

**Literature.** [62] abstract reports stress studies of PIAD SiO2 on Si and fused silica but gives no sign [C-016]; [63] not readable [C-017].

**Alternatives.** Interface and growth on SiO2 may change Gd2O3 stress.

**Standard practice.** P-6, P-12.

**Strongest reading.** The 100 V, 10–15 sccm films are candidates for partial stress compensation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.5, abstract
- **Would settle it:** Curvature of a Gd2O3/SiO2 stack on fused silica compared with the sum of single-layer stresses.
- **Summary:** Tensile stress on Si in two films is shown; no SiO2 film, multilayer or fused-silica stress was measured.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: none
