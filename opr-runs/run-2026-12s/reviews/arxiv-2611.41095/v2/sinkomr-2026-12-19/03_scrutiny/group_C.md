# Group C: Lifetime and quantum yield in the nanoparticles

### C-01: Solution lifetime, quantum yield and radiative lifetime

**Claim (verbatim).** "In solution (THF), the lifetime is 2.6 ns, and we measured quantum yield above 90%. This leads to a radiative lifetime of ∼2.89 ns." (p. 4)

**Internal evidence.** No decay, QY measurement, method or uncertainty is shown for the solution. The arithmetic holds: 2.6 ns / 0.90 = 2.89 ns. Because the QY is given as "above 90%", 2.89 ns is an upper bound on the radiative lifetime (QY = 0.91 gives 2.86 ns, 0.95 gives 2.74 ns). No uncertainty is propagated (P-4).

**Literature.** [2] (C-002, opened) reports a PLQY of 91% for C114-tBu10 in solution, which agrees with ">90%". Its main text gives a solution lifetime of 2.9 ns for C96-tBu8 and none for C114-tBu10, so the 2.6 ns was not found there.

**Alternatives.** Not applicable.

**Standard practice.** A radiative lifetime from τ/QY carries the uncertainty of both (P-3, P-4, P-5).

**Strongest reading.** In THF the QY is above 90% (supported by [2]) and the lifetime is 2.6 ns (not shown); the radiative lifetime is at most about 2.9 ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-002
- **Would settle it:** the solution decay and QY data with uncertainties.
- **Summary:** the QY agrees with [2], the 2.6 ns lifetime is unshown, and 2.89 ns is an upper bound.

### C-02: PS lifetime reference

**Claim (verbatim).** "single GQDs in polystyrene show an average lifetime of ∼2.3 ns with a standard deviation of ∼0.1 ns." (p. 4)

**Internal evidence.** No data, number of emitters, sample description or citation is given for the polystyrene lifetimes (nor the range "2.1 ns to 2.55 ns" quoted on the next page). The value is the reference against which the NP lifetimes (3.2 ± 0.6 ns) and the refractive-index argument (C-03, C-04) are set. A range of 2.1–2.55 ns together with a standard deviation of 0.1 ns is plausible for a roughly normal distribution of a dozen or more emitters, but that cannot be checked.

**Literature.** [2] to [4] do not contain this value for C114tBu10 in what was opened (C-002 main text).

**Alternatives.** Not applicable.

**Standard practice.** A reference condition is shown or cited, with n, processed the same way as the sample (P-1, P-6, P-19, P-24).

**Strongest reading.** The paper states a PS lifetime of ≈2.3 ns without showing it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 (no figure, table or citation)
- **Would settle it:** the PS lifetime histogram with n, sample preparation and fit procedure.
- **Summary:** the PS reference lifetimes are given without data or citation.

### C-03: τR,PS ≈ 2.57 ns

**Check.** τR = τvac/n gives τvac = 2.89 × 1.404 = 4.06 ns and τR,PS = 4.06/1.580 = 2.57 ns, as stated. The calculation is correct for the scaling stated; the scaling itself is called "rough" by the paper and is judged in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the arithmetic reproduces 2.57 ns.

### C-04: The refractive index "primarily explains" the PS lifetime

**Claim (verbatim).** "We conclude that the lifetime modification is primarily explained by a change in the refractive index, with no significant change in the PL quantum yield." (p. 4)

**Internal evidence.** The paper divides measured PS lifetimes (2.1–2.55 ns) by τR,PS = 2.57 ns to get "a fluorescence quantum yield of 82% to 99%". That range is a result of the chosen scaling τR ∝ 1/n, not a measurement. The quoted average lifetimes agree with the scaling at the level of the numbers: τPS/τTHF = 2.3/2.6 = 0.885 against nTHF/nPS = 0.889. Calculation of model sensitivity (my calculation, using the standard local-field factors for a point dipole in a dielectric, which I did not open a source for): with a virtual-cavity factor n((n²+2)/3)² the radiative rate ratio PS/THF is 1.44 and τR,PS = 2.00 ns; with a real-cavity factor n(3n²/(2n²+1))² it is 1.23 and τR,PS = 2.35 ns. The implied PS QY at 2.1–2.55 ns is then 105–128% (virtual cavity) or 89–108% (real cavity), against 82–99% with the paper's scaling. A QY above 100% is not possible, so under some models the data do not give a QY at all. The 1/n scaling is taken from [13] (C-013), a study of Tm³⁺ nanocrystals in liquids; its abstract (read in Phase 7) names the real-cavity model, not a 1/n scaling, as the one that explains its data.

**Literature.** Only the abstract of C-013 was reached: it reports that a real-cavity model explains the medium dependence of the relaxation rate of Tm³⁺:LaF₃ nanocrystals in liquids. Its full text and its use for an organic chromophore in a bulk host were not checked.

**Alternatives.** A change in QY of a few per cent, a different local-field correction, orientation and film effects, and measurement scatter all produce differences of the size seen (2.3 against 2.6 ns).

**Standard practice.** An environment effect on the radiative rate is compared to a model with its uncertainty, and QY is measured (P-4, P-7, P-25).

**Strongest reading.** The PS lifetimes are consistent with a radiative lifetime that follows the paper's 1/n scaling and an unchanged QY near 0.9. They are equally consistent with other local-field models and with QYs near 1; they do not establish that the index change "primarily explains" the shorter lifetime.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** C-01, C-02, C-03
- **Basis:** paper: p. 4; my calculation (see text)
- **Would settle it:** a measured QY in PS and in solution by an absolute method.
- **Summary:** consistent with 1/n scaling and unchanged QY, but the "QY 82–99%" is a model output.

### C-05: Many NP lifetimes exceed τR,PS

**Check.** In Fig. S4 right, 10 of 17 entries lie in bins at or above 3.0 ns and six more in 2.5–3.0 ns, so between 10 and 16 of 17 exceed 2.57 ns; the median bin is 3.0–3.5 ns. "A large portion" holds. The comparison uses τR,PS from C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** at least 10 of 17 NP lifetimes exceed the PS-based radiative lifetime.

### C-06: The radiative lifetime is the quantity that is modified

**Claim (verbatim).** "Likewise, it indicates that the radiative lifetime is the one that is modified." (p. 4)

**Internal evidence.** For any emitter τ = QY·τR ≤ τR, so the mean radiative lifetime in the NPs is at least the mean total lifetime, about 3.2 ns. In THF τR ≤ 2.89 ns (C-01) and for PS the paper's scaling gives 2.57 ns (other models 2.0–2.35 ns, C-04). So τR in the NPs exceeds both, whatever the QY. This follows from the measured τ, with no model, as long as the lifetimes are right: they depend on the undisclosed background treatment (B-06) by up to ≈25%, and the comparison values (C-01, C-02) are not shown.

**Literature.** None needed.

**Alternatives.** Measurement of the total lifetime with an instrument response not deconvolved would lengthen apparent τ; fits with and without background differ by ≈25%.

**Standard practice.** The same fit procedure for sample and reference (P-24).

**Strongest reading.** The radiative lifetime in the NPs is longer, on average, than in solution or PS; the size of the increase is not constrained from above.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Depends on:** B-05, C-01
- **Summary:** τ ≤ τR and a mean τ of 3.2 ns put τR above the solution and PS values.

### C-07: The longer lifetime "shows" that the QY is maintained

**Claim (verbatim).** "the higher mean value measured here shows that the nanoparticle environment maintains the GQD’s high fluorescence quantum yield." (p. 4)

**Internal evidence.** The inference is "non-radiative channels shorten the total lifetime; the total lifetime is longer than in PS; so QY is maintained". It holds only at fixed radiative lifetime. The same paragraph concludes that the radiative lifetime in the NP is changed (C-06) and is longer than expected. With QY = τ/τR and τR in the NP unknown, the data bound QY only from above (QY ≤ 1). For a mean τ of 3.2 ns: τR = 3.2 ns gives QY = 1.0; 4.0 ns gives 0.80; 5.0 ns gives 0.64; 6.4 ns gives 0.50. All of these are consistent with the measured lifetimes. No QY, brightness-against-reference or radiative-lifetime measurement in the NPs is reported. The brightness of the particles in Fig. 1d (up to 100 kcounts/s) is not a QY.

**Literature.** None needed; this is the definition QY = τ/τR (P-25).

**Alternatives.** An unchanged QY, a QY of 0.5–0.8 with a longer τR, and a QY that varies between emitters (SD 0.6 ns against 0.1 ns in PS) all fit.

**Standard practice.** QY in a new host is measured, or τR is determined independently (P-6, P-25).

**Strongest reading.** The NP lifetimes show no shortening compared with solution or PS, so there is no sign of a new, fast non-radiative channel. A lower bound on the QY in the NPs is not given by the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-05, C-06
- **Basis:** paper: p. 4 (the argument, and the sentence that follows it); Fig. S4 right
- **Would settle it:** an absolute QY of GQD:C78 particles (integrating sphere on a dense film or ensemble dispersion), or an independent measurement of τR in the NPs.
- **Summary:** a longer total lifetime with a longer radiative lifetime gives no lower bound on QY.

### C-08: The QY is preserved in the nanoparticle (headline)

**Claim (verbatim).** "The high fluorescence quantum yield of the GQD in solution is preserved in the solid-state C78 dendrimer nanoparticle" (Conclusion)

**Internal evidence.** This conclusion rests on two arguments: the longer NP lifetime (C-07) and the temperature independence of the lifetime (D-04). Neither measures a QY, and neither bounds it from below once the radiative lifetime is allowed to change, which the paper itself concludes (C-06). The solution QY (>90%) is supported by [2] (C-002: 91% for C114-tBu10). The NP QY has no measurement in the paper. Nor does the PS QY (the "82–99%" is a model output, C-04). Qualitative evidence that the particles are bright and single-photon emitters (Figs. 1d, 2a, B-04) shows that they are not strongly quenched, but it does not separate a QY of 0.9 from 0.5.

**Literature.** C-002 gives the solution QY only.

**Alternatives.** A reduced QY with a longer radiative lifetime (C-07); an inhomogeneous QY across emitters.

**Standard practice.** A statement that a property is "preserved" in a new host rests on a measurement of that property in the host (P-11, P-12, P-25).

**Strongest reading.** The NPs host bright, antibunched emitters whose lifetimes (3.2 ± 0.6 ns, 17–18 emitters) are not shorter than in THF (2.6 ns) or PS (≈2.3 ns); no large new non-radiative channel is indicated. The narrower statement is what stands. A QY close to that in solution is not shown, and cannot be inferred from the lifetimes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** C-07, D-04
- **Basis:** paper: pp. 4–5; Conclusion; C-002
- **Would settle it:** a measured QY of GQD:C78 particles.
- **Summary:** QY in the NPs is not measured, and lifetimes alone leave it unconstrained from below.

### C-09: More than 50% of GQDs are "close enough to the surface"

**Claim (verbatim).** "the median of the total lifetime (3.16 ns> τR;P S ∼ τR;C78 ∼ 2.57ns) suggests that more than 50% of the GQDs would be close enough to the surface to see their radiative lifetime increased (see Figure S4)." (p. 5)

**Internal evidence.** The step needs τR,C78 ≈ τR,PS = 2.57 ns, which rests on the ZPL wavelengths being close (B-03, a weak probe) and on the 1/n scaling (C-04); under other local-field models τR,PS is 2.0–2.35 ns and the NP excess is larger. The cited effect ([14], C-014) is stated for a terrylene molecule in a p-terphenyl crystal about 20 nm thick; I could only reach its bibliographic record, so I cannot check that statement. Geometry, as my calculation for a uniform distribution in a sphere of 585 nm diameter: 19% of the volume lies within 20 nm of the surface, 43% within 50 nm, 71% within 100 nm (for 900 nm: 13%, 30%, 53%). ">50% close enough" thus needs "close" to mean about 60 nm or more (the depth that encloses half the volume), three times the 20 nm scale of the cited case. Other explanations for a broad lifetime distribution in ≈600 nm dielectric spheres on Si/SiO2 are not examined: the reflection from the substrate (oxide thickness not stated), dipole orientation, optical modes of a particle of wavelength size, and the unknown NP index.

**Literature.** C-014 not opened (metadata only).

**Alternatives.** As above; none is excluded by a measurement. The lifetime of emitters in the larger NPs is not reported, although a surface-proximity mechanism predicts a shift there.

**Standard practice.** An interface mechanism for a lifetime shift is tested with lifetime against particle size or depth (P-7, P-27).

**Strongest reading.** The median NP lifetime is above the PS-based radiative lifetime. Surface proximity is a possible explanation among several, given as a suggestion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** B-03, C-03, C-05
- **Basis:** paper: p. 5; Fig. S4; my calculation (see text)
- **Would settle it:** the lifetime of emitters in the 900 nm particles against the 585 nm ones, tied to SEM-measured particle sizes, and modelling with the substrate.
- **Summary:** the surface-proximity reading rests on assumed τR and a 20 nm literature case against ≈600 nm particles.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-07, C-09, C-08
- Registry changes made in this phase: none
