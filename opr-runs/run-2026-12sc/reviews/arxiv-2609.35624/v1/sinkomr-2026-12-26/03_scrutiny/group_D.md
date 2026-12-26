# Group D: Length dependence and crossover

### D-01: Film thermal conductivity

**Claim (verbatim).** "The model-based film thermal conductivity is κ ≈ 20 mW/(m K)." (Abstract; p. 4)

**Internal evidence.** L0 Tc/(R_sq t) = 2.44e-8 x 1.2/(492 x 3e-9) = 19.8 mW/(m K): the number is kappa at Tc. The paper defines kappa in Eq. (1) as the average over the temperature range of the superconducting arms, (1/(Ths - Tb)) integral kappa dT, and then uses 19.9 in Eqs. (3) and (5). Even without superconducting suppression the Wiedemann-Franz law averaged from 0.15 to 1.2 K gives 0.56 x 19.8 = 11; with the BRT suppression this review computes 7.4 mW/(m K) (8.6 up to 1.309 K). The 1 um data put into Eq. (1) give about 8, but the half-amplitude short-wire limit of Eq. (4) (D-07) would give about 30, so those data do not decide.

**Literature.** The thesis value rescaled to 15 could not be checked (D-02). Ref. 25 was not opened; the first two estimates above do not rely on it.

**Alternatives.** Phonon conduction adds little in a 3 nm film.

**Standard practice.** Integrate kappa(T), as the paper's own text says (P-26).

**Authors' best reply.** p. 4 labels 19.9 as kappa(Tc), the crossover is called order-of-magnitude, and the rescaled thesis value of 15 is of the same order. The label is right, but the abstract drops it and Eqs. (3) and (5) use the value where Eq. (1) defines an average. l* of a few micrometres survives (D-05); the thesis value could not be checked (D-02).

**Strongest reading.** The model gives kappa(Tc) about 20 mW/(m K); the effective along-wire value below Tc is about 8 mW/(m K).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), p. 2; p. 4
- **Would settle it:** Report the integral of kappa(T) over the arms and recompute eta and l*.
- **Summary:** 20 is the normal-state value at Tc; the average over the superconducting arms that the equations require is about 8.

### D-02: Thesis estimate of kappa

**Claim (verbatim).** "An independent retrapping-current analysis by Swift, performed assuming t ∼ 5 nm, yielded κ ≈ 9 mW/(m K)." (p. 4)

**Internal evidence.** Rescaling by 5/3 gives 15, as stated.

**Literature.** Ref. 24, a thesis, could not be reached (repository host blocked) [C-007]. It is a co-author's analysis of the same devices, so 'independent' means a separate analysis.

**Alternatives.** None.

**Standard practice.** Give the model used.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Access to the thesis.
- **Summary:** The thesis could not be opened.

### D-03: kappa t independent of thickness

**Check.** Follows from kappa_n = L0 T/(R_sq t). The same cannot be said of the electron-phonon term, which scales with t.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** kappa_e t = L0 T/R_sq has no t in it.

### D-04: Length dependence matches neither limit

**Claim (verbatim).** "Across lengths ℓ = 1–50 µm, Ir matches neither ℓ−1 of pure longitudinal conduction nor ℓ0 of pure interfacial cooling" (Abstract; Fig. 5)

**Internal evidence.** From the vector markers: Ir falls from 0.485 to 0.103 uA (W = 0.5) and from 0.923 to 0.205 uA (W = 1.0) between 1 and 50 um, a factor of about 4.6 where 1/l would give 50; from 20 to 50 um it changes by 2 %. Both widths show the same shape.

**Literature.** Contact cooling of short wires is established hot-spot physics (Ref. 20, not opened).

**Alternatives.** A length-dependent film property is unlikely to give the same curve at two widths.

**Standard practice.** One die, one device per geometry, no error bars (P-20). The data are attributed to Ref. 24; the paper says the structures are those of that thesis.

**Strongest reading.** As written, at Tb = 0.15 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5 data fall steeply to a few micrometres and are flat above 20 um, at both widths.

### D-05: Two-channel form reproduces the length dependence

**Claim (verbatim).** "a two-channel model reproduces Ir (ℓ) with crossover length ℓ∗ ≈ 3.5 µm predicted, to an O(1) prefactor, from ΣK and κ." (Abstract; Fig. 5; p. 5)

**Internal evidence.** The curves of Fig. 5 follow the points to within about 10 % (largest misses at 2 and 5 um). This review's own two-parameter fit, with logarithmic weighting, gives l* = 5.0 and 4.75 um against the paper's 4.6 and 4.4, so the fitted value depends on weighting at the 10 % level. 3.5 um from Eq. (5) recomputes with kappa = 19.9. Two errors partly offset: with kappa about 8 (D-01) Eq. (5) gives 2.2 um, and with the prefactor 4 that Eq. (1) implies (D-07) it gives 4.4 um. 'To an O(1) prefactor' covers that range.

**Literature.** Healing-length crossover is standard (Ref. 20, not opened).

**Alternatives.** Other interpolation forms would fit equally; the fit is not a test of Eq. (4) specifically.

**Standard practice.** The paper states that Eq. (4) is phenomenological (P-8).

**Strongest reading.** As written, as an order-of-magnitude prediction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Eqs. (4), (5)
- **Summary:** Eq. (4) with two fitted parameters follows the data to within about 8 %, and l* is of the right order.

### D-06: Plateau currents agree with the 50 um data

**Claim (verbatim).** "The plateau currents agree with the I∞ = 0.108 and 0.217 µA obtained from the 50 µm measurements" (p. 5)

**Internal evidence.** Fitted 0.105, 0.211 against 0.108, 0.217: 3 % apart. The 50 um markers of Fig. 5, read from vector coordinates, are 0.103 and 0.205 uA; Fig. 2 gives 0.109 and 0.219 uA at the same stated length, width and temperature. Since SigmaK scales as Ir^2, the difference is 11-14 %, larger than the quoted 4 %. The paper does not say whether these are other devices or another cooldown.

**Literature.** Not needed.

**Alternatives.** Different devices on the farm, a different cooldown or a different threshold rule.

**Standard practice.** Say which devices and runs (P-16).

**Strongest reading.** The two data sets agree at the 5-7 % level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; Fig. 2; p. 5
- **Would settle it:** Identify the devices, die and cooldown of each data set.
- **Summary:** The fit agrees to 3 %, but Fig. 5's own 50 um points are 5-7 % below Fig. 2's currents, without comment.

### D-07: Short-wire limit of the two-channel form

**Claim (verbatim).** "For ℓ ≪ ℓ∗ the contacts dominate and it recovers the ℓ−1 scaling of Eq. (1), with an amplitude that depends on the hot-spot profile assumed." (p. 4-5)

**Internal evidence.** For l << l*, Eq. (4) gives W sqrt(SigmaK (Ths^4 - Tb^4)/R_sq) l*/l = (2W/l) sqrt(kappa t (Ths - Tb)/R_sq). Eq. (1) is (4W/l) times the same root. So setting the two limits equal gives a crossover at 4 sqrt(...), about 6.9 um with the paper's numbers, not 3.5 um. The paper calls the prefactor heuristic and O(1).

**Literature.** Not needed.

**Alternatives.** Another hot-spot profile gives another number.

**Standard practice.** Use the prefactor of the limit being joined, or say why not (P-17).

**Strongest reading.** The 1/l scaling is recovered; the absolute crossover is uncertain by a factor of about 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (1), (4), (5)
- **Would settle it:** Solve the one-dimensional heat equation with both channels.
- **Summary:** The scaling is right; the amplitude is half that of the paper's Eq. (1), whose profile it says it carries over.

### D-08: Substrate spreading length

**Claim (verbatim).** "The 2-D substrate model gives a characteristic lateral spreading length of approximately 234 µm, well above the 1 to 50 µm wire-length range studied here." (p. 5)

**Internal evidence.** No equation, substrate conductivity, thickness or boundary condition appears; the number cannot be reproduced.

**Literature.** Not checkable.

**Alternatives.** None.

**Standard practice.** State the model (P-2, P-9).

**Strongest reading.** Power at retrapping is below 1 nW per device, so bulk substrate heating is unlikely to matter in any case.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** The model and its inputs.
- **Summary:** The substrate model and its inputs are not given.

### D-09: Crossover length for strong vertical cooling

**Check.** From Eq. (5) at fixed kappa t, Ths and Tb, l* scales as SigmaK^-1/2: 5.5 (acoustic) or 4.6 (diffuse). It inherits the unverified benchmark values and the assumption that the coefficient is a boundary conductance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** sqrt(243/7.9) = 5.5.

### D-10: Low coefficient explains current and crossover

**Check.** Both Ir proportional to SigmaK^1/2 and l* proportional to SigmaK^-1/2 follow from an effective areal loss term. The claim does not say the coefficient is a boundary conductance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds for an effective areal coefficient, whatever its microscopic origin.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
