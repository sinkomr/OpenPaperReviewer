# Group A: Samples and thermodynamic properties

Re-read before this group: Sec. II.A, Sec. III.A, Fig. 1 (rendered at 250 dpi and digitized), Fig. S1.

### A-01: EDS composition

**Check.** Fig. S1(c) shows an EDS spectrum with Dy, Pt and Sb lines; the quoted 31.3:35:33.7 deviates from 33.3 at.% by at most 2 at.%, which is within the usual accuracy of standardless EDS. No uncertainty is given and residual Bi from the flux is not reported (P-3; noted in Phase 5), but the claim as worded ("close to the nominal stoichiometry") holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Antiferromagnetic order at 2.2 K

**Claim (verbatim).** "a half-Heusler antiferromagnet that orders at 2.2 K" (Abstract; Sec. III.A, Fig. 1(a),(d))

**Internal evidence.** Fig. 1(a) (5 mT, B || [001]) shows a maximum in chi(T) at 2.2-2.3 K followed by a drop on cooling to 2.0 K, the usual signature of antiferromagnetic order. Fig. 1(d) and its inset show a sharp peak in C(T) of about 12 J mol^-1 K^-1 near 2.0-2.1 K in zero field that moves down and broadens in 1-3 T and is absent in 5 T. Two independent measurements (magnetization and heat capacity) agree on the transition temperature to about 0.2 K (P-13). The negative theta_P (A-03) is consistent with antiferromagnetic exchange. No uncertainty is quoted on TN (P-3), and only a few points below TN are shown in Fig. 1(a) because the MPMS lower limit is 1.8 K.

**Literature.** The sister compound DyNiSb, measured by the same group with the same techniques, also shows Curie-Weiss behaviour and AFM order at a few kelvin [C-010]; no source is needed for the assignment itself.

**Alternatives.** A spin-glass freezing or a ferrimagnetic transition would also give a chi maximum; the sharp lambda-type heat-capacity peak and its suppression by field argue for long-range antiferromagnetic order. Neutron diffraction, which would identify the structure, is not reported; that is optional for the claim as worded.

**Standard practice.** chi(T) plus C(T) is the standard minimum for this claim. Error on TN and a field-cooled/zero-field-cooled comparison would be good to have.

**Strongest reading.** DyPtSb orders magnetically at about 2.1-2.2 K, most likely antiferromagnetically; the magnetic structure is not determined.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a); Fig. 1(d) and inset

### A-03: Curie-Weiss parameters

**Claim (verbatim).** "follows the Curie-Weiss law in the temperature range 100–300 K [Fig. 1(b)], yielding an effective magnetic moment µeff = 10.41 µB and a Curie-Weiss temperature θP = −14 K." (Sec. III.A, Fig. 1(b))

**Internal evidence.** The digitized red Curie-Weiss line in Fig. 1(b) (250 dpi render, axes calibrated on the tick marks) passes through chi^-1 = 4.98 at 46.5 K and 24.74 at 277.2 K: slope 0.0857 mol Oe emu^-1 K^-1, so C = 11.7 emu K mol^-1, mu_eff = sqrt(C/0.12505) = 9.7 muB and theta_P of about -12 K. With the stated values (C = 13.55, theta_P = -14 K) chi^-1 at 277 K would be 21.5, not the plotted 24.7, a difference of about 50 pixels against a reading error of a few. The line is straight, so an unmentioned chi0 term would not reconcile it, and the axis is per mole of formula unit (one Dy). No uncertainties, fit function or corrections are given (P-3, P-9).

**Literature.** For DyNiSb the paper's ref. [31] reports mu_eff = 10.4 muB [C-010]; a different compound, so it does not bear on the internal mismatch.

**Alternatives.** The figure could show a different dataset or an earlier fit than the one quoted, or the axis could be mislabelled; nothing in the paper says so.

**Standard practice.** The fit function, fit range, and parameter uncertainties, with the fitted line matching the quoted parameters (P-17, P-29).

**Strongest reading.** chi^-1 is linear between 100 and 300 K with a negative intercept, giving an effective moment of the order of 10 muB (9.7 muB from the plotted line) and an antiferromagnetic theta_P of order -10 K.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b) (fit line digitized); Sec. III.A text
- **Would settle it:** the fit function and the fitted parameters with uncertainties, regenerated from the data plotted in Fig. 1(b).

### A-04: Free-ion value of Dy3+

**Claim (verbatim).** "The obtained effective moment is close to the free-ion value of Dy3+ (10.48 µB)" (Sec. III.A)

**Internal evidence.** For Dy3+ (4f9, 6H15/2), gJ = 4/3 and J = 15/2, so gJ sqrt(J(J+1)) = 1.3333 x 7.984 = 10.65 muB. The value 10.48 muB used twice in the paper is not the free-ion value. The comparison it supports ("close to") still holds qualitatively for 10.41 muB, and is weaker for the 9.7 muB the plotted fit gives (A-03).

**Literature.** The paper's own ref. [31] (DyNiSb) states the theoretically predicted value as 10.65 muB for a free Dy3+ ion [C-010].

**Alternatives.** None; this is a reference value.

**Standard practice.** Quote the Hund's-rule value (P-15, P-29).

**Strongest reading.** The effective moment is close to (within 2-9% of) the Dy3+ free-ion value of 10.65 muB; the number 10.48 muB is wrong.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III.A; C-010
- **Would settle it:** replacing 10.48 muB with 10.65 muB (and 10 muB for the saturation comparison in A-06).

### A-05: Metamagnetic transition at 0.8 T

**Check.** The inset of Fig. 1(c) shows a broad maximum in dM/dB at about 0.8 T at 2 K, below TN, and the M(B) curves bend in the same field range; calling it a weak anomaly "indicating" a metamagnetic transition is a hedged and conventional reading. The anomaly is broad and is shown only at 2 K, close to TN = 2.2 K, so its field value carries an unstated uncertainty (P-3), and demagnetization is not corrected.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: Reduced high-field moment and CEF

**Claim (verbatim).** "the magnetization gradually approaches saturation, reaching approximately 6 µB in 7 T. This value is considerably smaller than 10.48 µB free-ion moment of Dy3+, indicating a strong influence of CEF on the magnetic ground state." (Sec. III.A, Fig. 1(c))

**Internal evidence.** Fig. 1(c) gives M(2 K, 7 T) = 5.7 muB/f.u., still rising with field; saturation is not reached. The comparison should be with the saturated free-ion moment gJ J = 10 muB, not with an effective moment.

**Literature.** For DyNiSb, the same group compares 6.5 muB at 7 T with Ms,th = 10.0 muB and attributes the reduction to CEF, citing inelastic neutron scattering [C-010]; this shows the correct comparison quantity and that CEF reduction is common in Dy half-Heuslers.

**Alternatives.** Incomplete saturation of an antiferromagnet (or of a strongly anisotropic CEF ground state in a field along [001]) at 7 T; the two are not separated without higher fields, other field directions or a CEF scheme.

**Standard practice.** Compare with gJ J; show M along several axes or fit a CEF model (P-15, P-29).

**Strongest reading.** At 7 T and 2 K the moment along [001] is about 5.7 muB, well below gJ J = 10 muB, consistent with (not proof of) a CEF-split ground state.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c); C-010
- **Would settle it:** magnetization along [110] and [111] to higher field, or a CEF level scheme from the heat capacity or neutron scattering.

### A-07: Lambda anomaly and bulk order

**Check.** Fig. 1(d) and inset show a sharp peak of about 12 J mol^-1 K^-1 at TN that is suppressed by field; a peak of this size in the specific heat is a bulk thermodynamic signature, not a minority-phase effect.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-08: Schottky hump at 8 K

**Claim (verbatim).** "a broad hump centered around 8 K is visible, which can be attributed to a Schottky anomaly arising from the splitting of the Dy 4f levels by the CEF. Similar behavior has been reported for other rare-earth-based HH intermetallics [6]." (Sec. III.A, Fig. 1(d))

**Internal evidence.** The main panel of Fig. 1(d) shows a plateau-like hump of about 5-6 J mol^-1 K^-1 between about 4 and 15 K, marked Tm = 8 K. No phonon subtraction (e.g. with a nonmagnetic analogue such as LuPtSb or YPtSb) and no Schottky fit are shown, so the CEF level scheme behind it is not tested.

**Literature.** [6] (HoPdBi) reports a shoulder near 15 K attributed to CEF and fits it with the Schottky formula, giving a level scheme [C-003]; the citation supports "similar behavior", and shows the fit that is missing here.

**Alternatives.** Short-range magnetic correlations above TN (theta_P/TN of about 6 indicates some frustration on the fcc rare-earth lattice) would also give a broad hump above TN; nothing in the paper separates the two.

**Standard practice.** Subtract the lattice contribution with a nonmagnetic reference and fit a CEF scheme, checking its entropy (P-6, P-8).

**Strongest reading.** A broad excess heat capacity centred near 8 K is present; a CEF Schottky origin is plausible but untested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); C-003
- **Would settle it:** the magnetic heat capacity after subtracting a nonmagnetic isostructural reference, fitted with a cubic-CEF Schottky function.

### A-09: Field suppression of the AFM state

**Check.** Fig. 1(d) inset: the peak moves from about 2.1 K (0 T) to lower temperature in 1 and 2 T, is reduced to a broad rounded maximum in 3 T and is absent in 5 T. "Eventually suppresses above approximately 3 T" holds, with the suppression field lying between 3 and 5 T at the lowest temperatures; no field between 3 and 5 T was measured.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (G-01), A-09 (used in D-08 and B-09 as the magnetic phase boundary)
- Registry changes made in this phase: none
