# Review of "Emergence of Bogoliubov Fermi Surfaces in hybrid Al/InAs heterostructures"

| | |
|---|---|
| Paper | arXiv:2608.06553, v2 |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2608.06553v2) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures, with microwave resonators on an Al/InAs hybrid, how the superfluid stiffness changes with an in-plane field, and reads the result as Bogoliubov Fermi surfaces from combined Zeeman and orbital effects. The measurement holds: an abrupt, strongly direction-dependent drop of frequency and quality factor that Al-only devices do not show, qualitatively consistent with field-induced gapless superconductivity. The stronger statements do not hold as written. The model curves are rescaled separately for the two field directions, so the size of the anisotropy is fitted and not predicted; Zeeman-only, orbital-only and combined curves are nearly indistinguishable; the disorder explanation of the missing factor of two to four is not supported by the work cited for it; and earlier Al–InAs resonator work had already reported the same phenomenon. The most important point: the data support the qualitative picture, not a quantitative or mechanism-specific one.

**In plain language.** A magnetic field weakens the superconductor much more when it points across a narrow wire than along it. That part is clearly measured. It fits the idea that some electrons stop being paired in certain directions. The experiment does not show which of two physical causes is responsible, and the theory does not reproduce how large the effect is without an adjustable factor.

## 2. What the paper establishes

- Kinetic-inductance resonators track the field dependence of the stiffness of the wire (A-01, A-02); the inductances in Table S1 reproduce the frequencies.
- Vortices in the inductor are an unlikely cause (A-04, A-05), and Al-only devices show only a small smooth shift (A-06, A-09).
- The frequency response is strongly anisotropic, with a small turn-back that is clear in the 0° device and marginal in the 45° device (B-01), and the angle sweeps show the largest suppression for field across the wire (B-03).
- The behaviour is consistent with Bogoliubov Fermi surfaces, or their disordered gapless counterpart (E-01), and microwave stiffness is a sensitive probe of it (E-06).
- The clean-limit model facts check out: banana-shaped surfaces (C-01), sign change of the 2DEG curvature (C-02), two drops in the combined model (C-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The comparison with theory does not fix the size of the anisotropy or the mechanism (D-01, D-02)

Parallel and perpendicular curves are scaled separately, with γ⊥ = 4γ∥ in the SI; the data anisotropy exceeds the clean prediction by about 4 (0° device) and 2 (45° device). The three scenarios overlap in Fig. 4, and p.7 says the combined one fits "similar"ly. So "most accurately described by a combination" is not shown. What would resolve it: one common scale, residuals for all three, and a regime where they differ.

#### I-2: "Excellent quantitative agreement" and the 45° average rule fail at 45° (D-03, D-08)

In Fig. 4(a) at 0.15 T the 45°/135° data are at −2.35 % while the model, which equals the average of the parallel and perpendicular values, is at −1.45 %; the data average is −1.4 %. The data step near 0.11 T. In Fig. 4(b) the gap is −2.4 against −2.0 %. Repeat sweeps through 0.11 T, and residuals, would settle it.

#### I-3: Disorder is missing from the model and then invoked without support (C-05, D-07)

With the mobility reported for Al-covered InAs in the cyclotron-resonance work the paper cites (C-003), ħ/τ ≈ 1.8 meV, about 23 times Δ0 = 0.08 meV (a calculation; the mobility of this wafer is not given). The calculations are clean-limit. The excess anisotropy is then attributed to directional scattering "as recently established" in Ref. [29]; that work (C-002) shows disorder smoothing and shifting the drop, and in its Fig. 2 the perpendicular–parallel difference shrinks as disorder increases. Ref. [39] is about cuprates (C-007). A disordered calculation of both tensor components, or a mobility series, would resolve it.

#### I-4: The orientations do not behave alike (B-06)

At 0.08 T with field across the wire, Fig. S6(g) gives about −0.55, −1.75 and −2.65 % for the 90°, 0° and 45° devices. The SI calls the crystal effect little, and the 90° device is absent from Fig. 4 without comment. The cause (orientation, the 9.7 GHz frequency, or fabrication) is unknown. Replicate wires at matched frequency would separate them.

#### I-5: "Definitive signature" and "first direct observation" go beyond the evidence (E-02, E-03)

No observable shown is unique to a quasiparticle Fermi surface, and the turn-back is small. Phan et al. (2022, C-001) reported an anisotropic suppression of superfluid density and dissipation in Al–InAs and claimed evidence of the emergence of Bogoliubov–Fermi surfaces. That work already included field-angle sweeps, rotated samples and controls without InAs; the present work adds narrow lumped-element wires that suppress vortices, a 45° wire orientation and an orbital term in the model. A spectroscopic test of the zero-energy density of states would support a stronger statement.

## 4. Minor and cosmetic points

- A-03: the 5–10 µT residual field and the "consistency checks" are not shown.
- A-07: control Al thickness is 8 nm (p.3) and 10 nm (SI IV).
- A-08: the control excludes Al-film pair breaking, not all 2DEG pair breaking.
- B-02: the Qi onset reads 30–50 mT rather than about 50 mT.
- B-04: Fig. 2(j) at 75 mT (−10.5 ‰) is below the smallest |ΔD/D| that Eq. 3 allows from Fig. 2(a) (13 ‰).
- B-05: the 25 mT spin-orbit attribution points to an SI analysis that is not there.
- C-03: the need for finite-momentum pairing holds for the clean model; disorder also gives a gapless regime.
- C-06: only m and n come from cyclotron resonance; Δ0 = 0.08 meV has no source, and Refs. [16], [23] quote about 130–140 µeV.
- D-04, D-05: Zeeman-only g of 35–40 is implausibly large; fitted values have no uncertainties.
- D-09: the physical origin of the Teff broadening is not tested.
- E-05: a strong orbital effect is inferred, not demonstrated.
- Reference list: [22] has another paper's author list; [47] lists "L. Fu" for Fuhrer; links for [14] and [57] point to wrong or unregistered DOIs; the title listed for [39] differs from the record.
- The Fig. S12 caption cites Eq. (S19) where (S48) appears meant; SI VIII cites "Eq. (2)" where Eq. (3) appears meant.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[2], [28] (for the sentence citing it), [30] and [37] support their use. [23] supports the SOC value only as an assumed number. [16] does not report the parameters it is cited for. [29] and [39] do not support the directional-disorder argument. All were read as arXiv versions.

## 7. Methods

Field-cooled compensation at every point, narrow wires and an Al-only control are sound. Gaps: one device per orientation; α, temperature, power and fit uncertainties unstated; a clean-limit model with direction-dependent rescaling; no data or code statement.

## 8. What would settle the open questions

Most decisive first; the first two address the Major findings (there are no Critical ones).

1. Fit both directions and both devices with one scale factor in a model that includes disorder, with residuals for each mechanism.
2. Several wires per orientation at matched frequency; repeat the 45° field sweep.
3. Tunnelling spectroscopy of the zero-energy density of states against field angle.
4. Measure Δ0 and mobility on this wafer.
5. Power and temperature dependence of the onset width.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Kinetic inductance probes stiffness | established |
| A-09: Not explained by orbital pair breaking alone | established |
| B-01: Non-monotonic anisotropic frequency | established |
| D-01: Calculations capture the anisotropy | established in part |
| D-02: Combination describes data most accurately | established in part |
| E-01: Consistent with BFS emergence | established |
| E-02: Definitive signature of BFS | established in part |
| E-03: First direct observation | established in part |
| E-06: Sensitive probe of anisotropic gaplessness | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Kinetic inductance probes stiffness | 1 | Supported | none | High |
| A-02 | Frequency shift probes diagonal stiffness | 1 | Supported | none | High |
| A-03 | Residual out-of-plane field | 1 | Partially Supported | Minor | Medium |
| A-04 | No vortices in the inductor | 1 | Supported | none | High |
| A-05 | Vortex dissipation bypassed | 1 | Supported | none | Medium |
| A-06 | Control shows weak quadratic response | 1 | Supported | none | High |
| A-07 | Control film thickness | 1 | Contradicted | Minor | High |
| A-08 | Not attributable to pair breaking | 2 | Partially Supported | Minor | Medium |
| A-09 | Not explained by orbital pair breaking alone | 2 | Supported | none | Medium |
| B-01 | Non-monotonic anisotropic frequency | 2 | Supported | none | High |
| B-02 | Dissipation onset near 50 mT | 1 | Partially Supported | Minor | Medium |
| B-03 | Maximum suppression at 90 and 270 degrees | 1 | Supported | none | High |
| B-04 | Extracted angle-dependent stiffness | 2 | Partially Supported | Minor | Medium |
| B-05 | Weak angular dependence at 25 mT | 2 | Unsupported | Minor | Medium |
| B-06 | Little effect of crystal orientation | 2 | Contradicted | Major | High |
| B-07 | Temperature non-monotonicity | 1 | Supported | none | High |
| C-01 | SOC gives banana-shaped BFS | 1 | Supported | none | High |
| C-02 | Curvature changes sign at onset | 1 | Supported | none | Medium |
| C-03 | Finite momentum needed for gapless phase | 2 | Partially Supported | Minor | Medium |
| C-04 | Combined model gives two drops | 1 | Supported | none | High |
| C-05 | Complete microscopic analysis | 2 | Partially Supported | Major | Medium |
| C-06 | Parameters from literature | 1 | Partially Supported | Minor | High |
| C-07 | Al stiffness independent of field | 1 | Supported | none | Medium |
| D-01 | Calculations capture the anisotropy | 2 | Partially Supported | Major | High |
| D-02 | Combination describes data most accurately | 2 | Partially Supported | Major | High |
| D-03 | Response at 45 degrees is the average | 2 | Partially Supported | Major | High |
| D-04 | Zeeman-only fit values | 2 | Partially Supported | Minor | Medium |
| D-05 | Combined fit values | 2 | Partially Supported | Minor | High |
| D-06 | Anisotropy larger than clean theory | 1 | Supported | none | Medium |
| D-07 | Disorder explains the enhancement | 2 | Unsupported | Major | High |
| D-08 | Excellent quantitative agreement | 2 | Contradicted | Major | High |
| D-09 | Teff represents quasiparticle broadening | 2 | Unsupported | Minor | Medium |
| E-01 | Consistent with BFS emergence | 2 | Supported | none | Medium |
| E-02 | Definitive signature of BFS | 2 | Partially Supported | Major | Medium |
| E-03 | First direct observation | 2 | Partially Supported | Major | High |
| E-04 | Vortices in earlier work | 1 | Supported | none | Medium |
| E-05 | Strong orbital effects demonstrated | 2 | Partially Supported | Minor | Medium |
| E-06 | Sensitive probe of anisotropic gaplessness | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. Phan, J. Senior, A. Ghazaryan, M. Hatefipour, W. M. Strickland, J. Shabani, M. Serbyn, A. P. Higginbotham, Detecting induced p±ip pairing at the Al-InAs interface with a quantum microwave circuit, Phys. Rev. Lett. 128, 107701 (2022) | full_text | corrected |
| C-002 | S. S. Babkin, A. P. Higginbotham, M. Serbyn, Proximity-induced gapless superconductivity in two-dimensional Rashba semiconductor in magnetic field, SciPost Phys. 16, 115 (2024) | full_text | confirmed |
| C-003 | P. Chauhan et al., Measurements of cyclotron resonance of the interfacial states in strong spin-orbit coupled 2D electron gases proximitized with aluminum, Appl. Phys. Lett. 120, 142105 (2022) | full_text | confirmed |
| C-004 | C. Baumgartner et al., Josephson inductance as a probe for highly ballistic semiconductor-superconductor weak links, Phys. Rev. Lett. 126, 037001 (2021) | full_text | confirmed |
| C-005 | C. Baumgartner et al., Supercurrent rectification and magnetochiral effects in symmetric Josephson junctions, Nat. Nanotechnol. 17, 39 (2022) | full_text | confirmed |
| C-006 | N. F. Q. Yuan, L. Fu, Zeeman-induced gapless superconductivity with a partial Fermi surface, Phys. Rev. B 97, 115139 (2018) | full_text | confirmed |
| C-007 | B. J. Ramshaw, S. A. Kivelson, Emergence of Fermi-liquid and BCS physics in overdoped cuprates, arXiv:2510.25767 (2025) | full_text | confirmed |
| C-008 | L. Fuchs et al., Anisotropic vortex squeezing in synthetic Rashba superconductors: a manifestation of Lifshitz invariants, Phys. Rev. X 12, 041020 (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- All sources were read as arXiv versions; published versions were not opened.
- Values from figures were read by eye from rendered pages; stated reading uncertainties apply.
- The theory in SI VII was not rederived in full; only the Doppler-case curvature and the critical fields were checked.
- The disorder estimate uses a mobility from a different sample.
- No raw data or code are available.
- The priority claim was checked against the paper's own references, not a systematic literature survey.
