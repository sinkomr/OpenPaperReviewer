# Review of "Strain-engineered long-distance supercurrent in an altermagnetic CrSb based Josephson junction"

| | |
|---|---|
| Paper | arXiv:2610.11341, v1 (8 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a Nb/CrSb/Nb lateral junction, 150 nm long, made from a 10 nm MBE film of CrSb described as strained, which reaches zero resistance below about 0.55 K and shows a field-modulated critical current. It argues that because 150 nm is about fifty times the singlet coherence length it estimates for CrSb (≈ 3 nm), the supercurrent must be carried by long-range equal-spin triplet pairs, produced by altermagnetic spin splitting and strain-induced spin-orbit coupling. The observations of zero resistance and Josephson-like I–V curves in one device stand (B-02, B-06). The triplet interpretation does not (E-01): the 3 nm estimate rests on a diffusion coefficient not found in its cited source and on a depairing premise borrowed from ferromagnets that published diffusive-altermagnet theory contradicts (D-01, D-02); the junction's "triplet" length is the ordinary thermal length; there is only one spacer length and one control device, and the control differs in normal resistance by about 30 times (B-05). In addition, the interference data of Fig. 4 do not match the Fig. 3 device in critical current or resistance (C-05), and the stated period disagrees with the stated node positions under the paper's own Eq. (2) (C-03). The single most important reason the headline fails: nothing in the data distinguishes the claimed triplet supercurrent from ordinary proximity over the thermal length.

**In plain language.** The authors made a tiny superconducting junction in which current crosses 150 nm of a magnetic material called CrSb without resistance, at a quarter of a degree above absolute zero. They argue that ordinary superconducting pairs could not survive such a distance in a magnet, so an exotic kind of pair must be at work. The calculation behind "could not survive" assumes the material behaves like an ordinary magnet, which theory for this new class of magnets disputes, and the experiment has only one junction length and one comparison device. Some of the measurements shown also disagree with each other.

## 2. What the paper establishes

- **Epitaxial CrSb films** with streaky RHEED and an ordered lattice in an atomic-resolution image (A-01, A-02).
- **A real 2.4% difference in (0002) spacing** between two films, with consistent angular scales (the substrate peak is aligned in both scans) (A-03; A-04 in narrower form).
- **A hysteretic anomalous Hall signal** in the "strained" film and none in the "pristine" one (A-06), which indicates lowered magnetic symmetry and a switchable Hall vector (A-07 narrower form).
- **Zero resistance below ≈ 0.55 K** in one strained-film junction, measured with a proper four-terminal arrangement across a single gap (B-01, B-02), and **I–V curves with a zero-voltage branch** of ≈ ±42 µA at 250 mK that shrinks with temperature (B-06).
- **A field-modulated critical current with side lobes** (Fig. 4), consistent with Josephson coupling in some junction (C-02 narrower form).
- The literature statements about CrSb's altermagnetism and the prior In–CrSb–In supercurrent are accurate (F-04, F-05).
- The coherence-length arithmetic and the Bragg-law numbers reproduce (D-01, D-03, A-04).

## 3. Main problems

### 3.1 Critical

**The singlet coherence length of ≈ 3 nm is not established (D-01, D-02, D-04).** Eq. (1) with T_s = T_N ≈ 700 K and D ≈ 0.01 m²/s gives 2.95 nm. The diffusion coefficient is attributed to [36], which is a quantum-oscillation study of bulk single crystals and contains no diffusion coefficient [C-003]; it was not measured on the films. The premise that singlets are depaired on the scale k_B T_N comes from a non-collinear antiferromagnet with a weak net moment, where E_ex ≅ 2πk_B T_Néel was used [C-001]. For altermagnets, diffusive transport theory states that "there is no preferential spin direction and consequently no net exchange field that suppresses superconductivity", and that the condensate decays over the thermal length [C-002]. A lattice study finds some Tc suppression by strong altermagnetism, robust to disorder [C-007], but not the uniform-exchange depairing assumed. If singlets decay over the thermal length, the relevant comparison is 150 nm against ≈ 160–220 nm, and nothing is exceeded. *Would resolve it:* Ic(L) for several lengths, giving a measured decay length; D from the films' resistivity and carrier density.

**The triplet interpretation has no discriminating evidence (E-01).** The only argument is the length comparison. There is one spacer length, no non-magnetic or collinear comparison spacer, and no triplet-specific signature (dependence on magnetic configuration, spin-valve or 0–π behaviour). The comparable study the paper relies on for its formula used three separations and a collinear-AFM control [C-001]. Supercurrent through CrSb over 2 µm has already been reported and attributed to surface states [C-005], a further alternative. *Would resolve it:* a length series of strained and pristine junctions with matched normal resistance, plus a non-magnetic reference.

**"Strain-engineered" is not shown (F-01).** The evidence is one strained and one pristine device that differ in normal resistance by ≈ 30× (0.27 vs ≈ 9 Ω) and in growth conditions that are not stated (A-05). The strain itself is measured only along c, and the "pristine" film is ≈ 1.8% expanded relative to bulk (A-04, [C-006]). *Would resolve it:* junctions on films with several controlled strain levels and matched resistance.

### 3.2 Major

**Fig. 4 does not match the device of Fig. 3 (C-05, C-02).** At 250 mK, Fig. 3(c) gives Ic ≈ 42 µA and R_N ≈ 0.3–0.4 Ω; Fig. 4, stated to be the strained junction at 250 mK, gives Ic(0) ≈ 7 µA and dV/dI ≈ 12–25 Ω outside the superconducting region, with a few ohms (not zero) inside the lobes. The pattern is also not Fraunhofer-like (central-to-side lobe width ≈ 1.2 instead of 2; side-lobe height ≈ 0.66 instead of ≈ 0.22). *Would resolve it:* Ic(B), R(T) and I–V from one junction in one cooldown, with both sweep directions.

**The period check is inconsistent with Eq. (2) (C-03).** The paper places the nodes at ±4 mT, which under Eq. (2) means ΔB ≈ 4 mT; it then calls an expected ΔB ≈ 8 mT "consistent". 8 mT matches only the side-lobe width (or the node-to-node spacing, which is 2ΔB). The area used is not given. *Would resolve it:* the area with λ_L, and a fit of Ic(B).

**Whether the supercurrent flows through 150 nm of CrSb film is not established (B-03).** With the visible geometry (W ≈ 1.1 µm), R_N ≈ 0.27 Ω implies ρ ≈ 2 µΩ cm, the residual resistivity of the best bulk single crystals [C-003], in a 10 nm film. The pristine control also drops in a step at the same ≈ 0.56–0.6 K, which suggests a common superconducting element with Tc near 0.55 K rather than junction-specific proximity; the Nb stack and any adhesion layer are not described. *Would resolve it:* film sheet resistance from a Hall bar, a length series, and the full fabrication flow.

**The pristine control does not rule out conventional conduction (B-05).** One device with ≈ 30× higher resistance; "conventional metallic conduction" is how any proximity supercurrent flows.

**Lateral strain and "emergence" of SOC are inferred, not measured (A-07, A-05).** The AHE shows symmetry lowering and a switchable Hall vector, which [21] associates with canting of the Néel vector [C-004]; SOC exists in CrSb regardless. A canted, field-switchable moment also qualifies the "no stray field" framing (F-02, F-03).

**The mechanism is untested (E-02)** and the significance statements overreach (F-02, F-03).

## 4. Minor and cosmetic points

- A-04: 0.2784 and 0.2851 nm are d(0002) spacings; the c lattice constants are ≈ 0.557 and 0.570 nm. X-ray wavelength not stated.
- C-01: the "central maximum around B ≈ 0" is a maximum of Ic, a minimum of dV/dI; "periodic" rests on three lobes.
- D-03: the thermal length uses 4π; [10] uses 2π (≈ 221 nm instead of ≈ 156 nm at 250 mK).
- "Nearly two orders of magnitude" is a factor 51 (1.7 orders).
- C-04: edge-current/SOC explanation of side lobes is untested; ordinary non-uniformity not excluded.
- E-04: inversion symmetry is said to be broken in CrSb, but the paper gives the centrosymmetric space group P6₃/mmc.
- E-03 is hedged ("possible evidence") while p.4 says "strong evidence" and p.2 "unambiguous evidence".
- A-08: [21]'s abstract describes a canted order, which qualifies "preserving its compensated antiferromagnetic order".
- F-06: "establish ... platform for scalable superconducting spintronics" from one device.
- Number of devices, measurement temperature of the Hall data, excitation levels, Ic criterion and data availability are not stated.
- Reference list: several proper nouns in lower case ("josephson", "crsb"); [5] lacks an article number; the [36] title differs from the arXiv record's current title.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [10] Jeon et al. (C-001, full text): supports in part. It supplies the singlet formula with E_ex ≅ 2πk_B T_Néel for a non-collinear AFM; the paper applies it to an altermagnet without justification, and does not adopt [10]'s length series and collinear-AFM control.
- [21] Zhou et al. (C-004, abstract only): could not access the full text; the abstract supports a symmetry-driven AHE accompanied by a canted Néel vector. The specific statement that c-axis strain alone forbids the AHE could not be checked.
- [36] Long et al. (C-003, full text): does not support the use made of it; it contains no diffusion coefficient and concerns bulk crystals.
- [31] Esin et al. (C-005, full text): supports the paper's description; it also shows supercurrent through CrSb over 2 µm, attributed to surface states.
- Not cited but relevant: Kokkeler, Tokatly and Bergeret (C-002) on the diffusive proximity effect in altermagnets; Giil and Linder (C-007).
- Other references: records checked by script (35 of 36 with identifiers matched; one corrected identifier found by search); content not opened.

## 7. Methods

- Film growth and strain (Topic 1): RHEED and XRD sound; growth recipes, in-plane strain and bulk reference missing.
- Device fabrication (Topic 2): four-terminal geometry sound; fabrication flow, channel width and materials in the path missing; implied film resistivity is implausibly low.
- Measurement (Topic 3): appropriate configuration; excitation, thermometry, sweep direction and Ic criterion not stated.
- Consistency (Topic 4): Fig. 3 and Fig. 4 disagree in Ic and resistance; period vs nodes conflict.
- Controls and replication (Topic 5): one device per condition, one length, unmatched control; the most consequential gap.
- Model inputs (Topic 6): arithmetic correct; D and the depairing premise not supported.
- Data and processing (Topic 7): no data statement; Ic(B) shown as guides only.

## 8. What would settle the open questions

1. **(Smallest set for the Critical findings, with 2.)** A series of junction lengths (e.g. 50–400 nm) on one strained film and one pristine film of matched normal resistance, with Ic and IcRn vs length giving a measured decay length.
2. **(Smallest set, with 1.)** The diffusion coefficient of the device films from sheet resistance and carrier density, and a singlet decay length from altermagnet proximity theory for CrSb in the measured regime, compared with the measured decay length; plus a non-magnetic spacer reference.
3. Films with several controlled strain levels and matched resistance, with Ic plotted against strain (for F-01).
4. Ic(B), R(T) and I–V from one junction in one cooldown, both field-sweep directions, with the effective area stated and Eq. (2) or a non-uniform model fitted (for C-02, C-03, C-05).
5. The full fabrication flow, including any adhesion layer, an unannotated SEM, and the film's sheet resistance (for B-03).
6. RSMs and composition of both films, and a bound on the net moment of the strained film (for A-05, A-07, F-02).
7. Device counts, measurement parameters and the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: zero resistance below ≈ 0.55 K in the strained device | established |
| B-03: dissipationless supercurrent across 150 nm of CrSb | established in part |
| C-02: well-defined interference pattern, direct evidence of Josephson coupling | established in part |
| D-01: singlet coherence length ≈ 3 nm | not established |
| D-04: 150 nm exceeds the singlet length by nearly two orders of magnitude | not established |
| E-01: supercurrent carried by long-range spin-triplet pairs | not established |
| A-07: AHE shows lateral strain and emergent SOC | established in part |
| F-01: supercurrent is strain-engineered (title) | not established |
| F-02: altermagnets a route to long-distance supercurrents without stray fields | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Atomic image shows ordered lattice | 1 | Supported | none | Medium |
| A-02 | Streaky RHEED | 1 | Supported | none | High |
| A-03 | (0002) peak shifts 32.13° → 31.35° | 1 | Supported | none | High |
| A-04 | c-axis 0.2784 → 0.2851 nm, 2.4% | 2 | Partially Supported | Minor | High |
| A-05 | Mismatch gives uniform substantial strain | 2 | Unsupported | Major | Medium |
| A-06 | AHE absent in pristine, hysteretic in strained | 2 | Supported | none | Medium |
| A-07 | AHE implies lateral strain and emergent SOC | 2 | Partially Supported | Major | Medium |
| A-08 | Strain preserves compensated order [21] | 2 | Partially Supported | Minor | Medium |
| B-01 | Device description | 1 | Supported | none | Medium |
| B-02 | Zero resistance below ≈ 0.55 K | 2 | Supported | none | High |
| B-03 | Supercurrent across 150 nm of CrSb | 2 | Partially Supported | Major | Medium |
| B-04 | Pristine junction not zero-resistance | 1 | Supported | none | High |
| B-05 | Pristine rules out conventional conduction/pinholes | 2 | Unsupported | Major | High |
| B-06 | Josephson-like I–V, Ic falls with T | 1 | Supported | none | Medium |
| C-01 | Periodic modulation, nodes ±4 mT | 1 | Partially Supported | Minor | High |
| C-02 | Interference pattern proves Josephson coupling | 2 | Partially Supported | Major | Medium |
| C-03 | Expected ΔB ≈ 8 mT consistent | 2 | Contradicted | Major | High |
| C-04 | Side lobes from SOC edge currents | 2 | Unsupported | Minor | Medium |
| C-05 | Fig. 4 is the strained junction at 250 mK | 1 | Contradicted | Major | Medium |
| D-01 | ξ_singlet ≈ 3 nm with D ≈ 0.01 m²/s | 2 | Unsupported | Critical | Medium |
| D-02 | Singlet depairing set by T_N | 2 | Unsupported | Critical | Medium |
| D-03 | ξ_triplet ≈ 160 nm at 250 mK | 1 | Partially Supported | Minor | Medium |
| D-04 | 150 nm far exceeds singlet length | 2 | Unsupported | Critical | Medium |
| E-01 | Long distance implies triplet pairs | 3 | Unsupported | Critical | Medium |
| E-02 | Spin mixing plus SOC rotation mechanism | 3 | Unsupported | Major | Medium |
| E-03 | Combined data are possible evidence for triplets | 2 | Partially Supported | Minor | Medium |
| E-04 | FFLO feasible, inversion broken | 2 | Unsupported | Minor | Medium |
| F-01 | Strain-engineered supercurrent (title) | 3 | Unsupported | Critical | Medium |
| F-02 | Altermagnets: route without stray fields | 3 | Partially Supported | Major | Medium |
| F-03 | Approach removes stray-field and multilayer obstacles | 3 | Unsupported | Major | Medium |
| F-04 | Supercurrent in AM junctions still scarce despite [31] | 1 | Supported | none | High |
| F-05 | CrSb is a g-wave altermagnet [34] | 1 | Supported | none | High |
| F-06 | Altermagnets established as a platform | 3 | Unsupported | Minor | Medium |

Counts: 10 Supported, 9 Partially Supported, 12 Unsupported, 2 Contradicted, 0 Cannot Evaluate (33 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jeon et al., Nat. Mater. 20, 1358 (2021) [10] | full_text | confirmed |
| C-002 | Kokkeler, Tokatly, Bergeret, SciPost Phys. 18, 178 (2025) | full_text | confirmed |
| C-003 | Long et al., arXiv:2601.14526 (2026) [36] | full_text | confirmed |
| C-004 | Zhou et al., Nature 638, 645 (2025) [21] | abstract | confirmed |
| C-005 | Esin et al., JETP Lett. 123, 556 (2026) [31] | full_text | confirmed |
| C-006 | Reimers et al., Nat. Commun. 15, 2116 (2024) [34] | full_text | confirmed |
| C-007 | Giil and Linder, Phys. Rev. B 109, 134511 (2024) | full_text | confirmed |
| C-008 to C-020 | Paper references mentioned in the review by record only ([6], [8], [13], [14], [24], [25], [30], [35], [38]–[42]) | metadata | unverified |

## Appendix C: Limits of this review

- [21] was reached only as an abstract; its statements about c-axis strain and T_N could not be checked there (T_N was checked in C-006).
- References mentioned only as records ([6], [8], [13], [14], [24], [25], [30], [35], [38]–[42]) were not opened; no verdict rests on them.
- No supplementary material exists; no data were available; values from figures were read from rendered page images and carry reading uncertainty of a few percent (larger for colour-map resistances).
- The channel width (≈ 1.1 µm) and hence the implied film resistivity are the reviewer's estimates from the scale bar of an annotated SEM image.
- The theory sources (C-002, C-007) treat d-wave and generic altermagnets; their application to g-wave CrSb in the regime of this device is a judgement experts might weigh differently, hence Medium confidence on D-01, D-02, D-04, E-01.
- The review was run in a single agent with no sub-agents; Phase 7 was not done in a fresh context.
