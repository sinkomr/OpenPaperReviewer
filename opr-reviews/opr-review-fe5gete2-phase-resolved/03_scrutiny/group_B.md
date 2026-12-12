# Group B: STM structure

### B-01: Two distinct domains in large-area STM

**Check.** Fig. 1b,c show a smooth region and a mottled region at room temperature, with two different setpoints (600 mV/6 nA; 1 V/3 nA). The difference is plain in both images. In Fig. 1c the two regions are separated by a bright ridge or step, so the observation could also be read as two terraces; this does not affect the observation itself, only its interpretation (B-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: √3 × √3 R30° order in the smooth region at room temperature

**Check.** The FFT in Fig. 1e shows six 1×1 spots (blue) and additional spots at the √3R30° positions (red circles), as stated. The real-space image (Fig. 1d) does not show the superstructure by eye, as the text says. Whether any filtering was applied before the FFT is not stated (P-35, P-54), but the spots are sharp and at the expected positions. Consistent with the √3 × √3 Fe(1) ordering reported by STM on Fe5−xGeTe2 [C-007] and [C-003].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Light √3 and dark 1×1 areas in the mottled region at 4 K

**Check.** The insets Fig. 1g,h show a larger (√3) cell in a light area and a small (1×1) cell in a dark area. The insets are 2 nm wide, so each shows only a few unit cells; no FFT of the dark area alone is shown, which would be the more robust test for the absence of √3 spots. The observation as stated is visible in the images.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Dark regions lower by ≈0.5 Å

**Claim (verbatim).** "A histogram analysis of Fig. 1f shows that the darker regions are on average lower by ≈0.5Å." (p.2)

**Internal evidence.** The histogram is not shown, the colour scale of Fig. 1f has no height values (only Max/Min), and no uncertainty is given (P-17, P-20, P-56). The paper itself notes that the difference need not equal Δc = 29.17 − 29.08 = 0.09 Å ≈ 0.1 Å (recomputed; agrees).

**Literature.** In [C-003] (Luo et al.) the apparent height difference between the two surface regions is "within 0.2 nm" and is attributed to "distinct electronic properties", i.e. STM height there is electronic contrast, not geometry.

**Alternatives.** At −40 mV the apparent height reflects the local density of states near E_F, which differs between phases; a 0.5 Å step can be electronic (P-31, P-34). No bias dependence is shown.

**Standard practice.** Show the histogram, the calibration of z, and the height at two or more biases.

**Strongest reading.** The dark areas appear lower at −40 mV; the size of the difference and whether it is geometric are not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2, Fig. 1f; C-003
- **Would settle it:** the histogram with fitted peak separations at several bias voltages.

### B-05: Smooth = stoichiometric Fe5GeTe2; dark 1×1 patches = Fe4GeTe2

**Claim (verbatim).** "the smooth region corresponds to stoichiometric Fe5GeTe2 while the mottled regions consist of a random mixture of Fe5GeTe2 (light) and Fe4GeTe2 (dark)." (p.2)

**Internal evidence.** The STM evidence is (i) √3 order in smooth and light areas, (ii) 1×1 order in dark areas, (iii) a lower apparent height of dark areas (B-02–B-04). No local composition measurement (STS, element-specific contrast, atom counting of Fe(1) sites) is presented, and stoichiometry of the smooth region is not measured anywhere (P-37). The link to the photoemission identification (C-04) is a forward reference: the photoemission probes regions ≥10 µm, whereas the dark patches in Fig. 1f are a few nanometres across. The STM images show no large pure 1×1 region, so the photoemission "Fe4GeTe2 domains" and the STM dark patches are not shown to be the same object (P-45).

**Literature.** The paper says Luo et al. "drew similar conclusions" [37]. Reading [C-003], Luo et al. assign their 1×1 region ("Region I", showing no conspicuous superstructure) to Fe5GeTe2 in the all-up (UUU) Fe(1) configuration, stabilized by Fe(1) vacancies, and do not identify any region as Fe4GeTe2. Gao et al. [C-001] likewise associate a phase without site-order folding with UUU Fe5GeTe2. Ly et al. [C-007] (abstract) describe two √3 × √3 phases from Fe(1) ordering symmetry.

**Alternatives.** (1) A 1×1 area can be Fe5GeTe2 with uniform (all-up or all-down) Fe(1) occupancy, as in [C-003]; nothing in the STM data excludes this. (2) A region of disordered Fe(1) occupancy without long-range √3 order. (3) A different terrace or termination (Fig. 1c shows a step-like boundary). The photoemission comparison with bulk Fe4GeTe2 (C-02, C-03) is strong evidence for alternative-free identification at the 10 µm scale, but it does not reach the nanometre patches imaged in Fig. 1f.

**Standard practice.** Phase assignment of nanometre patches normally uses a local chemical or spectroscopic fingerprint (STS matched to a reference Fe4GeTe2 surface measured by STM, or STEM-EDS), not only the absence of a superstructure (P-9, P-33).

**Strongest reading.** The crystal surface has smooth regions with √3 order and mottled regions in which nanometre patches lack √3 order and appear lower at −40 mV; these patches are consistent with Fe(1)-depleted or Fe4GeTe2-like areas, but STM alone does not distinguish Fe4GeTe2 from other Fe(1) configurations of Fe5GeTe2.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f–h, p.2–3; C-003; C-001
- **Would settle it:** STS of the dark patches compared with STM/STS of a cleaved bulk Fe4GeTe2 reference, or STEM-EDS of the same crystal.

### B-06: Ly et al. attributed a second phase to Fe(1) vacancies, i.e. Fe4GeTe2

**Claim (verbatim).** See registry B-06 (p.2).

**Internal evidence.** None beyond the citation.

**Literature.** Only the abstract of [31] was reached [C-007]. It reports √3 × √3 superstructures attributed to Fe(1) ordering, with "two different phases due to the symmetry of Fe(1) ordering"; it does not mention a phase without √3 order, vacancy-rich regions or Fe4GeTe2. This sits uneasily with the paper's description, but the full text, where such regions might be described, could not be opened (publisher page behind a browser check).

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Ly et al. observed √3 order from Fe(1) ordering on Fe5−xGeTe2; whether they also described a 1×1 Fe4GeTe2-like region could not be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-007
- **Would settle it:** the full text of [31], at the passage on the second phase.

### B-07: Luo et al. drew similar conclusions

**Claim (verbatim).** "A recent STM study by Luo also observed the same mixture of ‘clean’ and ‘mottled’ phases[37], and drew similar conclusions about the nature of each phase based on the presence or absence of superstructure ordering." (p.2)

**Internal evidence.** The next sentence of the paper correctly reports that Luo's clean region was attributed to a vacancy-stabilized all-up configuration.

**Literature.** [C-003], full text: two regions distinguished by roughness; Region II with UDU/DUD √3 configurations; Region I with 1 × 1 topography assigned to UUU Fe5GeTe2 with Fe(I) vacancies. Luo et al. observe the two-region surface, but their conclusion is that both regions are Fe5GeTe2 with different Fe(1) configurations; they make no Fe4GeTe2 assignment.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Luo et al. saw two surface regions distinguished by the presence or absence of √3 order; their interpretation of the 1 × 1 region (UUU Fe5GeTe2) differs from the paper's (Fe4GeTe2).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** a revised sentence stating Luo's assignment and discussing why the present 1 × 1 patches are Fe4GeTe2 rather than UUU Fe5GeTe2.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-05 (E-03)
- Registry changes made in this phase: none
