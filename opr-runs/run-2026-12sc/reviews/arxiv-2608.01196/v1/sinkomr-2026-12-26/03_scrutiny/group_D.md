# Group D: vortex transport mechanisms

### D-01: thermally activated creep with anisotropic Uact

**Claim (verbatim).** "In the high-T and low-B region, Josephson vortices exhibit thermally excited creep motions with anisotropic activation energy Uact ." (Abstract)

**Internal evidence.** Fig. 4a,b show nearly straight segments in log R against 1/T, and the slopes are about twice as large for the B films at low field. The fitted segments at low field lie near 1/T ≈ 0.35-0.5 K⁻¹ (2-3 K), close to Tc. Extrapolation shows the slope cannot be a temperature-independent barrier: on the lowest finite-field trace of B1, R ≈ 10 Ω at 1/T ≈ 0.38 K⁻¹ (read from Fig. 4b); with U/kB ≈ 66 K (5.7 meV) the prefactor R0 = R·exp(U/kBT) = 10 × e^25 ≈ 10^12 Ω, against RN ≈ 170 Ω. A barrier that falls as T approaches Tc, such as U0(1 − T/Tc), gives such a slope and prefactor, and then U at creep temperatures differs from the fitted value. Fit windows and uncertainties are not stated.

**Literature.** The Arrhenius treatment is standard; Tsen et al. [C-001] use it on a 2D crystal.

**Alternatives.** Fluctuation conductivity and vortex-antivortex physics near Tc produce activated-looking segments; different Tc2(B) in the two film sets changes the slopes at a given field.

**Standard practice.** State windows, allow U(T), compare films with matched Tc2 (P-5, P-3).

**Strongest reading.** The resistance has activated-like temperature dependence whose apparent slope is larger in the films probed along the steps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-c; C-001
- **Would settle it:** Same-film data in both directions, analysed with a stated U(T) model over a stated window.
- **Summary:** Activated-like behaviour is seen, but the slopes are apparent values from near Tc on different films.

### D-02: 3 meV and 6 meV

**Claim (verbatim).** See registry.

**Internal evidence.** Fig. 4c gives 2.6-3.1 meV for A at 0.01-0.02 T and 5.7-6.4 meV for B at 0.02-0.06 T (B1 falls to 5.2 meV at 0.06 T). The values agree with the text.

**Literature.** None needed.

**Alternatives.** See D-01: apparent slopes.

**Standard practice.** Uncertainties including the fit window (P-2).

**Strongest reading.** Those are the fitted apparent slopes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Fits with stated windows and intervals.
- **Summary:** Numbers match the plot but are apparent activation energies without stated windows.

### D-03: single-vortex regime from low density

**Claim (verbatim).** See registry.

**Internal evidence.** The "constant" range holds two or three fields per film. Intervortex spacing at 0.02-0.05 T is (Φ0/B)^1/2 ≈ 320-200 nm. In a one-atom film the screening length is far larger than this, so vortices interact over such distances.

**Literature.** None cited.

**Alternatives.** Fit-window effects near Tc can give flat values.

**Standard practice.** An estimate of interaction against pinning energy.

**Strongest reading.** Uact varies little at the lowest fields.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** A field-resolved estimate of the intervortex energy.
- **Summary:** Few points and no estimate show that interactions are negligible.

### D-04: core-energy difference 4.0 meV

**Claim (verbatim).** See registry.

**Internal evidence.** The arithmetic reproduces: ½ × 2.0×10²⁸ eV⁻¹m⁻³ × (4.7×10⁻⁴ eV)² × π(34 nm)² × 0.495 nm = 3.97 meV. But 2.0×10²⁸ eV⁻¹m⁻³ is the free-electron density of states of In counting both spins (n = 1.15×10²⁹ m⁻³, E_F = 8.6 eV, 3n/2E_F = 2.0×10²⁸). The BCS condensation energy density is ½N(0)Δ² with N(0) for one spin; this follows from γTc²/Hc(0)² = 0.168, since γ = (2π²/3)N(0)kB². With N(0) = 1.0×10²⁸ the estimate is 2.0 meV. Band-mass enhancement raises it; using the measured gap (0.552 meV) instead of 1.76 kBTc multiplies it by 1.38.

The one-spin value of 2.0 meV still lies in the 2-4 meV range the paper compares it with, so the factor does not by itself remove that agreement.

**Literature.** [32] (book) not opened; the convention above is derived from textbook BCS relations.

**Alternatives.** Not applicable.

**Standard practice.** State the convention (P-7).

**Strongest reading.** A few meV, within a factor of two or so.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (4)
- **Would settle it:** A statement of the density-of-states convention and a recalculation.
- **Summary:** The formula appears to use the two-spin density of states where the one-spin value belongs, a factor of two.

### D-05: anisotropy of Uact due to core energy

**Claim (verbatim).** See registry.

**Internal evidence.** The support is that an estimate the paper calls imprecise in its prefactor (2-4 meV range, see D-04) resembles the difference of two apparent slopes (D-01) measured on different films.

**Literature.** [C-003] supports partial gap recovery in Josephson cores.

**Alternatives.** Different Tc2 or disorder in the two film sets; Josephson coupling energy and step roughness; constriction pinning (A-09). None is separated.

**Standard practice.** A variation that changes core energy alone, or a model for both barriers (P-3, P-4).

**Reply from the paper.** p. 6 calls the estimate rough and "qualitatively valid", and neither the abstract (p. 1) nor Sec. IV (p. 7) names a cause for the anisotropy of Uact. The sentence should be weakened to a possible contribution; the reported anisotropy (D-01) does not rest on it.

**Strongest reading.** A core-energy difference of the right order is a plausible contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C
- **Would settle it:** Same-film barriers in both directions as a function of miscut or step coupling.
- **Summary:** An order-of-magnitude match to apparent values from different films does not identify the mechanism.

### D-06: logarithmic field dependence

**Claim (verbatim).** See registry.

**Internal evidence.** The straight lines in Fig. 4c follow the data over about 0.02-0.05 T (A) and 0.06-0.16 T (B1); above that the points bend away from the lines (A at 0.06-0.09 T, B1 at 0.18-0.3 T), so "for B ≥" overstates the range. The second "Uact∥" evidently means Uact⊥. B0 is an extrapolation. The paper itself says the collective-pinning derivation may not apply.

**Literature.** The same form is used by Tsen et al. [C-001].

**Alternatives.** Other decreasing functions over less than a decade.

**Standard practice.** State fit range and intervals (P-5).

**Strongest reading.** A logarithm describes a limited intermediate field range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Residuals over a stated range.
- **Summary:** The logarithm fits an intermediate range, not all fields above the stated bounds.

### D-07: one-dimensional pinning-free flow at 0.10-0.20 T

**Claim (verbatim).** "A further increase in B suppresses Uact toward zero anisotropically, resulting in one-dimensional pinning-free vortex flow at 0.10 ≲ B ≲ 0.20 T." (Abstract)

**Internal evidence.** Uact of the A films is near zero from about 0.10 T while that of the B films is still finite (Fig. 4c): this part stands as a contrast between the film sets. "Pinning-free flow" is not shown. R∥(Tmin) reaches RN at 0.14 T and stays there, and Fig. 3a shows no temperature dependence at 0.14-0.16 T, which is what a film that is simply normal would give. The upper end of the window is B1's: B2 already has R⊥ ≈ 0.37 RN at 0.18 T and 0.75 RN at 0.20 T.

**Literature.** Free flux flow gives R ≈ RN B/Bc2 [C-001]; see D-08.

**Alternatives.** Suppressed superconductivity in the A films at 0.14 T and above; step junctions decoupled by field.

**Standard practice.** Flux-flow magnitude and linearity test, current-voltage curves, same-film comparison (P-9, P-11).

**Strongest reading.** Between about 0.10 and 0.16-0.20 T the films probed across steps are resistive without a measurable barrier while those probed along steps retain one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 4c, 4f; C-001
- **Would settle it:** Same-film measurement showing R = c·RN·B/Bc2 along one direction with R ≪ RN along the other.
- **Summary:** A barrier contrast is seen; pinning-free one-dimensional flow is not demonstrated.

### D-08: field dependence indicates pinning-free flow

**Claim (verbatim).** See registry.

**Internal evidence.** Fig. 4f: zero up to a threshold, then a steep rise. Slopes of R/RN against B: A about (0.90 − 0.155)/0.04 T ≈ 19 T⁻¹; B1 about (0.86 − 0.08)/0.08 T ≈ 10 T⁻¹; B2 about (0.94 − 0.07)/0.06 T ≈ 15 T⁻¹. Free flux flow has R/RN ≈ B/Bc2 through the origin, slope 1/0.28 T ≈ 3.6 T⁻¹. The measured slopes are 3-5 times steeper and do not extrapolate to zero.

**Literature.** Tsen et al. [C-001] describe unhindered flux flow as R ∼ RN H/Hc2 and read steeper power laws above a threshold as a different (quantum metal) regime. Bardeen-Stephen [47] was not opened.

**Alternatives.** Depinning with a field-dependent pinned fraction; percolation of weak links; quantum-metal scaling R ∝ (B − Bc0)^p. A Josephson-junction array need not follow the Bardeen-Stephen magnitude, which is why this is not marked Contradicted.

**Standard practice.** Compare slope and intercept with RN/Bc2 (P-9).

**Strongest reading.** Resistance rises steeply above a threshold field and saturates at RN.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f; C-001
- **Would settle it:** Current-voltage curves showing no depinning current, and a flux-flow magnitude consistent with a stated Josephson-vortex model.
- **Summary:** A threshold followed by a steep rise is not the signature of free flux flow.

### D-09: quantum tunneling at the lowest temperatures

**Claim (verbatim).** "At the lowest temperatures, the vortex motion is governed by quantum tunneling." (Abstract)

**Internal evidence.** Fig. 4a,b show resistance levelling off at low T at intermediate fields. Temperature independence is the only test. Bias current, linearity, filtering and electron thermometry are not stated in the main text; the Methods supplement was not available.

**Literature.** Tamir et al. [C-002] show that such saturation in a:InO and 2H-NbSe2 films is removed by low-pass filtering, or produced by excess current. Kapitulnik et al. [C-006] state that for saturation at low temperature it is essential to show it is intrinsic. Neither shows that the present data are heated.

**Alternatives.** Electrons warmer than the thermometer (noise or current heating); inhomogeneous weak-link dissipation; classical processes.

**Standard practice.** Current independence in the ohmic range, filtering, electron-temperature checks (P-10).

**Strongest reading.** The measured resistance becomes nearly temperature independent at the lowest thermometer temperatures, as quantum creep would give.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; C-002; C-006
- **Would settle it:** Repeat with filtered lines and several bias currents, with the saturation level unchanged.
- **Summary:** Saturation is observed; intrinsic quantum tunneling as its cause is not tested.

### D-10: anisotropic anomalous metal

**Claim (verbatim).** See registry.

**Internal evidence.** Rests on the saturation of D-09 and on comparing films.

**Literature.** [C-006] requires intrinsic origin to be established; [C-002] shows an extrinsic route.

**Alternatives.** As D-09.

**Standard practice.** As P-10.

**Reply from the paper.** p. 6 words this as a suggestion that such a state "can exist", and neither the abstract nor the findings listed in Sec. IV assert an anomalous metal. The missing controls matter for the headline tunneling claim (D-09); for this sentence a caveat is enough.

**Strongest reading.** The data are a reason to look for such a state with filtered measurements.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C; C-002; C-006
- **Would settle it:** The controls of D-09 on one film in both directions.
- **Summary:** A new metallic state needs saturation shown to be intrinsic.

### D-11: Fig. 4c caption sample labels

**Claim (verbatim).** See registry.

**Internal evidence.** The legend of Fig. 4c and the text (p. 6) give A1/A2 as parallel and B1/B2 as perpendicular; the caption gives A1/B1 and A2/B2.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Consistency (P-7).

**Strongest reading.** The text and legend are correct.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4c legend; Sec. III C
- **Would settle it:** Correct the caption.
- **Summary:** The caption's sample grouping disagrees with the legend and text.

## Group D summary

- Verdicts: 0 Supported, 6 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-07, D-09
- Registry changes made in this phase: none
