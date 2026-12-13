# Group B: Transport

Re-read for this group: p. 4-5, Fig. 2 (with inset), Fig. S5, Fig. S6(a), Fig. S7.

### B-01: Metallic conduction on GSO and LSAT

**Check.** Fig. 2 and Fig. S5 show ρxx decreasing on cooling from 300 K to minima near 17 K (GSO, ≈102.6 μΩ cm) and 39 K (LSAT, ≈536 μΩ cm), with small upturns below. Positive dρ/dT over that range is shown; the four-probe geometry and conversion to ρ are not described (P-25), a note.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: STO substrate conduction

**Check.** The STO-film curve in Fig. 2 falls from ≈5×10⁻⁴ to ≈10⁻⁷ Ω cm when normalised to the 57 nm film, three orders below the films on insulating substrates; a film-only origin is implausible, and conduction in an STO substrate reduced during vacuum growth at 700 °C is the ordinary explanation. No bare-substrate control is shown, but the paper uses this only to exclude the STO film from transport analysis.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Low-temperature upturn from weak localisation

**Claim (verbatim).** "At lower T, however, ρxx exhibited an upturn (see Fig. S5), which is likely caused by the weak localization of Ta 5d electrons." (p. 5)

**Internal evidence.** Fig. S5 shows upturns of about 3% (LSAT) and 0.1% (GSO) below the minima. No ln T analysis, no magnetoresistance and no field dependence of the upturn is shown.

**Literature.** None cited for this attribution.

**Alternatives.** Electron-electron interaction corrections, Kondo-like scattering from Eu moments, grain-boundary or defect localisation, and (in a strong-SOC metal) antilocalisation rather than localisation. None is tested.

**Standard practice.** Weak localisation is identified by its magnetoresistance and its ln T form (quantum-transport practice; P-6).

**Strongest reading.** Both films show a shallow resistivity minimum and upturn at low T, of unidentified origin.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5, p. 5
- **Would settle it:** low-field magnetoresistance below the minimum fitted to weak-localisation or antilocalisation theory, and ρ(T) on a ln T axis.

### B-04: ρ(GSO) ≈ ρ(LSAT)/5

**Check.** Read from Fig. S5: 102.6/536 ≈ 0.19 near the minima; at 300 K (Fig. 2) about 1.5×10⁻⁴/6.3×10⁻⁴ ≈ 0.24. "About one-fifth" holds at low T and roughly at room temperature. One film per substrate (P-17).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Lower ρ owing to improved crystallinity

**Claim (verbatim).** "This ρxx reduction could be attributed to suppressed impurity scattering caused by fewer dislocations and impurities from improved film quality due to reduced lattice mismatches." (p. 5; abstract: "Owing to improved crystallinity")

**Internal evidence.** The carrier densities at 2 K are similar (1.1 and 1.3×10²² cm⁻³, E-08), so the factor-5 difference in ρ is a factor of about 4-6 in mobility, consistent with different scattering. The crystallinity evidence, however, comes from a 25 nm GSO film (Fig. 1c, S2), while the transport film is 58 nm thick, shows no Laue fringes and has 3.9 nm roughness (p. 3); no rocking curve of the 58 nm GSO film is given. Dislocations and impurities were not measured. The abstract states the cause without the text's "could be".

**Literature.** None cited.

**Alternatives.** The GSO film is coherently strained and the LSAT film relaxed (A-09, A-12), so strain-dependent band parameters (effective mass) may differ; composition may differ between growths (A-02). Not tested.

**Standard practice.** Compare structural quality on the same films that were measured (P-39) and more than one film per condition (P-17).

**Strongest reading.** The GSO film has five times lower ρ at similar carrier density, i.e. higher mobility; better crystalline order (shown on a thinner sister film) is a plausible but untested cause.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 5, p. 9, Fig. S2, Fig. S5
- **Would settle it:** rocking curves and defect characterisation (e.g. STEM) of the 58 nm GSO and 57 nm LSAT transport films, and ρ for several films per substrate.

### B-06: Resistivity drop below 3.5 K on GSO

**Check.** Fig. 2 inset: ρ is flat at ≈102.7 μΩ cm from 10 to 4 K and falls to ≈101.1 μΩ cm at 2 K (about 1.5%), starting near 3.5 K; Fig. S5 shows the same. The drop is shown, with six points below 4 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Drop due to the ferromagnetic transition

**Claim (verbatim).** "Therefore, this abrupt drop of ρxx is ascribed to the suppression of magnetic scattering associated with the ferromagnetic transition." (p. 5; Abstract: "a sharp drop in resistivity was observed near the Curie temperature")

**Internal evidence.** The sole argument is that 3.5 K is close to the 3 K Curie-Weiss intercept obtained on a different film, grown on STO at 700 °C rather than at 900 °C (D-04). Three observations weigh against a straightforward reading: (1) the LSAT film, which shows a stronger AHE (Fig. 4b) and should share the transition, has no drop down to 2 K (Fig. S5); (2) no magnetic-field dependence of the drop is shown, although the precedent the paper cites tested exactly this; (3) the anomaly appears only on GdScO3, itself a magnetic substrate.

**Literature.** For EuMoO3 the cited work saw a kink at Tc and showed that a field removes it, and noted that "GSO itself is magnetic" [C-004]. GdScO3 orders antiferromagnetically near 2.6 K and its magnetocaloric response has been shown to produce low-temperature transport anomalies in a non-magnetic film on GSO [C-009].

**Alternatives.** (a) A substrate effect (thermal coupling to the GSO ordering or magnetocaloric response, or exchange/stray fields from Gd moments) [C-009]; (b) a superconducting or otherwise ordering minority phase in this one film; (c) an intrinsic FM transition, possibly masked by the upturn on LSAT. Nothing in the paper excludes (a) or (b).

**Standard practice.** Field dependence of the anomaly, the anomaly reproduced on a non-magnetic substrate, and Tc measured on the same film (P-21, P-34, P-39).

**Strongest reading.** A 1.5% resistivity drop below 3.5 K in one film on GSO, at a temperature close to the Eu-moment ordering scale; its attribution to a ferromagnetic transition of EuTaO3 is plausible but not distinguished from a substrate or minority-phase effect.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 inset, Fig. S5, p. 5, p. 8; C-004; C-009
- **Would settle it:** ρ(T) below 4 K of the GSO film in several magnetic fields, together with the same measurement on a film on a non-magnetic substrate.

### B-08: Low-fluence film is insulating

**Check.** Fig. S6(a) shows the sheet resistance of the 1.5 J/cm² film rising from ≈10⁴ Ω at 300 K to ≈10⁶ Ω at 2 K, against ≈10² Ω and flat for the 7.5 and 9.0 J/cm² films. The observation is shown; note that this film also differs in repetition rate (10 vs 5 Hz), which bears on C-07.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (D-05), B-07 (D-05, E-03), B-08 (C-07)
- Registry changes made in this phase: none
