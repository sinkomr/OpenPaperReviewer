# Group B: Interference and cavity size

### B-01: First QH FP interferometer in WSe2

**Claim (verbatim).** "Here we realize the first gate-defined quantum Hall Fabry-Pérot interferometer in monolayer WSe 2" (Abstract)

**Internal evidence.** Oscillations periodic in plunger voltage and field, with positive slope (Fig 2) and a bias checkerboard (Fig 4), in a device with two QPCs and plungers.

**Literature.** A web search in this run found no earlier QH Fabry–Pérot report in monolayer WSe2 or another TMD; a search cannot prove priority.

**Alternatives.** A loop other than the designed cavity (a resonance in one constriction, a disorder-defined loop). No trace with one QPC fully open is shown (P-3). The plunger tuning and the checkerboard make an interference origin likely; which loop interferes is judged in B-09.

**Strongest reading.** The claim as written: an electronic interferometer operating in the QH regime has been built. The missing control is noted and does not lower the verdict.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4
- **Summary:** Gate-tunable fringes with AB-sign slope and bias checkerboard in a WSe2 split-gate device; no earlier report found.

### B-02: Robust AB interference

**Claim (verbatim).** "we observe robust Aharonov–Bohm (AB) interference of quantum Hall edge channels across the interferometer" (Abstract)

**Internal evidence.** Fig 2A shows periodic oscillations from ≈0.2 to 2.3 V; maps E–G show stripes with dB/dV_PG > 0 (confirmed by a 2D Fourier transform of the embedded images in this run). For holes, a more positive plunger voltage shrinks the area, so constant BA requires that sign.

**Literature.** Sign convention and regimes as in [C-004] and [C-006].

**Alternatives.** Extreme Coulomb domination gives the opposite or zero slope and is excluded by the sign. Resistance resonances unrelated to flux would not give a finite, consistent slope.

**Strongest reading.** AB-type flux-periodic interference is observed. The size of the loop is a separate question (B-09).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A, E–G
- **Summary:** Periodic oscillations over a 2 V plunger range with positive B–V slope, the AB sign for hole doping.

### B-03: Period grows with plunger voltage

**Check.** Digitising Fig 2A in this run gives a local period of 8.5 mV at 0.6–0.76 V rising monotonically to 12.4 mV at 2.0–2.15 V. The oscillations are weak and irregular below ≈0.2 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2A
- **Summary:** Local period rises smoothly from about 8.5 to 12.4 mV.

### B-04: Quoted visibilities

**Claim (verbatim).** "The oscillations are well resolved, with comparable peak-to-trough visibilities (Gmax − Gmin)/(Gmax + Gmin) ≈ 6.3%, 6%, and 8.2%" (p.4)

Reading the enlarged panels: the highest and lowest points of each window give ≈6.8, 6.3, 8.1 %, matching the annotations. Adjacent peak and trough give ≈(0.190−0.177)/0.367 = 3.5 %, (0.1675−0.151)/0.3185 = 5.2 %, (0.149−0.136)/0.285 = 4.6 % (± 0.5 points). The established statement is that fringe visibility is a few percent in all three windows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2B–D
- **Would settle it:** State the definition and give a per-fringe or Fourier value.
- **Summary:** The quoted numbers use the extrema of each whole window, including slow background; single fringes give about 3.5, 5 and 4.6 percent.

### B-05: Positive slope as AB signature

**Check.** Derivation: φ = 2πBA/Φ0 constant and dA/dV_PG < 0 (holes) give dB/dV_PG > 0. This is the criterion of [C-004] and the discriminator used in [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2E–G; C-004; C-006
- **Summary:** Slope sign follows from constant flux with hole carriers and is opposite to the Coulomb-dominated sign.

### B-06: Field periods

**Check.** Each map spans 0.3 T, only 2.5–3.5 periods. A 2D Fourier transform of the embedded images (full map and halves) gives 81–104, 104–133 and 97–146 mT, consistent with the quoted values. The ordering is only marginally resolved by field periods alone; the paper gives no uncertainty (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2E–G
- **Summary:** A Fourier transform of the maps gives values consistent with these, with tens of mT scatter; no uncertainty is stated.

### B-07: Cavity areas and perimeters

**Claim (verbatim).** "we realize compact interferometers with perimeters 2L ≈ 740–880 nm, among the smallest gate-defined QH FP cavities reported to date." (p.2; areas p.4)

**Internal evidence.** The perimeters come from B-09 (L = 2√A), which does not hold.

**Literature.** The graphene device of [C-001] has 3.1 µm²; the ranking among all published cavities was not checked.

**Alternatives.** See B-09.

**Strongest reading.** Compact gate-defined interferometers, lithographically ≈0.25 µm², have been built. The perimeters 740–880 nm are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Fig. 1B, Fig. 2A, p.4
- **Would settle it:** Independent determination of the loop area (B-09).
- **Summary:** A compact gate-defined cavity is shown; the 740-880 nm perimeters depend on areas that the gate fringes contradict.

### B-09: Areas from field periods

**Claim (verbatim).** "to effective areas AEFF = Φ0/ΔB ≈ 0.048 , 0.041 , and 0.034 μm2 for the large, medium, and small configuration, respectively." (p.4)

**Internal evidence.** A = Φ0/ΔB gives 0.048, 0.041, 0.034 µm², against a lithographic 0.25 µm².

**Calculation.** At fixed B each AB fringe in V_PG is one flux quantum: N = B ΔA/Φ0. The areas predict N = 12/0.0857 − 12/0.120 = 140 − 100 = 40 fringes between the large and small settings. Fig 2A, digitised in this run, shows ≈147 fringes between 0.6 and 2.15 V (peak count 143–148 for three thresholds; integral of the local period 147). This gives ΔA = 147 × Φ0/(12 T) = 147 × 3.45×10⁻⁴ µm² = 0.051 µm², against a quoted large-minus-small difference of 0.014 µm², and more than the whole quoted large area. The period inside each window (7.9, 11.4, 12.5 mV) agrees with the trace.

**Literature.** The relation between gate period and area change is the one used in [C-001].

**Alternatives (speculation).** The area may depend on B as well as V_PG, so that ΔB = Φ0/(A + B ∂A/∂B) rather than Φ0/A; interaction corrections may alter one of the two periods; the interfering loop may not be the one assumed. Each means Φ0/ΔB cannot be used as the loop size without a test. The zero-field QPC narrowing (Fig S2) does not test it.

**Strongest reading.** Field periods near 0.1 T are measured (B-06); they do not determine the loop area. L enters v, L_T, L_φ and Δ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A, 2E–G, p.4
- **Would settle it:** A wide field sweep and V_PG periods at several fields, giving A(V_PG, B) from both periods.
- **Summary:** The gate fringes count an area change of 0.05 um2 between windows; the areas from the field periods differ by only 0.014 um2.

### B-08: Explanation of the area deficit

**Claim (verbatim).** "it may arise from a narrow region of reduced carrier density near the cavity boundaries, which shifts the interfering edge channel inward" (p.5)

The paper words this as a possibility and says the discrepancy is not understood. Calculation: a square of 0.25 µm² has side 500 nm; 0.048 µm² has side 219 nm; the edge would sit ≈140 nm inside the gates on each side, with split gates only 10 nm (hBN) below the WSe2. Fig S2 concerns a constriction width at B = 0, not this.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4–5, Fig. S2c
- **Would settle it:** Electrostatic simulation of the density profile under the measured gate voltages.
- **Summary:** A five-fold area deficit needs an inward shift of roughly 140 nm; only a factor-of-two QPC narrowing at zero field is shown.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-09
- Registry changes made in this phase: none
