# Review of "Superconductivity in a Bulk Moiré Superlattice Material"

| | |
|---|---|
| Paper | arXiv:2609.06622, v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports superconductivity near 2.5 K in layered Sr-Ta-S "bulk moiré" crystals, with structural, STM, transport, magnetic and heat-capacity data. That these samples superconduct is well shown: resistance reaches zero near 2.3-2.4 K, both resistive steps move with field, and diamagnetic onsets appear below about 2.5 K in crystals from three batches and in a pellet (F-01, C-02, D-01, F-05). That the superconductivity is a bulk property is not shown (F-02): the single-crystal signals correspond to at most a few per cent shielding at 1.8 K by this review's estimate, and the heat-capacity anomaly is near 3 K (the upper resistive step), not 2.5 K, was measured only in zero field (E-02), and is plotted on an impossible scale (E-01). The link to the moiré structure, both for the STM modulation and for superconductivity as "emergent", is not demonstrated (B-03, F-04).

**In plain language.** The crystals do lose their electrical resistance when very cold. The paper has not shown that most of each crystal becomes superconducting, or that the special layered pattern of the material is the cause.

## 2. What the paper establishes

- Zero resistance with a two-step transition, suppressed by field (C-02, C-03), and magnetoresistance with strong anisotropy (C-07).
- Diamagnetic onsets below about 2.5 K that move with field, across batches (D-01, F-01, F-05), and type-II behaviour (F-06).
- Layered composites with alternating TaS2 and spacer layers and different in-plane periods, seen directly by STEM (A-05, A-06).
- A long-wavelength modulation on the cleaved surface, visible in images and FFT, with a disclosed cross-check in the topographic channel (B-01, B-02).
- A cautious treatment of the low-temperature specific-heat upturn (E-04).
- The cited work reports the material family and its tunability, and the SrTa2S5 hierarchy (A-08, C-05); the outlook statement is reasonable as a promise (F-07).

## 3. Main problems

### 3.1 Critical

#### I-1: Bulk superconductivity is not demonstrated (F-02, F-03)

**Calculation (this review).** Using the paper's cell (a = 3.32 Å, c = 12.42 Å) and δ = 0.1, the density is 5.29 g/cm³ and full shielding is χg = -1.50×10⁻² emu g⁻¹ Oe⁻¹. Assuming SI Fig. 7 plots χ per oersted, at 1.8 K and 50 Oe the batch 4 crystal reaches 4-7 %, loose crystals about 2 %, tape-mounted crystals about 0.2 %. If the plotted values are instead M, the fractions are 50 times smaller. The pellet reaches about 90 %, which is the strongest evidence in the paper's favour, but its preparation and phase content are not described and it sits on a positive background. The signal is still growing at 1.8 K, so a larger fraction at lower temperature is possible. Coincidence of onset with zero resistance says nothing about volume. The M(H) loop of Fig. 4e is too large to serve as a volume measure, and the 3 K heat-capacity anomaly, which the paper ties to the upper resistive step, does not show bulk superconductivity at 2.5 K. A related Sr-Ta-S superlattice shows screening near 2.3-2.5 K but its bulk Meissner transition at 1.49 K [C-002].

**Resolution.** Susceptibility and specific heat of one identified crystal to below 0.5 K, with density, demagnetisation and a field reference.

### 3.2 Major

#### I-2: Heat capacity does not support the transition as stated (E-02; units, E-01)

The anomaly peaks near 3.0 K, with no separate feature at 2.5 K. It matches the upper resistive step (Tc1), but no field run, γ or ΔC/γTc is given, so it is not shown to be superconducting. Separately, Fig. 6a gives 6.4 J g⁻¹ K⁻¹ at 4 K against a Dulong-Petit limit of 0.334 J g⁻¹ K⁻¹ (3 × 8.314 × 40.5 / 3020), so units or normalisation are wrong by at least a factor of 19 (a Minor point if only the scale is at fault). Molar data in zero and high field would resolve both.

#### I-3: Structure and identity are less settled than the abstract states (A-01, A-03)

Satellites and mismatched sublattices are shown, but no incommensurate wavevector is indexed, the family member is not identified, EDX sulfur is low, and the paper itself says the precise structure is not established (p. 9). Indexing the measured crystals would resolve it.

#### I-4: The moiré connection is asserted (B-03, F-04)

The STM modulation (1.4 nm, three directions) is not compared with any diffraction wavevector from the same material; the source work reports moiré wavelengths of 3-4.2 nm with one q per structure [C-001]. A harmonic or a surface charge order is possible and untested. No measurement varies the moiré and follows Tc, and TaS2 layers superconduct at 0.5-2.2 K without one [C-003].

## 4. Minor and cosmetic points

- A-02: EDX table gives S/Sr ≈ 3.3, at the edge of the stated ~10 % below the quoted 3.6 and 13 % below nominal.
- A-04: c is 12.42, 12.58 and 12.81 Å in different places.
- A-07: dimerisation is marked but not measured.
- B-04, B-05: CDW comparison lacks an angle and a temperature test; line cuts are all from one image.
- C-01: crystal #4 is not monotonic near 300 K.
- C-04: intralayer/interlayer reading is one possibility, as the paper says.
- C-06: the Ba and Mg references could not be read (Cannot Evaluate).
- C-08: plotted fields are about 200 and 2150 Oe against 250 and 2300 in the text; Fig. 5a and 5b disagree by a factor 3 in resistivity at 1.8 K, H∥c; Fig. 5a dips slightly below zero.
- C-09: a tenfold anisotropy and a smooth Hc(θ) through eight points do not distinguish 2D from anisotropic 3D superconductivity; no conclusion rests on the 2D label.
- C-10: two-probe drops are 7-12 % and broad.
- D-02: ZFC and FC labels are exchanged between Fig. 4d and SI Fig. 7c.
- E-01: the heat-capacity scale exceeds the Dulong-Petit limit (see I-2).
- D-03: an estimate of the shielding fraction was possible.
- D-04: the other-batch transitions are not sharp.
- D-05, D-06, D-07: M(H) magnitude is inconsistent with χ(T); Hc1 lacks a criterion; the 400 Oe value is an irreversibility field, not Hc2.
- E-03: the cited inset of Fig. 6b does not exist.
- Wording: STM bias is 300 mV in the Fig. 3a caption and 400 mV in the text; Methods contain "(Figure x, y)"; Fig. 6 labels of Tc1 and Tc2 are confused.

## 6. References

Refs. 15, 37 (preprint versions) and 35 support their use. Refs. 36 and 38 could not be read. Not cited: thickness-enhanced superconductivity in 2H-TaS2 [C-003]. Ref. 29, a background citation, carries a published correction [C-008]; no claim depends on it.

## 7. Methods

Sound: several sample forms and batches, direct zero-resistance and field data, STEM imaging, disclosure of the STM scan artefact. Gaps: phase identity of measured pieces (Topic 1); magnetometry normalisation [C-005] (Topic 2); transport reporting (Topic 3); heat-capacity scale and field reference (Topic 4); STM-to-diffraction comparison (Topic 5); no uncertainties or data statement (Topic 6).

## 8. What would settle the open questions

1. (Critical) Specific heat of an identified crystal in 0 and high field, in molar units, to below 0.5 K.
2. (Critical) Shielding fraction on the same crystal with mass, shape and density.
3. XRD indexing of the measured crystals and the pellet.
4. STM FFT compared with the indexed q, with bias and temperature dependence.
5. Tc and fraction for crystals with different moiré wavevectors.
6. Hc(θ) near 90° fitted to 2D and 3D forms; consistent units and labels for magnetisation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: single crystals of the reported moiré material | established in part |
| A-03: composite incommensurate structure | established in part |
| B-03: modulation due to incommensuration | established in part |
| C-02: zero-resistance transition | established |
| D-01: diamagnetic transition below 2.5 K | established |
| E-02: heat-capacity evidence for the transition | established in part |
| F-01: superconductivity below about 2.5 K | established |
| F-02: the superconductivity is bulk | not established |
| F-04: emergent phase of the moiré material | established in part |
| F-05: reproducible across batches and polycrystals | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Material identity | 2 | Partially Supported | Major | Medium |
| A-02 | EDX composition | 1 | Partially Supported | Minor | High |
| A-03 | Composite incommensurate structure | 2 | Partially Supported | Major | Medium |
| A-04 | c-axis spacing | 1 | Partially Supported | Minor | High |
| A-05 | One TaS2 layer per period | 1 | Supported | none | High |
| A-06 | Real-space lattice mismatch | 1 | Supported | none | Medium |
| A-07 | Dimerised TaS6 clusters | 2 | Partially Supported | Minor | Medium |
| A-08 | Tunable moiré without composition change | 1 | Supported | none | High |
| B-01 | Terrace assignment | 1 | Supported | none | Medium |
| B-02 | Long-wavelength modulation observed | 2 | Supported | none | Medium |
| B-03 | Modulation due to incommensuration | 2 | Partially Supported | Major | Medium |
| B-04 | Distinct from 2H-TaS2 CDW | 2 | Partially Supported | Minor | Medium |
| B-05 | Modulation spatially widespread | 1 | Partially Supported | Minor | High |
| C-01 | Metallic resistivity | 1 | Partially Supported | Minor | High |
| C-02 | Zero-resistance two-step transition | 2 | Supported | none | High |
| C-03 | Field suppression shows superconducting origin | 1 | Supported | none | High |
| C-04 | Intralayer and interlayer interpretation | 2 | Unsupported | Minor | Medium |
| C-05 | SrTa2S5 hierarchy | 1 | Supported | none | Medium |
| C-06 | BaTa2S5 and MgTa2S5 successive transitions | 1 | Cannot Evaluate | Minor | Low |
| C-07 | V-shaped magnetoresistance | 1 | Supported | none | High |
| C-08 | Anisotropic resistive critical field | 2 | Partially Supported | Minor | High |
| C-09 | 2D superconductivity | 2 | Unsupported | Minor | Medium |
| C-10 | Batch 1 and 2 resistive drops | 1 | Partially Supported | Minor | High |
| D-01 | Diamagnetic transition | 2 | Supported | none | High |
| D-02 | FC-ZFC difference | 1 | Partially Supported | Minor | Medium |
| D-03 | Volume fraction not determinable | 1 | Partially Supported | Minor | High |
| D-04 | Sharp diamagnetism in other batches | 1 | Partially Supported | Minor | High |
| D-05 | M(H) hysteresis | 1 | Partially Supported | Minor | Medium |
| D-06 | Lower critical field | 2 | Unsupported | Minor | Medium |
| D-07 | Upper critical field | 2 | Partially Supported | Minor | High |
| E-01 | Heat capacity values | 1 | Contradicted | Minor | High |
| E-02 | Thermodynamic evidence for the transition | 2 | Partially Supported | Major | Medium |
| E-03 | Second slope change at 3.5 K | 2 | Unsupported | Minor | High |
| E-04 | Low-temperature upturn of unknown origin | 1 | Supported | none | High |
| F-01 | Superconductivity below about 2.5 K | 2 | Supported | none | High |
| F-02 | Bulk superconductivity | 2 | Unsupported | Critical | Medium |
| F-03 | Concurrence proves bulk | 2 | Unsupported | Major | High |
| F-04 | Emergent phase of the moiré material | 3 | Partially Supported | Major | Medium |
| F-05 | Reproducibility across batches and polycrystals | 2 | Supported | none | Medium |
| F-06 | Type-II superconductor | 1 | Supported | none | Medium |
| F-07 | Platform for correlated phenomena | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nuckolls et al., preprint of ref. 15, arXiv:2510.26880 | full_text | confirmed |
| C-002 | Devarakonda et al., preprint of ref. 37, arXiv:2402.08677 | full_text | confirmed |
| C-003 | Navarro-Moratalla et al., arXiv:1604.05656 | full_text | confirmed |
| C-004 | Ayani et al., ref. 35 | full_text | confirmed |
| C-005 | Prozorov and Kogan, arXiv:1712.06037 | full_text | confirmed |
| C-006 | Drenner et al., ref. 38 | metadata | unverified |
| C-007 | Benjamin et al., ref. 36 | metadata | unverified |
| C-008 | Wu and Li, ref. 29 (correction notice) | metadata | unverified |

## Appendix C: Limits of this review

Refs. 36 and 38 were not readable. For refs. 15 and 37 only preprints were read, and the supplement of ref. 15 was not. No raw data are available. The shielding estimate depends on an assumed unit convention, stated in I-1, and uses an estimated density. Values read from plots carry the stated reading uncertainties.
