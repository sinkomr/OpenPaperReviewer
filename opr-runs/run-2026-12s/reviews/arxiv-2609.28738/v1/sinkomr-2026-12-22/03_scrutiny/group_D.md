# Group D: Flat-band imaging

### D-01: Measured flat band and 83 Hz gap

**Claim (verbatim).** "Fourier transforming these data yields a band structure with an isolated flat band at fmeas = 5.782 kHz and a spectral gap ∆meas = 83 Hz" (p. 3)

**Internal evidence.** Fig. 4d shows a narrow ridge at about 5.785 kHz with an intensity minimum near 5.76 kHz. The dispersive maxima next to it are near 5.706 (K) and 5.718 kHz (M), about 65-80 Hz below, and the white curves put the band top 68 Hz below. No procedure or uncertainty is given for 83 Hz (P-3, P-9).

**Literature.** No outside source needed.

**Alternatives.** The ridge could be weighted by the source position, but it sits at the simulated frequency.

**Standard practice.** A resonance width is normally quoted next to a gap (P-24). None is stated. Read from the colour scale above the flat band, where no other band lies, the ridge in Fig. 4d is about 60 Hz wide at half amplitude (processing unknown), below the gap; the 0.12 kHz corner peak of Fig. 5e is probably a blend of several modes and is not the flat-band width.

**Strongest reading.** A flat ridge at 5.78 kHz, resolved from the bulk maxima by a gap of roughly 65-85 Hz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Fig. 5e
- **Would settle it:** The fitted peak positions and widths behind 83 Hz.
- **Summary:** The flat ridge is seen; the 83 Hz value has no stated derivation and no uncertainty.

### D-02: Agreement with finite-element simulation

**Claim (verbatim).** "…in agreement with our finite-element simulations." (p. 3); Fig. 4d: "agrees with our COMSOL simulation (white)".

**Internal evidence.** The white curves of Fig. 4d are not at the frequencies of the simulation in Fig. 3e. Matching point by point on the labelled axes (3e to 4d, kHz): 3.736→3.864, 3.902→4.020, 4.009→4.121, 4.213→4.310, 4.447→4.531, 4.684→4.759, 5.055→5.100, 5.402→5.426, 5.612→5.622, 5.705→5.709. The offsets fit f(4d) = 5.782 - 0.937 (5.780 - f(3e)) to within about 10 Hz: a 6 % compression towards the flat band, shifting the lowest bands by up to 130 Hz (about 3.5 %). No rescaling or fit is mentioned. The lowest tick, labelled 3.9, also sits at 3.97 kHz on the scale of the other ticks.

**Literature.** No outside source needed.

**Alternatives.** A change of sound speed scales all frequencies from zero and leaves 3.736/5.780 unchanged, so it does not explain the offset. An unstated second simulation or a mis-set axis in one panel would.

**Standard practice.** An overlay is normally plotted as computed, or the scaling is stated (P-16, P-27).

**Strongest reading.** The flat-band frequency (5.782 against 5.780 kHz) and the gap (83 against 72 Hz) agree without scaling, and these are what the later conclusions use; lower bands agree to a few percent with Fig. 3e, less closely than the overlay suggests.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, Fig. 4d
- **Would settle it:** The simulation eigenfrequencies and the measured peak positions as numbers, with any scaling applied.
- **Summary:** The overlay is compressed about 6 % relative to Fig. 3e; flat band and gap are unaffected.

### D-03: Direct image of the Wannier orbital

**Claim (verbatim).** "At the flat-band frequency, the real-space pressure map directly images a Wannier orbital centered in a void between lattice sites" (p. 3)

**Internal evidence.** Fig. 4c shows alternating-phase, large-amplitude response on the inner hexagon. The sixth inner site is the driven cavity and is drawn as a star without a value, so five of six lobes are shown. Sites outside the hexagon next to the source reach about 0.6-0.7 of the largest inner value if marker diameter encodes |p| (0.35-0.5 if area does), whereas the eigenstate has none.

**Literature.** Ref. 24 already images a compact localized state of the plain kagome lattice by the same technique [C-005].

**Alternatives.** The map is a driven steady state, not an eigenstate, so other states and direct coupling from the driven cavity contribute. A check with Eq. 2 and a point drive: at 5 Hz half-width the five undriven hexagon sites equal the driven one and outer sites are near 0.03; at 30 Hz they are 0.82-0.87 and near-source outer sites about 0.16; at 60 Hz, 0.6-0.7 and about 0.2. The flat-band ridge of Fig. 4d suggests a half-width of about 30 Hz or less, so linewidth alone, in this simple model, gives less leakage than is measured; the cause is not identified.

**Standard practice.** A measurement at the source cavity, the resonance width, and a driven simulation compared with the map would be expected (P-24, P-25, P-26). The paper has none of the three.

**Strongest reading.** The driven response at 5.782 kHz has the sign pattern and hexagonal support of the designed f-like orbital on five measured sites, plus a background from other states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Amplitude and phase in the driven cavity, measured Q, and a driven COMSOL simulation or multi-source reconstruction.
- **Summary:** The map resembles the orbital but lacks one lobe and has sizeable response the eigenstate does not.

### D-04: Confined versus spreading

**Check.** Fig. 4b fills the sample; Fig. 4c is concentrated within the central cell, with only faint markers beyond it. 'Confined' is a qualitative contrast that the two maps show (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Summary:** Clear contrast between the two frequencies.

### D-05: Maximum is farthest from the source

**Check.** Five inner cavities are shown; the sixth holds the source. Marker diameters in the enlargement: about 10.0 and 11.3 pt for the two neighbours of the source, 11.9 and 12.1 pt for the two next ones, and 12.3 pt for the cavity diametrically opposite, which is the largest. The statement is correct as plotted, by a small margin, and the response does not fall with distance from the source inside the hexagon.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** The opposite cavity has the largest marker, by a few percent in diameter.

### D-06: Localization from interference

**Check.** Frequency dependence (4b against 4c) and the simulations exclude simple geometric spreading loss; ordinary damping would not produce alternating phase confined to a hexagon (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4b,c
- **Summary:** Frequency contrast and simulation support interference.

### D-07: Phase alternation

**Check.** On the five shown inner sites the colours alternate between the two ends of the -π/2 to π/2 scale. The scale ends are saturated, so values beyond ±π/2 cannot be told apart from ±π/2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Alternation is visible on the five measured sites.

### D-08: Amplitude near zero beyond the hexagon

**Claim (verbatim).** "Beyond the inner hexagon, the alternating lobes interfere destructively, reducing the measured amplitude to near zero." (p. 4)

**Internal evidence.** The enlargement in Fig. 4c contradicts this for the sites next to the source: the markers just outside the inner hexagon measure 7.0-8.3 pt against 10.0-12.3 pt inside, and some on the cell boundary are of similar size. The Fig. 4 size legend is not area-proportional; by its spacing these are about 0.45-0.65 of the inner values. Sites on the side away from the source are small (about 3 pt).

**Literature.** No outside source needed.

**Alternatives.** Admixture of other states through damping, or direct coupling from the driven cavity, could produce source-sided leakage; neither is quantified in the paper. The paper's confinement to the central cell (Fig. 4c) stands, but these sites are inside that cell and beyond the inner hexagon.

**Standard practice.** A stated contrast ratio would be expected (P-21).

**Strongest reading.** Amplitude is small on outer sites far from the source and on cells beyond the central one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** A table of |p| and phase at all sites of the central cell.
- **Summary:** Near-source sites outside the hexagon carry a large fraction of the inner amplitude.

### D-09: Translations form a complete basis

**Check.** True for the model: disjoint hexagon states, one per cell. The identification rests on the design (C-04) more than on the measured confinement, which is imperfect (D-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Holds for the designed lattice.

### D-10: C6 eigenvalue and centre from the image

**Claim (verbatim).** "The imaged phase pattern reproduces the predicted C6 eigenvalue of −1 about the 1a Wyckoff position, placing the measured Wannier center between lattice sites." (p. 4)

**Internal evidence.** Five consecutive hexagon sites alternate in sign (Fig. 4c), which fixes four successive 60° ratios at -1.

**Literature.** No outside source needed.

**Alternatives.** The drive breaks the sixfold symmetry, and the background differs between sites; neither changes the signs. An eigenvalue other than -1 would not give alternation.

**Standard practice.** The sixth value is not measured (P-25); the conclusion uses the lattice symmetry for it.

**Strongest reading.** The measured signs match eigenvalue -1 about the hexagon centre.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Alternating signs on five sites match only eigenvalue -1.

### D-11: Lattice confirmed as an OAI

**Check.** The image concerns the one isolated top band. Classifying the lattice as an obstructed atomic insulator needs the symmetry content of the occupied bands at a stated filling; with the flat band on top, neither a filling nor the invariants of the other 13 bands are given, and the supplement cited for invariants is absent (P-2). What is shown is that the flat band is an obstructed atomic band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 1, 3-4
- **Would settle it:** State the filling and give the real-space invariants.
- **Summary:** An obstructed band is shown; an OAI phase at a filling is not defined.

## Group D summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, F-01
- Registry changes made in this phase: none
