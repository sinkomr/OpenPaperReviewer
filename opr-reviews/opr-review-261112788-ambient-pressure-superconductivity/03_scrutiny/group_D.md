# Group D: Specific heat

Re-read before writing: p. 5-6, Fig. 3d-f (220 dpi), SM p. 17-19, Fig. SM10, Methods (specific heat).

### D-01: Specific-heat anomaly at Tc

**Claim (verbatim).** "Cp/T shows a clear jump at Tc (Fig. 3d–f), and the electronic specific heat, Ce/T = (Cp − Cph)/T, rises sharply below about 18.5 K, close to the resistive onset (Fig. 3f)." (p. 5)

**Internal evidence.** In the raw Cp/T of Fig. 3e, La5Ni4O10 shows a broad excess hump between about 8 and 18 K above both the fitted background and the La5Ni4O13 data, visible without any model. Fig. 3f and SM10f show Ce/T rising from γn ≈ 91 to ≈ 170 mJ mol-1 K-2 near 15-16 K, with onset around 18 K. The anomaly is broad with two maxima (≈ 16 and ≈ 10-11 K), so "clear jump" and "rises sharply" overstate its sharpness, but its presence and onset are plain. The resistive onset of S2 is 17.2 K (90 % Rn), the Cp onset ≈ 18 K: consistent (P-20). Sample mass and number of crystals are not given (P-26); the addenda were measured separately (P-27); data averaged over three repeats.

**Literature.** Ref. 15 [C-001] reports a similar Cp anomaly at ≈ 18 K in polycrystalline n = 5.

**Alternatives.** A structural or magnetic transition of an impurity phase near 18 K would also give a Cp anomaly; the coincidence with the field-dependent resistive and diamagnetic transitions, and its size (~half of γn), argue against a minor impurity. No field-dependent Cp is shown to confirm suppression in field (P-21; optional here).

**Standard practice.** P-19, P-26, P-27. A Cp measurement in field would be the standard confirmation; its absence is a note.

**Strongest reading.** A broad bulk specific-heat anomaly with onset near 18 K accompanies the superconducting transition.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; Fig. SM10e,f; C-001

### D-02: ΔCe/Tc ≈ 80 and γn ≈ 91 mJ mol-1 K-2

**Check.** Read from Fig. 3f: peak Ce/T ≈ 170, γn = 91, difference ≈ 79. γn comes from the constrained phonon fit and varies 84-92 with fitting ranges (SM10h). The quantities are as stated within that model dependence; the molar normalisation depends on a sample mass not given, but the ratio ΔCe/γnTc does not.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: Finite γ0 means part of the sample stays normal

**Claim (verbatim).** "At low temperatures, Cp/T = γ0 + βT2 with γ0 ≈ 41 mJ mol−1 K−2 (Fig. 3d, inset), indicating that part of the sample remains normal." (p. 5)

**Internal evidence.** γ0 = 41.1 ± 0.5 from a fit below 4 K (SM10a). The interpretation as a normal fraction is one option; the SM text itself says "The finite γ0 in the superconducting state indicates a residual density of ungapped quasiparticles", which is more general.

**Literature.** No source opened.

**Alternatives.** (i) Ungapped quasiparticles within a superconductor with gap nodes and impurity scattering (common in unconventional superconductors); (ii) contributions from ferromagnetic Ni impurities or a nuclear/magnetic Schottky term below 4 K; (iii) a normal-state fraction. Nothing in the paper distinguishes these (no field dependence, no data below 1.8 K).

**Standard practice.** P-28 (Schottky and impurity terms).

**Strongest reading.** A sizeable residual γ0 ≈ 41 mJ mol-1 K-2 is present; attributing it wholly to a normal volume is an assumption. If part of γ0 is intrinsic, fSC is larger than 56 %, so the headline is not weakened.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d inset; SM p. 17
- **Would settle it:** Cp(T, H) below 2 K, testing for a √H (nodal) or linear-in-H γ(H).

### D-04: fSC = 1 − γ0/γn ≈ 56 %

**Claim (verbatim).** "corresponding to a superconducting volume fraction of fSC = 1−γ0/γn ≈ 56%, in agreement with the magnetic shielding." (p. 5)

**Internal evidence.** Recomputed: 1 − 41/91 = 0.55; 1 − 40/91 = 0.56. SM10h shows 53-57 % over nine choices of fitting ranges. The ratio is independent of the unreported sample mass. It rests on the assumption in D-03 that γ0 is a normal fraction and on a six-parameter phonon model (one Debye and two Einstein terms with entropy conservation, SM Eq. 4-5) whose parameters are not reported with uncertainties; residuals are shown (SM10c, within ±2 % in the fit window). "In agreement with the magnetic shielding" holds within the large uncertainty of the shielding (C-04, D-10).

**Literature.** Ref. 15 [C-001] uses the same type of estimate (≈ 25 % for n = 5).

**Alternatives.** If γ0 contains intrinsic ungapped states, fSC is underestimated; if the phonon model is wrong in the 10-20 K window, γn shifts. The La5Ni4O13 comparison (D-06) is a weak check on the latter.

**Standard practice.** P-28, P-12, P-42.

**Strongest reading.** About half (53-57 %, model-dependent) of the specimen's electronic specific heat is gapped below Tc.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; SM10a,c,h; C-001

### D-05: Jump consistent with BCS for half the sample

**Check.** 1.43 × (91 − 41) = 71.5 mJ mol-1 K-2 vs measured ≈ 80: arithmetic correct and the comparison is as stated. For a broad, two-component transition the "jump" is an equal-entropy construction only approximately; the conclusion is limited to consistency, as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-06: La5Ni4O13 agrees with the fitted phonon background within 3 %

**Check.** SM10e inset shows the ratio La5Ni4O13 Cp/T to La5Ni4O10 Cph/T between 0.97 and 1.02 for 10-18 K, as stated, and no anomaly in La5Ni4O13. The observation holds. As an "independent check" it is weak: La5Ni4O13 has 22 atoms per formula unit against 19, a different structure, and its own electronic term (γ = 17-26 mJ mol-1 K-2) included in its Cp/T, so agreement with the reduced compound's phonon-only term is partly coincidental (P-28).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: fSC robust to fitting ranges (53-57 %)

**Check.** SM10h shows fSC from 53.1 to 56.3 % over Tlo = 19.5-23 K, Thi = 60-100 K, T* = 20-22 K, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-08: Two components from oxygen-content regions, not multi-gap

**Claim (verbatim).** "The measurement result in three components of the specific-heat anomaly, with Tc1 ≈ 16 K and Tc2 ≈ 11 K and a gapped insulating state with finite gamma, which all can be explained by regions of differing local oxygen content ... rather than by an intrinsic multi-gap pairing state." (p. 6)

**Internal evidence.** SM10f,g: two-component model reduced χ2 = 1.5 vs two-gap 3.6-4.1 vs single gap 3.7-6.9; residuals shown. The two-component model has more free parameters (two Tc, two widths, weight) and its α runs to its bound; no information criterion or test is given for the comparison (P-42). The SM itself concludes "the current data supports more on two-component model" and "we cannot fully rule out multiband superconductivity with weak interband coupling". The Discussion goes further, adding "a gapped insulating state with finite gamma" (the γ0 component), which is neither gapped nor insulating by the paper's own description of γ0 as ungapped quasiparticles (SM p. 17). No local probe shows oxygen-content regions.

**Literature.** Two-gap analyses follow Refs. 43, 44 (records match; not opened).

**Alternatives.** Multiband superconductivity with weak interband coupling; a second superconducting phase of different composition; Tc distribution from strain.

**Standard practice.** P-42, P-43.

**Strongest reading.** The Ce anomaly is better described by two Tc components than by two gaps opening at one Tc; their origin in oxygen-content regions is a hypothesis.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 17-19, Fig. SM10f,g; p. 6
- **Would settle it:** Cp in magnetic field (the two components and a two-gap state respond differently) or spatially resolved Tc mapping.

### D-09: Superconductivity is a bulk property

**Claim (verbatim).** "The superconductivity is unambiguously a bulk property of these crystals: transport, magnetization, and specific heat all register the transition at essentially the same temperature" (p. 6)

**Internal evidence.** Onsets: Cp ≈ 18-18.5 K (Fig. 3f), diamagnetism ≈ 18-19 K (Fig. 3b,c), resistance 17.2 K at 90 % Rn for S2 (p. 5). These agree within ~1 K, which is "essentially the same temperature" given the different criteria (P-20). The Cp anomaly corresponds to about half of the electronic specific heat (D-04), which is the standard thermodynamic evidence that superconductivity is a bulk, not filamentary, property. Which crystals and batches were used for Cp versus magnetisation versus transport is not stated (P-36).

**Literature.** Compare Ref. 32 [C-002], where low (≈ 2 %) fractions leave the bulk nature open; here the fraction is much larger.

**Alternatives.** A minority superconducting impurity cannot give ~50 % of γn; surface superconductivity cannot give a bulk Cp anomaly. Both are excluded by D-04.

**Standard practice.** P-2 (three independent probes), P-19, P-20, P-22.

**Strongest reading.** Bulk superconductivity in roughly half of the specimen volume, with transitions in three probes agreeing within about 1 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c,e,f; p. 5; SM10; C-002

### D-10: Shielding and Cp fractions "agree remarkably well"

**Claim (verbatim).** "with superconducting volume fractions of about 60% from zero-field-cooled shielding and 56% from 1 − γ0/γn, two independent estimates that agree remarkably well." (p. 6)

**Internal evidence.** The 60 % shielding figure is uncorrected for demagnetisation (C-08) and normalised by masses inconsistent with the stated dimensions (C-10); corrected, it lies roughly between 40 and 60 % (C-04). It is an upper bound on volume, measured on the best ~0.01 mg crystals, while Cp was measured on "several crystals" of unstated mass and batch. The 56 % depends on the D-03 assumption. The two numbers are compatible within their uncertainties, but neither the uncertainty of the shielding value nor the identity of the samples is given, so "remarkably well" is not supported.

**Alternatives.** Coincidental agreement of two numbers with uncertainties of tens of percent.

**Standard practice.** P-18, P-19, P-36.

**Strongest reading.** Both probes indicate that a large fraction, of order half, of the material superconducts.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c,f; p. 4; C-005
- **Would settle it:** demagnetisation-corrected shielding on the same crystals used for Cp, with uncertainties.

## Group D summary

- Verdicts: 7 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-09 (E-01)
- Registry changes made in this phase: D-09 split into D-09 (bulk nature) and D-10 (agreement of the two volume-fraction estimates)
