# Phase 3: Group C: Temporal order in the bidisperse packing

### C-01: Rigid-body rotation

**Claim (verbatim).** "After a transient regime, the entire amorphous structure starts rotating counterclockwise as a rigid body with a high degree of coherence." (p. 2)

**Internal evidence.** Two trajectories at radii of about 13 and 25 D_s each sweep about 250° in 2 h, matching 2 h / 2.8 h x 360° = 257°. The G(t) zeros give T = 2.77 ± 0.05 h, matching Fig. 3a. The rotation sense is taken up in C-02. The transient's length is not given.

**Alternatives.** A rigid rotation could be driven by a tilted or non-uniform plate. Particle chirality and boundary friction give the expected sense (counterclockwise for clockwise spinners), and the sense in monodisperse runs was reported as bias-set for achiral particles in [15].

**Standard practice.** A velocity-field fit over all particles with residuals would show rigidity directly; only two trajectories and P are shown (note, not required).

**Strongest reading.** Coherent rigid-like rotation of the packing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c inset, Fig. 2b, Fig. 3a
- **Summary:** Trajectories at constant radius and matching periods support coherent rotation (sense judged in C-02).

### C-02: Rotation sense

**Claim (verbatim).** "the entire amorphous structure starts rotating counterclockwise" (p. 2)

**Internal evidence.** The caption gives time as light to dark blue. The outer trace starts light at the lower left, passes the top and right, and ends dark at the lower right; the inner trace starts light at the right, passes the bottom and left, and ends dark at the top. Both are clockwise in the plotted X–Y axes.

**Alternatives.** Plotting image-pixel coordinates with Y pointing down would mirror the handedness; the text would then be right and the axis wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c inset and caption
- **Would settle it:** The video, or a statement of the coordinate convention.
- **Summary:** Both trajectories in the Fig. 1c inset run clockwise from light to dark.

### C-03: Persistence up to 7 hours

**Claim (verbatim).** "This periodic motion persists for up to 7 hours (see Supplemental Video 1 )." (p. 2)

**Internal evidence.** Fig. 1c ends near 5.2 h and Fig. 2b at 6 h. The video is not among the arXiv files.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** The video or the full trajectory record.
- **Summary:** The video is not supplied; plotted data reach 5 to 6 h.

### C-04: No envelope decay over a window above 7 h

**Claim (verbatim).** "its envelope does not decay over the entire experimentally accessible time window, which exceeds 7 hours." (p. 2)

**Internal evidence.** On the log axis, 1 decade spans 482 px at 800 dpi and the curve ends 345 px past 1 h: t = 10^(345/482) = 5.2 h. With T = 2.77 h this is 1.9 periods; even 7 h would be 2.5. Within the plotted range the maxima (0.88, 0.89, 0.94) do not decay.

**Alternatives.** The record may be 7 h with lags shown only to 5.2 h to keep enough time origins (p. 2: motion 'persists for up to 7 hours'). The plotted data do not show the 7 h statement but do not conflict with it either; the f_s = 0.41 trace of Fig. 2b still oscillates at full amplitude at 6 h.

**Strongest reading.** No visible decay of |G| up to about 5 h. The shortness of this window for long-range order is judged in C-07.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** G(t) over many periods, with the record length and number of time origins.
- **Summary:** No decay is shown to 5.2 h, under two periods; the window above 7 h is not plotted.

### C-05: Definition of G(t)

**Claim (verbatim).** "The ensemble average ⟨·⟩ runs over all particle pairs (i, j) and over independent time origins t0 ." (p. 2, Eq. (1))

**Internal evidence.** With y_i rescaled to [-1,1], uniform rotation gives y_i = cos(wt + p_i). Averaging over all pairs equals the autocorrelation of the mean Y(t) = (1/N) sum_i y_i = |m| cos(wt + p_m), m = (1/N) sum_i exp(i p_i). Then G(0) = |m|^2/2. For phases spread around a centred disc |m| is of order 1/sqrt(N) or less (N = 1825: 0.023), so G(0) is below about 3x10^-4. Fig. 1c shows 1. Even i = j alone gives 0.5 without normalisation.

**Literature.** Ref. [15] defines G with single-particle autocorrelations, normalised projections and a radial selection [C-002].

**Alternatives.** The plotted curve may be a normalised autocorrelation (i = j), or G(t)/G(0) of the residual mean. Neither is stated.

**Strongest reading.** The plotted curve can be an average over all pairs if it was divided by its value at t = 0, a step the paper does not state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 1c; C-002
- **Would settle it:** The formula actually computed, with its normalisation.
- **Summary:** As written, the all-pair average would be far below 1 at short lag; the plot needs an unstated normalisation.

### C-06: Constant-radius trajectories

**Check.** Radii about 13 and 25 D_s with jitter of about 1 D_s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both arcs keep their radius within the line noise.

### C-07: Long-range temporal order; a time crystal

**Claim (verbatim).** "Together, these features demonstrate long-range temporal order and identify this state as a time crystal." (p. 2–3)

**Internal evidence.** Data cover about 1.9 periods (C-04). The spectral peaks of Fig. 3a have widths of 0.5–0.7x10^-4 Hz, comparable to 1/(record length) = 5x10^-5 Hz for 6 h, so they cannot show a sharp line. Fig. 4b gives a monodisperse rotation rate falling as R^-2.4 to R^-3; if the bidisperse packing does the same, the period diverges with size.

**Literature.** Watanabe and Oshikawa define time order by a periodic correlation function in the limit of large volume [C-001]. Their no-go theorems are for equilibrium, but the definition shows what size dependence matters. Ref. [15] supports its monodisperse case with random phases in replicas (five of seven began rotating) and added noise [C-002].

**Alternatives.** A finite rigid body turned by a steady boundary torque rotates periodically without any time-crystalline order beyond that of a single rotor. Nothing shown for the bidisperse packing separates the two.

**Standard practice.** Many periods, repeated runs with random phase, response to perturbation, size dependence (P-24, P-25).

**Strongest reading.** The amorphous packing rotates coherently and periodically for the roughly two periods shown, at a period that matches between G(t), S(f) and single trajectories.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 3a, Fig. 4b; C-001; C-002
- **Would settle it:** A record of tens of periods for the bidisperse packing at two or more sizes, with the phase diffusion of the rotation angle.
- **Summary:** Periodic rotation is shown over about two periods; long-range order in the many-body sense is not.

### C-08: Spontaneous breaking of continuous time translation

**Claim (verbatim).** "the emergent periodic motion spontaneously breaks continuous time-translation symmetry." (p. 3)

**Internal evidence.** A-05 shows the period is not imposed by the drive. Spontaneity of the phase needs independent starts; none are reported here.

**Literature.** Ref. [15] reports random phase and onset in monodisperse replicas with other particles (five of seven began rotating) [C-002].

**Alternatives.** Onset could be locked to the start of the drive or the preparation.

**Standard practice.** Repeated starts (P-25, P-17).

**Strongest reading.** A period far from the drive's emerges; the continuous (not discrete) character follows. Because the drive is steady (p. 3; A-05), it cannot fix the rotation phase, so what is missing is a confirmation over repeats, a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-002
- **Would settle it:** The rotation phase at fixed time over repeated starts.
- **Summary:** The drive sets no period, but random phase over repeats is not shown for this packing.

### C-09: Rigid in space and time

**Claim (verbatim).** "a state of matter that is rigid in both space and time" (Abstract)

**Internal evidence.** Space: the particles move together as one body (C-01); no shear modulus, phonons or response is measured. Time: the period stays regular to about ±13% in the Fig. 2b trace under the particles' own noise; no perturbation is applied.

**Literature.** Ref. [15] tests temporal rigidity of the monodisperse crystal by injecting noise [C-002]; no such test is shown here.

**Alternatives.** A driven jammed disc turns as a body and keeps a steady mean rate without a separately established temporal rigidity.

**Standard practice.** Perturbation and recovery, or added noise (P-25).

**Strongest reading.** Over the observed window the packing behaves as one body and keeps turning at a roughly steady rate despite its own noise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1c, Fig. 2b; C-002
- **Would settle it:** Added noise or a kick, with the period and phase followed; a mechanical or vibrational-mode measurement.
- **Summary:** Co-rotation over the window shows effective rigidity; neither kind is tested by perturbation.

### C-10: Exact order in time only

**Claim (verbatim).** "has exact translational order only in time." (Abstract)

**Internal evidence.** The paper describes the f_s = 0.41 trajectory as periodic 'to good accuracy' with 'time defects', and P = 0.77 there, not 1. The successive zero crossings in Fig. 2b are about 1.5, 1.2 and 1.3 h apart.

**Alternatives.** 'Exact' may mean that a single period exists on average; no long-time average is shown to establish it.

**Strongest reading.** Approximately periodic in time, disordered in space.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 2b, p. 3
- **Would settle it:** The wording 'approximate', or a long-record measurement of phase coherence.
- **Summary:** Temporal order is approximate by the paper's own account.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-07, C-09
- Registry changes made in this phase: none
