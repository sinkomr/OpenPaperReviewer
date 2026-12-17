# Reference [44]: Telkamp, Zhao and Vaitiekėnas, arXiv:2508.12056 (2025)

**Why it is on the reading list.** High priority in Phase 1 | main outside support for claims D-01 (offset-correction procedure) and E-07 (source, with [43], for local noncollinearity of the EuS magnetization), and the only citation for the "field-free Josephson diode" statement on p. 1.

## 1. Record

Record check: matches. As cited: S. Telkamp, J. Zhao, S. Vaitiekėnas, "Voltage-tunable field-free Josephson diode", arXiv:2508.12056 (2025). As found: the three authors match. Version v1 (submitted 16 Aug 2025) carries exactly the cited title; the current version v2 (23 Nov 2026) is titled "Voltage-tunable Josephson diode at zero applied field". The arXiv record now also gives a journal reference, Phys. Rev. B 114, 305305 (2026), doi:10.1103/gkfb-1kbw. The paper cites the v1 title, so it presumably cites v1. Both versions were opened and compared (see section 2).
Notices on the source: none found (the arXiv abstract page shows no retraction, erratum or withdrawal; the journal page was not opened).

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/2508.12056 (this served v2, 12 pages, PDF dated 25 Nov 2026; the main version read, C-005) and https://arxiv.org/pdf/2508.12056v1 (v1, 9 pages, dated 2 Sep 2025; C-141). Record page: https://arxiv.org/abs/2508.12056 (C-142). Main text, appendices and figure captions of both versions were read; Fig. 4 was also inspected as an image. The data set (its Ref. [76]) was not opened.

## 3. What the source reports

- System, material or population: hexagonal InAs nanowires (about 120 nm diameter, about 10 µm long) with two of the six facets coated in situ by fully overlapping epitaxial EuS (1 nm) and Al (6 nm); Josephson junctions defined by etching about 100 nm of Al; HfOx/Ti-Au junction gate, global back gate; ex-situ Al leads. Two nominally identical junctions. A control junction on an Al/InAs nanowire without EuS (the "reference" junction in that paper; a separate device, not an interferometer arm).
- Method: four-terminal current-biased dc I–V sweeps, 20 or 100 up/down repetitions per condition; the diode efficiency is computed from the mean positive and negative switching currents, with the uncertainty propagated from the standard errors of the means. Offset correction (Appendix C, both versions): "All dc current and voltage measurements" are numerically corrected for offsets from the current source, I–V transamplifier and voltage preamplifier. The current offset is read from a differential-resistance map as a function of measured dc current and field: a line cut at µ0H = −10 mT, before the fully developed superconducting regime, shows a resistance minimum at I = 175 pA in both sweep directions; this value is subtracted from all dc current data. In v2 the authors add that the feature does not move with field or with junction and back-gate voltages (Fig. 5(c),(d)). The dc voltage offset is removed by subtracting the voltage measured around I = 0 for each trace. Further checks in v2 (Appendices E and G): a bound on the shift due to line resistance, a control in which a 1 MΩ series load resistor produces an apparent efficiency of (−7 ± 0.3)%, and gate-leakage controls with no leakage current detected above the noise.
- Conditions or regime: 20 mK; axial field along the wire; main data at VBG = 10 V and VJG = 1.9 V. A hysteretic superconducting window appears only near the coercive field (about 20–45 mT, by sweep direction). Zero-field operation: the shell is magnetized at +100 mT, swept to a negative demagnetizing field HD and the field is then switched off; "Superconductivity at µ0 H = 0 is observed for HD values ranging from roughly −80 to −45 mT."
- Main results: nonreciprocal switching currents across the superconducting window (η about 8% at the start of the window, a sign change near the high-field edge; (9 ± 0.2)% at VBG = 10 V against (−0.5 ± 0.7)% at VBG = 0 at −25 mT). At H = 0 after demagnetization η is nonmonotonic in HD, with maxima near the edges of the superconducting range (about 8% read from Fig. 4(c); (5 ± 0.4)% at VBG = 10 V and (−1 ± 0.8)% at VBG = 0 for HD = −50 mT, Appendix G). The control Al/InAs junction without EuS shows no diode effect at 0 or −30 mT (η = (1 ± 0.5)% and (3 ± 0.5)%). Reversing the global magnetization does not invert the polarity; field applied at ±60° to the wire axis enhances or suppresses η. The authors propose that the transverse exchange component required for the diode comes from the multidomain state near coercivity, and test this only with a one-dimensional phenomenological model in which the spin-splitting field of the central region is rotated by an angle θC from the wire axis.
- Limitations its authors state: v1: "this interpretation is phenomenological, and dedicated modeling is needed to verify the microscopic origin of the effect." v2: the model "does not by itself establish a unique microscopic mechanism for the fixed off-axis component"; gate tuning may also change the Josephson energy and higher harmonics. There is no direct measurement of the magnetic texture in this work; the statement about magnetization rotating away from the wire axis is an expectation, supported in v2 by a citation to its Ref. [67], which is the Nandi et al. paper (paper's Ref. [43]); v1 does not cite it.

Supporting quotation (within the rubric's limit): "However, in the multidomain regime—which is also the regime where superconductivity re-emerges [55, 78]—the magnetization can rotate away from the wire axis in the region separating neighboring domains [67]." (v2, Appendix D)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "Experiments have demonstrated ... field-free Josephson diode behavior [44]." (p. 1, introduction) | A Josephson diode effect in an EuS/Al/InAs junction without applied magnetic field | context for the novelty framing in F-01/F-02; no claim of its own |
| "To account for instrumental asymmetries, the measured current and voltage are corrected for systematic offsets introduced by the current source, transimpedance amplifier, and voltage preamplifier, following the procedure described in Ref. [44]." (End Matter, App. B, p. 6) | A procedure for correcting instrumental offsets in diode I–V data, applied to the paper's η = (−21 ± 2)% | D-01 |
| "Such a component could arise from local noncollinearity of the EuS magnetization [43, 44]." (End Matter, App. C, p. 7) | That an exchange component along y could come from local noncollinear EuS magnetization | E-07 (and, through E-05/E-06, the effective model); D-03 touches the same point (no citation there) |

## 5. Alignment

- Same system, material or population? Same material family (InAs/EuS/Al nanowire Josephson junction with junction gate and back gate), not the same device layout. [44]: EuS 1 nm and Al 6 nm fully overlapping on two facets, a single junction measured with a dc load resistor in series, no interferometer. The paper: EuS 2 nm on two facets and Al 20 nm on three facets, overlapping on one, in a superconducting interferometer whose reference junction is depleted for the diode measurement. In [44] the "reference" is a separate nonmagnetic control nanowire used to test circuit artifacts; [44] says nothing about depleting a reference arm of an interferometer and mentions interferometers only as other platforms for the diode effect.
- Same regime (temperature, scale, geometry, dose, population)? Same temperature scale (20 mK). In [44] zero-field diode data exist only in a remanent state prepared by a defined demagnetization protocol (superconductivity at H = 0 only for HD of about −80 to −45 mT), and η depends on HD. In the passages of the paper that I read (p. 3, End Matter App. B, Fig. 6 caption) the zero-field diode data are described as taken "at zero applied magnetic field" with no field history stated.
- Same quantity? Offset correction: same kind of quantity (instrumental current and voltage offsets), but [44] gives a device-specific recipe and value (175 pA, from a dV/dI minimum at −10 mT, shown there to be independent of field and gate in its own circuit). The paper states neither how the offset was found for its device nor its value, so what "following the procedure" means in practice for the interferometer device is not shown. [44]'s zero-field η is positive (up to about 8%); the paper's is −21%. [44] reports that the diode polarity is not set by the sign of the magnetization, so the opposite sign is not a contradiction; the larger magnitude is for a different device. The mean-switching-current definition of η is the same in both.
- Experiment or theory, and does the paper treat it as the right one? [44] is an experiment plus a phenomenological one-dimensional model. For the noncollinearity statement it supplies a proposal, not a measurement: the magnetic texture is not imaged or measured in [44], and its own text calls the interpretation phenomenological (v1) and not a unique microscopic mechanism (v2). The paper's sentence is hedged ("could arise"), which matches that status. The paper's model needs an exchange component along y, parallel to the effective Rashba field; [44]'s model uses a rotation angle θC of the central-region field away from the wire axis. I did not check how the direction of that rotation relates to the spin–orbit axis in [44].
- Does the source report the opposite, or a null result? No. [44] does not report that the zero-field diode is shown to be intrinsic in the paper's sense; its controls (nonmagnetic junction, series-resistor test, leakage checks) are aimed at circuit and leakage artifacts, and its use of "intrinsic" refers to the diode response without a transverse-field contribution and to spin–orbit coupling. [44] does not discuss the reference junction or interferometer interference as an alternative origin, because it has no interferometer.

## 6. Citation verdict

Supports in part. Per use: (a) p. 1, field-free diode: Supports (H = 0 diode reported, in a remanent state after demagnetization, in a similar but not identical device). (b) End Matter App. B, offset correction: Supports in kind (the same sources of offset are corrected, and a concrete subtraction procedure is described), but it is device-specific and the paper does not give its own offset value or how it was determined. (c) End Matter App. C, noncollinear EuS magnetization: [44] proposes this as the likely origin of the transverse exchange component, with a phenomenological model and without measuring the texture; it therefore supports the hedged "could arise" only as a hypothesis, not as an observation, and in v2 it rests on the other cited reference [43].

## 7. Consequence

No edits to the Phase 3 files were made in this task (instruction: write only the reference files). Suggested changes for Phase 3 and synthesis:
- E-07: the two citations give a hypothesis, not evidence of noncollinear magnetization in the paper's devices; [44] (v2) itself cites [43] for the rotation of magnetization at domain boundaries, so they are not two independent supports (see ref_43.md, which finds no measurement of noncollinearity there). A "cited without evidence" caveat is warranted; the hedge "could arise" in the paper is consistent with what [44] says.
- D-01: the cited procedure exists and matches in kind; the paper should state the offset values and how they were obtained for its own device, because [44]'s own checks show that a series resistance of 1 MΩ can produce an apparent efficiency of several percent (−7%, against the paper's −21%), and [44] bounds this effect for its own circuit only. [44]'s offset of 175 pA is about 3% of a 6.5 nA switching current, so an uncorrected or mis-estimated offset of that size shifts η by about 3 percentage points (my arithmetic from the numbers in the paper and in [44]).
- D-03: [44] supports the existence of a field-free diode in a related device, but only after a prescribed demagnetization history; the paper does not state the field history of its zero-field measurement in the passages read.

Citation id in the citations table: C-005

## Sources opened

### C-005
- Full reference: S. Telkamp, J. Zhao, S. Vaitiekėnas, "Voltage-tunable Josephson diode at zero applied field" (v2 of "Voltage-tunable field-free Josephson diode"), arXiv:2508.12056v2 [cond-mat.mes-hall], 12 pp., 23 Nov 2026 (cited by the paper as arXiv:2508.12056 (2025)); journal reference on the arXiv record: Phys. Rev. B 114, 305305 (2026).
- Identifier: arXiv:2508.12056; doi:10.1103/gkfb-1kbw (as given on the arXiv record)
- URL read: https://arxiv.org/pdf/2508.12056 (served v2)
- Access level: full_text
- Status: confirmed (supports the statements it is used for in this file: the offset-correction procedure and the proposal of an off-axis exchange component in the multidomain regime)
- Supporting quotation: "All dc current and voltage measurements were numerically corrected for systematic offsets introduced by the current source, I–V transamplifier, and voltage preamplifier." (Appendix C)

### C-141
- Full reference: S. Telkamp, J. Zhao, S. Vaitiekėnas, "Voltage-tunable field-free Josephson diode", arXiv:2508.12056v1 [cond-mat.mes-hall], 9 pp., 16 Aug 2025.
- Identifier: arXiv:2508.12056v1
- URL read: https://arxiv.org/pdf/2508.12056v1
- Access level: full_text
- Status: confirmed (same procedure and same status of the noncollinearity proposal as in v2; carries the title the paper cites)
- Supporting quotation: "We emphasize that this interpretation is phenomenological, and dedicated modeling is needed to verify the microscopic origin of the effect."

### C-142
- Full reference: arXiv listing for S. Telkamp, J. Zhao, S. Vaitiekėnas, arXiv:2508.12056 (v1 16 Aug 2025; v2 23 Nov 2026), cond-mat.mes-hall.
- Identifier: arXiv:2508.12056
- URL read: https://arxiv.org/abs/2508.12056
- Access level: abstract (record page)
- Status: confirmed (used only for the version history, the current title and the journal reference)
- Supporting quotation: "The effect persists at zero applied magnetic field in a remanent magnetization state following a controlled demagnetization procedure."
