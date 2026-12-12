# Review of "Octupole-driven anomalous Nernst terahertz emission from antiferromagnetic Mn3Ga films"

| | |
|---|---|
| Paper | arXiv:2612.13087, v1 (8 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports THz emission from 30-nm epitaxial Mn3Ga films whose kagome planes stand normal to the substrate, and attributes it to an anomalous Nernst current driven by the magnetic octupole and the laser-induced temperature gradient. The observations hold: field-odd emission independent of pump polarization, preserved on sample flipping, hysteretic with zero-field remanence for an easy-plane field, linear for a hard-axis field, 180°-folded angular dependence at 7 T, and emission up to 300 K under field (B-01, B-05 to B-08, C-01, C-04, D-02, E-03). What is not established is the specific mechanism and the "octupole rather than net magnetization" distinction. The single most important reason is that the paper's symmetry set cannot separate bulk-gradient anomalous Nernst emission from ultrafast-demagnetization dipole radiation of the weak moment locked to the octupole: the cited method paper [C-001] states that sample flipping is "insufficient" for this and uses pump-direction reversal, which is not reported, and no magnetometry of this Mn-rich film is given (B-09, B-11, B-12, D-07).

**In plain language.** Shining very short laser pulses on a thin film of a special magnet (one whose atomic magnets almost cancel) makes it emit terahertz radiation, and the radiation flips when the magnet's state is flipped. That part is clearly shown. The authors say the light comes from a heat-driven current tied to a hidden "octupole" order. That is a reasonable explanation, but the tests shown cannot rule out a more ordinary one: a tiny leftover magnetization that quickly shrinks when the film is heated. One additional measurement (pumping the film from the other side without turning it over) and a magnetization measurement of the film would settle it.

## 2. What the paper establishes

- **THz emission from the Mn3Ga layer, tied to its switchable magnetic order** (B-01, B-02, B-07, B-10): Fig. 1c,f and Fig. 2a show a field-odd transient well above the substrate background, with a zero-field remanent part that cannot come from ordinary Nernst currents.
- **Optical artefacts and cap spin-to-charge conversion are excluded** (B-05, B-06, B-08): LP-angle and helicity scans (Fig. 1e) exclude optical rectification, photogalvanic and helicity-dependent currents; preserved polarity on flipping (Fig. 1f) excludes inverse spin Hall conversion in the W cap, consistent with [C-001].
- **Easy-plane hysteresis and remanence** (C-01, C-02): the loop in Fig. 2c gives about 0.4 T coercive field and about 34% remanence (both recomputed from the plot), as expected for field switching through the weak moment [C-003].
- **Distinct hard-axis response** (C-04): field-linear, non-hysteretic, opposite sign, delayed by 0.8 ps (Fig. 2b,d).
- **Field-even, crystal-locked signal** (C-07, C-08): its orientation dependence follows the mirror-symmetry argument.
- **Angular behaviour at 7 T** (D-02, D-03): 180° periodicity with abs(cos φ)-like Ey and V-shaped minima at 90°/270°, consistent with the order parameter flipping within the easy plane (expected within about 3° of 90° for a 0.4-T coercive field at 7 T).
- **Temperature dependence** (E-01 to E-04, E-06): emission at 300 K under 7 T, 24% and 16% of the 10-K peak-to-peak (recomputed), a smaller drop than in heavy-metal photo-Nernst emitters [C-007], and a kink near 190 K in the easy-plane curve.
- **Orientation** (A-02): the 2θ scan shows predominantly kagome-normal orientation, consistent with [C-005].
- Sound practice: the odd/even decomposition uses both sweep branches, raw waveforms are shown for every main result, and the polarization and helicity scans cover the needed range (Topics 1, 4).

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands at least in a narrower form.

### 3.2 Major

**M1. The anomalous Nernst mechanism is not singled out over demagnetization-driven emission (B-09, B-11, B-12, F-03).** The paper's symmetry tests (pump polarization, field reversal, sample flip; Fig. 1e,f) establish a magnetic, bulk-like response not dominated by cap ISHE. But ultrafast-demagnetization dipole radiation also reverses with field, is polarization independent, keeps its polarity on flipping, and shares the z × K geometry when the moment is locked to the octupole. The cited method source [C-001] says sample flipping is "insufficient to distinguish" ANE emission from these contributions and uses pump-direction reversal. The bulk-gradient regime is assumed from 30 nm exceeding the 22-nm penetration depth of Mn3Sn [C-002]; at about 1.4 penetration depths the film lies where, for Fe, [C-001] finds the bulk and interface gradients competing (thin below about 20 nm, thick above about 40 nm for a 17-nm penetration depth). Demagnetization is dismissed by citing a "tiny net magnetization" for other compositions; no magnetometry of this x = 0.14 film is shown, ab-axis Mn3Ga films carry moments several times bulk [C-005], and the authors' cited preprint reports ferromagnetic-like behaviour below Td in Mn-rich bulk Mn3-xGa [C-008]. *Would resolve it:* bidirectional-pump measurements at fixed sample orientation; M(H,T) of the same film; a thickness series.

**M2. "Controlled by the octupole rather than net magnetization" is not separated from the locked weak moment (D-07, D-06).** The angular data (Fig. 3) exclude a magnetization that follows the applied field, but the weak moment of Mn3X is parallel to the octupole, switches and rotates with it; only magnitude can tell them apart, and no magnitude comparison (reference emitter, film magnetization) is given. *Would resolve it:* as M1, plus an amplitude comparison with a ferromagnetic reference film of known moment.

**M3. The hard-axis linear signal is attributed to spin-canting Berry curvature without excluding ordinary contributions (C-05).** A field-linear, non-hysteretic field-odd signal is also expected from ordinary (Lorentz) photo-Nernst currents, which the authors' own preprint [C-007] shows are large and field linear in thin metal films, including W, at 10 K and 7 T, and from demagnetization of the field-induced moment. The 1-nm W cap, a cap-only control, and the flip test in this configuration are not addressed; the opposite sign and 0.8-ps delay are not derived from the proposed mechanism. The mechanism itself is established in bulk Mn3Sn [C-004], where it was identified by comparing magnitudes with the ordinary term. *Would resolve it:* cap-only film under identical conditions; flip and pump-reversal tests in the hard-axis configuration; dc Nernst/Hall on the film with field along c.

**M4. Zero-field orientation readout is mixed with the crystal-locked signal, and room-temperature zero-field readout is not shown (D-01, D-08).** At 0 T the raw Ex and Ey (Fig. 3a) include the crystal-locked field-even signal, which also rotates with the crystal with 360° period and is reported comparable to the 7-T field-odd signal at φ = 90° (Fig. 2d); the pattern is offset about 25-30° from the drawn octupole orientation; Ex and Ey amplitudes differ with no stated cross-calibration. The sign of the zero-field emission does read out the two remanent states at 10 K (Fig. 2c). All temperature data are at ±7 T. *Would resolve it:* 0-T azimuthal scans after +7 T and -7 T saturation, with difference and sum; zero-field remanent emission at 300 K.

**M5. The low-temperature premise is not shown for this composition (F-01).** The paper relies on Mn3Ga retaining its antichiral octupolar order at 10 K, citing a Mn-poor bulk crystal [C-006] and films of another composition [C-005]; its own cited preprint [C-008] reports suppression of the antiferromagnetic configuration below Td in Mn-rich bulk samples, and x = 0.14 is Mn-richer than any composition there. *Would resolve it:* M(T) and M(H) of the film.

## 4. Minor and cosmetic points

- B-03: field independence of the MgO background is asserted; only a 7-T trace is shown, and the bare substrate lacks the MgO/W cap.
- C-03: the continued rise of Eodd above 2 T is attributed to pinned domains plus a field-linear background without separating them; in bulk Mn3Sn the ANE is flat above coercivity [C-003].
- C-06: the 0.8-ps delay "suggests" slower canting-current dynamics; not testable as stated.
- C-09: origin of the crystal-locked signal (tilted grains or magnetoelastic distortion) untested.
- D-04: the explanation of unequal Ey minima at 7 T is not quantitatively consistent with the Eeven of Fig. 2d unless amplitudes are read at different delays (not stated).
- D-05: Ex at 7 T peaks about 35° from the switching angles rather than adjacent to them, as the simple flip model would predict; a canting term from the c-axis field component is not modelled.
- E-05: the temperature mechanism (reduced gradient on warming) is asserted; the authors' related modelling finds the gradient nearly constant in heavy-metal films [C-007].
- E-07: the 190-K kink is assigned to magnetoelastic distortion with no measurement on the film; the cited bulk study does not report a transition at 190 K for this composition [C-008].
- Reporting: no growth parameters, thickness calibration, φ scan, uncertainties, number of films, extraction delay for "peak amplitude", or Ex/Ey calibration (Topics 3-6). References [32] and [43] are listed without titles.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Nine references were read in full. Supporting their use: [9] Ikhlas 2017 (large octupole ANE, switching via tiny moment) [C-003]; [37] Matsuda 2023 (22-nm penetration depth) [C-002]; [29] Raju 2024 (kagome-normal Mn3Ga on MgO(110), AHE to 10 K) [C-005]; [32] Wang 2026 (window background, order-of-magnitude drop in heavy metals) [C-007]; [24] Hamara 2023 (helicity-dependent photocurrents in Mn3Sn) [C-009]. Supporting in part: [35] Feng 2023 supports the gradient regimes but places the bulk regime well above the penetration depth and states that flipping alone cannot identify ANE [C-001]; [40] Li 2023 establishes canting-induced Berry curvature in bulk Mn3Sn, separated from ordinary terms by magnitude, which the paper does not do [C-004]; [28] Song 2024 concerns Mn-poor Mn2.4Ga [C-006]; [43] Song 2026 concerns bulk ribbons with x ≥ 0.2, reports no 190-K transition and reports ferromagnetic-like low-T behaviour for Mn-rich samples [C-008]. All 44 reference records match their DOIs or arXiv ids; an erratum exists for [11]. Not read: [22], [23], [27], [33], [38], [39], [41], [42] and the remaining background references.

## 7. Methods

- Topic 1 (symmetry tests): exclusions sound; the pump-direction test that identifies ANE is missing.
- Topic 2 (controls): MgO substrate only, at one field; no cap-only or nonmagnetic film for ordinary photo-Nernst.
- Topic 3 (samples): orientation adequately shown; no magnetometry, growth parameters or thickness calibration on the film.
- Topic 4 (processing): odd/even decomposition sound; extraction delay unstated; 0-T angular and temperature series use raw signals that include the crystal-locked part.
- Topic 5 (calibration): Ex/Ey cross-calibration, φ zero and field history undisclosed.
- Topic 6 (statistics): no uncertainties; apparently one film.
- Topic 7 (availability): data on request.

## 8. What would settle the open questions

1. **Bidirectional-pump measurement** (pump from front and back at fixed sample orientation), in both field configurations (M1, M2, M3). Part of the smallest set that would resolve the Major findings.
2. **Magnetometry of the same film**: M(H) at 10 K and 300 K and M(T) (M1, M2, M5). Part of the smallest set.
3. **Cap-only control** (MgO/W on MgO(110)) at ±7 T, 10 K, both orientations (M3, C-03).
4. **Zero-field azimuthal scans after ±7 T saturation**, plotting difference and sum, and zero-field remanent emission at 300 K (M4).
5. A thickness series around 10-60 nm (M1).
6. Disclosure of the extraction delay for "peak amplitude", the Ex/Ey calibration and the field history (D-01, D-04).
7. dc Nernst and Hall of the film versus field orientation and temperature (C-05, E-05, E-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: out-of-plane kagome orientation from XRD | established |
| B-01: THz emission from single-layer epitaxial Mn3Ga films | established |
| B-12: symmetries identify a bulk anomalous Nernst current | established in part |
| C-01: easy-plane hysteresis, 0.4 T coercive field, 34% remanence | established |
| C-05: hard-axis linear response via spin canting | established in part |
| D-07: emission controlled by the octupole rather than net magnetization | established in part |
| D-08: contact-free readout of octupole orientation even at zero field | established in part |
| E-03: emission persists to 300 K under applied field | established |
| F-03: thermomagnetic THz generation and optical readout of octupolar states | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film growth and ICP composition | 1 | Supported | none | Medium |
| A-02 | Out-of-plane kagome orientation (XRD) | 1 | Supported | none | Medium |
| A-03 | THz emission set-up | 1 | Supported | none | High |
| A-04 | 30 nm exceeds penetration depth | 1 | Supported | none | Medium |
| B-01 | THz emission from single-layer Mn3Ga | 2 | Supported | none | High |
| B-02 | Pulse at 7 T, finite signal at 0 T | 1 | Supported | none | High |
| B-03 | MgO background weak and field independent | 1 | Partially Supported | Minor | Medium |
| B-04 | Spectrum 0.1-2.5 THz | 1 | Supported | none | High |
| B-05 | Pump-polarization insensitivity | 1 | Supported | none | High |
| B-06 | Excludes rectification, photogalvanic, helicity currents | 1 | Supported | none | Medium |
| B-07 | Field reversal inverts waveform | 1 | Supported | none | High |
| B-08 | Flip invariance excludes cap ISHE | 2 | Supported | none | High |
| B-09 | Bulk gradient fixed by pump direction | 2 | Unsupported | Major | Medium |
| B-10 | Zero-field emission excludes ordinary Nernst | 1 | Supported | none | High |
| B-11 | Demagnetization radiation negligible | 2 | Unsupported | Major | Medium |
| B-12 | Symmetries identify bulk ANE current | 2 | Partially Supported | Major | Medium |
| B-13 | Emission polarized orthogonal to gradient and octupole | 1 | Supported | none | High |
| C-01 | Hysteresis, 0.4 T, 34% remanence | 2 | Supported | none | High |
| C-02 | Switching via Zeeman coupling to weak moment | 1 | Supported | none | Medium |
| C-03 | High-field rise from pinned domains plus background | 2 | Unsupported | Minor | Medium |
| C-04 | Hard-axis waveform, sign, delay, linearity | 1 | Supported | none | High |
| C-05 | Hard-axis response from spin-canting Berry curvature | 2 | Partially Supported | Major | Medium |
| C-06 | Delay suggests slower canting dynamics | 2 | Unsupported | Minor | Medium |
| C-07 | Eeven field independent, orientation dependent | 1 | Supported | none | High |
| C-08 | Mirror symmetry and Eeven comparable to Eodd | 1 | Supported | none | Medium |
| C-09 | Origin of crystal-locked signal | 2 | Unsupported | Minor | Medium |
| D-01 | Zero-field 360° pattern from remanent octupole | 2 | Partially Supported | Major | Medium |
| D-02 | 7 T gives 180° periodicity | 1 | Supported | none | High |
| D-03 | Flip at 90°/270° gives abs(cos φ) Ey | 2 | Supported | none | Medium |
| D-04 | Unequal minima from Eeven sign change | 1 | Unsupported | Minor | Medium |
| D-05 | Skewed Ex with steep zero crossings | 2 | Partially Supported | Minor | Medium |
| D-06 | Distinguishes Mn3Ga from magnetization-driven emitters | 2 | Partially Supported | Minor | Medium |
| D-07 | Octupole rather than net magnetization | 2 | Partially Supported | Major | Medium |
| D-08 | Contact-free readout even at zero field | 2 | Partially Supported | Major | Medium |
| E-01 | Amplitude falls, polarity kept, echo constant | 1 | Supported | none | High |
| E-02 | 24% and 16% retained at 300 K | 1 | Supported | none | High |
| E-03 | Emission persists to 300 K under field | 1 | Supported | none | High |
| E-04 | Smaller drop than heavy-metal photo-Nernst | 1 | Supported | none | Medium |
| E-05 | Temperature mechanism (gradient, scattering) | 2 | Unsupported | Minor | Medium |
| E-06 | Kink near 190 K | 1 | Supported | none | Medium |
| E-07 | Kink from magnetoelastic distortion | 2 | Unsupported | Minor | Medium |
| F-01 | Mn3Ga retains octupolar order to low T | 1 | Partially Supported | Major | Medium |
| F-02 | Octupole-driven THz not yet demonstrated | 2 | Supported | none | Medium |
| F-03 | Thermomagnetic THz generation and octupole readout | 2 | Partially Supported | Major | Medium |

Counts: 26 Supported, 10 Partially Supported, 8 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Feng et al., Nano Lett. 23, 8171 (2023) [35] | full_text (arXiv) | confirmed |
| C-002 | Matsuda et al., PRL 130, 126302 (2023) [37] | full_text (arXiv) | confirmed |
| C-003 | Ikhlas et al., Nat. Phys. 13, 1085 (2017) [9] | full_text (arXiv) | confirmed |
| C-004 | Li et al., Nat. Commun. 14, 1642 (2023) [40] | full_text | confirmed |
| C-005 | Raju et al., Phys. Rev. Mater. 8, 014204 (2024) [29] | full_text (accepted manuscript) | confirmed |
| C-006 | Song et al., Adv. Funct. Mater. 34, 2316588 (2024) [28] | full_text (arXiv) | confirmed |
| C-007 | Wang et al., arXiv:2603.21924 (2026) [32] | full_text | confirmed |
| C-008 | Song et al., arXiv:2604.00482 (2026) [43] | full_text | confirmed |
| C-009 | Hamara et al., Commun. Phys. 6, 320 (2023) [24] | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists; none was missing.
- References of the paper not opened in this run: [22], [23], [27], [33], [38], [39], [41], [42] and the background references. Where the review mentions them, it reports only what the paper says they show, and no verdict rests on them; they are not among the review's own sources, all nine of which were opened and confirmed (citation verification: all).
- Values read from figures (amplitudes, angles, zero crossings) are from rendered PDF pages at 100-300 dpi and carry reading errors of a few percent and about ±5°.
- Five sources used are arXiv or accepted-manuscript versions of published papers; two ([32], [43]) are unrefereed preprints by authors overlapping with this paper.
- The review ran in a single agent; Phase 7 was not done in a fresh context.
- No author data were available; Q-4 and Q-5 (extraction delay, angular offset) could not be checked against raw data.
