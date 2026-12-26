# Phase 3: Group B

### B-01: 80% smaller redshift rates

**Claim (verbatim).** "Transferring the same unaligned film from Au to a Raman-optimised Al2 O3 -coated support reduces the measured D- and G-mode redshift rates by about 80%." (Abstract)

**Internal evidence.** Table S2: D -0.0064 to -0.0014 (78%), G -0.0094 to -0.0017 cm^-1/K (82%). Fig. 3 shows IV nearly flat and III sloped. No uncertainty is given on the slopes; IV's fits have R^2 ≈ 0.3 (Table S1) and III has only 16 temperatures, but the difference is large compared with the scatter (P-2).

**Literature.** No outside source needed.

**Alternatives.** Different acquisition modes (III single point, 20 x 60 s; IV 69.7 µm line scan, 1 s per point) and different laser heating on Au and on the RO stack; neither is tested (P-12), but neither would be expected to remove most of a slope over 70-300 K.

**Standard practice.** Same film before and after transfer is a good control (P-5). One film, one transfer.

**Strongest reading.** For this film the D and G temperature slopes fall by roughly 80% after transfer.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2, Fig. 3
- **Summary:** Table S2 and Fig. 3 show the reduction for the transferred film.

### B-02: Consistent with a thermoelastic contribution

**Claim (verbatim).** "This reduction is consistent with a substantial thermoelastic contribution." (Abstract)

**Internal evidence.** The reduction is in the direction expected from a smaller expansion mismatch. With the paper's curves the Au/RO mismatch ratio (4.45) is close to the slope ratios (4.6 and 5.5), and the fitted γ for III and IV are similar (D 0.38, 0.42; G 0.47, 0.42). That agreement depends on the TEC inputs (B-05).

**Literature.** Strain from expansion mismatch is an established source of G shift [C-002] [C-001].

**Alternatives.** Transfer also changes ribbon-substrate coupling and doping, and removes Au; these are not separated. The paper says the split is model-dependent.

**Standard practice.** A second substrate with a known, different in-plane expansion would test it (P-6).

**Strongest reading.** A smaller mismatch on the new support can account for part of the change; the wording 'consistent with' claims no more.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S2, Secs. 3.2, 3.5
- **Summary:** The cautious wording is met by the III to IV comparison.

### B-03: Split depends on TEC and strain transfer

**Check.** The statement follows from Eqs. (3)-(4): γ multiplies the TEC integral. Methods Topic 3 shows the dependence is large.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct, and understated.

### B-04: Model assigns most D/G shift to strain

**Claim (verbatim).** "With the fixed-reference convention, the model assigns most of the D/G shift to the thermoelastic term. This is consistent with a substantial contribution from thermal-expansion mismatch." (Sec. 3.3)

**Internal evidence.** Table S3 was reproduced from the S1 parameters and S5 curves (I, II, III, IV D and G terms agree to 0.001 cm^-1). The thermoelastic share is 97.5-104.8%. This is fixed by the model form. The Klemens term uses daughters of ω0/2 ≈ 670-800 cm^-1, whose occupation at 290 K is below 0.04, so it can change by only 2·A3·Δn: for III G, +0.039·A3 (-0.050 cm^-1) over 80-290 K. With ω0 fixed, A3 is set almost entirely by the offset between ω0 and the data (III G: ω0 = 1594.52, A3 = -1.27, ω0+A3 = 1593.25). All T dependence must go into γ. The share therefore measures no property of the data (P-15).

**Literature.** Bonini et al. find that the G-mode anharmonic downshift in graphene is dominated by four-phonon processes [C-004]; their total graphene shift from 80 to 290 K (footnote-31 polynomial, includes graphene's own expansion) is about -2.0 cm^-1, against +0.002 to -0.050 cm^-1 for I-IV here. Graphene is not 9-AGNR, but nothing shows the ribbon's intrinsic term is negligible (P-14).

**Alternatives.** Intrinsic anharmonic softening with low-energy daughters or four-phonon terms would produce the same T dependence and is excluded by construction.

**Standard practice.** A decomposition needs an intrinsic reference (suspended or weakly coupled ribbons, or a calculation) or a model whose anharmonic term can compete.

**Strongest reading.** The model, as built, attributes the D/G slope to the strain term; this is not independent evidence that strain dominates.

**Severity.** Minor: the paper says the partition depends on reference and mechanics (Secs. 3.3, 3.5, 4), and its conclusions rest on the III to IV slopes, not on the share.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (6)-(8), Tables S1, S3; C-004
- **Would settle it:** An intrinsic temperature coefficient for 9-AGNRs, or a refit with a four-phonon or low-energy-daughter term and free ω0.
- **Summary:** The thermoelastic share is imposed by a Klemens term that hardly varies below 300 K.

### B-05: Mismatch on the RO support

**Claim (verbatim).** "The corresponding accumulated mismatches are 0.257% on Au and 0.0578% for the sapphire approximation to the RO surface. These estimates illustrate the smaller mismatch on the RO support." (Sec. 3.3)

**Internal evidence.** Recomputed from S5: Au-CNT 2.569e-3, sapphire-CNT 5.78e-4, ratio 4.45. The arithmetic is right. The sapphire curve stands for a 40 nm ALD film on a metal/SiO2/Si stack.

**Literature.** A film far thinner than its substrate is strained to the substrate's expansion [C-008]. Silicon's measured expansivity [C-003] integrates to 2.23e-4 from 80 to 290 K, giving a Si-CNT mismatch of 4.2e-5, about 14 times smaller than the value used. Graphene studies on oxide/Si have nonetheless used the oxide's expansion [C-002].

**Alternatives.** If the wafer sets the strain, IV and V shifts are mostly not mismatch strain; Au/mica (III) would likewise follow mica, not bulk Au (mica value not checked here).

**Standard practice.** P-13.

**Strongest reading.** The mismatch is smaller on the RO support than on Au; its size is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. S5; C-008; C-003
- **Would settle it:** Use the wafer's and mica's expansion, or measure the in-plane lattice strain of the stacks.
- **Summary:** Direction holds; the numbers assume the surface film expands freely. The paper states the sapphire approximation and no conclusion quotes the ratio.

### B-06: II redshifts faster than III

**Check.** Table S2 gives D -0.0271 vs -0.0064 and G -0.0305 vs -0.0094. The claim only says how the model absorbs this, and the text says the data do not determine the cause.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated values and model description are correct.

### B-07: Step edges as the basis of stronger constraint

**Claim (verbatim).** "The periodic step-edge adsorption sites in II therefore provide a physical basis for stronger ribbon–substrate constraint and more effective transfer of the thermally generated mismatch strain." (Sec. 3.2)

**Internal evidence.** II and III differ in alignment, steps and support together. Within the paper, I consists of ribbons at the lower step edges only (Sec. 3.2), yet its D and G slopes (-0.0137, -0.0152) are about half of II's (-0.0271, -0.0305).

**Literature.** Darawish et al. attribute stronger interaction to step-edge ribbons [C-006]; that makes I, not II, the more step-edge-dominated array.

**Alternatives.** Au(788) single crystal vs 200 nm Au on mica (film strain follows mica) could produce the II-III difference.

**Standard practice.** P-6.

**Strongest reading.** II and III couple differently for reasons not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S2 (I vs II), Sec. 3.2; C-006
- **Would settle it:** Temperature series on Au(788) at several coverages and on flat Au(111) single crystal.
- **Summary:** The paper's own low-coverage data run against the step-edge explanation.

### B-08: Redshift persists over cycle

**Check.** Table S4: D and G slopes negative on all paths, within 9.2%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. S8 and Table S4.

### B-09: Data and model slopes agree

**Check.** Counted from Table S2: 13 of 15 within 5.1%; the other two are IV D and G.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct count.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
