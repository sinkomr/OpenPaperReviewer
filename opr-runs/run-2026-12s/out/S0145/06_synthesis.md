# Review of "Unconventional magnetoelastic behavior in Al-rich Co–Fe–Al Films with inverse-Heusler-like local order for flexible spintronics"

| | |
|---|---|
| Paper | arXiv:2609.31545, version v1 (25 Sep 2026) |
| Notices on the paper | none found on the arXiv page (opened 2026-12-19); a later journal version exists (Phys. Rev. Applied, 2026-11-30, doi:10.1103/1699-93td), not reviewed |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0–6). Phase 7 sub-agent: claude-sonnet-5-5; effort: 10 (reasoning_effort value shown to the sub-agent; no level name) |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplemental Material was not in the PDF; it was read from the files in the arXiv source archive of v1 and is referred to as "SM".

## 1. Summary

The paper reports, for 25 nm Co–Fe–Al films (≈ 52 at.% Al, called amorphous) on polyimide, that bending rotates the in-plane easy axis by about 90° between tension and compression, and that the saturation magnetization measured by SQUID is 14% higher at −0.25% strain and 22% lower at +0.25% than at zero. It attributes the latter, with DFT+U calculations on an ordered Al2CoFe cell, to a competition between exchange splitting and crystal-field effects in an "inverse-Heusler-like local environment". The easy-axis switching is well shown by three kinds of MOKE data and gives a positive magnetostriction sign. The headline Ms claim and its explanation are not established: the Ms values come from separate films (one deposition per strain state, made on convex or concave molds) with no replicates or uncertainties and with an absolute scale about twice that of Co2FeAl films in the literature; no stoichiometric or other-composition control shows that the response is specific to Al-rich films; the cited literature for the "conventional" behaviour does not report it; the plotted anisotropy constant is a shape-dominated out-of-plane quantity rather than an in-plane magnetoelastic constant, and the magnetostriction value 4.8 × 10^-6 does not follow from the paper's own stress formula; and the DFT cell differs from the film in composition, structure, strain type and range, with only the sign of the response in agreement.

**In plain language.** The authors bent a thin metal film on plastic and saw that its preferred magnetic direction turns by 90° when the bend is reversed; that part is solid. They also report that the film's overall magnetization goes up or down with bending, in the opposite way from what they expect, and they explain this with computer models of an ordered crystal. The magnetization data come from different films made on differently curved holders without repeats, and the models do not match the real film closely enough to explain it. The claim that this opens a route to "programmable" magnetic devices is therefore not yet supported.

## 2. What the paper establishes

- **Easy-axis switching under bending (B-01, B-04, B-05; D-01).** Loops (Fig. 2), remanence ratios (Fig. 3a), the angular coercivity plot (Fig. 3b) and domain images (SM Fig. S7) all show an in-plane easy axis along the strain axis under tension and perpendicular under compression, switching already at |ε| ≈ 0.03%. Positive magnetostriction (the sign of D-01) follows from this behaviour. The result agrees with known behaviour of positive-magnetostriction films [C-001].
- **Composition and morphology (A-01, A-04 in part).** EDXS gives ≈ 53 at.% Al (Al 52.9, Co 28.8, Fe 18.3), and the SEM image at +0.25% tension shows no cracks (SM Figs. S4, S5).
- **What the DFT calculations show as calculations (E-03, E-05).** In the ordered Al2CoFe cell, the Co moment is antiparallel to Fe at zero strain and parallel at −1 to −5%, with the total moment 1.98 µB at 0%, 3.14 µB at −1% and 1.4–1.5 µB at +1 to +5%; stoichiometric Co2FeAl stays at 5 µB. Methods done well: the Landau algebra (Eqs. 1–7) is correct, and the paper says plainly that the models are not the amorphous structure and that the Landau model is not a fit.

## 3. Main problems

### 3.1 Critical

#### I-1: Nothing shows that the Ms response is specific to Al-rich composition (C-02, F-02)

The title, abstract and p. 4 assert a "fundamentally modified magnetoelastic response in the Al-rich regime" and that "local compositional tuning can fundamentally alter magnetoelastic behavior". Only one composition (≈ 52 at.% Al) is made and measured (SM Fig. S5); no stoichiometric Co2FeAl film or composition series is measured by the same protocol. The comparison is with a "commonly reported" trend whose cited sources do not report it (I-6). The paper's own positive magnetostriction (D-01) is the conventional one, so the coupling itself is not altered. What would resolve it: the same bending protocol and SQUID analysis on Co2FeAl and on several Al contents, several films per state.

#### I-2: The mechanism and the "inverse-Heusler-like local order" belong to an ordered model, not to the film (E-06, E-07, F-01, F-03)

The abstract says that first-principles calculations "reveal" an origin in "competition between exchange splitting and crystal-field effects in an inverse-Heusler-like local environment". The films are called amorphous (no structural data, A-02), the paper says its models "do not represent the exact amorphous structure", and the film has Co:Fe = 1.57:1 (SM Fig. S5) while the cell is Co:Fe = 1:1. The DFT strains are 1–5% "epitaxial" (Table I; the text says "uniaxial") against 0.25% uniaxial in the experiment, nothing is computed between 0 and 1%, and the calculated response is a jump (Co moment −0.71 to +0.91 µB between 0 and −1%) not a graded change. No calculation quantifies exchange or crystal-field splitting; the SM PDOS does not show the stated monotonic sharpening (E-08); the Landau coefficients are not fitted (E-09). No experiment resolves Co and Fe moments, so "sublattice compensation" and "programmable functionality" (F-03) are not observed. The paper states the model limit itself, but its title, abstract and summary go on to use the model's local order as the film's, so the limitation rule does not lower the rating of F-01. E-06 is rated Major, not Critical: a model-level origin (the Co moment changes sign, p. 4, right column, Table I) stands, while the named exchange-against-crystal-field competition and the link to the film do not. What would resolve it: a local-structure probe (EXAFS), XMCD on strained films, and a calculation with the film's composition and uniaxial strain between 0 and 0.5% with energies of the magnetic states and a U scan.

### 3.2 Major

#### I-3: The Ms trend comes from separate films without replicates, and the scale is inconsistent with the paper's loops (C-01, B-06)

Per SM S2, S7 and Table S1, the SQUID films were deposited on convex or concave molds and then flattened, one film per strain state, so the trend in Fig. 4a is between depositions. No error bars or numbers of films are given. Curvature-dependent deposition geometry could change thickness or composition with the sign of the strain. The quoted size is large: −21.9% and +14.0% at ±0.25% (recomputed) for a strain that changes the volume by ≈ 0.1%; stoichiometric Co2FeAl in the paper's own DFT changes by 0.4% over +5% (Fig. 5a). The absolute Ms (1.02 × 10^6 A/m) is 2.7 µB per transition-metal atom (2.3–3.1 µB for ± 15% atomic volume), twice the ≈ 1.39 µB per atom for a 20 nm Co2FeAl film on Kapton [C-001] (lattice parameter assumed), though the film has 53 at.% Al. (The out-of-plane loops in SM Fig. S8 saturate at ≈ 8–15 on a field axis labelled mT, 1% of µ0Ms; the same factor at all three films suggests that the axis is mislabelled, so this is a labelling inconsistency, not evidence against Ms.) "Reversible tuning of ... saturation magnetization" (B-06) cannot follow from separate films. What would resolve it: several films per state with measured thickness and area, one film followed through strain and release, and the field axis of SM Fig. S8 corrected or explained.

#### I-4: The DFT-to-experiment comparison and the robustness of the calculation are not shown (E-04, E-08, E-10)

Only the sign of the response agrees (E-04). Experiment: 5.08 µB per formula unit at the model volume and still rising to 5.8 at −0.25%; model: 1.98 and a plateau at 3.14. "It is seen that any change in the U parameters ... does not impact the results significantly" (E-10) has no data though the result is a magnetic-state transition at U_Co = 3.5 and U_Fe = 4.5 eV. Fig. S9 does not show the sharpening with tension that the text states (E-08). Table I and Fig. 5b totals differ by up to 0.8 µB (E-02). What would resolve it: the calculated and measured changes on one scale at the same strains, U scan and starting-state energies.

#### I-5: The anisotropy constant is not an in-plane magnetoelastic constant, and the magnetostriction value does not follow from the paper's stress formula (D-02, D-03)

Fig. 4b Ku (0.50–0.96 × 10^6 J/m³) is 1.1–1.34 times µ0Ms²/2 at all seven points and implies µ0Hs = 1.25–1.72 T, which is the size of µ0Ms. SM S7 says Ku comes from SQUID loops, "the saturation field along the hard axis", "from the high-field region"; the only SQUID hard axis shown is out of plane. So Ku is a shape-dominated out-of-plane quantity that follows Ms² (two thirds of its fall at +0.25% is the fall of µ0Ms²/2); it is not the in-plane constant that governs easy-axis switching (the MOKE loops give 10–75 mT, Ku ≈ 10^3–10^4 J/m³) and not a magnetoelastic constant (D-02, Partially Supported). As printed, the out-of-plane loops of SM Fig. S8 give Hs of 8–15 mT, 100 times lower, which agrees in size with Fig. 4b only if the S8 field axis is in units of 100 mT; the paper states neither. The stress axis of Fig. 4c (6.4, 25.7, 53.6) is about 83 times σ = Eε/(1−ν²) with E = 234 GPa (reproduced to 1–2% by E ε[%] (1−ν²)); with the stated formula the slope gives |λ| ≈ 2.5 × 10^-4 with negative sign, not 4.8 × 10^-6, and the fit has a large intercept (D-03, Contradicted: the basis is Fig. 4c and SM S2/S8). The reference value of Gueye et al. is 14 × 10^-6 [C-001]. The sign of λ is unaffected (D-01), but the easy-axis switching at −0.03% needs a coefficient 9–18 times the quoted one. What would resolve it: Ku from in-plane hard-axis loops with the shape contribution separated, stress with units, and λ from the slope of ΔKu against σ with an uncertainty.

#### I-6: The cited literature does not report the contrast the paper rests on (C-03)

"Opposite to the behavior commonly reported in Heusler alloys [24–26]": [25] is a study of Co/Pt multilayers (anomalous Nernst effect, C-004), [26] is a review with no Heusler content and no Ms-against-strain trend (C-005, full text), and [24] is a DFT study of spin polarisation of Co2FeAl under strain (C-003, abstract, no magnetization trend visible). What would resolve it: cite measured Ms-against-strain data on Heusler films, or drop the contrast.

## 4. Minor and cosmetic points

- A-02: the films are called amorphous (p. 2; SM S1) with no XRD, TEM or electron diffraction in the paper or the SM. Rated Minor on the rubric's tests: the MOKE and SQUID results do not depend on it, and its use to justify the ordered model is covered by F-01 and E-06. GIXRD or TEM would settle it.
- B-02, B-03: "increased loop squareness" under tension and "Mr/Ms increases from 0.22 to 0.89" are relative to the opposite strain; the unstrained film is already square (Mr/Ms ≈ 1.00 in Fig. 3a).
- A-03: strain is nominal from the mold radius, with radii not tabulated; two strain procedures (post-deposition bending for MOKE; pre-bent deposition for SQUID) are lumped together in the main text.
- A-04: SEM shown only at +0.25%; compressive buckling is not shown.
- E-01: thermodynamic stability rests on an unshown negative formation energy; phonons only at 0%.
- E-02: Table I and Fig. 5b totals differ by up to 0.8 µB; no energy comparison of magnetic states.
- E-09: the Landau model is explicitly not fitted.
- SM S3 reads "8-Co, 4-Fe, and 4-Si" (a slip for Al); the main text repeats the strain definition in two successive sentences and spells "inverse-Huesler"; Ref. [41] has no title.
- Fig. 3b has a signed radial axis and no error bars.

## 5. Concerns raised at intake

None: this was a standard review in an automated run, and the intake question was not asked.

## 6. References

Five references were read: [47] Gueye et al. and [48] Mahfouzi et al. (full text): they report magnetostriction of the order of 10^-5 for Co2FeAl (14 × 10^-6 measured) and calculated ppm-scale values; they support a coefficient of that order, in part, and are not on an Al-rich amorphous film (C-001, C-002). [24] (abstract): DFT of Co2FeAl, spin polarisation under strain; could not be judged for a magnetization trend (C-003). [25] (abstract): Co/Pt multilayers, does not support (C-004). [26] (full text): a review, does not support (C-005). Medium- and low-priority references (e.g. [28]–[31], [37]–[46]) were not opened; no claim of this review relies on them.

## 7. Methods

Sound: the MOKE loops, Mr/Ms and domain images for the easy-axis behaviour; the Landau algebra; the stoichiometric DFT reference. Gaps: strain calibration and two procedures not separated; structure and thickness not measured; magnetometry without replicates, background or raw moments; a mislabelled field axis in SM Fig. S8; a stress axis mis-scaled; Ku that is a shape-dominated out-of-plane quantity; DFT strain type, range and model composition mismatched; no data or code availability statement. Topics 1–8 of `05_methods.md`.

## 8. What would settle the open questions

Smallest set that would resolve the Critical findings (marked *):
1. * The same bending protocol and SQUID analysis on stoichiometric Co2FeAl and on a series of Al contents, several films per state, with thickness (XRR) and area measured (I-1, I-3).
2. * One film measured flat, bent, and flat again by SQUID and MOKE (I-3, B-06).
3. * An element-resolved measurement (XMCD) and a local-structure measurement (EXAFS or PDF) on the strained film (I-2).
4. * A DFT calculation with the film's Co:Fe ratio, uniaxial strain between 0 and 0.5%, energies of FM and ferrimagnetic states at each strain, a U scan, and numerical exchange and ligand-field splittings (I-2, I-4).
5. Ku from in-plane hard-axis loops and a stress axis with units, λ from the slope with uncertainty (I-5).
6. GIXRD or TEM (A-02); measured Ms-against-strain data on Heusler films cited in place of [24–26] (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: easy axis reverses under compression | established |
| D-01: conventional positive magnetostriction coefficient | established (sign); the size is not given in the claim |
| C-01: Ms increases under compression, decreases under tension | established in part |
| C-02: a fundamentally modified response in the Al-rich regime | not established |
| E-04: DFT "consistent with the experiment" | established in part (sign only) |
| E-06: origin in exchange against crystal field in an inverse-Heusler-like environment | established in part (a model-level origin, the Co-moment sign change; the named competition and the link to the film are not established) |
| E-07: sublattice-dependent state, reconfiguration of Co and Fe moments | established in part (calculation only) |
| F-01: an inverse-Heusler-like local environment | not established |
| F-02: compositional tuning fundamentally alters magnetoelastic behavior | not established |
| F-03: strain-controlled sublattice compensation as a route to programmable functionality | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Al ≈ 52 at.% by EDXS | 1 | Supported | none | Medium |
| A-02 | Films are amorphous | 1 | Unsupported | Minor | Medium |
| A-03 | Strain 0–0.25% by bending | 1 | Partially Supported | Minor | Medium |
| A-04 | No cracks or buckling to 0.25% | 1 | Partially Supported | Minor | Medium |
| B-01 | Easy axis reverses under compression | 1 | Supported | none | High |
| B-02 | Tension: higher coercivity, squarer loops | 1 | Partially Supported | Minor | High |
| B-03 | Mr/Ms values | 1 | Partially Supported | Minor | High |
| B-04 | Near-90° switching of Hc | 1 | Supported | none | Medium |
| B-05 | Domains follow anisotropy | 1 | Supported | none | Medium |
| B-06 | Reversible tuning of K, Hc, Ms | 2 | Partially Supported | Major | Medium |
| C-01 | Ms up in compression, down in tension | 3 | Partially Supported | Major | Medium |
| C-02 | Modified response in the Al-rich regime | 3 | Unsupported | Critical | High |
| C-03 | Opposite to Heusler behaviour [24–26] | 2 | Unsupported | Major | Medium |
| D-01 | Positive magnetostriction coefficient | 2 | Supported | none | Medium |
| D-02 | Ku vs strain (Fig. 4b) | 2 | Partially Supported | Major | Medium |
| D-03 | λ = 4.8e-6, consistent with literature | 2 | Contradicted | Major | Medium |
| E-01 | Al2CoFe stable | 1 | Partially Supported | Minor | Medium |
| E-02 | Antiparallel Co–Fe at 0% | 2 | Partially Supported | Minor | Medium |
| E-03 | Inverted response in the model | 2 | Supported | none | Medium |
| E-04 | DFT consistent with experiment | 2 | Partially Supported | Major | Medium |
| E-05 | Co spin flip under compression | 2 | Supported | none | Medium |
| E-06 | Origin: exchange vs crystal field | 3 | Partially Supported | Major | Medium |
| E-07 | Sublattice-dependent state | 3 | Partially Supported | Major | Medium |
| E-08 | Tension sharpens DOS near EF | 2 | Unsupported | Major | Medium |
| E-09 | Landau parameter space | 2 | Unsupported | Minor | Medium |
| E-10 | U-insensitivity | 2 | Unsupported | Major | Medium |
| F-01 | Inverse-Heusler-like local environment | 3 | Unsupported | Critical | High |
| F-02 | Compositional tuning alters magnetoelasticity | 3 | Unsupported | Critical | High |
| F-03 | Route to programmable functionality | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Gueye et al., Appl. Phys. Lett. 105, 062409 (2014), doi:10.1063/1.4893157 | full_text | confirmed |
| C-002 | F. Mahfouzi, G. P. Carman, N. Kioussis, Phys. Rev. B 102, 094401 (2020), doi:10.1103/PhysRevB.102.094401 | full_text | confirmed |
| C-003 | A. Ahmad, S. K. Srivastava, A. K. Das, J. Phys.: Condens. Matter 32, 415606 (2020), doi:10.1088/1361-648x/ab9f4f | abstract | confirmed |
| C-004 | P. Martinez Outomuro et al., Adv. Electron. Mater. 12, e70423 (2026), doi:10.1002/aelm.70423 | abstract | confirmed |
| C-005 | M. Oh, Y. Kim, M. Ha, npj Spintronics 4, 3 (2026), doi:10.1038/s44306-025-00122-y | full_text | confirmed |

## Appendix C: Limits of this review

- The SM was read from the arXiv source archive of v1 (text and nine images); it contains no raw data. The journal version (Phys. Rev. Applied, 2026-11-30) could not be read (HTTP 403) and may differ from v1.
- Refs. [24] and [25] were read at abstract level; the verdict on [24] is "Could not access". Other references of the paper were not opened.
- Values read from plots carry the reading uncertainty stated (Ms ± 0.05 × 10^5 A/m, Ku ± 0.01 × 10^6 J/m³, Mr/Ms ± 0.02, loop fields ± 3–5 mT); the DOS discussion (E-08) rests on a visual reading of SM Fig. S9. Atomic volumes used for moments per atom (11.5 Å^3 ± 15%) and the film modulus (234 GPa, from the SM) are assumptions or the paper's own values; the recalled expectation that moments grow with lattice expansion was not checked against a source.
- The field axis of SM Fig. S8 is labelled mT; the reading that it is in units of 100 mT (kOe) rests on the factor of 100 at all three films and on µ0Ms, and is not stated in the paper. Hs values read from that figure are by eye (± 2 units).
- No measurement was repeated and no calculation was reproduced; the review uses the paper's own numbers.
- This is an AI-assisted draft for a qualified person to check.
