# Phase 3: Group A, Data preparation

### A-01: Transients after AFM returns

**Check.** Fig. 4a shows the dip in summed matrix ions and the K+ spike for the eight returns, with individual and mean traces; magnitudes agree with the panel.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Fig. 4a shows the stated dips and spikes.

### A-02: Registration residuals

**Check.** Fig. 4 shows aligned edge traces after registration; the larger y residuals in the first two segments are stated. The numbers are residuals of the fit and cannot be recomputed without the data; nothing shown conflicts with them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Aligned traces are consistent with sub-pixel residuals.

### A-03: Unmixing removes false Pt

**Claim (verbatim).** "Regions that were not used to define the patterns provide a check: after unmixing, the normalized Pt signal fraction, a signal estimate rather than a composition, is −0.4 % in the device TaOx/Ta layer, 100.5 % and 101 % in the bottom Pt and the TE line" (V-B, p.18, Table S1)

**Internal evidence.** Table S1 lists the three patterns (columns sum to 100 %) and four check regions with the quoted fractions. Recomputed Pt isotope ratio from the Pt pattern, 27.9:30.9:24.0 = 0.34:0.37:0.29, matches the text.

**Literature.** No outside source is needed.

**Alternatives.** A fixed-pattern model could absorb matrix effects if fragmentation changes with chemistry; the check regions span the materials and return fractions within 1.5 % of expectation.

**Standard practice.** Held-out regions are the right test (P-6). Uncertainties on the fractions would be optional.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** Held-out regions return the expected fractions.

### A-04: Isobaric Pt signal in the oxide

**Check.** The ratio differs strongly from natural Pt (0.36:0.37:0.27, recomputed from natural abundances), which supports a non-Pt origin; Table S1 shows Ta-oxide patterns with counts at these masses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: V-B; Table S1
- **Summary:** Isotope ratio excludes Pt as the main source.

### A-05: Trench depth next to the device

**Claim (verbatim).** "Along the profile the trench is ≈20 nm deep within 1 µm of the device edge, ≈12 nm at 1–4 µm and ≈5 nm at 4–8 µm, and vanishes beyond ≈8 µm" (V-C, p.18-19, Fig. S2)

**Internal evidence.** Fig. S2, cropped at 600 dpi, has its deepest points at about -13.7 nm (±0.3 nm). Within 1 µm (point at 0.65 µm) the late stages read -11.7 to -13.7 nm, not ≈20 nm; the 1–4 µm (≈12 nm), 4–8 µm (≈5 nm) and beyond-8 µm values agree within reading. The first plotted point is at 0.65 µm, so a deeper value closer to the edge is not shown. The Fig. S7d cut shows about 15 nm on one side. The Fig. S2 caption repeats "up to ≈20 nm". The text's separate statement that the profile and image readings differ by up to 20 nm is a different comparison and may be where the number comes from.

**Literature.** None needed.

**Alternatives.** The pooled curve could average a deeper trench on one side; the text does not say so, and the figure is offered as the trench measurement.

**Standard practice.** P-11: text and figure should give the same value.

**Strongest reading.** A trench forms from cycle 135 onward, about 12–14 nm deep within 3 µm and gone beyond about 8 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2; V-C
- **Would settle it:** A table of the trench depths actually subtracted in the code, by stage and distance.
- **Summary:** Fig. S2 shows at most about 14 nm where the text says 20 nm.

### A-06: Device survived imaging

**Check.** Fig. 6a-c and S7 show the device top intact before, midway and after; the roughness number is asserted but the images show no scratch pattern. Small bright particles appear after sputtering, which the text does not attribute to the tip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a-c, S7
- **Summary:** Images show an intact device top.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
