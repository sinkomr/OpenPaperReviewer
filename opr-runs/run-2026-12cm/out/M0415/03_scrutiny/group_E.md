# Group E: Sample B and the comparison

### E-01: Matched Sample B

**Claim (verbatim).** "we prepared an identical ScAlN/GaN heterostructure on a low-TDD GaN template (denoted Sample B)" (p. 15)

**Internal evidence.** A: 4H-SiC, 160 nm AlN, 640 nm GaN. B: a low-TDD GaN template with a 4 um GaN buffer (p. 18); the Methods give 4H-SiC substrates generally. No composition, thickness, interface or roughness data for B are given.

**Literature.** Not needed.

**Alternatives.** Template-dependent strain, polarity of parallel channels, impurities, growth surface.

**Standard practice.** A single-variable control is needed.

**Strongest reading.** A second heterostructure with much lower dislocation density.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1a, p. 15, p. 18
- **Would settle it:** Full structural data for B, or a pair differing only in dislocation density.
- **Summary:** The top layers may be nominally identical, but B sits on a different template and buffer and is not characterised.

### E-02: Density falls over 100x

**Claim (verbatim).** "Reducing the threading dislocation density from 2.8× 1010 to 4.4×108 cm-2 suppresses areal density of nanodomains by more than two orders of magnitude." (Abstract)

**Internal evidence.** Table II ratio 3.30e10/2.84e8 = 116. One triangle in 4-5 fields about 280 nm wide gives 2.5-3.2e8, so the B value evidently rests on a single count (95 % Poisson interval 0.03-5.6, ratio from about 20 upward). Fig. 4c bars for B instead sum to 7.0e7 (ratio about 470). Fig. 5 also shows two further triangles in a two-beam TEM field.

**Literature.** Not needed.

**Alternatives.** Field selection; specimen preparation differences.

**Standard practice.** Counting statistics needed.

**Strongest reading.** Domains are much rarer in B than in A in the fields shown, by at least about tenfold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Fig. 5, p. 17
- **Would settle it:** Domain counts and surveyed area for both samples.
- **Summary:** Sample B shows far fewer domains, but the factor is not fixed by the paper's own numbers.

### E-03: Value of B density

**Claim (verbatim).** "Across four to five matched-magnification fields of view, only one triangular domain was found" (p. 17)

**Internal evidence.** Fig. 5c-f (STEM) shows one triangle; the two in Fig. 5i-l come from two-beam TEM, which the text treats separately. One in 4-5 fields of about 280 nm matches Table II (2.84e8). But Fig. 4c (B) has bars in the ratio 2:2:8:6:3:2 (at least 23 entries) summing to 7.0e7 cm^-2, and p. 17 cites "dozens of nanodomains" inspected.

**Literature.** Not needed.

**Alternatives.** The histogram and the "dozens" may come from a larger survey; the paper does not say so.

**Standard practice.** -

**Strongest reading.** One triangle was found in the STEM survey described; how many B domains were measured overall, and over what area, is not reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 4c, Table II, p. 17
- **Would settle it:** The raw counts with field areas.
- **Summary:** The one-in-4-5-fields count matches Table II, but the histogram and "dozens" inspected imply a different, unreported survey.

### E-04: Same size and Sc contrast

**Claim (verbatim).** "lowering TDD primarily suppresses domain nucleation without modifying the magnitude of local Sc segregation." (p. 17)

**Internal evidence.** Fig. 5 triangles are about 30-45 nm, like A. 'Comparable' contrast is by eye.

**Literature.** Not needed.

**Alternatives.** Display scaling.

**Standard practice.** Quantification needed.

**Strongest reading.** The few B domains look similar in size to A's.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 4c
- **Would settle it:** Quantified Sc in several B domains.
- **Summary:** Similar size and contrast are visible for a few domains; no quantitative composition for B is given.

### E-05: Population governs statistics

**Claim (verbatim).** "the threading dislocation population — including both its overall density and spatial distribution — governs the spatial ordering, size statistics, and orientational diversity of Sc-rich nanodomains." (p. 16)

**Internal evidence.** No spatial distribution of dislocations or orientation counts are given. The narrower B histogram may reflect its small and unstated count.

**Literature.** [44] is about dislocation types in AlGaN on Si [C-007].

**Alternatives.** Small-number narrowing; template effects.

**Standard practice.** A series is needed.

**Strongest reading.** Size spread in the B histogram is narrower.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4c, p. 16-17
- **Would settle it:** A dislocation-density series with orientation and size statistics.
- **Summary:** Two samples that differ in template, with very few domains in one and no ordering or orientation statistics, cannot show what governs these properties.

### E-06: Sample B mobility

**Claim (verbatim).** "Temperature-dependent Hall measurements of Sample B (Fig. 6) yield a mobility plateau of 11,995 cm2·V-1·s-1" (p. 18, Fig. 6, Table I)

**Internal evidence.** 1/(q n mu) = 32.5 ohm/sq against 33.0. Plateau about 1.2e4 from 2 to 20 K.

**Literature.** [18] reports 6980 at 10 K and [53] 4223 at 10 K for Sc-barrier 2DEGs [C-001], [C-013]; this is about 1.7 times the higher one.

**Alternatives.** A parallel channel would make the Hall value an average.

**Standard practice.** Field-dependent Hall or SdH would confirm the channel (optional for the raw value).

**Strongest reading.** The sample's Hall mobility as measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Table I
- **Summary:** The Hall data are internally consistent; what channel carries it is judged in E-07.

### E-07: Parallel conduction

**Claim (verbatim).** "an indicator of an additional parallel-conduction contribution from the underlying 4-μm GaN buffer template." (p. 18, Fig. 6c)

**Internal evidence.** n falls from 2.75e13 to 1.60e13, unlike Sample A. Assigning it to the buffer is not tested. The 10 K density is 0.67 of A's, though the stacks are called identical.

**Literature.** Regrowth-interface channels on GaN templates are a possibility (reviewer background, unverified).

**Alternatives.** A degenerate regrowth-interface channel that survives to 2 K and contributes to the 11,995 value; barrier differences lowering n.

**Standard practice.** Multi-carrier analysis is usual when n depends on T.

**Strongest reading.** More than one carrier population affects B at high temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c, p. 18
- **Would settle it:** Multi-field or mobility-spectrum Hall, SdH, and C-V depth profiling of Sample B.
- **Summary:** The falling carrier density indicates a second channel; its location, and its absence at low temperature, are not tested.

### E-08: Corrected room-temperature mobility

**Claim (verbatim).** "the room-temperature 2DEG mobility is projected to be 1860-2070 cm2·V-1·s-1." (p. 18)

**Internal evidence.** Inputs R_s = 176.6, mu_H = 1290, n_H = 2.75e13, buffer mu2 = 200-500. With n1 = 1.60e13: n1 mu1 + n2 mu2 = 1/(q R_s) and n1 mu1^2 + n2 mu2^2 = mu_H/(q R_s) give mu1 = 1655 (mu2 = 200) and 1595 (mu2 = 500). Values 1860-2070 require n1 = 0.86-1.25e13, which the paper neither states nor measures.

**Literature.** Not needed.

**Alternatives.** A temperature-dependent 2DEG density could justify a smaller n1 but must be shown.

**Standard practice.** Inputs needed.

**Strongest reading.** The 2DEG mobility at 298 K is probably above 1290; the size of the correction depends on an unstated density.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, p. 18
- **Would settle it:** State the channel density used and the solution.
- **Summary:** With the paper's own 1.60e13 channel density the same two-channel algebra gives about 1600-1650.

### E-09: 10 eV potential

**Claim (verbatim).** "we have attained a drastically reduced effective alloy scattering potential of 10 eV for Sample B" (p. 18)

**Internal evidence.** Fig. 6a AD limit about 1.97e4 against 2.2e3 for A, a ratio of 9 = (30/10)^2. No DIS curve is visible despite the caption.

**Literature.** Reported AlGaN values are about 1.8 eV [C-003].

**Alternatives.** Parallel channel raising mobility; different penetration.

**Standard practice.** Inputs needed.

**Strongest reading.** The same model needs a smaller parameter for B.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 18, Fig. 6a
- **Would settle it:** Section S2 and B's inputs.
- **Summary:** Same unsupplied model; the inputs for B are not given, and 10 eV is still far above band offsets.

### E-10: Mechanism established

**Claim (verbatim).** "The coordinated reduction in TDD, triangular Sc-rich nanodomain population, and alloy scattering potential establishes this microstructural mechanism underlying the mobility bottleneck" (p. 18)

**Internal evidence.** The potential is derived from mobility itself, so it is not an independent correlate. A and B also differ in buffer, template, carrier density and parallel conduction. Direct dislocation scattering, impurities and interface quality all change with the template. No scattering from 40 nm domains is computed: lambda_F = sqrt(2 pi/n) = 5 nm, so they are long-range potentials that a short-range alloy formula does not describe.

**Literature.** [18] reaches 6980 at 10 K with an AlN interlayer, limited by interface roughness [C-001].

**Alternatives.** Better template crystal quality acting through several channels; a parallel channel.

**Standard practice.** Single-variable controls needed.

**Strongest reading.** The low-dislocation sample has higher mobility and fewer domains.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: p. 15, p. 18; C-001
- **Would settle it:** Samples with matched templates and stacks but different domain densities, and a calculated domain-limited mobility.
- **Summary:** One pair of samples differing in template, with a fitted parameter as the third leg, cannot show that the domains cause the mobility difference.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: see registry 'Depends on' lines
- Registry changes made in this phase: none
