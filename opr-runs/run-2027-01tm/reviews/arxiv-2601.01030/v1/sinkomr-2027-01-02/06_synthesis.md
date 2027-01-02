# Review of "Terahertz magneto-photocurrents in the topological insulator Bi2Se3 probe its topological surface states"

| | |
|---|---|
| Paper | arXiv:2601.01030v1 |
| Notices on the paper | none found on the arXiv page; a journal version exists (Phys. Rev. Lett. 137, 106601, 2026) [C-016] and was not reviewed |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplemental Material was not available.

## 1. Summary

The paper reports a terahertz signal from Bi2Se3 films under femtosecond excitation that is odd and linear in an in-plane magnetic field and polarized perpendicular to it (B-01, B-02). It falls strongly with indium substitution, and its current transient slows with film thickness (C-02, C-03, D-02). These observations stand. The attribution to spin-charge conversion in the topological surface states is plausible but not demonstrated: the indium series also changes mobility, the thickness argument depends on an unstated absorption assumption, and the amplitude estimate rests on inputs that are not supported (E-07, E-11, E-01, E-03). The abstract's statement that the signal drops abruptly from r = 4% holds only from r = 7% and as a gradual fall: Fig. 2 shows no change at 4% (C-01).

**In plain language.** Laser pulses make these thin films give off a short burst of radio-like (terahertz) waves, and a magnet changes it in a clean, predictable way. The authors say this comes from a special conducting skin on the material. That may be true, but the tests shown do not rule out an ordinary magnetic deflection of electrons inside the film. One stated threshold (4% indium) does not match their own graph.

## 2. What the paper establishes

- A field-odd, in-plane signal linear in Bext up to 0.3 T and transverse to it (B-01, B-02, B-03), predominantly from the sample's own asymmetry (B-04).
- A fall to about 69%, 38% and at most 4% of the undoped amplitude at r = 7, 10, 20% (C-02, C-03).
- A current transient whose rise and decay lengthen with thickness from 10 to 50 QL, with an amplitude that levels off above 30 QL (D-01, D-02).
- A Hall-like geometry, with a z-directed primary current as a reasonable reading (E-05, E-06, E-13).

The odd/even decomposition, the two polarizations and the turned-sample test are good measurement design, and the 20% film serves as a near-null.

## 3. Main problems

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No reduction at 4% indium (C-01)

The abstract says an abrupt reduction occurs for r ≥ 4%. Main peaks in Fig. 2a–e, read at 300 dpi, are 2.68, 2.68, 1.85, 1.02 and about 0.11 (×1e-7, ±0.05): no change at 4%, then a gradual fall. The text on p. 3 itself quotes 71% at 7%.

#### I-2: The indium series does not isolate the surface states (C-05, E-07, E-17)

Surface-state intensity and signal both fall with r, but so do other things. Hall mobility drops quickly above x = 6% [C-004] and the transport lifetime collapses near x ≈ 0.06 [C-005]; the ordinary-Hall angle of the competing mechanism is μB. Only pump absorptance is excluded (in unseen data). The match is also imperfect: the ARPES image changes at 4% with no change in signal, and 38% of the signal remains at 10%, where the paper says the Dirac point is gone. The title claim therefore holds only as a plausible contribution. Resolution: n and μ per film with scenario B evaluated from them, or a control that removes surface states at fixed mobility.

#### I-3: The thickness test depends on an unstated absorption profile (E-11, E-12)

This is the paper's "most important" argument against the ordinary Hall effect. Calculation: with Eq. (2), uniform excitation density N_abs/d and τ_jz = 10 fs/nm × d, the model peaks go as A ∝ (N_abs/d) f(τ_TSS, τ_jz) and B ∝ N_abs f(τ_bulk, τ_jz), where f = τ1 (τ1/τ2)^{τ1/(τ2−τ1)}. Setting N_abs ∝ d (optically thin) reproduces both plotted curves (A: 1 : 1.57 : 1.82 at 10, 30, 50 QL; B: 1 : 4.0 : 7.3). With an illustrative saturating absorption, 1 − exp(−d/25 QL), the ratios become 1 : 1.11 : 0.95 for A and 1 : 2.8 : 3.8 for B, against data 1 : 2.15 : 2.15 with ±0.4e-7 per point, and B then fits somewhat better (χ² 3.9 against 7.7, one free scale); for a 50 QL depth A does (3.5 against 7.7). The depths are illustrative, not measured. The paper's own 37–41% absorptance at 30 QL (r ≥ 7%) makes strict proportionality up to 50 QL (about 67%) doubtful. The other two arguments against B are not decisive as given. Opposite-sign electron and hole Hall currents do partly cancel, and this could make B small, but the paper does not quantify it and Ref. [42] does not state it (E-09). A 100 fs rise need not contradict a Hall current of photoexcited carriers (E-10). Resolution: measured absorptance and THz outcoupling per thickness.

#### I-4: The amplitude agreement is not a test (E-01, E-02, E-03, E-04)

- P_s = 0.3% uses g ≈ 2, although electron spin resonance gives g = 19.48 in this field orientation (as quoted in [C-014] from the paper's Ref. [21], which was not opened). The errors partly cancel: g = 19.48 with room-temperature statistics gives about 0.65%, so the quoted size may be right within a factor of a few, but it is not derived.
- It uses a degenerate formula although k_BT = 26 meV exceeds ε_F = 15 meV; for g = 2 the non-degenerate value is 0.067%.
- ε_F = 15 meV is an upper bound from transport (A-01), and nothing shows that photoexcited electrons carry the equilibrium polarization.
- The 8 A/m implies v_TSS τ_TSS ≈ 50 nm (with v_TSS ≈ 0.5 nm/fs, assumed), with every arriving spin converted. Measured inverse-Edelstein lengths are 1.1–35 pm for Bi2Se3/YIG [C-012] and below 1 nm, with under 1% of spins entering the surface states, for magnet/Bi2Te3 [C-007]. A bare surface may differ, but that is not measured.
- No absolute current is plotted for the "measured ≈ 5 A/m".

The fitted time constants are free parameters, and scenario B gives the same shape. The mechanism is compatible with the data; the data do not confirm it.

#### I-5: The check of the space-charge density fails (D-07)

The inferred N_SC ≈ 1.3e12 cm^-2 is said to match an STM vacancy density in Ref. [27]. The version of Ref. [27] read reports no such density; its ~1e12 values are Hall densities of buffer-layer films, and it gives about 4e13 cm^-2 sheet carriers for films on Al2O3, the substrate used here [C-002]; Ref. [26] gives about 3e13 cm^-2 for one channel [C-001]. The decay-time model therefore has no independent anchor. Resolution: a vacancy or donor sheet density measured on films grown like these.

#### I-6: The probe of spin-charge conversion is not yet quantitative (F-03)

No conversion efficiency is extracted, the spin current is uncertain by more than a factor of several, and a bulk Hall contribution is not excluded.

## 4. Minor and cosmetic points

- A-01: "15 meV above the band edge" is a transport upper bound in Ref. [26] [C-001], which the paper cites for it on p. 4; the preprint of Ref. [28], credited with it on p. 2, does not state it [C-003].
- A-02: Fig. 2f and Ref. [27] put E_F about 0.33 eV, not 0.4 eV, above the Dirac point.
- B-05: Fig. 1c's S_x− (3.66e-7) is twice [S(+B) − S(−B)]/2 = 1.84e-7 from Fig. 1b. Please check which convention the other amplitudes use.
- A-04: the ARPES panels show fading intensity, not a resolved gap.
- C-04: at 20% there is no waveform to compare.
- D-03, D-04: no uncertainties on τ; the 50 QL fit has systematic residuals.
- D-06: ε_DC and μ_e behind N_SC are not given in the main text.
- D-08: the linear field needs uniform negative charge N_SC/d compensating the positive vacancy sheet; the text does not say so.
- E-09: cancellation of electron and hole Hall currents is sound physics; cite a source and quantify it.
- D-09: the arrival time from depth z is τ ln(d/z), not τ.
- E-14, E-15: Ref. [41] gives no 2 ps recombination time in the version read, and it explains its slow rise differently.
- E-16: spin-velocity locking without surface states is suggested and not tested.
- F-02: Ref. [34] does not show a large conversion efficiency for incident spins.
- Cannot Evaluate: A-05, B-06, B-07, B-08, B-09, C-06, C-07, E-08, F-01.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Supporting their use: [15] (intro), [23], [24], [33] (abstract only), [40]. Supporting in part: [22], [25], [26], [34]. Not supporting: [27], [41] (the 2 ps time), [42]. Not readable for the statement: [28] (preprint lacks it), [21] (metadata only).

## 7. Methods

Symmetry separation and geometry are sound. Gaps: absolute currents and pump parameters are missing, one film per condition, no data statement, the model's inputs have no ranges, and the thickness comparison lacks a stated absorption profile.

## 8. What would settle the open questions

Smallest set for the Major findings:

1. Per-film absorptance, n and μ, and both models recomputed with them (thickness and In series).
2. Absolute J_x−(t) and a model with measured or bounded g, ε_F and room-temperature statistics.
3. A stated charge model and a sheet density of vacancies or donors for these films.

Then: a control that changes the surface state at fixed bulk transport (buffer layer or interface engineering, opposite-surface termination); replicate films including r = 4%; the Supplemental Material and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: linear in Bext | established |
| B-02: perpendicular to Bext | established |
| C-01: abrupt reduction from r = 4% | established in part |
| C-05: correlation with surface-state quenching | established in part |
| E-04: rise, decay, amplitude explained by the scenario | established in part |
| E-17: currents probe the surface states | established in part |
| F-03: relevance as a contact-free SCC probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Source of the Fermi level | 1 | Unsupported | Minor | Medium |
| A-02 | Fermi level above the Dirac point | 1 | Contradicted | Minor | High |
| A-03 | TSS vanish above 7% In | 1 | Supported | none | Medium |
| A-04 | ARPES shows gap opening | 1 | Partially Supported | Minor | Medium |
| A-05 | THz Hall consistency | 1 | Cannot Evaluate | Minor | High |
| A-06 | Films thinner than 50 nm | 1 | Supported | none | High |
| B-01 | Linear in field | 2 | Supported | none | High |
| B-02 | Perpendicular to field | 2 | Supported | none | High |
| B-03 | Factor of 50 anisotropy | 1 | Supported | none | Medium |
| B-04 | Sign reversal on turning implies SIA | 2 | Supported | none | Medium |
| B-05 | Eq. (1) decomposition as plotted | 1 | Contradicted | Minor | High |
| B-06 | Proportional to pump power | 1 | Cannot Evaluate | Minor | High |
| B-07 | Azimuth and polarization independence | 2 | Cannot Evaluate | Minor | High |
| B-08 | Se cap effect small | 1 | Cannot Evaluate | Minor | High |
| B-09 | Even part is a shift current | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | Abrupt reduction from 4% | 2 | Partially Supported | Major | High |
| C-02 | 71%, 42%, 4% | 1 | Supported | none | Medium |
| C-03 | More than 95% drop at 20% | 2 | Supported | none | Medium |
| C-04 | Same waveform shape for all r | 1 | Partially Supported | Minor | Medium |
| C-05 | Correlation with TSS quenching | 2 | Partially Supported | Major | Medium |
| C-06 | Absorptance unchanged | 1 | Cannot Evaluate | Minor | High |
| C-07 | Decay time independent of r | 1 | Cannot Evaluate | Minor | High |
| C-08 | In changes orbitals and SOC | 1 | Supported | none | Medium |
| D-01 | Saturation with thickness | 2 | Supported | none | Medium |
| D-02 | Dynamics slow with thickness | 2 | Supported | none | High |
| D-03 | Relaxation time linear in d | 2 | Partially Supported | Minor | Medium |
| D-04 | Excellent fits | 1 | Partially Supported | Minor | High |
| D-05 | τ_TSS agrees with conductance | 2 | Supported | none | Medium |
| D-06 | N_SC from slope | 2 | Partially Supported | Minor | Medium |
| D-07 | Agreement with STM vacancy density | 2 | Contradicted | Major | High |
| D-08 | Space-charge field from positive vacancies | 2 | Partially Supported | Minor | Medium |
| D-09 | Drift time | 1 | Partially Supported | Minor | High |
| E-01 | Spin polarization 0.3% | 2 | Unsupported | Major | High |
| E-02 | Photoexcited spin density | 2 | Unsupported | Major | Medium |
| E-03 | Modeled and measured amplitude agree | 2 | Unsupported | Major | High |
| E-04 | Scenario explains rise, decay, amplitude | 2 | Partially Supported | Major | High |
| E-05 | Hall-type physics | 2 | Supported | none | Medium |
| E-06 | Both scenarios fit symmetry | 1 | Supported | none | High |
| E-07 | In dependence points to SCC in TSS | 2 | Unsupported | Major | Medium |
| E-08 | Scenario B peak estimate | 2 | Cannot Evaluate | Minor | Medium |
| E-09 | Opposite-sign carriers reduce B | 1 | Partially Supported | Minor | Medium |
| E-10 | Rise time argues against B | 2 | Partially Supported | Minor | Medium |
| E-11 | B implies quasilinear thickness dependence | 2 | Partially Supported | Major | Medium |
| E-12 | B is minor | 2 | Unsupported | Major | Medium |
| E-13 | Carriers through the whole thickness | 2 | Supported | none | Medium |
| E-14 | Recombination much slower | 1 | Unsupported | Minor | Medium |
| E-15 | ARPES rise as fingerprint | 2 | Unsupported | Minor | Medium |
| E-16 | SVL without TSS at 10% | 2 | Unsupported | Minor | Medium |
| E-17 | The currents probe the surface states | 2 | Partially Supported | Major | Medium |
| F-01 | One order smaller than Co|Bi2Te3 | 2 | Cannot Evaluate | Minor | Medium |
| F-02 | TSS have large SCC efficiency | 1 | Partially Supported | Minor | Medium |
| F-03 | Contact-free probe of SCC | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bansal 2012 | full_text | confirmed |
| C-002 | Koirala 2015 | full_text | confirmed |
| C-003 | Cao 2013 | full_text | confirmed |
| C-004 | Brahlek 2012 | full_text | confirmed |
| C-005 | Wu 2013 | full_text | confirmed |
| C-006 | Heide 2022 | full_text | confirmed |
| C-007 | Bierhance 2025 | full_text | confirmed |
| C-008 | Valdés Aguilar 2012 | full_text | confirmed |
| C-009 | Wang 2012 | full_text | confirmed |
| C-010 | Zhu 2015 | full_text | confirmed |
| C-011 | Shan 2001 | abstract | confirmed |
| C-012 | Wang 2016 | full_text | confirmed |
| C-013 | Wolos 2016 | metadata | unverified |
| C-014 | Sasmal 2021 | full_text | confirmed |
| C-015 | Ly and Basko 2016 | abstract | confirmed |
| C-016 | In et al. 2026, journal version (Crossref record) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplemental Sections I–VI, Figs. S2–S10 and Table S1 were not available: the arXiv record has no ancillary files and the journal page refused automated access (HTTP 403). Several points above, including I-3, could be answered there.
- Only arXiv v1 was reviewed; the journal version was not read and may differ.
- Refs. [23, 24, 26, 27, 28, 40, 41] and [15] were read as preprints, [25] as a submitted version.
- Ref. [21] was not opened; the g-factor is taken from a paper quoting it. Refs. [22] and [33] were read at abstract level.
- Refs. [1–14, 16–20, 29–32, 35–39, 43, 44] were not checked.
- The journal version's abstract, read from its Crossref record [C-016], keeps the "r ≥ 4%" wording.
- Values read from figures carry the stated reading uncertainty; no raw data were available.
- The saturating-absorption case in I-3 is illustrative.
