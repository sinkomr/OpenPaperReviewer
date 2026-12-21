# Group D: Relaxation and aging

Passages re-read: Sec. III D 1 to 3 (p. 5-6); Figs. 4, 5 (p. 5) and 6 (p. 6), cropped at 300 to 400 dpi.

### D-01: Steps at the halting temperatures

**Check.** Fig. 4 shows the ZFC curve taken with 1 h halts lying on the reference ZFC curve except for an upward step at each of 10, 15, 20 and 25 K, after which it rejoins the reference a few kelvin higher. The steps are several line widths high at 15 to 25 K and smaller at 10 K. The magnetization grows during an isothermal wait in field, which is slow relaxation below Tf, as the sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4 shows a step in the ZFC curve at each of the four halting temperatures.

### D-02: Stretched-exponential parameters

**Claim (verbatim).** "τ =2797 and 3411 s, β=0.35 and 0.354 for tW =100 and 5000 s respectively" (Sec. III D 2, p. 5)

**Internal evidence.** The fits in Fig. 5(a) follow both data sets over 15 000 s, and M0 − Mg = 0.043 and 0.045 emu/g match the first points. No uncertainties are given (P-3), and the parameters are strongly correlated for a curve that has not levelled off. Three features are not addressed (P-15):

- The tw = 5000 s curve lies about 4 % above the tw = 100 s curve from the first point on. Aging makes an older state respond more slowly, not more [C-005]; this looks like an offset between runs.
- The ZFC magnetization at 5 K in 50 Oe is 0.043 to 0.047 emu/g here, after up to 15 000 s, but ≈ 0.075 emu/g on the ZFC warming curves of Figs. 2, 4 and 8: a factor of about 1.7 between readings of nominally the same state.
- The inset of Fig. 5(b) shows M(t)/M(0) rising by ≈ 28 % in 15 000 s for tw = 3000 s under the same stated conditions, against ≈ 4 % here.

**Literature.** Eq. 5 is the usual form [C-013].

**Alternatives.** Different crystals, orientations, residual fields or time origins between runs would give such differences; the paper states none of these.

**Standard practice.** Fit uncertainties, and the sample and field history of each run (P-3, P-5, P-19). The paper uses the values only to place β between 0 and 1, which the gaps do not change.

**Strongest reading.** The ZFC magnetization at 5 K relaxes slowly and non-exponentially over 10⁴ s; Eq. 5 with β ≈ 0.35 and τ of a few thousand seconds describes each run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(a); paper: Fig. 5(b) inset; paper: Fig. 2
- **Would settle it:** fit uncertainties, and which crystal, orientation and field history each relaxation run used.
- **Summary:** The fits describe the curves, but no uncertainties are given and the magnetization scale disagrees with Fig. 2 and with the inset of Fig. 5(b).

### D-03: β matches values for glassy systems

**Check.** β ≈ 0.35 lies between 0 and 1. Ref. [19], opened here, reports 0.5 to 0.6 for its system and describes values between 0 and 1 as the range found in glassy systems [C-013]; Refs. [53] and [54] were not opened. The statement is a loose comparison and holds as such. A stretched exponential with 0 < β < 1 describes any relaxation with a broad spread of relaxation times, so the match does not by itself identify a spin glass, and the sentence does not say it does.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III D 2, p. 5; C-013
- **Summary:** β ≈ 0.35 is inside the 0 to 1 range reported for glassy systems.

### D-04: S(t) maximum at 3000 s

**Claim (verbatim).** "the S(t) curve exhibits a maximum at 3000 s for the ZFC magnetic relaxation performed after a waiting time of 3000 s" (Sec. III D 2, p. 6)

**Internal evidence.** Fig. 5(b) shows one bell-shaped curve with its maximum at t ≈ 3100 to 3200 s, beside a dashed line labelled 3000 s. Two things about it (P-8, P-21):

- It has no visible scatter. The raw M(t) of Fig. 5(a) scatters by about ±1 × 10⁻⁴ emu/g, some 6 % of the total change, so a point-by-point logarithmic derivative would be dominated by noise. S(t) therefore comes from a smoothed or fitted curve; the paper does not say how.
- Its shape is that of the logarithmic derivative of Eq. 5: S ∝ x e^(−x) with x = (t/τ)^β, which peaks at x = 1, that is at t = τ. With τ = 3190 s and β = 0.225 this gives S/Smax = 0.63 at 19 s and 0.83 at 3.6 × 10⁴ s; the plotted end points give 0.635 and 0.83.

If S(t) is the derivative of a fitted Eq. 5, its maximum is the fitted τ of this run and not a separately observed feature.

**Literature.** In aging experiments the rate is taken from the measured curves [C-005].

**Alternatives.** A heavily smoothed numerical derivative would also be smooth, but would not be expected to follow x e^(−x) at both ends.

**Standard practice.** State how S(t) was computed (P-8, P-9).

**Strongest reading.** For tw = 3000 s the relaxation is described by a stretched exponential with a characteristic time of ≈ 3100 s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(b); paper: Fig. 5(a); paper: Eq. 5, p. 5
- **Would settle it:** S(t) computed directly from the measured M(t), with the procedure stated.
- **Summary:** A maximum near 3100 s is plotted, but the noise-free curve matches the derivative of the fitted Eq. 5, whose maximum is the fitted τ by construction.

### D-05: The system ages and remembers the waiting time

**Claim (verbatim).** "This denotes that the system is in non-equillibrium state, which continuously ages below the freezing temperature and retains a memory of the waiting time." (Sec. III D 2, p. 6)

**Internal evidence.** The inference needs the maximum of S(t) to follow tw. One waiting time is shown (D-04). The paper's fits for the other two give τ = 2797 s for tw = 100 s and 3411 s for tw = 5000 s (D-02); for Eq. 5 the maximum of S is at t = τ. The characteristic time is thus about 3000 s for all three runs while tw changes by a factor of 50, so the agreement with tw = 3000 s does not show that the maximum tracks tw. τ rises by about 20 % from the shortest to the longest wait, the direction aging gives.

**Literature.** In a spin glass the inflection of the relaxation occurs "at times t of the order of tw itself", shown by families of curves for several tw [C-005]. A weak tw dependence of the ZFC magnetization is described as characteristic of superparamagnets, and its aging as the decisive evidence for spin-glass dynamics [C-001].

**Alternatives.** An age-independent distribution of relaxation times centred near 3000 s gives the same Fig. 5(b); nothing excludes it (P-6).

**Standard practice.** The claim needs S(t) from measured data at three or more waiting times (P-25).

**Strongest reading.** The system is out of equilibrium and relaxes slowly at 5 K. That it ages is shown independently by the dips after zero-field stops (E-02), so the conclusion's "aging phenomena" stands and the severity is Minor. A memory of the waiting time in the relaxation is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); paper: Sec. III D 2, p. 5 (fitted τ values); C-001; C-005
- **Would settle it:** S(t) from the measured ZFC relaxation at tw = 100, 1000 and 10 000 s on one crystal.
- **Summary:** One waiting time is shown, and the fitted τ is about 3000 s for tw of 100, 3000 and 5000 s alike, so tracking of tw is not demonstrated.

### D-06: TRM exponents n

**Check.** The inset of Fig. 6(a) shows the three TRM decays with fits that follow the data, labelled n = 0.86, 0.865, 0.853. Slopes read from the log W against log t panels are −0.87 ± 0.03 (10 and 15 K, between log t = 2.5 and 4.1) and −0.84 ± 0.03 (25 Oe), in agreement. No fit uncertainties are given; the W(t) data scatter widely beyond log t ≈ 3.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The fits in Fig. 6 follow the data and the slopes read from the plots agree with the stated n.

### D-07: n almost independent of temperature and field

**Claim (verbatim).** "The analysis implies that n is almost independent of the measuring temperature and applied field." (Sec. III D 3, p. 6)

**Internal evidence.** Four values: 0.86, 0.865, 0.853 at 5, 10, 15 K in 50 Oe and 0.869 at 10 K in 25 Oe, a spread of 0.016. The temperatures are 0.11 to 0.33 of Tf, and the two fields differ by a factor of two. No uncertainties are given (P-3), though the spread is smaller than the ±0.03 with which a slope can be read from Fig. 6.

**Literature.** In the comparison system of Ref. [56], n was near 1 at low temperature (1.01 at 0.20 T*) and rose on approaching the freezing temperature (1.24 at 0.69 T*, 1.50 at 0.72 T*) [C-006]. The range measured here stops well short of that (P-29).

**Alternatives.** Not applicable.

**Standard practice.** A statement of independence should cover the range where dependence would be expected.

**Strongest reading.** Between 5 and 15 K and between 25 and 50 Oe, n = 0.85 to 0.87.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-006
- **Would settle it:** n(T) up to about 0.8 Tf and n(H) over at least a decade of cooling field, with uncertainties.
- **Summary:** n is constant at 0.85 to 0.87, but only up to a third of Tf and over a factor of two in field.

### D-08: Constant n as a signature of a canonical spin glass

**Claim (verbatim).** "This is a signature of a canonical spin glass, in contrast to cluster spin glass , where n changes with changing the temperature and field" (Sec. III D 3, p. 6)

**Internal evidence.** The only evidence is D-07, read through Refs. [55] and [56].

**Literature.** Ref. [55] is a Monte Carlo study of dipolar-coupled nanoparticles in which n depends on particle density [C-007, abstract]. Ref. [56], read as a preprint [C-006], does not support the use made of it. (i) It contrasts a varying n with "a true spin-glass or a system of strongly interacting particles with fixed diameter and concentration": a constant n is shared by a spin glass and by interacting clusters of fixed size. (ii) In its phase-separated system n was "always of the order of 1" at low temperature and low field and rose as the freezing temperature was approached (measured at 0.69 and 0.72 T*), a range not measured here (D-07). (iii) It reports that the authors of [55] took n ≥ 1 as the signature of a spin-glass phase; the present n is 0.86.

**Alternatives.** Interacting ferromagnetic clusters of fixed size and density would give a constant n; nothing in the paper excludes them (P-7).

**Standard practice.** A criterion from a model of particle assemblies needs a reason why it carries over to atomic spins, and a test over the range where the cases differ (P-29).

**Strongest reading.** The thermoremanent decay follows Eq. 6 with n ≈ 0.86 at low temperature. No classification follows from it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III D 3, p. 6; paper: Fig. 6; C-006; C-007
- **Would settle it:** n(T) up to near Tf, with a direct measure of the size of the correlated regions (diffuse neutron or small-angle scattering).
- **Summary:** The cited source says constant n is shared by spin glasses and fixed-size interacting clusters, saw n rise towards freezing, and ties spin-glass behaviour to n ≥ 1.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02 (E-03); D-08 (F-01)
- Registry changes made in this phase: none
