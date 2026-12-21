# Group F: Central conclusions and significance

### F-01: The initial polarization response is electronically driven; the lattice follows

**Claim (verbatim).** "These results establish that the initial polarization response in an electronic ferroelectric is driven by electronic processes, with lattice dynamics following on distinct, hierarchical timescales." (Abstract)

**Internal evidence.** What the data show (C-03, B-01): the in-plane SHG intensity (-0.26 to -0.32) and the superlattice intensity (-0.09 at 3.7 mJ cm-2) change within ≈ 0.3 ps, and the film-averaged c-axis spacing changes only after ≈ 3 ps, peaking at ≈ 16 ps. Limits on what this establishes: (1) The polarization is not measured; the SHG intensity is a proxy (C-05), and the paper says its collapse is not a loss of the polarization as a whole (p. 14); the polarization vector's behaviour is inferred (E-04). (2) The "lattice" tracked is the film-averaged c-axis strain, whose timescale is set by the film thickness over the sound velocity and could not be faster; the lattice quantity that defines polarization in a conventional ferroelectric, an ionic displacement, is not probed except via the ~1.4-THz mode, which is excited within the first ps with a 30-100-fs resolution. Optical phonons of higher frequency (periods of order 50-100 fs) cannot be excluded by a 100-fs SHG response. (3) The ~1 ns part of the story is not separated from heating (E-02). (4) One film of one compound is generalised to "an electronic ferroelectric". (5) A conventional ferroelectric (BaTiO3 film) also shows an SHG drop of about 10% within 350 fs, before significant atomic motion, attributed to charge transfer [C-050], so a prompt SHG fall does not by itself distinguish an electronic from a displacive ferroelectric. The paper itself says this (p. 4 and p. 23: carriers can reduce the polarization magnitude faster than ions move) and draws the line at whether the polar distortion evolves on lattice timescales; the point therefore does not refute the authors, but their own measurement is also a partial reduction of an intensity, not an evolution of the polarization.

**Literature.** Ref. 8 [C-050]; ref. 22 [C-001], whose bulk LuFe2O4 results already showed a sub-ps in-plane SHG response.

**Alternatives.** The prompt response being the electronic part of any ferroelectric's photoresponse; a direct involvement of fast optical phonons; linear-optics changes (C-04).

**Standard practice.** Resolve the polarization (not a proxy) with a resolution that exceeds the optical-phonon periods, and compare with a reference displacive ferroelectric under the same measurement (P-11, P-12, P-13).

**Strongest reading.** In this YbFe2O4 film, under 1.55-eV excitation at 3-4 mJ cm-2, the earliest changes of the in-plane SHG intensity and of the superlattice intensity (≲ 0.3 ps) precede the film-averaged c-axis strain by more than an order of magnitude in time, consistent with electronically initiated charge-order melting. That the polarization response is electronically driven, that the lattice only follows, and that this is a property of electronic ferroelectrics generally are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 2a-c; p. 14; C-050
- **Would settle it:** SHG with a resolution of a few tens of fs and an out-of-plane component, plus an optical-phonon-sensitive probe, and the same measurement on a displacive ferroelectric.
- **Summary:** The charge-order and in-plane SHG responses precede the acoustic strain, but the polarization, ionic motion and generality are not established.

### F-02: The lattice peaks ~15 ps, more than an order of magnitude before the charge order peaks at ~1 ns

**Check.** XFEL Δq extremum ≈ 16 ps (Fig. 2a, SI Fig. 4c); SR superlattice extremum ≈ 0.4-1 ns (Fig. 2e): a ratio of 25-65, which exceeds an order of magnitude. It combines two experiments. The claim also says that the lattice distortion "begins to relax within ~15 ps"; in the SR data of the same sample and nominal fluence the Δq extremum is ≈ -1.3e-3 Å-1 at ≈ 0.15-0.2 ns (IRF 100 ps), larger than the XFEL extremum (-1.1e-3 at 16 ps) and still ≈ -1.15e-3 at 1 ns, while the XFEL value at 50 ps is -0.72e-3 (E-06; Fig. 2a vs 2d, re-read in Phase 7). Within the SR data alone the lattice extremum is only known to lie below ≈ 0.2 ns and Δq is flat to 1 ns, so the SR data by themselves give a ratio of 2-5 or less. The "maximum suppression at ~1 ns" is the end of a plateau (E-01). First pass: Supported; changed in Phase 7 to Partially Supported, because F-03 and E-06 already rest on the same inconsistency and the claim's own wording ("begins to relax within ~15 ps") is not what the SR panel shows.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 2d; Fig. 2e; SI Fig. 4c
- **Would settle it:** Both datasets measured in one geometry and repetition rate over 10 ps-1 ns.
- **Summary:** The XFEL lattice extremum (≈16 ps) and the SR superlattice extremum (≈0.4-1 ns) differ by >10 times, but the SR Δq shows no relaxation before 1 ns.

### F-03: The lattice cannot rate-limit charge-order melting

**Claim (verbatim).** "Because the electronic pathway continues to evolve on its own timescale, well after the lattice distortion has begun to relax, the lattice cannot rate-limit charge-order melting." (p. 23)

**Internal evidence.** Strain is the lattice coordinate considered. In the SR data (Fig. 2d) Δq stays at ≥ 88% of its extremum until ≈ 1 ns, the time at which the superlattice is maximally suppressed; the "begun to relax" statement rests on the XFEL data alone (Δq at 50 ps ≈ 65% of the extremum), the inconsistency discussed in E-06. The lattice heat content (a lattice degree of freedom) is not the acoustic strain, and a heating origin of the slow decay (E-02) is exactly a lattice-rate-limited process.

**Alternatives.** Lattice temperature rise; phonon-mediated melting that follows heating.

**Strongest reading.** The slow decay of the superlattice intensity is not paced by the acoustic strain wave of the film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 2d; Fig. 2a; SI Fig. 5c
- **Would settle it:** See E-02; fluence and base-temperature dependence of the slow component.
- **Summary:** The slow decay is not tied to the acoustic strain, but the lattice (heat) is not excluded as its rate limit and Δq has not relaxed by 1 ns in the SR data.

### F-04: An electronic ferroelectric can circumvent the speed limit of displacive ferroelectrics

**Claim (verbatim).** "these results show that an electronic ferroelectric can circumvent the fundamental speed limit that constrains conventional displacive ferroelectrics" (p. 23)

**Internal evidence.** The "speed limit" in the Introduction concerns the polarization dynamics being limited by ionic inertia, i.e. control or switching of polarization. The experiment reduces the in-plane SHG intensity by 25-33% and the superlattice intensity by about 9% (the latter 60% on a ns timescale); no switching or reversal, no polarization magnitude and no rotation is measured. The paper's own Introduction states that in conventional ferroelectrics, above-gap photoexcitation can reduce the polarization faster than ions move (p. 4, p. 23), so a prompt photoinduced reduction is not specific to electronic ferroelectrics. In BaTiO3 the SHG falls 10% within 350 fs, before significant atomic movement [C-050]. A resolution of 30-100 fs, a 100-fs SHG response and 100-fs pump pulses do not show a speed above that of optical phonons.

**Literature.** Ref. 8 as above [C-050]; refs. 9-15 not read.

**Alternatives.** The fast SHG response is the electronic part of any ferroelectric's photoresponse; this experiment contains no displacive reference.

**Standard practice.** A speed-limit claim would require a measured switching or rotation of polarization on a timescale shorter than the relevant phonon period, in the same experiment as a displacive comparison (P-11, P-12).

**Strongest reading.** In YbFe2O4 the in-plane SHG and the superlattice intensities start to change within ≲ 0.3 ps, earlier than the acoustic strain. No switching, speed limit or comparison is demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: p. 4; p. 23; Fig. 2c; C-050
- **Would settle it:** A measured polarization switching or rotation on a timescale shorter than the optical-phonon period, with a displacive reference.
- **Summary:** A prompt partial SHG reduction is also seen in a conventional ferroelectric and no switching or speed comparison is shown.

### F-05: YbFe2O4 films as a model system

**Check.** The paper shows reproducible-looking responses on one film that SI Fig. 1 shows to be nearly but not perfectly single-domain with Fe3O4 and YbFeO3 secondary phases; no second film or sample-to-sample comparison is given. "Position ... as a model system" is a prospect and not a result.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 1
- **Summary:** One partially characterised film shows measurable responses; the suitability as a model system is an aspiration.

### F-06: The combined approach tracks the same photoexcited state in a single time frame

**Check.** The XFEL, SR and SHG data come from three separate experiments with different fluences (3.7, 3.7, 3.2 mJ cm-2), pump geometries (1°, 15°, SHG reflection), spot sizes, repetition rates (30 Hz, 945 Hz, 1 kHz), probe depths and no stated common time-zero calibration; the same film is used. The SHG saturates at the SHG fluence (SI Fig. 6c) while the XRD does not. The comparisons that carry the headline are between processes separated by more than a decade in time, so relative timing errors of tens of fs do not matter for them, but "the same photoexcited state" is nominal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods pp. 25-27; SI Fig. 6
- **Summary:** The three measurements are on one film but are separate experiments with different excitation conditions and timing references.

## Group F summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Phase 7 change: F-02 Supported to Partially Supported, Major (see 07_verification.md)
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
