# Scrutiny: group C, Photoemission phase identification

### C-01: Beam footprint

**Check.** A stated instrument property, plausible for a micro-focused synchrotron branch; not separately documented.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine instrument specification.

### C-02: Two domain types in Ge 3d maps

**Check.** Two clearly different Ge 3d spectra (main peaks near 29.15 and 29.35 eV) and complementary intensity patches. Maps use single energy windows without normalization details.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two Ge 3d line shapes and a spatially distinct map patch are shown.

### C-03: Fe4 domain spectrum matches bulk reference

**Claim (verbatim).** "comparison with a reference measurement taken from a bulk Fe4 GeTe2 crystal (Figure 2h, grey trace), which is almost identical to the spectrum from the putative Fe4 GeTe2 domain." (p. 3; Fig. 2h)

**Internal evidence.** Read from a 600 dpi render: main peaks 29.30 (domain) and 29.28 eV (bulk), against 29.15 eV (Fe5). The domain trace has a shoulder near 29.2/29.75 eV. A linear fit of the digitized traces (reviewer calculation: red = a·grey shifted 0.02–0.05 eV + b·blue + const) gives b/(a+b) = 0.18–0.28 for shifts of 0.02–0.05 eV (rms residual ≈9–10% of peak height without b, 6–8% with it). The result depends on the shift: ≈0.10 with no improvement at zero shift, ≈0.31–0.34 at 0.06–0.07 eV, where the residual is smallest (≈6%).

**Literature.** Not applicable.

**Alternatives.** The shoulder could be Fe5 signal in the spot (assumed in the fit), surface core-level components or disorder; the fit cannot tell these apart.

**Standard practice.** No component fit is reported (P-2).

**Strongest reading.** The domain is dominated by a component close to the bulk Fe4 spectrum, with an additional component.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h
- **Would settle it:** Fit all three spectra with a stated line shape and report component weights.
- **Summary:** Main peaks agree within ~0.03 eV, but the domain trace has a shoulder the reference lacks.

### C-04: Very distinct Fermi surfaces

**Claim (verbatim).** "The two terminations of the Fe5−x GeTe2 crystal show very distinct Fermi surfaces" (p. 3; Fig. 2c,f)

**Internal evidence.** Fig. 2c (several concentric contours) and 2f (one hexagonal central pocket) were taken with the same photon energy and polarization.

**Alternatives.** Orientation or matrix elements could change weights but not this degree of topology difference.

**Standard practice.** Same conditions used (P-3).

**Strongest reading.** Two electronically different surface regions exist.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,f
- **Summary:** The maps differ plainly under the same stated conditions.

### C-05: Minority termination is Fe4GeTe2

**Claim (verbatim).** "we again see by the striking similarity with the reference sample (Figs. 2f,g and Figs. 2i,j) that the the minority termination in this case is indeed Fe4 GeTe2 ." (p. 3; Fig. 2f–j)

**Internal evidence.** The central hexagonal pocket and the main dispersions in f,g match i,j, and Ge 3d agrees within ~0.03 eV (C-03). Differences: intense K-point features in j are weak in g; the authors give the 90° rotation as the reason for the zone-corner differences in the maps.

**Literature.** The reference crystal’s own composition is not documented.

**Alternatives.** Matrix elements explain part of the difference in weight [C-012].

**Standard practice.** A reference comparison is a good control (P-3, P-5).

**Strongest reading.** The minority termination has an electronic structure close to that of the Fe4GeTe2 reference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f-j
- **Summary:** Central Fermi pocket, dispersions and core level resemble the bulk Fe4GeTe2 reference.

### C-06: Pure Fe5 and Fe4 regions coexist

**Claim (verbatim).** "We show that stoichiometrically pure regions of Fe5 GeTe2 and Fe4 GeTe2 coexist" (p. 2)

**Internal evidence.** No EDX, WDS or core-level intensity quantification is reported. Purity is judged by searching for the sharpest spectra. The "Fe4" Ge 3d spectrum carries a second component (C-03). The "Fe5" crystals of the literature refine to Fe4.87(2) [C-001].

**Literature.** Shard [C-013]: XPS intensities can give surface composition; this is not used.

**Alternatives.** Regions could be electronically uniform at the 10 µm scale yet off-stoichiometric (Fe(1) vacancies).

**Standard practice.** P-14 not met.

**Strongest reading.** Two electronically distinct terminations exist, one close to an Fe4GeTe2 reference, the other attributed to Fe5-xGeTe2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 2a,h; C-013
- **Would settle it:** Fe 3p (or 2p) to Ge 3d and Te 4d intensity ratios on the same spots, referenced to the Fe4GeTe2 crystal.
- **Summary:** Distinct regions are shown, but no composition or purity is measured.

### C-07: Deficiency in segregated domains

**Claim (verbatim).** "We show that Fe deficiency is accommodated through spatially segregated domains with distinct structural and electronic fingerprints." (Abstract)

**Internal evidence.** STM (nm mottling) and photoemission (10×15 µm spot, ~100 µm patches) are on different cleaves and length scales and are never registered. The paper notes that the spot is much larger than the STM domains, so a mottled STM region would be averaged.

**Literature.** Partial Fe(1) occupancy exists within nominal Fe5-xGeTe2 [C-001], so part of the deficiency is accommodated without a second phase.

**Alternatives.** Terminations could differ through Fe(1) ordering rather than Fe content (E-01).

**Standard practice.** P-5 not met for the structure–electronic link.

**Strongest reading.** At least part of the Fe deficiency appears as spatially separate regions with a different electronic structure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2; p. 3; C-001
- **Would settle it:** Registered measurements (same cleave, marked positions) linking STM contrast, composition and spectra.
- **Summary:** Distinct domains are shown; structural and electronic fingerprints are not tied to the same regions or to Fe content.

### C-08: Distinct phases not point disorder

**Claim (verbatim).** "These results show that Fe deficiency generates electronically distinct phases rather than homogeneous point disorder" (p. 2)

**Internal evidence.** The exclusion needs the vacancy content inside the "Fe5" domains. It is not measured; Fig. 1d shows many point-like dark features in the smooth Fe5 area.

**Literature.** May et al. refine an occupancy of 0.437(8) on each split Fe(1) site, i.e. Fe4.87 overall [C-001]; Luo et al. see Fe(1) vacancies by STM [C-003].

**Alternatives.** Both mechanisms together: phase segregation plus point vacancies; nothing excludes it.

**Standard practice.** P-4 not met.

**Strongest reading.** Segregated electronically distinct regions occur, in addition to any point disorder.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; p. 2; C-001; C-003
- **Would settle it:** Count point defects in Fe5 areas and measure the Fe content of each domain type.
- **Summary:** Showing a second phase does not exclude point vacancies within the Fe5 domains.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
