# Phase 3: Group D: Inverse design

### D-01: 6 um target threshold

**Check.** Fig. 2b bears this out. The paper also states that the low variation below 6 um is produced by the baseline correction, so the target below 6 um is largely met by processing; see B-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** The band in Fig. 2b is wide above 6.5 um and narrow below.

### D-02: larger datasets give spectra closer to target

**Claim (verbatim).** "Experimental inverse-design validation showed that larger datasets produced spectra closer to a broadband-emitter target." (Abstract)

**Internal evidence.** Fig. 5c (Inverse NN, one recipe per size; number of coatings not stated): total 0.63, 0.33, 0.37, 0.30. Fig. 5e (ten DM coatings): 0.51, 0.42, 0.28, 0.32. From 1,000 to 10,000 the DM total rises by 0.04; with SD 0.02 and 0.03 and n = 10 the standard error of the difference is about sqrt(0.02^2/10 + 0.03^2/10) = 0.011 (calculation, treating the ten as independent). The IR term falls (0.31 to 0.08); the VIS term is 0.17 to 0.22 and highest at 10,000. At D = 10,000 the DM total (0.318) exceeds IR + VIS (0.081 + 0.219 = 0.300), although means of sums must equal sums of means.

**Literature.** No outside source needed.

**Alternatives.** Fabrication variability, one training draw per size, and the Forward NN ranking step (which also changes with D) could each produce the non-monotonic points. No replicate casts are reported (P-17).

**Standard practice.** Replicates of each recipe and several training seeds would be needed to fix the trend. Sec. 2.5 says the improvement is "less smooth" than Fig. 4 because of fabrication and measurement variability and that larger datasets "generally" did better; the abstract drops that qualifier, and no replicate shows the flattening is noise.

**Strongest reading.** Models trained on 1,000 or 10,000 samples gave measured spectra closer to the target than those trained on 10, mainly in the IR.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c,e
- **Would settle it:** Replicated validation coatings over several training draws, and the corrected Fig. 5e values.
- **Summary:** Small-to-large improves, driven by the IR; beyond 1,000 the DM total is worse and VIS does not improve.

### D-03: scaling translates into design

**Claim (verbatim).** "These results demonstrate that the scaling behavior observed in Fig. 4 directly translates into improved inverse-design performance." (Sec. 2.5)

**Internal evidence.** MAE in Fig. 4 falls by about 23 to 45% per decade up to 10,000; the measured design error does not fall from 1,000 to 10,000 for the DM and is non-monotonic for the Inverse NN. No power law is fitted or possible to claim for Fig. 5.

**Literature.** None.

**Alternatives.** The VIS term, which the training data do not reduce, sets a floor.

**Standard practice.** A quantitative link would require predicted against measured design error. The preceding paragraph attributes the unevenness to variability, but that is not measured and "directly translates" keeps no such caveat.

**Strongest reading.** Poorly trained models give worse designs than well-trained ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c,e
- **Would settle it:** Replicated design tests at several sizes, compared with the Fig. 4 fits.
- **Summary:** A coarse improvement, not the scaling behavior: design error saturates or worsens above 1,000.

### D-04: high-fidelity reproduction of target

**Claim (verbatim).** "successfully identified experimental parameter sets that reproduced the target spectrum with high fidelity within the current experimental parameter space" (Sec. 2.5)

**Internal evidence.** Best designed totals are about 0.28 to 0.30; the best of the 11,520 samples is 0.15 (dotted line). That sample has VIS "absorptivity" near 0.0, while designed coatings sit near 0.2 (Fig. 5a,b,d). A recipe in the parameter space therefore matches far better than the models found. No baseline such as the nearest training spectrum or random recipes is compared (P-6).

**Literature.** None.

**Alternatives.** The best sample may be a favourable fluctuation; it was not recast to test this.

**Standard practice.** A threshold or baseline is needed to make "high fidelity" testable. The same sentence says the designs did not surpass the best sample, and the next names the VIS mismatch; the abstract and conclusion do not repeat "high fidelity", so rewording it leaves their statements as they are.

**Strongest reading.** Designed coatings reproduce the step above 6 um in the IR well.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a,c,e
- **Would settle it:** Recast the best existing sample and the designs in replicate, and compare with a nearest-neighbour baseline.
- **Summary:** "High fidelity" is not defined, and the best designs miss by twice the margin of the best existing sample.

### D-05: designs do not surpass best sample

**Check.** The dotted line at 0.15 lies below every total in Fig. 5c,e.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c,e
- **Summary:** All plotted design values lie above 0.15.

### D-06: mismatch largest in VIS

**Check.** Fig. 5c,e give VIS 0.17 to 0.22 at all sizes and IR 0.08 at 10,000.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c,e
- **Summary:** At D = 10,000 VIS is 0.22 against IR 0.08.

### D-07: thickness of designed coatings

**Claim (verbatim).** "the solid contents and dispensed volumes used in this study correspond to an estimated thickness of 8–37 µm for the inverse-designed coatings" (Sec. 2.5)

**Internal evidence.** With 31 g PVDF (1.8 g/cm3) in 400 mL DMAc (4.1 vol%), a DM recipe of about 132 uL PVDF solution and 138 uL of 1 vol% dispersions is 2.5 vol% solid; 75 uL (Fig. 6a, read as uL) on an 8.6 mm spot gives 0.0253 x 75 mm3 / 58 mm2 = 33 um. The 8 um end needs casting volumes that are not listed. The paper states that thickness was not measured.

**Literature.** None needed.

**Alternatives.** Non-uniform drying would change local thickness, as the paper says.

**Standard practice.** Profilometry would replace the estimate.

**Strongest reading.** A dense-film estimate of order 10 to 40 um.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.5; Sec. 4.2
- **Summary:** My estimate for the DM recipes falls inside the range.

### D-08: inverse design of radiative-cooling coatings

**Claim (verbatim).** "Scaling laws in machine learning on non-ideal experimental data enable inverse design of radiative-cooling coatings" (Title)

**Internal evidence.** No solar-weighted reflectance, window emissivity, cooling power or temperature is reported. The VIS window 0.5 to 0.9 um leaves out the near-IR and near-UV parts of the solar spectrum (Fig. 5a). Designed coatings have VIS "absorptivity" about 0.2 and are measured on an Al film.

**Literature.** Radiative-cooling work reports reflectance over 0.3 to 2.5 um weighted by AM1.5 [C-007].

**Alternatives.** If 0.2 applied across 1,000 W/m2 of sunlight, absorbed power would be about 200 W/m2 (order of magnitude; assumes the probe reading is a hemispherical absorptance, which it is not shown to be). That is likely too much for daytime sub-ambient cooling; night-time or above-ambient use is not addressed. "Scaling laws enable" also overstates: the designs come from trained networks, not from the fitted laws.

**Standard practice.** A performance metric for the intended use is needed (P-21).

**Strongest reading.** Networks trained on this data can propose recipes whose processed IR spectrum approximates a step at 6 um.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. 2.5; C-007
- **Would settle it:** Solar-weighted reflectance and LWIR emittance of the designed coatings on the intended substrate, or an outdoor temperature test.
- **Summary:** Spectral matching over 0.5-0.9 and 2.5-20 um is shown; radiative-cooling performance is not.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
