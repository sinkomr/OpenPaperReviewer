# Phase 3: Group A, Samples and materials

### A-01: TiOx forms naturally

**Claim (verbatim).** "the TiOx layer is formed naturally during the deposition of the top electrode, reacting with Ti and the surface-absorbed oxygen from the BFO." (Fabrication and characterization, p. 5)

**Internal evidence.** No cross-section microscopy, Ti 2p spectrum or depth profile is shown; XPS in Fig. 1 covers Bi and Fe (O 1s is supplementary). Fig. 1a draws the layer schematically.

**Literature.** Reaction of Ti with an oxide beneath it is chemically plausible; no source opened in this run shows it for these films.

**Alternatives.** Metallic Ti with a thin or no oxide; oxygen supplied by lithography residue or exposure; an interfacial layer of Bi or Fe reduction products.

**Standard practice.** An interface layer named as the functional element is normally imaged or profiled (P-3).

**Strongest reading.** A TiOx layer is a plausible expectation, not an observation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; paper: Methodology, pp. 19-20
- **Would settle it:** Cross-sectional STEM with EELS, or XPS depth profiling, of the as-fabricated crosspoint.
- **Summary:** No measurement of the Ti/BFO interface is shown.

### A-02: BFO thickness

**Claim (verbatim).** "The memristor is prepared by directly depositing 28-nm BFO onto a Si/SiO2 substrate with patterned bottom electrodes (50-nm Pt/10-nm Ti)" (p. 5)

**Internal evidence.** Page 19 gives "~26 nm" from 0.02-0.03 A/s over 3 h (22 to 32 nm). No profilometry, reflectivity or cross-section is shown.

**Literature.** No outside claim.

**Alternatives.** Nominal values from different calibrations.

**Standard practice.** A measured thickness (P-2).

**Strongest reading.** A sputtered film of nominally 26 to 28 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; paper: p. 19
- **Would settle it:** A measured thickness with uncertainty.
- **Summary:** Methods give about 26 nm against 28 nm here; no thickness measurement is shown.

### A-03: Bi 3+

**Check.** The doublet is clean and near the usual Bi(III) oxide positions (recollection).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** Single doublet near 158.9 and 164.2 eV, as expected.

### A-04: Mixed Fe valence

**Claim (verbatim).** "The Fe 2p spectrum (Fig. 1e) is deconvoluted into contributions from both Fe3+ and Fe2+ valence states23." (p. 5, Fig. 1e)

**Internal evidence.** Read from Fig. 1e: "Fe2+" at about 711.1 eV, "Fe3+" at about 712.9 eV, with the Fe2+ area the larger. No satellite is fitted; no charge reference, background or constraint is stated. Taken at face value, Fe would be mostly divalent.

**Literature.** Reported 2p3/2 positions are about 709-710 eV for Fe2+ and 709-711 eV for Fe3+, overlapping, with satellites used to separate them [C-005].

**Alternatives.** Fe3+ multiplet structure fitted with two peaks; a charge-referencing offset.

**Standard practice.** Multiplet-aware constrained fit and stated energy reference (P-12).

**Strongest reading.** The Fe 2p envelope is broad; the two-valence split and its ratio are not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-005
- **Would settle it:** Refit with a stated charge reference, satellites and reference line shapes, or Fe L-edge spectroscopy.
- **Summary:** Components sit about 1.5 to 2 eV above usual Fe2+/Fe3+ energies; no charge reference or constraints are given.

### A-05: SEM shows conformal smooth films

**Claim (verbatim).** "showing the conformal deposition and smooth surface of the memristor." (p. 5, Figs. 1b, c)

**Internal evidence.** Fig. 1c shows continuous electrodes and speckled BFO regions.

**Literature.** No outside claim.

**Alternatives.** Contrast cannot be turned into roughness.

**Standard practice.** AFM for roughness, cross-section for coverage.

**Strongest reading.** The array is lithographically intact in plan view.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 1c
- **Would settle it:** AFM and cross-section images.
- **Summary:** Top-view SEM shows continuous lines; it cannot show conformality or roughness.

### A-06: Multiferroic BiFeO3 memory

**Claim (verbatim).** "we demonstrate a robust selector-free memory based on a multiferroic BiFeO3" (Abstract)

**Internal evidence.** The only structural evidence cited is Supplementary Fig. 2. The text reports no polarization, piezoresponse or magnetization measurement of these films.

**Literature.** Room-temperature multiferroicity is established for good BiFeO3 (background knowledge); it does not transfer automatically to a 26 nm sputtered, post-annealed film.

**Alternatives.** Amorphous, partly crystallized, or Bi-deficient and secondary phases.

**Standard practice.** Show phase identification in the main text; test ferroic order if the property is invoked (P-5).

**Strongest reading.** A sputtered Bi-Fe-O film from a BiFeO3 target; its phase cannot be judged here.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** The XRD and Raman data, plus piezoresponse hysteresis.
- **Summary:** Phase evidence is supplementary only, and no ferroelectric or magnetic measurement is mentioned.

### A-07: Multiferroic functionality exploited

**Claim (verbatim).** "the state separation and uniformity obtained here place BiFeO3 memristors at par with leading oxide-based and 2D material-based platforms while exploiting the multifunctionality of a room-temperature multiferroic." (p. 11)

**Internal evidence.** Figs. 3c, d show overlapping states (see D-01). No experiment couples switching to polarization or magnetism.

**Literature.** A passive crossbar with non-overlapping 16 states across 16 devices and 30 cycles has been reported [C-001].

**Alternatives.** Ordinary oxide-vacancy switching explains the data without multiferroicity.

**Standard practice.** A comparison of like quantities (P-10).

**Strongest reading.** Sixteen ordered sweep curves on one device.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Figs. 3c, 3d; C-001
- **Would settle it:** Overlap statistics against the benchmark, and a switching test that depends on polarization.
- **Summary:** States overlap, and nothing measured uses ferroic order.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04
- Registry changes made in this phase: none
