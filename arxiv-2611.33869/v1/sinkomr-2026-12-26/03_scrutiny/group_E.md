# Group E: Electronic structure (DFT)

### E-01: DFT reflects measured changes

**Claim (verbatim).** "Because the refined lattice parameters and atomic coordinates were retained without ionic relaxation, the calculated differences directly reflect the measured structural changes" (Sec. 3.4)

**Internal evidence.** No relaxation means every coordinate difference enters, real or not; the 4-min ab model has the largest uncertainties.

**Literature.** Fig. 5 shows bands dispersing by about 0.3 eV along both Γ-X and Γ-Z. Ref. [10] finds interlayer dispersion of order 0.1 meV, with X and Z both in-plane in its setting [C-002]. In Table I's axes c* is the interlayer direction, so the calculation appears to use the literature setting, which is not stated.

**Alternatives.** Refinement noise in atomic positions, especially for light atoms.

**Standard practice.** State the cell used and estimate the effect of coordinate uncertainty (P-13).

**Strongest reading.** The calculated differences follow from differences between the refined structural models.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, Sec. 3.4; Fig. 5; Table I; C-002
- **Would settle it:** Repeat with coordinates perturbed within their uncertainties and state the cell setting.
- **Summary:** The differences reflect differences between refined models, including refinement error, in an axis setting that is not stated.

### E-02: Four bands, two crossing

**Check.** Fig. 5 shows four bands near EF, the upper two crossing it, as in Ref. [10] [C-002]. The paper's "one electron ... with each BETS dimer" refers to the half-filled upper band; in charge terms it is one hole per dimer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-002
- **Summary:** Matches Fig. 5 and the published calculation.

### E-03: Bands differ most at 4 min

**Check.** At 4 min the ab bands are displaced from ac and pristine by about 0.01-0.02 eV near Γ and X; at 30 s and 8 min they nearly coincide. This is a statement about the calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Band shifts of roughly 10-20 meV are visible only at 4 min.

### E-04: DOS differs most at 4 min

**Claim (verbatim).** "differ most strongly at 4 min in both band structure and density of states (DOS) near EF" (Sec. 3.4)

**Internal evidence.** Fig. 5 DOS panels show narrow peaks separated by intervals of zero DOS, for example between about 0.03 and 0.06 eV, while the band panels show bands passing continuously through those energies. A continuous band cannot give zero DOS inside its range. Peak heights near EF (about 30 versus 39) are therefore set by where the 4x4x4 points fall and by the broadening, which is not stated.

**Literature.** Unverified judgement: dense meshes are normally used for DOS (P-13).

**Alternatives.** The height differences could come entirely from small band shifts moving discrete k-point levels.

**Standard practice.** A converged DOS (P-13).

**Strongest reading.** The band energies differ at 4 min (E-03); the plotted DOS cannot be used to compare N(EF).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; Sec. 2.2, 4x4x4 mesh
- **Would settle it:** Recompute the DOS on a dense mesh with the tetrahedron method and show convergence.
- **Summary:** The DOS is isolated spikes with zeros inside continuous bands, so it is a k-sampling artefact.

### E-05: Electronic modification largest

**Check.** Fig. 5(b) bands show it (E-03). It inherits the doubts about the 4-min ab structure (D-04) and is not independent of it; the statement is limited to what the calculations show.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** As a statement about calculations on these structures, the band shifts are largest at 4 min.

### E-06: Frontier bands intact

**Check.** The band topology is unchanged in all panels.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** All panels show the same four-band topology.

### E-07: Coincidence links

**Claim (verbatim).** "The coincidence of the maximum structural and calculated electronic anisotropy at 4 min links the electronic modification to the measured response of the coated crystal" (Sec. 3.4)

**Internal evidence.** The bands are computed from the Table I structures with no relaxation.

**Literature.** None needed.

**Alternatives.** A structural artefact would appear in the calculation in the same way.

**Standard practice.** Independent evidence (P-6).

**Strongest reading.** The calculated differences arise from the refined structural differences; they do not test whether those are real.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.2
- **Would settle it:** An independent electronic probe of the coated crystal (transport, optics, spectroscopy).
- **Summary:** The calculation takes the measured structures as input, so the coincidence is by construction, not corroboration.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-07
- Registry changes made in this phase: DOS split from band structure (E-03, E-04)
