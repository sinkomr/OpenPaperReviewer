# Phase 3: Group D — Specific heat

Passages re-read: p. 6–7, Fig. 4 (viewed at 220 dpi), Methods p. 17–18.

### D-01: Field-suppressed Cp anomaly at ~18 K

**Claim (verbatim).** "the unprocessed zero-H data of Cp(T)/T unambiguously reveal an anomaly at approximately 18 K, which shifts to lower T and is suppressed with increasing magnetic fields." (p. 7)

**Internal evidence.** Fig. 4a (raw Cp/T, offset curves) shows at 0 T a step with its top near 16–17 K and onset near 18 K, clearly above the smooth background; at 7 T a weaker feature at lower T; at 14 T none is visible. Fig. 4b shows the same in Cp. The anomaly is seen in unprocessed data (P-14 complies). Addenda handling, coupling parameter and sample share of the total signal are not stated (P-29–P-31); with a 13 mg oxide pellet the sample dominates the addenda at 10–20 K in standard relaxation calorimeters, so this omission does not threaten the observation.

**Literature.** Not needed.

**Alternatives.** A magnetic or structural transition of an impurity phase at the same temperature would not be suppressed by 14 T in this way while sharing the resistive and diamagnetic Tc; the coincidence with B-05 and C-01 and the field dependence identify it as the superconducting transition.

**Standard practice.** CL-SUPERCONDUCTIVITY 3 (P-25): a thermodynamic signature at the resistive Tc is present.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a, b

### D-02: Cp anomaly as "compelling thermodynamic evidence that La6Ni5O12 is a bulk nickelate superconductor"

**Claim (verbatim).** "the occurrence of such a superconductivity-induced jump anomaly in Cp represents compelling thermodynamic evidence that La6Ni5O12 is a bulk nickelate superconductor." (p. 7)

**Internal evidence.** The anomaly (D-01) shows that a volume fraction large enough to give a resolvable jump superconducts; the paper's own analysis puts it at ~25% (D-04). The pellet is pressed from reduced powder, which by Fig. 1g contains a partially reduced La6Ni5O16-δ phase in an amount that is not given (A-04), and whose average oxygen content (12.7, A-06) is well above O12. The 310 °C material (average O 13.1) superconducts with the same onset (B-02, C-10 via ED Fig. 7). Nothing shows that the superconducting 25% is the stoichiometric T′ phase rather than a partially reduced phase, intermediate-oxygen regions or the interface between them (P-28).

**Literature.** Not needed for the verdict.

**Alternatives.** (i) Superconductivity in stoichiometric La6Ni5O12 with 75% of the material non-superconducting for extrinsic reasons (the paper's reading); (ii) superconductivity in an oxygen-intermediate variant of the n = 5 phase; (iii) superconductivity in a minority phase. Only (iii) with a tiny phase is excluded, by the size of the anomaly.

**Standard practice.** CL-SUPERCONDUCTIVITY 6 asks that the claimed phase be shown to carry the superconductivity, by quantifying phase purity and comparing.

**Strongest reading.** A thermodynamic superconducting transition at ~17–18 K involving about a quarter of the electronic density of states occurs in reduced La6Ni5O16-derived material; this is bulk (not filamentary) superconductivity of a substantial fraction, but its assignment to the stoichiometric La6Ni5O12 phase is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 1g; p. 5 TGA
- **Would settle it:** quantitative phase analysis and oxygen content of the pellet used for Cp, combined with Cp (or corrected shielding) on samples with different fractions of the second phase, showing that the superconducting fraction tracks the T′ La6Ni5O12 fraction.

### D-03: Phonon background "validated" by the 14 T fit

**Claim (verbatim).** "Our background analysis is validated by the fact that a fit incorporating both Cph and a normal-state Ce(T) = γnT … satisfyingly traces the Cp(T) data taken at μ0H = 14 T where the jump anomaly is almost suppressed" (p. 7)

**Internal evidence.** The lattice term is a single βT³ fitted with γn to the 14 T data between 14 and 20 K (Fig. 4b caption), and the curve then follows the 0 T data from Tc to 25 K. Recomputed Debye temperature from β = 1.260 mJ mol⁻¹ K⁻⁴ with 23 atoms per formula unit: θD = (12π⁴·23·R/5β)^(1/3) = (12 × 97.41 × 23 × 8.314 / (5 × 1.260×10⁻³))^(1/3) ≈ 329 K. The fit window is therefore at T ≈ θD/23 to θD/16, where a pure T³ law usually no longer describes the lattice heat capacity of a complex oxide, and γn and β are strongly correlated over a 6 K window (P-65). The quoted ±0.9 mJ mol⁻¹ K⁻² is the statistical error of this one model; no alternative lattice model (T⁵ term, Einstein modes, or a non-superconducting reference compound) or window is tried (P-15, P-32). Agreement with the 0 T data from 18 to 25 K tests the curve only over 7 K above Tc. Methods says the fit "was performed for both the zero-H and the 14 T data", the caption that it was fitted to the 14 T data; these are compatible but leave unclear which data fixed the parameters.

**Alternatives.** A lattice model with an extra term could fit the same 14–25 K data with a different γn; because the superconducting fraction is 1 − γ0/γn, this changes the fraction directly (D-04).

**Standard practice.** T-SPECIFIC-HEAT 7 asks over what range each term was fitted and how much the electronic terms change with that choice; not answered.

**Strongest reading.** A γT + βT³ form describes the normal-state data between ~14 and 25 K; the uniqueness of γn = 86.6 mJ mol⁻¹ K⁻² is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Methods p. 17–18
- **Would settle it:** γn and the fraction obtained with alternative lattice models and fit windows, or a measurement to fields high enough to suppress superconductivity down to 2 K.

### D-04: γ0/γn ≈ 75%, superconducting fraction ≈ 25%

**Claim (verbatim).** "γ0 contributes to approximately 75% of the normal-state γn estimated for T > Tc. This implies a molar fraction of ≈ 25% of the superconducting composition in our polycrystalline La6Ni5O12 sample" (p. 7)

**Internal evidence.** Recomputed: γ0 = 0.75 × 86.6 ≈ 65 mJ mol⁻¹ K⁻²; the raw 0 T Cp/T at 2 K in Fig. 4a is ≈ 0.07 J mol⁻¹ K⁻², and the lattice term there is only βT² ≈ 0.005 J mol⁻¹ K⁻², so γ0 ≈ 65 is fixed by the raw data independently of the phonon model. The fraction therefore depends almost entirely on γn (D-03): γn = 75 or 100 mJ mol⁻¹ K⁻² would give ~13% or ~35%. The conversion assumes that the superconducting and normal parts have the same γ per mole and that all of γ0 comes from non-superconducting material; residual states from pair breaking or nodes in the superconducting part would make the true fraction larger. The Methods note that the molar normalization "may be subject to a certain degree of uncertainty". No uncertainty is given for the 25%.

**Literature.** The α-model treatment follows [37], [38] (C-008).

**Alternatives.** As above; the fraction is model-dependent but of order tens of percent under any reasonable γn.

**Standard practice.** T-SPECIFIC-HEAT 8 (P-33): entropy balance is done (D-08); uncertainty propagation is missing (P-21).

**Strongest reading.** About a quarter (roughly 10–40% given the phonon-model uncertainty) of the electronic specific heat condenses at Tc.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 4a, c; Methods p. 18
- **Would settle it:** the fraction with an uncertainty that includes the lattice-model choice.

### D-05: Agreement with the shielding fraction

**Claim (verbatim).** "in agreement with the result of diamagnetic volume shielding fraction (Fig. 3a)." (p. 7)

**Internal evidence.** The 26% shielding was measured on seven single crystals and the 25% on a pressed polycrystalline pellet of reduced powder; they are different specimens. The 26% is not stated to be demagnetization-corrected and could be ~11–22% after correction (C-02); the 25% has an unquantified model uncertainty (D-04). A molar fraction of electronic states and a diamagnetic volume fraction are different quantities and need not agree.

**Strongest reading.** Both probes indicate a superconducting fraction of order tens of percent.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3a; Fig. 4c; Methods p. 17
- **Would settle it:** shielding and Cp measured on the same material, with demagnetization correction.

### D-06: α-model Tc = 17.5 K, Δ = 3.6 meV

**Claim (verbatim).** "A best fit to this model (solid line in Fig. 4c) gives a mean-field transition temperature Tc = 17.5 K and a superconducting gap Δ = 3.6 meV." (p. 7)

**Internal evidence.** Recomputed: kBTc = 0.08617 meV/K × 17.5 K = 1.508 meV; α = Δ/kBTc = 3.6/1.508 = 2.39, matching α = 2.4 in the caption. The fit in Fig. 4c follows the data from 2 to 16 K. The gap is fitted to a 25%-of-γ signal sitting on a 75% background, after a model-dependent phonon subtraction (D-03); the jump height of the fit (Ce/γnT from 1.0 to ~1.6) implies ΔC/γsTc ≈ 0.6/0.25 ≈ 2.4 per superconducting fraction, which is the size expected for α ≈ 2.4 and thus self-consistent. No uncertainty is quoted on Δ or α, and the correlation between α, γ0 and the fraction is not discussed (P-65).

**Literature.** The α-model is used as in [38] [C-008].

**Strongest reading.** Within a single-gap α-model and the chosen background, the data are described by Tc = 17.5 K and Δ ≈ 3.6 meV; the value of Δ is conditional on the background and fraction.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 4c; Methods p. 18; C-008
- **Would settle it:** Δ with an uncertainty from fits using alternative backgrounds and free fraction.

### D-07: 2Δ/kBTc = 4.8 implies strong coupling

**Claim (verbatim).** "which corresponds to 2Δ/kBTc = 4.8, a ratio apparently exceeding the weak-coupling BCS values (3.53). Hence, the superconductivity in La6Ni5O12 is more likely to be strong-coupling." (Methods p. 18)

**Internal evidence.** 2 × 3.6/1.508 = 4.77 (agrees). The ratio rests on D-06.

**Literature.** Johnston's review of the α-model lists "gap anisotropy and strong coupling" among the mechanisms that cause deviations from the BCS thermodynamics [C-008]. An α above 1.764 therefore does not by itself select strong coupling over an anisotropic or multigap state, and here α also depends on the background subtraction (D-03).

**Strongest reading.** The fitted α exceeds the BCS value, which is consistent with strong coupling or an anisotropic gap.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Methods p. 18; C-008
- **Would settle it:** low-temperature Cp below 2 K and in field (γ(H)) to test gap anisotropy, or a gap probe such as tunnelling.

### D-08: Entropy balance validates fraction and background

**Claim (verbatim).** "We further point out that our estimation of superconducting phase fraction (and the background subtraction) is validated by the analysis of entropy balance [39]." (Methods p. 18)

**Internal evidence.** Fig. 4c inset shows Ss(T) and Sn(T) meeting near 17.8 K, close to Tc = 17.5 K. This is a real consistency test: a badly wrong γn would generally spoil it. But it uses the same β and γn as the subtraction it is said to validate, and the Ss integral below 2 K comes from the α-model extrapolation; a different lattice model with a correspondingly different γn could also satisfy entropy balance. It confirms internal consistency, not uniqueness.

**Strongest reading.** The chosen background and fraction are thermodynamically self-consistent.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c inset; Methods p. 18
- **Would settle it:** the entropy balance repeated for alternative lattice models, showing that only γn near 86.6 satisfies it.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
