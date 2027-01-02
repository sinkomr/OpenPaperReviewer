# Group D

### D-01: Global shift requires multiple passes

**Claim (verbatim).** "Such a global shift has no counterpart in a single-pass transport picture and instead requires that propagating excitons encounter the field region repeatedly over their lifetime" (p. 8)

**Internal evidence.** Fig. 1c shows a position-independent, equal shift on both sides (B-08, B-09), and the model of Eq. (2) reproduces it with a sink.

**Literature.** No outside source needed.

**Alternatives.** In Eq. (3), I is proportional to n(C2) - eta n(C1) with n nearly uniform, so any bias-induced change of eta also shifts every laser position by the same amount, with no sink and no repeated visit. A bias-even change at C2, such as local heating, would be polarity symmetric. The model also sets the sink to zero at zero bias although p. 6 says carriers are already lost at the side contacts then, treats C1 and C2 (same metal-TI interface) as non-absorbing, and omits the second pair of side pads visible in Fig. 1b. None of the model is specific to excitons: any long-lived diffusing excess with Ld much larger than L obeys Eq. (2).

**Standard practice.** A control with the bias on the second, unused pair of side contacts, or a measurement of eta under bias, would separate the two (P-6).

**Strongest reading.** The bias changes something that every excitation position feels; a long diffusion length with a field-dependent sink is one consistent description.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6, 9-10, Fig. 1b,c
- **Would settle it:** Repeat with the other side-contact pair biased, and with the side contacts and C1/C2 exchanged.
- **Summary:** Repeated visits are one explanation; a bias-induced change of probe asymmetry gives the same shift.

### D-02: Asymmetry parameter reproduces ratio

**Check.** Fig. 2a gives right/left = -0.45 against -0.42 from Fig. 1c. This is a one-parameter fit, not a prediction, which the paper's wording allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 2a
- **Summary:** A fitted parameter reproduces the ratio, as stated.

### D-03: High IQE compatible with non-absorbing probes

**Claim (verbatim).** "because the collection contacts sense rather than absorb excitons, the measured current is governed by the exciton-density difference across the pair rather than by a small net capture rate; a high apparent IQE is therefore compatible with the long diffusion length" (p. 10)

**Internal evidence.** Asserted. Eq. (3) leaves the proportionality constant undetermined (p. 10), so the model cannot say how large the current is. IQE about 0.3 (B-02) means about one electron in the external circuit per three absorbed photons, while the modelled signal is the small difference n(C2) - 0.997 n(C1).

**Literature.** Ref. [13] describes the current as arising from excitons separated at the metal contact, that is from absorbing contacts [C-001].

**Alternatives.** Current from carrier capture at the contacts (as in ref. [13]), which would require sinks at C1 and C2 in Eq. (2).

**Standard practice.** A quantitative conversion from exciton density to probe potential, with a conservation argument, is needed (P-4).

**Strongest reading.** The model describes the shape of the profiles up to an unknown constant.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 9-10; C-001
- **Would settle it:** Derive the absolute current from the model and compare with the measured 0.67 uA.
- **Summary:** No calculation connects neutral-exciton density to a current of the measured size.

### D-04: Weak dependence on diffusion length

**Check.** Fig. S7 is missing, but Eq. (2) shows it: for Ld much larger than the ribbon (L about 270 um), n is nearly uniform and I/I0 = 1/(1 + sT Ld^2/L), so the profile shape is unchanged between 500 and 900 um (the fitted sT itself rescales as 1/Ld^2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (2)
- **Summary:** Follows analytically from Eq. (2).

### D-05: Poole-Frenkel fit confirms exciton dissociation

**Claim (verbatim).** "sT (Et ) [Fig. 2(c)], which spans about three orders of magnitude and follows Eq. (4), confirming field-assisted dissociation of a Coulomb-bound electron-hole pair rather than a single-particle transport effect." (p. 11, Fig. 2c)

**Internal evidence.** Fig. 2c: 15 points, sT from about 4e-6 to 1.8e-3 um^-1 between 5 and 47 mV/um. A refit of the digitized points (reviewer) gives ln sT slope 1.24 per sqrt(mV/um), so beta = slope x kB(20 K) = 2.1 meV per sqrt(mV/um). With the paper's Eb = 3 meV the barrier Eb - beta sqrt(E) is zero at E = 2.0 mV/um and is -9 meV at 33 mV/um. Over almost the whole fitted range Eq. (4) therefore has no barrier to lower. A barrier that stays positive to 47 mV/um needs Eb of at least 15 meV. The slope can also be obtained from Fig. 1e alone, since sT is proportional to I0/I - 1.

**Literature.** The Poole-Frenkel coefficient is sqrt(q^3/(pi eps0 eps_r)) [C-005]. With eps_r about 100 for Bi2Se3 [C-006] it is 0.24 meV per sqrt(mV/um), nine times smaller than the fit; the fit implies eps_r about 1.3. Refs. [27, 28] were not opened beyond their records ([28] not at all).

**Authors' possible reply.** p. 8 calls Eb and aB unknown and the 3 meV estimate rough; a larger Eb would keep a barrier, so the data do not exclude dissociation of a pair. The permittivity comparison depends on the screening assumed: a hydrogen-like pair with 3 meV and 110 nm implies eps_r about 2 (reviewer), which gives about 1.6 meV per sqrt(mV/um), near the fit. The barrier problem does not depend on eps_r. Hence Unsupported, not Contradicted: the fit does not confirm a pair, but does not show there is none.

**Alternatives.** Any sigmoidal collapse of I(E) maps to a steeply rising sT(E): heating, a field-activated conductance near the contacts, or ambipolar separation. A refit gives rms residuals in ln sT of 0.14 for sqrt(E), 0.21 for ln E (a power law sT ~ E^2.7) and 0.32 for E, so the form is preferred only modestly.

**Standard practice.** The fitted beta and Eb should be quoted and checked against eps_r (P-21). They are not quoted.

**Strongest reading.** The field dependence of the sink strength is reasonably described by exp(const x sqrt(E)) as an empirical form.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Eq. (4), p. 8 (Eb = 3 meV); C-005; C-006
- **Would settle it:** Quote beta and Eb from the fit; fit sT(E, T) jointly on one device.
- **Summary:** The fitted coefficient removes the paper's 3 meV barrier by 2 mV/um, so the fit does not identify a bound pair.

### D-06: Threshold falls with temperature

**Check.** Fig. 3a,b: Eth falls from about 18 to 9 mV/um between 25 and 150 K in device D2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** Shown in Fig. 3.

### D-07: Square-root law confirms dissociation

**Claim (verbatim).** "Figure 3(b) confirms this predicted linear dependence of √Eth on T from 25 to 150 K, an independent temperature-domain signature of the same field-assisted dissociation" (p. 13, Fig. 3b)

**Internal evidence.** Fig. 3b: points read as sqrt(Eth) = 4.27 (25 K) to 2.96 (150 K). The 120, 130 and 150 K points lie below the line by more than their error bars. Refit (reviewer, unweighted): a line in Eth against T has rms error 0.28 mV/um, a line in sqrt(Eth) 0.40 mV/um.

**Literature.** The form follows from Eq. (4), whose coefficient is inconsistent (D-05).

**Alternatives.** Eth linear in T fits at least as well, so the data do not select the Poole-Frenkel form. With Eb = 3 meV, kB T reaches 13 meV at 150 K and such pairs would be thermally dissociated, yet the same law is applied. Heating-assisted or contact-barrier processes also weaken with rising T.

**Standard practice.** P-9: competing forms should be compared.

**Strongest reading.** Eth decreases smoothly with temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, p. 13
- **Would settle it:** Data over a wider range in T with uncertainties, compared across forms, with beta from the same device.
- **Summary:** The data do not distinguish the predicted form from a simple linear one.

### D-08: Threshold falls with fluence

**Check.** Fig. 3c,d: Eth about 17.9, 14.8, 12.0, 10.7 mV/um at 4.5 to 89.1 uJ/cm2 (45 K, D2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Summary:** Shown in Fig. 3.

### D-09: Density weakens binding

**Check.** Asserted; no binding energy or density is measured and the paper calls quantitative extraction beyond scope. Screening of a contact barrier, carrier heating or a changed channel conductance would also lower Eth with fluence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13
- **Would settle it:** An independent density-dependent binding energy.
- **Summary:** A possible reading that no measurement tests.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
