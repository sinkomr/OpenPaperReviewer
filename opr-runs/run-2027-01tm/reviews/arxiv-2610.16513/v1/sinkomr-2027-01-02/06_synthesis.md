# Review of "Optically driven ultrafast lattice contraction in a topological crystalline insulator"

| | |
|---|---|
| Paper | arXiv:2610.16513v1 |
| Notices on the paper | none found on the arXiv listing (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the lattice constant of Pb1−xSnxSe by XRD and the response of its surface state to a pump pulse by tr-ARPES. It reports that no gap opens, and attributes this to a −0.45 pm lattice contraction in under 1 ps that originates from band inversion. The static data, the electronic temperature, the absence of a resolved gap and a small outward shift of the momentum branches are supported. The contraction is not: an in-plane lattice constant cannot change within a picosecond when a pump spot far wider than the absorption depth excites a bulk crystal, as the paper's own ref. 28 notes. The explanation built on the contraction falls with it, and the calculated map offered for the band-inversion mechanism does not change sign at the inversion boundary.

**In plain language.** The authors shine a short laser pulse on a crystal and watch its electrons. They conclude that the crystal shrinks almost instantly. The measurement does not look at the atoms, and sideways shrinking that fast is not physically possible in this set-up. Something did change in the electrons, but its cause is still open.

## 2. What the paper establishes

- The lattice constant varies smoothly with temperature and tin content, and the empirical model reproduces it (A-01, A-02).
- Reported transition temperatures for x = 0.19-0.37 correspond to a = 6.073 Å within a 0.67 pm spread (A-03). This is a useful empirical coordinate.
- The pump heats the electrons to about 1500 K, after a short non-thermal stage (B-01, B-02), and no gap is resolved at any delay shown, while equilibrium heating does open one (B-03, B-04, B-05). The state at 120 K shows no resolved gap (B-06).
- The two momentum branches at 0.19 eV move apart by a few 10⁻³ Å⁻¹ and recover over several picoseconds (C-01). This is a clear observation.
- Orbital character inverts near the gap in the inverted phase (D-01), and an earlier study also saw no gap in undoped films (D-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The inferred contraction is not a lattice measurement and cannot be in-plane (C-03, C-04, C-07, D-04)

The surface Brillouin zone changes only if the in-plane lattice constant does. Sound travels about 3 nm in 1.1 ps and needs tens of nanoseconds to cross a 50-100 µm pump spot (estimate, assumed velocity 3 km/s and spot size; the paper gives neither). So the layer is held laterally by its surroundings, whether the stress is thermal or electronic, and for any optical spot size. Ref. 28 says this for the same material family [C-003], as does a review of ultrafast strain [C-004]. The X̄ shift (about 4×10⁻⁴ Å⁻¹, small and without an uncertainty) therefore needs another explanation: lateral pump-induced fields, fit bias, or something not yet identified. The −0.45 pm comes from a different quantity, the change of branch separation, converted with an equilibrium relation; electrons and phonons can change that separation with the atoms fixed. The absence of in-plane expansion is likewise expected. A near-surface out-of-plane change is not excluded, but nothing shows one. Resolution: time-resolved diffraction.

#### I-2: The explanation for the missing transition is not established (C-08)

At 120 K the sample sits 1.45 pm (130 K of equilibrium heating) below ac. The paper estimates no lattice temperature rise. The review's estimate, for unknown absorption depth d:

| d (nm) | 15 | 20 | 50 | 100 |
|---|---|---|---|---|
| lattice ∆T (K) | 112-157 | 84-117 | 34-47 | 17-23 |

(∆T = F(1−R)/(C·d), F = 0.5 mJ/cm², R = 0.3-0.5 assumed, C ≈ 1.5 J/cm³K.) Unless d is very shallow, heating may fall short of ac with no contraction at all. These are rough estimates, not measurements.

#### I-3: The band-inversion mechanism is not shown, and the stated trend differs from Fig. 5c (D-02, D-03, D-05)

Fig. 5c changes sign along a diagonal in composition and excitation density, not at x = 0.15: part of the normal-insulator range contracts at low excitation, weakly but about as much as just across the line. (The crossover to expansion at high excitation is stated in the paper and is not counted against it.) At the studied composition and plausible excitation densities (0.01-0.08 per cell) the calculated contraction is about 0.01-0.14 pm, and nowhere on the map does it exceed about 0.25 pm there, below 0.45 pm. Spin-orbit coupling is not mentioned, no DFT band structure or charge analysis is shown, and the calculation relaxes the lattice in all directions, which is not available within 1 ps. The general statement about band-inverted materials rests on this.

### 3.2 Major

#### I-4: Lattice constant is a good correlate, not a demonstrated sole control (A-04, C-02)

The collapse is empirical, yet p. 5 says the phase diagram can be parameterized in terms of a alone. Ref. 26, the source of the spectroscopic data, states that dilatation gives only about half of the temperature variation of the gap in lead salts [C-001]. The ∆k(a) points depart from the fitted line by up to 0.0039 Å⁻¹ (0.42 pm), comparable to the signal read from it. Strain or pressure at fixed composition and temperature would test it.

#### I-5: The two supporting arguments for the contraction are not independent tests (C-05, C-10)

The two estimates (0.45 and 0.35 pm) are the half-difference and half-sum of the same two fitted curves under one assumption. They use different conversions, so their rough agreement checks consistency within that assumption, not the assumption itself. The tight-binding model is given the measured X̄ curve as input.

## 4. Minor and cosmetic points

- A-05: crystal-field splitting is asserted, not tested.
- C-06: the photovoltage argument covers a uniform normal field only; its timescale argument conflicts with the 7-9 ps recovery observed.
- C-09: tight-binding shifts are 35-55% of the measured ones.
- Fig. 1b places the studied point in the "TCI massive" region of ref. 27, never discussed [C-002].
- Fig. 3e caption: the fit covers t > 1.1 ps, not t < 1.1 ps. S1 caption swaps region colours. S3d legend should give the mean of δk− and δk+. No uncertainties on ∆a, δk or Te. No data or code statement.
- The abstract says "within less than 1 ps"; the maximum is at 1.1 ps.

## 6. References

Refs. 26, 27 and 28 support their uses in part or in full (26 in part: it does not make the gap a function of a alone). Ref. 28 also states the lateral-strain restriction that the paper's central inference runs against. Refs. 30-34, cited for earlier contraction reports, and the other references were checked at most as records.

## 7. Methods

The XRD analysis is reproducible from the printed model. The tr-ARPES data resolve the branch separation well. Gaps: no fit uncertainties, one fluence and one composition with no control, no absorbed-energy estimate, no structural probe, and incomplete DFT description.

## 8. What would settle the open questions

1. Time-resolved X-ray or electron diffraction of in-plane and out-of-plane spacings under the same pump. (Resolves I-1 and I-2.)
2. DFT with spin-orbit coupling, shown bands, convergence and the experimental δ; switch inversion at fixed composition. (Resolves I-3.)
3. X̄ midpoint at two opposite X̄ points, two spot positions and several fluences.
4. The same tr-ARPES on a non-inverted composition.
5. Absorption depth, absorbed fluence and a lattice-temperature estimate.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: a at Tc lies within 0.68 pm around 6.073 Å | established |
| A-04: lattice constant is the key control parameter | established in part |
| B-03: no gap opening despite high Te | established |
| C-03: X̄ shift means lattice contraction | contradicted |
| C-04: ∆a ≈ −0.45 pm within 1 ps | contradicted |
| C-08: contraction explains the missing transition | not established |
| D-03: origin in band inversion | contradicted |
| D-05: general mechanism | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | linear a(T) | 1 | Supported | none | Medium |
| A-02 | model a(x,T) | 1 | Supported | none | High |
| A-03 | ac = 6.073 Å | 2 | Supported | none | Medium |
| A-04 | a is control parameter | 2 | Partially Supported | Major | Medium |
| A-05 | crystal-field mechanism | 2 | Unsupported | Minor | Medium |
| B-01 | Te and decay | 1 | Supported | none | Medium |
| B-02 | non-thermal regime | 1 | Supported | none | High |
| B-03 | no gap | 2 | Supported | none | High |
| B-04 | Te alone insufficient | 2 | Supported | none | Medium |
| B-05 | static gap above Tc | 1 | Supported | none | High |
| B-06 | gapless at 120 K | 1 | Supported | none | Medium |
| C-01 | branches move out | 2 | Supported | none | Medium |
| C-02 | ∆k as proxy | 2 | Partially Supported | Major | High |
| C-03 | X̄ shift, contraction | 3 | Contradicted | Critical | High |
| C-04 | −0.45 pm | 3 | Contradicted | Critical | High |
| C-05 | independent estimates | 2 | Unsupported | Major | High |
| C-06 | no SPV k shift | 2 | Partially Supported | Minor | Medium |
| C-07 | nonthermal mechanism | 3 | Unsupported | Major | High |
| C-08 | explains no transition | 3 | Unsupported | Critical | High |
| C-09 | TB reproduces shifts | 2 | Partially Supported | Minor | High |
| C-10 | TB links to contraction | 2 | Unsupported | Major | High |
| D-01 | orbital inversion | 1 | Supported | none | Medium |
| D-02 | DFT NI vs TCI | 2 | Contradicted | Major | High |
| D-03 | band-inversion origin | 3 | Contradicted | Critical | Medium |
| D-04 | in-plane contraction in 3D | 3 | Contradicted | Major | High |
| D-05 | general mechanism | 3 | Unsupported | Critical | High |
| D-06 | earlier null result | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wojek et al. 2014 | full_text (preprint) | confirmed |
| C-002 | Wojek et al. 2015 | full_text (preprint) | confirmed |
| C-003 | Mogi et al. 2024 | full_text (preprint) | confirmed |
| C-004 | Mattern et al. 2023 | full_text (preprint) | confirmed |
| C-005 | Yang et al. 2013 | full_text (preprint) | confirmed |
| C-006 | Boschini et al. 2024 | full_text (preprint, Sec. VI) | confirmed |
| C-007 | JCGM 100:2008 | metadata | unverified |
| C-008 | ARRIVE 2.0 | metadata | unverified |
| C-009 | FAIR principles | metadata | unverified |

## Appendix C: Limits of this review

- C-007 to C-009 are general reporting benchmarks, not opened; no verdict rests on them.
- Fig. 5c values were sampled against its colour bar (about ±2×10⁻⁵); no numerical data were available.
- Refs. 26-28 and the review's sources were read as preprints; the Critical finding I-1 rests in part on preprint versions and also on the geometry argument from the paper itself.
- Refs. 22, 24, 30-35 and 38 were not read.
- The pump spot size, absorption depth and work function are not given in the paper; estimates assume values as stated. Optical constants of PbSe at 1.04 eV were not obtained.
- Values read from figures carry the reading errors stated. Raw data were not available.
