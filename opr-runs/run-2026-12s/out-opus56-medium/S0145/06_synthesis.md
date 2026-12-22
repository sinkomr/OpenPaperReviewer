# Review of "Unconventional magnetoelastic behavior in Al-rich Co–Fe–Al Films with inverse-Heusler-like local order for flexible spintronics"

| | |
|---|---|
| Paper | arXiv:2609.31545, v1 (25 September 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that thin Al-rich Co-Fe-Al films on polyimide rotate their magnetic easy axis when bent. It also reports that their saturation magnetization (Ms) rises in compression and falls in tension, and explains this with first-principles calculations on an ordered Al2CoFe crystal. The easy-axis rotation, and with it a positive magnetostriction, is well shown. The Ms effect is not shown to come from strain: according to the supplement, the SQUID films were each grown on a differently curved mold and then flattened, so every point is a different film, with no thickness check reported. The explanation does not reach the film either. No local structure was measured, the model has 2.6 times too little magnetization, and its smallest strain is four times the largest one applied. The most important reason for doubt is that Ms was never followed on one film while its strain changed.

**In plain language.** Bending these films turns the direction in which they prefer to be magnetized, and the paper shows this clearly. It also says that squeezing makes the films more magnetic and stretching makes them less so. That comparison was made between different films, grown on differently curved supports, so differences of 15 to 20% in thickness or area could produce the same result. The computer model offered as the explanation describes an ordered crystal that differs from the real film in several ways that can be checked.

## 2. What the paper establishes

- **The easy axis switches by about 90° between tension and compression** (B-03, B-04, B-06, B-08). Loops for two field directions, remanence at many strains and domain images agree. These measurements used films bent after growth, so growth differences do not explain the result.
- **The magnetostriction is positive** (B-09). This follows from the direction of the switching. It does not depend on the numerical analysis criticised below.
- **Coercivity along the strain direction rises in tension** (B-01), and the films are magnetized in the plane (C-08).
- **In the calculation, Al2CoFe has a larger moment in compression than in tension** (D-06), with the Co moment changing sign (D-08). Co2FeAl hardly responds (D-04, D-10), in line with independent work [C-003].
- **The Landau algebra is correct** (E-04), and one order parameter would not be enough for the calculated moments (E-03).
- The stack, the nominal strain range and the plotted trend of Ku are described consistently (A-01, A-06, C-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed mechanism is not connected to the measured film (A-04, D-01, D-07, D-11, E-01, E-02, F-02)

The title and abstract attribute the film's behaviour to inverse-Heusler-like local order and to compensation between Co and Fe moments. Four gaps separate the calculation from the film.

- **No structural evidence.** The only structural data are SEM, AFM and EDXS. None shows which atoms neighbour Co or Fe. The paper itself says the films are amorphous (p. 2) and that the models "do not represent the exact amorphous structure" (p. 4), but the abstract drops this caveat.
- **The model is not an inverse Heusler cell.** In the inverse (XA) structure the two like atoms are neighbours, at (0,0,0) and (¼,¼,¼) [C-007]. In the paper's Al2CoFe cell (Figs. 5b, S2c) the two Al atoms are (½,½,½) apart, which is the regular L2_1 arrangement.
- **The magnitudes do not match.** The model gives 1.98 µB per 46.06 Å^3, or 4.0 × 10^5 A/m; the film has 10.2 × 10^5. Even the model's high-moment state (6.3 × 10^5) is below every measured value.
- **The strains do not overlap.** Calculations step by 1%; the experiment stops at 0.25%. The model jumps by 59% between 0 and −1% and is then flat.

No measurement resolves Co and Fe moments separately. What would resolve it: element-resolved magnetometry (XMCD) on one film with and without strain, and EXAFS for the local structure.

### 3.2 Major

#### I-2: Composition is said to change the magnetoelastic response, but only one composition was made (C-02, C-03, F-01)

The abstract says the results "demonstrate that local compositional tuning can fundamentally alter magnetoelastic behavior". The paper contains one film composition and no stoichiometric control. The comparison with Co2FeAl is made between two calculated crystals. That calculation does show an effect of composition, at strains of 1% or more (D-06, D-10), and this is the form in which the claim stands. It is not shown for films.

The contrast with what is "commonly reported in Heusler alloys [24–26]" is also thin. Ref. [24] supports the direction, in a calculation with a change under 1% for 1% strain [C-003]. Ref. [25] concerns the Nernst effect in Co/Pt [C-004]. Ref. [26] is a sensor review in which no Heusler alloy was found [C-005]. What would resolve it: a Co2FeAl film taken through the same procedure.

#### I-3: The Ms trend compares different films, and reversibility was not tested (B-07, C-01)

The supplement (table of strain methods) states that SQUID films were made by "Method 2": grown on convex or concave molds, then flattened. One film can carry only one strain this way. Fig. 4(a) therefore compares separately grown films, and the main text does not say so clearly.

Ms is moment over nominal volume. The effect, −22% and +14%, would follow from equal errors in thickness times area. Growth on convex and concave surfaces can differ systematically, so even a consistent sign is not proof of strain. For scale, a uniform 1% compression changes the calculated Co2FeAl moment by under 1% [C-003].

The summary claims "reversible tuning" of anisotropy, coercivity and Ms. The MOKE data support tuning of anisotropy and coercivity in both senses on one sample (supplement S2, S6). No loop after release is shown, and Ms was not followed on a film being bent. What would resolve it: SQUID on one film at 0, +0.25%, −0.25% and 0 again.

#### I-4: The composition and the magnetization conflict at the stated thickness (A-03)

With 52.9 at.% Al, 25 nm thickness and Ms = 1.02 × 10^6 A/m, each Co or Fe atom would carry about 2.7 µB, and 3.1 µB in compression. The highest average for any Fe-Co alloy is 2.42 µB [C-006], and Al should reduce it. The measured Ms is that of stoichiometric Co2FeAl (1.01 × 10^6 A/m for 5 µB per formula unit).

Either the Al content is overestimated or the magnetic volume is underestimated. The EDXS spectrum (Fig. S5) makes the first possible: the Al signal is a very small peak beside a dominant, unlabelled one near 1.75 keV. What would resolve it: areal densities of Al, Fe and Co by RBS or ICP-MS.

#### I-5: The anisotropy constant and magnetostriction value do not follow from the data (C-04, C-06)

- **Ku is the wrong quantity.** The plotted 0.5–0.96 × 10^6 J/m³ is within 13–34% of the shape anisotropy µ0Ms²/2 at 0 and ±0.25%. The in-plane anisotropy seen by MOKE at +0.12% is 1.4 × 10^4 J/m³, 46 times smaller, and it grows with tension while the plotted Ku falls.
- **The slope has the wrong sign.** With Ku = (3/2) λσ, the falling line in Fig. 4(c) gives λ = −3 × 10^-3 on the plotted scale (if in MPa), or −2.5 × 10^-4 with stress from the stated modulus. The paper reports +4.8 × 10^-6.
- **The axes are inconsistent.** Stress in Fig. 4(c) has no unit and is 12 times below the value from E = 234 GPa. The field axis of Fig. S8 (±20 mT) is about 100 times too small for a film with µ0Ms = 1.3 T.

The positive sign of λ survives through B-09. What would resolve it: λ from the in-plane hard-axis loops already measured.

#### I-6: The calculated DOS does not change in tension as the text says (D-09)

The text says tension "sharpens the DOS near EF". Fig. S9 shows the opposite: the sharp peak sits at EF without strain, and at +3% it is about half as high and 0.5 eV below. The electronic mechanism given for the loss of moment in tension therefore needs another basis; the calculated moments themselves are not affected. What would resolve it: orbital-resolved DOS and N(EF) at −1, 0 and +1%.

## 4. Minor and cosmetic points

- A-02: "amorphous" is stated without diffraction.
- A-05: cracking was checked in one image at +0.25%, not in compression.
- B-02: the loop in Fig. 2(a) is squarer at +0.25%, but Fig. 3(a) plots squareness falling from 1.00 to about 0.9.
- B-05: "increases from 0.22 to 0.89" runs from −0.25% to +0.25%, not from the unstrained film.
- C-07: the cited values for Co2FeAl are 13.8 × 10^-6 [C-001] and roughly 15–30 × 10^-6 [C-002], 3 to 6 times larger than reported here.
- D-02: insensitivity to U is stated without data.
- D-03: the formation energy is not given, and a negative value does not show stability against CoAl and FeAl.
- D-05: at zero strain Table I gives Co + Fe = 1.18 µB, while Fig. 5(b) plots a total of 1.98; at every other strain the sum exceeds the total. The calculated inversion rests on the values at −1% and +1% and is unaffected, but the unstrained state, and energies of the competing solutions, should be checked.
- E-05: in the antiparallel state, a larger Co stiffness raises the net moment, not lowers it.
- E-06: closeness to an instability is inferred, not calculated.
- F-03: the outlook for devices rests on the anisotropy response only.
- Fig. 3(b): the coercivity is not the same at θ and θ+180°, as it must be.
- The text cites Fig. 2(b) and (c) for compression; it should be (b) and (d). Strain in the DFT is called uniaxial in the text and epitaxial in Table I. ν is 0.33 in one supplement section and 0.3 in another. The supplement describes the Co2FeAl cell as containing Si.

## 6. References

Five of the paper's references were read closely: [24], [26], [47] and [48] in full text and [25] as an abstract. [24], [47] and [48] support their use in part. [26] does not support it. [25] could not be judged fully from its abstract, though it is not about Heusler alloys. Ref. [27], the supplement, is an empty entry. Of 45 identifiers looked up, 42 matched; the bibliography gives ref. [45] the DOI of ref. [47], ref. [41] has a different year, and the identifier for [9] was not found.

## 7. Methods

- **MOKE:** sound. Two field directions, both bending senses, post-growth bending and imaging.
- **SQUID:** different films at each strain, no film count, no thickness or area uncertainty.
- **Ku and λ:** taken from the out-of-plane response; units inconsistent.
- **Composition and structure:** EDXS only; no diffraction or local probe.
- **DFT:** settings and convergence stated, and Co2FeAl agrees with other work; the cell label, zero-strain moments and missing U test need attention.
- **Availability:** no data statement. The supplement is not in the PDF and was found only in the arXiv source bundle.

## 8. What would settle the open questions

1. **(Critical and most decisive)** SQUID on one film, grown flat, at 0, +0.25%, −0.25% and 0. It tests whether the effect exists.
2. **(Major)** The same series on a stoichiometric Co2FeAl film.
3. **(Critical)** XMCD at the Co and Fe edges on the film, unstrained and strained, and EXAFS for local order.
4. Areal atom counts (RBS or ICP-MS) and X-ray reflectivity thickness on the SQUID films.
5. λ recomputed from the in-plane hard-axis loops, with units and uncertainty.
6. DFT within ±0.5% strain, with energies of both magnetic states, several U values, and a disordered cell at the film's composition.

Items 1 and 3 are the smallest set that would resolve the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: films contain about 52 at.% Al | established in part |
| A-04: inverse-Heusler-like local order in the films | not established |
| B-06: easy axis switches by nearly 90° | established |
| B-09: positive magnetostriction | established |
| C-01: Ms rises in compression, falls in tension | established in part |
| E-01: origin in exchange against crystal field in that environment | not established |
| E-02: consistent with reconfigured Co and Fe moments | established in part |
| F-01: composition can fundamentally alter magnetoelastic behaviour | established in part (in calculations only) |
| F-02: sublattice compensation as a route to programmable magnetism | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film stack | 1 | Supported | none | Medium |
| A-02 | Films are amorphous | 1 | Unsupported | Minor | High |
| A-03 | Composition is Al-rich | 2 | Partially Supported | Major | Medium |
| A-04 | Inverse-Heusler-like local order in the films | 2 | Unsupported | Critical | High |
| A-05 | No cracks up to 0.25% | 1 | Partially Supported | Minor | High |
| A-06 | Applied strain range | 1 | Supported | none | Medium |
| B-01 | Coercivity rises in tension | 1 | Supported | none | High |
| B-02 | Squareness increases in tension | 1 | Partially Supported | Minor | High |
| B-03 | Perpendicular direction is hard in tension | 1 | Supported | none | High |
| B-04 | Axes exchange in compression | 1 | Supported | none | High |
| B-05 | Remanence values | 1 | Partially Supported | Minor | High |
| B-06 | Easy axis switches by 90 degrees | 1 | Supported | none | High |
| B-07 | Reversible tuning | 2 | Partially Supported | Major | High |
| B-08 | Domains follow the anisotropy | 1 | Supported | none | High |
| B-09 | Magnetostriction is positive | 1 | Supported | none | High |
| C-01 | Ms rises in compression and falls in tension | 3 | Partially Supported | Major | High |
| C-02 | Inversion shows a modified magnetoelastic response | 3 | Unsupported | Major | High |
| C-03 | Opposite to commonly reported behaviour | 2 | Partially Supported | Major | High |
| C-04 | Ku quantifies the strain-dependent anisotropy | 2 | Contradicted | Major | High |
| C-05 | Shape of Ku against strain | 1 | Supported | none | High |
| C-06 | Value of the magnetostriction coefficient | 2 | Contradicted | Major | High |
| C-07 | λ agrees with earlier reports | 1 | Partially Supported | Minor | High |
| C-08 | In-plane anisotropy dominates | 1 | Supported | none | High |
| D-01 | Model cell and its ordering | 2 | Partially Supported | Major | High |
| D-02 | Results do not depend on U | 2 | Unsupported | Minor | High |
| D-03 | Model structure is stable | 2 | Partially Supported | Minor | High |
| D-04 | Co2FeAl moment follows Slater-Pauling | 1 | Supported | none | High |
| D-05 | Zero-strain moments of Al2CoFe | 2 | Partially Supported | Minor | Medium |
| D-06 | Calculated inversion in Al2CoFe | 2 | Supported | none | Medium |
| D-07 | Calculation agrees with experiment | 3 | Partially Supported | Major | High |
| D-08 | Co moment reverses in compression | 2 | Supported | none | Medium |
| D-09 | DOS sharpens in tension | 2 | Contradicted | Major | High |
| D-10 | Co2FeAl is insensitive to strain | 1 | Supported | none | High |
| D-11 | Ordered model captures the film | 2 | Unsupported | Major | High |
| E-01 | Origin of the unconventional response | 3 | Unsupported | Critical | High |
| E-02 | Reconfiguration of Co and Fe moments | 2 | Partially Supported | Major | Medium |
| E-03 | One order parameter is not enough | 1 | Supported | none | High |
| E-04 | Linear response of the two sublattices | 1 | Supported | none | High |
| E-05 | How tension lowers the net moment | 1 | Partially Supported | Minor | High |
| E-06 | Al2CoFe is near a soft instability | 2 | Unsupported | Minor | Medium |
| F-01 | Composition alters magnetoelastic behaviour | 3 | Partially Supported | Major | High |
| F-02 | Sublattice compensation as a route | 2 | Unsupported | Critical | High |
| F-03 | Platform for flexible devices | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Gueye et al., Bending strain-tunable magnetic anisotropy in Co2FeAl Heusler thin film on Kapton, Applied Physics Letters 105, 062409 (2014) | full_text | confirmed |
| C-002 | F. Mahfouzi, G. P. Carman and N. Kioussis, Magnetoelastic and magnetostrictive properties of Co2XAl Heusler compounds, Physical Review B 102, 094401 (2020) | full_text | confirmed |
| C-003 | A. Ahmad, S. K. Srivastava and A. K. Das, Phase stability and the effect of lattice distortions on electronic properties and half-metallic ferromagnetism of Co2FeAl Heusler alloy: An ab initio study, Journal of Physics: Condensed Matter 32, 415606 (2020) | full_text | confirmed |
| C-004 | P. Martinez Outomuro et al., Tailoring the Anomalous Nernst Effect of Co/Pt Multilayers Grown on Strained Flexible Substrates, Advanced Electronic Materials 12, e70423 (2026) | abstract | confirmed |
| C-005 | M. Oh, Y. Kim and M. Ha, Strain-decoupled magnetism in flexible spintronic sensors, npj Spintronics 4, 3 (2026) | full_text | confirmed |
| C-006 | S. F. Peterson and Y. U. Idzerda, Structural and Magnetic Properties of Co-rich bct Co1-xMnx Films, arXiv:2412.02812 (2024) | full_text | confirmed |
| C-007 | A. Ahmad, S. K. Srivastava and A. K. Das, Effect of L21 and XA ordering on phase stability, half-metallicity and magnetism of Co2FeAl Heusler Alloy: GGA and GGA+U approach, arXiv:1906.06516 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplement was read from the arXiv source bundle, where it is marked as not part of the compiled paper. It may not be the final version. The finding on separately grown films (I-3) and those on Ku (I-5) use it.
- Values read from plots carry the reading uncertainties given in `00_extraction.md`.
- Ref. [25] was read only as an abstract. Refs. [24], [47] and [48] were read as author versions on arXiv.
- The calculations were not rerun, and no raw data were available.
- The moment per atom in I-4 uses the nominal 25 nm thickness and an atomic volume of 11.5 Å^3 taken from the paper's model.
- The identity of the 1.75 keV line in Fig. S5 was not established.
- Most background references were checked only for their records.
