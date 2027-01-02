# Group C: Magnetization reconstruction and gap

### C-01: Forward reproduction validates the inversion

**Claim (verbatim).** "The resulting 𝐵𝑧𝑎𝑐 map (Fig. 3d) quantitatively reproduces the measured signal in Fig. 2i, demonstrating the accuracy of the inversion procedure." (p7; Fig. 3d)

**Internal evidence.** The network's loss is the difference between measured and forward-computed Bz (p. 30), so agreement of Fig. 3d with Fig. 2i is built in. Fig. 3d is also visibly smoother than Fig. 2i.

**Literature.** Dubois et al. introduce the untrained physics-informed approach the paper cites and test it on more than forward agreement [C-009].

**Alternatives.** Different magnetization maps can give nearly the same stray field at a ~200 nm standoff in their fine detail; regularization by the network architecture selects one. The authors could reply that the network returns a single-component map in a plane (p. 30), for which, if the component is out of plane, only the uniform mode is undetermined, so agreement in Bz does constrain averages over large areas. That limits the weight of this finding to the word 'accuracy' and to fine structure.

**Standard practice.** Test on synthetic maps with realistic noise, vary initialization and stopping epoch, and compare with a Fourier inversion (P-12).

**Strongest reading.** The reconstructed map is consistent with the measured field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; pp. 30-31; Fig. 3d; C-009
- **Would settle it:** Reconstruction of a synthetic phantom with the measured noise, with the spread over seeds.
- **Summary:** Reproducing the input is the quantity the network minimizes, so it cannot show accuracy.

### C-02: QAH gap Δ ≈ 1.2 meV

**Claim (verbatim).** "Averaging over the reconstructed map yields a QAH gap of Δ ≈ 1.2 meV (≈ 14 K)" (p7; Fig. 3b,c (abstract: 'reconstruct its local thermodynamic gap'))

**Internal evidence.** Δ = δM h/(5e) is exact if δM is the true step. 1.2 meV corresponds to δM = 0.23 µA (calculation: 5 x 3.874e-5 A/V x 1.2e-3 V). But Bz_ac is a first harmonic under modulation, not δM: for a sharp step of height δM at offset x from the centre of a modulation of amplitude A, the rms lock-in value is (sqrt2 δM/π) sqrt(1-(x/A)^2). The factor (about 2.2 or more), the offset, and the spread of local density (δn = 5.9e9 against n_ac = 3.45e9 cm^-2) set the result. None is described. The map used (Fig. 2i) was taken at n = -1.45e9 cm^-2.

**Literature.** The relation δM = C(e/h)Δ is the one the paper states (p. 6) and follows from the Streda relation.

**Alternatives.** The paper says a small density modulation measures the step 'with only weak dependence on the modulation amplitude' (p. 7). That holds at the centre of the modulation, where the first harmonic does not depend on A, but the factor √2/π must still be applied and no factor is stated. The conversion may have been applied but not written down; then the value stands with an unknown uncertainty.

**Standard practice.** State the conversion, amplitude, threshold, and an error budget including tip height (P-2, P-13).

**Strongest reading.** A map of the differential signal consistent with a gap of order 1 meV, well below the scHF 5.6 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6-7; Fig. 3b,c
- **Would settle it:** The conversion formula and an uncertainty on Δ, checked with a modulation-amplitude series.
- **Summary:** The step from a lock-in signal to an absolute δM is not given, and no uncertainty is quoted.

### C-03: Gap is rather uniform

**Claim (verbatim).** "The Δ(𝑥, 𝑦) map in Fig. 3c reveals that the QAH gap is rather uniform through the bulk of the sample." (p7; Fig. 3c)

**Internal evidence.** Fig. 3c is clipped at ±1 meV. Sampling pixel colours in the central 72% by 72% of the panel rendered at 300 dpi, about 40% (37-50% for colour tolerances of 6-30 of 255) sit at the limiting blue. Variation above 1 meV cannot be seen, and the flat dark area that suggests uniformity is partly the clipping. Fig. 3b is clipped likewise at ±0.2 µA.

**Literature.** Not applicable.

**Alternatives.** Real uniformity, or large variation hidden by clipping; the figure cannot separate them. The inference that the global width comes mainly from charge disorder (p. 7) also rests on the spatial evolution with n (Figs. 2g-l) and the near-static maps against D (ED Fig. 2; p. 6), so it does not depend on this map.

**Standard practice.** Plot the full range and give a histogram or standard deviation (P-6).

**Strongest reading.** Most of the bulk has a differential signal above the clipping level.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** Histogram of Δ(x,y) over the bulk with an unclipped colour scale.
- **Summary:** The colour scale saturates at 1 meV, below the quoted 1.2 meV mean, over much of the bulk.

### C-04: Gap compares well with Tc

**Check.** 1.2 meV / k_B = 13.9 K, a factor 1.6 above Tc = 8.5 K, with no uncertainty on either. Han et al. report a transport gap near 20 K in this system [C-001]. Only the order of magnitude agrees.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; Fig. 1f; C-001
- **Would settle it:** Uncertainties on Δ and a stated expectation for the ratio.
- **Summary:** 14 K against 8.5 K is agreement in order of magnitude only.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (for E-04)
- Registry changes made in this phase: none
