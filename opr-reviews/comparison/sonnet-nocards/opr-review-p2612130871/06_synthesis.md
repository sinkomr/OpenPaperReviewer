# Review of "Octupole-driven anomalous Nernst terahertz emission from antiferromagnetic Mn3Ga films"

| | |
|---|---|
| Paper | arXiv:2612.13087v1 |
| Notices on the paper | none found (arXiv landing page and API record opened 2026-12-14; no ancillary files) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique cards removed for an ablation test |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: 15 of 18 outside sources were opened (4 in full text, 11 at abstract level) and 3 were confirmed by bibliographic record only and are marked unverified; no statement in this review that carries a Critical severity or a Contradicted verdict rests on an unverified source (there are none of either).

## 1. Summary

The paper reports terahertz emission from a 30 nm epitaxial Mn2.86Ga film (kagome planes on edge) and attributes it to a bulk anomalous Nernst current set by the magnetic octupole. The observations themselves are well supported: the emission is odd in field, independent of pump polarization and polarity-preserving when the sample is flipped, shows a hysteresis loop with zero-field remanence at 10 K for a field in the kagome plane, a linear non-hysteretic response for a field along c, a rotation pattern that follows the crystal, and survives to 300 K at 7 T. The interpretations that carry the title are only partly established. The sample-flip test cannot separate an anomalous Nernst current from dipole emission by ultrafast demagnetization (the paper's own benchmark says so), the neglect of the dipole term rests on citations to ferromagnets, the angular dependence does not separate the octupole from the weak net moment locked to it, the zero-field pattern includes a crystal-locked non-magnetic term of similar size, and the magnetic state of the film at 10 K is not measured. No claim is contradicted and none is Critical; nine claims are Major.

**In plain language.** The authors shine ultrashort laser pulses on a thin magnetic film and detect the terahertz radiation it gives off. The radiation flips when the magnetic field flips and shows a memory effect when the field is switched off, so it clearly depends on the film's magnetic order. What is not yet shown is which of several possible physical mechanisms makes it, and whether it reads out the antiferromagnet's hidden octupole order or the tiny net magnetization that always accompanies it. A few additional measurements would decide this.

## 2. What the paper establishes

- The film and setup are as described, and a bare-substrate control shows that the cryostat windows give only a small background (A-01, A-03, A-04). The out-of-plane kagome orientation follows from the diffraction pattern (A-02, in part).
- The emission is odd in magnetic field (B-02), independent of pump polarization in the sense that it excludes helicity-dependent photon drag and polarization-dependent nonlinear terms (B-01, in part), and keeps its polarity when the pump side is switched (B-03). The flip invariance argues against a spin-current plus inverse spin Hall origin (B-04). The zero-field signal has two remanent branches of opposite sign and so is not an ordinary Lorentz-force effect (B-06). Eq. (1) is the standard symmetry form (B-08).
- At 10 K with the field in the kagome plane the field-odd emission follows a hysteresis loop with remanence of about 33 to 34% of the 7 T value and a coercive field near 0.4 T (C-01, C-02). With the field along c the response is linear through the origin, without hysteresis, with a different waveform delayed by 0.8 ps (C-05). The field-even part is flat in field and orientation dependent (C-07).
- At 7 T the angular pattern folds to a 180 degree period (D-02). The emission persists to 300 K at 7 T, falling to about 24% (easy plane) and 17% (hard axis) of the 10 K value (E-01, E-02), a smaller fall than the order of magnitude reported for heavy metals in the authors' related preprint (E-03).
- Methods done well: the bare-substrate control, the full set of raw waveforms for the key conditions, the explicit field-odd and field-even decomposition by formula, and numbers that recompute from the figures within the precision of reading them (Topics 4, 5 and 7 of `05_methods.md`).

## 3. Main problems

### 3.1 Critical

None. No claim is Contradicted, and for each headline claim a narrower form stands.

### 3.2 Major

**3.2.1 The mechanism is not separated from dipole emission (B-09, B-07, F-05).** The abstract states that three symmetries "identify" a bulk anomalous Nernst current. Polarization independence, field reversal and polarity preservation on flipping are also properties of magnetic-dipole radiation from ultrafast demagnetization of a net moment. The paper's own benchmark [35] (full text read) states that flipping the sample "is insufficient to distinguish" the anomalous Nernst effect from demagnetization and the anomalous Hall effect, and identifies reversing the pump direction at fixed sample orientation as the fingerprint. That test was not done. The dipole term is dismissed (B-07, Unsupported) by citing papers on Ni and Fe films and a "tiny net magnetization" for which no measurement on these films is given; the cited Mn3Ga literature reports a weak moment of about 0.05 muB per f.u. at another composition, and a low-temperature distortion with increased spontaneous magnetization [C-011, C-002]. A reported dipole component in single-layer Mn3Sn [C-009] is a precedent. What would resolve it: the pump-direction reversal of [35], a fluence and a thickness series, and magnetometry of the film.

**3.2.2 Octupole versus the locked weak moment, and the zero-field pattern (D-05, D-01, D-06, F-04).** The argument that the radiation is controlled by the octupole "rather than net magnetization" assumes that a net moment would follow the field, as in a ferromagnet. In the Mn3X family the weak moment is bound to the octupolar texture, so a crystal-locked moment has the same symmetry as the octupole in Eq. (1): the 360 degree zero-field pattern, the 180 degree fold at 7 T and the large Ex component are expected for both. The data show control by a crystal-locked in-plane order, not a choice between its two components. In addition the zero-field pattern (Fig. 3a) is built from raw amplitudes that contain a field-even, crystal-locked term the paper puts at a size comparable to the remanent signal, and the preparation of the remanent state is not given. The "readout" claim rests on 10 K data. What would resolve it: both remanent states at each angle and their difference, and a comparison of the emission with the measured net moment as temperature or composition varies.

**3.2.3 The magnetic state of the film is not measured (A-05, C-06).** The 10 K state is assumed to be the antichiral octupolar state, and the linear hard-axis response is assigned to canting-induced Berry curvature. No magnetometry, Hall or Nernst data are shown. The authors' related preprint [43] (full text read) finds a composition-dependent low-temperature instability in Mn3-xGa, with ferromagnetic-like behaviour below Td for Mn-rich samples; this film (x = 0.14) is outside the range it studies. The field-linear, non-hysteretic hard-axis response is also what an ordinary photo-Nernst term in a metal film would give [C-003]. What would resolve it: M(T, H) and a dc Hall or Nernst loop of the same film at 10 K, and a nonmagnetic reference film of the same stack.

## 4. Minor and cosmetic points

- A-02: in-plane epitaxy and single variant are not shown (theta-2theta only); the definition of φ = 0 and the crystal alignment are not stated.
- B-01: polarization independence does not exclude a polarization-independent second-order term; a fluence series would.
- B-05: the penetration depth cited is for polycrystalline Mn3Sn (22 nm); 30 nm is only 1.4 times that and no thickness series is shown.
- C-03, C-04: the loop is attributed to octupole switching and the rise above 2 T to domains without an independent magnetic loop.
- C-08, D-03, D-04: explanations for the field-even signal and for the minima in Fig. 3b are offered without a fit; Fig. 3b shows reference curves, not fits, and Ex deviates from the cos 2φ curve.
- E-04, E-05, E-06: the temperature-dependence explanations are untested; the 190 K kink is read by eye from one run; cited sources place distortions at 100 K and 170 K and at other compositions.
- F-03: the summary of [22] omits a superdiffusive spin-current part.
- Methods: all amplitudes are in arbitrary units, there are no error bars or repeats, one film and one fluence are used, and data are available only on request.
- Reference [31] (Surf. Sci.) is cited for the W cap rationale but concerns hydroxylation of MgO films.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

The reference records (44) all match the journal, year and first author. Opened in full: [35] (arXiv version), [43], [32], [37] (arXiv version). [35] supports the thick-film gradient argument but states that sample flipping alone cannot identify the anomalous Nernst effect (Supports in part). [43] supports the existence of a low-temperature distortion and composition dependence, with compositions and temperatures that differ from this film (Supports in part). [32] supports the window background and the order-of-magnitude fall in heavy metals (Supports). [37] gives a penetration depth of 22 nm for Mn3Sn (Supports in part). Abstract only: [27], [28], [38], [39], [22], [24], [42], [40], [41], [29], [25]; these were used at that level and could not settle points beyond their abstracts ([27] Could not access for the stated purposes). Record only, unverified: [26], [9], [33].

## 7. Methods

The methods are clearly described at the level of a letter and the control and decomposition practice is good (substrate control, raw traces, formula-defined odd and even parts). The principal gaps are the absence of any magnetic characterization of the film, the lack of the standard mechanism tests (pump-direction reversal, fluence, thickness), no calibration or uncertainties, an undefined "peak amplitude" and zero-field preparation in Fig. 3, incomplete structural characterization (no in-plane epitaxy), and data available only on request.

## 8. What would settle the open questions

Smallest set that would resolve the Major findings, most decisive first:
1. Reverse the pump direction at fixed sample orientation (benchmark [35]) and add a fluence and a thickness series (B-09, B-05, B-01).
2. Magnetometry (M(T, H)) and a dc Hall or anomalous Nernst loop on the same film at 10 K and 300 K (A-05, B-07, C-03, C-06, E-06).
3. The zero-field angular scan for both remanent states, and the field-odd difference (D-01, D-06).
4. A nonmagnetic reference film of the same stack at 7 T, to bound the ordinary Nernst term (C-06, C-04).
5. A comparison of the emission amplitude with the measured net moment across temperature or composition (D-05).
6. Phi-scan XRD for the in-plane epitaxial relation, and a second film (A-02, F-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-09: symmetries identify a bulk ANE current | established in part |
| C-01: hysteretic switching and zero-field remanent emission | established |
| C-06: hard-axis linear response from spin canting | established in part |
| D-05: octupole, not net magnetization, controls the emission | established in part |
| D-06: THz field tracks octupole, readout at zero field | established in part |
| E-01: emission persists to 300 K | established |
| F-04: octupole-driven emission not previously demonstrated | established in part |
| F-05: thermomagnetic THz generation and octupole readout | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 30 nm Mn2.86Ga film grown on MgO(110) | 1 | Supported | none | Medium |
| A-02 | XRD shows out-of-plane kagome planes | 1 | Partially Supported | Minor | Medium |
| A-03 | bare MgO gives only a small background | 1 | Supported | none | Medium |
| A-04 | spectrum limited by EO detection | 1 | Supported | none | Medium |
| A-05 | octupolar order retained to cryogenic temperature | 2 | Partially Supported | Major | Medium |
| B-01 | polarization insensitivity excludes rectification, PGE, photon drag | 2 | Partially Supported | Minor | Medium |
| B-02 | field reversal inverts the waveform | 1 | Supported | none | High |
| B-03 | polarity preserved on switching pump side | 1 | Supported | none | High |
| B-04 | flip invariance excludes interfacial spin-to-charge conversion | 2 | Supported | none | Medium |
| B-05 | 30 nm exceeds penetration depth, bulk gradient | 2 | Partially Supported | Minor | Medium |
| B-06 | 0 T signal excludes ordinary Nernst | 1 | Supported | none | High |
| B-07 | tiny net moment, dipole radiation negligible | 2 | Unsupported | Major | Medium |
| B-08 | Eq. (1) cross-product form | 1 | Supported | none | Medium |
| B-09 | symmetries identify a bulk ANE current | 2 | Partially Supported | Major | Medium |
| C-01 | hysteretic switching and zero-field remanent emission | 2 | Supported | none | Medium |
| C-02 | coercive field 0.4 T, remanence 34% | 1 | Supported | none | Medium |
| C-03 | 180 degree octupole switching by Zeeman coupling | 2 | Partially Supported | Minor | Medium |
| C-04 | continued rise above 2 T | 1 | Unsupported | Minor | Medium |
| C-05 | hard-axis linear, delayed, opposite-sign response | 1 | Supported | none | Medium |
| C-06 | hard-axis linear response from spin canting | 2 | Partially Supported | Major | Medium |
| C-07 | field-even component | 1 | Supported | none | Medium |
| C-08 | origin of crystal-locked signal | 1 | Unsupported | Minor | Medium |
| D-01 | zero-field 360 degree pattern rotates with crystal | 2 | Partially Supported | Major | Medium |
| D-02 | 180 degree periodicity at 7 T | 1 | Supported | none | Medium |
| D-03 | |cos φ| shape with V-shaped minima | 2 | Partially Supported | Minor | Medium |
| D-04 | why the minima differ | 1 | Unsupported | Minor | Medium |
| D-05 | octupole, not net magnetization, controls the emission | 2 | Partially Supported | Major | Medium |
| D-06 | THz field tracks octupole, readout at zero field | 2 | Partially Supported | Major | Medium |
| E-01 | emission persists to 300 K | 1 | Supported | none | Medium |
| E-02 | 24% and 16% retention | 1 | Supported | none | Medium |
| E-03 | smaller drop than heavy metals | 1 | Supported | none | High |
| E-04 | scattering and heat-capacity explanation | 2 | Unsupported | Minor | Medium |
| E-05 | kink near 190 K | 1 | Partially Supported | Minor | Medium |
| E-06 | kink from magnetoelastic distortion | 2 | Unsupported | Minor | Medium |
| F-01 | octupole, Berry curvature, negligible net magnetization | 1 | Supported | none | Medium |
| F-02 | Mn3Sn helical phase and Mn3Ga TN | 1 | Supported | none | Medium |
| F-03 | summary of prior THz work on Mn3X | 1 | Partially Supported | Minor | Medium |
| F-04 | octupole-driven emission not previously demonstrated | 2 | Partially Supported | Major | Low |
| F-05 | thermomagnetic THz generation and octupole readout | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Feng et al., Anomalous Nernst Effect Induced Terahertz Emission in a Single Ferromagnetic Film, Nano Lett. 23, 8171 (2023) (read as arXiv:2302.11134v2) | full_text | confirmed |
| C-002 | Song et al., Composition-controlled magnetoelastic instability and transport evolution in kagome antiferromagnet Mn3-xGa, arXiv:2604.00482 (2026) | full_text | confirmed |
| C-003 | Wang et al., Efficient photo-Nernst terahertz emission in single heavy-metal films, arXiv:2603.21924 (2026) | full_text | confirmed |
| C-004 | Matsuda et al., Ultrafast Dynamics of Intrinsic Anomalous Hall Effect in the Topological Antiferromagnet Mn3Sn, Phys. Rev. Lett. 130, 126302 (2023) (read as arXiv:2206.06627v2) | full_text | confirmed |
| C-005 | Liu et al., Transition from Anomalous Hall Effect to Topological Hall Effect in Hexagonal Non-Collinear Magnet Mn3Ga, Sci. Rep. 7, 515 (2017) | abstract | confirmed |
| C-006 | Song et al., Large Anomalous Hall Effect at Room Temperature in a Fermi-Level-Tuned Kagome Antiferromagnet, Adv. Funct. Mater. 34, 2316588 (2024) | abstract | confirmed |
| C-007 | Beaurepaire et al., Coherent terahertz emission from ferromagnetic films excited by femtosecond laser pulses, Appl. Phys. Lett. 84, 3465 (2004) | abstract | confirmed |
| C-008 | Lan et al., Unveiling of Terahertz Emission from Ultrafast Demagnetization and the Anomalous Hall Effect in a Single Ferromagnetic Film, Chin. Phys. Lett. 41, 044203 (2024) | abstract | confirmed |
| C-009 | Zhou et al., Orientation-dependent THz emission in non-collinear antiferromagnetic Mn3Sn and Mn3Sn-based heterostructures, Appl. Phys. Lett. 115, 182402 (2019) | abstract | confirmed |
| C-010 | Hamara et al., Ultrafast helicity-dependent photocurrents in Weyl Magnet Mn3Sn, Commun. Phys. 6, 320 (2023) | abstract | confirmed |
| C-011 | Niida et al., Magnetic Properties and Crystal Distortion of Hexagonal Mn3Ga, J. Phys. Soc. Jpn. 52, 1512 (1983) | abstract | confirmed |
| C-012 | Li et al., Field-linear anomalous Hall effect and Berry curvature induced by spin chirality in the kagome antiferromagnet Mn3Sn, Nat. Commun. 14, 1642 (2023) | abstract | confirmed |
| C-013 | Yordanov et al., Generation of Terahertz Radiation via the Transverse Thermoelectric Effect, Adv. Mater. 35, 2305622 (2023) | abstract | confirmed |
| C-014 | Raju et al., Anisotropic anomalous transport in the kagome-based topological antiferromagnetic Mn3Ga epitaxial thin films, Phys. Rev. Mater. 8, 014204 (2024) | abstract | confirmed |
| C-015 | Sung et al., Magnetic phase dependence of the anomalous Hall effect in Mn3Sn single crystals, Appl. Phys. Lett. 112, 132406 (2018) | abstract | confirmed |
| C-016 | Krén and Kádár, Neutron diffraction study of Mn3Ga, Solid State Commun. 8, 1653 (1970) | metadata | unverified |
| C-017 | Ikhlas et al., Large anomalous Nernst effect at room temperature in a chiral antiferromagnet, Nat. Phys. 13, 1085 (2017) | metadata | unverified |
| C-018 | Pettine et al., Ultrafast terahertz emission from emerging symmetry-broken materials, Light Sci. Appl. 12, 133 (2023) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists or is referred to. No ancillary files on arXiv.
- Full texts were read for four sources only ([35] and [37] as arXiv preprints). Eleven sources were used at abstract level; their full texts were not read, so points that turn on detail beyond an abstract (for example the size of the net moment in [27], the epitaxial relation in [29]) are not settled. Three records ([26], [9], [33]) were confirmed by bibliographic record only.
- The 44 reference records were looked up; the paper gives no titles, so title agreement was not an independent check.
- Values read from figures (remanence, retention, phases, amplitudes) are read at the resolution of 100 to 220 dpi renderings and are good to a few percent.
- The literature search for prior work on THz emission from Mn3X films was a limited keyword search of OpenAlex, not an exhaustive survey (F-04 confidence Low).
- The whole method was run in one agent. No sub-agent checked Phase 7, so the verification phase was not done in a fresh context.
