# Group A: Background, prior work and novelty premise

Citation ids (C-0nn) are defined in `citations.json` and listed in Appendix B of `06_synthesis.md`. Sources "not opened" are the paper's own references that were only record-checked.

### A-01: Octupole, time-reversal breaking, Berry curvature

**Check.** Cluster-multipole theory (ref. [3], abstract opened, C-016) states that certain antiferromagnetic structures induce the anomalous Hall effect "despite no net magnetization". Refs. [4]-[6] were not opened (record only), [6] abstract opened (C-019) concerns Mn3Sn/Ge. For Mn3Ga the net moment is small but not zero (C-006 reports up to 0.05 muB per formula unit), which fits "negligible" only loosely. The sentence is background and standard.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Neel temperature about 470 K

**Check.** Ref. [26] was not opened (record only, C-026). C-006 reports TN about 430 to 480 K for polycrystalline Mn3-xGa and 435 K for Mn2.4Ga crystals; C-004 reports 430 to 480 K increasing with Mn content; C-005 (abstract) reports a weak ferromagnetic component below 460 K. About 470 K lies in this range for Mn-rich compositions. TN of the film itself is not measured, but the claim is a literature value.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Octupolar order retained to cryogenic temperatures

**Claim (verbatim).** "can retain its antichiral octupolar order down to cryogenic temperatures [28, 29]" (p.1)

**Internal evidence.** Asserted. The paper shows no magnetometry, dc Hall or Nernst, or structural data on the film at low temperature. All 10 K results (Figs. 2, 3) assume this state.

**Literature.** C-006 (full text) shows, for Mn2.4Ga single crystals, a large anomalous Hall conductivity at 10 K (about 530 per ohm cm) and a weak in-plane moment of 0.002 to 0.05 muB per formula unit: order is retained at 10 K for that composition. C-012 (abstract only) is a thin-film transport study without low-temperature detail in the abstract. C-004 (full text, authors' later bulk study, x = 0.2 to 0.65) reports that Mn-rich compositions show a low-temperature instability: a symmetry-lowering structural transition (about 160 K at x = 0.2), a metamagnetic transition, a ferromagnetic-like state, negative magnetoresistance and a Hall sign reversal; it describes a final stage in which "below Td the antiferromagnetic spin configuration is completely suppressed, resulting in ferromagnetic-like behavior", reached by the Mn-richer samples (the Mn-poor samples only reach an intermediate metamagnetic stage). C-005 (abstract) reports a distortion near 170 K with a steep rise in spontaneous magnetization for a 71.4 at% Mn sample. The film (x = 0.14, about 74.1 at% Mn) is outside the composition range of C-004 (hexagonal phase about 70 to 73.6 at% Mn).

**Alternatives.** The 10 K film may be in a distorted, higher-net-moment state; nothing in the paper excludes it.

**Standard practice.** Characterize the film's magnetic state (P-28, P-29).

**Strongest reading.** Retention of the noncollinear order down to 10 K is established for Mn2.4Ga crystals (C-006), not for the 30 nm x = 0.14 film.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Growth paragraph, Fig. 1b only; C-006; C-004
- **Would settle it:** magnetometry and dc anomalous Hall and Nernst loops from 10 to 300 K on the same film, plus low-temperature diffraction.

### A-04: Epitaxy gives kagome planes normal to the substrate

**Check.** C-012 (abstract only) reports Mn3Ga epitaxial films "with controlled crystal orientation, accessing different orientation of Kagome planes". The substrate and orientation relation for MgO(110) could not be checked from the abstract. Consistent with the paper's own Fig. 1b.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: Characterization of prior Mn3X THz studies

**Claim (verbatim).** "previous THz emission studies on Mn3X have either relied on heavy-metal bilayers for spin-to-charge conversion [22, 23] or attributed room-temperature signals from single-layer Mn3Sn to ultrafast demagnetization of weak uncompensated moments [22] and helicity-dependent photondrag currents [24]." (p.1)

**Internal evidence.** Asserted with citations.

**Literature.** C-008 (abstract of [22]): "In the Mn3Sn film and Mn3Sn/Pt heterostructures, the THz emission originates from both magnetic-dipole and superdiffusive transient spin current"; the emission "can be controlled by the spin structure of Mn3Sn" and depends on kagome-plane orientation relative to the field. [22] therefore also reports spin-structure-controlled emission from a single Mn3Sn film and a spin-current contribution, not only demagnetization. C-009 (abstract of [24]) attributes emission from epitaxial Mn3Sn to photon drag, from analysis of pump polarization, field and orientation: matches. C-010 (abstract of [23]): Mn3Ga/Pt bilayers, ISHE; it also reports field-independent emission "arising from pulsed magnetizations through magnetic dipole transitions, observed exclusively in the AFM phase": consistent with "bilayer", and relevant to the demagnetization alternative.

**Alternatives.** None needed beyond the omission.

**Strongest reading.** [22] and [24] attributed single-layer Mn3Sn emission to magnetic-dipole radiation, superdiffusive spin current, and photon drag respectively; the paper's summary omits the superdiffusive-spin-current part and that [22] already reports spin-structure-dependent emission.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.1; C-008; C-009; C-010
- **Would settle it:** reading the full text of [22] (only the abstract was read).

### A-06: Novelty premise (headline)

**Claim (verbatim).** "Whether the magnetic octupole governing dc anomalous transport can directly drive THz emission in a standalone antiferromagnet has yet to be demonstrated." (p.1)

**Internal evidence.** Argued from [22]-[24] only; no survey is given.

**Literature.** Keyword searches of OpenAlex and arXiv in this run found no earlier report attributing single-layer antiferromagnet THz emission to an octupole-driven anomalous Nernst current (the searches are limited and a negative cannot be proven). C-008 and C-009 show earlier single-layer Mn3Sn emission studies tied to spin structure and orientation, with other mechanisms assigned. Related single-layer topological-magnet work (C-023, Co2MnGa, abstract) and Mn-Ga THz work (C-022, ferrimagnetic Mn3-xGa, abstract) are not cited.

**Alternatives.** Whether "directly drive" is demonstrated here is exactly what C-09 and E-05 leave open.

**Standard practice.** A priority statement needs a literature survey or a hedge ("to our knowledge").

**Strongest reading.** No earlier work found by this review reports octupole-driven ANE THz emission from a single-layer antiferromagnet; earlier work did report spin-structure-dependent single-layer Mn3Sn emission with other assigned mechanisms. Whether the present data demonstrate octupole-driven emission is only partly established (C-09, E-05).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p.1 introduction; C-008; C-009
- **Would settle it:** a systematic literature search, and the experiments listed under C-09.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (10 K state, used by D-03, E-05, F-07), A-05
- Registry changes made in this phase: none
