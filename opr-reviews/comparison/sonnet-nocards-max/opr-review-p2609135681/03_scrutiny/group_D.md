# Group D: Upper critical field and coherence length

Passages re-read before writing this group: Sec. III from Fig. 4a to the coherence-length paragraph, Eqs. 1-3 and the unnumbered ξ(0) formula, Fig. 4a-b and caption.

### D-01: Fig. 4a: systematic suppression of the transition with field

**Check.** Fig. 4a (R/R(4.5 K) against T at 0.25 to 5 T) shows the transition moving to lower temperature and broadening as the field rises; the half-resistance point moves from about 2.7 K at 0.25 T to about 1.8 K at 5 T (my reading).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Curvature expected for a dirty-limit type-II superconductor

**Claim (verbatim).** "The transition evolves continuously and exhibits the curvature expected for a dirty-limit type-II superconductor." (Sec. III, p. 3)

**Internal evidence.** Fig. 4a shows a continuous evolution. The next paragraph says the WHH dirty-limit model fits better than the parabola (R² = 0.983, 'consistent with dirty-limit orbital pair breaking'), but the Abstract says the data are 'not well described' by the WHH model and the Conclusion says the field dependence 'departs from the WHH dirty-limit prediction'. In my refits of the 15 plotted points the full WHH form with Pauli and spin-orbit terms (three free parameters, as for the free-exponent form) fits better than the free-exponent form (rms 0.20 against 0.27 kOe; D-11), so the data do have a dirty-limit curvature as this sentence says, and the Abstract is the statement in tension.

**Literature.** C-008 (abstract only): the WHH treatment is extended to Pauli spin paramagnetism and spin-orbit scattering, the latter counteracting the former. C-009 (abstract only): complete temperature and mean-free-path dependence, with the dirty limit as the leading asymptotic term.

**Alternatives.** Not applicable.

**Standard practice.** A comparison with dirty-limit theory includes the paramagnetic and spin-orbit terms or states why they are neglected (P-28).

**Strongest reading.** The transition shifts continuously with field and Hc2(T) bends over as expected for a dirty type-II superconductor; the paper's own later statements disagree on whether WHH describes it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; paper: Fig. 4b; C-008
- **Would settle it:** Fit the full WHH form (Pauli and spin-orbit terms) to the Hc2 data and report the parameters with uncertainties.

### D-03: Free-exponent power law captures the phase boundary, n ≈ 3.47

**Claim (verbatim).** "The phase boundary is instead captured by a free-exponent power law ... with n ≈ 3.47" (Abstract; Sec. III, Eq. 3, Fig. 4b)

**Internal evidence.** Fig. 4b shows 15 resolvable points between 1.99 and 2.97 K (fields 0.8 to 5.0 T; my reading) and the free-exponent curve through them (R² = 0.999 stated). My refit with Hc2(0), Tc and n free gives Hc2(0) = 6.56 T, Tc = 3.10 K, n = 3.22, R² = 0.9995 (rms 0.27 kOe); with n held at the paper's 3.47 and only Tc free R² = 0.9989, so n is not determined to better than about ±0.3. No uncertainty on n is quoted. The plotted curve has n of about 3.4 and Hc2(0) of about 6.4 T (my reading). Three free parameters on 15 points make a close empirical fit unremarkable, and the paper says it treats the form only empirically.

**Literature.** None cited; Eq. 3 has no theoretical basis, as the paper says.

**Alternatives.** Any smooth three-parameter form would capture the same points; the full WHH form fits as well (D-05). 'Instead' implies that the other forms fail, which is the question of D-05 and D-11.

**Standard practice.** An empirical fit reports parameter uncertainties and is compared with physically motivated forms of equal parameter count (P-3, P-29).

**Strongest reading.** A three-parameter power law reproduces the plotted Hc2(T) points to about 0.3 kOe; its exponent, about 3.2 to 3.5, is not well constrained.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b

### D-04: Hc2 extracted from the midpoint of the resistive transition

**Claim (verbatim).** "Upper critical field, Hc2 (T ), extracted from the midpoint of the resistive transition at each field" (Fig. 4 caption, p. 3)

**Internal evidence.** Reading the 50% crossing of the Fig. 4a curves gives about 2.70 K at 0.25 T and about 1.8 K at 5 T (consistent with the text's 'data above 1.8 K'). The points plotted in Fig. 4b lie higher: the highest-field point is at 1.99 K, about 0.65 of the normal-state resistance on the Fig. 4a curve, and the lowest-field point at about 3.07 K, about 0.9 of normal-state resistance, i.e. 0.2 to 0.4 K above the midpoint with a criterion that drifts between fields (my reading). Refitting with the points moved to the 50% level changes the free-exponent n from 3.2 to 3.9 and Tc from 3.10 to 2.72 K, while Hc2(0) moves from 6.56 to 6.24 T and ξ(0) from 7.1 to 7.3 nm; the orbital WHH value moves from 10.3 to 10.7 T (my fits).

**Literature.** Not applicable.

**Alternatives.** Another criterion may have been used for some fields, the caption may be inexact, or the points may come from a different cool-down.

**Standard practice.** One criterion, stated as a fraction of normal-state resistance, is applied at every field, and the transition curves are overlaid with the criterion line (P-9, P-27).

**Strongest reading.** The plotted points do not sit at the half-resistance level of the plotted transitions. The headline Hc2(0) and ξ(0) move by under 5% under the half-resistance reading; the exponent and Tc move substantially.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; paper: Fig. 4b
- **Would settle it:** Overlay the criterion line on the Fig. 4a curves and tabulate Tc(H) at 10%, 50% and 90% of R(4.5 K).

### D-05: Not well described by the 'standard BCS model'

**Claim (verbatim).** "Magnetotransport measurements are not well described by the standard BCS model" (Abstract; Sec. III, Eq. 1, Fig. 4b)

**Internal evidence.** The form compared, Eq. (1), is the parabolic law Hc ∝ 1 − t² of the thermodynamic critical field of a type-I superconductor (the paper says so), called 'the BCS/Gorter–Casimir interpolation'; it is not a BCS result for the upper critical field of a dirty type-II superconductor (the BCS-based theory for that is WHH, D-11). The red 'BCS' curve drawn in Fig. 4b does not follow Eq. (1): it matches (1 − t²)/(1 + t²) with H0 about 130 kOe and Tc about 3.18 K (rms 0.8 kOe), whereas Eq. (1) with those parameters would give about 78 kOe at 2 K against about 58 kOe plotted, so the quoted 13.0 T belongs to a different function (my reading and fits). My refit of Eq. (1) to the plotted points gives R² = 0.995 (rms 0.85 kOe, largest residual 2 kOe), not the paper's 0.968, and Hc2(0) = 8.5 T. The parabola is a poorer description than the free-exponent form (rms 0.27 kOe) but not a poor one.

**Literature.** [24] (C-015, abstract only) and [25] (C-016, record only, unverified) were not read in full; the BCS abstract reports specific heats, penetration depths and the energy gap and says nothing of Hc2, and I recall that [25] treats the two-fluid critical field of a type-I superconductor, but no verdict rests on that recollection. C-008 and C-009 (abstracts only) give the theory of Hc2 for dirty type-II superconductors (WHH).

**Alternatives.** Not applicable (a comparison of fitted forms).

**Standard practice.** A model labelled BCS should be the one derived from BCS theory for the quantity fitted (for Hc2, the WHH family), and plotted curves should be the equations stated (P-9, P-29).

**Strongest reading.** A (1 − t²)-type law is not the standard prediction for Hc2; it fits the plotted points less well than the free-exponent form but still with R² = 0.995 in my refit, and the plotted 'BCS' curve is a different function from Eq. 1.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Sec. III, Eq. 1
- **Would settle it:** Fit Eq. (1) as written, and the full BCS-based dirty-limit theory (WHH with spin terms), to the same points and plot exactly the fitted curves, with uncertainties.

### D-06: Extrapolation to µ0Hc2(0) ≈ 6.4 T

**Claim (verbatim).** "...extrapolates to µ0 Hc2 (0) ≈ 6.4 T." (Abstract; Sec. III, Fig. 4b)

**Internal evidence.** 6.4 T is the free-exponent extrapolation from data confined to T ≥ 1.99 K (t ≥ 0.64, so the data cover only 36% of the range from Tc down to zero) and fields up to 5 T; the extrapolated 6.4 T lies 28% above the highest field. The body gives 10.9 T (WHH) and 13.0 T ('BCS') for the other forms and says the extrapolation is model dependent; the Abstract gives one number. My refits of the plotted points give 6.6 T (free exponent), 7.7 T (full WHH with spin terms), 8.5 T (parabola) and 10.3 T (orbital WHH); with the points moved to the half-resistance level (D-04) the free-exponent value is 6.2 T. The statement that 9.8 T measurements agree (D-10) is not shown. The Pauli limit, 1.86 Tc[K] tesla by my recollection (not an opened source; no verdict rests on it), is about 5.8 T for Tc = 3.1 K; the paper does not discuss it.

**Literature.** C-008 and C-009 (abstracts only): the zero-temperature field depends on the paramagnetic and spin-orbit terms, so an extrapolation from t = 0.64 is not anchored.

**Alternatives.** Pauli limiting would lower Hc2(0) below the orbital value and strong spin-orbit scattering would raise it; no point lies below 1.99 K to tell.

**Standard practice.** An extrapolated Hc2(0) is reported with a model-spread uncertainty or replaced by measured transitions at low temperature and high field (P-4, P-15, P-29).

**Strongest reading.** The free-exponent form extrapolates to about 6.4 T; reasonable alternatives give 6 to 13 T, so Hc2(0) is bracketed and not measured.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Sec. III, model-dependence statement; C-008
- **Would settle it:** Measure Hc2(T) down to the dilution-refrigerator base temperature and in fields above 6.4 T, and show the 9.8 T data.

### D-07: Extracted coherence length of 7 nm

**Claim (verbatim).** "The films have an extracted coherence length of 7 nm." (Abstract; Sec. III)

**Internal evidence.** The arithmetic is right: ξ(0) = [Φ0/(2π µ0 Hc2(0))]^½ gives 7.2 nm for 6.4 T, 5.5 nm for 10.9 T and 5.0 nm for 13.0 T (my recomputation). But 'the films' is one measured film whose R□, Tc, power and flow are not given; the value is only as certain as Hc2(0) (D-06; 5.0 to 7.3 nm across forms); it comes from the resistive points of D-04; and the paper later says a resistive transition in a granular film marks phase coherence across columns and not pairing (F-05), which is not the length that the ξ(0) formula defines.

**Literature.** See D-09 for the comparison with C-004.

**Alternatives.** The Ginzburg-Landau length from a dirty-limit Hc2 may differ from the intrinsic pairing length in an inhomogeneous film.

**Standard practice.** A coherence length is quoted with an uncertainty derived from the Hc2 uncertainty and tied to a named film (P-3, P-4, P-20).

**Strongest reading.** ξ(0) is about 5 to 7 nm for the single film measured, depending on the extrapolation, and 7 nm is the largest value.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, ξ(0) formula; paper: Fig. 4b
- **Would settle it:** Hc2(T) down to low temperature for several films of different R□ with a stated criterion, and ξ(0) with its uncertainty for each.

### D-08: Failure of the parabolic form shows the films are not type I

**Claim (verbatim).** "this failure indicates that the films do not follow type-I scaling." (Sec. III, p. 4)

**Internal evidence.** The premise is that the parabolic law (Eq. 1) is the poorest fit (R² = 0.968) and 'deviating from the measured Hc2 at higher fields'. My refit of the plotted points gives R² = 0.995 for the parabola, within 0.005 of the free-exponent form. Eq. (1) is the thermodynamic critical-field law of a type-I superconductor; it is not a form that the upper critical field of a type-II superconductor is expected to follow, so its failure or success says nothing about type-I or type-II. Type-II character follows from the measured Hc2 itself (several tesla, ξ of a few nanometres), a point the paper does not make here.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** The type-II criterion (Hc2 above the thermodynamic field, or κ above 1/√2) is stated and shown (P-14).

**Strongest reading.** The films are type II because Hc2 is in the tesla range; the failure of Eq. (1) is not the evidence for it.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1; paper: Fig. 4b
- **Would settle it:** Compare Hc2(0) with a measured or estimated thermodynamic critical field, or measure Hc1 or the magnetisation loop.

### D-09: 7 nm in agreement with reported reactively sputtered ZrN

**Claim (verbatim).** "in agreement with the 7 nm reported for reactively sputtered ZrN" (Sec. III, p. 4)

**Internal evidence.** The quoted value is the largest of three (7, 5.5 and 5.0 nm); the agreement is with the favoured form only.

**Literature.** C-004 (abstract only, via the OpenAlex record): 300 mm CMOS-compatible HfN and ZrN films with 'critical temperatures up to 5.84 and 7.32 K, critical fields of 1.73 and 6.40 T, and coherence lengths of 14 and 7 nm, respectively'. So the ZrN there has Tc up to 7.32 K, about 2.4 times the 3.1 K of the film here, and Hc2 of 6.40 T, numerically equal to this paper's 6.4 T. In a dirty superconductor ξ(0) varies as the square root of D/Tc (textbook relation, not checked in this run), so equal ξ at different Tc implies different diffusion constants; the paper does not discuss this. Thickness and criterion of C-004 are not in the abstract.

**Alternatives.** Two films with different Tc, thickness and disorder can share ξ by coincidence.

**Standard practice.** A comparison with earlier work lists the Tc, thickness and criterion of the compared films (P-14).

**Strongest reading.** The 7 nm equals the value in C-004 numerically; the films differ in Tc by a factor of 2.4 and the paper's other values are 5.0 and 5.5 nm.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Read ref [8] in full for thickness, criterion, Tc and Hc2 of its ZrN films and tabulate them beside these.

### D-10: Repeat to 9.8 T gave similar results

**Claim (verbatim).** "Measurements repeated in fields up to 9.8 T gave similar results and were again best described by the free-exponent form." (Sec. III, p. 4)

**Internal evidence.** No figure, table or supplement shows these data. Measurements above 6.4 T would test the extrapolation directly: if the transitions persist at 7 to 9.8 T the 6.4 T value is wrong; if none does, the extra data constrain only Tc(H) below 6.4 T. A repeat to 9.8 T 'best described by the free-exponent form' is hard to reconcile with a zero-temperature value of 6.4 T unless the added points lie below that field. No film, temperature range or number of fields is given.

**Literature.** Not applicable.

**Alternatives.** The repeat may have used the same fields (up to 5 T) in another magnet; the sentence does not say.

**Standard practice.** Claims about repeated measurements are accompanied by the data, shown or deposited (P-1, P-10).

**Strongest reading.** The authors report a higher-field repeat that they say agrees; its content is invisible to a reader.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, Hc2 paragraph (data not shown)
- **Would settle it:** Show the 9.8 T transitions and the resulting Hc2(T) points, with the film identified.

### D-11: Not well described by the dirty-limit WHH model

**Claim (verbatim).** "...nor the dirty type-II Werthamer–Helfand–Hohenberg model." (Abstract; Sec. III, Eq. 2, Fig. 4b; Conclusion)

**Internal evidence.** Only the orbital form of WHH was used (Eq. 2 has no Pauli paramagnetism or spin-orbit term, α = 0). My refit of the plotted points gives R² = 0.989 (not 0.983) and Hc2(0) = 10.3 T. With Pauli paramagnetism but no spin-orbit scattering the fit is poor (rms 3.6 kOe); with spin-orbit scattering added (three free parameters: Tc, slope, spin-orbit strength, as for the free-exponent form) it is the best of all forms tried, rms 0.20 kOe against 0.27 kOe for the free-exponent form, with Hc2 at 0.1 K of about 7.7 T. The paper's own text calls the orbital fit 'consistent with dirty-limit orbital pair breaking' (D-02), against the Abstract and Conclusion. The data stop at t = 0.64, where the forms differ little, and no uncertainties are given.

**Literature.** C-008 (abstract only): WHH extended to Pauli spin paramagnetism and spin-orbit scattering; 'spin-orbit scattering counteracts the effects of the spin paramagnetism'. C-009 (abstract only): complete temperature and mean-free-path dependence, with the dirty limit as the leading asymptotic term. The paper cites both for Eq. (2) but uses only the orbital limit. The authors' TiN paper (C-001) also used the orbital relation Hc2(0) = 0.69 Tc |dHc2/dT|.

**Alternatives.** A mismatch with orbital WHH can come from Pauli limiting, spin-orbit scattering, multiband or two-gap effects, granularity and the criterion issue (D-04); none is tested here.

**Standard practice.** A test of WHH uses the full form with spin terms, data to low t, and the Pauli limit stated for comparison (P-28, P-29).

**Strongest reading.** Orbital-only WHH describes the plotted points less well than the power law; the full WHH form describes them at least as well in my refit, so the claim that dirty-limit theory fails is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Sec. III, Eq. 2; C-008
- **Would settle it:** Fit the full WHH form (Pauli plus spin-orbit terms) to the same Hc2(T) points with uncertainties, and extend the data below 1.8 K.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none; D-05 and D-11 were already split in the registry (the Abstract's BCS and WHH halves), so that each part has its own verdict
