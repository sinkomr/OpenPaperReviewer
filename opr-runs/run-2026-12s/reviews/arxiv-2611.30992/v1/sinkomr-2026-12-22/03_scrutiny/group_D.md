# Group D: Spin-wave analysis

### D-01: Zeeman frequency locks the axis in every grain

**Claim (verbatim).** "the Zeeman frequency, here two to four times the exchange-enhanced gap, which locks the precession axis to the field in every grain" (Abstract; §5.2; §7)

**Internal evidence.** γB ≈ 160-205 GHz over 5.5-7 T against ∆(10 K) of about 50 GHz (scaling) or 81 ± 3 GHz (closed form), so the ratio is 2 to 4; at 5 T with 81 GHz it is 1.8, a rounding-level point. The paper's model takes the in-plane field as uniform along the helix for tilted grains, and S5 says a two-sector alternative gives strongly elliptical precession and is not used.

**Literature.** Two observable modes for B ∥ c are calculated in [C-005] (abstract); [C-004] fits an exchange-and-anisotropy resonance model for B ⊥ c.

**Alternatives.** The concern is that the circular result could be produced by the uniform-field approximation. This review solved the linearized classical equations for the full helix (3 sublattices × 71 sites, one pitch, J = 56 K, J′ = 9.8 K, m(10 K) scaling, Δ0 = 101 and 160 GHz, B = 5.5 and 7 T, ⟨g⟩ = 2.11, 10 GHz linewidth, field at 11-90° to c). The dark/active ratio at the line was at most 0.005 at every angle (powder average at most 0.003), and the line lay at 213-215 GHz at 7 T for 101 GHz. At very low field the same code gives strongly elliptical modes, so it can produce a dark channel. This is a calculation of this review, not a published result; it has no quantum or damping corrections.

**Standard practice.** The model should be validated for all orientations (P-15); the check above does so within classical theory. Experimentally the data alone allow a grain-locked part of up to 25-45% (C-05), so 'every grain' rests on theory.

**Strongest reading.** In the model class used, and in a full-helix version of it, every grain precesses almost circularly about B at these fields.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §5.2; S2; C-005
- **Summary:** The attribution holds in an independent full-helix calculation; 'every grain' is theoretical.

### D-02: Dark fraction below 0.6% in the model

**Check.** S2 and S5 give the numbers. The review's full-helix classical calculation gives dark/active ≤ 0.5% at the line for Δ0 = 101 and 160 GHz at 5.5 and 7 T; Integrated over 105-400 GHz its powder ratio is below 0.4% in magnitude. 4.5 T and other ground-state choices were not repeated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §5.2; S2
- **Summary:** Reproduced for a subset of the grid without the uniform-field approximation.

### D-03: DM-only gap

**Check.** Recomputed Eq. (3): ∆DM = 56(sec 5.1° − 1) = 0.222 K, J(1 − cos q) = 0.222 K, 1.5·√(9.8 × 0.444) = 3.13 K = 65.2 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (3); S1
- **Summary:** Arithmetic confirms 65-66 GHz.

### D-04: Anisotropy from the single-crystal gap

**Check.** Recomputed: Δ0 = 101 GHz needs K + J(1 − cos q) = (4.85 K/1.5)²/9.8 = 1.06 K, so d ≈ 0.62 K. The 0.48 K attributed to Tanaka et al. is not in the abstract read [C-005] and was not verified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (3); S1
- **Summary:** The d value recomputes; the comparison value is unverified.

### D-05: DM-only gap excluded for two ground states

**Claim (verbatim).** "excludes DM alone for the first two (∆χ2 = 90 and 39) but not for the Y/V states" (§5.3, p. 5, Fig. 3c)

**Internal evidence.** Tables S1 and S2: Δχ² = 90 and 39 (a = 0, family average) and about 4 (Y/V), all at ⟨g⟩ = 2.26 free.

**Literature.** Palme's 98.5 GHz, well above the DM value, points the same way but was not opened [C-008].

**Alternatives.** The exclusion is conditional on a model that needs g 7% above EPR and misses the field sweeps by 7-15 GHz at low field (p. 5). χ² differences within a misspecified model do not carry their nominal significance. With the EPR g the 2.67 K line gives 98-125 GHz, also above 66 GHz.

**Standard practice.** Robustness was tested against T scaling and referencing (Table S2), not against the model misfit (P-2).

**Strongest reading.** Both readings of the line prefer a gap above the DM-only value for a = 0 and the family average; the quoted Δχ² are not reliable significances.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables S1, S2; §5.3, p. 5
- **Would settle it:** A model that fits field sweeps and temperature dependence with one g.
- **Summary:** The exclusion is in the right direction but its statistical weight depends on a model that misfits other data.

### D-06: Why the fits need g = 2.26

**Check.** Table S3 and p. 12: at 10.5 K the calculated line lies within 4 GHz of free spin for any gap and 13-16 GHz below the data with the EPR g, so only a larger g reaches it. 2.26/2.113 = 1.07. The EPR study cited for g was done at 120-560 K [C-006]. The cause of the offset is not identified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §5.3; Table S3; C-006
- **Summary:** The stated reason follows from the model's construction.

### D-07: Single-crystal gap within the two readings

**Check.** 98.5-104 GHz lies inside 70-125 GHz, and the paper states the powder does not fix the gap. The 98.5 GHz value rests on a source not opened here [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §5.3; Table S2
- **Summary:** The stated non-determination is correct.

### D-08: Gap values in the conclusion

**Claim (verbatim).** "The 7 T line gives a gap of 70–91 GHz, depending on the ground state, if one g, 7% above EPR, holds from 2.67 K to TN , and 98–125 GHz with the EPR g at 2.67 K." (§7, p. 5)

**Internal evidence.** Table S1 gives 91.1, 79.1, 70.5 GHz with g = 2.26; Table S2 gives 125, 109, 98 GHz from the single 2.67 K point with EPR g. Neither describes all data: the first misses field sweeps by 7-15 GHz at 4-4.5 T, the second falls 4-14 GHz below the 8-10.5 K points.

**Literature.** The g tensor comes from [37]; only its abstract was read [C-006].

**Alternatives.** Field dependence of TN, the nearby incommensurate phase, the mean-field exponent (β = 1/4 used; the cited neutron study [35] reports 0.358 [C-007]) and the unexplained offset from free spin each affect the values; Table S2 shows β = 0.35 lowers them by about 3 GHz.

**Standard practice.** Values conditional on a model should carry the misfit (P-2, P-7). §7 states the g condition but not that each reading fails part of the data. Not flagged headline: the abstract does not use it.

**Strongest reading.** The 7 T data suggest a gap between roughly 70 and 125 GHz under mean-field scaling, a model that does not reproduce all the measurements.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §5.3, p. 5; Tables S1, S2
- **Would settle it:** Zero-field or lower-frequency measurement of the gap on the same powder.
- **Summary:** Both readings are conditional and each misses part of the data.

### D-09: Flattening near TN favours the EPR reading

**Claim (verbatim).** "near TN , where TN depends on field and a further incommensurate phase appears [55, 56], the gap does not collapse as the scaling assumes, which favors the EPR reading" (§5.3, p. 5)

**Internal evidence.** The closed-form intercepts (95 to 68 GHz over 8-10.5 K, Table S4) fall less than the scaling. But the intercept and g are correlated: the sweeps give g near 2.11 only through the straight-line fit, while the paramagnetic line just above TN needs g_eff = 2.26.

**Literature.** Known field dependence of TN and the incommensurate phase near TN could flatten ∆(T).

**Alternatives.** The same offset from the free-spin value persists above TN (222 GHz at 11 K against 207 GHz), where no ordered-state gap exists. Read as an intercept it would be about 80 GHz; so part of the fitted 'gap' near TN may be whatever produces this offset (speculative: short-range correlations are one candidate).

**Standard practice.** Needs a model for the region near and above TN (P-5).

**Strongest reading.** The sweeps do not follow mean-field scaling; this does not by itself select the EPR reading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §5.3; §6; Table S4
- **Would settle it:** Field sweeps far below TN (2 K), where the two readings differ by 14-17 GHz at 4 T.
- **Summary:** The misfit is shown; the preference for the EPR reading is weak.

## Group D summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: D-08 marked not headline
