# Scrutiny, group D: Bend: spin-polarized spectra and models

### D-01: Spin contrast within ±0.8 mV

**Claim (verbatim).** "For the tip being polarized at +1 T and -1 T, we can clearly see a DOS difference within the energy range 0.8 mV" (Results, p. 8)

**Internal evidence.** At positions 1 and 2 the two +1 T runs agree within the window while the -1 T run differs strongly. Outside the window the two +1 T runs differ from each other by up to about 0.35 units at position 1. Position 3 shows one spectrum per field, although the text describes +1, -1, +1 T at three positions.

**Literature.** Not needed for the observation.

**Alternatives.** Its cause is judged in D-03.

**Standard practice.** Show an off-defect reference with the same tip.

**Strongest reading.** At the bend, spectra recorded at +1 T and -1 T differ reproducibly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f
- **Summary:** Spectra at +1 T and -1 T differ well beyond the repeat scatter at positions 1 and 2; position 3 has no repeat.

### D-02: Polarization sign reverses with energy

**Claim (verbatim).** "we find that the sign of the polarization of the DOS is reversed for positive and negative energies. This observation is similar to the spin-polarization of YSR bound states" (Results, p. 8)

**Internal evidence.** Positions 1 and 2: -1 T higher at negative bias, +1 T higher at positive bias. Position 3 shows the opposite order but also reverses. The crossing is not at zero. **Literature.** [C-003] found opposite spin polarization for the two members of YSR pairs. Here there are no resolved peak pairs, so the resemblance is limited to the sign change, which D-03 examines.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f; ref. [36]
- **Summary:** The difference between the two field runs changes sign between negative and positive bias at all three positions, as reported for YSR states in ref. [36].

### D-03: Enhanced in-gap DOS is from interacting magnetic impurities

**Claim (verbatim).** "we propose that the enhanced DOS within the superconducting gap may be caused by the interactions between several magnetic impurities." (Results, p. 8)

**Internal evidence.** The wording is 'may be'. Symmetry argument (derivation in this review): the Fig. 4f caption gives spectra "at 1T, -1T and 1T again", read here as taken in field. If tip moment, sample moments and field then all reverse, time-reversal symmetry requires identical spectra. A difference therefore needs something that does not reverse (a pinned sample moment, a different vortex arrangement, or drift). A pinned moment would make this a valid spin measurement; the paper does not show which applies. Its wording "polarized the STM tip in a +1 T field and measured" (p. 8) could also mean zero-field acquisition, and then the sample moments' history would need stating.

**Literature.** [C-003] set the tip at ±1.5 T and then the adatom moment separately with ±20 mT, which separates the two.

**Alternatives.** Vortices entering at 1 T (spacing about 49 nm, calculation), hysteretic tip or junction changes.

**Standard practice.** All four tip and sample orientations, or a stated pinned moment.

**Strongest reading.** Magnetic impurities remain a possible cause.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 4f
- **Summary:** As a hedged proposal it is allowed by the data, although the protocol does not yet separate spin contrast from other field-reversal effects.

### D-04: Off-zero crossing is additional evidence

**Claim (verbatim).** "A careful identification of the crossing point between the SP-STS spectra at +1 T and -1 T reveals that it is not at zero energy for position 1 and position 2." (Results, p. 9)

The off-zero crossing is visible in Fig. 4f (observation). The paper introduces it as 'additional evidence for this hypothesis' and shows that a two-impurity model can produce particle-hole asymmetric polarization (Fig. 4g). A model showing that the hypothesis can give the feature does not show that alternatives cannot; any non-spin difference between the two runs, such as drift or a changed background, also moves the crossing (speculation).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f,g
- **Would settle it:** Show the crossing position at off-defect and non-magnetic reference points.
- **Summary:** The crossing is off zero, but that is offered as further evidence for magnetic impurities without showing other causes would give zero.

### D-05: Ensemble model fills the gap like the data

**Claim (verbatim).** "The large ensemble of impurities generates a DOS that fills the superconducting gap of Fe(Te,Se) (see Supplementary Fig. S10), which is in agreement with the spectra shown in Fig. 3g,i." (Results, p. 9)

Fig. S10c spectra have strong, position-dependent peaks, unlike the smooth flat curves highlighted in Fig. 3g. No thermally broadened model spectrum is overlaid on data and the positions and couplings are chosen (random about the transition point), as the supplement states when it calls this a qualitative sanity check. Strongest reading: a disordered ensemble can put weight throughout the gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10c; Fig. 3g
- **Would settle it:** Overlay thermally broadened model spectra on Fig. 3g.
- **Summary:** Fig. S10 shows many sharp in-gap peaks that fill parts of the gap; it does not reproduce the nearly flat measured spectra quantitatively.

### D-06: Model qualitatively simulates the spin spectra

**Claim (verbatim).** "The example in two points of the ensemble is given in Fig. 4i, which qualitatively simulates the measured SP-STS in Fig. 4f." (Results, p. 9)

Fig. 4i shows coherence peaks at ±Δ and modest differences between the spin channels; Fig. 4f shows monotonic backgrounds without a gap edge and much larger differences at positions 1 and 2. The energy axis is in units of Δ with no value, so the two cannot be compared in millivolts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f,i
- **Would settle it:** Plot model asymmetry and measured asymmetry on one energy axis.
- **Summary:** The model gives some spin-dependent in-gap difference, but with gap and coherence-peak structure and small contrast unlike the measured curves.

### D-07: Flat DOS at the bend is from coupled impurities, not a Majorana mode

**Claim (verbatim).** "the flat DOS within the superconducting gap is most likely due to irregularly coupled magnetic impurities instead of a dispersing Majorana mode with topological origin" (Discussion, p. 10)

**Internal evidence.** Established: a gap-filled, inhomogeneous spectrum at the bend (C-05, C-06), a lattice shift well below π (C-07) and spectra that differ between +1 and -1 T (D-01). Not established: that impurities are present (none imaged), that they are magnetic and coupled (the spin protocol does not separate tip and sample, D-03), or that the model reproduces the data (D-05, D-06).

**Literature.** [C-005] (which shares an author with this paper) reached the topologically trivial conclusion for such defects and attributes the gap filling to sub-surface debris warping the top layers, likely Fe clusters. That supports 'not a Majorana mode' and makes Fe-based scatterers plausible, but does not show that magnetic coupling fills the gap. The Majorana proposal it answers is [C-006].

**Alternatives.** Non-magnetic scattering by sub-surface debris in a sign-changing superconductor; strain.

**Standard practice.** Direct evidence of the scatterers (for instance tip-induced repositioning as in [C-005]) and a spin protocol with controlled sample moment.

**Strongest reading.** The bend is unlikely to host the proposed π-shift Majorana mode, and its in-gap states show field-reversal differences compatible with magnetic scatterers.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4; C-005; C-006
- **Would settle it:** Spin spectra with tip and sample moments set independently, plus reference spectra away from the bend.
- **Summary:** The sub-π shift argues against the π-wall Majorana reading; the impurity and magnetic origin is not established.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-07
- Registry changes made in this phase: none
