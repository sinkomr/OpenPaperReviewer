# Phase 3: Group D, anomalous Hall effect

### D-01: AHC value

**Claim (verbatim).** "including a significantly large intrinsic anomalous Hall conductivity of 504 S/cm" (Abstract; Fig. 4(e), 5(a))

**Internal evidence.** From Fig. 4(g) readings, σ = ρ_A/(ρ_A² + ρxx²) gives 344, 504 and 445 S/cm at 2, 200 and 350 K, matching the text. **Literature.** Of the same size as other ferromagnets cited. **Alternatives.** Geometry-factor error would scale the value; device dimensions are not given. The 20 K curve in the main panel of Fig. 4(d) saturates near 0.3 µΩ cm, about half the 0.6 of its inset and Fig. 4(g); Fig. 4(e) agrees with the latter. **Standard practice.** No uncertainty or replicate (P-6, P-13). **Strongest reading.** The value of the total AHC, as a single-film measurement. This claim judges the number only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(e), Fig. 5(a)
- **Summary:** The measured anomalous Hall conductivity peaks at 504 S/cm at 200 K; the word intrinsic is judged in D-02.

### D-02: intrinsic origin

**Claim (verbatim).** "the anomalous Hall effect in epitaxial Fe5Si3 thin films is predominantly of intrinsic origin, driven by Berry curvature physics with only minor extrinsic scattering contributions." (p. 14; Abstract; Conclusion)

**Internal evidence.** The fit gives β = 478 ± 17 S/cm; refitting the read points gives 478 with an intercept (the α′ term) of −0.07 µΩ cm, about −43 S/cm at 2 K. The measured 2 K value, 344 S/cm, is 134 S/cm (28 %) below β; the α′ term accounts for about a third of that and the rest is misfit. The fitted curve misses systematically (about +0.15 µΩ cm at 2 K, −0.25 at 200 K, +0.44 at 350 K): the two-term form makes σ rise monotonically with ρxx, while the measured σ falls above 200 K. 504 S/cm is a total, larger than β.

**Literature.** In the scaling of Tian, Ye and Jin, the coefficient of ρxx² in a temperature series at fixed residual resistivity is the intrinsic term, so reading β this way follows the source. The source supported that form with Fe films of several thicknesses, which showed phonon-induced extrinsic terms to be negligible there [C-008].

**Alternatives.** Phonon-induced extrinsic terms, temperature-dependent magnetization or band structure, a second conducting phase: not excluded.

**Standard practice.** A fit that describes the data, ideally tested with several thicknesses or disorder levels (P-17); the 100 nm film is not used.

**Strongest reading.** The AHE is mostly a ρxx²-like term at elevated T, consistent with an intrinsic-dominated AHE; its size as an intrinsic value is uncertain at the ±100 S/cm level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(g), Fig. 5(a); C-008
- **Would settle it:** Scaling with several thicknesses or disorder levels at fixed low temperature.
- **Summary:** A ρxx² term dominates at high temperature, but the two-term fit misses the data, so "only minor extrinsic" contributions and a definite intrinsic value are not shown.

### D-03: anomalous Hall angle

**Claim (verbatim).** "a high anomalous Hall angle of 5.5%" (Abstract; Fig. 5(a))

**Internal evidence.** 6.97/125 = 5.6 %. **Literature.** Ordinary for a ferromagnetic metal of this kind. **Alternatives.** Independent of sample cross-section. **Standard practice.** No uncertainty (P-6). **Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(d,f), Fig. 5(a)
- **Summary:** ρ_A/ρxx at 350 K is 5.6 %, agreeing with the stated value.

### D-04: agreement with DFT

**Claim (verbatim).** "which is in good agreement with DFT calculations." (Abstract; p. 14; Conclusion)

**Internal evidence.** DFT gives σ_zx = 333 S/cm at E_F with M ∥ [010]. The film normal is (112̄1), about 54° from c and, from the lattice geometry, about 66° from the lattice [010] direction (45° if the y axis of Ω_y, perpendicular to a, is meant). A hexagonal magnet's AHC depends on the direction of M, and only one component for one M direction is given. The computed value is 30 % below the "intrinsic" β = 478 and 34 % below 504; σ(E) swings between about 200 and 800 S/cm within 0.05 eV (Fig. 4(c)), so a match has little discriminating power. No σxx is computed, so the Hall angle cannot be compared.

**Literature.** Four in-plane domains [C-009 gives the same epitaxy] require an average over variants.

**Alternatives.** Agreement by coincidence of an oscillatory function with E_F uncertainty.

**Standard practice.** Compute the tensor for M along the measured normal and average over variants (P-18).

**Strongest reading.** Calculated and measured AHC are both a few hundred S/cm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, p. 11, Fig. 4(c); C-009
- **Would settle it:** σ(M ∥ film normal) averaged over the four variants, with an E_F sensitivity band.
- **Summary:** The calculation and measurement are of the same order, but the computed component is not shown to be the measured one, and no angle is computed.

### D-05: field dependence follows magnetization

**Claim (verbatim).** "initially rises in proportion to the magnetization and saturates around 1.2 T, consistent with the OOP magnetization behaviour." (p. 12)

**Internal evidence.** Read from the figures at 350 K, ρ_A(H)/ρ_A(sat) at 0.3, 0.6, 0.9 T = 0.37, 0.72, 0.95; M(H)/Ms at 0.3, 0.5, 1.0 T = 0.59, 0.77, 0.95 (±0.03). ρ_A is nearly linear to about 0.9 T, M rises steeply at low field. The two are not proportional. The 300 K curves differ likewise (0.34 against 0.59 at 0.3 T). See figures/hall_vs_M_350K.png.

**Literature.** No source needed.

**Alternatives.** A Hall device and magnetometry piece with different magnetic phases; a soft component that contributes to M but not to the Hall voltage; field misalignment.

**Standard practice.** Plot ρ_A against M on the same piece (P-14).

**Strongest reading.** Both saturate near 1 T. The sentence is a description; the paper's own decomposition on p. 15 treats the difference as a separate Hall term, and the saturated values used for the conductivity (p. 11) do not depend on it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. 4(d)
- **Would settle it:** M(H) and ρ_H(H) on the same piece, plotted against each other.
- **Summary:** At 0.3 T and 350 K, ρ_A is at 37 % of saturation while M is at 59 %.

### D-06: enhancement with temperature

**Claim (verbatim).** "Such an remarkable trend indicates the dominance of an intrinsic Berry curvature–driven mechanism, likely arising from temperature-induced shifts of the Fermi level across regions of large Berry curvature" (p. 12)

**Internal evidence.** ρ_A rises 13-fold while ρxx² rises 10-fold; most of the trend is ρ² scaling, which side jump and intrinsic terms both give.

**Literature.** Refs. [34] and [36] were not opened; they concern other compounds.

**Alternatives.** ρxx² scaling with constant σ: accounts for most of it.

**Standard practice.** A Fermi-shift claim needs carrier density or ARPES/Nernst data.

**Strongest reading.** The anomalous Hall resistivity increases with T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(f,g)
- **Would settle it:** Temperature-dependent R0 and σ(E, T) calculation.
- **Summary:** A rise of ρ_A with T follows from ρxx rising threefold and needs no Fermi-level shift.

### D-07: non-monotonic σ and M

**Claim (verbatim).** "exhibiting a nonmonotonic behaviour that clearly defies linear scaling with 𝑀 and further supports an intrinsic, Berry-curvature-driven origin." (p. 13)

**Internal evidence.** σ rises from 340 to 504 S/cm then falls to 440 while M falls.

**Literature.** In Mn5Ge3 films the intrinsic AHC depends linearly on M [C-007].

**Alternatives.** Competing extrinsic terms of opposite sign with different T dependence give a maximum; so does a change of band structure.

**Standard practice.** Separate terms before assigning (P-17).

**Strongest reading.** σ is non-monotonic in T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e); C-007
- **Would settle it:** Separated scattering terms as in D-02.
- **Summary:** Departure from scaling with M is not a signature of the intrinsic term; in Mn5Ge3 the intrinsic AHC scaled linearly with M.

### D-08: log-log slope

**Check.** ln(6.97/0.55)/ln(125/40) = 2.23. An exponent above 2 implies an additional term, here a negative offset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(g)
- **Would settle it:** Fit with uncertainty and stated field.
- **Summary:** The slope recomputes to 2.23, but an exponent above 2 means a pure quadratic law does not describe the data.

### D-09: TYJ coefficient share

**Check.** A least-squares fit of the read points gives 478 S/cm. 478/504 = 0.948, not 0.954.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(g)
- **Would settle it:** Correct the ratio.
- **Summary:** β reproduces, but 478/504 is 94.8 %.

### D-10: low-T agreement proves intrinsic

**Claim (verbatim).** "in excellent agreement with the low-temperature value, confirming the intrinsic origin of the low-T Hall response." (p. 14)

**Internal evidence.** At 2 K σ = 340 S/cm is compared with DFT's 333. The paper's scaling assigns 478 S/cm to the quadratic (intrinsic/side-jump) term, which would leave about −134 S/cm of other origin at 2 K. The authors answer on the same page that β is an effective coefficient including temperature effects, but then no decomposition gives an intrinsic low-temperature value.

**Literature.** No source needed.

**Alternatives.** Numerical coincidence of two values: if β is intrinsic, the low-T value is not purely intrinsic and DFT is 30 % low; if it is not, the TYJ analysis gives no intrinsic value to compare.

**Standard practice.** Consistent decomposition (P-17).

**Strongest reading.** The 2 K AHC is numerically close to the computed value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c), Fig. 4(g), p. 14
- **Would settle it:** A decomposition that gives one intrinsic value used in both places.
- **Summary:** A numerical match at 2 K cannot confirm intrinsic origin while the paper's own scaling gives a different quadratic coefficient, 478 S/cm, and no low-temperature decomposition.

### D-11: computed AHC against energy

**Check.** Read from Fig. 4(c): about 330 at 0, about 800 at 0.05 eV, about 1400 near −0.77 eV. The printed integral has (2π³) for (2π)³, a typographical matter. Calculation settings are in the SI.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Summary:** The plotted curve shows these values.

### D-12: thermal population of hotspots

**Check.** kT at 350 K is 30 meV; σ(E) could be convolved with −df/dE but is not, and magnetization and band changes enter too.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c,e)
- **Would settle it:** Compute σ(T) from σ(E) with the Fermi derivative.
- **Summary:** No finite-temperature integral is shown, and the measured AHC falls above 200 K.

### D-13: Hall factor peak

**Check.** Points: 0.073 at 200 K, 0.0745 at 300 K, 0.073 at 350 K. S_H is flat from 200 to 350 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(b)
- **Would settle it:** Correct the text.
- **Summary:** Fig. 5(b) has its largest value, about 0.0745 V⁻¹, at 300 K.

### D-14: nodal-line transport signature

**Claim (verbatim).** "AHA and SH provide a coherent and quantitative transport signature of the Weyl nodal line feature in Fe5Si3." (p. 14-15)

**Internal evidence.** AHA rises because ρ_A grows faster than ρxx; S_H varies by 50 %.

**Literature.** Intrinsic and side-jump AHE occur in any ferromagnetic metal.

**Alternatives.** Phonon scattering, magnetization, a second phase: not excluded.

**Standard practice.** A quantitative prediction of σ(T) from the nodal line would be needed.

**Strongest reading.** The data are compatible with a Berry-curvature contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** A predicted σ(T, M direction) that differs from that without the nodal line.
- **Summary:** These temperature dependences arise in ordinary ferromagnetic metals and no calculation links them to a nodal line.

### D-15: spin Hall conductivities

**Check.** No figure or method in the main text. The maxima are over energy, not values at E_F.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 12
- **Would settle it:** Supply Sec. S9.
- **Summary:** The calculation is only in supplementary material that was not available.

### D-16: observed spin Hall angle

**Check.** [C-009] screens materials from first principles; for Fe5Si3 on GaAs it lists an exchange-driven spin Hall angle of magnitude 0.15 from conductivity anisotropy, which needs no spin-orbit coupling. Nothing was observed or demonstrated, and it is a different mechanism from the intrinsic SHC. No citation is given at this sentence; [18] is cited for the same point on p. 3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-009; paper: p. 12
- **Would settle it:** Reword and cite as a prediction.
- **Summary:** The 0.15 is a theoretical estimate for an exchange-driven effect without spin-orbit coupling, not an observation.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 5 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05
- Registry changes made in this phase: none
