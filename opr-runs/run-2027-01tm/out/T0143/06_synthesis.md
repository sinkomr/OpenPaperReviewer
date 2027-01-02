# Review of "Revealing quantum geometry effects in magic angle twisted bilayer graphene using the circular photogalvanic effect"

| | |
|---|---|
| Paper | arXiv:2606.06389v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a near-infrared (1550 nm) photocurrent that depends on light helicity in one WSe2-capped magic-angle twisted bilayer graphene device, as a function of band filling from 0.3 to 10 K. The measured difference signal is large, spatially distinct from the thermoelectric background, and vanishes between ν ≈ −2.5 and −1.5. Its identification as a circular photogalvanic current is likely but not fully tested (no wave-plate-angle or power dependence). The assignment to a Berry curvature dipole of the flat bands is not established, though such a contribution is possible. The proposed "pumped" mechanism does not give a dc current as written, and its bridge to the equilibrium dipole yields the dipole's derivative with filling. The standard intraband dipole current, which the paper discounts, could give a signal of the observed order, but the comparison with the calculation is partial and interband currents are not computed.

**In plain language.** Shining circularly polarized infrared light on this twisted graphene device makes a current that flips when the light's handedness flips. That points to the device having very little symmetry. The paper goes further and says the current reveals a particular quantum-geometric property of the electrons. That property may well contribute, but the evidence and the theory given do not show that it is what is seen.

## 2. What the paper establishes

- A helicity-dependent photocurrent of a few nanoamperes at 0.3, 4.2 and 10 K (C-01, C-10), with a clear zero plateau on the hole side (C-05) and strong electron-hole asymmetry (C-11).
- Its spatial pattern is not that of the thermoelectric current, so a dichroic-heating rescaling is excluded (C-02, B-09); the R − L difference separates it from helicity-even current (F-04).
- The device is one previously described stack at 1.05° (A-05). The thermoelectric map agrees with a Shockley–Ramo simulation (B-09), and the photovoltage shows integer-filling features (B-02).
- A three-fold symmetric structure would not give this signal at normal incidence (D-02), a low-symmetry structure permits a Berry curvature dipole (E-08), and a structural origin is a reasonable reading of its temperature and filling behaviour (D-05).

## 3. Main problems

No finding is rated Critical.

### 3.1 Major

#### I-1: The Berry-curvature-dipole origin is not shown (E-06, E-07, E-09)

- **No dc current from the pumped mechanism (calculation).** The pumped distribution δf(A) (Eqs. S.22–S.23) is second order in the optical field and static. Multiplying it by the anomalous velocity from the field oscillating at ω (Eq. 5, S.28) gives a term oscillating at ω: its cycle average is zero, and it is third order in the field. The supplement labels δf(A) as the first-order distribution, which is inconsistent with S.23.
- **Derivative, not the dipole (calculation).** With Eq. (S.21), a chemical-potential shift δf = (−∂f/∂ε)δμ gives δμ ∂D/∂μ, not δμ D as in Eq. (S.32). A thermalized population also does not remember helicity unless total absorption differs between the two circular states.
- **A standard route the paper discounts.** The usual intraband dipole current uses a distribution oscillating at ω (C-009). Its circular part does not die off at ωτ ≫ 1 as S.20 and S3.b indicate: it falls only as 1/ω, independent of τ. A rough estimate (40 µW from Fig. 2b on the 4.5 µm spot; stack optics and collection ignored) gives about 1.3 nA of R − L current per nm of dipole, and calculated dipoles are of order 1 nm (C-003). So a dipole contribution of the observed size is plausible.
- **What is not shown.** That this term dominates. Interband currents at 0.8 eV are not computed, and the shape match is partial (I-2). The model has no WSe2, and strain is assumed.

What survives: a flat-band dipole is a symmetry-allowed, possible contribution that resembles part of the hole-side data. Resolution: a second-order calculation at 0.8 eV (intraband and interband) in nA, or a photon-energy dependence.

#### I-2: The comparison with the calculation is weaker than described (E-01, E-02, E-03, E-05)

In Fig. 1, calculated curves are negative for 0 < ν < 1 where the data are positive above ν ≈ 0.3, and positive below ν ≈ −3.7 where the data are most negative. Only an angle near 120° resembles the hole-side sign pattern. No curve has a sign change or strong inflection near ν = −2; each is a flat plateau there, between about −44 and +25 depending on the angle. The statement that interband processes cannot account for the hole side has no interband calculation behind it. A rough size estimate (assuming the 40 µW of Fig. 2b and 4.6 % absorption) shows 3 nA needs only about 10⁻³ net charge transfer per absorbed photon, so interband currents are not implausible.

#### I-3: Identification as a CPGE and the symmetry conclusions that follow (C-03, D-03, D-04, F-05)

The map and the null plateau are good evidence. Still, the polarization at the sample is not measured, and no wave-plate-angle or power dependence is shown. A simple optics estimate puts residual linear polarization near 5 %, so leakage is unlikely to explain the signal, but this is not a measurement. The symmetry constraint holds if the signal is purely circular. The step to C1, caused by strain and asymmetric encapsulation, is a structural expectation: one current direction was measured and strain was not. The broader use as a probe of quantum geometry is limited by I-1.

#### I-4: Fermi-surface fine structure (C-08)

Only the neutrality step clearly tracks the resistance. The dips marked at ν = +1, +2, +3 are comparable with the scatter, and the marked feature at −1 has no resistance peak. No repeat sweeps or uncertainties are given.

## 4. Minor and cosmetic points

- D-01: the list of point groups (C1h or C1) is right because the stack differs top and bottom; normal incidence alone would also allow in-plane C2 and C2v.
- A-02: the absence of linear light is argued for ideal optics, not measured.
- A-03: Sec. III says zero displacement field; S1.c says the top gate floated. Single gating gives |D|/ε0 up to about 0.23 V/nm.
- A-04: the 2 K heating value is not derived.
- B-01: no clear insulating peak at −3.
- B-04, B-05: sharpening and a Fermi-liquid trend on cooling have only 0.3 K data behind them.
- B-06: beam-position offsets exceed the paper's own 10 µV current-loading bound.
- B-07: 10 µV is 45–170 % of the photovoltage at ν = −2, not at most 10 %.
- B-08: Mott-relation agreement is clear at neutrality only.
- C-04: Fig. 3h shows no sign change at ν = 1.
- C-06, C-07: the onset is a kink of unquantified sharpness; persistence to 10 K (0.86 meV) does not imply a scale above a few meV or a broken symmetry.
- C-09: 10 K resistance is not shown.
- E-04: the calculated response at −2 is small only for some angles.
- E-11: circular shift current cancels in R − L only with time-reversal symmetry (C-007).
- E-12: main text says long thermalization time; S3.d requires a short one.
- E-13: the experiment's own preprint attributes its nonlinear Hall signal to skew scattering (C-004).
- E-14: main text says the Hartree model fails for the photovoltage "at any temperature"; S4.b says it captures the overall behaviour, and only 10 K is calculated.
- E-15: a misprinted tensor index in S4.b.
- F-01: zero-field unit-cell doubling is a conjecture.
- F-02: the IKS meeting point could not be checked in the preprint of ref. [3] (C-001).
- F-03: ref. [29] reports broken rotational symmetry in typical uncapped samples (C-006).
- Labels: Fig. 3 panel references in Sec. III and "as in (a)" in the Fig. 2 caption.

## 5. Concerns raised at intake

Standard review: none.

## 6. References

Refs. [8] (C-003) and [14] (C-005) support their use. Ref. [4] (C-002) supports the photodoping and Curie-temperature statements; a displacement-field test was not found in its preprint. Ref. [3] (C-001) supports the SBCI statement; the IKS meeting point was not found. Ref. [9] (C-004) supports the observation but proposes a different mechanism. Ref. [29] (C-006) does not support the inference of at least C3 symmetry. All were read as preprints. Outside sources used by this review: C-007, C-008, C-009, and C-003 for the size of the dipole.

## 7. Methods

Sound: spatial mapping with thermal and photogalvanic simulations as a consistency check, and the internal null on the hole side. Gaps: polarization and power characterization, photovoltage temperature dependence, gate configuration, uncertainties and repeats, symmetry enumeration, and a dc derivation with magnitude for the model. Data are available on request only; no code statement.

## 8. What would settle the open questions

Smallest set for I-1: (1) and (2).

1. A second-order calculation of the dc current at 0.8 eV (intraband dipole and interband terms) in nA, replacing the pumped step.
2. A comparison with γ fixed from independently measured strain direction and device orientation.
3. Half-wave-plate or quarter-wave-plate angle dependence and power dependence, with polarimetry at the sample.
4. Both current components relative to the crystal axes.
5. Photon-energy dependence.
6. Open-circuit photovoltage at 0.3, 4.2 and 10 K, and repeat sweeps with uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: device and twist angle | established |
| C-01: finite helicity-dependent current, 0.3–10 K | established |
| C-03: it is a circular photogalvanic current | established in part |
| C-05: zero plateau | established |
| D-03: it constrains the point group | established in part |
| D-04: lowered to C1 by strain and encapsulation | established in part |
| D-06: phases depend on symmetry (background) | established |
| E-01: BCD calculation matches the hole side | established in part |
| E-09: reveals a flat-band Berry curvature dipole | established in part (possible contribution only) |
| F-04: thermoelectric and helicity parts disentangled | established |
| F-05: all-optical probe of symmetry and quantum geometry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Normal incidence within 0.5 deg | 1 | Supported | — | Medium |
| A-02 | No linear light on the sample | 1 | Partially Supported | Minor | Medium |
| A-03 | Zero displacement field | 1 | Contradicted | Minor | High |
| A-04 | Heating and photodoping | 1 | Partially Supported | Minor | Medium |
| A-05 | Device and twist angle | 1 | Supported | — | Medium |
| B-01 | Resistance peaks | 1 | Partially Supported | Minor | High |
| B-02 | Photovoltage features | 1 | Supported | — | Medium |
| B-03 | Merino sign-preserving sawtooth | 1 | Supported | — | Medium |
| B-04 | Sharpening at lower T | 2 | Partially Supported | Minor | High |
| B-05 | Fermi-liquid trend | 2 | Unsupported | Minor | High |
| B-06 | Origin of sign bias | 1 | Contradicted | Minor | High |
| B-07 | 10 % bound on Seebeck error | 1 | Contradicted | Minor | High |
| B-08 | Mott relation agreement | 2 | Partially Supported | Minor | Medium |
| B-09 | Edge heating | 1 | Supported | — | High |
| C-01 | Finite helicity-odd current | 2 | Supported | — | Medium |
| C-02 | Dichroic heating excluded | 2 | Supported | — | Medium |
| C-03 | Identification as CPGE | 2 | Partially Supported | Major | Medium |
| C-04 | Sign changes at 0 and 1 | 1 | Contradicted | Minor | High |
| C-05 | Zero plateau | 2 | Supported | — | High |
| C-06 | Sharp onset to 10 K | 2 | Partially Supported | Minor | Medium |
| C-07 | Energy scale of onset | 3 | Unsupported | Minor | Medium |
| C-08 | Fermi-surface features | 2 | Partially Supported | Major | Medium |
| C-09 | Smearing at 10 K | 1 | Partially Supported | Minor | Medium |
| C-10 | Same CPGE at 10 K | 1 | Supported | — | High |
| C-11 | Particle-hole asymmetry | 2 | Supported | — | Medium |
| D-01 | Allowed point groups | 1 | Partially Supported | Minor | High |
| D-02 | D3 forbids CPGE | 1 | Supported | — | Medium |
| D-03 | CPGE constrains symmetry | 2 | Partially Supported | Major | Medium |
| D-04 | Lowered to C1 | 2 | Partially Supported | Major | Medium |
| D-05 | Structural origin | 1 | Supported | — | Medium |
| D-06 | Symmetry-dependent phases | 1 | Supported | — | Medium |
| E-01 | BCD matches hole side | 2 | Partially Supported | Major | Medium |
| E-02 | Remarkable agreement | 2 | Contradicted | Major | High |
| E-03 | Sign change at -2 | 1 | Contradicted | Major | High |
| E-04 | Calculated response small at -2 | 1 | Partially Supported | Minor | High |
| E-05 | Interband cannot account | 2 | Unsupported | Major | High |
| E-06 | Pumped population gives dc current | 3 | Contradicted | Major | High |
| E-07 | Pumped BCD equals equilibrium BCD | 2 | Contradicted | Major | High |
| E-08 | C1 permits a dipole | 1 | Supported | — | High |
| E-09 | Reveals a flat-band BCD | 3 | Partially Supported | Major | Medium |
| E-10 | Hartree scale exceeds kBT | 1 | Supported | — | Medium |
| E-11 | Shift current cancels | 1 | Contradicted | Minor | High |
| E-12 | Long thermalization time | 2 | Contradicted | Minor | High |
| E-13 | Theory explained Duan experiment | 1 | Partially Supported | Minor | Medium |
| E-14 | Hartree fails for photovoltage | 1 | Unsupported | Minor | High |
| E-15 | Tensor component identities | 1 | Contradicted | Cosmetic | High |
| F-01 | Zero-field unit-cell doubling | 3 | Unsupported | Minor | Medium |
| F-02 | SBCI meets IKS | 1 | Cannot Evaluate | Minor | Medium |
| F-03 | Uncapped samples more symmetric | 2 | Contradicted | Minor | High |
| F-04 | PTE and CPGE disentangled | 2 | Supported | — | Medium |
| F-05 | All-optical probe | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He et al., arXiv:2408.01599 | full_text | confirmed |
| C-002 | Persky et al., arXiv:2503.21750 | full_text | confirmed |
| C-003 | Pantaleón et al., arXiv:2204.09619 | full_text | confirmed |
| C-004 | Duan et al., arXiv:2201.09274 | full_text | confirmed |
| C-005 | Merino et al., arXiv:2402.11749 | full_text | confirmed |
| C-006 | Nuckolls et al., arXiv:2303.00024 | full_text | confirmed |
| C-007 | Ahn, Guo, Nagaosa, arXiv:2006.06709 | full_text | confirmed |
| C-008 | Ganichev and Prettl, arXiv:cond-mat/0304266 | full_text | confirmed |
| C-009 | Sodemann and Fu, arXiv:1508.00571 | full_text | confirmed |

## Appendix C: Limits of this review

- One pass by an AI model; no person has checked it.
- Cited works were read as arXiv preprints, by searching for the relevant passages; published versions were not opened.
- Refs. [1], [2], [5], [7], [10]–[13], [15]–[28], [30]–[34] were not read; many have no identifier check. The claims D-06 and D-01 were judged without opening their cited sources. "all" refers to the outside sources this review relies on, not to every reference of the paper.
- Values from figures were read by eye or from pixel positions; no raw data were available.
- The estimates (residual linear polarization, absorption, intraband dipole current) use assumed values; the photocurrent power is not stated in the paper, and each estimate is good to an order of magnitude at best.
