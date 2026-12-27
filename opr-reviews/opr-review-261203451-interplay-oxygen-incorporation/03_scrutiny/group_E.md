# Group E: Carrier density and thermoelectric estimates

Passages re-read: p. 10 (Carrier density and thermopower); Fig. 8; SI section V (Eqs. 4–5, Table S2); author contributions (p. 10); 04_references/ref_18.md, ref_32.md, ref_36.md.

Common to this group: with μ fixed, hSPH = 1/(ρeμ), c = hSPH/NCo, S = (kB/e) ln[2(1 − c)/c] and PF = S²/ρ. Every quantity in Fig. 8 is therefore a deterministic, monotonic function of the measured ρ alone (NCo differs by < 1 % between films). Fig. 8 contains no information that is not already in Fig. 7a. I recomputed Table S2: LCO_0 gives hSPH = 1/(1.05 × 10^5 × 1.602 × 10^-19 × 0.026) = 2.29 × 10^15 cm^-3, c = 1.32 × 10^-7, S = 86.17 μV/K × ln(1.52 × 10^7) = 1424 μV/K and PF = (1.424 × 10^-3)²/1.05 × 10^5 = 1.93 × 10^-11 W cm^-1 K^-2 = 1.93 × 10^-5 μW cm^-1 K^-2. All agree with the table, and LCO_200 and LCO_400 agree likewise.

### E-01: Method: hSPH from ρ with fixed μ, S from Heikes

**Check.** The claim describes what was done, and SI section V documents it reproducibly; the arithmetic is reproduced above. Its consequences are judged under E-03 to E-05. The mobility source (ref. 32) is a study of bulk polycrystalline La1−x(Ca,Sr)xCoO3 [C-004], and the value itself could not be read.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Benchmark on Maignan et al. bulk data (612 vs 637 μV/K)

**Claim (verbatim).** "To benchmark this procedure, we applied the same calculation to bulk LCO data from Maignan et al., yielding S = 612 μV·K−1, close to the reported experimental value (637 μV·K−1, ∼3.9% deviation)." (p. 10)

**Internal evidence.** Recomputed: 1/(8.14 × 1.602 × 10^-19 × 0.026) = 2.95 × 10^19 cm^-3, c = 1.65 × 10^-3, S = 86.17 × ln(1211) = 612 μV/K. The deviation is (637 − 612)/637 = 3.9 %. The arithmetic is correct.

**Literature.** The abstract of ref. 18 supports the Heikes formula for near-Co3+ LCO [C-003]. The ρ = 8.14 Ω·cm and S = 637 μV/K values could not be read.

**Alternatives.** The benchmark is one bulk point, and the mobility comes from another bulk ceramic study [C-004]. Because S depends on the logarithm of μ, an error of a factor of 10 in μ shifts S by only (kB/e) ln 10 ≈ 198 μV/K. A 4 % agreement therefore tests the mobility weakly and does not test it at all for strained films. The SI goes further than the main text and calls the result "confirming high reliability of our estimation procedure". The registry claim quoted here does not include that wording.

**Standard practice.** Validate on the films themselves with a measured S, or with Hall data (P-53).

**Strongest reading.** As written: applying the procedure to one bulk data set reproduces its measured S to 4 %.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S2; C-003

### E-03: hSPH and S orderings "as expected for a p-type system"

**Claim (verbatim).** "The effective hole concentration follows the order LCO_200 > LCO_400 > LCO_0, while S evolves in the opposite way (Fig. 8(a)), as expected for a p-type system." (p. 10)

**Internal evidence.** By construction, hSPH ∝ 1/ρ, so its order is the reverse of the order of ρ. Heikes' S decreases monotonically with c, so its order is the reverse of hSPH whatever the carrier type. No carrier type was measured: there is no Hall effect and no measured S sign (P-35, P-42). The orderings therefore restate the ρ ordering. They are not an observation that confirms p-type behaviour.

**Literature.** The p-type character of LCO is from the literature (refs 8, 18).

**Alternatives.** Not applicable; the statement is a consequence of the formulas.

**Standard practice.** Hall or Seebeck measurements to establish carrier type and density.

**Strongest reading.** The computed orderings follow from ρ by construction and are not evidence about carrier type.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Eqs. 4–5; Table S2
- **Would settle it:** A measured Seebeck coefficient (sign and magnitude) on each film.

### E-04: LCO_400's lower hSPH "more likely reflects a reduced effective mobility"

**Claim (verbatim).** "Since hSPH is derived from the resistivity using a fixed mobility, this difference cannot be attributed to carrier compensation alone and more likely reflects a reduced effective mobility, consistent with the additional carrier scattering expected from the larger mosaicity of LCO_400." (p. 10)

**Internal evidence.** The lower hSPH of LCO_400 is just its higher ρ (D-02), restated. With μ fixed by assumption, the calculation cannot tell a change in carrier density from a change in mobility. Holding μ fixed is exactly what removes the information needed. The argument therefore adds nothing to D-02. It also undercuts the method: if μ differs between films, hSPH, S and PF in Fig. 8 are wrong for at least one of them. The paper also says "This comparison further supports the conclusion", which is circular.

**Literature.** None cited for this step.

**Alternatives.** A lower hole density in LCO_400, from slightly lower oxygen content (cf. the SI O 1s ordering LCO_200 > LCO_400 > LCO_0) or from compensating defects introduced at 400 W, would give the same ρ.

**Standard practice.** Hall measurements (the paper explains why its PPMS cannot do them) or a measured S, which with ρ gives density and mobility separately.

**Strongest reading.** LCO_400 has higher ρ than LCO_200. Whether density or mobility is responsible is not determined.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10; SI Eq. 5
- **Would settle it:** A measured Seebeck coefficient on LCO_200 and LCO_400. With Heikes' formula it fixes the carrier fraction independently of ρ, and so the mobility.

### E-05: PF increases more than tenfold with oxygen incorporation

**Claim (verbatim).** "Although PF remains low in our undoped films, it increases by more than one order of magnitude (from ∼2 × 10−5 to ∼3 × 10−4 μW·cm−1·K−2) with increasing oxygen incorporation (lower c/a), consistent with the strong reduction of ρxx." (p. 10)

**Internal evidence.** The numbers are correct (1.93 × 10^-5 to 3.13 × 10^-4, a factor of 16). But no Seebeck coefficient was measured. S was calculated from ρ through an assumed mobility, so PF = S²/ρ is a function of ρ alone. Its increase is the decrease in ρ, slightly offset by the logarithmic decrease of S. Fig. 8b is a re-plot of Fig. 7a. The title names "Thermoelectric Properties", and the section is headed "Carrier density and thermopower". The author contributions state that "R.D. performed the Seebeck measurements", but no measured Seebeck data appear anywhere in the paper or the SI (P-42, P-43, P-13). "With increasing oxygen incorporation" inherits B-06.

**Literature.** Heikes estimates are a standard way to interpret a measured S, not a substitute for one.

**Alternatives.** The real S of these films could differ greatly from the estimate. Strain-induced spin-state mixing is reported to lower S in LSCO films [C-005], and any mobility difference (as E-04 itself suggests) changes S and PF.

**Standard practice.** S measured with ΔT and V at the same points (T-THERMAL-TRANSPORT 2), with ρ on the same sample (P-42, P-43).

**Strongest reading.** A power factor computed from the measured ρ, under a fixed-mobility Heikes model, rises 16-fold from LCO_0 to LCO_200. No thermoelectric quantity was measured.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-06
- **Basis:** paper: p. 10; SI Eqs. 4–5; Table S2; author contributions p. 10
- **Would settle it:** The Seebeck measurements mentioned in the author contributions, reported for each film at 300 K.

### E-06: Hole doping should raise PF; 8 % Sr-LSCO reaches ≈ 1 μW cm⁻¹ K⁻²

**Claim (verbatim).** "This suggests that much higher PF values should be achievable upon controlled hole doping; for example, ∼8 at.% Sr-doped epitaxial La1−xSrxCoO3 reaches PF ≈ 1 μW·cm−1·K−2, about three orders of magnitude higher than our undoped films." (p. 10)

**Internal evidence.** The comparison rests entirely on ref. 36.

**Literature.** The abstract of ref. 36 describes lightly doped LSCO films on MgO with "incoherent growth" and a power factor "suppressed" compared with bulk [C-005]. The PF ≈ 1 value could not be read. The word "epitaxial" sits uneasily with the source's "incoherent growth".

**Alternatives.** Not applicable.

**Standard practice.** Quote the value with its conditions (P-51).

**Strongest reading.** Not determinable from the material available.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005
- **Would settle it:** The PF value and composition from the full text of ref. 36.

### E-07: Bulk LCO S ≈ 600 μV/K, ρ ≈ 10 Ω·cm

**Check.** These are cited literature values (refs 8, 18). The paper's Table S2 quotes Maignan et al. as 8.14 Ω·cm and 637 μV/K, which agrees with the rounded values. Neither source's full text could be read in this run [C-003]. The values are plausible but unverified.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 2, Table S2; C-003
- **Would settle it:** The full texts of refs 8 and 18, giving their room-temperature ρ and S for undoped LCO.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-05 (title-level "thermoelectric" content)
- Registry changes made in this phase: none
