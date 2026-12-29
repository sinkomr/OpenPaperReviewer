# Group B: Temperature tuning

### B-01: Temperature-controlled refraction

**Claim (verbatim).** "we use magnetic shielding by superconducting control elements to tune the local spin-wave dispersion and realize temperature-controlled refraction of spin waves in a thin-film magnetic insulator." (Abstract)

**Internal evidence.** Fig. 2D and the 11 maps of Fig. S1 show θ_SC rising from ≈58° (14 K) and ≈60° (9.3 K) to ≈85° (4.2 K) at fixed drive, with the change setting in below Tc = 9.1 K. The rotation of the fronts is visible by eye in Fig. S1 B-L, and the bare-YIG fronts do not move.

**Literature.** Temperature-tunable wavelength under a superconductor was reported before [C-001].

**Alternatives.** Laser or microwave heating changes the temperature scale but not the effect; strain/anisotropy drift above Tc is small beside the change below Tc; Fig. S6 argues against microwave effects.

**Standard practice.** Above-Tc reference present (P-5). One device, one sweep: enough for an effect this large.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2D; Fig. S1; C-001
- **Summary:** Large, monotonic change below Tc seen directly in the maps.

### B-02: Increasing change on cooling

**Check.** Fig. 2D: 60°, 64°, 72°, 79°, 84°, 85° from 8.3 to 4.2 K, visible in Fig. S1. Supported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2D
- **Summary:** Monotonic trend in Fig. 2D.

### B-03: Above-Tc refraction from anisotropy

**Claim (verbatim).** "The small refraction above Tc (see also (B) and (D)) is attributed to strain- or damage-related anisotropy induced by the NbTiN deposition." (Fig. 2 caption; SS 3)

**Internal evidence.** Above Tc θ_SC ≈ 58-61° for 45° incidence (Fig. 2D), a change of 13-16° that is roughly a third of the total, so it is not very small. B_u^SC is fitted to the very wave vectors it explains; it falls from 15.4 to 12 mT between 9.3 and 14.2 K (Fig. S2A). No strain or damage measurement is given. The fitted offset between regions is about 22 mT for this data set and 9 mT for the Fig. 3 devices on the same chip (SS 4).

**Literature.** Serha et al. report low-temperature anisotropy changes in YIG, but not from a metal overlayer [C-003].

**Alternatives.** Normal-metal eddy currents, magnetisation change, or interface effects would also give a region-dependent k. Only the one-parameter fit is offered; the text itself says "presumably".

**Standard practice.** An independent anisotropy probe (FMR on covered and bare film) or an insulating/normal-metal control (P-6, P-18).

**Strongest reading.** A region-dependent k exists above Tc and can be parametrised by an anisotropy term; its cause is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D; SS 4; Fig. S2A
- **Would settle it:** FMR or a non-superconducting metal overlayer on the same YIG.
- **Summary:** Anisotropy is a fit parameter, not an established cause.

### B-04: λ_L = 0.27 µm

**Claim (verbatim).** "reaching 0.27 µm at the base temperature of our cryostat. This is in the range of values reported for sputtered NbTiN thin films" (Sec. IV, p. 4)

**Internal evidence.** Fig. S2B gives 0.27 µm at 4.2 K with B_u^SC fixed at 15 mT, extrapolated from above Tc where it varies with temperature (Fig. S2A). The same film at 4-5 K is given λ_L = 0.4 µm in Fig. 4D (4.4 K) and 0.8 ± 0.15 µm in Fig. 3 (SS 4). The text quotes only 0.27 µm as agreeing with literature; 0.8 µm is twice the top of the quoted range. No uncertainty is given for 0.27 and the fixed-B_u systematic is not propagated.

**Literature.** The range 0.20-0.38 µm rests on refs [39], [40], not opened in this run. Borst et al. extract 405 nm for MoRe, a different material, with the same type of model [C-001].

**Alternatives.** λ_L here absorbs errors in B_u, field, frequency and film geometry. The Fig. 2 field and frequency feed the fit and cannot be checked from the paper (B-07).

**Standard practice.** Propagated uncertainty and a cross-dataset value (P-3, P-4, P-17).

**Defence.** SS 4 states the fixed B_u and the Monte Carlo errors, and λ_L depends on temperature (Fig. S2B reaches 0.40 µm at 5.4 K). This explains part of the spread, but not 0.27 µm against 0.4 µm (4.4 K, same device) or 0.8 µm (45° map of Fig. 3 taken at 5.73 K, Fig. S14).

**Strongest reading.** For the 45° data set, with B_u fixed as chosen, the model needs λ_L ≈ 0.27 µm at base temperature. It is an effective parameter, not a demonstrated penetration depth of the film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SS 4; Fig. S2B; Fig. 4 caption; Fig. 3 caption; C-001
- **Would settle it:** One global fit of all data sets with common λ_L(T) and B_u, or an independent λ_L measurement.
- **Summary:** Same film gets 0.27, 0.4 and 0.8 µm from three analyses.

### B-05: Parallel component conserved (45°)

**Check.** In Fig. S2C the separately fitted YIG/SC vectors of all temperatures lie on the interface normal through k_YIG, within marker size. This is a real test, since the regions are Fourier analysed separately. Recomputed for Fig. S3 45°: |k_YIG|/|k_SC| = 1.158/0.96 = 1.21, equal to the Fig. 3B sine ratio 1.20.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2C; Fig. 2F
- **Summary:** Data follow k-parallel conservation.

### B-06: B_u^YIG = −6.7 mT

**Claim (verbatim).** "From this procedure, we obtain BuYIG = −6.7 ± 1 mT. This value is approximately three times larger than the room-temperature value reported for thin-film YIG" (SS 4, p. 15)

**Internal evidence.** Obtained from the 45° data (Eq. S34) with one free parameter. The same section gives B_u^YIG = +1.5 ± 2 mT for the Fig. 3 devices on the same film, a difference of 8 mT, about 4 combined standard uncertainties (√(1²+2²) = 2.2 mT), not discussed. The fit takes the Fig. 2 field and frequency as inputs, which cannot be checked from the paper (B-07).

**Literature.** Serha et al. report B_u of 2.1 mT at room temperature and −5 mT at 2 K in their film [C-003]; the factor of about three against room temperature is in magnitude only, with a change of sign, and their cubic-field sign convention differs from Table S1. Ref. [5] was not opened.

**Alternatives.** A wrong field or frequency input would be absorbed into B_u. This is a hypothesis; a refit would test it.

**Standard practice.** State inputs and reconcile the two values (P-4, P-18).

**Strongest reading.** The 45° fit returns −6.7 mT for its stated inputs; it is not a reliable anisotropy of this film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SS 4; C-003
- **Would settle it:** Refit all devices jointly with verified field and frequency.
- **Summary:** Disagrees with +1.5 ± 2 mT on the same film without explanation.

### B-07: Fig. 2 field and frequency

**Claim (verbatim).** "Bip = 13 mT, fESR = 2.75 GHz." (Fig. 2 caption)

**Internal evidence.** The caption gives 13 mT in-plane with the field at 35° out of plane, and contrast C2 (second NV orientation). With D = 2.87 GHz and γ = 28.03 GHz/T the total field is 15.9 mT. For a diamond exactly aligned as in Fig. 1, the lower line of the aligned axis is 2.424 GHz and that of the other three axes 2.811 GHz; neither is 2.75 GHz. A second-orientation axis at about 63° from the field, instead of 70.5°, would give 2.75 GHz; an in-plane rotation of the diamond of about 10° does this and moves the aligned-axis line by only about 0.007 GHz. Other captions agree with the aligned-axis line to within about 0.04 GHz, except Fig. S19 (12.9 mT, 2.5184 GHz; computed 2.427 GHz).

**Literature.** The NV ground-state spin Hamiltonian is standard [C-002]; the numbers are this review's diagonalisation of it.

**Alternatives.** A membrane placed by hand and rotated by several degrees would reconcile the pair; a mistyped value would not be excluded. The paper gives no orientation of the membrane and no spectrum for this setting.

**Standard practice.** Give the orientation used or the spectrum (P-10, P-15).

**Strongest reading.** The pair is possible for a rotated membrane; it cannot be confirmed from the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 caption; Fig. 2 caption; C-002
- **Would settle it:** Give the measured ESR spectrum for the Fig. 2 setting and the membrane orientation.
- **Summary:** Pair needs a second-orientation axis about 7° from nominal geometry; no spectrum or orientation is given.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-07
- Registry changes made in this phase: none
