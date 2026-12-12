# Group B: Local moments, Kondo scale and zero-field state

Re-read before writing: Sec. II.a (pp. 2-3), Fig. 1(a)-(c) at 100 dpi, Supp. c-d, Figs. S2-S3.

### B-01: µeff = 2.56 µB, localized Ce3+

**Check.** Recomputed from the quoted Curie constant: µeff = (8 × 0.824)^½ = 2.567 µB; hard axis (8 × 0.81)^½ = 2.546 µB, both close to the free-ion 2.54 µB. Fig. 1(a) shows linear χ⁻¹ from 90 to 300 K. The fit range is stated (P-51 complies); χ0 and θp differ between axes as expected for CEF anisotropy.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Saturation near 0.8 µB/Ce above 4 T

**Check.** The Fig. 1(a) inset at 1.8 K reaches about 0.8 µB/Ce at 7 T with a continued slow rise, as the text notes. The free-spin estimate kB·1.8 K/(0.8 µB) = 1.8/(0.6717 × 0.8) = 3.35 T agrees with the quoted 3.3 T.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: CEF splitting about 200-300 K from the 100 K resistance maximum

**Claim (verbatim).** "This feature is attributed to the inelastic Kondo scattering from the excited CEF states [25, 26], indicating that the energy splitting of the first excited CEF state is about 200 - 300 K." (II.a, p. 3)

**Internal evidence.** Fig. 1(b) shows a weak maximum near 100 K (about 1% above the 45 K minimum on the normalized scale). The entropy reaching about Rln2 near 10 K and the deviation of χ⁻¹ from Curie-Weiss below 90 K are consistent with a well-separated ground doublet (splitting > 100 K, as the text also says).

**Literature.** [25] (Cornut-Coqblin) is the standard basis for such maxima; records match; not opened.

**Alternatives.** Phonon contribution and the Kondo minimum could shift a weak maximum; a quantitative splitting would need inelastic neutron scattering or a CEF fit to anisotropic χ(T).

**Standard practice.** The estimate is the usual rule-of-thumb reading; it is stated as approximate.

**Strongest reading.** As written: an approximate estimate consistent with the other data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Logarithmic increase from 45 K to 2 K

**Check.** Fig. 1(b) on a log-T axis shows an approximately straight rise of R_norm from about 1.00 at 45 K to about 1.18 at 2 K, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: No coherence drop at zero field; high residual value

**Claim (verbatim).** "Below 2 K, rather than showing the strong decrease typical of Kondo lattices, R(T) exhibits only a very weak maximum at about 1 K, then levels off at a high residual value, ρ0." (II.a, p. 3)

**Internal evidence.** Fig. 1(b) inset and the 0 T curve in Fig. 2(b) show a weak maximum near 0.7-1 K and a nearly flat R down to 20 mK (12.4-12.5 mΩ), with no strong decrease. The "high residual value" is high relative to room temperature: R(20 mK)/R(300 K) ≈ 1.19 from Fig. 1(b). The absolute resistivity is never given ("Because of the difficulty in evaluating the geometrical factor… R(T) is presented instead of ρ(T)").

**Literature.** Not needed for the observation.

**Alternatives.** Grain boundaries or cracks in an irregular sample of unknown provenance (crystal or polycrystal not stated) could add a large temperature-independent resistance and mask a coherence drop; this would not remove the observation but would change its meaning. Nothing excludes it, but the field-induced T² term (D-02) shows that a coherence-like decrease becomes visible on the same sample.

**Standard practice.** P-41 (resistivity conversion) departs; P-39 (which specimen) departs. The observation itself needs neither.

**Strongest reading.** As written, with "high" meaning high relative to the room-temperature resistance.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Kondo energy scale about 5 K from entropy

**Check.** The Fig. 1(c) inset shows S reaching (1/2)Rln2 = 2.88 J/mol K near 2.7 K; twice that is 5.4 K, "of the order of 5 K". The criterion is a standard estimate [27, 28]; [27] was reached only as metadata [C-004]. The entropy depends on the La-analogue phonon subtraction (Supp. d), whose uncertainty is not given; above about 20 K S rises past Rln2, so the subtraction is imperfect there, but the 2.7 K point lies where phonons are negligible.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: Local-moment system with dominant Kondo interaction TK ≃ 5 K

**Check.** Follows from B-01, B-04, B-06 and B-08 taken together; each is supported, and the combination is the standard heavy-fermion reading. The AFM order at 0.45 K (C-01) carries little entropy, consistent with a dominant Kondo scale.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-08: C/T rises nearly tenfold to about 2.2 J/molCe K² below T0

**Check.** Fig. S3(a) shows C/T ≈ 0.25-0.3 J/mol K² at 4 K and a flat ≈ 2.2 J/mol K² from 0.4 K down to about 30 mK at zero field; the factor is about 7-9, "nearly an order of magnitude". La2Rh3Ga5 gives 8.4 mJ/mol K², so the enhancement is electronic. Sample mass and addenda are not reported (P-44, P-45 not enough detail to tell), but the value is in the established heavy-fermion range.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-09: C/T ≃ T^−0.9 between 0.5 and 3 K suggests quantum-critical fluctuations

**Claim (verbatim).** "Indeed, in the range 3 K < T < 0.5 K, C/T follows quite nicely a power law C/T ≃ T−0.9, suggesting some quantum critical fluctuations [29]." (II.a, p. 3)

**Internal evidence.** Fig. S3(a) on log-log axes shows an approximately straight segment from about 0.5 to 3 K, a factor of six in temperature. No fit, uncertainty or fitting window is given (P-3, P-28 depart). The text inverts the range ("3 K < T < 0.5 K").

**Literature.** [29] reports NFL behaviour at an AFM QCP in another Ce compound (record checked, not opened); it does not bear on this compound's data.

**Alternatives.** The high-temperature tail of a single-ion Kondo specific heat with TK ≈ 5 K, a distribution of Kondo temperatures [C-007, which derives C/T ∝ ln(T0/T) from such a distribution], or the precursor of the order at 0.45 K can each give a rising C/T over less than a decade. None is tested.

**Standard practice.** A quantum-critical assignment normally follows the power law over a wider range and tracks it with a tuning parameter toward T = 0 (P-28).

**Strongest reading.** C/T rises approximately as T^−0.9 between 0.5 and 3 K; this is compatible with, but does not single out, quantum-critical fluctuations.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(a), II.a; C-007
- **Would settle it:** C/T(T) at fields around the suppression of order (0.2-1 T) showing a divergence that tracks a field-tuned critical point, with fitted exponents and ranges.

## Group B summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (E-05), B-05 (G-01), B-08 (E-04), B-09 (C-05)
- Registry changes made in this phase: none
