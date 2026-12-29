# Group F: Literature, benchmark and significance

### F-01: Interlayer literature

**Claim (verbatim).** "introducing an ultrathin AlN interlayer increased room-temperature mobility from approximately 300 to 1573 cm2/V·s, by suppressing electron wavefunction penetration into the alloy barrier" (p. 4)

**Internal evidence.** Matches the source.

**Literature.** [C-001].

**Alternatives.** -

**Standard practice.** -

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The source reports these values and this explanation (with gallium-wetting also reducing roughness).

### F-02: 50 eV literature

**Claim (verbatim).** "Casamento et al. found that fitting the experimentally observed low mobility in ScAlN/GaN heterostructures with a conventional alloy-scattering model would require an anomalously large effective scattering potential of approximately 50 eV" (p. 4-5)

**Internal evidence.** Accurate as a report of the source; the preceding sentence on p. 4 gives the source's interlayer result. The paper does not add that the source read 50 eV as a sign of model failure, or that the number is for the no-interlayer sample unlike its own stack (weighed under B-03).

**Literature.** Source: 50 eV for AlScN/GaN with mobility about 300; for AlScN/AlN/GaN alloy scattering is negligible and roughness limits low-temperature mobility; the value points to a model limitation [C-001].

**Alternatives.** -

**Standard practice.** -

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 1a
- **Would settle it:** Nothing further needed; stating that the number is for the no-interlayer sample would help readers.
- **Summary:** The source gives 50 eV for AlScN/GaN without an AlN interlayer, as the sentence says; the relevance to this stack is judged in B-03.

### F-03: Sc clustering literature

**Claim (verbatim).** "Recent work by Hart et al. revealed nanoscale Sc clustering within the wurtzite lattice through cross-sectional atomic-resolution characterization" (p. 13)

**Internal evidence.** Its clusters have correlation lengths near 3 nm and pyramidal-plane anisotropy, unlike the 40 nm triangles here.

**Literature.** [C-002].

**Alternatives.** -

**Standard practice.** -

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The source (preprint version) reports Sc-rich wurtzite clusters linked to polar distortion and permittivity.

### F-04: Ga-rich domain analogy

**Claim (verbatim).** "analogous to the crystallographically bounded Ga-rich quasi-hexagonal domains reported previously for AlGaN alloys." (p. 14)

**Internal evidence.** -

**Literature.** Abstract of [44] [C-007]; no open copy found.

**Alternatives.** A mis-assigned reference.

**Standard practice.** -

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Point to the figure in [44] or cite the intended work.
- **Summary:** Only the abstract of the cited paper was reachable; it concerns threading dislocations and half-loops and does not mention Ga-rich domains.

### F-05: Benchmark

**Claim (verbatim).** "Figure 7 benchmarks the low-temperature and room-temperature transport metrics of Sample B against prior ScAlN/GaN heterostructure reports." (p. 18, Fig. 7)

**Internal evidence.** Panel (a) reaches 1e4 cm^2/Vs with a star near 8.7e3 (a 77 K value from Fig. 6a); panel (b) spans 250-2000 with stars at 1080-1290, n 2.75-3.6e13 (room-temperature values). The caption says (a) 300 K, (b) 77 K. Five starred samples appear nowhere else.

**Literature.** [18] and [53] values agree with their abstracts or text to reading accuracy [C-001], [C-013].

**Alternatives.** -

**Standard practice.** -

**Strongest reading.** B's 77 K mobility is high among the plotted reports.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Correct the caption and identify all six points.
- **Summary:** The caption temperatures appear swapped, and six 'this work' points are plotted where one Sample B value is described.

### F-06: Bottleneck resolved

**Claim (verbatim).** "These findings establish dislocation-mediated Sc-rich nanodomains as the dominant source of anomalously strong alloy scattering, resolving the mobility bottleneck for high-performance nitride electronics." (Abstract)

**Internal evidence.** No domain-limited mobility is computed. B's measured 298 K Hall mobility (1290) is below [18] (1573), though a parallel-channel correction could bring it to about 1600 (E-08); neither isolates domain scattering.

**Literature.** [C-001].

**Alternatives.** As in E-10.

**Standard practice.** A tier-3 claim needs isolation of the mechanism.

**Strongest reading.** A low-dislocation template gave a high low-temperature mobility in one sample.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-10
- **Basis:** paper: Fig. 1a, Table I, Fig. 7; C-001
- **Would settle it:** A calculated and experimentally isolated domain contribution, and reproduction across several growths.
- **Summary:** Neither the dominance of domain scattering nor a general removal of the bottleneck is shown; the evidence is one unmatched pair of samples and a fitted potential.

### F-07: New scattering mechanism

**Claim (verbatim).** "we uncover an anomalous electron scattering mechanism from laterally correlated alloy disorder that spontaneously develops within the ScAlN barrier" (Abstract)

**Internal evidence.** The only transport model used is uncorrelated alloy disorder with a free potential. A correlated-disorder rate would depend on domain size, density and q ~ k_F.

**Literature.** [18] finds alloy scattering suppressed by an AlN interlayer [C-001].

**Alternatives.** As in B-03.

**Standard practice.** Theory plus independent measurement needed.

**Strongest reading.** Laterally inhomogeneous Sc may exist; its effect on the electrons is unquantified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Fig. 1a, p. 11
- **Would settle it:** A transport calculation from the measured domain statistics and wavefunction, tested against temperature and density dependence.
- **Summary:** No scattering rate for the correlated disorder is derived or computed, and overlap of the 2DEG with the barrier is not shown.

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: see registry 'Depends on' lines
- Registry changes made in this phase: none
