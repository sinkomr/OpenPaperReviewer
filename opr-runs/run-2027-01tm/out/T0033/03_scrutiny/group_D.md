# Group D: Reversal and charge-density wave

### D-01: MR reverses from negative to positive

**Claim (verbatim).** "in the extreme quantum limit at cryogenic temperatures, the magnetoresistance undergoes a dramatic reversal from negative to positive" (Abstract)

**Internal evidence.** B1-1 goes from -57 % at 43.7 T to +10 % at 57.8 T (4.2 K); B2-8 from -25 % to +199 % (56 T); B3-30 to +342 % (14 T). Fig. 4E lists sign-change fields for eight samples. In B1-1 at 30-50 K the slope reverses while MR stays negative.

**Literature.** No outside source needed.

**Alternatives.** Misalignment is addressed in D-02.

**Standard practice.** Met for the observation.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3A, 4E, 4G-H
- **Summary:** Source data show upturns in B1-1, B2-8 and B3-30 at low temperature.

### D-02: Misalignment cannot explain the upturn

**Check.** The quoted percentages (B2-8 ~38 % against ~4 %; source data give a 34 % rise in resistance from 10 to 14 T) would support the statement, but the transverse data (Fig. S8) and angle scans (Fig. S6) were not available. Fields above 20 T, where B1 reverses, are not quoted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8, Figs. S6, S8 not available
- **Would settle it:** The missing supplementary item named above.
- **Summary:** The transverse and angle data are only in the supplement.

### D-03: Upturn is not an SdH effect

**Check.** For B || c the measured frequencies are at most 27.6 T (B1-4), so no further Landau-level crossing of those orbits is expected above 30 T. This covers the B1 upturn above 43 T. Note 1.1 was not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D
- **Summary:** Longitudinal SdH frequencies are at most 27.6 T.

### D-04: Model gaps the lowest level by a CDW between opposite-chirality valleys

**Claim (verbatim).** "We consider EEI in 3D Weyl semimetals with opposite chirality, which can serve as a reference for the conditions in the doped Weyl system tellurium" (Results, p. 9)

**Internal evidence.** The model couples chi = +1 and -1 linear branches. The paper does not say which Te states these are. Derivation (Note 2) was not available.

**Literature.** H and H' are related by time reversal, which preserves Weyl chirality; [C-001] places monopoles of the same sign at both H points under pressure. The top valence band at ambient pressure is a camel-back with no linear branch pair [C-002].

**Alternatives.** A CDW could nest other states, including within one valley at k_F; that is a different model.

**Standard practice.** Map the model valleys onto Te states and state interaction strength and cut-off (P-2).

**Strongest reading.** A generic Weyl model can open a gap in its lowest levels under a mean-field CDW.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4A-B, Fig. 1D; C-001; C-002
- **Would settle it:** The same calculation on the Te k.p valence band at the measured E_F.
- **Summary:** The Te states at E_F are not shown to be the model's opposite-chirality Weyl valleys.

### D-05: Experimental data captured by the model

**Claim (verbatim).** "The experimental transport data at different temperatures can be captured by this theoretical model (Fig. 4E)." (Results, p. 10)

**Internal evidence.** Fig. 4E's solid curves pass near the sign-change fields of most samples, but their parameters are not given and they bend one way for B3 and the other way for B1 and B2. The paper's own calculation (Figs. 4C-D) is for one E_F = 24 meV, none of the three batches, and is labelled a simulation 'at a Fermi level'. It gives of order 1e10 % MR at 44 T and 2 K and a gap onset near 35-48 T (source data), while B1-1 measures -57 % at 43.7 T and B2 and B3 reverse at 1.6-14 T. In the Fig. 4D source data Delta varies smoothly and is about 1 meV at 100 K and 50 T (k_B T = 8.6 meV), unlike a sharp mean-field transition.

**Literature.** None needed.

**Alternatives.** Curves with free parameters per sample could follow any smooth monotonic set of points.

**Standard practice.** Give parameters per curve (P-2).

**Strongest reading.** Curves of the model's form can be drawn through the sign-change fields; the model as calculated does not reproduce the measured resistance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4C-E, 3A
- **Would settle it:** One parameter set per batch, at its own E_F, reproducing MR magnitude and sign-change field.
- **Summary:** Fig. 4E curves have unstated per-sample parameters, and the one calculated case matches no sample in magnitude, field or Fermi level.

### D-06: Metallic to insulating temperature dependence

**Claim (verbatim).** "the temperature dependence of the resistivity exhibits metallic behavior prior to the transition field while shifting to insulating behavior afterward" (Results, p. 10; Fig. 4F)

**Internal evidence.** B2-8: 9 T rises 8.7 to 9.7 ohm, 23 T falls 15.3 to 9.9 ohm (1.7-25 K). B1-1: 40 T rises 0.108 to 0.127, 53 T falls 0.186 to 0.129 ohm (4.2-50 K, three points).

**Literature.** No outside source needed.

**Alternatives.** Negative dR/dT does not require a gap (see D-08).

**Standard practice.** Met for the sign of dR/dT.

**Strongest reading.** The claim as written; it is an observation of sign, not of an activation gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4F
- **Summary:** Source data show dR/dT changing sign between the two fields in both samples.

### D-07: Exponential law reproduces the positive MR

**Claim (verbatim).** "The theoretically predicted exponential law (y=aebx+c) further well reproduces the sharply enhanced PLMR" (Results, p. 10; Figs. 4G-I)

**Internal evidence.** The dotted fits in Figs. 4G-I show the windows: the whole positive branch for B3-30 and B1-1, and short segments of a few tesla after the minimum for B2-8 at low temperature. Refits of the source data confirm that an exponential describes those windows, about as well as a power law or a quadratic (B3-30 at 5 K: rms 0.7-1.3 against 0.2-0.5 for a power law, on a range of 157 %). It does not cover B2-8's whole branch with one set of parameters: from past the minimum to 35 T at 4.2-30 K the best fit has b <= 0 (concave), although at 4.2 and 8 K the curve bends upward again above about 20 T. The plot is cut at 25 % MR while data reach 199 %.

**Literature.** No source for the "theoretically predicted" law is given.

**Alternatives.** Power laws and quadratics fit the same windows.

**Standard practice.** State windows and compare forms (P-6).

**Strongest reading.** An exponential can be fitted to B1-1, B3-30 and post-minimum segments of B2-8; it does not single out an exponential, activated law.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4G-H
- **Would settle it:** Fits over the whole positive branch with stated windows, compared with a power law.
- **Summary:** Exponentials fit the plotted windows but not B2-8's whole branch, and other forms fit about as well.

### D-08: Reversal points to a field-induced collective state

**Claim (verbatim).** "This reversal points to a potential field-induced phase transition into a collective electronic state driven by enhanced electron–electron interactions" (Abstract; Conclusion)

**Internal evidence.** The wording is cautious ("potential"), and p. 8 says the origin needs further work. The support offered is D-05 (not established), D-07 (not diagnostic) and D-06 (sign only: R changes by a factor near 1.5 and saturates below 3 K in B2-8). No nonlinear transport, thermodynamic or structural probe of a density wave is reported.

**Literature.** Celli and Mermin predict a spin-density wave, favoured with few Landau levels (abstract only) [C-012].

**Alternatives.** Magnetic freeze-out (addressed with unread Fig. S8), field-dependent scattering, localisation, misalignment.

**Standard practice.** A density wave is normally shown by threshold nonlinear transport or a thermodynamic anomaly (unverified judgement).

**Strongest reading.** The reversal and change of sign of dR/dT are real; their cause is open, and a field-induced state is one untested hypothesis, which is the narrower form that stands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4C-I, p. 8; C-012
- **Would settle it:** Non-ohmic I-V above the crossover field, or ultrasound or specific heat showing a transition along the Fig. 4E line.
- **Summary:** A field-induced state is a possible explanation; neither the model, the fits nor a modest dR/dT change identifies one.

### D-09: No sign of magnetic freeze-out

**Check.** Fig. S8 was not available. The main text quotes transverse data only to 20 T, below the B1 reversal field.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8, Fig. S8 not available
- **Would settle it:** The missing supplementary item named above.
- **Summary:** The Hall and transverse data are only in the supplement.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges: none
