# Group C: Seebeck coefficient, specific-heat parameters and phonons

### C-01: Sxx negative

**Check.** Fig. 2(a) shows Sxx < 0 from 2 to 300 K, between ~−2 and ~−50 µV/K, consistent with the negative Hall slope (B-05). Measurement details (thermometer type, slope method; P-25) are not given, but a sign over this range is robust.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Enhancement below ~100 K, steepest at TF

**Claim (verbatim).** "Upon cooling from room temperature, the magnitude of Sxx first decreases gradually down to about 100 K and then begins to increase. The most pronounced change occurs around TF , as evidenced by a peak in dSxx /dT [inset of Fig. 2(a)]." (p3)

**Internal evidence.** Fig. 2(a): |Sxx| falls from ~10 µV/K at 300 K to ~2 µV/K near 110 K, then grows to ~50 µV/K near 25–30 K. The inset shows dSxx/dT rising from ~0 above ~90 K to a maximum of ~1.3 µV/K² at the dashed TF line (~70 K), then a plateau of ~0.3–1.2 down to Tp, where it crosses zero. The peak is real but broad: dSxx/dT is within a factor ~2 of its peak value from ~40 to ~75 K. One curve is shown; no error bars or second crystal (P-46).

**Literature.** Not needed for the observation.

**Alternatives.** Instrumental: a thermometer calibration step near 70 K could mimic a kink, but the smooth 9 T curve overlapping 0 T and the matching kink in ρ and Cp make an artefact unlikely.

**Standard practice.** A second crystal would be good to have (optional).

**Strongest reading.** As written; the change is steepest near TF, with a broad rather than sharp maximum of dSxx/dT.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a) and inset

### C-03: Seebeck onset attributed to hybridization-driven reconstruction

**Claim (verbatim).** "The onset of the enhanced Sxx is therefore most likely associated with the hybridization-driven reconstruction of the low-energy quasiparticle state." (p3; restated p5)

**Internal evidence.** The argument is (i) the dSxx/dT maximum coincides with TF, where other groups' ARPES shows flat-band coherence (C-02, A-05); (ii) a bare-mass diffusion estimate is far too small and a heavy-mass estimate too large (C-04, C-05), so mass renormalization can account for the size; (iii) 9 T has little effect (C-10, C-11). Point (ii) brackets the data between −4 and −180 µV/K at 20 K and so does not pick out any particular mechanism; point (iii) is neutral, since phonon drag and magnetic scattering can also be field-insensitive at 9 T.

**Literature.** [29] reports the flat-band coherence crossover and the short-range AFM onset at the same temperature and says the resonance "deviates from the traditional Kondo lattice model" [C-002]; [28] gives short-range order with ~45% volume fraction at ~80 K [C-003]. So the spectroscopic evidence itself does not separate hybridization from magnetism at TF.

**Alternatives.**
1. Short-range magnetic order at TF changes scattering or reconstructs the Fermi surface; the paper's own Cp shows a lambda-like anomaly at TF (E-01). Not excluded by any measurement.
2. Changing carrier density: apparent n falls ~30-fold between 100 and 2 K (B-06); this enters SN0 but only with bare mass.
3. Phonon drag: excluded for the 70 K onset by the 18–37 K window (C-07), but that window is a rule of thumb.
4. Magnon drag from short-range correlations: not discussed.

**Standard practice.** P-7 and P-9: a control compound without flat-band hybridization (e.g. CsV6Sb6 measured in the same set-up), or a tuning parameter that separates the magnetic onset from coherence (pressure, doping, field large enough to shift TN), would distinguish these. The paper's own statement that hybridization, magnetism and Kondo screening are "closely intertwined" (p1) concedes this.

**Strongest reading.** The Seebeck enhancement sets in at TF, the temperature at which flat-band coherence and short-range AFM both appear in other groups' crystals, and its size can be accounted for by a heavy-mass diffusion term. Its attribution to hybridization rather than to the concurrent magnetic correlations is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 2(b), p1; C-002; C-003
- **Would settle it:** the same thermoelectric measurement on a sample or condition in which the magnetic onset and the flat-band coherence are separated (pressure, substitution or thin flakes with long-range order), or on a non-hybridized reference compound.

### C-04: Bare-band SN0 too small

**Check.** Recomputed from Eqs. (2,3), r = 0, mb = m0: SN0 = −4.0 µV/K at 20 K (n = 3.5×10²⁰ cm⁻³ read from Fig. 1e) and −4.5 µV/K at 30 K, matching "a few µV K⁻¹" and the blue points of Fig. 2(a). Measured |Sxx| is ~50 µV/K there, so the bare-band estimate cannot account for it (P-4).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: SN* ≈ −170 µV/K at 20 K

**Check.** Recomputed with mb = 60 m0 and n = 3.5×10²⁰ cm⁻³: η = 1.16 and SN* = −180 µV/K, agreeing with ≈ −170 within the reading of n from Fig. 1(e). The paper treats SN0 and SN* as limiting estimates, not determinations, which is the appropriate reading; m* itself is examined at D-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: γ = 90, ΘD = 185 K, vs = 1781 m/s

**Claim (verbatim).** "fitting the low-temperature specific heat to Cp = γT + βC T 3 gives γ = 90 mJ mol−1 K−2 and a Debye temperature ΘD = 185 K ... The corresponding average sound velocity is vs = 1781 m s−1" (p4)

**Internal evidence.** The Fig. 2(b) inset gives an intercept of ~0.09 J/mol K² and slope ~3.9×10⁻³ J/mol K⁴; with N = 13 atoms per formula unit, βC = 12π⁴NR/(5ΘD³) gives ΘD ≈ 186 K, and ΘD = 185 K gives βC = 3.99×10⁻³. vs from ΘD, N = 13 and V = 306.6 Å³ recomputes to 1782 m/s. All agree (P-4). No uncertainties; sample mass and addenda not given (P-34, P-35); the fit range (T ≲ 10 K) is shown but the sensitivity of γ to it is not (P-38).

**Literature.** [26] reports γ = 75 mJ/mol K² for CsCr6Sb6 [C-001], 17% lower; the paper does not comment.

**Alternatives.** A magnetic or Schottky contribution at low T would inflate γ; nothing tests for it (e.g. field-dependent Cp).

**Standard practice.** P-38: fitting-range sensitivity and uncertainty would be expected for γ, which later sets m*.

**Strongest reading.** As written, without uncertainties; the γ value differs from an earlier report on another crystal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b) inset; C-001

### C-07: Phonon-drag window and q/2kF

**Check.** ΘD/10–ΘD/5 = 18.5–37 K as stated (a rule of thumb, which the paper presents as "commonly"). Recomputed q/(2kF) with vs = 1781 m/s and n read from Fig. 1(e): 0.34 (20 K), 0.44 (30 K), 0.20 (10 K), 0.047 (2 K), matching 0.33, 0.43, 0.20, 0.05. The Seebeck minimum (~25–30 K) lies in the window.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-08: Phonon-dominated, glasslike κ coupled to magnetism

**Claim (verbatim).** "the measured thermal conductivity is dominated by κph ... Interestingly, κph lacks the conventional crystalline peak ... Instead, it displays an glasslike behavior with nearly linear temperature dependence above 20 K, suggesting strong phonon scattering that may be coupled to the shortrange magnetic correlations [48–53]." (p5)

**Internal evidence.** Fig. 2(c): κel from Wiedemann–Franz is <1.5 of ~15 W/m K, so κph dominance holds even if the Lorenz number differs from L0 by a factor of a few (P-26). κph rises steeply to ~12 W/m K at 25 K, then grows slowly and roughly linearly to ~14.5 at 80 K; no peak. A magnitude of 12–15 W/m K is far above glass values, so "glasslike" refers to the shape only.

**Literature.** [48]–[53] were not opened; they are cited as examples, not as evidence for this compound.

**Alternatives.** The missing peak could come from point defects, flux inclusions or boundary scattering in a 10 µm thick platelet (ℓph reaches ~15–20 µm at 2 K in Fig. 2(d), comparable to the thickness). No field dependence of κ, no non-magnetic reference and no thickness series test a magnetic origin.

**Standard practice.** P-9: an alternative tested by measurement, e.g. κ(B) up to 9 T, would be expected for the magnetic attribution.

**Strongest reading.** κ is phonon-dominated and lacks a low-T peak; that the phonon scattering is coupled to magnetic correlations is a possibility not tested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c,d)
- **Would settle it:** κxx(T) at 9 T, or on a thicker crystal or a non-magnetic analogue.

### C-09: Phonon drag plausible, magnitude undetermined

**Claim (verbatim).** "We conclude that phonon drag is kinematically plausible and may contribute substantially near the Seebeck minimum, but its magnitude cannot be uniquely determined from the available data." (p5)

**Internal evidence.** The kinematic part rests on C-07 (recomputed). The paper explicitly declines to identify ℓph/(µT) with Sph because βep and ℓs are unknown, which is the correct reading. One numerical point: recomputing ℓph = 3κph/(Cph vs) with κph ≈ 14.5 W/m K and Cp ≈ 195 J/mol K at 80 K (Fig. 2b,c), V = 306.6 Å³ and vs = 1781 m/s gives ~0.024 µm, and at 20 K (κph ≈ 12, Cp ≈ 25) ~0.16 µm; Fig. 2(d) shows ~0.06 and ~0.35 µm, about 2.3 times larger at both temperatures. A constant factor suggests a normalization difference; it does not affect this hedged conclusion.

**Literature.** [46], [47] not opened; the Herring relation is textbook and used only qualitatively.

**Alternatives.** Not applicable to a "may contribute" statement.

**Standard practice.** Adequate for a qualitative conclusion.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b–d), p4–5

### C-10: 0 T and 9 T Seebeck overlap

**Check.** In Fig. 2(a) the red 9 T points (shown below ~250 K) lie on the black 0 T curve within the symbol size except at the lowest temperatures; a difference below ~10 K is not visible at this scale but is stated. Supported for the range plotted.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-11: 9 T too weak to perturb the hybridized state

**Claim (verbatim).** "the Zeeman energy at 9 T is only gµB B ≈ 1 meV for g = 2, more than an order of magnitude smaller than the hybridization energy scale. Thus, 9 T may be insufficient to substantially perturb the correlated electronic state associated with hybridization." (p5)

**Internal evidence.** gµBB at 9 T = 2 × 0.0579 × 9 = 1.04 meV, correct; the 10–15 meV gap is from [26] (A-04). The comparison is with the gap; the relevant low scale may be TK ~ 15–20 K (~1.5 meV) or the short-range magnetic energy, which are comparable to 1 meV. So the field is not obviously negligible relative to all relevant scales.

**Literature.** [26] gives the 10–15 meV gap [C-001]. [55] (preprint read) states no field dependence of the Nernst coefficient ν up to 7 T in CeCu2Si2; it is cited for the Seebeck signal, which the text read does not address [C-007]. [54], cited for CeRu4Sn6 at 9 T, could not be read; its title names NMR and specific heat [C-010].

**Alternatives.** A field-insensitive Seebeck is equally expected from phonon drag (as the paper says) or from scattering by short-range correlated moments that are not polarized at 9 T.

**Standard practice.** Not applicable.

**Strongest reading.** The Zeeman energy at 9 T is ~1 meV, below the 10–15 meV STS gap, so weak field dependence does not exclude a correlated-quasiparticle contribution. The supporting comparisons with CeCu2Si2 and CeRu4Sn6 are not verified as stated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p5; C-001; C-007; C-010
- **Would settle it:** the location in [54] and [55] of the field-dependent Seebeck data cited.

## Group C summary

- Verdicts: 8 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06, C-07, C-09
- Registry changes made in this phase: none
