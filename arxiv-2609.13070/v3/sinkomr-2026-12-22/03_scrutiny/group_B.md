# Group B: Edge signal and its identification

### B-01: faster relaxation on edge

**Check.** Fig. 2D shows the on-edge decay shifted to shorter delay than the off-edge decay, consistent with about 60 against 39 Hz in Fig. 2G.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2D
- **Summary:** Two decay curves separate clearly at 50 K.

### B-02: edge peaks, flat bulk

**Claim (verbatim).** "Γ shows a constant value over the bulk sample area while two peak signatures show up at the corresponding edge positions" (p. 4, Fig. 2F, G)

**Internal evidence.** Fig. 2F, G show peaks of about 20 Hz over a background of about 39-40 Hz at both boundaries of the overlap region, in two linecuts (L1, L2). Fig. 3B repeats the peak at seven temperatures. The solid lines are fits and are marked as such.

**Literature.** No outside source needed.

**Alternatives.** Topographic steps could change the NV height or cause optical artefacts; L3 (B-05) argues against a generic edge artefact.

**Standard practice.** Error bars would be normal (P-3); their absence is small against the peak height.

**Strongest reading.** Γ is enhanced at the two boundaries of the overlap region in the 45° device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2F, G, Fig. 3B
- **Summary:** Peaks at both boundaries are seen in two linecuts and across temperatures.

### B-03: inverse-square distance dependence

**Claim (verbatim).** "The measured spin relaxation rate exhibits an inverse square dependence on the shortest distance between the NV center and sample edges as shown by a zoomed-in view in Fig. 2G, in agreement with our theoretical prediction" (p. 4)

**Internal evidence.** Fig. 2G shows a fit with no exponent comparison, residuals or log-log plot. The fitted FWHM is about 0.17 µm (±0.02), about 1.4 times the 2×60 nm expected for 1/d².

**Literature.** The exponent depends on current correlation length: a fully correlated line current gives 1/d², short-range fluctuations 1/d³ (derivation, this review).

**Alternatives.** A broadened or differently shaped profile (finite channel width, disorder, buried edge) could fit as well.

**Standard practice.** A distance-law claim normally shows the exponent fitted as a free parameter with uncertainty (P-15).

**Strongest reading.** The data are compatible with a narrow line-like source at the boundary.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2G, p. 3
- **Would settle it:** Fit Γ against distance with the exponent and NV height free.
- **Summary:** A peaked profile is shown; the exponent is not tested.

### B-04: critical fluctuations negligible

**Check.** Liu et al. see the critical enhancement of Γ near Tc and a T² law at low temperature [C-008]; at 50 K, about 0.6 Tc, neglecting it is reasonable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-008
- **Summary:** 50 K is well below the 86 K transition where [55] sees the critical peak.

### B-05: no variation over pristine flakes and substrate

**Check.** L3 is flat within its scatter, with dense points near the flake boundaries. It is a useful null against generic edge artefacts; it does not cover a step where one flake drapes over another.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2E, F
- **Summary:** L3 crosses single-flake boundaries without a peak.

### B-06: edge noise is from gapless edge modes

**Claim (verbatim).** "Next, we present one-dimensional (1D) scanning-probe NV relaxometry results to show direct evidence of topological edge modes in 45° twisted BSCCO." (p. 4; also Abstract)

**Internal evidence.** The data establish enhanced GHz noise at the boundaries of the overlap (B-02), absent at 37° (D-04) and above the 45° device's Tc (Fig. 3B, 110 K). The link to edge modes is the Eq. 1 fit, whose parameters are not given.

**Literature.** Can et al. predict chiral edge modes at this interface [C-002]; a prediction is not identification.

**Alternatives.** (i) Quasiparticle states from broken pairs at rough or pair-breaking edges, such as d-wave Andreev states, which Pathak et al. separate from the intrinsic chiral edge physics [C-004]; (ii) strain, disorder or degradation where a flake crosses the other's step. L3 (B-05), 37° and T above Tc argue against generic edges, but not against these at particular orientations or devices. Edge orientation per angle is not stated.

**Standard practice.** The absolute amplitude should be checked (P-14). It cannot be recomputed here: the current spectral density and layer number in Eq. 1 are in the Supplement. A bound from a few e²/h channels (about 0.1 Hz against 20 Hz) does not apply, because it assumes each carrier's current follows its group velocity. Bogoliubov edge states do not obey that [C-004], so their noise can be much larger. The size neither supports nor excludes them.

**Strongest reading.** The boundaries of the overlap region host excess low-frequency current noise that is tied to the superconducting state and, in the devices shown, to twist angle.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F, G, Fig. 3C, Eq. 1; C-002
- **Would settle it:** Publish the model with all parameters and show the absolute amplitude; or measure edge noise on single-flake and non-45° overlap edges of matched orientation and thickness.
- **Summary:** Edge-localized noise tied to superconductivity and twist angle is shown; its identification as topological modes is not, with the model unavailable and ordinary edge states not excluded.

### B-07: the edge modes are chiral

**Claim (verbatim).** "Chiral edge modes in twisted BSCCO are visualized using NV spin relaxometry method." (Conclusions; title)

**Internal evidence.** The relaxation rate is a noise power. No measurement shows a handedness: no static edge field at zero field, no sign reversal with a training field, no directional quantity. Chirality is taken from the theory that is assumed.

**Literature.** Pathak et al. propose static edge-current fields as the direct manifestation of the chiral state [C-004]; that measurement is not reported at zero field.

**Alternatives.** Any non-chiral edge-localized excitation gives the same Γ profile.

**Standard practice.** A chirality claim needs a time-reversal-odd observable.

**Strongest reading.** Edge-localized noise; its chirality is untested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-06
- **Basis:** paper: Figs. 2-3 (no direction-sensitive measurement)
- **Would settle it:** Static NV imaging of edge fields at zero in-plane field after field cooling with opposite training fields.
- **Summary:** T1 relaxometry measures noise power and cannot show a propagation direction.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
