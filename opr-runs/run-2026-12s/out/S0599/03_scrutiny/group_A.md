# Phase 3: Group A, Lithography and pattern transfer (HSQ)

### A-01: 70 nm grids

**Claim (verbatim).** "Dense superconducting nanowire grids with pitches down to 70 nm were fabricated" (Abstract; Sec. III.A, Figs. 1(b), 2, 4)

**Internal evidence.** Figs. 1(b), 2(e–h) and 4(a–c) show periodic 70 nm grids after etching; the three patterned devices in Fig. 5 superconduct with TC 12.6–12.8 K.

**Literature.** No outside source is needed for the existence of the structures.

**Alternatives.** A grid resolved only in the mask would look similar in top view; the TEM recess into sapphire and the increase in normal resistance (Fig. 5a) show transfer.

**Standard practice.** SEM plus a cross-section and electrical function is good practice (P-9). Yield and device count for the grid process are not given (P-15), which the claim as worded does not need.

**Strongest reading.** 70 nm-pitch grids were made and work as superconducting devices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1(b), 2, 4, 5
- **Summary:** SEM, AFM and TEM show 70 nm grids, and transport shows they superconduct.

### A-02: Si cap and adhesion

**Claim (verbatim).** "A thin Si capping layer was found to significantly improve HSQ adhesion on epitaxial NbN." (Abstract; Sec. III.A)

**Internal evidence.** Sec. II.A describes a chip with half masked during Si deposition, patterned with 40 nm-pitch lines. Sec. III.A reports the outcome in two sentences ("delamination was frequently observed"; Si "substantially improved adhesion"). No micrograph, delamination rate, chip count or figure is given. The Introduction says the HSQ process employs Si-assisted adhesion, but no chip or device is named as capped or uncapped.

**Literature.** Radtke et al. report that a silicon interlayer improves HSQ adhesion on single-crystal diamond, with 25 nm evaporated Si (sputtered Si also worked) [C-002]. That makes the effect plausible; it is not a measurement on 2 nm Si on NbN.

**Alternatives.** A difference between the two halves could come from dose, development, age of the surface or position on the chip; with nothing shown, none can be assessed. Air oxidation of NbN versus of Si is the mechanism the paper proposes and is not tested.

**Standard practice.** A careful demonstration shows both halves under identical exposure and development, with the number of structures that survive (P-5, P-15).

**Strongest reading.** The authors report an observation consistent with literature on other substrates; the paper does not show it. Working grids made with the capped process (Figs. 2–6) do not show an improvement over uncapped NbN.

**Why headline.** The abstract states it as a finding in its own sentence, and the abstract and Sec. IV name adhesion-layer integration as part of the process. No other claim depends on it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. II.A and III.A; no adhesion figure
- **Would settle it:** SEM of the capped and uncapped halves of the comparison chip, with survival counts over several chips.
- **Summary:** No image, count or measurement of the capped versus uncapped comparison is presented.

### A-03: Salty development to 30 nm

**Claim (verbatim).** "30-nm-pitch structures were successfully resolved using 1% HSQ developed for 30 s in a 4% NaCl–1% NaOH solution" (Sec. III.A)

**Internal evidence.** No figure shows any 30 nm-pitch structure. The paper itself says the mask had distortion, local delamination and edge defects, and builds no device on it.

**Literature.** Salty development enables far finer half pitch in HSQ on Si [C-005], so the resolution is unremarkable in principle; the contrast mechanism is studied in [C-006].

**Alternatives.** Partial collapse or bridging could be read as "resolved"; no image allows a check.

**Standard practice.** An SEM image with the measured pitch and linewidth would be normal (P-9, P-13). The 50 °C development test described in Methods also has no reported result.

**Strongest reading.** Plausible, unshown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.A; no figure
- **Would settle it:** SEM of the 30 nm-pitch test structures.
- **Summary:** No micrograph of the 30 nm-pitch result is shown.

### A-04: Density limit of TMAH process

**Check.** No image, pitch value or count is given for the failed denser patterns. The statement is plausible and only needs one figure or a stated pitch.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.A
- **Would settle it:** SEM of the next denser pitch tried.
- **Summary:** No data on the denser patterns are shown.

### A-05: ODUS gives sharpest corners

**Claim (verbatim).** "The dose-based and over-dose under-size approaches both improve the corner sharpness, with the latter showing the best result." (Sec. III.A, Fig. 2)

**Internal evidence.** ROC is 10.2 (none), 8.8 (dose), 9.1 (shape), 7.7 nm (ODUS). About 100 openings were analysed per device, but no standard deviation is given. The metric is the mean of the four largest curvature maxima from a thresholded, median-filtered image of an Au-coated sample (about 2 nm grain).

**Literature.** Shape-based correction and under-sized exposure are established techniques [C-007, C-008].

**Alternatives.** Differences could come from threshold level, focus or stigmation between images, Au grain, or device-to-device dose variation.

**Standard practice.** Report the distribution over openings and the sensitivity to threshold (P-3, P-8, P-20). The same-chip, dose-series comparison is a strength.

**Strongest reading.** Both corrections gave lower ROC than no correction in the one device imaged each; ODUS lowest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Sec. III.A
- **Would settle it:** ROC histograms with standard errors for replicate devices.
- **Summary:** One device per strategy and no spread, so a ranking among values 1–2.5 nm apart is indicative only.

### A-06: Shape-PEC subwire width

**Check.** w = 16.0 nm against 18.6 nm uncorrected is one device each. A negative-tone line receiving less total dose is expected to narrow, but no dose-compensated shape-PEC exposure tests this.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A; Fig. 2
- **Would settle it:** Shape-PEC dose series compared at matched linewidth.
- **Summary:** The attribution is reasonable but no dose-matched exposure tests it.

### A-07: Transfer into NbN

**Claim (verbatim).** "The nanopatterns were successfully transferred into ∼5-nm-thick NbN films by reactive ion etching (RIE)." (Abstract; Sec. III.C–D)

**Internal evidence.** Fig. 4(a) shows recesses into sapphire between the HSQ-capped subwires; Fig. 5(a) shows 4.6–6.1 kΩ patterned versus 3.0 kΩ unpatterned; Fig. 3(d) shows the array after resist strip. The ZEP films are 6.2–6.5 nm, not ~5 nm.

**Literature.** Not needed.

**Alternatives.** Incomplete etching leaving a thin NbN floor would weaken the perforation; the substrate overetch argues against it for HSQ devices. For ZEP films no cross-section is shown.

**Standard practice.** Elemental mapping would make the TEM conclusion direct (see C-02). The claim does not require it.

**Strongest reading.** The patterns were etched into the NbN.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(d), 4(a), 5(a)
- **Summary:** Recessed substrate in TEM, post-strip SEM and higher normal resistance support transfer.

### A-08: Epitaxial film

**Check.** The preprint of [7] reports epitaxial NbN on c-cut sapphire by DC sputtering confirmed by XRD and TEM, with TC 11.8 K at 5 nm [C-003]. No structural data on the films used here are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The cited growth study reports epitaxy by XRD and TEM for this kind of film.

### A-09: Si interlayer literature

**Check.** Radtke et al. report a silicon interlayer (25 nm, evaporated; sputtered also effective) that significantly enhances HSQ adhesion on diamond [C-002]. The general statement holds; the substrate and thickness differ from this paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The cited work reports this, on diamond.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
