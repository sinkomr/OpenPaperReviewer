# Phase 3: group E

### E-01: momentum-dependent damping

**Check.** The equations of motion (eqs. S9-S12) carry momentum-dependent rates. The formula actually evaluated (eqs. S40-S45) takes constant polariton frequency and width, one constant phonon width, and reduces the magnon continuum to two modes with fitted widths. The 4/d group-velocity expression is not used to compute a plotted rate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI eqs. (S9)-(S12), (S40)-(S45), II.B
- **Would settle it:** A statement of which rates are momentum dependent in the evaluated model.
- **Summary:** Momentum dependence is in the general equations, not in the fitted formula.

### E-02: model reproduces the data

**Claim (verbatim).** "Including only the three interactions outlined in fig. 1(a), the model accurately reproduces all main features observed in fig. 4(b–d)." (p. 6)

**Internal evidence.** I coded eq. (S47) with parameters read from Fig. S2: it reproduces Fig. 5(c) after one overall scale (-1 GHz: 7.6 against 7.5; 0: 38 against 38; +1: 15 against 15; V = 0: 6.9 against 6.5), so the model is as printed. On the common axis of Fig. 5(b,c) (peaks 41 and 38), the paper's curve gives 15 at +1 GHz where the data give 31, about half; the second maximum is at +2.4 GHz and 15 against +2.7 GHz and 23; the dip is 7.3 against 3.1. The text itself cites the value of about 30 at +1 GHz as evidence of the asymmetry (p. 8). Fig. 4(g) lacks the magnon residuals visible in Fig. 4(d). Qualitative structure (peak, asymmetry, secondary maximum) is reproduced.

**Literature.** None needed.

**Alternatives.** The missing shoulder could come from the field-dependent optical response, the two-mode approximation or heating; none is tested.

**Standard practice.** P-24: no residuals, goodness of fit or overlaid cross-section.

**Strongest reading.** The model reproduces the main qualitative features; it does not quantitatively match the phonon cross-section on which V rests.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(b,c), Fig. 4(d,g), eq. (S47)
- **Would settle it:** An overlay of model and data with one amplitude scale and residuals.
- **Summary:** Qualitative agreement only; off by a factor of two at +1 GHz.

### E-03: one independent parameter

**Check.** V is fitted last, but the steps before it fit field-dependent curves alpha(B) and gM(B) (Fig. S2(c,d)), two frequencies, two linewidths against field, gP at one field and an overall constant. V is the only parameter fitted in the last step, not the only free input that shapes it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI II.B, Fig. S2
- **Would settle it:** The list of fitted parameters with uncertainties and correlations.
- **Summary:** Several field-dependent fitted curves precede V.

### E-04: magnitude of V

**Claim (verbatim).** "we determine a magnon–phonon interaction strength of V /2π = −43 MHz" (Sec. III; Abstract)

**Internal evidence.** In eq. (S45) V enters the phonon amplitude through V gM/gP. gM is fitted field by field from the early-window magnon amplitude, gP at 1 T only, with a field-independent optical prefactor I0. No uncertainty is given. Reviewer refits of eq. (S47) to the Fig. 5(b) cross-section (coordinates taken from the figure file): the paper's assumptions give |V|/2pi = 28 MHz with linear residuals and 48 MHz with logarithmic ones, so 43 MHz is compatible. If instead the rise of the fitted gM/gP with field is read as a change of optical response, with a constant true ratio between 10 and 23, the best values run from 22 to 90 MHz, with somewhat worse fits. The sign stays negative in all these variants. These are cross-section fits, not the authors' map fit.

**Literature.** No independent value for CrSBr breathing modes was found. [51] reports up to 1.5 GHz for propagating acoustic phonons in bulk [C-005], a different geometry.

**Alternatives.** Field-dependent optical response (above); a relative launch phase (36 MHz at 65 degrees fits about as well as zero phase).

**Standard practice.** P-3, P-4 unmet. P-12, P-22: no second route such as a phonon linewidth change at the crossing (the model predicts about 4V^2/gamma_M = 10 MHz of extra width).

**Strongest reading.** Within this model, |V|/2pi is a few tens of MHz, well below the magnon linewidth, known to no better than about a factor of two.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: eqs. (S45)-(S47), SI II.B, Fig. 5(b)
- **Would settle it:** Fit uncertainties including gM/gP, reflectivity against field, and an independent handle on V such as phonon linewidth against field.
- **Summary:** Right order of magnitude; no uncertainty, and dependent on untested optical assumptions.

### E-05: attractive sign

**Claim (verbatim).** "Its negative sign, corresponding to an attractive interaction, follows directly from the asymmetric detuning dependence of the phonon amplification" (Sec. III; Abstract)

**Internal evidence.** The paper states that the data fix the sign of V gP gM and that V < 0 holds for gP, gM > 0 (p. 7; SI II.B). Choosing operator phases so that gP and gM are positive makes the sign of V definite. Reviewer refits of eq. (S47) to Fig. 5(b): positive V fits far worse (rms 11.7 against 5.5), also with any relative launch phase between the two modes (best 9.4), with a free smooth exponential optical factor (10.0 against 5.0), or with the gM/gP field dependence read as optical.

**Literature.** None needed.

**Alternatives.** A magnon drive unrelated to gM, stronger than and opposite in sign to the polariton-driven one, could change the inference; nothing indicates one. A relative phase with equal drive strengths cannot: the cross term is proportional to 1 + exp(i phi), whose real part is never negative.

**Standard practice.** P-23: launch phases not discussed.

**Strongest reading.** As written, within the stated convention. "Attractive" names that sign; a beam-splitter coupling of either sign splits levels alike.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7, eqs. (S33)-(S35), (S45), SI II.B, Fig. 5(b,c)
- **Summary:** The asymmetry fixes the sign in the stated convention, and refits keep it.

### E-06: resonance attributed to magnon-phonon coupling

**Claim (verbatim).** "the resonance itself originates from magnon–phonon coupling." (p. 8, Fig. 5(c))

**Internal evidence.** The peak sits where the fitted upper magnon branch crosses 16.8 GHz (1.35 T), falls on both sides, and structure recurs near the lower-branch crossing. The magnon amplitude read through the same optics (Fig. 4(b)) rises steadily with field and shows no maximum there, so a peaked optical response is not indicated. The direct magnon signal at 16.8 GHz is included in the model and is small in the late window.

**Literature.** None needed.

**Alternatives.** The fixed lasers and the polariton shift (about 4.4 meV from 1.2 to 1.45 T, comparable to the pulse bandwidth; reviewer estimate) can reshape the envelope, which matters for the size of V (E-04), but would not by itself give a peak and dip tied to the magnon branches.

**Standard practice.** P-21: no reflectivity against field for this sample; a note, not a reason to lower the verdict.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(b,d), 5(b,c)
- **Summary:** The resonance follows the magnon crossing.

### E-07: gM/gP from the data

**Claim (verbatim).** "allows us to quantify the relative polariton–magnon and polariton–phonon interaction strengths, gM/gP , directly from the measured dynamics." (Sec. III)

**Internal evidence.** gM/gP runs from 10 to 28 between 1.0 and 1.5 T (Fig. 5(a), labelled "Simulated"). It is fitted from relative ASD amplitudes with a field-independent optical prefactor, so any field dependence of excitation or detection is absorbed into gM(B) (Fig. 4(b) magnon amplitude rises by about three times from 1.0 to 1.45 T). No uncertainty.

**Literature.** Not compared with any independent estimate.

**Alternatives.** Optical detuning (the gM fit cannot separate it from gM, since gP is fixed at 1 T); momentum-window weighting through the two-mode approximation.

**Standard practice.** P-4, P-21 unmet.

**Strongest reading.** A model-dependent ratio of effective excitation amplitudes of order 10, not yet a material coupling ratio.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(c), 4(b), 5(a), S2(d)
- **Would settle it:** gM/gP at several pump and probe wavelengths, showing it is independent of them.
- **Summary:** Model-dependent; optical field dependence not removed.

### E-08: factor of two

**Check.** Fig. 5(a) and Fig. S2(d) run from about 10 to 28, a factor of 2.8.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 5(a), S2(d)
- **Would settle it:** None needed.
- **Summary:** The plotted range is nearly a factor of three.

### E-09: magnon amplitude larger

**Check.** Follows from gM/gP of 10 to 28 and equal source terms in eqs. (S33)-(S34); it is a model statement and inherits E-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: eqs. (S33), (S34)
- **Summary:** As a model statement it follows from the fitted ratio.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04, E-05, E-07
- Registry changes made in this phase: none
