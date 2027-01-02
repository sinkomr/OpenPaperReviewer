# Phase 3: Group D

### D-01: Enhancement by mitigating phonon loss

**Claim (verbatim).** "We report significant enhancement of the single-photon energy resolution of tungsten (W) TESs by mitigation of athermal phonon loss during the photon-absorption energy down-conversion cascade." (Abstract; Sec. V)

**Internal evidence.** Measured ∆E at 1550 nm is 54 meV unreleased, 40 and 34 meV on membranes. The noise-based resolution also falls, 30, 28, 21 meV, so not all the gain is phonon-related (C-05).

**Literature.** Membrane phonon trapping improving resolution is demonstrated in MKIDs [C-002], which supports the mechanism as plausible.

**Alternatives.** Lower noise in the best device; device-to-device variation.

**Standard practice.** P-7 departs: one device per design; no control separating noise from phonon terms beyond Table I.

**Strongest reading.** W TESs on 75 nm membranes resolve single photons better than the unreleased device made alongside, with reduced phonon escape the likely main part of the substrate-to-membrane step.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; C-002
- **Would settle it:** Repeat devices and baseline-corrected excess widths per design.
- **Summary:** Improvement is measured; its attribution, especially for cut-outs, is only partly shown.

### D-02: Record resolution

**Claim (verbatim).** "The results presented here represent a new energy-resolution record for optical TES detectors" (Sec. IV, p. 7; p. 2; Sec. V)

**Internal evidence.** 34 meV at 0.80 eV (R = 24).

**Literature.** Hattori et al. report 67 meV at 0.8 eV [C-001]. One web search in this run for lower optical TES values found none other than this preprint.

**Alternatives.** Not applicable.

**Standard practice.** A search cannot prove that no better result exists.

**Strongest reading.** 34 meV is about half the value of the previous record the paper cites.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-001
- **Summary:** No lower optical TES value was found.

### D-03: Previous record value

**Check.** Hattori et al. report 67 meV at 0.8 eV (R = 11.9) for an 8 × 8 µm Au/Ti TES at Tc = 115 mK [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The source reports this value.

### D-04: Comparable with MKIDs

**Check.** de Visser et al. report R = 19-52 at 1545-402 nm on a membrane [C-002]; Zobrist et al. report about 20 near 814 nm without a membrane [C-003]. TES MC gives 24-43 at 1550-471 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-003
- **Summary:** Figures are in the same range.

### D-05: Closer to theory than bare-Si devices

**Claim (verbatim).** "We found that isolation of the TESs on thin membranes with micro-cutouts brings the resolution closer to theoretical predictions than prior devices fabricated on bare Si substrate" (Sec. V, p. 7)

**Internal evidence.** TES MC (34 meV; X ≈ 0.88) against earlier bare-Si devices quoted at about 200 meV at about 180 mK, reported as consistent with no trapping (earlier paper not opened).

**Literature.** The bare-Si figure is cited to Gerrits et al. [3] and the authors' paper [C-006], not opened.

**Alternatives.** Lower Tc and patterning also changed, but the comparison is relative to each device's own prediction.

**Standard practice.** P-7: single devices.

**Strongest reading.** The membrane devices come much closer to the noise-based prediction than the paper's bare-Si benchmark.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 7
- **Summary:** The large gap to the bare-Si benchmark supports the comparison.

### D-06: No area reduction

**Check.** Active area 20 × 18 µm² (360 µm²) against 8 × 8 µm² (64 µm²) in Hattori et al. [C-001]. Detection efficiency of the new devices was not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-001
- **Summary:** Areas are as stated.

### D-07: Coverage of the target band

**Claim (verbatim).** "The VIS-NIR TESs presented here have demonstrated robust energy resolution spanning nearly the entire Habitable Worlds Observatory target band." (Sec. V, p. 7)

**Internal evidence.** Measured 471-1550 nm; the paper gives the target as roughly 400-2000 nm. That is 1079 of 1600 nm.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** No measurement at 400 or 2000 nm.

**Strongest reading.** Resolution is shown over most of the visible and near-infrared part of the band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6
- **Would settle it:** Measurements near 400 and 2000 nm.
- **Summary:** About two thirds of the quoted wavelength range was measured.

### D-08: R > 100 projection

**Claim (verbatim).** "a resolving power of R > 100 at 760 nm … which we believe can be achieved with our further optimized W TESs" (Sec. V, p. 7)

**Internal evidence.** R > 100 at 760 nm (1.63 eV) needs ∆E < 16 meV. The full-trapping value for TES MC is 19 meV (R = 86), and 1.63 eV exceeds E_max ≈ 1.3 eV. With ∆E ∝ Tc^1.5, Tc ≲ 103 mK is needed even at full trapping and linear response.

**Literature.** The band requirement is cited to [13, 27, 28], not opened.

**Alternatives.** Measured zero-photon widths of 32-38 meV would also have to fall by half.

**Standard practice.** A projection, stated as a belief.

**Strongest reading.** The goal is reachable only with lower Tc, near-complete trapping, larger E_max and lower baseline noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Figs. 3, 4, 7
- **Would settle it:** A device with lower Tc measured at 760 nm.
- **Summary:** Needs several improvements beyond those demonstrated.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
