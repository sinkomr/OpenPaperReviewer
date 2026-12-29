# Phase 3: Group E, Scope and significance

### E-01: Suitability for three-terminal measurement

**Claim (verbatim).** "an instrument that combines the capabilities of scanning tunneling microscopy, tunneling spectroscopy, and capacitive positioning, and is therefore suitable for local shot-noise measurements in the spirit of the Gramespacher and Büttiker proposal" (Sec. I)

**Internal evidence.** The proposal uses a weakly coupled tip on a multi-probe conductor carrying its own current. Figs. 1(a) and 5(a) show the sample connected to the current converter only; no source-drain bias is described and no such measurement shown.

**Literature.** Gramespacher and Buttiker treat a current-carrying multi-probe conductor with a tunnel contact [C-007].

**Alternatives.** Extra wiring may exist and be undocumented.

**Standard practice.** A biased-conductor demonstration, or at least the wiring (P-7).

**Strongest reading.** The instrument measures tip-sample noise at a chosen point; three-terminal operation is a design intention.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(a), 5(a); C-007
- **Would settle it:** Noise at the tip with a current driven through a test wire.
- **Summary:** Only two-terminal noise is shown, and no second bias lead for a device is drawn or described.

### E-02: Path to local noise spectroscopy

**Claim (verbatim).** "The developed instrument paves the way for local noise spectroscopy of mesoscopic devices on partially insulating substrates at liquid 4 He temperatures." (Abstract; Sec. VIII)

**Internal evidence.** Capacitive localisation is shown on an insulating substrate with devices (Fig. 2); noise is shown on an Au film and a Bi2212 crystal (Figs. 6, 7). No noise is measured on a located device and no device bias is described (E-01). The unvalidated scale (C-05) matters less for spectroscopy, where a constant gain error cancels (D-09), but the cause of the low F, and so its stability between positions, is unknown (D-07). The same content appears in Sec. VIII: "the setup is suitable for future use in local noise spectroscopy".

**Literature.** MHz STM noise spectroscopy with F = 1 references exists [C-003, C-004].

**Alternatives.** Not applicable.

**Standard practice.** One measurement on a located device with a validated scale (P-4).

**Strongest reading.** A working instrument that records current-proportional noise at 4.2 K at a chosen tip position.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 6, 7
- **Would settle it:** Noise measured on a capacitively located device with a gain validated on a known junction.
- **Summary:** Ingredients are shown separately; noise is measured on bulk samples only, never on a located, biased device.

### E-03: Nanometer-scale noise spectroscopy

**Claim (verbatim).** "the data of Figs. 6 and 7 demonstrate the capabilities of the instrument in local transport and noise spectroscopy at the nanometer scale" (Sec. VII)

**Internal evidence.** A tunnel current is local by geometry, but Figs. 6 and 7 show a single location each; no noise or spectrum map, and no topography tied to the location.

**Literature.** Massee et al. and Bastiaans et al. show spatially resolved noise [C-003, C-004].

**Alternatives.** Not applicable.

**Standard practice.** Two locations with different spectra, registered to an image.

**Strongest reading.** Local point spectroscopy of noise; nanometer resolution of noise is inferred, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7
- **Would settle it:** A line of spectra across a feature of known position.
- **Summary:** Noise is shown at one point per sample, with no spatial variation or co-located image.

### E-04: Prior STM noise work

**Check.** Massee et al. study Bi2212 (after a Au calibration) [C-003]; Bastiaans et al. study disordered TiN [C-008]. Both are two-terminal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both cited works are two-terminal STM noise studies involving superconductors.

### E-05: Averaging and signal-to-noise

**Claim (verbatim).** "for a fixed bandwidth ∆f the signal-to-noise ratio can no longer be improved simply by increasing the averaging time" (Sec. I)

**Internal evidence.** The caption of Fig. 5 says the detector signal "requires long-term averaging to resolve the shot noise", and Figs. 6 and 7 rest on about 1000 s of averaging with a fixed 8-12 MHz filter.

**Literature.** Not needed; the basis is the paper.

**Alternatives.** The sentence may intend that bandwidth, unlike in lock-in detection, cannot be narrowed without losing signal.

**Standard practice.** Correct wording.

**Strongest reading.** Noise-power estimates still improve with averaging time, roughly as the square root of bandwidth times time.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 caption; Sec. IV; Figs. 6, 7
- **Would settle it:** Rewording the sentence.
- **Summary:** The paper itself recovers the noise signal by long averaging at fixed bandwidth.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
