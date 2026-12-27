# Phase 3: group F

### F-01: predominantly one-way transfer

**Claim (verbatim).** "At the magnon-phonon resonance, we find predominantly unidirectional energy flow from magnons to phonons" (Abstract)

**Internal evidence.** No energy is measured; this is read from the model. With fitted values near 1.36 T (gamma_M/2pi about 0.75 GHz, gamma_P/2pi 0.06 GHz, |V|/2pi 0.043 GHz) the cooperativity 4V^2/(gamma_M gamma_P) is about 0.16. Magnon-to-phonon transfer is driven by the much larger magnon amplitude; the reverse channel drains the phonon at about 4V^2/gamma_M = 10 MHz into a magnon that leaves. Only about 1 to 2 % of the magnon energy reaches the phonon (reviewer estimate 4V^2/(gamma_M(gamma_M+gamma_P)), about 1.2 %).

**Literature.** None needed.

**Alternatives.** The conclusion holds for any |V| well below |gamma_M - gamma_P|/4, so it is insensitive to the doubts on E-04 and E-05.

**Standard practice.** P-13.

**Strongest reading.** In the weak-coupling regime the fitted model describes, net transfer goes from the fast-decaying magnon to the phonon.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: eqs. (S10), (S11), Fig. S2(b)
- **Summary:** Follows from weak coupling and fast magnon loss.

### F-02: back-action limited by kinetic magnon loss

**Claim (verbatim).** "the possible back-action is limited by kinetic losses of coherent magnons." (Abstract)

**Internal evidence.** The model assumes escape from the probe spot (eq. S12). Fig. 4(a) and Fig. S3 show fast early and slower late magnon signals.

**Literature.** [57] shows spin-wave packets in CrSBr leave the pump spot, with velocity proportional to thickness [C-004]. Scaling its 1.1 km/s at 132 nm to 70 nm gives about 0.6 km/s, and 4v/d with d = 1 um gives 0.38 GHz, close to the fitted 0.40 GHz at 1 T (reviewer estimate).

**Alternatives.** Intrinsic or pump-heating damping; not separated by a spot-size series. The scaled velocity agreement makes escape the leading explanation.

**Standard practice.** P-7: a spot-size dependence would test it; optional.

**Strongest reading.** Magnon loss, plausibly mostly escape, limits return flow.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: eq. (S12), Fig. S3; C-004
- **Summary:** Consistent with published thickness-scaled spin-wave velocity.

### F-03: group velocity of several km/s

**Claim (verbatim).** "most of the magnons with high in-plane momenta escape the probe region as their group velocity is as high as several kilometers per second [57]." (p. 8)

**Internal evidence.** The paper gives no velocity measurement or thickness for the Fig. 4 sample; other slabs are at most 75 nm, and 16.8 GHz at 2.3 km/s implies about 68 nm.

**Literature.** [57] reports 1.1 +/- 0.1 km/s at 132 nm and 2.5 +/- 0.1 km/s at 332 nm, linear in thickness, and uses about 3 km/s in one range estimate [C-004, preprint]. Scaled to this slab: about 0.6 km/s. [25] reports 1.0 and 0.7 km/s for its 24 GHz mode and 3.0 km/s for a 34 GHz mode [C-002].

**Alternatives.** A much thicker slab, which the phonon frequency argues against.

**Standard practice.** P-15.

**Strongest reading.** Velocities of a few km/s occur in thick CrSBr; here magnons would leave the spot at roughly 0.5 to 1 km/s, which still explains the decay.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-002; paper: p. 8
- **Would settle it:** A pump-probe separation scan on the same membrane.
- **Summary:** Escape is supported; several km/s applies to thicker crystals than this one.

### F-04: distance to hybridization

**Claim (verbatim).** "|V | is not too far from the hybridization condition |γM − γP |/2" (Sec. III)

**Internal evidence.** Eqs. (S10)-(S11) at resonance have eigenvalues -(gamma_P+gamma_M)/4 +/- sqrt((gamma_M-gamma_P)^2/16 - V^2). The exceptional point is at |V| = |gamma_M - gamma_P|/4, not /2.

**Literature.** Standard coupled-mode algebra.

**Alternatives.** None.

**Standard practice.** P-15: at 1.36 T the threshold is about 0.17 GHz against 0.043 GHz, a factor of 4 (8 with the printed formula).

**Strongest reading.** Coupling is about four times below the exceptional point in this model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: eqs. (S10), (S11), Fig. S2(b)
- **Would settle it:** Correct the threshold.
- **Summary:** The threshold is |gamma_M - gamma_P|/4.

### F-05: patterning gives strong coupling

**Claim (verbatim).** "Reducing these losses by lateral patterning of the CrSBr membrane should therefore drive the system through an exceptional point" (Sec. III)

**Internal evidence.** No patterned device or calculation is shown.

**Literature.** None cited.

**Alternatives.** Reaching the threshold needs gamma_M/2pi below about 0.23 GHz. That requires most present loss to be escape, no large edge scattering, and unchanged V and phonon modes in a patterned membrane; confinement would also discretise the magnon spectrum.

**Standard practice.** P-11.

**Strongest reading.** Reducing magnon loss by a few times would approach the exceptional point, if the loss is mostly escape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Linewidth against lateral size in patterned membranes.
- **Summary:** A hypothesis, worded as an expectation.

### F-06: optical interface demonstrated

**Check.** Magnon and phonon dynamics and their interplay are read out optically in a suspended membrane (Figs. 4, 5).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5
- **Summary:** Demonstrated by the pump-probe data.

### F-07: route to quantum transduction

**Check.** No transduction efficiency, occupancy or coherence is measured. The model cooperativity is about 0.16, and at 4 K a 16.8 GHz mode holds about 4.5 thermal quanta before laser heating. "Paving the way" is too vague to test as written.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract, Sec. III
- **Would settle it:** A stated figure of merit and the gap to it.
- **Summary:** Outlook without a quantitative path.

### F-08: novelty

**Check.** [27] treats strain-launched magnons in a supported flake, non-resonantly [C-003]; [51] studies propagating acoustic phonons in bulk (abstract) [C-005]; [50] is theory for ferromagnets [C-008]. One extended web search found no earlier experiment on CrSBr breathing modes with magnons.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-005; C-008
- **Summary:** No prior breathing-mode experiment was found.

## Group F summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
