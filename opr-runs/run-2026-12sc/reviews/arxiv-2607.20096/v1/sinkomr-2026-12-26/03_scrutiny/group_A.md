# Phase 3: group A

### A-01: Continuous oriented crystalline film

**Check.** Figs. 1a and S2 show a continuous layer with lattice fringes and film reflections registered to the substrate, for the imaged film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The STEM images and FFTs show this for the imaged film.

### A-02: 5 nm image taken as characteristic of the series

**Check.** Only the 5 nm film is imaged; no STEM of 2.8, 7 or 25 nm is shown. Structure in few-nm films can change with thickness, and the 2.8 nm film carries the main result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a, S2
- **Would settle it:** Cross-sections of the 2.8 nm and 25 nm films.
- **Summary:** No data for other thicknesses are shown.

### A-03: Nanocrystalline, twin domains

**Check.** Fig. S2 shows one region with a single film orientation and one with reflected twin spots, and film peaks broader than the substrate's. This supports the description for the 5 nm film. The SM's AFM text says the grains have 'no preferred orientation', which conflicts with this and which AFM topography cannot determine; that sentence should be removed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** FFTs support twin-oriented nanocrystalline structure in the imaged film.

### A-04: Sheet resistance series

**Check.** Table I, Fig. S3 and the text agree (1686 and 129 Ω/□). The values are the resistance maximum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent across figure, table and text.

### A-05: Definition of Tc

**Claim (verbatim).** "elsewhere, Tc denotes the resistive-transition midpoint." (Fig. 1 caption)

**Internal evidence.** SM Sec. III gives Tc = (T10% + T90%)/2 and quotes 7.72 K for the 2.8 nm film. Reading Fig. 1b (RN = 1686 Ω/□): T10% ≈ 7.47 K, T50% ≈ 7.89 K, T90% ≈ 9.9 ± 0.2 K, so the SM formula gives about 8.7 K and the midpoint about 7.9 K. The quoted 7.72 K matches the Aslamazov-Larkin fit value TAL = 7.721 K (SM Sec. III.A), not either midpoint.

**Literature.** None needed.

**Alternatives.** A transcription of TAL into the table would produce this; nothing in the paper explains it otherwise.

**Standard practice.** One definition applied to all four films (P-6).

**Strongest reading.** Table I's 7.72 K is the AL mean-field temperature of the 2.8 nm film.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b; SM Sec. III
- **Would settle it:** State how each film's Tc was obtained and tabulate T10, T50, T90.
- **Summary:** Fig. 1b gives a midpoint near 7.9 K and (T10+T90)/2 near 8.7 K, not 7.72 K. Δ, Lk and Θ/Tc move by 2-12 %.

### A-06: Sheet kinetic inductance up to 300 pH/□

**Claim (verbatim).** "we use NbN microwave resonators with thicknesses down to 2.8 nm and sheet kinetic inductance up to 300 pH/□" (Abstract)

**Internal evidence.** Lk comes from Eq. (1) with DC R□ and Tc and Δ = 1.764 kBTc (SM Sec. IV.A says so). Recomputed, Lk = 1.378 pH x R□/Tc: 301, 84, 48 and 15.2 pH/□; Table I gives 299, 85, 49 and 14, so the 25 nm entry is about 8 % low (Θ would be about 516 K, not 560 K). No comparison of measured resonance frequencies with the Sonnet prediction is shown.

**Literature.** Frasca et al. report 30-170 pH/□ for 13 nm NbN films [C-002]. Mondal et al. report λ(0) = 582 nm for a 3 nm film [C-006], which is Lk = µ0λ²/d ≈ 142 pH/□, below the Eq. (1) estimate for that film's R□ and Tc (about 200 pH/□). So the BCS estimate can be off by tens of per cent in ultrathin NbN.

**Alternatives.** A larger or smaller gap ratio in thin NbN changes Lk in inverse proportion.

**Standard practice.** A resonator paper normally quotes Lk extracted from the measured f0 and geometry beside the DC estimate (P-11).

**Strongest reading.** The 2.8 nm film has Lk ≈ 300 pH/□ as a Mattis-Bardeen estimate from transport.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), SM Sec. IV.A; C-006
- **Summary:** Stated as an Eq. (1) estimate and recomputes for 2.8 nm; not cross-checked against f0, and the 25 nm entry is 8 % low.

### A-07: One of the highest NbN values; disorder only

**Claim (verbatim).** "the sheet kinetic inductance reaches 300 pH/□, one of the highest values reported for NbN, arising solely from disorder-induced modifications of the film rather than geometric enhancement." (introduction)

**Internal evidence.** A sheet inductance is independent of pattern geometry, so the second half is correct by construction.

**Literature.** 300 pH/□ exceeds the resonator values in [C-002] (30-170 pH/□) and [C-003] (82 pH/□). But two-coil measurements on strongly disordered NbN, in a paper this manuscript cites [C-004], give d/λ² down to 1.41 per mm at 2.04 nm, which is Lk = µ0λ²/d ≈ 0.89 nH/□; several films there exceed 0.45 nH/□.

**Alternatives.** Not applicable.

**Standard practice.** A comparison table of NbN values (P-5).

**Strongest reading.** 300 pH/□ is high for NbN microwave resonators; larger sheet values are reported for NbN films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-002; C-003
- **Would settle it:** Restrict the statement to resonators and cite the comparison values.
- **Summary:** High for resonators, but NbN films with about 0.5-0.9 nH/□ are already reported.

### A-08: Kinetic inductance fraction

**Check.** Recomputed with Lg = 4.39 pH/□: 0.986, 0.951, 0.918, 0.761. The inputs carry the uncertainty of A-06, which barely affects α for the thin films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic agrees.

### A-09: BKT signatures in transport

**Claim (verbatim).** "In the thinnest films, transport shows signatures of a Berezinskii-Kosterlitz-Thouless transition" (Abstract)

**Internal evidence.** Fig. 1b shows a broadened transition with a tail below the AL mean-field temperature, described by a Halperin-Nelson-type curve. Only the 2.8 nm film is analysed, despite the plural. The HN curve follows the data over the whole plotted range, and lies above the data between about 7.3 and 7.45 K.

**Literature.** BKT physics in ultrathin NbN is established [C-006, C-004].

**Alternatives.** Inhomogeneity broadening of Tc gives a similar tail; no I-V exponent or stiffness jump is used to exclude it. With Θ(0) = 26 K a BKT temperature somewhat below Tc is expected, which is consistent.

**Standard practice.** Current-voltage power-law jump or a stiffness jump would be decisive (P-10); the claim is only of 'signatures'.

**Strongest reading.** The 2.8 nm film's R(T) is consistent with a BKT transition.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-006
- **Summary:** The resistive tail is a signature consistent with BKT, for the one film analysed.

### A-10: Value of TBKT

**Claim (verbatim).** "yielding THN ≡ TBKT = 6.959 ± 0.026 K." (SM Sec. III.A)

**Internal evidence.** SM Eq. (3) has Δσ_HN = (1/R_N) a sinh[b sqrt(THN/(T-THN))]. The quoted error is that of the fit. SM Eq. (2) writes a sheet conductance as e²/(16ħd) divided by a dimensionless factor; the extra 1/d is dimensionally wrong for 1/R□. The Fig. 1 caption assigns red to AL and blue to HN; the legend shows the reverse.

**Literature.** The standard form in [C-006] is ξ/ξ0 = (2/A) sinh(b/√t) with R/RN = 1/[1+(ξ/ξ0)²], i.e. excess conductance proportional to sinh², not sinh.

**Alternatives.** Near TBKT sinh and sinh² have the same exponential form with b rescaled, so TBKT should move little; away from it they differ.

**Standard practice.** Standard HN expression with b checked against the vortex-core energy (P-10, P-2).

**Strongest reading.** TBKT is near 7 K for this film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Eqs. (2)-(3); C-006
- **Would settle it:** Refit with the sinh² form and report the fit window and the change in TBKT.
- **Summary:** Non-standard HN form, fit-only error bar, a dimensional slip in the AL formula; TBKT ≈ 7 K is plausible.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
