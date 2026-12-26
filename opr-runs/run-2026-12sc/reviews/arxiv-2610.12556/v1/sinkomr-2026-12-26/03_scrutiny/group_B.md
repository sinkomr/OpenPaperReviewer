# Group B: power dependence

### B-01: median low-power loss

**Claim (verbatim).** "The hBN resonators have elevated δiLP with a median of 4.50 × 10−6 and a standard deviation (σ) of 1.7 × 10−6 , compared to the control resonators with a median of 1.65 × 10−6" (Sec. III.A, p. 4)

**Internal evidence.** Reading the lowest-power points of Fig. 3 gives medians 4.6e-6 (hBN) and 1.7e-6 (control) with population standard deviations 1.66e-6 and 0.50e-6, matching the text within reading error. The ratio 4.50/1.65 = 2.7. The points are at ⟨n⟩ ≈ 5 to 25, which differs between resonators.

**Literature.** The usual TLS analysis fits the power dependence [C-001]; the paper compares lowest-power points.

**Alternatives.** Fitting noise: 95% intervals on the lowest control points are large but smaller than the chip difference.

**Standard practice.** Lowest-power values with their ⟨n⟩ are a common summary (P-15). Eight resonators on one chip describe that chip (P-12).

**Strongest reading.** The claim as written, for these two chips at ⟨n⟩ ≈ 5 to 25.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Recomputed from Fig. 3 and in agreement.

### B-02: hBN resonators keep loss of order 1e-6

**Claim (verbatim).** "The resonators integrating hBN maintain low dielectric loss with a low-power internal loss tangent on the order of 10−6" (Abstract, p. 1)

**Internal evidence.** All eight hBN resonators have lowest-power δi between 3.6e-6 and 9.1e-6 (Fig. 3).

**Literature.** No outside source is needed.

**Alternatives.** Part of the loss may not be TLS or dielectric (see B-04); this does not change the order of magnitude.

**Standard practice.** A single-photon value or a fit would be stronger (P-15).

**Strongest reading.** Resonator internal loss on the hBN chip is a few times 1e-6 at ⟨n⟩ ≈ 5 to 25. It is a property of the resonator, not the loss tangent of hBN (see F-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** All measured values are a few times 1e-6.

### B-03: lowest power represents qubit operation

**Claim (verbatim).** "the reported δiLP is at sufficiently low power to represent the operating conditions of superconducting qubits." (Sec. III.A, p. 4)

**Internal evidence.** No plateau at low ⟨n⟩ is seen, as the paper states. From the lowest two points the local slope d ln δ / d ln⟨n⟩ is about −0.08 to −0.2.

**Literature.** In the TLS model loss rises as ⟨n⟩ falls until ⟨n⟩ is below a critical value [C-001].

**Alternatives.** Extrapolating those slopes to ⟨n⟩ = 1 (an assumption) raises δ by a factor of roughly 1.15 to 1.9 from ⟨n⟩ = 5 to 25.

**Standard practice.** Measurement at ⟨n⟩ ≈ 1 or a TLS fit with nc (P-15).

**Strongest reading.** The quoted values are lower bounds on single-photon loss, of the same order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** Longer averaging to reach ⟨n⟩ ≈ 1, or a fit of the TLS power model.
- **Summary:** Loss is still rising at the lowest power, so single-photon values may be higher.

### B-04: high-power convergence, hBN or not

**Claim (verbatim).** "For ⟨n⟩ > 104 , δi converges for the majority of resonators to a similar trend, regardless of the presence of hBN, consistent with TLS saturation." (Sec. III.A, p. 4)

**Internal evidence.** Six hBN and most control curves approach 5e-7 to 7e-7 only above ⟨n⟩ ≈ 1e5; at 1e4 the full set still spans 2e-7 to 6e-6. Two hBN resonators do not converge: R3 stays near 5e-6 and R6 near 1.65e-6 up to 1e6. No control resonator stays high; control R4 and R5 instead fall below the common trend. For R3 the lowest-power δi, 9.1e-6, also exceeds its temperature-sweep FδTLS of about 5.7e-6 (Fig. 4c, error bar up to 6.7e-6), the ceiling for TLS loss, so about 3.4e-6 or more of its loss is not TLS loss.

**Literature.** Loss that does not saturate with power is treated as a separate channel from TLS loss [C-001].

**Alternatives.** Quasiparticles, radiation, package modes, a local defect or a fit problem could give a power-independent floor; none is tested. The paper does not mention R3 or R6, but says convergence holds for the majority of resonators (Sec. III.A, p. 4). Without R3 and R6 the hBN median is still about 4.3e-6 against 1.7e-6, and without R3 the median FδTLS is 5.35e-6 against 3.43e-6, so no headline conclusion depends on them.

**Standard practice.** Separate TLS from residual loss before comparing materials (P-16).

**Strongest reading.** Most resonators on both chips tend to a common value at very high power; two of eight hBN resonators retain a large power-independent loss.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Fig. 4c
- **Would settle it:** Per-resonator fits of FδTLS, nc, β and a constant term, and inspection of hBN R3 and R6.
- **Summary:** The claim allows exceptions, but both high-loss ones are on the hBN chip and go undiscussed.

### B-05: no correlation of loss with frequency

**Claim (verbatim).** "Across each of the control and hBN chips, δi is not found to correlate with fR" (Sec. III.A, p. 4)

**Internal evidence.** Recomputed Pearson r between lowest-power δi and fR: hBN 0.29 with all eight, 0.91 without R3; control −0.17.

**Literature.** None needed.

**Alternatives.** Removing R3 is a choice made after seeing the data, justified only by its different power dependence (B-04). Frequency is also resonator position.

**Standard practice.** State the test used and the role of outliers (P-13).

**Strongest reading.** With all resonators included no significant linear correlation is seen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Table I
- **Would settle it:** A second hBN chip with permuted resonator positions.
- **Summary:** On the hBN chip the answer depends entirely on one outlier.

### B-06: spread from hBN defects

**Claim (verbatim).** "A possible explanation for the larger spread in δiLP on the hBN chip is the distribution of crystalline defects in the hBN thin film" (Sec. III.A, p. 4)

**Internal evidence.** No structural data tie any resonator to defects. The larger hBN σ comes from R3: without it σ/median is 0.16, below the control value of 0.30. In the temperature sweep hBN has the smaller spread (σ 3.9e-7 against 6.1e-7).

**Literature.** None cited.

**Alternatives.** One faulty resonator, fabrication residue, or the same chip-scale variation the control shows.

**Standard practice.** Location-resolved characterization before attributing spread to the film (P-7).

**Strongest reading.** A hypothesis not yet tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4c
- **Would settle it:** Microscopy of the film under the R3 trace.
- **Summary:** No evidence is offered and the spread is mostly one resonator.

### B-07: control on par with state of the art

**Check.** The control median of 1.65e-6 lies within the cited range and near the 1.2e-6 median for this mask on silicon [C-006], although that work also reports 0.48e-6 for another treatment. The paper states that geometry, substrate and process differ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Within a factor of a few of published values, with stated caveats.

### B-08: hBN loss near the literature range

**Check.** 4.5e-6 is 1.5 times the top of the quoted (0.1–3)e-6 range, which is the same order of magnitude as claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Literally true as worded.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
