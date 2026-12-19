# Group D: Resistance extraction, vapor scattering, density and mobility

### D-01: Resistance from the in-phase response

**Claim (verbatim).** "we managed to extract the resistance of the electron system from its in-phase response" (Abstract; Sec. V, p. 6, Eq. 5, Fig. 5)

**Internal evidence.** Eq. (5), R = (omega C)^-1 sqrt(V0/Vx - 1), follows from the lumped model, Eq. (3). On helium the in-phase and phase-based R agree to about 14% (Fig. 2c, A-05). On neon the same model fails (C-01), so the two readings of R must disagree. Recomputed at the low-T end of the open-circle sample (Vx = 45, Vy = -5 µV, omega = 2 pi x 750 kHz, C = 0.42 pF): in-phase R = 1.09 MΩ; phase-based R = (Vy/Vx)/(omega C) = 0.11/1.98e-6 S = 56 kΩ, a factor 20 lower. At 20 K (R = 14 MΩ, Fig. 5) Eq. (3) predicts Vx = 0.33 µV and Vy = -9.2 µV; Fig. 4 shows |Vy| below about 0.5 µV where Vx is near 1 µV, a factor of 20 or more below. The signal near the origin shrinks in phase with the drive, which a growing series resistance does not do. The paper shows the phase-based R for helium only. At 20 K Vy is at the offset level of the cross-talk subtraction (the first points of the locus sit near Vy = -0.3 µV), so the phase-based R there is a bound (0.05 to 0.8 MΩ for Vy/Vx of 0.1 to 1.5), not a value. The paper concedes the difficulty ("Nevertheless, we can try to extract the resistance R", Sec. V, p. 6; "it is not clear if the electron response on solid neon can be satisfactorily described by conventional models and the values of ns and µ can be easily extracted", Sec. VI, p. 8), but the abstract and Sec. VI then state the resulting ns and mu as findings. What the data do support: Vx(T) is a measured, smooth function and the in-phase conversion gives an effective R(T) whose T-dependence has a definite form (D-02).

**Literature.** The method of reading R from phase and in-phase components is standard for helium [16, 17]; not demonstrated for solid substrates in anything opened here.

**Alternatives.** (1) The distributed response with a different pool size or non-uniform sheet (untested, C-02). (2) A temperature-dependent coupling or loss of electrons from the surface: both Vx and Vy then shrink together at constant phase, as seen. (3) A parallel leakage path. Nothing in the paper separates these from a dissipative sheet resistance.

**Standard practice.** Validate the extraction on the system measured, by frequency and amplitude dependence and by agreement of the phase and in-phase readings (P-12, P-23, P-24). None is shown for neon.

**Strongest reading.** Eq. (5) converts the in-phase signal to an effective resistance whose temperature dependence can be compared with theory; that effective R is not shown to be the sheet resistance, and the phase would give a value at least about 20 times smaller at both ends.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (5), Fig. 2(c), Fig. 4 and inset, pp. 4-6
- **Would settle it:** the neon response at two or more frequencies and drive amplitudes, with the phase-based R shown, or the full electrodynamic model fitted
- **Summary:** valid on helium; on neon the model fails and the phase-based R is at least about 20 times lower than the in-phase R.

### D-02: 16 to 20 K resistance follows vapor-atom scattering

**Claim (verbatim).** "In a high-temperature range between 16 and 20 K, the resistance behavior is found to agree very well with the vapor-atom scattering mechanism" (Abstract; Sec. V, p. 6, Fig. 5)

**Internal evidence.** Recomputed vapor quantities: from Eq. (6), P = 1.45, 3.87, 9.15, 19.6, 38.7 mbar at 16 to 20 K (stated: 1.5 to 39 mbar); with the stated A and b, mu_vapor = 205, 82, 37, 18, 9.6 m²/Vs (inverse 0.0049 to 0.104 Vs/m², the inset's range). Fig. 5 inset: R is linear in mu^-1 from 1 to 13 MΩ, with scatter of about ±2 MΩ above mu^-1 = 0.07 and a slope of about 1.1e8 Ω per (Vs/m²). The main panel's dashed curve follows the data from 17 to 20 K and lies below it by up to about 25% between 13 and 17 K. The test is of shape: one slope and one offset are fitted, and R - Rs spans a factor of about 40 in a window where nG changes by a factor of about 20. The fit range is not stated. The absolute scale is not a test, because ns is free (and comes out 166 times below screening, D-06).

**Literature.** The vapor-limited mobility formula is from Saitoh [25] (C-012, metadata) for helium; applied to neon with other parameters (D-09, D-10).

**Alternatives.** Any process with the activation energy of the sublimation pressure (about 220 K from the Antoine B) would give the same shape, for example a temperature-dependent loss of electrons or a change in coupling; with one fitted proportionality, the shape does not separate them from scattering by vapor atoms. The paper itself says a T-dependent surface contribution cannot be excluded up to 20 K (Sec. VI).

**Standard practice.** Test the mechanism by a second dependence, for example on electron density (bias) or on added gas (P-7, P-21). Not done.

**Strongest reading.** Between 16 and 20 K the effective R rises in proportion to the calculated neon vapor density to within the scatter (10 to 15%), as vapor-atom scattering would give.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 and inset, p. 7; Eqs. (6), (7)
- **Summary:** the shape of R(T) follows the calculated vapor density within about 15% over a factor of 20 in density; the absolute scale is not a test.

### D-03: Fit values Rs and ns/γ

**Check.** From the inset the slope is (13 - 1.2) MΩ / 0.105 Vs/m² = 1.1e8 Ω per (Vs/m²), so ns/gamma = 1/(e x slope) = 5.6e10 m^-2 (stated 5.6e10; computed 5.5e10) and the intercept is about 1.1 to 1.2 MΩ (stated 1.18). The numbers follow from the figure. No uncertainty, no fit range and no weighting are given, and the 10 to 16 K deviation (D-08) shows the model is not exact, so the quoted two-figure precision is not warranted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the fit values recompute from the inset; their uncertainty is not given.

### D-04: Mobility of 94 m²/Vs

**Claim (verbatim).** "we find the electron mobility corresponding to the resistance RS to be µ = γ /(ens RS ) = 94 m2 /Vs" (Abstract: "high electron mobility"; Sec. V, p. 7)

**Internal evidence.** Arithmetic: 1/(1.602e-19 x 5.6e10 x 1.18e6) = 94.5 m²/Vs. Because slope = gamma/(e ns), the mobility equals slope / Rs = 1.1e8 / 1.18e6 = 94: it does not depend on gamma, ns, C or V0 separately, only on the ratio of the plateau resistance to the vapor-scattering slope, so an error that rescales R by the same factor at all T cancels (changing C over 0.1 to 1 pF gives 90 to 150 m²/Vs, Phase 7 recomputation). What does not cancel: (a) the in-phase against phase mapping differs at the two ends (20 times at low T, 20 or more times at 20 K by D-01): with phase-based R the ratio R(20 K)/R_S is 1 to 14 instead of 12, giving mu between about 10 and 120 m²/Vs for the readings tried, because Vy at 20 K is at the offset level; the phase mapping is not a reliable alternative, but it shows that the in-phase value is not confirmed; (b) the vapor mobility itself, mu_vapor ∝ b/A (D-09): with the unverified gas-phase scattering length (about 0.2 a0, A about 1.7e-21 m²) mu would be about ten times larger, with the hydrogenic b a further factor up to 2 to 3 either way; (c) Matthiessen additivity and a T-independent Rs, whose failure the paper shows (10 to 16 K) and admits (Sec. VI: "can not be excluded even at high temperatures up to 20 K"). No uncertainty is given.

**Literature.** Compared with earlier values below 10 m²/Vs (D-05). Zhou et al. quote about 1e4 cm²/Vs (1 m²/Vs) for earlier neon work (C-001).

**Alternatives.** The plateau might not be roughness scattering at all (D-07), in which case the number has another meaning.

**Standard practice.** An uncertainty from the propagated assumptions; an independent mobility determination, for which the paper itself proposes magnetoresistance (P-4, P-12, P-14).

**Strongest reading.** Within the stated assumptions (in-phase extraction, vapor formula with the paper's A and b) the low-T mobility is of the order of 10² m²/Vs (roughly 50 to 150 for the C and b sensitivities computed); 94 is one value in a range the paper does not give, and an independent extraction could give a much lower one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Eq. (7), Fig. 5, pp. 6-7; Sec. VI p. 8
- **Would settle it:** an independent mobility (magnetoresistance, as the paper proposes) or the full model fitted at several frequencies
- **Summary:** 94 m²/Vs recomputes and is insensitive to overall scale, but depends on untested model structure and on A/b, with no uncertainty.

### D-05: "significantly larger than previously reported"

**Claim (verbatim).** "This mobility is significantly larger than previously reported." (Sec. V, p. 7; Abstract; Sec. VI, p. 8)

**Internal evidence.** Earlier values: "did not exceed 10 m²/Vs" [7, 14, 21, 22, 37] (p. 8). Zhou et al. (C-001) quote about 1e4 cm²/Vs (1 m²/Vs) for earlier work on solid neon. The primary sources were not reachable (record only: Kajita 1984, C-008). The comparison is not like for like: the earlier values rest on the screening density (Sec. I: "usually assumed"), and the paper's own conclusion is that the screening density can be wrong by a factor of 100 on charging by thermionic emission; if earlier experiments had the same kind of charging, their mobilities would be underestimated by the same factor. The paper says so itself in one sentence ("if we used the value of ns estimated from the electric field screening ... about two orders of magnitude lower"), which gives 0.57 m²/Vs from its own data. Whether earlier work determined ns independently is not stated.

**Literature.** [7, 14, 21, 22, 37] not opened (F-01).

**Alternatives.** Cleaner annealed surfaces would give higher mobility; so would a systematic in the present analysis (D-04).

**Standard practice.** For a tier-3 comparison, same method and independent ns on both sides (P-11, P-14).

**Strongest reading.** If the analysis holds, the neon surface mobility is of order 10² m²/Vs, above values obtained with an assumed screening density; the comparison is conditional on that assumption.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Blocked by:** D-04
- **Basis:** paper: Sec. V p. 7, Sec. VI p. 8; C-001
- **Would settle it:** the same analysis on a film with independently known ns, and the ns assumed in the earlier work
- **Summary:** conditional on D-04 and not like for like with earlier values; earlier sources not opened.

### D-06: Density two orders of magnitude below screening

**Claim (verbatim).** "Surprisingly, this is significantly lower (more than two orders of magnitude) than the density expected from the electric field screening." (Sec. V, p. 6; Abstract; Sec. VI, p. 7)

**Internal evidence.** ns = 5.6e10 x 0.29 = 1.62e10 m^-2 against 2.7e12 (stated) or 2.82e12 (recomputed, C-04): a factor 166 (174). Unlike the mobility, ns depends on the absolute scale of R: ns/gamma ∝ A/(b x slope). (i) Slope from the in-phase mapping. A phase mapping gives a slope 20 to 50 times lower where Vy/Vx at 20 K is read as 0.5 µV over 0.33 to 1 µV, that is ns of about 3e11 to 1e12 m^-2 (3 to 10 times below screening), and with Vy at 20 K of 0.25 µV or less (the offset level) up to the screening value itself (Phase 7 recomputation). That reading is not reliable, but it shows that the low density rests on the in-phase extraction (D-01). (ii) A/b: unverified, with the gas-phase scattering length ns would be ten times lower (D-09). (iii) gamma = 0.29 comes from the helium run (d = 1.3 mm, 1.1 MHz, a fitted pool); a pure Corbino ratio ln(10/7)/(2 pi) is 0.057, so gamma is not obviously transferable. (iv) V0 and C (C-05) change ns by a factor 0.5 to 1.6. Within the in-phase extraction ns is robust to C and, in direction, to A (a smaller A gives a lower ns), and uncertain by about 2 from b; between extractions it spans from about 10 times below to the screening value. So the paper's analysis gives a density much lower than screening, and "two orders of magnitude" is one point in a wider range that it cannot narrow.

**Alternatives.** Reduced density; or ns as expected but a smaller effective coupling or region (incomplete pool, localized charge) that lowers the response and mimics a low ns; the thermionic charging could also heat the surface. The check "does Vx grow with the bias voltage" is not made.

**Standard practice.** Determine ns independently, for example with the magnetoresistance (Hall-like) measurement the paper proposes, or by varying the bias and seeing R scale as 1/ns (P-4, P-12).

**Strongest reading.** The paper's in-phase analysis gives an ns well below the screening value; the size of the shortfall is not established, and an independent extraction could change it by up to a factor of 10.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: pp. 6-7, Fig. 5 inset, Fig. 4
- **Would settle it:** ns from magnetoresistance or from R against bias voltage on the same sample
- **Summary:** the in-phase analysis gives ns far below screening (robust to C within 2 times), but another extraction allows values up to the screening density; the factor 166 has no uncertainty and no independent check.

### D-07: Plateau below 10 K attributed to surface roughness

**Claim (verbatim).** "At temperatures below about 10 K, the resistance is only weakly dependent on T , which indicates the scattering of electrons by the surface roughness" (Sec. V, p. 7, Fig. 5)

**Internal evidence.** Fig. 5: R is flat at about 1.15 ± 0.05 MΩ from 2 to 12 K. Flatness is what temperature-independent static scattering gives. It is also what a temperature-independent offset in the extraction would give: for example the plateau Vx (about 40 to 45 µV) fixed by the coupling or pool, with the true R small (D-01, C-05). The attribution rests on [7, 14, 22] (hydrogen and neon), not opened.

**Alternatives.** Coupling limit, trapped fraction, other static scatterers (adsorbed gas).

**Standard practice.** An independent test, such as the dependence on a known roughness change; none.

**Strongest reading.** The effective resistance is temperature-independent below 12 K, as roughness scattering would give; no other mechanism is excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, p. 7
- **Would settle it:** the plateau resistance of two films with independently different roughness
- **Summary:** flatness is shown; its attribution to roughness is the standard reading, untested here.

### D-08: Deviation at 10 to 16 K and temperature-dependent roughness scattering

**Claim (verbatim).** "This points out a temperature-dependent contribution to the scattering of electrons by surface roughness." (Sec. V, p. 7; Abstract "consistent with"; Sec. VI, p. 7)

**Internal evidence.** Fig. 5: the data exceed the dashed Eq. (7) curve by about 25% at 15 K (about 1.6 against 1.3 MΩ), the excess 0.3 to 0.4 MΩ. At 15 K the computed vapor term is about 0.19 MΩ, so explaining the excess by vapor scattering needs the vapor density about 2.5 times larger than Eq. (6) gives. The excess is unlikely to be a cross-talk subtraction artefact: it is a Vx change of about 10 µV (6 to 14 µV, about 0.9% of the cross-talk), larger than the 0.35% (4 µV) variation of Cc between 5 and 18 K in Fig. 3(c) and the 0.1 to 0.2% drifts seen there, though comparable with the 0.7% (8 µV) variation the paper quotes. Sec. VI says that for the theory in [23] with l about 1e-8 m, mu goes as T^-1 "above 5 K", which would raise R from 5 K, while Fig. 5 is flat from 5 to 12 K; the paper says only "not inconsistent" above 10 K. [23] was not opened (C-011, metadata).

**Alternatives.** Error in the extrapolated vapor pressure at 13 to 16 K (D-10), T-dependent coupling, or a temperature-dependent density of mobile electrons.

**Standard practice.** Fit with a T-dependent Rs from a stated theory and compare; not done (P-7, P-10).

**Strongest reading.** The effective R exceeds the constant-Rs plus vapor model by up to about 25% at 10 to 16 K; a temperature-dependent roughness term is one possible cause. "Consistent with" is a weak statement and is met.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 5, Sec. V p. 7
- **Summary:** the excess over the simple model is real; "consistent with" a T-dependent roughness term is a weak statement the data meet.

### D-09: Scattering cross-section and scattering length

**Claim (verbatim).** "A = 4π a2s = 1.815 × 10−20 m2 is the cross-section of electron scattering by the neon atom (as = 0.38 Å is the scattering length [29])" (Sec. V, p. 6)

**Internal evidence.** 4 pi (0.38e-10 m)² = 1.815e-20 m², as stated. The value is cited to [29], whose record is "Density-functional theory of simple classical fluids. II. Localized excess electron states" (C-007, metadata), a theory of electron states in fluids; the paper does not say what [29] reports. For neon, web-search titles and summaries gave a gas-phase electron-neon scattering length of about 0.22 a0 (0.12 Å) (C-010; not opened, unverified), which would give A about 1.7e-21 m², ten times smaller. The mobility parameter b = 1.9 nm equals the hydrogenic image-state radius 4 a0/Lambda = 1.95 nm (computed, eps = 1.244) and has no source in the paper; Zhou et al. (C-001) find from a finite-barrier calculation that the ground-state wavefunction peaks near 1 nm, so b is uncertain by a factor of about 2. Since ns/gamma and the resulting mobility scale as A/b, these inputs affect ns and mu (D-04, D-06). A smaller A would lower ns and raise mu, the directions the paper claims; a smaller b would do the opposite by up to a factor of 2.

**Literature.** [29] not opened; the web summaries are not a basis for a negative verdict.

**Strongest reading.** A = 1.8e-20 m² is the paper's input, cited to a source that could not be read; whether it is right is not known here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. V p. 6; C-007; C-010
- **Would settle it:** the value of the scattering length in [29] and the gas-phase electron-neon momentum-transfer cross-section at 16 to 20 K
- **Summary:** the key cross-section is cited to a source I could not open; the only alternative tried moves ns and mu in the direction the paper claims, and the numbers are carried in D-04 and D-06.

### D-10: Antoine sublimation pressure

**Claim (verbatim).** "the sublimation vapor pressure of neon P (in bar) can be calculated from the Antoine equation" (Sec. V, p. 6, Eq. 6)

**Internal evidence.** The coefficients (A = 3.7564, B = 95.599 K, C = -1.503 K) reproduce the stated 1.5 and 39 mbar at 16 and 20 K. At the triple point (24.56 K) they give 0.408 bar, against 0.43 bar (Zhou et al., "Pt = 0.43 bar", C-001), 5% lower. The source [30] is a NIST species page with no table or range (not reachable here); Antoine fits are usually for a stated range, and the paper does not say these hold for sublimation below the triple point. The vapor density, hence the inferred ns, scales directly with P.

**Strongest reading.** P is probably right to within 5 to 20% over 16 to 20 K; the range of validity is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Eq. (6), p. 6; C-001
- **Would settle it:** the NIST table and its stated range of validity
- **Summary:** the coefficients are 5% low at the triple point and their range is not given; the effect is a few tens of percent on ns at most.

### D-11: Its slope "to be reliably determined"

**Claim (verbatim).** "the observed relationship between R and µ −1 is almost linear, allowing its slope to be reliably determined" (Sec. V, p. 6, Fig. 5 inset)

**Check.** The inset is linear to within the scatter at mu^-1 below 0.07, with ±2 MΩ scatter above, but the main panel departs from the model by 25% at 13 to 17 K, the fit range is not stated, and no uncertainty is quoted. Sec. VI concedes that a T-dependent surface contribution cannot be excluded even up to 20 K, which would bias the slope. "Reliably" is not backed by an error estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** the slope is well defined by the data shown; "reliably" has no uncertainty behind it and the paper's own caveat cuts against it.

## Group D summary

- Verdicts: 3 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-06
- Registry changes made in this phase: none
- Phase 7: D-09 severity lowered from Major to Minor; D-01, D-04, D-06 and D-08 text corrected (see `07_verification.md`, sections 2, 5 and 6).
