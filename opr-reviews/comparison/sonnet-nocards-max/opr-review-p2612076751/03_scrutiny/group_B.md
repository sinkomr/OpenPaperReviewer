# Phase 3: Group B, zero-field resistivity and magnetoresistance

Figures re-read for this group: Fig. 2(a)-(c), Fig. S2, Sec. S2. Recomputed numbers are in `07_verification.md`, section 2.

### B-01: resistivity "semiconductor-like"

**Claim (verbatim).** "The electrical resistivity exhibits semiconductor-like behavior" (Abstract; Sec. III.B, Fig. 2(a))

**Internal evidence.** Fig. 2(a): at 0 T the resistivity is 4.55 mOhm cm at 300 K, rises on cooling to a broad maximum of about 8.35 at about 35 K (my reading of the figure; the text says "around 30 K", and the factor below is the same for either), then falls to about 4.5 at 2 K. The 3 T and 8 T curves keep this shape with the maximum at about 45 and 55 K. So the resistivity rises on cooling only between 300 and 35 K, by a factor of 1.8, and falls on cooling below 35 K; its value at 2 K equals that at 300 K. An activated law fitted to the 300 K and 35 K readings gives an activation energy of about 2 meV (gap about 4 meV; my arithmetic from two readings), whereas the paper's own 27 meV gap would give a change of about 50 over the same range. The optical Drude weight rises on cooling (Fig. 5(b), E-02), so the rise of the resistivity between 300 and 35 K is not carrier freeze-out. The text itself ascribes the maximum to a crossover to "metallic transport associated with small Fermi pockets" and adds crystal-field scattering. The abstract does not say that the semiconducting description holds only above about 35 K.

**Literature.** [6] (C-011) describes a similar broad maximum near 40 K in HoPdBi by two parallel channels, one metallic and one activated, plus crystal-field scattering; it is not described there as a simple semiconductor.

**Alternatives.** A degenerate low-carrier semimetal with temperature-dependent mobility, an impurity band, a parallel conduction channel, or crystal-field and spin-disorder scattering each give a maximum of this kind. The paper separates none of them (no Arrhenius analysis, no non-magnetic reference, one crystal).

**Standard practice.** A semiconductor-like label is normally backed by an Arrhenius analysis and a stated temperature range (P-3, P-7). The field dependence of the maximum is shown but not analysed.

**Strongest reading.** Above about 35 K the resistivity rises on cooling, by a modest factor of 1.8, and below it falls: a crossover of a low-carrier semimetal or bad metal, not activated semiconducting behaviour over the whole range.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Sec. III.B; C-011
- **Would settle it:** An Arrhenius analysis of ln(rho) against 1/T over 35-300 K on more than one crystal, with the Hall density of the same crystals.

### B-02: magnetoresistance observations

**Check.** Fig. 2(b),(c) agree with the description. At 2 K the transverse MR peaks at about +14% near 0.7 T, falls to about -10.5% near 4.5 T and returns to about -3.7% at 9 T (-2.5% at the last point, near 9.5 T; still negative); the longitudinal MR peaks at about +9.5%, dips to about +1.5% near 2.5 T and rises to about +27% at 9 T ("nearly 30%"). Two points are looser than the text: the upturn starts near 4.5 T for the transverse curve but near 2.5 T for the longitudinal one, and the 2.5 K longitudinal curve (about -15% at 3 T) differs from the 2 K curve (about +2% at 3 T) by 17 percentage points for a 0.5 K step, without comment. The two geometries have different current directions, and the number of crystals and contact sets is not stated (P-9, P-18, P-19).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: chiral anomaly unlikely

**Claim (verbatim).** "negative magnetoresistance is observed in both transverse and longitudinal configurations with comparable magnitude, indicating that the chiral anomaly is unlikely to be its origin" (Sec. III.B, pp. 4-5; the quote runs over a page break in the PDF text)

**Internal evidence.** Fig. 2(b),(c): between 4 and 30 K the negative MR is about -26 to -29% (transverse) and -11 to -17% (longitudinal): same sign and order of magnitude, with the transverse value the larger by about a factor two. At 2 K the longitudinal MR is positive at all fields. A chiral-anomaly term would make the longitudinal MR the more negative of the two; the data show the opposite.

**Literature.** Current jetting can give an apparent negative longitudinal MR in high-mobility semimetals [C-017, abstract level]. It would make the longitudinal MR more negative, so it does not weaken the exclusion here.

**Alternatives.** Suppression of spin-disorder scattering and field-induced band changes are the other candidates for the negative MR; the claim does not need to separate them, and the paper's own calculation gives a trivial band order (F-01).

**Standard practice.** An angular scan from B perpendicular to I to B parallel to I would settle a chiral term; for a hedged exclusion, two fixed geometries are enough (P-7, P-24).

**Strongest reading.** The negative MR is not specific to B parallel to I, so a dominant chiral-anomaly contribution is unlikely. "Comparable magnitude" holds to within a factor of two and only above 2.5 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: high-field upturn taken to indicate a Fermi-surface modification

**Claim (verbatim).** "the high-field upturn of the magnetoresistance above about 4 T is somewhat unexpected because spin-disorder scattering should be substantially reduced once the moments become polarized. This behavior suggests a modification of Fermi surface in the AFM state under an applied magnetic field, as previously discussed for other rare-earth-based intermetallics [43, 44]." (Sec. III.B, p. 5)

**Internal evidence.** The upturn is clear at 2 K and weaker at 2.5 to 15 K in the longitudinal data (Fig. 2(b),(c)), so it also occurs above T_N. By the paper's heat capacity the sample at 2 K is outside the antiferromagnetic state above about 2 to 3 T (A-06), so "in the AFM state" does not fit. No Fermi-surface probe is given.

**Literature.** [43] (NdAlGe, C-008) raises a Fermi-surface change only as an untested possibility for a positive MR in a field-polarized state. [44] (EuAg4Sb2, C-009) credits the MR rise mainly to magnetic scattering at metamagnetic transitions, with a rearrangement "likely" as an extra term from earlier work.

**Alternatives.** The positive orbital MR of the multiband carriers adds to a saturating negative spin-scattering term. The paper's fitted mobilities (up to 4571 cm^2 V^-1 s^-1) would give several hundred per cent at 9 T but disagree with the zero-field resistivity (C-04); the mobility implied by the measured conductivity (about 410 cm^2 V^-1 s^-1, `07_verification.md` section 2) still gives an orbital term of order 10% at 9 T, comparable with the 2 K transverse rise from about -10.5% near 4.5 T to -3.7% at 9 T (my digitization).

**Standard practice.** A Fermi-surface change is shown by quantum oscillations or an MR and Hall analysis with the magnetic term removed (P-7, P-11, P-24). None is given.

**Strongest reading.** The 2 K MR rises again above about 4 T; ordinary orbital MR suffices for that, so it is not evidence of a Fermi-surface change.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b),(c), Fig. 1(d) inset; C-008; C-009
- **Would settle it:** Quantum-oscillation or photoemission data, or an MR analysis that removes the magnetic term using curves above T_N.

### B-05: weak antilocalization

**Claim (verbatim).** "The low-field magnetoconductivity exhibits a cusp-like behavior similar to that reported in several rare-earth HHs and can be attributed to the weak antilocalization effect (WAL)." (Sec. III.B, p. 4; Fig. S2)

**Internal evidence.** Fig. S2: the longitudinal conductivity change at 2, 4, 8 and 15 K is shown at only four fields (0.1 to 0.4 T) and fitted with the two-parameter Hikami-Larkin-Nagaoka form; the lines pass through the points, with no uncertainties or residuals. The prefactor "alpha" comes out near 10^6, said to count "active conduction channels", which a count cannot be; the justification offered is that other bulk materials report such values. The window ends at 0.4 T, below the 0.7 to 1 T maximum of the same MR curve (Fig. 2(b)), so the "cusp" is the start of that peak, which sits at the 0.8 T metamagnetic field of Fig. 1(c).

**Literature.** For one three-dimensional Weyl valley the weak-antilocalization magnetoconductivity goes as the square root of the field, not as the two-dimensional form used here [C-018, abstract level]. [6] (C-011) reports weak antilocalization in HoPdBi, so the precedent exists.

**Alternatives.** The start of the low-field MR peak from magnetic scattering near the metamagnetic field, or any positive orbital MR, gives the same negative conductivity change. Nothing in the paper excludes them.

**Standard practice.** A WAL assignment usually comes with a fit window that constrains both parameters, parameter uncertainties and the form appropriate to the dimensionality (P-10, P-14, P-25).

**Strongest reading.** The conductivity falls by up to about 600 S m^-1 over 0 to 0.4 T at 2 K in a cusp-like way and is compatible with a WAL fit; WAL is possible, not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Fits of the two- and three-dimensional forms over a window reaching beyond the MR maximum, with parameter uncertainties, on more than one crystal.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (B-04, D-05), B-04 (G-01)
- Registry changes made in this phase: none
