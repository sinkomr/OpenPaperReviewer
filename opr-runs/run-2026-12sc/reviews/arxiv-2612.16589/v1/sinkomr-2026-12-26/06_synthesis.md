# Review of "Josephson Solitonic Insulator in Tl2Ba2CuO6+δ"

| | |
|---|---|
| Paper | arXiv:2612.16589, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the c-axis resistance of FIB-shaped Tl2201 devices, in a field aligned with the CuO2 planes, rises on cooling below Tc to as much as about 20 times its value at Tc, and attributes this to the flow of Josephson vortices. The central observation holds: it appears in three devices, vanishes on a small tilt, and comes with oscillations whose period matches the device width. What needs narrowing is the surrounding interpretation. Zero resistance for in-plane current is stated without data, the quantitative conductivities rest on a pinning-free fit and an assumed anisotropy, and Josephson flux-flow resistance far above the normal-state value above Tc had already been measured in Bi2Sr2CaCu2O8+δ. The last, with the missing in-plane data, is the main reason the significance claim should be restated.

**In plain language.** In a certain magnetic field direction, this superconductor becomes much more resistive as it gets colder, instead of less. The measurements showing this are convincing, and the explanation using moving magnetic vortices is sensible. Some stronger statements about what kind of new state this is go further than the measurements.

## 2. What the paper establishes

- Below Tc, with the field along the planes, the c-axis resistance rises strongly on cooling and exceeds the normal-state resistance (B-01, B-04). The rise is also seen at fixed currents, and in the 28 K device a field along c provides a normal-state reference.
- The effect is confined to about ±0.2° in the one angle sweep shown, and a 1.5° tilt restores zero resistance (B-02, B-03). Using the tilted data on the same device as a control is a strong design choice.
- The dissipation is far above the Bardeen–Stephen estimate (B-10, E-04).
- Commensurability oscillations with a period of one flux quantum per two junctions, seen in static and pulsed fields to about 30 T (C-01, C-04, C-07).
- Damping by quasiparticle currents without normal cores, as established theory predicts (E-02), and in-plane phase coherence across the device width, shown by the oscillations (E-05).
- Vortex velocities are far below the Swihart velocity (C-05).
- The excess resistance is well explained by motion of Josephson vortices between the layers (E-01), with tilt-induced pinning as the standard picture for its disappearance (E-07).
- The maximum-of-V/I definition is stated, illustrated and conservative in sign (B-06, B-07). The supplement states the pinning and fit limitations openly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The in-plane zero-resistance state is not measured (E-06)

All aligned-field data use interlayer current. The statement that the system "remains a zero-resistance conductor for in-plane currents" (E-06, Unsupported) rests on a theoretical argument, that such a current could move the lattice only by forming Abrikosov-like cores, and the "superconductor and insulator … within a single system" conclusion rests on it. A four-probe in-plane measurement in the same aligned field would settle it. The oscillations do show in-plane phase coherence across the width (E-05), which is not the same as zero in-plane resistance.

#### I-2: Prior Josephson flux flow in BSCCO and the novelty framing (F-02, with F-01)

The paper says the insulating normal state of BSCCO precluded observing a vortex-driven enhancement. Its ref. 10 (Latyshev, Koshelev and Bulaevskii) reports flux-flow saturation resistance rising from 0.6 kΩ at 75 K to 11.2 kΩ at 4.2 K. From that paper's figures the reviewer estimates ρff ≈ 380 Ω cm at 4.2 K and 6 T against a normal-state ρc of about 20–30 Ω cm above Tc, roughly 13–20 times. The authors are right that the BSCCO normal state would also rise below Tc, so no clean like-temperature excess can be shown there (F-01, Partially Supported, Minor), and the demonstration against a metallic baseline in Tl2201 is a real advance. The claim of a state filling a conceptual gap (F-02) should be stated in those terms.

## 4. Minor and cosmetic points

- A-01: XRD and STEM results for these structures are asserted; fig. S1 shows only an oxygen map of another device without a scale.
- A-02 (Contradicted): the text says ρc matches previous bulk data, while ref. 7 reports cryo-FIB values about 2.9 times larger than all earlier bulk reports.
- A-04: ρc/ρab = 2800–4000 does not describe the 85 K device, whose Fig. 2D data imply about 8×10³–1.5×10⁴ above Tc.
- A-05: γ ≈ 110 is taken from the literature, with λc values from 12 to 20 µm available.
- A-06: ref. 56 gives γ > 50, not 50–70.
- B-05: the factor of three compares B∥a with B∥c; a like-orientation estimate gives about two.
- B-08: the fall of V/I with current is partly heating.
- B-09: the doping trend rests on three devices of different widths.
- C-02 (Unsupported): integer-flux minima are not fixed independently; the fitted effective width sets the phase. On the drawn top axis the digitised minima fall at integers; that axis corresponds to w ≈ 5.24 µm with s = 11.6 Å (with w = 5.27 µm they would fall near n + 0.26, probably a rounding of s).
- C-06: the response is not shown to be linear.
- D-01, D-03: saturation and σc are extrapolations of a pinning-free model.
- D-02 (Contradicted): σab is not constant; Fig. 2D shows a fall by about 2.5 from 50 K to 2 K.
- D-04: σab follows from the fit as γ⁴Bσ²σc, so the ratio 4×10⁵ carries an unquoted γ uncertainty: the reviewer estimates about 8×10⁴ at γ = 70 and 7×10⁵ at γ = 125, and about 2×10⁴ at γ = 50. Direct λc measurements support γ ≈ 100–120; the supplement's "about 12%" refers to Bσ, not σab.
- E-03: low-temperature saturation is visible only in the 85 K device.
- F-01: BSCCO's insulating normal state obscures a like-temperature comparison but did not prevent measuring a large flux-flow resistance (I-2).
- C-05 (note): ε ≈ 12 is cited to ref. 35, whose arXiv text does not state it; ref. 31 gives 11.3 ± 0.5.

## 6. References

- Ref. 7 supports the fabrication method and, in part, the anisotropy; it contradicts the statement of agreement with bulk ρc, reporting values about 2.9 times above a bulk set that includes refs. 4, 13 and 14.
- Ref. 10 supports the extraction method and, only in part, the statement that BSCCO precluded observing the enhancement.
- Refs. 27 and 11 support their uses.
- Refs. 56, 31 and 35 support their uses in part.
- Ref. 32 (λab) was not opened.

## 7. Methods

Device geometry is well defined and the tilted-field control is strong (Topics 1, 2). The V/I definition is disclosed and the main result survives at fixed currents, though heating is not separated (Topic 3). The Eq. 1 analysis is the weakest part: pinning, range of fields, γ, and no independent check of σ (Topic 4). The oscillation period is a good geometric test; its phase is not (Topic 5). One device per doping, few uncertainties, and data not yet deposited (Topic 6).

## 8. What would settle the open questions

1. In-plane-current resistance in the same aligned field (I-1).
2. A stated comparison with BSCCO flux-flow values (I-2).
3. γ measured on the measured devices, or derived quantities quoted over a stated γ range (D-04).
4. Independent σc and σab, and data to higher fields with a pinning term in the fit (D-01, E-02).
5. Devices of different widths and replicates; pulsed I–V for heating.

No Critical finding was made, so no minimal set for Critical findings is marked.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: resistance rises on cooling, up to 20× | established |
| B-02: only within 0.2° of the planes | established |
| B-04: superconducting state more resistive than normal | established |
| E-01: caused by moving core-less Josephson vortices | established |
| E-02: damped only by the few surviving quasiparticles | established |
| E-05: phase coherent within the planes | established |
| F-02: fills a conceptual gap | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | FIB processing leaves crystal quality unaltered | 2 | Partially Supported | Minor | Medium |
| A-02 | ρc agrees with previous bulk data | 1 | Contradicted | Minor | Medium |
| A-03 | Interlayer transport of the normal state is metallic | 1 | Supported | — | High |
| A-04 | Anisotropy ρc/ρab | 1 | Partially Supported | Minor | Medium |
| A-05 | Superconducting anisotropy and Josephson length | 2 | Partially Supported | Minor | Medium |
| A-06 | Torque and infrared give γ ≈ 50–70 | 1 | Partially Supported | Minor | High |
| B-01 | Resistance rises on cooling below Tc, up to 20× | 3 | Supported | — | High |
| B-02 | Effect confined to 0.2° of the planes | 2 | Supported | — | Medium |
| B-03 | Tilted field: ordinary broadening, zero resistance retained | 1 | Supported | — | High |
| B-04 | Superconducting state more resistive than the normal state | 3 | Supported | — | High |
| B-05 | Factor of three in Od28K | 2 | Partially Supported | Minor | Medium |
| B-06 | Maximum of V/I as a conservative flux-flow resistance | 2 | Supported | — | Medium |
| B-07 | Values are lower bounds against self-heating | 1 | Supported | — | High |
| B-08 | Weakening the order parameter reduces resistance | 2 | Partially Supported | Minor | Medium |
| B-09 | Doping dependence of the excess resistance | 2 | Partially Supported | Minor | Medium |
| B-10 | Dissipation far beyond Bardeen–Stephen flux flow | 1 | Supported | — | High |
| C-01 | Oscillation period corresponds to one flux quantum per double layer | 2 | Supported | — | High |
| C-02 | Minima at integer flux | 2 | Unsupported | Minor | Medium |
| C-03 | Oscillation amplitude above three times room-temperature resistance | 1 | Supported | — | Low |
| C-04 | Oscillations persist to 30 T | 1 | Supported | — | High |
| C-05 | Vortex velocities far below the Swihart velocity | 1 | Supported | — | High |
| C-06 | Linear viscous response | 2 | Partially Supported | Minor | Medium |
| C-07 | Edge barrier causes the oscillating critical current | 1 | Supported | — | Medium |
| D-01 | ρ(B) follows Eq. 1 with half saturation at 18 T | 2 | Partially Supported | Minor | Medium |
| D-02 | σab unchanged on cooling | 2 | Contradicted | Minor | Medium |
| D-03 | σc falls to 0.07 (Ω cm)⁻¹ | 2 | Partially Supported | Minor | Medium |
| D-04 | Anisotropy of dissipation reaches 4×10⁵ | 2 | Partially Supported | Minor | Medium |
| E-01 | Dissipation from moving core-less Josephson vortices | 2 | Supported | — | Medium |
| E-02 | Damping only by the few surviving quasiparticles | 2 | Supported | — | Medium |
| E-03 | Freeze-out gives the temperature dependence and low-T saturation | 2 | Partially Supported | Minor | Medium |
| E-04 | Josephson vortices far more mobile than core-bearing ones | 2 | Supported | — | Medium |
| E-05 | Phase coherent within the planes while dissipating | 3 | Supported | — | Medium |
| E-06 | Zero resistance for in-plane currents | 2 | Unsupported | Major | Medium |
| E-07 | Tilt creates pancake vortices that pin | 1 | Supported | — | Medium |
| F-01 | BSCCO background precludes seeing the enhancement | 2 | Partially Supported | Minor | Medium |
| F-02 | A new state filling a conceptual gap | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Latyshev et al. 2003 | full text (arXiv) | confirmed |
| C-002 | Koshelev 2000 | full text (arXiv) | confirmed |
| C-003 | Ooi et al. 2002 | full text (arXiv) | confirmed |
| C-004 | Koshelev 2002 | abstract | confirmed |
| C-005 | Maiti et al. 2026 | full text (arXiv v1) | confirmed |
| C-006 | Bergemann et al. 1998 | full text (arXiv) | confirmed |
| C-007 | Tsvetkov et al. 1998 | full text (arXiv) | confirmed |
| C-008 | Katz et al. 2000 | full text (arXiv) | confirmed |
| C-009 | Moler et al. 1998 | abstract | confirmed |
| C-010 | Broun et al. 1997 | abstract | confirmed |
| C-011 | Watanabe et al. 1997 | abstract | confirmed |
| C-012 | Wang and Hermann 2000 (ref. 32) | none | unverified |
| C-013 | Hussey et al. 2003 (ref. 4) | metadata | unverified |
| C-014 | Hermann et al. 1993 (ref. 13) | none | unverified |
| C-015 | Ma et al. 2007 (ref. 14) | metadata | unverified |
| C-016 | Blatter et al. 1994 (ref. 22) | metadata | unverified |
| C-017 | Koshelev 1993 (ref. 25) | metadata | unverified |
| C-018 | Özcan et al. 2006 (ref. 58) | metadata | unverified |

## Appendix C: Limits of this review

- Values from plots were read or digitised from the embedded figure rasters (about 200 dpi); no source data are available.
- Published versions of the arXiv sources read were not opened; ref. 7 was read as arXiv v1.
- Ref. 32 (λab = 168 nm, which enters γ and so σab), refs. 4, 13, 14, 22, 25, 58 and the other paper references not in Appendix B were not opened or were only checked bibliographically; statements leaning on them are unverified.
- The checklist benchmark cards' own sources were not used.
- The BSCCO ratio and the γ-scaled conductivities are reviewer estimates. The Phase 7 check was made by a separate agent; no human has checked the review.
