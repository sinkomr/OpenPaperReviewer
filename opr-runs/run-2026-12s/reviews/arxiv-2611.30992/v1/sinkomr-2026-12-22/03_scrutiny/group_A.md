# Group A: Sample and processing

### A-01: Both handednesses and all orientations in the pellet

**Claim (verbatim).** "A pellet pressed from crushed crystals thus contains both handednesses and all orientations of the crystal axes." (§1, p. 1; abstract; §7)

**Internal evidence.** Not measured on this batch: S6.1 says powder diffraction cannot distinguish P6122 from P6522 and infers both handednesses from growth conditions. No texture measurement on the pellet.

**Literature.** Kousaka et al. 2014 (read in full) found that all CsCuCl3 crystals grown from solution without stirring were racemic twins, with homochiral domains of tens of micrometres [C-001]. The paper's crystals were grown by slow evaporation without stated stirring and ground to 10-50 µm (p. 14), so the pellet should sample both.

**Alternatives.** An unbalanced ratio is possible but would not affect the dichroism, whose sense is set by the field. Preferred orientation of pressed needles (c tending into the pellet plane, noted in S3) changes the orientation weights, not the presence of all orientations.

**Standard practice.** A polarization-resolved resonant XRD or a pole figure would be needed to quantify either (P-10); optional here because no conclusion depends on the ratio.

**Strongest reading.** The pellet is very likely a mixture of both handednesses with a broad spread of orientations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S6.1; C-001
- **Summary:** Literature on unstirred growth supports a mixture; not measured on this batch.

### A-02: Single-phase powder

**Check.** Fig. S1 shows a Rietveld fit (Rwp 8.99%, χ² 1.73) with all visible reflections at Bragg ticks; a few intensity residuals remain in the difference curve. Weak secondary phases below XRD sensitivity would not affect the conclusions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** The XRD fit shows one phase within its sensitivity.

### A-03: Resolution and echo suppression

**Check.** Recomputed: σf = 1/(2π·10 ps) = 15.9 GHz, FWHM 37.5 GHz; exp(−21²/(2·10²)) = 0.11; echo delay 2·2.43·1.3 mm/c = 21.1 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §3; S6.1
- **Summary:** All three numbers follow from the stated window and delay.

### A-04: Both helicities from the same measurement

**Check.** Both helicities are reconstructed from the same pair of diagonal-analyzer data, but the next sentence and S6.2 state that the two analyzer settings were separate runs, each referenced to its own zero field. So run-to-run drift enters both channels and is not common-mode in the way the wording suggests; the paper's drift argument (the dichroism disperses with the mode) covers the headline.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: §3, p. 2; S6.2
- **Would settle it:** Reword as 'the same pair of runs'.
- **Summary:** Same pair of runs, not a single measurement.

### A-05: Analyzer angle bound

**Check.** For angles ±(45°+ε) the sum of the two projections falls by 2ε and Ey is scaled by 1+2ε, so the 1.5% agreement of D+A with the unanalysed x signal bounds |c−1| ≲ 0.015; grain locking needs a half-difference of 0.75, i.e. c = 1.33. An antisymmetric angle error leaks Ex into Ey at zero field too and is removed by referencing. Detector cross-polarization and analyzer extinction are not stated (P-12) [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S6.3
- **Summary:** The bound is far below what grain locking would require.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
