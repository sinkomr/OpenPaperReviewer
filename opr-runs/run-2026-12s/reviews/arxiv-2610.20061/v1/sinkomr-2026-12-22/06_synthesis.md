# Review of "Transverse magneto-gyrotropy driven by spin-induced ferroaxiality"

| | |
|---|---|
| Paper | arXiv:2610.20061v1 |
| Notices on the paper | none found on the arXiv record |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports optical rotation, odd in an in-plane magnetic field and measured with light along the film normal, in a EuCd₂Sb₂ film. The core observation holds: the signal has a threefold (sin 3φ) dependence on field angle at 4 and 6 K, far above the plotted error bars (B-02, B-03), and the same film system shows the DC counterpart. The main limits are on interpretation: the novelty and "ferroaxial origin" statements are broader than the evidence, and the high-field rise has no angular control. The quantitative record also needs correction: the same quantity differs by about four times between panels and one spectrum's sign conflicts with its angle label.

**In plain language.** Light reflected from this magnet has its polarization twisted even though the magnet is pushed sideways to the light, and the twist repeats every 120° as the field turns. That part is convincing. How large the effect is, how it varies with temperature, and whether it is new or tells us something new about its cause are much less clear.

## 2. What the paper establishes

- The crystal is not ferroaxial by itself, and a uniform in-plane magnetization lowers its symmetry to one that allows an out-of-plane axial response (A-01, A-02; A-03 with a caveat about the canted state).
- A field-odd rotation from an in-plane field, about 0.19 mrad at 2.2 eV and 0.34 T, with threefold angular dependence, sign reversal between 90° and 150° and near-null at 0° (B-02, B-03, B-04). Antisymmetrizing in ±B was appropriate (B-01), and the same sign for two orthogonal polarizations argues against linear birefringence (B-10).
- The out-of-plane (polar) rotation is several times larger and differently shaped (C-04), and field direction sets the sign and size of the response (C-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The high-field rise lacks an angular control (C-01)

Fig. 3b rises from 1.0 mrad at 2 T to 2.1 mrad at 7 T, with no φ, photon energy, error bar or null-direction sweep. A field tilt is only a partial explanation: with the spins aligned in plane, a 5° tilt at 7 T gives an out-of-plane moment comparable to the polar case at 0.3 T, so it could add up to about 1 mrad to the level but only about 0.3 mrad to the rise (estimate from Fig. 3c and the saturation fields [C-001]). Field-linear terms from optics or substrate are not excluded. DC transport on the same film system does show a linear term above saturation [C-001, C-006], so the effect is plausible; φ-scans at high field would show it optically. The interpretation that follows (C-02, Minor) depends on this.

#### I-2: Priority of the effect (E-01)

The introduction says a time-reversal-odd rotation from magnetization transverse to the light has yet to be established. A December 2024 preprint reports normal-incidence Kerr rotation odd in in-plane magnetization in three other magnets, with threefold angular dependence in two of them [C-005], and the threefold in-plane anomalous Hall effect was reported in this same film system [C-001] by work the paper cites only in passing, for structure and technique. What can be new is the optical observation in EuCd₂Sb₂ and its ferroaxial framing.

#### I-3: "Ferroaxial origin" and "multiferroicity" go beyond the evidence (E-02, E-03)

The 120° period follows from the crystal symmetry and the field-odd character; the same dependence has been described through orbital magnetization, Weyl-point splitting [C-001] or magnetization multipoles [C-005]. Nothing distinguishes a ferroaxial moment from these. The state is induced by the field in an antiferromagnet, with nothing spontaneous or switchable shown, so "multiferroicity" is not demonstrated. A supported wording is: a field-induced, ferroaxial-symmetry state with an odd-in-field optical rotation.

## 4. Minor and cosmetic points

Fix first (data presentation; no conclusion depends on them):

- B-07: Fig. 2f gives 0.85 mrad at about 4 K and 0.34 T; Figs. 2b, 2c and 3a give 0.19 mrad. Fig. 2f states no photon energy, angle or definition.
- B-11: Fig. 3a, labelled φ = 90°, has the sign of the 150° spectrum of Fig. 2b.
- B-06: the signal is still 0.27 mrad at 8 K, above TN ≈ 7.4 K, so "abruptly disappears above TN" overstates a steep fall.
- C-05: Fig. 3d assumes isotropic susceptibility, gives no formula, and the films are reported to saturate at 3.5 T out of plane and 1.8 T in plane [C-001]; read it as a qualitative illustration.
- D-01: in Fig. 4 the central features rotate and reverse roughly as stated, but kz and the plot frame are not given (the mirror lines match a frame offset by 60° from [100]), and a weak outer background is odd under k → −k, which inversion forbids at kz = 0 (image analysis of the printed maps).

Others:

- A-03: the canted antiferromagnetic state at 0.34 T is not treated in the symmetry argument.
- B-05: Fig. 1f draws +θK at φ = 90°; the data in Figs. 2b, 2c are negative there.
- B-08: magnetization in Fig. 2f at 20-40 K is about 4-5 times the Curie-Weiss value for Eu²⁺ [C-004].
- B-09: "quantitatively coincides" is agreement within noise; Fig. 3a has no error bars.
- C-02, C-03: out-of-plane and orbital magnetization are inferred, not measured.
- C-06: the polar-angle form of Fig. 3d is assumed.
- D-02, D-03: cannot be evaluated without Supplementary Fig. 4.
- D-04: static curvature does not predict photon-energy dependence; text cites Fig. 3b for 3c.
- D-05: PBE is cited to the wrong paper; the PBE paper is Phys. Rev. Lett. 77, 3865 [C-007].
- E-04, E-05: quantum-geometry control rests on calculation; the collective-mode outlook is speculation.
- Fig. 2b has an empty white box; "Tempearture" (Fig. 2f); "mononchromator"; reference 19 has a correction on record whose content was not read.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Ref. 20 supports the structural statements but its in-plane Hall result, the closest prior work, is not discussed. Ref. 18 supports magnetically induced ferroaxiality in part (spontaneous, time-reversal-even cases). Refs. 17 and 21 support their use. Ref. 19 could not be checked beyond its abstract.

## 7. Methods

Antisymmetrization and the rotating-field scan are sound and isolate a threefold signal. Gaps: no high-field angular control; undefined error bars; inconsistent amplitudes; no magnetometry, domain or film characterization; map settings for the calculation unstated; supplement absent.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. φ-scans at several fields up to 7 T.
2. Photon energy, angle, definition and raw data for Figs. 2f, 3a and 3b.
3. A dense temperature sweep through TN.
4. M(B) along both axes and oblique-field rotation data.
5. kz-specified, symmetry-checked maps and σxy(ω).
6. The supplementary figures.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: rotation from transverse magnetization | established |
| B-03: 120° periodicity | established |
| C-07: vectorial control by field direction | established |
| E-01: not previously demonstrated | established in part |
| E-02: reveals ferroaxial origin | established in part |
| E-03: novel multiferroicity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Parent structure is not ferroaxial | 1 | Supported | none | High |
| A-02 | Ferroaxial order preserves I and T | 1 | Supported | none | Medium |
| A-03 | In-plane field lowers symmetry to 2'/m' | 2 | Partially Supported | Minor | High |
| A-04 | Magnetic ground state | 1 | Supported | none | High |
| B-01 | Antisymmetrization procedure | 1 | Supported | none | High |
| B-02 | Gyrotropic response from in-plane field | 2 | Supported | none | High |
| B-03 | 120° periodicity | 2 | Supported | none | High |
| B-04 | Sign reversal and null in the spectra | 2 | Supported | none | High |
| B-05 | Agreement with Fig. 1f | 1 | Partially Supported | Minor | High |
| B-06 | Disappearance above TN | 2 | Partially Supported | Minor | High |
| B-07 | Temperature dependence values | 2 | Contradicted | Minor | High |
| B-08 | Magnetization values | 1 | Contradicted | Minor | Medium |
| B-09 | Polarization independence | 1 | Partially Supported | Minor | High |
| B-10 | Off-diagonal origin | 2 | Supported | none | Medium |
| B-11 | Fig. 3a configuration label | 1 | Contradicted | Minor | High |
| C-01 | Rotation grows above saturation | 2 | Partially Supported | Major | Medium |
| C-02 | Probe of effective out-of-plane magnetization | 2 | Partially Supported | Minor | Medium |
| C-03 | Orbital origin | 3 | Unsupported | Minor | Medium |
| C-04 | Out-of-plane rotation is larger and spectrally different | 1 | Supported | none | High |
| C-05 | Reconstruction assuming isotropic susceptibility | 2 | Partially Supported | Minor | Medium |
| C-06 | 120° modulation over the sphere | 2 | Partially Supported | Minor | Medium |
| C-07 | Vectorial control | 2 | Supported | none | High |
| D-01 | Calculated maps reflect the ferroaxial symmetry | 2 | Partially Supported | Minor | Medium |
| D-02 | Integrated curvature and sign | 2 | Cannot Evaluate | Minor | High |
| D-03 | Qualitative agreement with experiment | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | Spectral differences from curvature | 2 | Unsupported | Minor | High |
| D-05 | Functional citation | 1 | Partially Supported | Cosmetic | High |
| E-01 | Priority of the effect | 3 | Partially Supported | Major | Medium |
| E-02 | Ferroaxial origin | 3 | Partially Supported | Major | Medium |
| E-03 | Novel multiferroicity | 3 | Partially Supported | Major | Medium |
| E-04 | Controllable order and quantum geometry | 3 | Partially Supported | Minor | Medium |
| E-05 | Outlook: electromagnon-like modes | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nakamura, A. et al., Observation of in-plane anomalous Hall effect associated with orbital magnetization, arXiv:2405.16722v1 (2024); published as Phys. Rev. Lett. 133, 236602 (2024) | full_text | confirmed |
| C-002 | Watanabe, H. et al., Ferroaxial magnets: time-reversal-even mirror symmetry violation from spin order, arXiv:2603.12502 (2026) | abstract | confirmed |
| C-003 | Yang, J., Huang, F.-T. and Cheong, S.-W., Unlocking magnetic ferro-rotational functionalities, J. Phys.: Condens. Matter 37, 195801 (2025) | abstract | confirmed |
| C-004 | Soh, J.-R. et al., Magnetic and electronic structure of the layered rare-earth pnictide EuCd2Sb2, Phys. Rev. B 98, 064419 (2018) | full_text | confirmed |
| C-005 | Pan, H. et al., Orthogonal Geometry of Magneto-Optical Kerr Effect Enabled by Magnetization Multipole of Berry Curvature, arXiv:2412.09857 (2024; version 2, 2025, read) | full_text | confirmed |
| C-006 | Nakamura, A. et al., Magneto-cubic and magneto-linear dependence observed in an in-plane anomalous Hall magnet, arXiv:2507.21458v1 (2025) | full_text | confirmed |
| C-007 | Perdew, J. P., Burke, K. and Ernzerhof, M., Generalized Gradient Approximation Made Simple, Phys. Rev. Lett. 77, 3865 (1996) | abstract | confirmed |
| C-008 | Ohno, M. et al., Maximizing intrinsic anomalous Hall effect by controlling the Fermi level in simple Weyl semimetal films, Phys. Rev. B 105, L201101 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. 1-5 were not available.
- Sources read as preprints where noted; Ref. 19's correction and lattice parameters were not read; C-002, C-003, C-007, C-008 were read at abstract level or opening pages only.
- Values were read from figures; no raw data.
- The Fig. 4 symmetry test used the printed colour maps (red minus blue as a signed proxy).
- The literature search on priority was limited; other prior reports may exist.
