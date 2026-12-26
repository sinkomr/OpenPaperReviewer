# Group A: Measurement and tracking

### A-01: PL readout drives degradation

**Check.** PL needs above-gap light, and [18] reports that (PEA)2PbI4 degrades to PbI2 under resonant photoexcitation [C-002, abstract read]. How much a low-fluence PL probe would add is not quantified, and the sentence does not say.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Resonant light degrades this very compound, as the cited work reports in its abstract.

### A-02: Below-gap probe does not photoexcite

**Check.** 760 nm is 1.63 eV, well below the gap of a compound that emits near 527 nm [C-001]; linear absorption is negligible. The probe is pulsed, so two-photon absorption is possible in principle, and no probe-only recording is shown (P-11); that control is optional for a weak wide-field beam. [29] supports elastic-scattering contrast but was not found to discuss sub-gap probing [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-008
- **Summary:** A 760 nm probe lies far below the exciton gap; no probe-only run is shown.

### A-03: Superresolution tracking precision

**Claim (verbatim).** "together with simultaneous PL to track degradation fronts in (PEA)2PbI4 flakes with superresolution precision" (Abstract, p. 1)

**Internal evidence.** SI p. 21 gives an edge jitter of at most 126 nm (iSCAT) and 72 nm (PL) about a 5 s running mean. The diffraction limit at 760 nm and NA 1.45 is λ/(2NA) = 760 nm / 2.90 = 262 nm, so both are sub-diffraction. This is scatter only: Fig. 2a has excursions of more than 1 µm (iSCAT near 175 s; PL after 200 s) that are tracking errors or real retreats, neither discussed (see A-06). The SI list promises 'Details on resolution for iSCAT and PL' and gives one paragraph.

**Literature.** No outside source needed.

**Alternatives.** Smoothing along the edge and over 2.5–5 s reduces jitter without improving accuracy; no test object or synthetic-data recovery is reported in the paper, although the acknowledgments mention synthetic tests of the code.

**Standard practice.** A localization claim normally comes with recovery on a known edge (P-9). Optional for the claim as worded.

**Strongest reading.** Frame-to-frame edge precision below the optical diffraction limit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI p. 21
- **Summary:** The reported jitter is below the diffraction limit, as a precision, not an accuracy.

### A-04: iSCAT preferred for higher SNR

**Claim (verbatim).** "We therefore base the kinetic analysis on the iSCAT data, which we find more reliable thanks to its higher SNR and acquisition speed" (Results, p. 6-7)

**Internal evidence.** The only quantitative noise measure is SI p. 21: jitter ≤126 nm for iSCAT and ≤72 nm for PL per state and position. On these figures iSCAT looks the noisier edge, but both are upper bounds that include real motion, from different processing chains, and neither is a signal-to-noise ratio. PL needs a ten times longer exposure (p. 12). iSCAT is acquired faster (800 vs 80 fps), which supports the 'acquisition speed' half. Fig. 2b shows a wider error band for PL, which was not converted to a number here; the two indicators point different ways and the paper reconciles neither.

**Literature.** None.

**Alternatives.** The band in Fig. 2b and the jitter may measure different things (different processing chains, p. 20).

**Standard practice.** State SNR and how it was measured (P-9).

**Strongest reading.** iSCAT is sampled ten times faster than PL.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p. 21; paper: Fig. 2a,b
- **Would settle it:** A per-channel contrast-to-noise and localization figure measured the same way on the same frames.
- **Summary:** No edge signal-to-noise is given; the paper's jitter bounds (126 nm iSCAT, 72 nm PL) do not show the advantage.

### A-05: Degradation localized at edges

**Claim (verbatim).** "Both iSCAT and PL images confirm that perovskite degradation is localized at the edges of the material, where it is exposed to oxygen and moisture" (Results, p. 5)

**Internal evidence.** Fig. 1 shows a front moving in from one edge. The PL image at 150 s also has dark patches inside the still-emissive region, which the paper does not discuss. No interior time trace is given.

**Literature.** [34] reports that degradation 'starts at the surface and progresses into the flake', is faster laterally, and that layer-by-layer loss in the flake centre is also present [C-001]. [18] reports initiation 'at the crystal edges and from the surface' [C-002, abstract].

**Alternatives.** Interior degradation too slow or too faint to move the tracked edge.

**Standard practice.** An interior region of interest as a comparison (P-4).

**Strongest reading.** The fastest degradation in the imaged flake is a front from the edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a; C-001; C-002
- **Would settle it:** Interior PL and iSCAT contrast against time, away from any edge, under the same LED.
- **Summary:** A fast edge front is seen; the cited work also reports slower degradation from the top surface.

### A-06: PL and iSCAT fronts agree throughout

**Claim (verbatim).** "while the PL front position still agrees with iSCAT throughout the experiment" (Results, p. 6-7)

**Internal evidence.** Read from Fig. 2a (±0.2 µm): the fronts track each other within a few tenths of a micrometre up to about 150 s. At 175 s iSCAT drops to about 6.3 µm while PL is about 7.6 µm; at 220 s iSCAT is about 9.1 µm and PL about 7.1 µm. Both gaps far exceed the quoted jitter (≤0.13 µm). Fig. 2b has negative speeds (about -55 nm/s iSCAT near 167 s, -40 nm/s PL near 212 s), a front moving backwards, which the text does not mention.

**Literature.** None.

**Alternatives.** Edge-detection failure, or photobrightening and quenching in PL; neither is shown.

**Standard practice.** Report excluded intervals and failures (P-5).

**Strongest reading.** The two channels agree to within a few tenths of a micrometre for roughly the first 150 s.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** A plot of the PL minus iSCAT position against time with uncertainties.
- **Summary:** In Fig. 2a the two fronts differ by about 2 µm at the end of the record.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
