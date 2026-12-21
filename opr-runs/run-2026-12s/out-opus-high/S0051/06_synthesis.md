# Review of "Interface engineering of spin triplet Cooper pairs for spin-valve implementation"

| | |
|---|---|
| Paper | arXiv:2609.24803, version v2 (26 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Nb/Pt/Ni/Pt/Nb vertical nanopillars grown on deliberately roughened Nb show, at 2 K, a hysteretic two-level resistance that switches at the Ni switching field and reverses sign with the bias current, with ΔR ≈ 0.4 Ω, while smooth-interface devices show nothing within ≈1 mΩ. It interprets this as a spin valve formed by the Ni moment and a current-induced spin moment of triplet Cooper pairs in Pt, enabled by roughness-induced Rashba coupling and an out-of-plane Ni component. The observations hold: the switching, its sign reversal with current in two devices, and the rough/smooth contrast are clearly shown. The interpretation does not: no measurement in the paper isolates a Pt spin moment or a triplet origin from ordinary mechanisms with the same symmetry, and the single most important reason is that the rough devices reach 2 K through a broad transition onto a ≈0.4 Ω residual, six times the smooth devices', and their 2 K resistance swings between ≈0.02 and ≈0.68 Ω with field, so that a ΔR larger than the whole normal barrier's estimated resistance points to switching of partly superconducting regions, which every untested alternative can produce.

**In plain language.** The authors built tiny stacked devices of a superconductor, platinum and nickel and found that, when the layers are rough, the electrical resistance flips between two values as the nickel magnet flips, and the direction of the flip depends on which way the current runs. They say this is because pairs of electrons carrying spin build up in the platinum. The measurements of the flip are convincing, but the paper does not rule out more ordinary explanations, such as the nickel's magnetic field changing how much of a partly superconducting device is superconducting, and it never measures the spin in the platinum directly.

## 2. What the paper establishes

- Rough-interface devices show large, clean resistance steps at 2 K (C-03), with opposite step directions on the two sweeps (C-04), at fields consistent with the Ni switching fields (C-06); ΔR is ≈0.42 Ω for one current sign and ≈0.32 Ω for the other (C-07, as a measured value).
- The step changes sign when the bias current is reversed, in two devices (C-08), and the effect falls about sixfold between 2 and 4 K (C-10).
- Three smooth-interface devices with Ni 20–35 nm show no switching at 2 K within ≈1 mΩ (C-02), while showing the ordinary Ni MR at 10 K and a flat ≈0.07 Ω residual below ≈7 K (C-01). The rough/smooth contrast is therefore at least a factor of 400.
- The growth design changes one parameter (bottom-Nb Ar pressure), with a well-described vacuum procedure; it produces rougher films (A-01) and visibly wavy barriers in the devices (A-02, A-06), and broader 10 K MR peaks (A-07). Ni is in-plane magnetized (A-05).
- Tc of all Nb/Pt/Ni trilayers is 0.17–0.39 K below that of a Nb/Ni bilayer (B-01).
- The literature on triplet generation conditions is cited accurately (B-06, E-05), the µSR evidence for SO-generated triplets at Pt/Nb is cited accurately (B-04, in part), and the earlier ≈1 mΩ result is reported correctly (E-02, value).
- Methods done well: the FIB fabrication sequence is given step by step; every device shown is imaged by SEM; raw R(H) branches are shown for the headline ΔR curve, so the subtraction can be checked (it agrees); fitted lines are labelled as guides to the eye.

## 3. Main problems

### 3.1 Critical

#### I-1: The triplet spin-moment mechanism is not distinguished from ordinary mechanisms with the same symmetry (D-01, E-04, C-05, D-03, D-04, D-08, E-03)

What is observed is a resistance term odd in the Ni magnetization and odd in the current. The rough device's R(H) in Fig. 4(a) violates R(H, M) = R(−H, −M) by ≈0.5 Ω (forward at −150 mT ≈0.61 Ω vs reverse at +150 mT ≈0.12 Ω; group C), which in linear two-terminal transport Onsager reciprocity forbids [C-010]; it signals a current-nonlinear term, a Hall-like admixture or an offset in R = V/I. Unidirectional spin-Hall magnetoresistance gives exactly this I-odd, M-odd form in Pt/ferromagnet bilayers [C-009]; a superconducting diode or magnetochiral response in the resistive state, with Ni as the field source, does too (the authors' earlier work reports a diode effect in Nb/Pt pillars [C-002]); ferromagnet switching changes the resistance of a superconductor in its transition [C-011]. The paper tests none of these. It does not state the bias current, its dependence, DC or AC, or the terminal configuration (Topic 4). The current-set direction of MS (D-03) is a premise from [34], which itself assumes it from theory [C-002]; the theory cited, [18], is for a lateral 2D contact with k-linear SOC [C-001]. The exclusion of an ordinary spin-Hall effect (D-08) rests on two arguments that fail: Pt's normal electrons do not grow in number between 2 and 4 K, and ΔR's fall tracks the resistive transition (D-09); and in this vertical geometry ordinary spin-Hall accumulation at the Pt/Ni interface also needs roughness, so smooth devices are no control for it (D-10). Field- and current-dependence of the resistance level is shown (E-03, narrower form), but not independent switching of a Pt moment, and the significance claim (E-04) rests on the mechanism. **Would resolve it:** ΔR versus bias current magnitude and sign with raw ±I branches; the same measurement above Tc; rough pillars with Pt replaced by Cu.

#### I-2: The rough/smooth contrast is confounded by the superconducting state, and conversion efficiency is never measured (D-05, D-12)

At 2 K the smooth devices sit on a flat ≈0.07 Ω residual (Fig. S1a,c) while the rough devices reach a ≈0.4–0.45 Ω residual below ≈3 K only after a broad transition from ≈8.3 K (Fig. S2a,b), and at 2 K their resistance varies between ≈0.02 and ≈0.68 Ω with field (Fig. 4a), whereas the smooth devices' 2 K R(H) is flat within ≈0.2 mΩ (Fig. S1b,d). The rough bottom Nb was grown at ten times higher pressure, which changes Nb microstructure (Topic 1). Any mechanism that needs a field-sensitive, partly superconducting state at the measuring temperature therefore appears only in rough devices. No quantity measuring singlet–triplet conversion is reported for any device, so "the magnitude ... depends on the efficiency of singlet-triplet Cooper pair conversion" (D-05) has no direct support, and the explanation of the smooth-device null by the absence of interface SOC and out-of-plane Ni (D-12) rests on two effects that were not measured (I-4). **Would resolve it:** comparing rough and smooth devices at matched R/Rn, and R(T) of rough and smooth Nb tracks without Ni.

### 3.2 Major

#### I-3: The size of ΔR exceeds what the normal barrier could change, and the AP/P label presupposes the mechanism (C-07)

A barrier of Pt 30 nm and Ni 20 nm over ≈6 × 10⁻¹⁴ m², with resistivities 42 and 33 nΩm and four interfaces of 2AR ≈ 0.1–3 fΩm² (the range Bass & Pratt tabulate for non-magnetic metal pairs; F/N values are not tabulated) [C-012], has R ≈ 0.035–0.13 Ω (≈0.2 Ω allowing three-times-higher film resistivity), matching the smooth devices' ≈0.07 Ω residual. ΔR ≈ 0.42 Ω means AΔR ≈ 25 fΩm², three to twelve times the entire barrier's AR (twice, with film resistivities tripled); the forward branch also dips to ≈0.02 Ω, below the barrier's normal resistance (Fig. 4a). A spin-dependent scattering change cannot exceed the resistance it modulates, so the switching most likely changes the resistance of superconducting parts of the circuit. The authors' earlier Pt(5)/Ni(20) pillar had a 4.8 K junction resistance of ≈0.42–0.49 Ω that they attribute mainly to the Ni–Pt bilayer [C-002], which might be offered as a larger barrier resistance; but the smooth Ni 20 nm device of this paper, the same stack and nominal area, sits at ≈0.07 Ω (Fig. 4a, right axis; Ni 30 and 35 nm devices ≈0.075 Ω, Fig. S1), and the rough device's forward branch falls to ≈0.02 Ω, so the objection does not remove the discrepancy. The value is also followed by "[34]", which reports only ≈1–1.7 mΩ [C-002]. **Would resolve it:** the pillar's area and normal-state junction resistance, and ΔR versus current.

#### I-4: Roughness-induced Rashba coupling and out-of-plane Ni moment are inferred, not measured (A-08, A-04, D-07)

No SOC-sensitive measurement is shown. The stated reason that a flat interface has no Rashba term (E × p vanishes because E and the current are parallel) identifies electron momentum with the current direction; the theory the paper relies on keeps finite Rashba terms for flat interfaces in exactly this transversal geometry [C-003], and SO-generated triplets have been observed in Pt/Nb thin films grown without any reported roughening [C-008]. The out-of-plane Ni component is inferred from a higher in-plane closure field in one stack each (A-03), with no out-of-plane loop; both stacks have the same in-plane remanence within ≈0.02 (Fig. 2c). The cited test of the canted-magnetization condition in Pt-based junctions found no triplets [C-004]. **Would resolve it:** out-of-plane M(H) of both stacks; an SOC-sensitive measurement (weak antilocalization, spin pumping) on rough and smooth Nb/Pt.

#### I-5: The evidence for triplet formation is a cross-sample Tc difference without references (B-02, D-02)

Fig. 1 compares six trilayers (Nb 40 nm, Ni 100 nm) against one Nb/Ni bilayer, without a bare Nb or Nb/Pt reference, and on films that are not the device stack. The cited works detect triplet drainage by same-sample configuration or angle dependence [C-005], [C-006], [C-007]. Inverse proximity into Pt and different interface transparencies are not excluded. Triplets in the devices themselves (D-02) are asserted. **Would resolve it:** same-run Nb and Nb/Pt Tc references, or Tc versus Ni magnetization direction.

#### I-6: The "order of magnitude" enhancement over earlier devices is a factor ≈400 between different stacks and temperatures (E-01)

The paper's own numbers, ≈1 mΩ and ≈400 mΩ (p. 5), give a factor ≈400, not ten. That understates rather than overstates the size; the finding is about the comparison and the attribution. The earlier device was Nb/Pt(5 nm)/Ni(20)/Nb at 4.8 K and ±150 µA [C-002]; here Pt is 15 nm on both sides, at 2 K and an unstated current. The earlier device's roughness is not given, so the attribution to "slight increase in the interfacial roughness" is not isolated. **Would resolve it:** both interface types in the same stack at the same temperature and current.

## 4. Minor and cosmetic points

- A-03: saturation fields 130/90 mT have no stated criterion; the read closure fields are ≈140–150 and ≈100–120 mT; one sample each.
- A-09: Methods say Nb 160 nm "in all cases"; the Fig. 3 caption gives Nb 120 nm for the headline devices.
- B-03: the Tc rise with Pt thickness holds for 3–15 nm only; 20 nm falls by ≈0.08 K; one film per thickness.
- B-04: "experimentally proved" is stronger than the sources: [31] calls its spin-pumping result "most likely" a triplet spin supercurrent [C-013], [33] is a magneto-transport, not a magnetization, study [C-016], and [32] was not opened [C-015]; [30] supports the µSR part [C-008].
- B-05: ref. [18] predicts edge and in-plane polarization for a 2D lateral contact with k-linear SOC, not for Josephson junctions in general.
- B-07: the broad transition of rough devices "could be" triplet drainage; Nb grown at higher pressure explains it equally well.
- C-09: the 40 nm Ni device (S2d) has a different ΔR shape and no −I data; temperature unstated.
- D-06: "consistent with" Rashba-enhanced conversion is true but not discriminating.
- D-09, D-10: the two arguments for excluding an ordinary spin-Hall effect fail (folded into I-1).
- D-11: switching without zero resistance is shown, but resistance below the barrier's normal value suggests partial coupling; I–V curves at 2 K would settle it.
- E-02: the earlier device's "relatively smoother interface" is not documented.
- ΔR magnitude differs between +I and −I by 25–50 % (Fig. 4d, S2c), not discussed.
- Fig. 4(d): three of five temperatures are unlabelled; bias magnitude never given.
- Cosmetic: Fig. 1 is called "Figure 2" in the text (p. 2); AFM is said to be in "the inset of Fig.2(a)" (it is in 2c); Fig. 3 caption labels SEM as (a),(b) and MR as (c),(d), the figure and text as (a),(c) and (b),(d); Fig. 1 inset axis "R(Ω)" is normalised; Methods give deposition "at ∼1 Pa" though smooth samples' bottom Nb was at ≈0.1 Pa; the 400 mΩ value carries the citation "[34]"; typographical errors ("Copper pairs", "Dresselhause", "can be excludes", "These results demonstrates").

## 6. References

Opened in full and supporting their use: [28] (condition and null result) [C-004], [30] (µSR triplets at Pt/Nb; the review's description of its films as "flat" was corrected) [C-008]. Abstract only, supporting in part: [31] (spin pumping, "most likely" a triplet spin supercurrent) [C-013]; [33] (Nb/Pt spin-valve effect by magneto-transport) [C-016]. Supporting in part: [18] (prediction exists, for lateral 2D contacts with k-linear SOC) [C-001]; [34] (reports ≈1 mΩ; asserts but does not measure a current-set spin moment; does not contain the 400 mΩ value placed after it) [C-002]; [27] (conditions as stated; but it keeps finite Rashba terms at flat interfaces, against the paper's premise) [C-003]; [35], [36], [42] (triplet Tc effects, but by same-sample configuration or angle dependence) [C-005], [C-006], [C-007]. Outside sources brought in for alternatives and inputs: Avci et al. [C-009], Tokura & Nagaosa [C-010], Rusanov et al. [C-011], Bass & Pratt [C-012], Linder & Robinson [C-014]. Not opened (records checked only, unverified): [32] [C-015], [38] [C-017], [39] [C-018], [40] [C-019], [25] [C-020], and [41], [37], [29], [43], none of which a verdict rests on. All 35 paper references with identifiers match their bibliographic records; none carries a notice.

## 7. Methods

Growth (Topic 1) is a clean one-variable design with well-controlled vacuum, but the rough condition is not shown to change only roughness. Magnetometry (Topic 2) is in-plane only, one stack each, so canting is not demonstrated. Fabrication (Topic 3) is described in repeatable detail and every device is imaged; the active area and junction resistance are missing. Transport (Topic 4) omits the bias current, its dependence and the measurement configuration, which is the central gap for a current-induced claim. Controls (Topic 5) compare devices in different superconducting states and omit Pt-free, Ni-free and above-Tc tests. Processing (Topic 6) is simple and checkable for the headline curve, but raw ±I branches are missing and the reciprocity-violating background is not discussed. Replication (Topic 7): three devices of each type, counts and selection not stated. Data (Topic 8): on request only.

## 8. What would settle the open questions

1. **(Resolves I-1, I-3)** ΔR versus bias current over a decade, both signs, with raw R(H) branches, and the stated measurement configuration.
2. **(Resolves I-1, I-2)** The same R(H) on rough pillars at T > Tc (or with Nb replaced by a normal metal), and on rough pillars with Pt replaced by Cu.
3. **(Resolves I-2)** Rough and smooth devices compared at matched R/Rn, and R(T) of rough and smooth Nb tracks without Ni.
4. Pillar area and normal-state junction resistance, giving AΔR and ΔR/R (I-3).
5. Out-of-plane and angle-dependent magnetometry of both stacks at 2 K, and an SOC-sensitive measurement on rough and smooth Nb/Pt (I-4).
6. Same-run Nb and Nb/Pt Tc references, or Tc versus Ni orientation (I-5).
7. Both interface types in the same stack at the same temperature and current (I-6).

Items 1–3 are the smallest set that would resolve the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: roughness gives an out-of-plane Ni component | established in part |
| A-08: roughness introduces Rashba SOC at Nb/Pt | established in part |
| C-02: no response in smooth devices | established |
| C-03: pronounced switching in rough devices | established |
| C-05: opposite switching is a spin-valve signature | established in part |
| C-07: ≈400 mΩ between AP and P | established in part |
| C-08: switching reverses with bias current | established |
| D-01: triplet spin moment plus Ni gives a spin valve | not established |
| D-05: magnitude depends on conversion efficiency | not established |
| E-01: order-of-magnitude enhancement from slight roughness | established in part |
| E-03: control by field or by current | established in part |
| E-04: novel approach using triplet pairs | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nb roughness at two pressures | 1 | Supported | none | High |
| A-02 | Roughness propagates through the stack | 1 | Supported | none | Medium |
| A-03 | Saturation fields 130 mT vs 90 mT | 1 | Partially Supported | Minor | Medium |
| A-04 | Out-of-plane magnetization component at the rough interface | 2 | Partially Supported | Major | Medium |
| A-05 | In-plane anisotropy of the 20 nm Ni | 1 | Supported | none | Medium |
| A-06 | Rough device visibly rougher in SEM | 1 | Supported | none | High |
| A-07 | Broader 10 K MR in the rough device | 1 | Supported | none | Medium |
| A-08 | Roughness introduces finite interfacial Rashba SOC at Nb/Pt | 2 | Partially Supported | Major | Medium |
| A-09 | Layer thicknesses fixed at Nb 160 nm, Pt 15 nm | 1 | Contradicted | Minor | High |
| B-01 | Tc of trilayers below the Nb/Ni bilayer | 1 | Supported | none | High |
| B-02 | Tc suppression confirms triplet formation in Pt | 2 | Unsupported | Major | Medium |
| B-03 | Rising Tc with Pt thickness reflects weaker exchange field | 2 | Partially Supported | Minor | Medium |
| B-04 | Triplet pairing at Nb/Pt proved by µSR, spin pumping, magnetization | 1 | Partially Supported | Minor | Medium |
| B-05 | Theory predicts ↑↑/↓↓ separation in current-carrying Josephson junctions | 1 | Partially Supported | Minor | High |
| B-06 | Rashba-only SOC requires in-plane and out-of-plane magnetization | 1 | Supported | none | High |
| B-07 | Delayed transition of rough devices may signal singlet drainage | 2 | Unsupported | Minor | Medium |
| C-01 | Smooth devices have a flat R(T) below the electrode transition | 1 | Supported | none | High |
| C-02 | Smooth devices' 2 K MR is featureless | 1 | Supported | none | High |
| C-03 | Rough devices' 2 K MR shows pronounced switching | 1 | Supported | none | High |
| C-04 | Switching opposite in forward and reverse sweeps | 1 | Supported | none | High |
| C-05 | Opposite switching is a clear signature of a spin valve | 2 | Partially Supported | Major | Medium |
| C-06 | Switching concurrent with the Ni switching field | 1 | Supported | none | Medium |
| C-07 | ≈400 mΩ between AP and P states | 2 | Partially Supported | Major | Medium |
| C-08 | Switching direction reverses with bias current | 2 | Supported | none | Medium |
| C-09 | Same feature reproducible across Ni thicknesses | 1 | Partially Supported | Minor | High |
| C-10 | Effect diminishes rapidly with temperature | 1 | Supported | none | High |
| D-01 | Current-induced triplet spin moment plus Ni moment gives a spin valve | 3 | Unsupported | Critical | Medium |
| D-02 | Triplet polarization induced in Pt in the devices | 2 | Unsupported | Major | Medium |
| D-03 | MS direction fixed by current, independent of Ni | 2 | Unsupported | Major | Medium |
| D-04 | Reversing the current reverses MS | 2 | Unsupported | Major | Medium |
| D-05 | Effect size depends on singlet–triplet conversion efficiency | 2 | Unsupported | Critical | Medium |
| D-06 | Valve-like behaviour only in rough devices is consistent with Rashba-enhanced conversion | 2 | Partially Supported | Minor | Medium |
| D-07 | Rough devices satisfy the canted-magnetization condition | 2 | Unsupported | Major | Medium |
| D-08 | An ordinary spin-Hall contribution can be excluded | 2 | Unsupported | Major | Medium |
| D-09 | Temperature dependence excludes a quasiparticle spin-Hall effect | 2 | Unsupported | Minor | Medium |
| D-10 | A bulk spin-Hall effect would also appear in smooth devices | 2 | Unsupported | Minor | Medium |
| D-11 | Josephson coupling across the stack is not required | 2 | Partially Supported | Minor | Medium |
| D-12 | Smooth devices lack both roughness effects, excluding a spin-valve response | 2 | Unsupported | Major | Medium |
| E-01 | Slight roughness gives an order-of-magnitude enhancement | 2 | Partially Supported | Major | High |
| E-02 | Earlier Nb/Pt/Ni/Nb junctions gave ≈1 mΩ | 1 | Partially Supported | Minor | High |
| E-03 | The spin valve can be controlled by field or by current | 2 | Partially Supported | Major | Medium |
| E-04 | A novel approach to using spin-polarized triplet pairs in spintronics | 3 | Unsupported | Critical | Medium |
| E-05 | Satchell et al. saw no triplet signature with canted Co/Ni | 1 | Supported | none | High |
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mal'shukov & Chu, PRB 78, 104503 (2008) [18] | full_text | confirmed |
| C-002 | Nayak et al., arXiv:2605.17066 (2026) [34] | full_text | confirmed |
| C-003 | Bergeret & Tokatly, PRB 89, 134517 (2014) [27] | full_text | confirmed |
| C-004 | Satchell, Loloee & Birge, PRB 99, 174519 (2019) [28] | full_text | confirmed |
| C-005 | Flokstra et al., PRB 91, 060501(R) (2015) [35] | full_text | confirmed |
| C-006 | Singh et al., PRX 5, 021019 (2015) [36] | full_text | confirmed |
| C-007 | Banerjee et al., PRB 97, 184521 (2018) [42] | full_text | confirmed |
| C-008 | Flokstra et al., Nat. Commun. 14, 5081 (2023) [30] | full_text | corrected (the review had called its films "flat"; the source says nothing about roughness) |
| C-009 | Avci et al., Nat. Phys. 11, 570 (2015) | full_text | confirmed |
| C-010 | Tokura & Nagaosa, Nat. Commun. 9, 3740 (2018) | full_text | confirmed |
| C-011 | Rusanov, Hesselberth, Aarts & Buzdin, PRL 93, 057002 (2004) | full_text | confirmed |
| C-012 | Bass & Pratt, J. Phys.: Condens. Matter 19, 183201 (2007) | full_text | confirmed |
| C-013 | Jeon et al., Nat. Mater. 17, 499 (2018) [31] | abstract | confirmed (hedged: "most likely") |
| C-014 | Linder & Robinson, Nat. Phys. 11, 307 (2015) | full_text | confirmed |
| C-015 | De Vasconcellos Neto et al., ACS Appl. Nano Mater. 9, 8227 (2026) [32] | metadata | unverified |
| C-016 | Paschoa et al., Appl. Phys. Lett. 124, 222602 (2024) [33] | abstract | confirmed |
| C-017 | Rao et al., Thin Solid Films 805, 140503 (2024) [38] | metadata | unverified |
| C-018 | Stoeffler & Gautier, PRB 44, 10389(R) (1991) [39] | metadata | unverified |
| C-019 | Basumatary et al., Micro Nanostruct. 174, 207491 (2023) [40] | metadata | unverified |
| C-020 | Bergeret & Tokatly, PRL 110, 117003 (2013) [25] | metadata | unverified |

## Appendix C: Limits of this review

- The paper's data were read off plots (300–400 dpi crops); no raw data were available. Reading uncertainties are given where values are used.
- The bias current, measurement configuration and device areas are not stated in the paper; the size estimate (I-3) uses the stated "typical" 300 × 200 nm area and literature resistivities, and is sensitive linearly to both.
- Citation verification is partial. Of the twenty outside sources, [31] (C-013) and [33] (C-016) were read only as abstracts, in Phase 7. [32] (C-015), [38] (C-017), [39] (C-018), [40] (C-019) and [25] (C-020) are unverified: only their records were checked, and the review describes them from their titles only. The part of B-04 that rests on [32], the use of [38] as the paper's own source for pressure-dependent Nb microstructure (B-07, Topic 1), the description of [39] and [40] as other systems (A-04), and the description of [25] (B-03) rest on those records. No verdict of Contradicted and no Critical severity rests on them. [37], [41], [29] and [43] were cited only as the paper's references, and their records were checked in Phase 1.
- The supplementary material is inside the PDF (Figs. S1, S2) and was read; no further supplementary items are referred to.
- The symmetry argument against a net current-set in-plane moment from isotropic roughness (D-01) is the reviewer's reasoning, not a sourced result.
- Section 5 (concerns at intake) is omitted: this was a standard review with no concerns.
