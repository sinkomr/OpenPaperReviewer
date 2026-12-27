# Phase 3: Group E, Experiment

### E-01: Bar widths equalize stiffness

**Check.** Width/length = 0.257, 0.261, 0.257, 0.267 cm/cm. This equalizes nominal EA/L only; joint compliance is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1
- **Summary:** Width over length agrees within 4 % across the four bar types.

### E-02: Measured spectrum follows predicted branches

**Claim (verbatim).** "The measured spectrum closely follows the analytically predicted acoustic and optical branches" (§2.6, p. 15)

**Internal evidence.** Fig. 6E shows intensity in about 90-130 and 160-180 rad/s, mostly as horizontal streaks that do not follow the curves in q. The quoted RMSE values are 21 % and 40 % of the two branch widths (about 39 and 23 rad/s), and no extraction procedure is given (8.0/0.047 ≈ 170 and 9.3/0.055 ≈ 169 rad/s are consistent with each other). The stiffness behind the curves is not stated. Reproducing Fig. 2G needs k/m ≈ (140 s⁻¹)², k ≈ 8×10² N/m for m = 40 g, while E·w·t/L for Table S1 gives about 6×10⁵ N/m, some 800 times larger (Topic 2). The curves are therefore not an a priori prediction from the stated material.

**Literature.** Lifting and shifting of modes by joint compliance is documented [C-004], so effective stiffness can differ strongly from the bar value.

**Alternatives.** Curves scaled to the data through one fitted frequency; resonances of the frame or support; broad lines from friction. Nothing in the paper excludes these.

**Standard practice.** State the parameter values and how they were obtained; extract ridge frequencies with uncertainties; show the raw field (P-4, P-7, P-8).

**Strongest reading.** The response is concentrated in two frequency windows separated by a weaker region, at positions compatible with the computed bands once the frequency scale is set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6D,E; Materials and Methods
- **Would settle it:** Publish an independent measurement of the joint-plus-bar stiffness (static or single-cell resonance) and overlay ridge-picked (q, ω) points with uncertainties.
- **Summary:** Spectral weight lies in two windows near the bands, but no dispersion is resolved and the model stiffness is not reported.

### E-03: Gap opening captured

**Claim (verbatim).** "clearly captures the opening of the finite-frequency bandgap induced by the angular asymmetry" (§2.6, p. 15)

**Internal evidence.** Fig. 6E has a weak region at about 135-155 rad/s. Fig. 6D node 21 shows response rising from about 140 rad/s, inside the computed gap (127-161).

**Literature.** Not a literature question.

**Alternatives.** A dip between resonances of a damped finite chain with a wall, or the response of the drive and support, would look similar. No δθ = 0 chain was measured.

**Severity.** Minor: Fig. 6E shows the weak window where the model places the gap, and §2.6 (p. 15) does not take the gap alone as evidence of topology. The missing δθ = 0 chain is a note; the sentence needs 'is compatible with' in place of 'clearly captures'.

**Standard practice.** A control specimen or a transmission measurement across the chain (P-5).

**Strongest reading.** A region of reduced bulk response lies where the model places the gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6D,E
- **Would settle it:** Measure the δθ = 0 chain with the same drive, or show transmission end to end.
- **Summary:** A low-intensity window is visible where the model puts the gap; its edges are not quantified and no δθ = 0 chain was measured.

### E-04: Localization at the wall in the gap

**Claim (verbatim).** "excitation within the bandgap yields a sharply localized response centered at the domain boundary" (§2.6, p. 15)

**Internal evidence.** Fig. 6F (one frequency, 160.1 rad/s) shows maxima of similar brightness at node 21 and at node 1, decaying over a few nodes. A second maximum at the driven node is expected for an in-gap frequency and does not count against a wall state. The computed optical band begins at 161-162 rad/s and Fig. 6D's theory curve near 163, so 160.1 is just inside the gap.

**Literature.** Not a literature question.

**Alternatives.** Local resonance of the mismatched joint or bars at the wall; added mass or friction at the wall. The paper shows no wall-free control.

**Severity.** Minor: Fig. 6F (p. 24) and Materials and Methods (p. 18) show the localized profile the sentence reports; it needs the frequency and numeric amplitudes stated. What the maximum is, and the missing contrast, are judged in E-06 and E-05.

**Standard practice.** Profiles at several frequencies across bands and gap, with linear-scale values and repeats (P-6, P-14).

**Strongest reading.** At 160.1 rad/s, one frequency near the gap edge, the response has a local maximum at node 21 and at the driven end.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6D,F
- **Would settle it:** Plot amplitude per node at several frequencies, including inside the gap near 139 rad/s, on a numeric axis.
- **Summary:** A maximum at node 21 is shown at one frequency, 160.1 rad/s, just below the computed optical edge, without per-node values.

### E-05: Extended response in the bands

**Claim (verbatim).** "Excitation within the propagating bands produces an extended response spanning the entire lattice" (§2.6, p. 15)

**Internal evidence.** Methods refer to Fig. 6f for a 'localization comparison' and say no further metric was needed, but panel F contains a single row at 160.1 rad/s.

Fig. 6D also shows node 21 nearly silent across the computed acoustic band (88-127 rad/s), where node 1 has its largest response; each trace appears normalized to its own maximum, so this is a relative statement only.

**Literature.** Not a literature question.

**Alternatives.** A damped chain driven at one end often shows decaying, not extended, response in band.

**Standard practice.** Show the in-band profile next to the gap profile (P-16).

**Strongest reading.** Nothing about in-band spatial extent is established by the figures; Fig. 6D gives two nodes only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6F
- **Would settle it:** Add in-band rows to Fig. 6F.
- **Summary:** No in-band spatial profile is shown anywhere.

### E-06: Evidence of the topological wall state

**Claim (verbatim).** "This localization provides direct experimental evidence of the predicted finite-frequency topological domain-boundary state" (§2.6, p. 15)

**Internal evidence.** Fig. 2H places the θ = π/3 wall state near 140 rad/s; a 39-node recomputation gives 138.6-138.9. The measurement reports 160.1, at the optical band edge, and Fig. 6D node 21 has no distinct peak near 139. For a wall built on the short bar, which Fig. 2A and the inset of Fig. 6C appear to draw, the reconstructed model has a second interface state at 158 rad/s, 2 rad/s below the measurement. It could be what was seen. Fig. 2H shows only the state near 140, the paper does not mention a second one, and Table S1 lists both a short and a long wall bar without saying where each sits.

**Literature.** Not a literature question.

**Alternatives.** The second, termination-dependent interface state; a band-edge mode pulled toward the wall; a local joint resonance.

**Standard practice.** Frequency match to the finite-chain prediction and a control (P-16).

**Strongest reading.** There is an enhanced response at the domain wall near 160 rad/s, compatible with a wall mode of the linear model. That it is the predicted state of Fig. 2H, or topological, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2H; Fig. 6D,F
- **Would settle it:** State the finite-chain mode frequencies for the specimen as built and show the measured mode shape against them, including the sublattice pattern.
- **Summary:** The measured peak is 20 rad/s above the state plotted in Fig. 2H; it lies near a second, unreported wall state of the reconstructed model, so it is not identified.

### E-07: Drive band

**Claim (verbatim).** "the chain was excited using a 20–50 Hz burst-chirp signal from an electrodynamic shaker" (§2.6, p. 15; Materials and Methods)

**Internal evidence.** 20-50 Hz is 126-314 rad/s. The acoustic branch compared with data spans 88-127 rad/s (14-20 Hz) and the node-1 spectrum peaks near 99 rad/s (15.8 Hz), its largest normalized value; node 1 is also strong near 200 rad/s. A linear structure driven by a 2.8 s burst is expected to respond weakly 4 Hz below the sweep, unless a sharp resonance picks up spectral leakage.

**Literature.** Not a literature question.

**Alternatives.** A misprinted band; a frequency-axis scaling error; strong nonlinearity or rattling in the joints; transients. The first two would be harmless or would change the comparison respectively; the paper does not allow choosing.

**Standard practice.** Show the drive spectrum or the measured input (P-15).

**Strongest reading.** The chain responded over roughly 15-32 Hz; whether the drive was as printed cannot be judged without the input spectrum.

**Severity.** Minor: Materials and Methods (p. 18) describe a burst followed by free decay, in which resonances below the nominal band can ring, and the bulk comparison rests on the response frequencies, not the drive level. It calls for the input spectrum or a correction.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6D,E; Materials and Methods
- **Would settle it:** Plot the measured shaker input spectrum on the same axis as Fig. 6D.
- **Summary:** The whole acoustic branch and the strongest input-node response lie below 20 Hz, and no drive spectrum is shown.

### E-08: Boundary floppy mode by hand

**Claim (verbatim).** "Manual actuation of the boundary predicted by the polarization invariant (𝑛 = 1) produced large-amplitude motion with negligible resistance" (§2.6, p. 15)

**Internal evidence.** Methods describe a handheld-camera, qualitative test. No image, number or end label appears in the paper. Video S1 is not in the arXiv files.

**Literature.** A soft end is expected for a gapped rotor chain [C-003]; a free chain of N rotors and N−1 bars has at least one zero mode by constraint counting, and the topological content is which end holds it.

**Alternatives.** Joint play could make any free end soft; the text says both ends were tried and only one was soft.

**Standard practice.** A force-displacement measurement per site, or at least images (P-18).

**Strongest reading.** The authors report one soft end; it cannot be checked.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.6; Materials and Methods (Video S1 not available); C-003
- **Would settle it:** Supply Video S1 and a force-versus-displacement curve at each site.
- **Summary:** The only evidence is a video that was not supplied; no force or displacement is reported.

### E-09: Both localizations on one specimen

**Claim (verbatim).** "confirm simultaneous localization of a boundary floppy mode and a finite-frequency domain-wall state in the same structure" (Abstract)

**Internal evidence.** Fig. 6F shows a wall maximum (E-04, E-06). Fig. 6 has no floppy-mode data; the soft end rests on an unsupplied video (E-08).

**Literature.** Not a literature question.

**Alternatives.** As in E-06 and E-08.

**Standard practice.** Abstract matched to the results (P-10).

**Strongest reading.** On one specimen there is a localized response at the wall near 160 rad/s, and the authors report a soft end by hand.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.6; Fig. 6; Materials and Methods
- **Would settle it:** Show both states quantitatively on the same specimen.
- **Summary:** A wall response was measured; the soft end is a hand test that cannot be checked, and topology is not shown.

### E-10: Vibrometry credited with the floppy mode

**Claim (verbatim).** "Experimental measurements using scanning laser Doppler vibrometry confirm simultaneous localization of a boundary floppy mode" (Abstract)

**Internal evidence.** Methods: the zero-frequency channel 'was probed on the same specimen by manually displacing the pendulums' and recorded with a handheld camera.

**Literature.** Not a literature question.

**Alternatives.** Loose wording in the abstract; the two sections are explicit about what was done.

**Standard practice.** Abstract matched to methods (P-10).

**Strongest reading.** Vibrometry measured the finite-frequency response; the soft end was noted by hand. The substance is judged in E-08 and E-09.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Materials and Methods, Quasi-static floppy-mode test; §2.6
- **Would settle it:** Reword the abstract.
- **Summary:** The floppy mode was probed by hand and camera, not by vibrometry.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
