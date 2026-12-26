# Group F: Prior work, conclusions and outlook

### F-01: No single-photon detector discriminates polarization

**Claim (verbatim).** "All single photon detection technologies currently lack the intrinsic capability of polarization state discrimination." (Main, first paragraph)

**Internal evidence.** The next sentences of the paper itself say SNSPDs are limited to linear polarimetry, which is a polarization discrimination capability, and that this is "still incomplete" (Main, first paragraph).

**Literature.** Sun et al. simulated, fabricated and measured a four-pixel NbN SNSPD linear polarimeter with pixel axes offset by 45°, extinction ratio ≈10, extracting Stokes parameters [C-001].

**Alternatives.** The sentence may mean full-state discrimination; it does not say so, but the sentences after it do. With that one word added the paper's novelty argument stands.

**Standard practice.** Prior work cited.

**Strongest reading.** No prior detector cited or found in this review's limited search demonstrates full (linear plus circular) single-photon polarization state discrimination without external optics.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Say 'complete' discrimination, and cite and compare with prior nanowire polarimeters.
- **Summary:** A four-pixel nanowire array resolving polarization states of linearly polarized single photons was reported in 2020-2021.

### F-02: SNSPDs limited to linear polarimetry, with citations

**Claim (verbatim).** "are only limited to linear polarimetry leveraging the absorption anisotropy brought about by the geometry of the nanowire design [7-11]." (Main, first paragraph)

**Internal evidence.** Not applicable.

**Literature.** Ref. [8] engineers polarization insensitivity [C-005]; [9] is detector tomography of the detection mechanism [C-004]; [11] is a spectrometer design [C-006]; [10] is a high-absorption sparse meander [C-008, abstract]; [7] could not be read [C-007]. Linear polarimetry with nanowires is shown by [C-001], which is not cited.

**Alternatives.** Not applicable.

**Standard practice.** Cite work that shows the statement.

**Strongest reading.** Meander geometry gives linear anisotropy; prior polarimetry was linear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-001; C-004; C-005; C-006; C-008
- **Would settle it:** Replace with works that demonstrate nanowire polarimetry.
- **Summary:** Linear anisotropy of nanowire geometry is real, but the cited works do not demonstrate linear polarimetry.

### F-03: Earlier metamaterial work added resonators on top for absorption

**Claim (verbatim).** "All current metamaterials solutions, where the plasmonic resonators were added on top of stand-alone single photon detectors, including SNSPDs, have focused on increasing absorption and improving overall efficiency [16,17]" (Main, second paragraph)

**Internal evidence.** Not applicable.

**Literature.** [16] puts an etched nanobeam cavity around a waveguide nanowire [C-002]; [17] is flip-chip integration of detectors on photonic circuits [C-003]. Neither is a plasmonic metamaterial.

**Alternatives.** Citations may have been misnumbered.

**Standard practice.** Correct citations.

**Strongest reading.** Some earlier plasmonic additions targeted absorption (refs [13,14] titles, not opened).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** Cite plasmonic-on-detector work (the paper's own [13,14] are candidates).
- **Summary:** Neither cited work adds plasmonic metamaterial resonators on a detector.

### F-04: Complete on-chip tomography without extrinsic optics

**Claim (verbatim).** "Our four-pixel array demonstrates that complete, high-fidelity quantum state tomography can be achieved on-chip without the need for extrinsic, lossy, or mechanically unstable polarizing optics." (Discussion)

**Internal evidence.** All 19 inputs are waveplate-prepared, so pure. Count rates are linear in ρ, so a full-rank calibrated matrix would also determine mixed states; that no mixed state was tested is therefore a note. What the claim lacks is the matrix, the state list and the reference uncertainty that would show full rank and accuracy (D-02, D-04). 'On-chip' refers to the analysis of polarization; light is delivered by free space.

**Literature.** Full single-qubit tomography determines all three Stokes parameters including purity [C-011].

**Alternatives.** A pure-state prior improves fidelity.

**Standard practice.** Mixed-state test.

**Strongest reading.** The array can identify prepared pure polarization states with about 98% fidelity without a polarizer in front of it during measurement, under a calibration that is only partly reported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; calibration paragraph
- **Would settle it:** The calibrated instrument matrix, per-state results and, ideally, partially polarized test states.
- **Summary:** Shown only for pure prepared states, with the instrument matrix, state list and reference uncertainties that would establish completeness and accuracy not given.

### F-05: Near-field shaping generalizes to other degrees of freedom

**Claim (verbatim).** "the underlying principle of near-field mode shaping is generalizable. Future iterations could focus on spectral, spatial or orbital angular momentum degrees of freedom" (Discussion)

**Internal evidence.** No data.

**Literature.** The one reference cited concerns orbital-angular-momentum entanglement by its title, not detectors.

**Alternatives.** Not applicable.

**Standard practice.** Outlook statements need no proof but are not results.

**Strongest reading.** A reasonable proposal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Discussion
- **Would settle it:** A design study for one other degree of freedom.
- **Summary:** An outlook with no test here; it would need a simulation or device for another degree of freedom.

### F-06: Metal branch can tune jitter and reset

**Claim (verbatim).** "The ability to tune the metallic branch’s impedance and thermal properties offers a path toward optimizing detector jitter and reset times without compromising optical selectivity." (Discussion)

**Internal evidence.** No jitter data; one gold design.

**Literature.** Shunting resistors are known to alter SNSPD reset (not checked here).

**Alternatives.** Changing the gold changes the optics too.

**Standard practice.** Parameter sweep.

**Strongest reading.** A possible route.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Discussion
- **Would settle it:** Jitter and reset against gold thickness, with optical response.
- **Summary:** No jitter is measured and no branch parameter is varied.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
