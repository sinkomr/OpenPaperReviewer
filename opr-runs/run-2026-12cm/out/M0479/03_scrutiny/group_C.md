# Phase 3: Group C, Valley ratio and electrical detection

### C-01: Pv rises to 4 % at the LA phonon energy

**Claim (verbatim).** "the valley polarization ratio increased with the excess energy and reached 4% with an abrupt transition near the LA phonon energy of 28 meV" (p. 5, Fig. 2(f))

**Internal evidence.** Fig. 2(f): 1.4, 1.3, 3.3, 4.3, 4.1 % at 0.011–0.092 eV. The point at 0.029 eV, already above 28 meV, is still low; the rise lies between 0.029 and 0.049 eV.

**Literature.** Gap value used (0.66 eV) sets the energy axis; [31] puts the room-temperature indirect threshold at 0.62 eV [C-009].

**Alternatives.** A changing hole fraction in the slow fit, or absorption-strength normalization, could also make a step.

**Standard practice.** Error bars and denser points are needed to place an onset (P-11).

**Strongest reading.** Pv is about 1.3–1.4 % at the two lowest energies and 3–4 % at the three higher ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(f)
- **Would settle it:** More wavelengths between 0.02 and 0.05 eV with uncertainties.
- **Summary:** The step is between 29 and 49 meV, so an onset at 28 meV is not resolved.

### C-02: LA-emission role in valley injection

**Claim (verbatim).** "the interband transition with the emission of an LA phonon may play a key role in inducing valley polarization" (p. 5)

**Internal evidence.** Only the coincidence of the step with 28 meV is offered, and the step is not resolved (C-01).

**Literature.** [44] is cited for LA dominance; only its abstract was reached, which concerns holes in stress-split bands [C-012].

**Alternatives.** Photon-energy dependence of the polarization selection rules, TA/TO channels, excitons.

**Standard practice.** A calculation of polarization selectivity per phonon branch (P-6).

**Strongest reading.** A hypothesis, worded as "may".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Phonon-resolved transition-rate calculation or temperature-dependent Pv.
- **Summary:** Offered as a possibility with no test.

### C-03: Anisotropy angle 0.013

**Check.** Recomputed: with m_l = 1.59, m_t = 0.082 and Pv = 4 %, the electron-only angle is 0.46·Pv = 0.018; adding hole conductivity with a mobility ratio 1900/3900 (recalled) gives 0.012–0.013.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (5)
- **Summary:** The value follows from Pv = 4 % within the Drude model.

### C-04: Angle large compared with spin Hall angles

**Claim (verbatim).** "This value of 𝜃ani ≈ 0.013 is remarkably large compared with 𝜃H in semiconductors at room temperature" (p. 5)

**Internal evidence.** 0.013 against about 1e-4 (p-Si) and 1e-3 (n-Ge).

**Literature.** Both benchmark values are in the sources [C-003, C-004].

**Alternatives.** The angles measure different things: θani is proportional to the valley polarization created (4 % here), while a spin Hall angle is normalized to the spin current.

**Standard practice.** Compare like with like, for example output voltage per absorbed photon (P-8).

**Strongest reading.** The transverse/longitudinal charge ratio here is numerically larger than those spin Hall angles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004; paper: p. 5
- **Would settle it:** A common figure of merit for both conversions.
- **Summary:** The numbers are right but the two ratios are not equivalent figures of merit.

### C-05: Electrical detection of the valley polarization

**Claim (verbatim).** "long enough to detect the valley polarization in electrical transport measurements" (Abstract; p. 5; conclusion; Appendix B)

**Internal evidence.** Fig. 4(b) shows a clean 180°-periodic transverse voltage under bias; its amplitude is linear in fluence at low fluence (Fig. 4d). The voltage is normalized, so no absolute value or comparison with θani is possible.

**Literature.** The Sasaki-effect literature [19], [20] is cited; not opened.

**Alternatives.** By cubic symmetry, any pump-induced anisotropy (hole alignment included) gives a sin 2θ transverse signal peaking at 45° for bias along [100], so the angular dependence does not identify valleys. Weighted by lifetime, the long component should dominate a time-integrated signal if it is electronic, which is an inference from the optical data. Bias-independent sources (contacts, photon drag, Dember with misaligned arms) are not excluded in the text beyond subtracting an offset.

**Authors' possible reply.** The pump and bias geometry is that of the THz experiment, where the slow component carries most of the time integral (roughly 80 % or more, review estimate from Fig. 2(c)), and offsets are subtracted. This supports a long-lived origin, but an angle-independent offset subtraction is not a zero-bias null, and the electron origin of the slow component is itself not isolated (B-07).

**Standard practice.** Reversal and linearity of the signal with bias, zero-bias null, a crystal orientation that removes the L-valley term, and an absolute value checked against θani (P-5, P-6, P-14).

**Strongest reading.** A pump-polarization-dependent transverse photovoltage is detected under bias; attributing it to valley polarization is consistent with the optical data but not independently shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Appendix B
- **Would settle it:** Bias sweep including zero and reversed bias, a hole-only crystal orientation, and the absolute voltage against the value predicted from θani.
- **Summary:** A transverse photovoltage is shown, but its symmetry fits any photoinduced anisotropy and no bias or orientation control is reported.

### C-06: Peak at 45°

**Check.** Fig. 4(b,c): maxima near 45° and 225°, phase about 45° at all five fluences. This is the symmetry expected (see C-05 for what it does not discriminate).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b,c)
- **Summary:** The data show the stated angle.

### C-07: Linearity shows one-photon absorption and Ohmic response

**Claim (verbatim).** "The amplitude scales nearly linearly at low fluences, indicating that the signal originates from a one-photon absorption process and non-Ohmic responses are ruled out." (Appendix B, Fig. 4(d))

**Internal evidence.** Fig. 4(d): amplitude roughly proportional to fluence up to about 3–5 µJ/cm2.

**Literature.** Not applicable.

**Alternatives.** Fluence linearity supports one-photon injection. It says nothing about linearity in the bias field, which is what "non-Ohmic" refers to.

**Standard practice.** A bias sweep (P-14).

**Strongest reading.** Low-fluence linearity is consistent with one-photon carrier injection.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Transverse voltage against bias voltage.
- **Summary:** Fluence linearity cannot rule out a non-Ohmic (bias-nonlinear) response.

### C-08: Saturation from long-lived carriers

**Check.** Plausible in a DC measurement, but the sample conductance against fluence is not shown and the THz data have only three points at different fluences.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Longitudinal resistance under pumping against fluence.
- **Summary:** No conductance measurement backs the explanation.

### C-09: First DC transverse voltage from optical valley polarization

**Check.** Stated "to our knowledge". Two web searches in this run found no earlier experiment; the search was not exhaustive and the older literature was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Appendix B
- **Summary:** No prior report was found in a limited search.

### C-10: No Sasaki effect for bias along [100]

**Check.** Along a four-fold axis all four L valleys are equivalent, so a field there heats them equally and gives no transverse field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 18
- **Summary:** Follows from cubic symmetry.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: splits or merges, or none: none
