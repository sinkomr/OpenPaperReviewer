# Scrutiny, group C: Structure and ellipsometry

### C-01: Model outputs with no electrical check

**Claim (verbatim).** "The optically extracted MXene conductivity was approximately 9200 S cm-1 at the non-intercalated pads and 7200 S cm-1 at the intercalated electrodes" (p.5; Fig. 2h)

**Internal evidence.** Maps show these values; no uncertainty, fit quality or optical model is given here. 'Intercalated' is not defined or shown by another method.

**Literature.** Four-probe measurements in ref. 32 give about 1350 and 2200 S/cm on patterned electrodes and 2164 S/cm on a ~6 nm film [C-001]; ref. 11 reports about 1100-1700 S/cm [C-002]. Ref. 38's abstract describes ellipsometry of MXene comb electrodes, with no mention of a clay overlayer [C-007].

**Alternatives.** Batch-to-batch improvement could explain part of the gap; so could the optical (intra-flake) Drude conductivity exceeding the DC film value, which includes flake junctions.

**Standard practice.** An optically derived conductivity should be checked electrically on the same film (P-15).

**Strongest reading.** The optical model returns 7200-9200 S/cm; this is not shown to be the electrical conductivity of these electrodes. The paper calls it model-extracted (p.5, Conclusions) and draws no conclusion from the absolute value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h; C-001; C-002
- **Would settle it:** Four-probe measurement on test structures of the same wafer.
- **Summary:** Model outputs with no electrical check; four-probe values from the cited process papers are about 3-8 times lower.

### C-02: The maps show continuous layers but also visible gradients and streaks

**Check.** S14 shows VMT thickness bands and MXene streaks, S10c a thickness gradient, S13a a conductivity spot. 'Uniform' is supportable only qualitatively; give mean and standard deviation per layer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10c, S13a, S14
- **Would settle it:** Statistics of thickness and conductivity per die.
- **Summary:** The maps show continuous layers but also visible gradients and streaks, with no quantified variation.

### C-03: Profiles of one electrode before and after CV look alike within their scatter

**Check.** S15 profiles of e2 at the 0, 0.75 and 1.25 V stops and when new differ by up to about 10 nm locally, with no trend with stop voltage. The number of cycles is not given, so this says nothing about long cycling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S15
- **Summary:** Profiles of one electrode before and after CV look alike within their scatter; the number of cycles is not stated.

### C-04: One STEM section shows intact layering

**Check.** The wording is limited to the examined region. One lamella, cycling history not stated, no pristine comparison, and beam damage noted in the caption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** One STEM section shows intact layering, as worded.

### C-05: Thickness mapping is shown and roughly agrees with AFM

**Claim (verbatim).** "we employ non-destructive imaging ellipsometry to map individual layer thicknesses and extract the spatial distribution of MXene conductivity across the chip" (Abstract; Figs. 2h, 4a)

**Internal evidence.** Layer maps are shown; thicknesses agree roughly with AFM. As a control, S11c-S13c show near-zero apparent VMT inside bare MXene areas, which supports the layer separation there; their edges still show a few to ~10 nm, an artefact. No optical model, fit error or electrical check appears in this paper.

**Literature.** The method paper's abstract covers bare MXene electrodes [C-007]; four-probe values in the process papers are far lower [C-001], [C-002].

**Alternatives.** Parameter correlation between the two thicknesses and the Drude term could move signal between layers, which the paper itself invokes for degraded regions.

**Standard practice.** P-5, P-15: model description, fit quality and an electrical cross-check are needed for the conductivity maps.

**Strongest reading.** Imaging ellipsometry maps the layers and yields a model conductivity whose absolute value and spatial contrast are unvalidated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h, S11-S13; C-001; C-007
- **Would settle it:** Electrical measurement and fit residuals/uncertainty maps on the same chip.
- **Summary:** Thickness mapping is shown and roughly agrees with AFM; the conductivity channel is not validated.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
