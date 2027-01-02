# Scrutiny: group D

### D-01: Detection at zeptomolar incubation

**Claim (verbatim).** "we demonstrate SERS detection of substrates incubated with zeptomolar concentrations of the analyte" (Abstract)

**Internal evidence.** Each chip is immersed in 2 mL (Methods). 1e-21 mol/L x 2e-3 L x 6.02e23 /mol = 1.2 molecules in the whole beaker. Even if every one landed on the 64 mm^2 chip, a 20 µm^2 spot (2e-5 mm^2) holds on average 1.2 x 2e-5/64 = 4e-7 molecules; for a 5.5 µm radius (95 µm^2), 2e-6. The stated '1 mL into 10 mL' steps dilute 1:11 and would lower this further. Yet R6G lines appear at two of the six spots shown (Fig. 4b), and p-ATP/DMAB-region bands at all six spots shown for each cavity (Fig. 5c, d), reproducibly on Cavity 2. The paper says only a few regions gave signal at zM (p. 10), so these spots are presumably selected; one molecule in the beaker cannot supply several signal-giving regions, however they were chosen. These spectra therefore cannot arise from analyte delivered at the stated dose.

**Literature.** Zeptomolar limits are reported elsewhere [C-005, C-009]; a report of the label does not change the molecule budget of this experiment.

**Alternatives.** Carry-over or contamination in the dilution series or glassware, adsorbates or carbonaceous residue (the PMMA layer), photoproducts, or mislabelled or inaccurate concentrations. The paper shows no blank, solvent-only or bare-substrate spectrum, so none is excluded. The broad bands near 1390 and 1600 cm^-1 in several Fig. 4b spots resemble carbonaceous signal (a hypothesis, not tested). Such signals also fluctuate [C-001].

**Standard practice.** A claim of this size needs blanks (P-3), a measured or bounded surface loading, and replication (P-6, P-7, P-9). None is given.

**Strongest reading.** Some spectra from samples nominally incubated at zM show analyte-like bands. That does not establish detection of analyte at that concentration.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Methods p. 16-17, Fig. 4b, 5c-d; C-001
- **Would settle it:** Blank and solvent-only chips run alongside, plus an isotopologue or two-analyte test at each dilution.
- **Summary:** At 1 zM a spot holds about a millionth of a molecule, so the bands seen cannot come from the stated dose.

### D-02: A few molecules per mm^2 at zM

**Claim (verbatim).** "which corresponds to only few molecules present on a mm2 surface area." (Abstract)

**Internal evidence.** By the SI's own volume (300 mm^3) and area (10 mm x 10 mm): 1e-21 x 3e-4 L x 6.02e23 = 0.18 molecules in the volume, 0.002 per mm^2. p-ATP (432 mm^3, 144 mm^2) gives the same. Table 1 lists 10 and 15 per mm^2, about 6,000 and 8,000 times more. The table has no pM row: its fM entry (1e6) is the pM value.

**Literature.** Avogadro arithmetic; no source needed.

**Alternatives.** No reading of the stated volumes and concentrations gives a few molecules per mm^2.

**Standard practice.** Recomputable numbers must follow from their inputs (P-7, P-8).

**Strongest reading.** On average far fewer than one molecule per mm^2: order 0.001-0.02.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract, SI Table 1, Methods
- **Would settle it:** Corrected Table 1.
- **Summary:** The abstract's molecule density is wrong by more than a thousandfold.

### D-03: Molecule counts in SI Table 1

**Claim (verbatim).** "We find that for aM and zM concentrations the average number of molecules in the probe spot is much less than unity, therefore these dilutions should fall into the single molecule detection range." (SI p. 24, Table 1)

**Internal evidence.** Rows step by 1000 from µM to nM, then the next row is labelled fM with the pM number (1e6 per mm^2; 20 per spot). Recomputed for R6G: fM 1.8e3 per mm^2 and 0.036 per 20 µm^2 spot; aM 1.8 and 3.6e-5; zM 1.8e-3 and 3.6e-8. The table overstates fM-zM by about 550 times or more. Its zM entries per mm^2 (10, 15) are also ten times above its own per-spot values. The text also gives a '5-6 µm radius (20-30 µm2)', but that radius is 79-113 µm^2.

**Literature.** Arithmetic only.

**Alternatives.** None for the numbers: the dilution names fix the concentrations. The sentence's first clause, that average occupancy is much less than unity, is correct on the recomputed values too (SI p. 24; Methods volumes).

**Standard practice.** P-7, P-8.

**Strongest reading.** Spot occupancy is below unity from fM downward, by orders of magnitude more than stated. The inference that this is a single-molecule detection range does not follow at zM, where there is essentially nothing to detect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Table 1, p. 24
- **Would settle it:** Recomputed table with a pM row.
- **Summary:** Occupancy is below unity as stated, but Table 1 overstates fM-zM counts hundreds to thousands of times.

### D-04: Hit rates at aM and zM

**Check.** No number of positions tried, or of hits, is reported for any condition. Fig. S3a, c, d shows bands at all or nearly all of six aM spots, with no statement of how they were chosen. Even one in ten is far above the expected occupancy of about 4e-4 or less.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. S3
- **Would settle it:** Full spot maps with counts per concentration.
- **Summary:** The rates are stated without counts or a selection rule.

### D-05: R6G resolved down to aM and zM

**Claim (verbatim).** "we can resolve the Raman signal of R6G under resonant conditions down to the above specified single molecule range (aM and zM concentrations) of the analyte." (p. 10, Fig. 4)

**Internal evidence.** Fig. 4a: aM shows the R6G lines; the zM trace (shown 2x) has no resolved 611, 772 or 1650 cm^-1 peak, only broad bumps near 930, 1390 and 1600 cm^-1. Fig. 4b: spots 4 and 5 show R6G lines; spots 1-3 and 6 do not show that pattern. Fig. S3a shows R6G lines at all six aM spots, although a spot holds on average at most 4e-4 molecules at aM.

**Literature.** Line positions agree with the paper's assignments; no outside source is needed.

**Alternatives.** For the R6G-like zM spots, contamination or carry-over (see D-01).

**Standard practice.** Blanks and a matching rule for calling a spectrum R6G (P-3, P-9).

**Strongest reading.** R6G lines are resolved in a spectrum from a nominal aM sample and at two of six spots on a nominal zM sample; whether they report that concentration is not shown (D-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** Same as D-01.
- **Summary:** The representative zM trace lacks R6G lines, and no low-dose spectrum is tied to its dose.

### D-06: p-ATP signatures down to aM and zM

**Claim (verbatim).** "We are able to discern the Raman signatures of p-ATP down to aM and zM analyte concentration for both cavities" (p. 12, Fig. 5)

**Internal evidence.** Fig. 5a-d and S3c-d show bands near 1075, 1143, 1390, 1436 and 1575 cm^-1 at aM and zM. Peak area falls only 17-25 times while concentration falls 1e9 times (Fig. 6c, d).

**Literature.** Bands at 1143, 1390 and 1436 cm^-1 are the DMAB set [C-002].

**Alternatives.** A background population of adsorbed thiol, or of another adsorbate, independent of the dose.

**Standard practice.** Blank chips and a dose response consistent with loading (P-3).

**Strongest reading.** The bands are present in spectra from nominal aM and zM samples; they are not shown to come from that concentration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 5, 6c-d; C-002
- **Would settle it:** Blank chips processed identically.
- **Summary:** Signatures are visible but cannot come from the stated dose.

### D-07: Spot differences due to molecular orientation

**Claim (verbatim).** "Such spectral differences arise from the different orientations of the R6G molecules on the Ag nanostructures31 in the diverse probing spots." (p. 10)

**Internal evidence.** Fig. 4b spectra differ by spot. No measurement separates orientation from other causes.

**Literature.** Le Ru et al. note that spectral fluctuations are also seen at high dye concentration and from residual amorphous carbon [C-001]. The cited [31]-[33] were not opened.

**Alternatives.** Carbonaceous residue, photochemistry, different contaminants, noise.

**Standard practice.** Polarisation or time-series data, or a two-analyte test (P-4, P-10).

**Strongest reading.** Orientation is one possible source of variation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-001
- **Would settle it:** Time series with blank controls.
- **Summary:** Orientation is asserted, with other causes of variation untested.

### D-08: Single-molecule detection capability

**Claim (verbatim).** "Single molecule detection capability of the substrates was demonstrated by detecting fluctuations in peak width and intensity that originate from different binding geometries of the molecule to the Ag nanostructures." (Conclusion, p. 15)

**Internal evidence.** The argument is that peak widths and intensities fluctuate between spots. The molecule budget used to place the experiment in the single-molecule regime is wrong (D-03), and the true occupancy (about 1e-7 per spot at zM) would give essentially no hits, not the several shown.

**Literature.** Le Ru et al. show that blinking and fluctuations are not proof of single-molecule emission, and propose two analytes [C-001]; the paper cites this method [11] but does not apply it.

**Alternatives.** Fluctuating carbonaceous or contaminant signals, photochemistry, and ordinary hot-spot heterogeneity with many molecules.

**Standard practice.** Two-analyte or isotopologue statistics with blanks (P-10, P-3). Neither was done.

**Strongest reading.** The substrates give spectra that vary between spots.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Table 1; C-001
- **Would settle it:** Bi-analyte or isotopologue experiment with many spectra.
- **Summary:** Fluctuations are not diagnostic, and no single-molecule test or control was done.

### D-09: DMAB assignment

**Check.** Huang et al. report laser-driven oxidation of p-ATP to DMAB on roughened silver [C-002] (abstract read); Fig. 3 and 5 show the bands the paper lists. The claim is worded as 'possible'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; paper: Fig. 5
- **Summary:** The hedged assignment agrees with the cited work.

### D-10: DMAB does not affect the sensitivity evidence

**Claim (verbatim).** "this is not the subject of our investigation and it does not affect the evidence on the ultrahigh sensitivity of our SERS substrates." (p. 12)

**Internal evidence.** No argument is given. DMAB is formed from two p-ATP molecules, so its bands require pairs of adjacent thiols. The DMAB-set bands are strong at aM and zM, and three of the four peaks averaged for Fig. 6 p-ATP (1143, 1390, 1436) are in that set.

**Literature.** The coupling product is 4,4'-dimercaptoazobenzene, a dimer [C-002].

**Authors' reply considered.** DMAB is made from p-ATP, so its bands could still signal p-ATP. That would show the parent molecule is present, not that it came from the stated dose: two neighbouring molecules are needed where a spot holds at most about 4e-4 on average at aM.

**Alternatives.** A surface with many molecules near the hot spot, contrary to the stated dose; or another species at these positions.

**Standard practice.** Low-power or defocused measurements and quantification on unreacted modes [C-002] (P-12).

**Strongest reading.** DMAB formation is a known side reaction of p-ATP.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 12, Fig. 6 caption; C-002
- **Would settle it:** Power series and defocused spectra; isolated-molecule loading estimate.
- **Summary:** DMAB at aM-zM implies neighbouring molecules, which bears directly on the few-molecule claim.

### D-11: Reproducibility differs between cavities at zM

**Check.** Fig. 5d spectra are closely alike; Fig. 5c vary in which bands appear. The observation is as stated. Uniform signal at all six shown spots at zM is itself unlike sparse single molecules (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c, d
- **Summary:** Visible directly in the plotted spectra.

### D-12: Cavity 2 not reliable for single molecules with R6G

**Check.** Fig. S2b and S3b show low-dose spectra that do not follow the R6G pattern, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2, S3b
- **Summary:** The plotted spectra bear out this negative statement.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
