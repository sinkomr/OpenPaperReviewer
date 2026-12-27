# Group C: Static linewidth and packing

### C-01: Λ rises as Mn falls

**Claim (verbatim).** "The linewidth at the low-temperature limit (Λ = Λeff(T → 0)) exhibits a remarkable increase with decreasing Mn" (Introduction; also abstract)

**Internal evidence.** Fig. 4a: 0.80±0.10 (0.45k), 0.60±0.16 (1.9k), 0.76±0.09 (32.5k), 0.47±0.01 (3.3M). The order is not monotonic. The three shorter samples agree with each other within errors; the trend is carried by the 3.3M sample. A weighted refit of Eq. 18 without it gives β = 0.005±0.05 (`05_methods.md`, Topic 4). Only 0.45k shows a measured plateau (100–150 K); for the others the lowest points are at 90–100 K, and for 2k the 100 K point (0.63) lies above the fitted plateau (0.60).

**Literature.** None cited.

**Alternatives.** Vinyl content (8–15 %), cis/trans ratio, end groups, supplier, sample cell (liquid or solid) and which spectrometer was used all change along the series. None is controlled.

**Standard practice.** Several samples per Mn region with matched microstructure; a measured plateau (P-14, P-15).

**Strongest reading.** At about 90–100 K the 3.3M sample has a smaller width than the other three.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 4a, Table I
- **Would settle it:** measurements to about 20–50 K on these and two or three intermediate Mn samples of matched microstructure.
- **Summary:** Only the 3.3M sample stands apart; the other three show no ordered trend.

### C-02: Packing density

**Claim (verbatim).** "providing direct microscopic evidence for an increased spatial density of surrounding proton nuclear moments due to the enhanced local packing density in shorter chain systems" (Abstract)

**Internal evidence.** The evidence is Λ alone; no density, scattering or NMR second-moment measurement is shown. The paper's explanation is that chains longer than Me ≈ 2 kDa entangle and leave voids, while shorter ones pack tightly (p.6). The 32.5k sample is about 16 times Me, yet has Λ = 0.76, like the 0.45k oligomer and unlike the 3.3M sample. The paper also states that short chains have more chain-end free volume (vf ∝ 1/Mn), which lowers bulk density; from its own θ ≈ 4 Å³ and ρ = 0.95 g/cm³, two ends add about 8 Å³ to a 450 Da molecule of about 790 Å³, about 1 % lower density. Scaling every inter-chain distance by the 0.83 of C-03 would instead raise the density by (1/0.83)³ ≈ 1.75. The paper speaks of local packing and does not say which distances shrink.

**Literature.** None cited for denser local packing in oligomers.

**Alternatives.** Composition and end groups (more protons near Mu⁺, for example Mu added to a vinyl =CH2 has two geminal protons); residual motion or an unreached plateau in the long chain; spectrometer or background differences. None is excluded.

**Standard practice.** A structural measurement, or a second-moment calculation on simulated packings for the actual microstructures (P-6, P-9, P-17).

**Strongest reading.** The static width differs between the 3.3M sample and the others; its cause is open. Narrower statements about packing do not follow from the data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Sec. V pp.6–7, Table I
- **Would settle it:** density and X-ray or neutron structure-factor data on the same samples, plus Van Vleck sums over simulated melts with these microstructures.
- **Summary:** A linewidth alone cannot fix packing, and the 33k value contradicts the entanglement explanation offered.

### C-03: Inter-chain distance ratio

**Claim (verbatim).** "the average |rj,inter| is reduced by a factor (0.45/0.8)^1/3 ≈ 0.83 as polymer chain length is reduced" (Sec. V)

**Internal evidence.** Eq. 14 puts Λ² ∝ Σ|r|⁻⁶, while the text says Λinter ∝ Σ|r|⁻³. The ratio uses total Λ, although Eq. 14 says intra-chain width adds in quadrature. With the paper's numbers: Λinter = √(0.45² − 0.196²) = 0.405 and √(0.80² − 0.196²) = 0.776 MHz, so the ratio would be (0.405/0.776)^(1/3) = 0.81. A cube-root law holds only if all distances scale together at fixed proton number; if only the nearest few change, the r⁻⁶ weighting gives a different distance change.

**Literature.** Second-moment method: C-007 (abstract).

**Alternatives.** A change in the number of near protons at fixed distance.

**Standard practice.** A stated structural model (P-12, P-17).

**Strongest reading.** If the whole difference were a uniform rescaling, distances would differ by 17–20 %.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 14, Sec. V p.6; C-007
- **Would settle it:** a structural model giving Λ from coordinates.
- **Summary:** The scaling assumes a uniform compression that is not shown and omits the stated quadrature.

### C-04: Width exceeds intra-chain value

**Claim (verbatim).** "the experimental static linewidth in PBL at low temperatures (Λ ≥ 0.45 MHz) significantly exceeds Λintra, confirming that Mu+ directly senses inter-chain proton fields" (Sec. III)

**Internal evidence.** Λintra ≈ 0.196 MHz is given without a calculation. Mu⁺ added to a double bond leaves a proton on the same carbon at about 1.78 Å. For one spin-1/2 proton the powder-averaged static width is Δ = (μ0/4π) γμ γp ħ/(√2 r³) = 0.30 μs⁻¹ at 1.78 Å (0.29–0.32 for 1.75–1.80 Å), already above 0.196 before any other intra-chain proton. Adding four protons at 2.2–2.5 Å in quadrature gives roughly 0.4 μs⁻¹. The paper treats Λ as equivalent to the Gaussian Δ (p.4); if "MHz" or the Lorentzian convention differs from this, the factor is not stated.

**Literature.** C-007 (abstract) for the second-moment method.

**Alternatives.** The measured width may be largely intra-chain, with the Mn differences coming from microstructure.

**Standard practice.** Coordinates and sum shown (P-17).

**Strongest reading.** Some inter-chain contribution is certain on physical grounds; its share is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Eq. 14; C-007
- **Would settle it:** the Λintra calculation from the DFT Mu⁺ geometry, with the convention relating it to the Lorentzian Λ.
- **Summary:** The geminal proton alone appears to exceed the quoted intra-chain width.

### C-05: Endpoint widths

**Claim (verbatim).** "The static dipolar linewidth Λ at low temperature limit increases from 0.45 MHz in 3.3M PB to 0.80 MHz in 0.45k PB" (Sec. VI)

**Internal evidence.** Fig. 3b fit plateaus are 0.45 and 0.80; Fig. 4a plots 3.3M at 0.47±0.01, a small mismatch. The 0.5k points at 100–150 K are flat at 0.78–0.79, a measured plateau. The 3.3M plateau rests on one point at 90 K with the fit held flat below it.

**Literature.** Not applicable.

**Alternatives.** The 3.3M width could keep rising below 90 K.

**Standard practice.** Uncertainties and a measured plateau (P-3).

**Strongest reading.** Λeff is about 0.45 at 90 K in 3.3M and about 0.79 at 100–150 K in 0.45k.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 4a
- **Would settle it:** data below 90 K for PBL-P.
- **Summary:** The long-chain low-temperature limit is extrapolated from one point.

### C-06: Power law in Mn

**Claim (verbatim).** "The dashed line in Fig. 4(a) is the result of curve fit using Eq. (18), which reasonably reproduces data with β = 0.07(1) > 0" (Sec. V)

**Internal evidence.** A weighted refit of Eq. 18 to the Fig. 4a values gives β = 0.070±0.017, χ² = 3.2 for two degrees of freedom. Without the 3.3M point, β = 0.005±0.05. The line misses the 2k point by about one error bar. Eq. 18 is called a consequence of a cage size ∝ Mn^β, but no derivation links cage size to Λ.

**Literature.** None.

**Alternatives.** A step between the 3.3M sample and the rest, with no power law.

**Standard practice.** More Mn values (P-4, P-14).

**Strongest reading.** The number is reproducible; the law is one of several descriptions of four scattered points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Eq. 18
- **Would settle it:** intermediate Mn samples between 33k and 3.3M.
- **Summary:** β is nonzero only because of the single 3.3M point.

### C-07: Excess free volume

**Claim (verbatim).** "the excess free volume estimated by Eq. (16) is markedly small … we obtain θ ≈ 4 Å3. This is one order of magnitude smaller than the value for polystyrene (≃ 45 Å3)" (Sec. V)

**Internal evidence.** θ = KΔα/(2ρNA) = 7000 × 6×10⁻⁴/(2 × 0.95 × 6.02×10²³) cm³ = 3.7 Å³, as stated; K = 7(2)×10³ gives about ±30 %. The polystyrene value has no citation at that point.

**Literature.** Simha–Boyer constant not checked (ref. [29] not opened).

**Alternatives.** Microstructure changes across the series affect Tg and hence K.

**Standard practice.** Uncertainty on θ and a source for the comparison (P-3).

**Strongest reading.** θ is a few Å³ under these assumptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 15, 16
- **Would settle it:** a cited polystyrene θ and Tg data at matched microstructure.
- **Summary:** Arithmetic checks; the comparison value is unsourced.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
