# Phase 3: Group D, Sampling metric

### D-01: Current-read endurance depends on VGS

**Check.** Fig. 7b shows the 0 V separation merging with the floor at a few hundred cycles and the 1.25 V separation at about 10^4. The dependence follows from VT drift past the sampling voltage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7b
- **Summary:** Fig. 7b shows the dependence, as expected from a drifting VT.

### D-02: Fig. 7 data provenance

**Claim (verbatim).** "VT-based MW evolution using the same bulk-device measurement shown in Figure 3." (Fig. 7 caption, p.12)

**Internal evidence.** At 10^4 cycles Fig. 3a has LVT about 0.45 V and HVT about 1.7 V; Fig. 7a has 1.60 and 1.96 V. The Fig. 7a values agree point by point with the bulk trace of Fig. 10a over the range that trace covers (to about 8x10^3 cycles); Fig. 7a continues to 3x10^4. The VGS-dependence result (D-01) is unaffected.

**Alternatives.** Fig. 3 and Fig. 7 might share a device but not a run; the caption says the same measurement.

**Strongest reading.** Fig. 7 is a valid example, drawn from the Fig. 10 bulk run.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 7a, 10a
- **Would settle it:** A corrected caption.
- **Summary:** The Fig. 7a points are the bulk data of Fig. 10, not those of Fig. 3.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
