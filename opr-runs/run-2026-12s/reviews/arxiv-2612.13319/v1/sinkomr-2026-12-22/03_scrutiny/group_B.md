# Scrutiny: group B, STM phase identification

### B-01: Same crystal, fresh cleaves

**Claim (verbatim).** "For all presented microscopy and spectroscopy measurements the same crystal was used (from HQ Graphene)." (p. 2)

**Internal evidence.** Figs. 2h–j present data from a "bulk Fe4GeTe2 crystal", so not all presented spectroscopy is from one crystal. Its supplier, composition and history are not given.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Sample list should name the reference (P-7).

**Strongest reading.** All Fe5-x data come from one crystal; the reference is a second one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. 2h-j
- **Would settle it:** Describe the reference crystal and its characterization.
- **Summary:** The Fe4GeTe2 reference in Figs. 2h-j is a different crystal.

### B-02: Two surface appearances

**Check.** Fig. 1b (200 nm bar) and 1c (50 nm bar) show smooth and mottled areas separated by sharp boundaries.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both panels show sharply bounded smooth and mottled areas.

### B-03: Mottled = Fe5 + Fe4

**Claim (verbatim).** "the smooth region corresponds to stoichiometric Fe5 GeTe2 while the mottled regions consist of a random mixture of Fe5 GeTe2 (light) and Fe4 GeTe2 (dark)." (p. 2; Fig. 1)

**Internal evidence.** Evidence is √3 order in light areas, 1×1 in dark areas (two small insets, no regional FFT) and a ≈0.5 Å height step (histogram not shown). No composition-sensitive probe is applied to any STM area, and "stoichiometric" is not measured anywhere. The photoemission domains are ~100 µm patches from a different measurement and are not registered to these nm-scale features.

**Literature.** Luo et al. [C-003] assign their 1×1 region to Fe5GeTe2 with all Fe(1) "up" (UUU) containing Fe(1) vacancies. Sinha et al. [C-004] assign 1×1 areas to Fe(1)-deficient regions, which favours a vacancy reading but not a separate Fe4GeTe2 structure. May et al. refine an occupancy of 0.437(8) on each of the two split Fe(1) sites, about 87% of the fifth Fe, in nominal Fe5 crystals [C-001].

**Alternatives.** (1) Fe5 with uniform all-up or all-down Fe(1): 1×1 periodicity; not excluded, and the paper itself mentions an all-up configuration. (2) Fe(1)-vacancy clusters within the Fe5-x lattice: not excluded. (3) Height contrast of electronic origin (bias −40 mV only): not excluded by bias dependence.

**Standard practice.** Needs a chemical or spectroscopic discriminator on the same area (P-13, P-4).

**Strongest reading.** Two surface structures coexist, one with √3 order and one without and apparently lower; the darker one is consistent with Fe-poor material.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 1f-h; C-003; C-004
- **Would settle it:** Bias-dependent STS on light and dark areas compared with the bulk Fe4GeTe2 reference, or atomically resolved STEM-EELS of the same crystal.
- **Summary:** Periodicity and height do not fix Fe content; 1x1 regions can be Fe5 with uniform or vacant Fe(1).

### B-04: √3 order in smooth Fe5 area

**Check.** Peaks at |G|/√3 are clear in Fig. 1e; an FFT of the rendered Fig. 1d reproduces a peak at 1/1.71 of the lattice peaks. The scale bar of Fig. 1e disagrees with the lattice constant (Methods, Topic 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The √3 peaks are visible in Fig. 1e and recovered from an FFT of the printed Fig. 1d.

### B-05: Light √3, dark 1x1 at 4 K

**Check.** Insets g and h show a larger (≈0.6 nm) and a smaller (≈0.4 nm) repeat, in line with √3 and 1×1 cells; bright blobs in h limit the view. Regional FFTs would make this quantitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The insets show different periodicities, though no regional Fourier transforms are given.

### B-06: Dark regions lower by 0.5 Å

**Claim (verbatim).** "A histogram analysis of Fig. 1f shows that the darker regions are on average lower by ≈0.5Å." (p. 2)

**Internal evidence.** No histogram, height scale (only Min/Max) or uncertainty appears, and no supplement exists.

**Literature.** Not applicable.

**Alternatives.** Tip and bias effects can change apparent height.

**Standard practice.** Show histogram and z scale (P-11).

**Strongest reading.** Dark areas image darker; the size of the step cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 1f
- **Would settle it:** Show the height histogram with fitted peak positions and widths.
- **Summary:** Neither the histogram nor a height scale is shown.

### B-07: Fe4 lacks split site and √3

**Check.** Fig. 1a and the structure of ref. [35] [C-008] have no split fifth Fe site. This does not imply the converse used in B-03 (1×1 therefore Fe4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Fe4GeTe2 structure has no split fifth-Fe site, so no split-site order is expected.

### B-08: Height step from accumulated c

**Claim (verbatim).** "we would not necessarily expect the height difference observed by STM to simply be the difference in c-axis lattice parameters (∆c = 0.1Å), as if there are multiple layers of Fe4 GeTe2 the c-axis difference will accumulate." (p. 2)

**Internal evidence.** Calculation from the paper’s values: c holds three monolayers, so Δ per monolayer = (29.17 − 29.08) Å / 3 = 0.030 Å. Layers needed = 0.5 Å / 0.030 Å ≈ 17 (13–20 for 0.4–0.6 Å). The mottled texture is a few nm across, and nothing shows Fe4 columns ~17 layers (≈17 nm) deep with the same outline.

**Literature.** Spread in c with thermal history (A-04) is comparable to the whole 0.09 Å.

**Alternatives.** Electronic contrast or relaxation of the surface Te can give sub-ångström apparent steps; not tested.

**Standard practice.** Order-of-magnitude estimate expected (P-8).

**Strongest reading.** The 0.5 Å step is not explained by lattice parameters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. 1a
- **Would settle it:** Bias-dependent height of dark areas, or DFT-simulated topographs of the candidate terminations.
- **Summary:** Accumulating 0.5 Å needs about 17 stacked Fe4 monolayers under every dark island.

### B-09: Luo corroborates assignment

**Claim (verbatim).** "A recent STM study by Luo also observed the same mixture of ‘clean’ and ‘mottled’ phases[37], and drew similar conclusions about the nature of each phase based on the presence or absence of superstructure ordering." (p. 2)

**Internal evidence.** The paper uses this study as support for reading superstructure absence as Fe4GeTe2. Its next sentence (p. 2) does report that Luo’s ‘clean’ region, with much weaker √3 components, was Fe5GeTe2 with vacancy-stabilized ‘all-up’ Fe(1). That matches the source and does not fit “similar conclusions”.

**Literature.** In Luo et al. [C-003] the 1×1 region (Region I) is Fe5GeTe2 in the UUU configuration with Fe(1) vacancies; the superstructure region (Region II) is UDU/DUD. Its Fig. 1c shows Region I smooth and Region II mottled. The article text does not identify any region as Fe4GeTe2. Its supplement was not read.

**Alternatives.** Not applicable.

**Standard practice.** Cited corroboration must state what the source concluded (P-4).

**Strongest reading.** Luo et al. also saw smooth and mottled regions and used superstructure presence to tell configurations apart, all within Fe5GeTe2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Replace “similar conclusions” with Luo’s assignment and test it against the Fe4 one.
- **Summary:** Luo et al. assign both regions to Fe5GeTe2 configurations (UUU and UDU/DUD), not to Fe4GeTe2.

### B-10: Ly attribution of Fe4 regions

**Claim (verbatim).** "They also attributed the second region to local vacancies of the fifth Fe atom, i.e. regions of Fe4 GeTe2 ." (p. 2)

**Internal evidence.** No internal evidence.

**Literature.** The abstract [C-009] reports two √3 phases from Fe(1) ordering and says nothing about Fe4GeTe2; the publisher full text was not reachable.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Ly et al. report √3 ordering of Fe(1).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** Check the full text of ref. [31] and quote its wording.
- **Summary:** Only the abstract of Ly et al. could be read, and it does not mention this.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
