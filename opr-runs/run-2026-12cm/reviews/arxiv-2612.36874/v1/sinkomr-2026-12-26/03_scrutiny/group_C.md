# Phase 3: Group C

### C-01: AMR up to 130% and large parallel MR

**Check.** Fig. 6c shows about 131% at 10 K, 9 T (S001), Fig. 6d about 102% (S111), and Fig. 7a,b show parallel MR of 285% and 750% at 2 K. The supplement's S001 data give a smaller AMR (C-03).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Figs. 6 and 7; the 130% is the S001 maximum.

### C-02: larger than in magnetic materials

**Check.** The AMR here compares field perpendicular and parallel to the film in a high-mobility conductor, an orbital effect. Ferromagnetic AMR depends on magnetization direction; refs [70–72] were not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** Compare with orbital AMR in high-mobility non-magnetic conductors.
- **Summary:** The numbers may be larger, but the quantities are not comparable.

### C-03: calculated AMR matches Fig. 6

**Check.** Fig. S3c gives about 113% at 10 K (peak 118% at 8 K) against 131% in Fig. 6c. Parallel MR at 10 K, 9 T is about 43% in Fig. 7a and S3a but 27% in Fig. S4b (stated in the text). MR = 193% and MR// = 27% give 131%; MR = 203% and 43% give 112%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 6c, 7a, S3, S4b
- **Would settle it:** State which cool-down or device each figure shows and give the spread.
- **Summary:** The peak position agrees; the magnitude does not, and two parallel-field values are reported for one condition.

### C-04: cosine Hall response

**Check.** Fig. 6e,f show cos θ1 behaviour with zero crossing at 90°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 6e,f.

### C-05: classical linear MR is only two-dimensional

**Claim (verbatim).** "the classical disorder mechanism applies only to two-dimensional systems" (III B, p. 12)

**Internal evidence.** Stated with refs [25,73] and used to set aside classical disorder for the parallel MR.

**Literature.** Kisslinger et al. write that on transfer to a three-dimensional material the mechanism is expected to remain valid [C-005]. Parish and Littlewood's network is two-dimensional and they leave three dimensions to further work [C-006]. Song et al. predict linear transverse MR in three-dimensional metals from guiding-centre diffusion [C-008].

**Alternatives.** Classical mechanisms in a thick inhomogeneous conductor remain open.

**Standard practice.** A cited limit should match what the source says (P-4).

**Strongest reading.** The specific network model of [25] is two-dimensional.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-005, C-006, C-008; paper: p. 12
- **Would settle it:** Remove the exclusion, or test the parallel MR against three-dimensional classical models.
- **Summary:** A cited source says the opposite, and the channel is not shown to be two-dimensional.

### C-06: Rxy ≈ 0 rules out classical MR in parallel field

**Claim (verbatim).** "This makes the classical disorder mechanism invalid in parallel field" (III B, p. 12)

**Internal evidence.** Fig. 6e,f show Rxy ≈ 0 at θ1 = 90°. That is the average transverse voltage with no normal field component.

**Literature.** Local Hall fields from current components not parallel to B, which inhomogeneity produces, average out in Rxy but still change Rxx [C-005].

**Alternatives.** Note that θ1 = 90° in Fig. 6b puts B along the current, a longitudinal geometry. Current jetting, contact geometry and multiband or three-dimensional orbital effects are not examined.

**Standard practice.** Exclusion needs a measurement or model that distinguishes the mechanisms (P-4).

**Strongest reading.** No net Hall voltage accompanies the parallel MR.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b,e,f; C-005
- **Would settle it:** Vary contact geometry and current direction, and compare thick reduced SrTiO3 without a film.
- **Summary:** A vanishing average Hall signal does not remove local current distortion.

### C-07: parallel MR from interlayer phase coherence

**Claim (verbatim).** "The parallel-field MR can be attributed to the interlayer phase-coherent transport" (abstract; pp. 12-13)

**Internal evidence.** Eq. (4) fits Δσ// (Fig. 7c,d) with α// up to 4×10⁵ (Fig. 7f). Δσ// reaches −28 and −44 S, about 10⁶ G0. The paper says α// should equal α, finds it about one fifth at low temperature (about 1/20 to 1/40 at 30 K, Figs. 3, 7f), and ascribes this to anisotropic mass. An MR of 285–750% is a resistance change of order the resistance itself in a film whose sheet conductance is about 10⁶ G0, where interference corrections are a fraction of order 10⁻⁶ per channel.

**Literature.** In the source of Eq. (4) the prefactor is 1/2 or −1, and d is the thickness of one film [C-002].

**Alternatives.** Orbital MR of a thick anisotropic conductor, current-path effects and classical disorder MR. None is excluded (C-05, C-06). The in-plane anisotropy of Rs (Fig. 9c) is also outside a formula that depends only on the in-plane field magnitude.

**Standard practice.** A localization interpretation needs a correction of quantum size and a diffusive regime, l ≪ Lφ; here l is micrometres and Lφ tens of nanometres (P-11, P-13).

**Strongest reading.** The logarithmic form describes the curve shapes.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** C-002; paper: Fig. 7c,d,f, p. 12
- **Would settle it:** Show a parallel-field signal of order e²/h in a diffusive film with measured thickness; test the present MR against three-dimensional orbital models.
- **Summary:** The required prefactor exceeds the theory's by about 10⁵–10⁶ and the diffusive condition fails.

### C-08: Eq. (4) reproduces the curves

**Check.** Fig. 7c,d fit lines follow most curves; S111 at 2 K departs visibly near 9 T. The paper says a fit with β = d/(16l) failed, yet Eq. (4) contains only the product βd², so with βd² free that substitution cannot change the fit quality unless d was fixed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A three-parameter logarithm follows the data; this says nothing about mechanism.

### C-09: Lφ agrees between analyses

**Check.** Eq. (4) depends on B only through e²βd²B²Lφ²/ħ², so a parallel-field fit can determine α// and βd²Lφ², not βd² and Lφ separately. The paper reports both (Fig. 8a,b) and says βd² was a single fit parameter without saying how Lφ was fixed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (4), Fig. 8a,b
- **Would settle it:** State which parameters were free and give the covariance.
- **Summary:** Eq. (4) cannot give an independent Lφ; if Lφ was taken from WAL the agreement is not a test.

### C-10: interlayer spacing of at least 18.5–49 nm

**Claim (verbatim).** "The interlayer transport analysis yields an interlayer-spacing lower bound of 18.5–48.9 nm" (abstract; p. 13; Fig. 8c)

**Internal evidence.** dmin = (3βd²)^0.5 from βd² of Fig. 8b and β ≤ 1/3; the arithmetic reproduces 49 nm at 2 K and 18 nm at 100 K. βd² is separable from Lφ only if Lφ is fixed (C-09). The upper bound sets β = (0.4 nm)/(16 l) while solving for d, giving about 40 µm, which is not self-consistent with β = d/(16 l).

**Literature.** β ≤ 1/3 is the single-film limit; for two coupled layers the source gives a β that tends to 1 for strong coupling and to 0 for weak coupling [C-002]. With β ≤ 1 the same arithmetic gives a lower bound of about 11–28 nm (S001), not 18.5–48.9 nm, and with β → 0 the upper bound built on d/(16 l) no longer applies. This alone would not remove a bound far above the plane spacing; the failure of the model (C-07) and the parameter degeneracy (C-09) do.

**Alternatives.** Since the fitted curve is not shown to be an interference effect (C-07), βd² need not measure any length.

**Standard practice.** A length bound should carry the model's uncertainty (P-2, P-13).

**Strongest reading.** If Eq. (4) applied to a single film of thickness d with Lφ as used, d would exceed some tens of nanometres.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-07, C-09
- **Basis:** paper: Fig. 8b,c; C-002
- **Would settle it:** An independent thickness measurement; a parallel-field analysis in a regime where the theory holds.
- **Summary:** The bound rests on a model that does not apply, a parameter that cannot be separated, and a single-film limit for β.

### C-11: several layers behave as two

**Claim (verbatim).** "indicating that several adjacent conducting layers can be equivalently treated as two layers with a larger separation" (abstract; p. 13; conclusion)

**Internal evidence.** Introduced as one plausible picture (p. 13) to reconcile dmin with the 0.4 nm plane spacing, then stated as an indication in the abstract. The check in Fig. 8e sets d = t and finds β inside bounds up to 50 K; at 100 K β exceeds 1/3.

**Literature.** No cited work shows a doped perovskite behaving as two coherent sheets at this separation.

**Alternatives.** A single thick three-dimensional channel needs no such construction.

**Standard practice.** A structural picture needs an observation that distinguishes it (P-4).

**Strongest reading.** None beyond a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-10
- **Basis:** paper: p. 13, Fig. 8d,e; C-002
- **Would settle it:** Depth profile of the carriers, or quantum oscillations showing two decoupled sheets.
- **Summary:** The picture is inferred only from a bound that does not hold.

### C-12: conduction extends into the substrate

**Check.** The density and mobility argue for conduction well beyond the interface (A-05), as in reduced substrates [C-001]. The thickness values come from t = (C εr μ)^0.5 [78], which could not be read; the depth is not measured and may be much larger than 590 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 14
- **Would settle it:** Back-thinning or depth-resolved measurement.
- **Summary:** Extension into the substrate is likely; the stated depth is not established.

### C-13: α matches γα//

**Check.** In Fig. S4e (S001), γα// against α is about 0.6 against 2.0×10⁶ at 2 K, 0.25 against 0.05 at 20 K and 0.1 against 0.8 at 30 K; S111 (S4f) differs by up to a similar factor.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: supp. Fig. S4e,f
- **Would settle it:** Plot the ratio γα///α with uncertainties.
- **Summary:** The plotted quantities differ by factors of up to about 8, in both directions.

### C-14: mass anisotropy explains α// < α

**Claim (verbatim).** "This hints that the difference between α and α// can be attributed to the anisotropic effective mass of electrons" (supp. 3; p. 13)

**Internal evidence.** Rests on C-13. γ, from angle scaling of MR, ranges from 2 to 8 between 2 and 100 K; a mass ratio γ² of up to 64 changing with temperature is not explained.

**Literature.** [42] uses the same scaling in a van der Waals semimetal [C-007], a different material.

**Alternatives.** α and α// are both fit multipliers of signals that are not shown to be quantum corrections.

**Standard practice.** An independent mass measurement would be needed (P-4).

**Strongest reading.** The perpendicular MR curves at different angles collapse under field scaling.

**Weight.** Neither the abstract nor the conclusion (Sec. IV) uses γ or a mass anisotropy, and the supplement says it needs further study. Dropping C-13 and C-14 leaves those passages as they stand; the verdict on C-07 rests on the size of α// and the regime.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-13
- **Basis:** paper: supp. 3, Fig. S4; C-007
- **Would settle it:** Angle-resolved quantum oscillations.
- **Summary:** The premise α ≈ γα// is not borne out and no independent mass anisotropy is shown.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 5 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07, C-10
- Registry changes made in this phase: none
