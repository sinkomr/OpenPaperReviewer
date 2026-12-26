# Scrutiny, group A: Samples and film characterization

### A-01: Only the Al deposition differs

**Claim (verbatim).** "all other fabrication parameters were kept identical except for the aluminum film deposition." (Abstract; Sec. 2; Table 2)

**Internal evidence.** Tables 2 and 3 show a common substrate type, W deposition system, mask design and wet processing. What differs is listed as part of the Al deposition: tool, base pressure, power, duration and substrate temperature (150 C against 21 C), with an air transfer to the AJA tool (Fig. 3).

**Literature.** Not needed; the point rests on the paper.

**Alternatives.** Identical parameters do not give identical sensors: Sec. 5.1 attributes a lower Tc to the 150 C step, and the switching currents are 16.1 and 32 uA. That bears on what the signal difference means (D-01, D-02), not on this statement about fabrication.

**Standard practice.** One device per recipe, no swapped or repeated pair (P-5, P-9).

**Strongest reading.** As written, with the Al deposition understood to include its heating step and transfer.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2; Table 3; Secs. 2.2-2.3
- **Summary:** Same masks, W system and wet processing; the listed differences belong to the Al deposition, though the finished sensors still differ.

### A-02: RRR higher than in past films

**Claim (verbatim).** "We report significantly improved aluminum films that show systematically larger ... residual-resistivity ratio (RRR) compared to detectors we have fabricated in the past." (Abstract; Sec. 3.1; Sec. 7)

**Internal evidence.** Sec. 7 gives mean RRR of about 18 (AJA) and 9 (SEGI) from three witness samples each. No individual values, spread, witness thickness or deposition-run count is given. The only past process compared is the SEGI recipe used here.

**Literature.** An RRR of this size is within published values for Al films (for example 32 +/- 19 for heated, e-beam evaporated films; not sputtered [C-004]).

**Alternatives.** Witness-to-device differences (etching, heating of the W-patterned wafer) are not tested.

**Standard practice.** Spread across samples and runs would be normal (P-1, P-3). Data for earlier detectors would be needed for the wider wording.

**Strongest reading.** AJA-recipe witness samples had about twice the RRR of SEGI-recipe witness samples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 7; Table 2
- **Would settle it:** A table of every witness RRR with thickness and run, including films from earlier detector batches.
- **Summary:** A factor of two against one baseline recipe on witness samples, without spread; 'systematically' and 'past detectors' are broader than shown.

### A-03: Grain size larger than in past films

**Claim (verbatim).** "significantly improved aluminum films that show systematically larger grain sizes ... compared to detectors we have fabricated in the past." (Abstract; Sec. 3.2; Fig. 4; Table 4)

**Internal evidence.** Table 4 lists roughness (Rq, Ra), not grain size. Fig. 4 shows micrometre-scale mounds on the AJA film and a fine texture on the SEGI film, so larger surface features are visible. One 20 x 20 um scan per film, on 300 nm films, which Sec. 3.2 says are not direct measurements of the 600 nm detector films.

**Literature.** Surface morphology need not equal grain size: in [C-004] a film about ten times rougher than another had similar grains, and grain sizes were taken from cross-sectional STEM because AFM values were inaccurate.

**Alternatives.** Mounds can be hillocks or multi-grain clusters formed during heated deposition.

**Standard practice.** Grain size needs an intercept or grain-segmentation analysis of plan-view images, XRD line width, or cross-section microscopy (P-2).

**Strongest reading.** The 300 nm AJA-recipe film has much larger surface relief and laterally larger surface features than the SEGI-recipe film; larger grains are likely but not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Table 4; Sec. 3.2; C-004
- **Would settle it:** Grain-size distributions from cross-section or plan-view microscopy, or XRD, on the 600 nm films.
- **Summary:** No grain size is measured; one 300 nm AJA film shows much larger surface features than one SEGI film.

### A-04: Correlation of RRR with grain size

**Claim (verbatim).** "We find a strong correlation between RRR and grain size in aluminum films deposited as part of a designed experimental study." (Sec. 1)

**Internal evidence.** No table, figure, number of films, grain sizes or correlation coefficient is given. Secs. 3.1-3.2 report two recipes only, and no grain size for either.

**Literature.** RRR and grain size do rise together in some Al film studies [C-004], so the statement is plausible.

**Alternatives.** Purity, oxygen incorporation and base pressure can change RRR independently of grain size.

**Standard practice.** The study's points would be plotted (P-1).

**Strongest reading.** Two recipes differ in RRR and in surface morphology.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 1; Sec. 3
- **Would settle it:** The RRR and grain size of every film in the study.
- **Summary:** No data from the designed study appear anywhere in the paper.

### A-05: Witness RRR values

**Check.** Four-wire R(300 K)/R(10 K) is a standard method and 10 K is above the Al transition, so the ratio is a fair residual-resistivity ratio. Three samples per process are stated in Sec. 7 only. Quoting the three values would be an improvement (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; Sec. 7
- **Summary:** Standard four-wire ratio to 10 K, three samples per process; no spread is given.

### A-06: AFM roughness values

**Check.** Text, Table 4 and Sec. 7 agree. These are single-scan values with no uncertainty, and the flattening applied is not stated. An Rq of 132 nm on a nominally 300 nm film is very large and is passed over without comment (P-8); it does not change the numbers but bears on film continuity and on the thickness of the collectors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 4
- **Summary:** Reported for one scan per film; text and table agree.

### A-07: Roughness as grain size

**Claim (verbatim).** "AFM measurements on separate 300 nm characterization films showed greater surface roughness for the AJA sample, which directly shows the grain size." (Sec. 9)

**Internal evidence.** Rq and Ra (Eqs. 2-3) are statistics of pixel heights and contain no lateral length.

**Literature.** [C-004] reports films whose roughness differs by about ten times with similar grain size, and found AFM grain sizes inaccurate.

**Alternatives.** Grain-boundary grooving, hillock growth and oxide can all raise roughness at fixed grain size.

**Standard practice.** A grain-size measurement is separate from a roughness measurement (P-2).

**Strongest reading.** The AJA film is rougher.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 9; Table 4; C-004
- **Would settle it:** A direct grain-size measurement.
- **Summary:** Height roughness does not measure lateral grain size.

### A-08: Detector positions in the tower

**Claim (verbatim).** "with the AJA detector below the SEGI detector." (Sec. 4.1; Fig. 5)

**Internal evidence.** In Fig. 5 the upper red box is labelled AJA and the lower box SEGI. Sec. 4.1 and the Fig. 5 caption say AJA is below SEGI.

**Literature.** Not needed.

**Alternatives.** Either the image labels or the text is swapped; the paper does not allow the reader to tell which.

**Standard practice.** Position matters for flux from the external source and for shielding (P-9).

**Strongest reading.** The two detectors were stacked with a copper plate between them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 image labels against its caption and Sec. 4.1
- **Would settle it:** A corrected figure or text, with the source position.
- **Summary:** The labels drawn on Fig. 5 put AJA above SEGI, the reverse of the text and caption.

### A-09: Which factors limit transport at 600 nm

**Claim (verbatim).** "Because our aluminum films are 600 nm thick, the primary limiting factors are bulk defect scattering, grain boundaries, and interface transparency" (Sec. 1)

**Internal evidence.** No thickness series or estimate is given.

**Literature.** The cited work [9] reports, for 0.3 um films, a characteristic diffusion length near 130 um that is thickness-limited, and plans films twice as thick [C-001].

**Alternatives.** Surface scattering or surface losses may still limit transport at 600 nm.

**Standard practice.** A thickness series or a mean-free-path estimate from the resistivity (P-7).

**Strongest reading.** Defects, grain boundaries and the Al/W interface are among the factors that limit collection.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Diffusion length against thickness for both recipes.
- **Summary:** Those factors matter, but the paper does not show that thickness and surfaces have stopped mattering at 600 nm.

### A-10: QET operating principle

**Check.** The abstract of [1] describes exactly this mechanism [C-007]; only the abstract could be read. The 'kg-scale absorbers' of the abstract describe the group's detectors in general; the two studied here are 1 mm x 76 mm silicon wafers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** This is the established QET principle.

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
