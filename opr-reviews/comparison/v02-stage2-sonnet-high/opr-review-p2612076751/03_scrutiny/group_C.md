# Group C: Angular magnetoresistance

Values were read from Figs. 3 and S4 at 250-300 dpi; reading uncertainty about +-0.02 mOhm cm on rho, +-0.01 mOhm cm on C_2 and C_4.

### C-01: two-fold and four-fold components

**Claim (verbatim).** "Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components" (Abstract; Sec. III C)

**Internal evidence.** The polar plots of Fig. 3(b)-(m) and the Cartesian traces of Fig. S4(a), (b) show, at 4 K, a dominant 180-degree periodicity at 2-3 T and an added four-lobed shape at 5-9 T; the fitted C_2 (-0.09 to -0.18 mOhm cm) and C_4 (0.06 to 0.31 mOhm cm at 4 K) are both non-zero at every field (Fig. S4(c), (d)). Two- and four-fold terms are symmetry-allowed for a cubic crystal with the field rotating in a plane perpendicular to the current: a field rotated in a {100} plane has a four-fold axis. The 2 K traces and the polar plots also contain components beyond four-fold at 7 and 9 T (C-03). The geometry labels differ between the figures (C-02) but the symmetry argument holds for either.

**Literature.** none needed.

**Alternatives.** Misalignment of the sample or the rotator axis would add a one-fold term; none is visible (period 180 degrees throughout).

**Standard practice.** Fourier amplitudes with uncertainties (P-3, P-30); amplitudes are shown without them.

**Strongest reading.** The angular magnetoresistance contains two-fold and four-fold components, with additional higher harmonics at the highest fields at 2 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)-(o); Fig. S4
- **Summary:** Figs. 3 and S4 show both harmonics at both temperatures.

### C-02: measurement geometry

**Check.** Text and the schematic of Fig. 3(a) agree: I along [010], B rotating in the plane of [100] and [001], which is the (010) plane, perpendicular to I. The Fig. 3 caption says "(001) plane", which would contain the current direction; the SI contents list gives I || [100], B in the (100) plane for Fig. S4 and Fig. S5 shows I || [100] with B in a plane drawn as [001]-[010] but captioned (010). Since [100] and [010] are equivalent in a cubic crystal, the text and schematic geometry is consistent and the field stays perpendicular to the current; the caption and list labels are errors or loose descriptions. The Fig. S5 geometry (a second configuration, not discussed in the main text) is not analysed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Text and schematic describe a consistent B-perpendicular-to-I rotation; caption and SI labels disagree (a labelling error, no conclusion affected).

### C-03: Eq. 2 fits reproduce the data

**Claim (verbatim).** "The solid lines in Figs. S4(a) and (b) [35] show that this expression reproduces the experimental data reasonably well over the entire ﬁeld range." (p. 5)

**Internal evidence.** At 2 K the fits follow the data at 2, 3 and 4 T. At 5, 7 and 9 T they do not follow the data's fine structure: the traces contain flat segments 10 to 40 degrees wide at fixed resistivity (about 4.66 mOhm cm near 90 degrees at 2 T, 4.25 at 3 T, 4.45 at 7 T; about 4.08 near 0-50 degrees at 7 T), clipped tops and, at 9 T, sharp spikes near 90 and 270 degrees. The black fit passes through these without following them, with departures of about 0.1-0.15 mOhm cm, against fitted amplitudes C_2 and C_4 of 0.1-0.25 mOhm cm (Fig. S4(c)). Eq. 2 stops at the four-fold term, whereas the 7 T and 9 T polar plots (Fig. 3(f), (g)) show cross-shaped patterns with further structure. The fit phases phi_2 and phi_4 and all uncertainties are not reported, and no fit statistic is given. The flat segments at the same resistivity in different traces, and their absence from a smooth Fourier series, are unexplained; they could arise in the measurement (lock-in range, angle stepping) or in the sample.

**Literature.** none needed.

**Alternatives.** Higher harmonics, a measurement artefact, or a field-dependent phase.

**Standard practice.** Report residuals, fit uncertainty and whether higher harmonics are needed (P-8, P-10, P-22, P-30).

**Strongest reading.** Eq. 2 describes the angular scans well up to about 4 T and only approximately at 5-9 T at 2 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(a); Fig. 3(f), (g)
- **Would settle it:** the raw angular scans with a fit including 6- and 8-fold terms, fit uncertainties, and the phases.
- **Summary:** Good at 2-4 T, visibly incomplete at 5-9 T where C_2 and C_4 are quoted.

### C-04: four-fold component changes sign near 4 T at 2 K

**Claim (verbatim).** "both of which change sign near magnetic ﬁeld of 4 T at 2 K" (Abstract; p. 5; judged here for the four-fold component)

**Internal evidence.** Fig. S4(c): C_4 = -0.07 (2 T), -0.075 (3 T), -0.005 (4 T), +0.05 (5 T), +0.15 (7 T), +0.24 mOhm cm (9 T) (+-0.01), a zero crossing at 4.0 T (+-0.3 T). The change in pattern is visible in the raw maps: Fig. 3(n) shows maxima near 60 and 120 degrees below about 4 T giving way to a single maximum at 90 degrees above it. The fields 2, 3, 4, 5, 7, 9 T are the only points, so the crossing is interpolated, and its location carries that uncertainty. The sign of C_4 (and of C_2) depends on how phi_2 and phi_4 are treated: with free phases, a change of sign is equivalent to a shift of 45 degrees (or 90 degrees) in phi_4, so the sign change is only meaningful if the phases are fixed or reported; neither is stated. No uncertainty is given. The 2-4 T fits are good (C-03), so the amplitude in the sign-change region is well determined.

**Literature.** none needed.

**Alternatives.** A phase rotation of a single four-fold term; a change in magnetic domain or state; mixing of a two-fold term with higher harmonics.

**Standard practice.** Report phases and uncertainties when a sign change is a headline observation (P-3, P-20, P-30).

**Strongest reading.** At 2 K the four-fold Fourier amplitude passes from negative to positive at 4 +- 0.5 T, consistent with a change in pattern visible in the raw map.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(c); Fig. 3(n)
- **Summary:** C_4 crosses zero near 4 T at 2 K and the raw map changes pattern there; phases and uncertainties are not reported.

### C-05: two-fold component changes sign near 4 T at 2 K

**Claim (verbatim).** "both of which change sign near magnetic field of 4 T at 2 K" (Abstract; p. 5: "both component changes sign around 4 T"; judged here for the two-fold component)

**Internal evidence.** In Fig. S4(c) the C_2 curve (right axis, -0.15 to -0.08 mOhm cm) is -0.085 (2 T), -0.127 (3 T), -0.122 (4 T), -0.137 (5 T), -0.143 (7 T), -0.140 (9 T): negative at every field and never crossing zero. Only C_4 (left axis) crosses zero. The text of Sec. IV and the conclusions use only "the sign reversal of the four-fold contribution around 4 T" (p. 9), which agrees with the figure; the abstract and p. 5 sentence do not.

**Literature.** none needed.

**Alternatives.** The statement may refer to the sign of the fitted phase, which is not shown.

**Standard practice.** Abstract statements are to be traceable to a figure (P-13, P-17).

**Strongest reading.** Only the four-fold component changes sign; the two-fold component stays negative and changes by about 0.05 mOhm cm over the whole range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4(c)
- **Would settle it:** a corrected sentence, or the phases from the fits showing which quantity changes sign.
- **Summary:** Fig. S4(c) shows C_2 negative at all fields; only C_4 changes sign.

### C-06: the same field in MR and angular MR

**Claim (verbatim).** "Remarkably, this ﬁeld coincides with the ﬁeld above which the magnetoresistance starts to follow and upward trend from its maximum magnitude." (p. 5)

**Internal evidence.** The 2 K TMR minimum is at 4 +- 0.5 T (Fig. 2(b)), the LMR minimum at 3 +- 0.5 T (Fig. 2(c)), the C_4 zero crossing at 4.0 +- 0.3 T (C-04), and the AFM anomaly in C(T) is reduced at 3 T and gone at 5 T (A-09). All four fall in a 3-5 T window and so do coincide to that precision. The coincidence is between a MR minimum (a property of the sum of spin and orbital MR) and the zero of a Fourier amplitude, with no uncertainty on either.

**Literature.** none needed.

**Alternatives.** The field at which the AFM order is suppressed (3-5 T, A-09) can fix both scales through the magnetic state; that is a property of the ordering, which the paper's reading as an electronic-structure change does not require.

**Standard practice.** A "coincidence" is stated with uncertainties on each field (P-3, P-20).

**Strongest reading.** Several transport and thermodynamic features cluster in 3-5 T at 2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Depends on:** B-03, C-04 (both judged Supported)
- **Summary:** MR minimum, C_4 zero crossing and the end of the AFM anomaly cluster within 3-5 T.

### C-07: four-fold component positive at all fields at 4 K

**Check.** Fig. S4(d): C_4 rises from about 0.06 (2.4 T) to 0.31 mOhm cm (8.7 T), positive at every field; C_2 stays between -0.11 and -0.18. The statement is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** C_4 is positive at all fields at 4 K in Fig. S4(d).

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 and C-06 (F-01)
- Registry changes made in this phase: none
