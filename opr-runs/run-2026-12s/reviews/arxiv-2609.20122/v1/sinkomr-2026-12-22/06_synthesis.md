# Review of "Coherent antiferromagnetic resonance in MnO driven by impulsive terahertz excitation"

| | |
|---|---|
| Paper | arXiv:2609.20122v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a single-cycle THz pulse launches the high-frequency antiferromagnetic resonance of MnO, read out by 800 nm birefringence, and argues that the drive is a Zeeman torque and that the weak signal follows from weak spin–orbit coupling in Mn2+. The observation and the softening of the mode from 0.83 to 0.68 THz stand. The mechanism argument does not: the excitation phase that is offered as evidence (φ ≈ 29°, "sine-like") disagrees with the paper's own Fig. 2a, whose fits start as a negative cosine, the case Fig. 4b labels displacive. Time zero inside the 100 µm crystal is also not established, with an estimated THz–probe walk-off of about 0.8 ps. The damping, model-agreement, NiO-comparison and detection-mechanism statements need narrowing.

**In plain language.** The experiment does see the magnetic oscillation in MnO after a terahertz kick, and sees it slow down as the crystal warms. The paper then uses the timing of the oscillation to say what kind of kick it was, but two of its own graphs disagree about that timing. Its explanation for why the signal is faint is reasonable but not tested.

## 2. What the paper establishes

- A coherent oscillation near the known MnO resonance after THz excitation, visible to 93 K and not resolved at 101 K (B-01, B-02, B-03, B-04, C-05). The spectral peaks are clear and the frequencies reproduce from the plotted data.
- Softening from 0.83 to 0.68 THz, well away from mean-field forms (B-05, B-06), qualitatively like NiO (B-08).
- A pump spectrum that covers the resonance (A-01) and a parity argument against linear electric-dipole excitation in the average structure (A-03).
- A plainly stated limitation that indirect electric-field pathways are not excluded (D-04), and a correct caution that a small optical signal need not mean a small precession (E-02).
- Model values consistent with earlier work for J2 and the dipolar anisotropy, an upper mode that follows from the quoted parameters, and a dipolar origin of the gap (F-02, F-04, F-05, F-06, F-07).
- No earlier THz-pump optical-probe study of this mode was found (G-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The excitation phase and what rests on it (D-01, D-02, D-03, A-02)

The paper states S(t) = A e^(−t/τ) cos(2πft+φ) and quotes φ ≈ 29° at 10 K as "sine-like". The curve drawn in Fig. 4a is in fact cos(2π·0.84t − 119…124°). Read with Fig. 4b's labels (sine 90°, −cosine 180°), 29° is evidently the offset from the sine limit, so that curve is sine-like and the number is mislabelled rather than wrong. The problem is Fig. 2a: its fit curves at the same temperature, with t = 0 at the THz peak, have φ ≈ 153° in the paper's formula (a refit of the plotted 9 K data gives 174 ± 9°), and 173–177° at 60–86 K (93 K is intermediate, −131°): close to the −cosine that Fig. 4b labels displacive. The Fig. 4a trace resembles the 9 K trace shifted by about 0.24 ps (r ≈ 0.8–0.9), and its relation to Fig. 2a is not stated. It fits best at 0.80 rather than 0.84 THz, which moves φ by about 50°. In addition, n(THz) ≈ 4.5 and n(800 nm) ≈ 2.2 [C-003] give ≈ 0.78 ps of walk-off across the crystal, 0.65 of a period. Correcting for it could make Fig. 2a sine-like but would then make Fig. 4a cosine-like; a sign flip of the detector does not help either. No NiO phase is shown for the stated resemblance. Zeeman driving remains symmetry-allowed and a reasonable candidate by analogy with NiO [C-005], but the phase does not show it. Resolution: publish both raw traces with their time axes and convention, set time zero at the sample, model propagation, and reverse the THz polarity.

### 3.2 Major

#### I-2: Lifetimes and "strongly damped" (C-02, C-03, C-04)

Fig. 3c linewidths are flat within errors and sit near the Fourier resolution; they are about 4–12 times the Lorentzian widths implied by the quoted lifetimes. The bound τ ≳ 80 ps has no interval, the paper's own 40 K fit curve corresponds to ≈ 70 ps, and refits of the 9 and 40 K data over the displayed window give about 40 ± 20 ps. A shorter lifetime at 93 K is suggested by one time-domain fit. Longer records would settle it.

#### I-3: The biquadratic-exchange model does not follow the data at high temperature (B-07)

From the coordinates of Fig. 3a, the data exceed the curve by 0.04 at 80 K and 0.06–0.08 at 86–93 K, about four times what the plotted ±2 K temperature error allows (no frequency error bar is drawn). The supported statement is agreement up to about 60–70 K.

#### I-4: Why the signal is weak, and the comparison with NiO (E-01, E-03, E-04)

No calibrated signal for MnO or NiO is given. Domain cancellation, propagation averaging (amplitude factor ≈ 0.44 from the walk-off estimate), precession angle and probe wavelength are not examined. Weak spin–orbit coupling is a plausible contributor, not a demonstrated cause, so "demonstrate … distinct microscopic interactions" goes beyond these data, although the general distinction is established physics.

## 4. Minor and cosmetic points

- F-01 (Minor): the J1 values for in-sheet and inter-sheet pairs appear exchanged. Earlier work gives the antiparallel neighbours the larger value [C-004], and the quoted 3.58 meV mode is reproduced only that way (3.25 meV as labelled).
- C-01: amplitudes scatter beyond their 95 % intervals (χ² ≈ 48 for 8 degrees of freedom).
- E-05, F-03 (Cannot Evaluate): cited support or method details not available.
- The 93 K lifetime is 20 ps in the text and about 27 ps in the drawn fit.
- Fig. 1 caption says the AFMR line is orange; it is red.
- Ref. 26 page range differs from the publisher record (277–288).
- Ref. 14's abstract reports a C2 (non-centrosymmetric) refinement of ordered MnO [C-011]; the parity argument should say why this does not matter.
- Ref. 37, cited for calculation details, concerns lithium aluminum ferrite.

## 6. References

Refs. 20 and 27 support their use. Refs. 9, 10, 33, 36 and 39 support it in whole or part, from abstracts. Refs. 26, 22 and the method content of 37 could not be read. All 18 DOI records checked match.

## 7. Methods

Sound: the THz field characterization by EOS, the frequency determination across ten temperatures, and a fit residual consistent with point noise. Gaps: time zero and velocity mismatch; no mechanism controls; inconsistent phase between figures; linewidths near resolution; no computational details; one crystal with no scan count or domain statement; data on request only.

## 8. What would settle the open questions

Smallest set for the Critical finding: items 1 and 2.

1. Raw 9/10 K traces with time axes, fit convention and processing, reconciled between Figs. 2a and 4a.
2. In-situ time zero and a walk-off model (or a thinner sample).
3. THz polarity reversal, field-strength and polarization dependence; a trace above TN.
4. Longer delay scans with decay rates and intervals near 80–100 K.
5. A fit of the temperature model to the present data.
6. Calibrated MnO and NiO signals under matched conditions, with domain control.
7. Computational details and a corrected J1 assignment.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: long-lived coherent oscillations | established |
| B-05: softening 0.83 → 0.68 THz | established |
| B-07: MF + biquadratic describes T dependence | established in part |
| C-04: strongly damped on warming | established in part |
| D-01: sine-like phase, φ ≈ 29° | contradicted |
| D-03: predominantly Zeeman | established in part |
| E-01: weaker birefringence than NiO | established in part |
| E-03: due to weak SOC | established in part |
| E-04: distinct interactions demonstrated | established in part |
| G-01: first phase-resolved demonstration | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The broadband THz pump spectrum spans the MnO AFMR frequency. | 1 | Supported | none | High |
| A-02 | all scans are referenced to a common delay-stage origin,… | 2 | Unsupported | Major | Medium |
| A-03 | Direct linear electric-dipole excitation of the zone-center… | 1 | Supported | none | Medium |
| B-01 | Time-resolved birefringence measurements reveal long-lived… | 1 | Supported | none | High |
| B-02 | the signal exhibits a clear, long-lived coherent oscillation that… | 1 | Supported | none | Medium |
| B-03 | The observed mode is identified as the high-frequency AFMR branch… | 1 | Supported | none | High |
| B-04 | At base temperature, the AFMR occurs at f = 0.83 THz, in close… | 1 | Supported | none | High |
| B-05 | The AFMR softens from 0.83 THz at low temperature to 0.68 THz at 93 K | 1 | Supported | none | High |
| B-06 | This temperature dependence deviates from the simple mean-field form | 1 | Supported | none | High |
| B-07 | with a temperature dependence that deviates from simple mean-field… | 2 | Partially Supported | Major | High |
| B-08 | This behavior closely parallels that of the corresponding AFMR… | 1 | Supported | none | Medium |
| C-01 | the fitted amplitude remains approximately constant over most of… | 1 | Partially Supported | Minor | Medium |
| C-02 | Below 70 K, the coherent oscillation persists beyond the measured… | 2 | Unsupported | Major | Medium |
| C-03 | The decay becomes resolvable near 86 K, where τ = 76 ps, and… | 2 | Partially Supported | Major | Medium |
| C-04 | The resonance softens and becomes strongly damped upon warming… | 2 | Partially Supported | Major | Medium |
| C-05 | is no longer resolved near T/TN ≈ 0.86. | 1 | Supported | none | High |
| D-01 | At 10 K, the fitted oscillation yields φ ≈ 29° (Fig. 4(a)),… | 2 | Contradicted | Critical | High |
| D-02 | The measured phase relative to the THz excitation closely resemble… | 2 | Unsupported | Major | Medium |
| D-03 | Its sine-like excitation phase is consistent with a predominantly… | 2 | Partially Supported | Major | Medium |
| D-04 | these mechanisms do not constitute a direct linear electric-dipole… | 1 | Supported | none | High |
| E-01 | the detected birefringence in MnO is markedly weaker than in NiO. | 2 | Partially Supported | Major | Medium |
| E-02 | the small optical signal does not necessarily imply a small… | 1 | Supported | none | High |
| E-03 | We associate this suppressed optical visibility with the weak… | 2 | Partially Supported | Major | Medium |
| E-04 | These results demonstrate that coherent magnon excitation and its… | 2 | Partially Supported | Major | Medium |
| E-05 | One-magnon Raman excitation is also symmetry allowed through the… | 1 | Cannot Evaluate | Minor | Low |
| F-01 | yielding first-nearest-neighbor couplings of J1+ = −0.971 meV and… | 2 | Contradicted | Minor | High |
| F-02 | a next-nearest-neighbor coupling of J2 = −0.892 meV. | 1 | Supported | none | Medium |
| F-03 | Noncollinear spin–orbit coupling calculations identify the (111)… | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | a converged lattice sum of the full magnetic dipole–dipole tensor… | 1 | Supported | none | Medium |
| F-05 | yields two zone-center modes at 0.122 and 0.866 THz. The upper… | 2 | Supported | none | Medium |
| F-06 | the gap of the observed resonance is governed primarily by… | 1 | Supported | none | High |
| F-07 | its eigenvector contains a small, in-phase transverse component of… | 1 | Supported | none | Medium |
| G-01 | we demonstrate, to our knowledge, the first phase-resolved… | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. J. Sievers and M. Tinkham, Far infrared antiferromagnetic resonance in MnO and NiO, Phys. Rev. 129, 1566 (1963) | abstract | confirmed |
| C-002 | J. Nishitani, T. Nagashima and M. Hangyo, Terahertz radiation from antiferromagnetic MnO excited by optical laser pulses, Appl. Phys. Lett. 103, 081907 (2013) | abstract | confirmed |
| C-003 | T. Rudolf, Ch. Kant, F. Mayr and A. Loidl, Magnetic-order induced phonon splitting in MnO from far-infrared spectroscopy, Phys. Rev. B 77, 024421 (2008) | full_text | confirmed |
| C-004 | J. E. Pask, D. J. Singh, I. I. Mazin, C. S. Hellberg and J. Kortus, Structural, electronic, and magnetic properties of MnO, Phys. Rev. B 64, 024403 (2001) | full_text | confirmed |
| C-005 | T. Kampfrath et al., Coherent terahertz control of antiferromagnetic spin waves, Nature Photonics 5, 31 (2011) | abstract | confirmed |
| C-006 | M. E. Lines and E. D. Jones, Antiferromagnetism in the face-centered cubic lattice. II. Magnetic properties of MnO, Phys. Rev. 139, A1313 (1965) | abstract | confirmed |
| C-007 | A. Schrön, C. Rödl and F. Bechstedt, Crystalline and magnetic anisotropy of the 3d-transition metal monoxides MnO, FeO, CoO, and NiO, Phys. Rev. B 86, 115134 (2012) | abstract | confirmed |
| C-008 | T. Moriyasu, S. Wakabayashi and T. Kohmoto, Observation of antiferromagnetic magnons and magnetostriction in manganese oxide using terahertz time-domain spectroscopy, J. Infrared Millim. Terahertz Waves 34, 277 (2013) | metadata | unverified |
| C-009 | S. Baierl et al., Terahertz-driven nonlinear spin response of antiferromagnetic nickel oxide, Phys. Rev. Lett. 117, 197201 (2016) | abstract | confirmed |
| C-010 | H.-H. Chou and H. Y. Fan, Light scattering by magnons in CoO, MnO, and α-MnS, Phys. Rev. B 13, 3924 (1976) | abstract | confirmed |
| C-011 | A. L. Goodwin, M. G. Tucker, M. T. Dove and D. A. Keen, Magnetic structure of MnO at 10 K from total neutron scattering data, Phys. Rev. Lett. 96, 047209 (2006) | abstract | confirmed |
| C-012 | G. A. Garrett, T. F. Albrecht, J. F. Whitaker and R. Merlin, Coherent THz phonons driven by light pulses and the Sb problem: what is the mechanism?, Phys. Rev. Lett. 77, 3661 (1996) | abstract | confirmed |
| C-013 | J. Tong et al., Direct observation of tunable magnons in epitaxial lithium aluminum ferrite thin films, Nano Letters 26, 3073 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. 26 (Moriyasu) was not read; Springer was blocked. Most other sources were read as abstracts only; only Rudolf et al. and Pask et al. in full.
- Figure values were recovered from vector coordinates of the PDF; refits use only the plotted window (−2 to 24 ps), not the full 40 ps record.
- The walk-off estimate uses static and optical dielectric constants, without dispersion, absorption or reflections; it is an order-of-magnitude argument.
- No raw data, code or supplement exists to check processing.
- The novelty search was limited.

## Citation verification

Partial. Twelve outside sources are confirmed against an abstract or full text; C-008 (Ref. 26) is unverified, confirmed only as a bibliographic record. No Critical or Contradicted finding rests on it.
