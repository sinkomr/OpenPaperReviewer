# Group B: Centrifuge excitation and phonon population dynamics (Fig. 2)

Citation ids: C-002 (ref 8, full text), C-005 (Wefers et al. 1998, abstract), C-006 (Korobenko et al. 2014, record only), C-009 (optical-centrifuge work in a liquid, arXiv:2306.01955, abstract), C-010 (zero-acceleration centrifuge, arXiv:2507.12689, abstract), C-013 (ref 44 record with correction notice).

### B-01: Resonance at the phonon frequency

**Check.** Fig. 2B (a 3D map without an intensity scale beyond "arb. units") shows Raman peaks on the cross-sections at CFG frequency ±2.35 THz, with the paper's red dashed markers. The map is hard to read quantitatively: I cannot confirm from it that no other resonance exists across 1–7 THz, but the paper itself says only one was seen (p. 4). The centrifuge frequency convention (rotation frequency versus Raman shift) is defined in Supplementary Sec. 3 (not supplied); this affects whether the resonance "matching the E(1)g frequency" is a factor 2 statement, but the match between the Raman peak and the static mode implies the plotted axis is the Raman shift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2B shows a resonance at ±2.35 THz; the map is hard to read quantitatively.

### B-02: Handedness of the drive sets the sign of the Raman peak

**Claim (verbatim).** "changing the direction of the centrifuge results in the corresponding change in the sign of the predominant Raman peak, indicating directionality in the phonon response to the centrifuge excitation" (p. 4; Fig. 2B)

**Internal evidence.** Fig. 2B, plotted against signed centrifuge frequency, shows the resonance on both signs of the frequency axis with the Raman peak on the opposite side of the shift axis. That fits the angular-momentum selection rule of ref 34 (the paper's reading), which was not opened (C-006, record only).

**Literature.** Ref 34 describes the Stokes/anti-Stokes selection for molecular superrotors; applying it to a solid phonon is the paper's extension.

**Alternatives.** A helicity-dependent optical effect not tied to the phonon (for example a polarization-dependent spectrometer response) would also flip with helicity; the resonance in frequency at the phonon value (B-01) argues against it.

**Standard practice.** Both helicities and a frequency scan, as done.

**Strongest reading.** The Raman sideband at the phonon frequency changes side with the centrifuge direction, so the excited population has a definite sense of rotation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B
- **Summary:** the sideband flips with centrifuge direction at the phonon resonance, as the angular-momentum rule predicts.

### B-03: Population lifetime of 281 ps

**Claim (verbatim).** "The phonon population lifetime of 281 ps, observed directly by time-resolved Raman scattering at 1.4 K, far exceeds the coherence lifetime deduced from its Raman linewidth" (pp. 2–3; Fig. 2C)

**Internal evidence.** Fig. 2C (about 30 points) shows the sideband intensity rising over the 139 ps pump to a peak near +25 ps and falling to ≈0.37 at 300 ps, ≈0.09 at 700 ps and ≈0.01 at 1300 ps (±0.03). For comparison, exp(-300/281) = 0.34 of the peak, consistent with the stated value. The fitted ±7 ps is the statistical error of one trace; the model (four-wave mixing plus population) is in the supplement. One temperature, one trace; no temperature dependence of τph is shown, though the later argument (D-05) needs it. The Faraday tails in Fig. 3A decay with similar times: exponential fits to my readings give 295 ps (red) and 238 ps (blue) over 300–600 ps, within the scatter of 281 ps, which is an independent signature of a slowly decaying population.

**Literature.** C-002 (ref 8): IR-active phonon lifetimes of 0.6 ps at 10 K; much longer than IR-mode values, but long optical-phonon lifetimes are known in low-frequency modes of some crystals (the paper cites ref 43).

**Alternatives.** A slowly decaying non-phonon Raman signal (heating, a crystal-field population, or a thermal grating) at the sideband frequency would give a similar decay. The resonance at the mode frequency (B-01), the helicity dependence (B-02) and the matching Faraday tail all point to the phonon; a decay time at another temperature, or the Stokes/anti-Stokes ratio, would add to it.

**Standard practice.** A lifetime of this size, a tier-3 claim, would normally carry a second line of evidence such as the temperature dependence of τph (P-13, P-27). The Faraday tail partly serves that purpose.

**Strongest reading.** The sideband at the phonon frequency decays with a 1/e time of ≈280 ps at 1.4 K, and the Faraday tail decays similarly.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C; Fig. 3A; C-002
- **Summary:** the Raman tail decays with ≈280 ps and the Faraday tail agrees; no temperature series or other check on its origin.

### B-04: Comparison with other modes and with the spin lifetime

**Claim (verbatim).** "This lifetime is two orders of magnitude longer than that of other phonon modes and surpasses the paramagnetic spin relaxation time" (p. 3)

**Internal evidence.** No lifetime of any other CeF3 mode is measured or shown; the paper says (pp. 4–5) that the lifetimes of the other phonons and the CEF state are "much shorter" without data. Against the coherence lifetime of the same mode (≥6 ps), 281 ps is a factor of ≈47 (less than two orders); against the 0.6 ps IR mode of ref 8, a factor of ≈470. The spin lifetime comparison uses 74 ps from C-04.

**Literature.** C-002: 0.6 ps IR phonon, 39 ps spin lifetime at 10 K.

**Alternatives.** None for the comparison; the issue is which modes are compared.

**Standard practice.** Compare measured lifetimes of modes of the same crystal.

**Strongest reading.** 281 ps is far longer than the 0.6 ps IR phonon of ref 8 and ≈47 times the coherence lifetime lower bound of the same mode; it exceeds the fitted spin lifetime if C-04 holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: pp. 2, 4; C-002
- **Would settle it:** time-resolved lifetimes of the other E modes of the same crystal.
- **Summary:** compared with a different crystal's mode and the same mode's coherence time, not with other CeF3 modes.

### B-05: Inhomogeneous broadening

**Claim (verbatim).** "indicating that inhomogeneous broadening dominates the Raman scattering process" (p. 6)

**Internal evidence.** The paper's own numbers: the static line is "close to the instrumental broadening" (p. 3), so the 6 ps is a lower bound on the coherence time. A lower bound of 6 ps cannot show that the homogeneous width is much smaller than the measured width unless the true T2 is known; with τph = 281 ps, T2 could be anywhere from 6 ps up to 2τph = 562 ps. So the data shown do not distinguish inhomogeneous broadening from an instrument-limited line. A direct measure of T2 (decay of the coherent birefringence oscillation, Fig. S3, not supplied) could.

**Literature.** Not applicable.

**Alternatives.** Resolution-limited homogeneous line.

**Standard practice.** Compare the homogeneous width, from a time-domain coherence decay, with the static width.

**Strongest reading.** The Raman line is narrow, at the instrument limit, and the population lives much longer than the lower bound on the coherence time.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: p. 3 (linewidth near instrumental broadening); p. 6
- **Would settle it:** the coherence decay time of the 422 fs oscillation (Fig. S3) against the static linewidth.
- **Summary:** a resolution-limited lower bound on T2 cannot show that inhomogeneous broadening dominates.

### B-06: Angular momentum persists under dephasing

**Check.** The sign of the dominant sideband follows the helicity (Fig. 2B), so the population keeps a sense of rotation; the delay at which Fig. 2B was taken is not stated. That the population keeps its rotation sense does not depend on how the dephasing is described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the sideband sign follows the helicity; the delay of Fig. 2B is not stated.

### B-07: Effective field proportional to the population

**Claim (verbatim).** "the spin accumulation is driven by the phonon effective magnetic field proportional to the incoherent Raman scattering intensity" (p. 6; Eq. 2)

**Internal evidence.** The model assumption B(t) = B0 n(t) with B0 free (p. 6). The Faraday data of Fig. 3A (300–600 ps) follow n(t) as expected for any response proportional to the population (see C-04), but they cannot test the assumption against another that also follows n(t), such as a direct gyrotropy proportional to the phonon angular momentum (C-03).

**Literature.** Ref 8 used the same form with a theory-fixed amplitude; here B0 is free.

**Alternatives.** See C-03.

**Standard practice.** A model assumption is normally tested by a second observable.

**Strongest reading.** A response proportional to n(t) fits the 300–600 ps data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 2, Fig. 3A
- **Would settle it:** the same model at several temperatures with measured n(t) and τs.
- **Summary:** consistent with the data but not tested against another mechanism that also follows n(t).

### B-08: "Never applied to solids before"

**Claim (verbatim).** "a coherent control scheme never applied to solids before" (Abstract; p. 2)

**Internal evidence.** A statement about the literature. The paper cites ref 33 (Wefers, Kawashima, Nelson 1998) for rotational control in crystalline solids by delayed linearly polarized pulse pairs and ref 34 for the centrifuge in gases (p. 2).

**Literature.** C-005 (abstract, Crossref): ref 33 controls the two-dimensional trajectory of an E-symmetry optic phonon in quartz with pairs of pulses and "arbitrarily shaped excitation waveforms", including circular trajectories. So circular phonon motion in a solid has been driven coherently by shaped fields; what ref 33 did not use is a chirped counter-rotating circular pair, that is, the optical centrifuge. C-009: the centrifuge has been applied to rotons in superfluid helium (a liquid); C-010: a zero-acceleration, constant-frequency centrifuge (the type used here, "cfCFG") is from the same group. A web search for applications of an optical centrifuge to a crystal found none (the search is not exhaustive).

**Alternatives.** The claim could hold for the centrifuge only, or fail if an unseen earlier use exists.

**Standard practice.** A priority claim should be limited to the specific scheme; the paper's p. 2 text does so by naming the centrifuge.

**Strongest reading.** To the extent searched, this is the first use of an optical centrifuge on a crystal; related shaped-pulse control of a degenerate phonon in quartz exists (ref 33).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p. 2; C-005; C-009
- **Summary:** no earlier centrifuge on a solid found, but a negative search is not proof and ref 33 is a close relative.

### B-09: Averaging of the birefringence oscillation

**Check.** The 422 fs period corresponds to 2.370 THz; the static line sits at 2.3512 THz (425.3 fs) at 11 K (Fig. 1B), a 0.8% difference of 0.019 THz, outside the static peak error (±0.0015 THz). The time-domain value may be from a different temperature, but the paper does not say. Probe stretching to ≈5 ps averages out a 0.42 ps oscillation, so the method is sound in principle. Fig. S3 is not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** averaging a 0.42 ps oscillation over 5 ps is routine; the 422 fs figure sits 0.8% off the 2.35 THz line.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
