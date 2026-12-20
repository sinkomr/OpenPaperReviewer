# Review of "Interface engineering of spin triplet Cooper pairs for spin-valve implementation"

| | |
|---|---|
| Paper | arXiv:2609.24803, version v2 (26 Sep 2026); D. Nayak, A. Sahoo, P. K. Sahoo, K. Senapati |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-20) |
| Review | standard; 2026-12-20 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that vertical Nb/Pt/Ni/Pt/Nb nano-pillars grown with deliberately rough interfaces show, at 2 K, a hysteretic resistance step of up to about 0.4 Ω when the Ni layer reverses, that the step changes sign with the polarity of the bias current, and that nominally identical smooth-interface devices show nothing. It attributes the step to a spin valve formed by the Ni moment and a current-induced spin moment of triplet Cooper pairs in the Pt. The observations hold: they are shown in three rough and three smooth devices (D-02, D-04, D-06, D-07). The attribution is not established (E-01). The single most important reason is in the paper's own Fig. 4(a): the step is about six times the entire resistance of the same Pt/Ni/Pt barrier in the smooth devices (0.42 Ω against 0.07 Ω), and it rides on a large field-odd background that the text does not mention, in devices that are not fully superconducting at 2 K. The same device falls to 0.02 Ω on the same sweep, so a change of that size is not a change of spin-dependent scattering in a normal barrier; it is a change in the resistive state of the superconducting parts, for which the stray field of the Ni and current-direction-dependent transport are ordinary explanations that the paper does not test. The bias current is never stated and no current-voltage curve is shown. The supporting argument from film Tc (B-02) has no control, and the two properties the roughness is said to create, Rashba coupling and an out-of-plane Ni moment, are not measured (C-04, C-06).

**In plain language.** The authors built tiny stacked devices from a superconductor, platinum and nickel, and found that when the layers are made rough, the electrical resistance jumps between two values depending on which way the nickel is magnetised and which way the current flows. That measurement looks sound. Their explanation is that the current creates a small magnetic moment in the platinum, carried by an unusual kind of superconducting electron pair, which then acts like the second magnet of a magnetic valve. The paper's own numbers do not fit that picture well, because the jump is several times larger than the whole resistance of the layers where the valve effect would happen, and simpler explanations involving the nickel's own magnetic field acting on a superconductor that is not fully superconducting were not ruled out. The effect is real and may be useful, but its cause is open.

## 2. What the paper establishes

- **A large, reproducible, history-dependent resistance step in rough devices at 2 K (D-04, D-09).** Fig. 4(a) shows steps of about 0.25-0.3 Ω, upward on the forward and downward on the reverse field sweep, giving a difference of 0.42 ± 0.02 Ω between the branches; two further rough devices show 0.13-0.26 Ω.
- **The step changes sign with bias polarity (D-06)**, in two devices, and **falls about fivefold between 2 K and 4 K (D-07)**.
- **A clean null in smooth devices (D-02).** Three smooth devices are flat within about 0.2-2 mΩ at 2 K, while showing ordinary Ni magnetoresistance at 10 K. Their R(T) is flat at about 0.07 Ω below 6 K (D-01).
- **The rough devices have a much broader superconducting transition (D-03)**, extending from 8.3 K to about 2 K. The paper shows this openly in Fig. S2.
- **The growth recipe does produce rougher stacks (C-02, C-05).** SEM images of all six devices show wavy barrier layers in the rough stacks; the 10 K magnetoresistance of the rough device is about twice as wide.
- **Tc of all six Nb/Pt/Ni films lies below that of the Nb/Ni film (B-01)**, by 0.17-0.39 K, with every R(T) curve shown.
- **A normal-state spin-Hall origin is reasonably excluded (E-09)** by the temperature dependence and the smooth-device null.
- **Three imported statements are accurate (A-01, A-03, A-06):** the prediction of [18], the canted-magnetisation condition of [28], and the 1 mΩ value of the earlier preprint [34], each checked against the full text.
- Methods described well enough to repeat: the vacuum preparation and the FIB procedure. Both field-sweep directions are shown for raw data, and the supplementary figures give R(T) for four of the six devices.

## 3. Main problems

### 3.1 Critical

#### I-1: The step is not shown to be a spin valve formed with a triplet moment (E-01, E-02, E-03, E-04, E-06, F-01)

What is wrong. The paper's central interpretation rests on transport alone, and the transport data carry features that the interpretation does not account for and that ordinary mechanisms do.

Evidence from the paper.
- Size. The step, 0.42 Ω, is six times the resistance of the same nominal Pt/Ni/Pt barrier between fully superconducting electrodes, 0.07 Ω in all three smooth devices (Figs. 4(a), S1). The rough barrier's own resistance is not known, but the same device falls to 0.02 Ω at +37 mT on the forward sweep, so the steps of about 0.25 Ω are more than ten times anything a normal barrier contributes there. Spin-dependent scattering in the barrier does not give that.
- State of the device. Neither rough device whose R(T) is shown reaches the 0.07 Ω of the smooth devices: one is still falling at 2 K, at about 0.4 Ω, and the other levels off near 0.33 Ω below about 3.5 K (Fig. S2(a), (b)). The main device's 2 K resistance moves between 0.02 and 0.68 Ω with field (Fig. 4(a)), so most of it belongs to parts that are not fully superconducting, not to a normal barrier.
- Field-odd background. On each sweep of Fig. 4(a), R falls nearly linearly with field at about −3.0 mΩ/mT until the Ni reverses (from 0.61 Ω at −150 mT to 0.02 Ω at +37 mT on the forward sweep), and R is about 0.6 Ω at −150 mT against about 0.1 Ω at +150 mT. The text never mentions this. The two hysteresis branches are one line of that slope displaced by about ± 70 mT (0.42 Ω / 3.0 mΩ/mT ≈ 140 mT between them).
- Parity. Reversing the bias reverses the sign of ΔR, so the voltage step has the same sign for both polarities: about 0.37 Ω·|I| even in current against 0.05 Ω·|I| odd (Fig. 4(d)). The magnitudes for the two polarities differ (0.42 and 0.32 Ω; 0.26 and 0.13 Ω in Fig. S2(c)) without comment.
- Missing basics. The bias current is not stated, no current-voltage curve is shown, and raw R(H) is shown for one of seven ΔR curves.
- "Clear signature" (E-02). Steps of opposite direction on the two sweeps show a resistance term odd in the Ni magnetisation. That is what a field offset on a field-odd background gives.
- Direction of the moment (E-03). The current is along the stack normal; no argument is given for what selects an in-plane direction for a current-induced moment, and the only citation is the same inference in the earlier preprint [34].
- Theory (E-04). The cited prediction [18] is for a zero-voltage supercurrent flowing in the plane of a two-dimensional spin-orbit layer (C-005). The devices are vertical, resistive, and show no Josephson coupling.

Verified outside sources. Hou et al. (C-001) found hysteretic, ferromagnet-controlled, current-direction-dependent transport in Nb and V films next to EuS and showed by control samples that it comes from fringing fields and vortex barriers: "neither Rashba SOC nor interfacial exchange with the FM are essential". Stamopoulos et al. (C-002) report stray-field magnetoresistance in NiFe/Nb/NiFe trilayers reaching ∆R/Rmin of 1000 % inside the Nb transition. Neither shows that these mechanisms operate in the present devices; they show that the alternatives are established and have this size.

An order-of-magnitude check of the stray-field reading: the needed offset is about ± 70 mT; the return field above a 20 nm thick, 200-300 nm wide Ni element is about N µ0 Ms with N ≈ 0.07-0.1 and µ0 Ms ≈ 0.6 T (handbook value, recalled and not verified in this run), so 40-60 mT, with the sign observed.

Consequences. E-06 (control by field or by current) stands only as the narrower statement that the resistance depends on field history and bias polarity. F-01 (a new way to use triplet pairs) falls with E-01.

What would resolve it. See section 8, items 1 to 3.

### 3.2 Major

#### I-2: Rough and smooth devices differ in more than roughness (E-05, E-08, D-10)

The rough/smooth contrast is the paper's control, and the abstract reads it as a dependence on singlet-triplet conversion efficiency. That efficiency is never measured (E-05); what was varied is the Ar pressure for the bottom Nb, at two values. The same change moves the devices' superconducting state: smooth devices are flat at the barrier resistance below 6 K, rough ones have a transition spread over more than 6 K (Figs. S1, S2), and two of the three rough devices have two to three times the normal-state resistance. The paper suggests the broad transition "could be" triplet drainage, citing [42], but [42] reports shifts of tens of millikelvin against control films (C-010), and Nb sputtered at ten times the pressure is an ordinary cause that is not excluded (E-07, a Minor finding because the paper offers this reading only as a possibility; see section 4). A device with fully superconducting electrodes and only a 0.07 Ω normal barrier would show no step under the alternatives of I-1 either, so the null does not single out triplet generation (E-08). The comparison with the earlier device (D-10) changes stack, Pt thickness, temperature and bias along with roughness; the stated "order of magnitude" is in fact a factor of 250-400.

What would resolve it: Tc, resistivity and critical current of Nb grown at each pressure; rough and smooth devices compared in the same resistive state; a graded series of measured roughness.

#### I-3: The roughness is not shown to create Rashba coupling or an out-of-plane Ni moment (C-06, C-04, A-04)

The abstract says roughness was introduced to give "finite Rashba spin-orbit coupling at the Nb/Pt interface and an out-of-plane component of magnetic moment at the Ni interface". The roughness is shown (C-01, C-02). Neither consequence is measured. The out-of-plane moment is inferred from an in-plane magnetisation loop that saturates later (Fig. 2(c)); in-plane demagnetising fields from roughness and stronger pinning give the same loop, and no out-of-plane loop is shown (C-04). The need for roughness is argued from the statement that the Rashba Hamiltonian "becomes zero" at a flat interface for perpendicular current (A-04). The theory the paper relies on, [27] and [28], both read in full (C-003, C-004), keeps a finite Rashba term for flat interfaces in exactly this geometry; what vanishes is only the net current-induced polarisation. The sample description is also inconsistent (Nb 160 nm or 120 nm; one growth pressure in the Methods, two in the text).

What would resolve it: out-of-plane magnetometry; XRR or TEM of the buried interfaces; a derivation or measurement of the interfacial spin-orbit term for both growth conditions.

#### I-4: The film Tc data do not confirm triplets in Pt (B-02)

Fig. 1 compares the Tc of separately grown films, one per composition, with no Nb/Pt film, no bare Nb film and no repeat; the data themselves scatter non-monotonically by 0.09 K. The cited works [35], [36], [42] infer triplet drainage from a control within one sample (C-008, C-009, C-010). Ordinary proximity to Pt and a difference in interface transparency explain a 0.2-0.4 K shift equally well.

What would resolve it: a Nb/Pt series, repeat growths, and Tc against field orientation for one trilayer.

## 4. Minor and cosmetic points

- A-02: "experimentally proved" is stronger than the sources read; [31] says "most likely" (C-012), and the abstract of [33] offers triplet states as the explanation of magneto-transport data, where the paper says magnetization measurements (C-015). [32] was not read.
- A-05: [28] lists a multi-domain state as one of three possible reasons for its null, and does not attribute it to junction size (C-004).
- E-07: the paper says the rough devices' broad transition "could be" triplet drainage as reported in [42]. [42] reports shifts of tens of millikelvin within one film (C-010), and Nb grown at ten times the pressure is not excluded. The paper draws no conclusion from this sentence; the difference between the device families that it points to is in I-2.
- B-03: the paper says both that the Ni exchange field is "an essential ingredient" of the conversion and that "only the proximity of superconducting Nb is required" (p. 2).
- C-01: an RMS roughness of "∼1nm" does not fit an AFM image whose full height scale is 1.1 nm; the AFM films are 80 nm thick, not the device thickness.
- C-03: the criterion for "saturation field" is not given; the figure suggests about 125 and 105 mT, not 130 and 90 mT.
- D-05: the 2 K steps are near ±40-50 mT; the only Ni switching field shown, at 10 K, is near ±25-28 mT.
- D-08: the Ni 40 nm device (Fig. S2(d)) has a different ΔR shape with negative lobes and no reversed-bias curve, though the caption mentions both polarities.
- No uncertainty is given for any quoted number; the number of devices made and measured is not stated; the intermediate temperatures in Fig. 4(d) are not labelled.
- Cosmetic: the Tc figure is called "Figure 2" in the text (it is Fig. 1); the rough schematic is called "Fig 2(a)" (it is 2(b)); the Fig. 3 caption's panel letters do not match the panels; the Fig. 1 inset axis reads "R(Ω)" for what appears to be normalised resistance; reference [33] lacks its article number (222602); the manuscript is dated three days after the arXiv version; "Copper pairs" for "Cooper pairs" in the abstract.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Deep-dives are in `04_references/`.

- **Support their use:** [34] for the 1 mΩ value (C-006); [27] and [28] for the magnetisation conditions (C-003, C-004); [18] as a statement of the prediction (C-005); [30] at abstract level (C-007).
- **Support in part:** [18] as applied to the devices (different geometry and regime); [35], [36], [42] (triplet drainage shown by within-sample controls, not by film-to-film comparison; [42]'s effect is tens of millikelvin); [31] ("most likely"); [33] at abstract level (an explanation of magneto-transport data); [28] for the attribution of its null; [34] for the direction of the moment (the same inference, not an independent result).
- **Contradicts the paper's premise:** [27], with [28], against the statement that a flat interface has no Rashba term for perpendicular current (A-04).
- **Not read:** [38] (record only; its title concerns the effect of deposition pressure on the microstructure and electrical properties of Nb films), [32], [39], [40], [41]. Nothing in a Critical or Contradicted finding rests on them.
- **Record check:** all 43 references exist as cited; no retraction or correction notice was found. For [32], [33] and [41] the Crossref records were fetched in Phase 7 and carry no notice.
- **Not cited by the paper and relevant:** Hou et al. (C-001) and Stamopoulos et al. (C-002), on ordinary origins of ferromagnet-controlled transport in superconducting films.

## 7. Methods

From `05_methods.md`:

1. **Magnetotransport as done:** gap. No bias value, contact configuration or current-voltage curve; the rough devices are measured inside a resistive transition. Sound: both sweep directions and a 10 K reference for each device.
2. **ΔR and raw data:** partial gap. The subtraction is stated, but raw curves are shown for one of seven ΔR curves, and the subtraction hides the field-odd background.
3. **Controls:** gap. The smooth-device null is clean but not like-for-like; no control without Ni, with a spacer, or without Pt; no characterisation of the Nb grown at each pressure.
4. **Samples and roughness:** partial gap. Vacuum and FIB practice are well described and SEM shows the roughness; thicknesses and pressures are inconsistent, and buried interfaces are not measured.
5. **Magnetometry:** gap. In-plane, normalised, first quadrant only; cannot show an out-of-plane component.
6. **Film Tc:** gap. All curves shown and the criterion stated; no repeats or reference films.
7. **Replication:** partial gap. Three devices of each kind shown; no counts, selection rule or uncertainties.
8. **Scale consistency:** gap. The step is not compared with the barrier resistance or with the device's own resistance.
9. **Availability:** gap. No numerical data.

## 8. What would settle the open questions

Most decisive first. Items 1 to 3 are the smallest set that would resolve the Critical finding.

1. **Current-voltage curves and the bias value** for a rough device at 2 K, in both field-history states and both polarities, with the raw R(H) for every ΔR curve. This shows what resistance is being switched and whether the field-odd background reverses with the bias.
2. **Harmonic detection:** first- and second-harmonic voltage against field, which separates a true resistance change (odd in current) from a rectified or thermoelectric voltage (even in current).
3. **A stray-field control:** the same rough stack with a thin insulating or thick normal spacer between Ni and Pt, which keeps the Ni stray field and removes exchange coupling; and a rough Nb/Pt/Nb device without Ni.
4. **Electrode characterisation:** Tc, resistivity and critical current of Nb films and tracks grown at each pressure.
5. **Like-for-like comparison:** rough and smooth devices measured at the same resistance (same point in the transition), and a graded roughness series with XRR or TEM of the interfaces.
6. **Magnetometry:** out-of-plane and in-plane loops in absolute units at 10 K and 2 K.
7. **Film controls:** a Nb/Pt series, repeat growths, and Tc against field orientation for one trilayer.
8. **Geometry:** the step against in-plane field angle and bias magnitude, with a symmetry argument for the direction of the claimed moment.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-04: rough devices show hysteretic resistance switching at 2 K, opposite on the two sweeps | established |
| D-02: no discernible response in smooth devices | established |
| E-01: the response is a spin valve formed by a current-induced triplet moment and the Ni moment | not established |
| E-05: the magnitude depends on singlet-triplet conversion efficiency at Nb/Pt | established in part (it depends on the growth condition; efficiency was not measured) |
| C-06: roughness was introduced to give Rashba SOC and an out-of-plane Ni moment | established in part (roughness introduced and visible; its two claimed consequences not measured) |
| E-06: field and bias current independently switch two moments, so either controls the valve | established in part (resistance depends on field history and bias polarity; two moments not shown) |

Verdict counts over the 35 claims: 14 Supported, 10 Partially Supported, 10 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prediction of a supercurrent spin-Hall polarisation [18] | 2 | Supported | none | High |
| A-02 | Triplets at the Nb/Pt interface "experimentally proved" | 2 | Partially Supported | Minor | Medium |
| A-03 | Condition of Satchell et al. for pure Rashba SOC | 1 | Supported | none | High |
| A-04 | Rashba Hamiltonian said to vanish at a flat interface for perpendicular current | 2 | Contradicted | Major | Medium |
| A-05 | The null result of Satchell et al. and its attribution | 1 | Partially Supported | Minor | High |
| A-06 | Earlier result of about 1 mΩ | 1 | Supported | none | High |
| B-01 | Tc of every trilayer lies below the Nb/Ni bilayer | 1 | Supported | none | High |
| B-02 | The Tc suppression "confirms" triplet correlation in Pt | 2 | Unsupported | Major | Medium |
| B-03 | Rising Tc with Pt thickness read as fading exchange field | 2 | Unsupported | Minor | Medium |
| C-01 | RMS roughness of the Nb films | 1 | Partially Supported | Minor | Medium |
| C-02 | Roughness visible in the devices | 1 | Supported | none | High |
| C-03 | Saturation fields of 130 mT and 90 mT | 1 | Partially Supported | Minor | Medium |
| C-04 | An out-of-plane magnetisation component at the rough interface | 2 | Unsupported | Major | Medium |
| C-05 | Broader 10 K magnetoresistance in the rough device | 1 | Supported | none | High |
| C-06 | Roughness introduced to give Rashba SOC and an out-of-plane Ni moment | 2 | Partially Supported | Major | Medium |
| D-01 | Smooth devices have a flat R(T) below the electrode transition | 1 | Supported | none | High |
| D-02 | No switching in smooth devices | 2 | Supported | none | High |
| D-03 | Rough devices keep losing resistance down to 2 K | 1 | Supported | none | High |
| D-04 | Hysteretic resistance switching in rough devices | 2 | Supported | none | High |
| D-05 | Switching "concurrent with the switching field of the Ni layer" | 1 | Partially Supported | Minor | Medium |
| D-06 | The step reverses sign with the bias current | 2 | Supported | none | High |
| D-07 | The effect falls quickly with temperature | 1 | Supported | none | High |
| D-08 | Reproducibility across devices and Ni thicknesses | 2 | Partially Supported | Minor | High |
| D-09 | A difference of about 400 mΩ | 1 | Supported | none | High |
| D-10 | Roughness gives an order-of-magnitude enhancement | 2 | Partially Supported | Major | High |
| E-01 | A spin valve formed by a current-induced triplet moment and the Ni moment | 3 | Unsupported | Critical | Medium |
| E-02 | Opposite switching directions as "a clear signature" of a spin valve | 2 | Unsupported | Major | Medium |
| E-03 | The induced moment follows the bias current, not the ferromagnet | 3 | Unsupported | Major | Medium |
| E-04 | No Josephson coupling needed; a triplet correlation plus bias current gives a moment | 3 | Unsupported | Major | Medium |
| E-05 | Magnitude depends on the efficiency of singlet-triplet conversion | 3 | Partially Supported | Major | High |
| E-06 | Two independently switchable moments, so control by field or by current | 3 | Partially Supported | Major | Medium |
| E-07 | The delayed transition of rough devices as triplet drainage | 2 | Unsupported | Minor | Medium |
| E-08 | Smooth devices show nothing because triplet generation is negligible there | 2 | Unsupported | Major | Medium |
| E-09 | A normal spin-Hall contribution is excluded | 2 | Supported | none | Medium |
| F-01 | A novel approach to using spin-polarised triplet pairs | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

The paper's own references are identified by their bracket numbers. A citation id is given to each source whose content the review uses or names as unread.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Hou et al., Ubiquitous superconducting diode effect in superconductor thin films, Phys. Rev. Lett. 131, 027001 (2023); arXiv:2205.09276 | full_text | confirmed |
| C-002 | D. Stamopoulos, E. Manios, M. Pissas, Stray-fields-based magnetoresistance mechanism in Ni80Fe20-Nb-Ni80Fe20 trilayered hybrids, Phys. Rev. B 75, 184504 (2007); arXiv:0705.1239 | full_text | confirmed |
| C-003 | [27] F. S. Bergeret and I. V. Tokatly, Phys. Rev. B 89, 134517 (2014); arXiv:1402.1025 | full_text | confirmed |
| C-004 | [28] N. Satchell, R. Loloee, N. O. Birge, Phys. Rev. B 99, 174519 (2019); arXiv:1904.08798 | full_text | confirmed |
| C-005 | [18] A. G. Mal'shukov and C. S. Chu, Phys. Rev. B 78, 104503 (2008); arXiv:0801.4419 | full_text | confirmed |
| C-006 | [34] D. Nayak, D. Rani, P. Samal, K. Senapati, arXiv:2605.17066 (2026) | full_text | confirmed |
| C-007 | [30] M. Flokstra et al., Nat. Commun. 14, 5081 (2023) | abstract | confirmed |
| C-008 | [35] M. G. Flokstra et al., Phys. Rev. B 91, 060501(R) (2015); arXiv:1404.2950 | full_text | confirmed |
| C-009 | [36] A. Singh, S. Voltan, K. Lahabi, J. Aarts, Phys. Rev. X 5, 021019 (2015); arXiv:1410.4973 | abstract | confirmed |
| C-010 | [42] N. Banerjee et al., Phys. Rev. B 97, 184521 (2018); arXiv:1709.03504 | full_text | confirmed |
| C-011 | [38] P. Rao et al., Thin Solid Films 805, 140503 (2024) | metadata | unverified |
| C-012 | [31] K.-R. Jeon et al., Nat. Mater. 17, 499 (2018) | abstract | confirmed |
| C-013 | [17] B. Stoddart-Stones et al., Commun. Phys. 5, 224 (2022) | abstract | confirmed |
| C-014 | [32] A. A. De Vasconcellos Neto et al., ACS Appl. Nano Mater. 9, 8227 (2026) | metadata | unverified |
| C-015 | [33] A. Paschoa et al., Appl. Phys. Lett. 124, 222602 (2024) | abstract | confirmed |
| C-016 | [39] D. Stoeffler and F. Gautier, Phys. Rev. B 44, 10389(R) (1991) | metadata | unverified |
| C-017 | [40] R. Basumatary et al., Micro and Nanostructures 174, 207491 (2023) | metadata | unverified |
| C-018 | [41] Y.-P. Zhao, G. Palasantzas, G.-C. Wang, J. Th. M. De Hosson, Phys. Rev. B 60, 1216 (1999) | metadata | unverified |

## Appendix C: Limits of this review

- Five of the paper's references that the review names were not read beyond their bibliographic record: [38], [32], [39], [40], [41]. The publisher pages could not be reached from this environment or were not tried. Statements about them are limited to their titles and are marked as unread; no Critical, Major or Contradicted finding rests on them.
- [30], [31], [33], [36] and [17] were read at abstract level only ([36] with the first paragraph of its introduction).
- The saturation magnetisation of Ni used in the order-of-magnitude estimate of the stray field (µ0 Ms ≈ 0.6 T) is a recalled handbook value, not verified in this run. The estimate is used only to show that the alternative is of the right order; no verdict depends on its precision.
- All values attributed to figures were read from the embedded figure images by eye, with the reading uncertainties stated in `00_extraction.md`. No numerical data were available.
- The alternatives raised in I-1 are not shown to be the cause of the effect. The review's finding is that the paper's evidence does not exclude them, and that its own figures fit them at least as well as the stated interpretation.
- The review did not attempt a calculation of the supercurrent spin-Hall polarisation for the device geometry; the mismatch with [18] is one of regime and geometry, read from the source.
- This is an AI-assisted draft. No person has checked it. A qualified reader should check it before relying on it.
