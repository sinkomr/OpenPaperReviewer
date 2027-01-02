# Phase 3: Group C, Temperature dependence

### C-01: logarithmic rise then T² fall

**Claim (verbatim).** "as temperature decreases, the longitudinal resistance 𝑅𝑥𝑥 first increases logarithmically and then decreases following a 𝑇 2 behavior, indicating a transition to heavy fermion liquid" (Abstract)

**Internal evidence.** Vector data of Fig. 2e. Below about 4 K, R0 + AT² describes ν = 2.23, 2.28, 2.34 (rms 0.06–0.08 kΩ; best exponent 2.1–2.2). ν = 2.17 has a minimum near 1.2 K and rises to 10.03 kΩ at 30 mK; ν = 2.12 rises from 11.28 (1.8 K) to 12.07 kΩ. Fig. 4d (ν = 2.07, the filling used for the Hall analysis) is nowhere T²: it falls to 11.8 kΩ at 3 K and rises to 13.0 kΩ at 30 mK. Above 10 K a logarithm fits 10–30 K (rms 0.08–0.18 kΩ), under half a decade.

**Literature.** A Fermi-liquid T² regime normally sets in at a coherence scale below TK [C-012].

**Alternatives.** Electron–electron, electron–phonon or interband scattering in a narrow-band metal gives a T² or power-law rise; a thermally activated or interaction-correction fall above 10 K is not excluded by half a decade of logarithm (1/T activation fits worse, rms 0.3 kΩ equivalent).

**Standard practice.** Fit windows, parameters and the ln T slope should be stated (P-6, P-16).

**Strongest reading.** At ν ≈ 2.23–2.34, R(T) has a maximum near 8 K, falls roughly as T² below about 4 K and decreases roughly logarithmically from 10 to 30 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e; Fig. 4d
- **Would settle it:** T² and ln T fits with stated windows at all fillings, including 2.07, over wider temperature ranges.
- **Summary:** The sequence holds for fillings near 2.23–2.34 over narrow windows; nearer ν = 2, including ν = 2.07, the resistance rises again at low temperature.

### C-02: transition at TK ≈ 8 K

**Claim (verbatim).** "a pronounced insulator-to-metal transition occurs at a critical temperature 𝑇𝐾 ~8 K, the Kondo temperature, signaling the onset of Kondo screening" (p. 6)

**Internal evidence.** Fig. 2e shows a broad maximum between 6 and 10 K at all five fillings; Fig. 4d peaks near 10 K. No sharp transition appears.

**Literature.** In the large-N Kondo lattice, TK marks singlet formation and coherence sets in at a lower scale [C-012]; the resistivity maximum is usually read as the coherence scale.

**Alternatives.** Any metal whose high-temperature resistance falls with T has such a maximum.

**Standard practice.** An independent TK estimate (P-13).

**Strongest reading.** A crossover scale near 8 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e; C-012
- **Would settle it:** An independent determination of TK.
- **Summary:** There is a resistance maximum near 6–10 K; it is a crossover, and its identification as TK is an assumption.

### C-03: log T up to 180 K

**Claim (verbatim).** "Above 𝑇𝐾 , 𝑅𝑥𝑥 exhibits − log(𝑇) dependence, which persists up to 180 K" (p. 6)

**Internal evidence.** Fig. 2e ends at 30.5 K; the data to 180 K are in unavailable supplementary figures.

**Literature.** Not checked.

**Alternatives.** Not assessable above 30 K.

**Standard practice.** Show the range claimed.

**Strongest reading.** A logarithm-compatible fall from 10 to 30 K.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e; p. 6
- **Would settle it:** The R(T) data to 180 K.
- **Summary:** The main text shows data only to about 30 K.

### C-04: T² coefficient up to 250 Ω/K²

**Claim (verbatim).** "The extracted coefficient 𝐴 (up to ~250 Ω/K 2 ), shown in Fig. 2(f)" (p. 6; Fig. 2f)

**Internal evidence.** Refit of the vector data up to 4 K gives 250, 228, 196, 107 Ω/K² (ν = 2.34 to 2.17), matching Fig. 2f (250, 230, 198, 111). Stopping at 2 K gives 201, 164, 146, −75; at 1 K 132, 51, 86, −300. The A point at ν = 2.174 (111) matches the ν = 2.17 curve, which rises on cooling below about 1 K; no curve is shown for the point at 2.147 (61). The error bars do not reflect the window.

**Literature.** Not needed.

**Alternatives.** The 3–4 K points, where R has risen by about 50 %, dominate the fit; this is the approach to the maximum, not necessarily the asymptotic Fermi-liquid regime.

**Standard practice.** State the window and show R − R0 against T² (P-6, P-16).

**Strongest reading.** At ν ≥ 2.23 an effective T² coefficient of order 10² Ω/K² between about 1 and 4 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f
- **Would settle it:** A against the upper fit limit, and denser data between 1 and 4 K.
- **Summary:** Values reproduce for a fit to about 4 K but depend strongly on the window; ν = 2.17 data are not T²-like, and the lowest point has no plotted curve.

### C-05: A called the Kadowaki–Woods coefficient

**Claim (verbatim).** "where 𝑅0 is the residual resistance and 𝐴 is the Kadowaki-Woods coefficient" (p. 6)

**Internal evidence.** The paper defines A through Rxx = R0 + AT² and gives no specific-heat γ; no Kadowaki–Woods ratio is formed and no conclusion rests on the name.

**Literature.** The Kadowaki–Woods ratio is A/γ² [C-014]. The cited MoTe2/WSe2 study also calls A the "Kadowaki-Woods coefficient" [C-003], so the usage is loose but established. The cited [75] is about the Kondo-lattice coherence scale [C-012].

**Alternatives.** None.

**Standard practice.** Correct the term.

**Strongest reading.** A is the T² coefficient; A ∝ (m*)² holds only at fixed carrier density and band parameters. The name is a misnomer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-014; C-003; paper: p. 6
- **Would settle it:** Rename A.
- **Summary:** A is the fitted T² coefficient; calling it the Kadowaki–Woods coefficient is loose usage, since the Kadowaki–Woods ratio is A/γ².

### C-06: A far larger than in other regions

**Claim (verbatim).** "is an orders of magnitude larger than that obtained from other pure Fermi liquid regions of our system" (p. 6)

**Internal evidence.** Supplementary Note 4 was not available; no comparison value appears in the main text.

**Literature.** Not checked.

**Alternatives.** A also scales steeply with carrier density and bandwidth, so a ratio between different fillings is not a mass ratio without those.

**Standard practice.** Give the reference A values with their densities (P-4).

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** A values and densities of the comparison regions.
- **Summary:** The comparison that shows the enhancement is only in the unavailable supplement.

### C-07: quantized plateau at h/2e²

**Claim (verbatim).** "the local 𝑅𝑥𝑥 saturates to a quantized plateau of ℎ/2𝑒 2 in the low temperature limit" (p. 10; Fig. 4 caption)

**Internal evidence.** Fig. 4d (vector): 12.40 (1 K), 12.65 (0.6 K), 12.86 (0.25 K), 12.94 (0.1 K), 12.98 kΩ (30 mK), against h/2e² = 12.906 kΩ. Only the last two points are level. Fig. 2c shows 13.8 and 13.4 kΩ at ν = 2.06 and 2.12, while Fig. 2e shows 12.07 kΩ at ν = 2.12, the same nominal D and temperature, so device values differ by about 10 % between data sets.

**Literature.** A MoTe2/WSe2 study argued for helical edges with nonlocal and geometry-dependent data [C-003].

**Alternatives.** A bulk resistance of a weakly insulating or semimetallic state passing near 12.9 kΩ.

**Standard practice.** Plateau against gate, and nonlocal or several-probe checks (P-14).

**Strongest reading.** Rxx is about 13 kΩ at ν = 2.07 at the lowest temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d; Fig. 2c,e
- **Would settle it:** Rxx against ν and D at 30 mK, with nonlocal measurements.
- **Summary:** Rxx approaches h/2e² within 0.6 % at the two coldest points at one filling; no plateau in temperature, density or field is shown.

### C-08: possible topological insulator

**Claim (verbatim).** "suggesting the possible emergence of a topological insulator with helical edge states" (p. 10)

**Internal evidence.** The only evidence is the value in Fig. 4d (see C-07). The text states that the gap is very small and that further evidence is required, so the limitation is stated and no conclusion rests on it.

**Literature.** Helical-edge claims in moiré Kondo systems use nonlocal transport [C-003].

**Alternatives.** Accidental bulk value; disorder network.

**Standard practice.** Nonlocal and field-dependence tests (P-14).

**Strongest reading.** Nothing beyond the resistance value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d; p. 10
- **Would settle it:** Nonlocal transport.
- **Summary:** One near-h/2e² value is not evidence of helical edges; the paper itself says more evidence is needed.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
