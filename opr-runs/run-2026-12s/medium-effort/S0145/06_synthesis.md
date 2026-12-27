# Review of "Unconventional magnetoelastic behavior in Al-rich Co–Fe–Al Films with inverse-Heusler-like local order for flexible spintronics"

| | |
|---|---|
| Paper | arXiv:2609.31545v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supplemental Material the paper relies on was not supplied; claims resting on it are Cannot Evaluate. Outside sources were read at abstract level only (two textbook or benchmark references by record only); no verdict is Contradicted or Critical, and every Major finding rests on locations in the paper.

## 1. Summary

The paper reports that a 25 nm Al ≈ 52 at.% Co–Fe–Al film on polyimide, bent to 0.03–0.25% strain, switches its in-plane easy axis by about 90° between tension and compression, and that its saturation magnetization Ms rises under compression and falls under tension (+14% and −22% at 0.25%); DFT on an ordered Al2CoFe cell is said to explain this by a strain-driven reorientation of the Co moment. The easy-axis switching and a positive magnetostriction are ordinary results that the data support. The Ms inversion, which is the headline, rests on one unreplicated series without error bars whose absolute value (1.0×10^6 A/m) is too large for 48 at.% Co + Fe, and the DFT model differs from the film in structure, composition, strain scale and Ms (a factor 2.5); it gives a sign-consistent result, not an explanation. The plotted Ku is not shown to be the in-plane anisotropy, and λ is not reproduced from the paper's fit. The most important reason is that no experiment in the paper tests the proposed sublattice mechanism or a compositional effect.

**In plain language.** Bending a thin magnetic film on plastic turns its preferred magnetic direction; that part is shown. The paper also says the film's total magnetization goes up when squeezed and down when stretched, and explains this with a computer model of a different, perfectly ordered crystal. The measured magnetization looks too large for the stated composition, no repeats are shown, and the computer model does not match the film in several ways, so the explanation is not established.

## 2. What the paper establishes

- B-01 and C-03: the film's easy axis follows the bending axis in tension and turns perpendicular to it in compression, switching by roughly 90° near 0.03% compressive strain, with the sign pattern of a positive λ. The film is already uniaxial before strain (Mr/Ms ≈ 0.97 parallel, Fig. 3a).
- B-03 (in part): Mr/Ms end-point values match Fig. 3a.
- D-01 and D-03 (in part): the DFT gives a ferrimagnetic Al2CoFe cell at 0% and larger moments at −1% to −5% and smaller at +1% to +5%; the stoichiometric Co2FeAl cell gives a conventional integer moment and weak response (Table I, Fig. 5a). The calculation setup itself uses a standard code and functional.
- Group B methods: loops in Figs. 2–3 show symmetric reversal on changing the strain sign, which serves as an internal control for the anisotropy result.

## 3. Main problems

### 3.1 Critical

None. In the Phase 7 defence pass D-06 was lowered from Critical to Major (see 07_verification.md): a narrower form of it, a sign-consistent model result, is shown.

### 3.2 Major

#### I-1: The DFT model is offered as the explanation for the measured Ms, but does not match the film (D-06, A-04)

No local-structure measurement in the main text supports "inverse-Heusler-like local order" in a film the paper calls amorphous (A-04). The explanation links a hand-built ordered Al2CoFe cell (50 at.% Al, a = 5.69 Å, strains of 1–5%) to an amorphous film (Al ≈ 52 at.%, Co:Fe unreported, strain ≤ 0.25%). Model Ms is 1.99 µB/f.u. = 0.40×10^6 A/m against 1.02×10^6 A/m measured (a factor 2.5). The DFT change is a step between 0% and ±1% (Table I, Fig. 5b), while experiment is a smooth curve; what does match is the sign of the compressive-minus-tensile difference (3.15 against 1.48 µB/f.u. at ±1%; 11.65 against 7.95×10^5 A/m at ±0.25%), which is the narrower statement the evidence supports. The paper itself says only "consistent with" in the abstract. The structural data (SM S4–S5) were not supplied. No measurement of the Co or Fe moments is made. What would resolve it: sublattice-resolved moments (XMCD, polarised neutrons) versus strain on the film, and a model matched in composition and strain.

#### I-2: The Ms inversion is not established (C-01, E-02, E-03)

Fig. 4a is one series with no error bars and no stated replication, and it is not stated whether each strain was a separate film. The Ms values imply 2.6 µB per Co/Fe atom at 48 at.% Co + Fe (C-01), above Fe–Co alloys (about 2.2–2.45 µB, recalled). A 0.25% strain changes volume by about 0.1%, so changes of 14–22% are roughly 35–300 times a magnetovolume estimate (an assumption-dependent estimate, with dlnM/dlnV taken as 1–3, not a bound: it is much larger near a magnetic instability, as the paper's own DFT implies). No reversibility data exist (B-02, Minor: the paper states the response is within the elastic limit), and only one composition is measured, so a compositional effect (E-02) and programmability (E-03) are not tested. Resolving: repeat films with error bars, bend-and-return cycling, independent moment and thickness calibration, and a composition series including stoichiometric Co2FeAl.

#### I-3: The plotted Ku is not shown to be the in-plane anisotropy, and λ is not reproduced (C-02, C-04)

Fig. 4b shows the stated trends, but its Ku = 0.5–0.96×10^6 J/m³ would imply in-plane hard-axis saturation fields of 1.3–1.7 T, whereas the hard-axis loops of Fig. 2 are at about half of saturation at 30 mT (extrapolated saturation near 0.06 T; Ku ≈ 2–4×10^4 J/m³; at 0%, about 10^4 J/m³). The paper does not say which loops give Ku. The values are 1.1–1.35 times μ0Ms²/2 at every point of Fig. 4a,b, so Ku may be an out-of-plane, shape-dominated quantity that follows Ms (the reviewer's inference; Fig. S8 was not supplied). In Fig. 4c the stress has no unit; taken as MPa, the negative-slope fit gives |λ| ≈ 3×10^-3, and taken as GPa it needs a modulus of 21 TPa; the stated 4.8×10^-6 is not reproduced under either reading (the derivation is said to be in SM S8, not supplied), and the cited Co2FeAl-on-Kapton value is about 14×10^-6 [C-003]. Resolving: the loops behind each Ku, stress units and modulus, and the fit with uncertainty.

#### I-4: The mechanism is not computed (D-03, D-05)

No exchange or crystal-field splitting is calculated in the main text (the PDOS of Fig. S9 was not supplied). The Landau model's coefficients are "not fitted to the DFT data". The inverted trend in DFT arises at the 0% reference, which looks like a different self-consistent solution (Fe 1.887 against 2.49–2.73 µB at ±1%), without total energies of competing solutions; within the compressive branch the moments fall with compression. Resolving: energies of both solutions versus strain, fixed-spin-moment curves, splittings versus strain, and U scans.

## 4. Minor and cosmetic points

- A-01, A-02, A-03, D-02: evidence in the unavailable SM (Cannot Evaluate).
- B-02: "reversible tuning" has no return or cycling data in the main text; the paper states the response is within the elastic limit (p. 1) and that pre-bent deposition gives reproducible strain states (p. 2). Unsupported, Minor.
- A-04: inverse-Heusler-like local order is assumed through the DFT cell; the paper calls the film amorphous. Not treated as a headline claim; its consequence is in I-1.
- B-03: "from 0.22 to 0.89" compares compression with tension, not with the unstrained film (0.97).
- D-01: Table I and Fig. 5b totals disagree at 0% by about 0.8 µB.
- D-04: U-independence asserted without data. D-07: Landau parameters not fitted (stated by the paper).
- E-01: refs [24]–[26] are a half-metallicity DFT study, a Co/Pt anomalous Nernst study and a review; none reports Ms against strain in Heusler films.
- Text refers to Fig. 2 (b) and (c) for compressive loops, where it means (b) and (d); "Fe–Co–Al" and "Co–Fe–Al" are used interchangeably; the Table I caption says "epitaxial strain" for uniaxial strain; "inverse-Huesler" typo; ref [41] has no title and a different year.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

[24]: supports in part (a DFT study of Co2FeAl under strain, not Ms measurements) [C-004]. [25]: does not support (Co/Pt, anomalous Nernst effect) [C-005]. [26]: does not support (a review of flexible sensors) [C-006]. [47]: supports in part (Co2FeAl on Kapton by bending; λ ≈ 14×10^-6) [C-003]. [48]: could not access beyond the abstract (a DFT study of Co2XAl magnetostriction) [C-007]. All were read at abstract level only. The benchmark sources C-001 (Cullity and Graham) and C-002 (Galanakis et al.) were confirmed by record only and remain unverified; the statements that rest on them (the form of the magnetoelastic energy and Ku = Ms·Bk/2, and the integer Slater–Pauling moment of Co2FeAl) are textbook-level and no finding depends on them.

## 7. Methods

Sound: the bending geometry and the symmetric reversal of the loops (Topic 7); a standard DFT setup with a conventional stoichiometric reference. Gaps: strain and stress calibration; magnetometry on bent films and Ms normalisation; Ku and λ extraction; composition and structure evidence; DFT solution selection and U robustness; no replication or error bars; no data availability statement (Topics 1–8).

## 8. What would settle the open questions

1. (Smallest set for I-1 and I-2.) Repeat films with error bars, with independently calibrated moment, area and thickness; bend-and-return cycling; a flat control film.
2. (I-1.) XMCD or polarised-neutron sublattice moments versus strain on the film; Co:Fe ratio and composition with uncertainty.
3. (I-2.) A composition series including stoichiometric Co2FeAl on PI with the same protocol.
4. (I-3.) The loops used for each Ku, stress with units and the modulus, and the fit with uncertainty.
5. (I-4.) Total energies of both magnetic solutions versus strain, splittings versus strain, U scan.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: about 90° switching of the in-plane uniaxial anisotropy | established |
| C-01: Ms increases under compression, decreases under tension | established in part |
| C-03: conventional positive magnetostriction coefficient | established |
| D-05: exchange splitting versus crystal-field competition | established in part |
| D-06: DFT explains the experimental Ms trend | established in part (sign-consistent model result; no explanation shown) |
| E-02: compositional tuning fundamentally alters magnetoelastic behaviour | established in part |
| E-03: route toward programmable flexible spintronics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Al ≈ 52 at.% | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Films amorphous | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | No cracks to 0.25% | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Inverse-Heusler-like local order | 2 | Unsupported | Major | Medium |
| B-01 | About 90° anisotropy switching | 1 | Supported | none | Medium |
| B-02 | Reversible tuning | 2 | Unsupported | Minor | Medium |
| B-03 | Mr/Ms values | 1 | Partially Supported | Minor | Medium |
| C-01 | Ms inverted strain dependence | 3 | Partially Supported | Major | Medium |
| C-02 | Ku strain dependence | 2 | Partially Supported | Major | Medium |
| C-03 | Positive magnetostriction | 1 | Supported | none | Medium |
| C-04 | λ = 4.8×10^-6 | 2 | Unsupported | Major | Medium |
| D-01 | Antiparallel Co–Fe at 0% | 1 | Partially Supported | Minor | Medium |
| D-02 | Stability of Al2CoFe | 1 | Cannot Evaluate | Minor | Medium |
| D-03 | Inverted DFT response | 2 | Partially Supported | Major | Medium |
| D-04 | U robustness | 1 | Unsupported | Minor | Medium |
| D-05 | Exchange vs crystal field | 2 | Partially Supported | Major | Medium |
| D-06 | DFT explains experiment | 3 | Partially Supported | Major | Medium |
| D-07 | Landau basin picture | 2 | Unsupported | Minor | High |
| E-01 | Opposite to reported Heusler behaviour | 2 | Partially Supported | Minor | Medium |
| E-02 | Compositional tuning alters response | 3 | Partially Supported | Major | High |
| E-03 | Route to programmable spintronics | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cullity and Graham, Introduction to Magnetic Materials | metadata | unverified |
| C-002 | Galanakis et al., PRB 66, 174429 (2002) | metadata | unverified |
| C-003 | Gueye et al., APL 105, 062409 (2014) | abstract | confirmed |
| C-004 | Ahmad et al., JPCM 32, 415606 (2020) | abstract | confirmed |
| C-005 | Martinez Outomuro et al., Adv. Electron. Mater. 12, e70423 (2026) | abstract | confirmed |
| C-006 | Oh et al., npj Spintronics 4, 3 (2026) | abstract | confirmed |
| C-007 | Mahfouzi et al., PRB 102, 094401 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material (Figs. S1–S9, Tables, sections S1–S8, SI9) was not available; A-01, A-02, A-03, D-02 are Cannot Evaluate for that reason, and some other claims may be affected.
- All outside sources were read at abstract level or by record only; none was read in full. The estimates for Fe–Co Slater–Pauling moments, magnetovolume derivatives and typical Ku values are recalled and unopened, and the review's findings do not rest on them.
- Values read off figures carry reading uncertainties of about ±0.1×10^5 A/m (Ms), ±0.01×10^6 J/m³ (Ku), ±0.03–0.05 (Mr/Ms).
- Ku values in Fig. 4b may have been obtained from loops not shown in the main text (for example the out-of-plane loops of Fig. S8); the finding in C-02 is conditional on the Fig. 2 loops being representative, and the λ derivation in SM S8 was not seen.
- Phase 7 was done by a separate agent; the verdict changes it made are listed in 07_verification.md.
