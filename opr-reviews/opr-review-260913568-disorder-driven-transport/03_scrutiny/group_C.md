# Group C: Superconductivity and upper critical field

Re-read: pp. 3–5, Eqs. 1–3 and the ξ(0) relation, Fig. 4 (viewed at 100 dpi), refs. 8, 26, 27 (04_references), Pauli-limit source C-010.

### C-01: Field suppresses and broadens the transition

**Check.** Fig. 4a shows R/R4.5K for 0.25–5 T: transitions shift down and broaden with field, consistent with a type-II film. Which film is shown (R□, flow, column width) is not stated (P-40), nor the field orientation (P-24, P-46); zero resistance at low field is visible in Fig. 4a.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Parabolic form fails, so the films do not follow type-I scaling

**Claim (verbatim).** "The parabolic form (Eq. 1) is the poorest description (R2 = 0.968), deviating from the measured Hc2 at higher fields; this failure indicates that the films do not follow type-I scaling." (p. 4)

**Internal evidence.** The parabolic curve in Fig. 4b does lie above the data below ≈ 2.2 K. That this fit fails is shown. The inference is a non sequitur: the paper itself says Eq. 1 is also the BCS/Gorter–Casimir interpolation used for type-II Hc2, so its failure does not test type-I against type-II behaviour; and a film with Hc2 of several tesla is not type I on any reading.

**Literature.** Refs. 24, 25 are the textbook sources for Eq. 1 (not opened; not needed for this point).

**Alternatives.** Not applicable.

**Standard practice.** P-37, P-38: R² is not a model-comparison criterion between models with different parameter counts.

**Strongest reading.** Eq. 1 describes Hc2(T) worst of the three forms over 2.0–3.1 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (Eq. 1 described as the BCS/GC interpolation), p. 4, Fig. 4b
- **Would settle it:** removing the type-I inference, or stating what scaling test is meant.

### C-03: Fit qualities and n = 3.47

**Claim (verbatim).** "The WHH model performs better (R2 = 0.983), consistent with dirty-limit orbital pair breaking, while the free-exponent form gives the closest description of the data (R2 = 0.999) with n = 3.47." (p. 4)

**Internal evidence.** Fig. 4b shows ~30 points from ≈ 2.0 to 3.1 K (T/Tc ≈ 0.65–1) and the three curves; the free-exponent curve follows the points closely, and WHH and parabolic curves rise above them below ≈ 2.2 K. Check: with Hc2(0) = 6.4 T and n = 3.47, Eq. 3 gives ≈ 5.0 T at 2.0 K, matching the lowest-T point (≈ 50 kOe). The WHH value 10.9 T implies |dHc2/dT| at Tc ≈ 10.9/(0.69 × 3.1) ≈ 5.1 T/K, close to the average slope of the data (≈ 4.5 T/K from 3.1 to 2.0 K). The stated values are consistent with the figure. No residuals, no uncertainties on n, and R² does not penalise Eq. 3's extra parameter, which the paper acknowledges (p. 4). One further point: in Fig. 4a the 5 T curve reaches R/R4.5K ≈ 0.5 only near 1.8 K, while the highest-field point in Fig. 4b sits near 2.0 K; the midpoint criterion relative to which normal-state resistance is not stated (low confidence, read from the figure).

**Literature.** Refs. 26, 27 could not be opened beyond their records [C-004, C-005].

**Alternatives.** Not applicable to the fit values themselves.

**Standard practice.** P-36–P-39: a three-parameter empirical form on data covering only T/Tc ≥ 0.65 will fit closely; an information criterion and parameter uncertainties are expected.

**Strongest reading.** As stated, over 2.0–3.1 K for one film.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Hc2(T) not described by BCS nor WHH

**Claim (verbatim).** "Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model." (Abstract)

**Internal evidence.** In Fig. 4b both the parabolic (BCS/GC) and the orbital WHH curves overshoot the data below ≈ 2.2 K; that much is shown. The WHH form used (Eq. 2) contains only orbital pair breaking: no spin-paramagnetic (Maki α) or spin–orbit (λso) term. The measured Hc2 at 2.0 K is already ≈ 5 T. The weak-coupling Pauli limit for Tc ≈ 3.1 K is Hp ≈ 1.84 T/K × 3.1 K ≈ 5.7 T [C-010]. The orbital WHH extrapolation (10.9 T) is nearly twice Hp, and even the free-exponent value (6.4 T) exceeds it. Data approaching Hp at T/Tc ≈ 0.65 is the regime where paramagnetic limiting flattens Hc2(T) below the orbital WHH curve, which is the deviation the paper reports.

**Literature.** Ref. 26, which the paper cites for Eq. 2, is by its title the WHH paper on "electron spin and spin-orbit effects" [C-004]; its full text was not reached, so the size of those terms was not checked there. C-010 gives the Pauli-limit formula and states that a spin-singlet superconductor follows Hc2 < Hp except in special cases.

**Alternatives.** (1) Pauli paramagnetic limiting, included in the full WHH theory, not tested. (2) Inhomogeneity or a distribution of Tc across columns, which distorts midpoint Hc2(T). (3) The criterion (midpoint) affecting curvature (P-8). None is examined.

**Standard practice.** P-11 and P-45: an extrapolated Hc2(0) above Hp should be compared with Hp, and the WHH fit should include α and λso before concluding that WHH fails. P-46: field orientation not given.

**Strongest reading.** The orbital-only WHH form and the parabolic form overestimate Hc2 below ≈ 2.2 K for this film; whether WHH with spin paramagnetism describes the data was not tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 2, Fig. 4b, Tc ≈ 3.1 K; C-010
- **Would settle it:** a WHH fit with free Maki parameter α and spin–orbit λso, ideally with Hc2 data below 1.8 K (dilution refrigerator) to anchor the low-temperature end.

### C-05: Free-exponent law, n ≈ 3.47, µ0Hc2(0) ≈ 6.4 T

**Claim (verbatim).** "The phase boundary is instead captured by a free-exponent power law ... with n ≈ 3.47, and extrapolates to µ0Hc2(0) ≈ 6.4 T." (Abstract)

**Internal evidence.** The fit over 2.0–3.1 K is shown (C-03). The extrapolated value depends on the model: the paper's own text gives 6.4, 10.9 and 13.0 T for its three forms and says "none of them is anchored near T = 0" (p. 4). The abstract states 6.4 T without that caveat. The measured value at 2.0 K (≈ 5 T) makes 6.4 T close to a lower bound for this criterion. No uncertainty is given for n or Hc2(0) (P-3, P-39). The 9.8 T data said to confirm this are not shown (C-06). Measurements below 1.8 K, which the authors had for some films (dilution refrigerator, p. 2), are not used here.

**Literature.** C-010 (Pauli limit ≈ 5.7 T for this Tc), see C-04.

**Alternatives.** Any flattening mechanism (spin limiting, inhomogeneity) produces n > 2 over this range; the empirical n carries no mechanism.

**Standard practice.** P-4, P-36, P-39.

**Strongest reading.** Over T/Tc ≈ 0.65–1, Hc2(T) of one film follows Eq. 3 with n ≈ 3.5; Hc2(0) lies between ≈ 5 T (measured at 2.0 K) and the model extrapolations, with 6.4 T the lowest of them.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: p. 4 (model-dependent extrapolations), Fig. 4b
- **Would settle it:** Hc2(T) measured down to T/Tc ≲ 0.3 on the same film.

### C-06: Repeat to 9.8 T gave similar results

**Claim (verbatim).** "Measurements repeated in fields up to 9.8 T gave similar results and were again best described by the free-exponent form." (p. 4)

**Internal evidence.** Asserted without evidence; no data, fit values or Hc2(0) from this measurement are given. If fields up to 9.8 T were applied at ≥ 1.8 K, the data would directly show whether Hc2(1.8 K) exceeds 6.4 T, which would test the extrapolation.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-1, P-40.

**Strongest reading.** None beyond the statement.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** the 9.8 T data and fit parameters.

### C-07: ξ(0) ≈ 7 nm

**Claim (verbatim).** "The films have an extracted coherence length of 7 nm." (Abstract)

**Internal evidence.** Recomputed: ξ = [Φ0/(2π µ0Hc2(0))]^1/2 with Φ0 = 2.068 × 10⁻¹⁵ Wb gives 7.2 nm for 6.4 T, 5.5 nm for 10.9 T and 5.0 nm for 13.0 T, matching the paper's 7, 5.5 and 5.0 nm. The arithmetic is right. The value depends on the choice of extrapolation (C-05), and it is for one film (Fig. 4), while the abstract says "the films". No uncertainty is given.

**Literature.** See C-08.

**Alternatives.** Not applicable.

**Standard practice.** P-4 (model uncertainty not propagated into ξ), P-40.

**Strongest reading.** For the Fig. 4 film, ξ(0) ≈ 5–7 nm depending on the extrapolation used.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: p. 4 (three ξ values), Fig. 4
- **Would settle it:** Hc2 data to low T/Tc on more than one film.

### C-08: Agrees with 7 nm for reactively sputtered ZrN

**Check.** Ref. 8's abstract reports ZrN with Tc up to 7.32 K, critical field 6.40 T and coherence length 7 nm [C-003], so the citation is accurate. Because ξ is computed from Hc2(0), the agreement is a restatement of equal Hc2(0) values (6.4 T here and in ref. 8), reached by a film with less than half the Tc, i.e. a much steeper dHc2/dT. Noted for the reader; the citation itself is sound.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: ξ ≪ column width, so superconductivity develops within columns

**Claim (verbatim).** "This is several times smaller than the columnar widths of ≈ 25 nm measured by SEM, indicating that superconductivity develops within individual columns rather than averaging across them." (p. 4)

**Internal evidence.** The ratio is ≈ 3.5 (7 nm vs ≈ 25 nm; ≈ 5 with the WHH value). ξ being smaller than a grain is a condition under which pairing can be local; it is not evidence that superconductivity is confined to columns. The Fig. 4 film reaches zero resistance, so supercurrent crosses the column boundaries. In the dirty limit ξ(0) is itself shortened by the mean free path, which in such films is set largely by the same boundaries and defects. The column width of the Fig. 4 film is not given; "≈ 25 nm" is a typical value from Fig. 3d (range 21–34 nm). No measurement that distinguishes granular from homogeneous superconductivity (e.g. Josephson-coupled behaviour in Jc(H), angle dependence of Hc2, Tc distribution, local probes) is reported.

**Literature.** None cited.

**Alternatives.** A homogeneous dirty superconductor with ξ shorter than the grain size, coupled strongly across boundaries, gives the same numbers.

**Standard practice.** P-6, P-10: one ratio, without an independent measurement.

**Strongest reading.** ξ(0) is a few times smaller than the typical column width.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: p. 4, Fig. 3d, Fig. 4a (zero resistance)
- **Would settle it:** a measurement sensitive to intergrain coupling, such as the field and angle dependence of the critical current, on films with different column widths.

### C-10: Strong (111) texture and type-II behaviour

**Check.** Fig. 2 shows (111) dominant in all films, including the superconducting 788 Ω/□ film, and Fig. 4 shows type-II behaviour. "Strong" texture is not quantified (symmetric scan only, P-32), which is acceptable for a qualitative statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07 and C-09 (E-03)
- Registry changes made in this phase: none
