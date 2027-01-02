# Review of "Electronic correlations and topology in Kondo insulator PuB6"

| | |
|---|---|
| Paper | arXiv:2601.02312v1 |
| Notices on the paper | none found (arXiv page and Crossref record); a journal version exists, Phys. Rev. Research 8, L012002 (2026), not opened |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary
The paper reports transport on two focused-ion-beam lamellae of PuB6 and DFT+U calculations, and concludes that PuB6 behaves as a topological Kondo insulator. The transport data hold up in their plain content: resistivity crosses from steep temperature dependence to near saturation, and the low-temperature conductance scales roughly with surface area (7.0 and 5.8 mS per square from the 2 K data). That points to a conducting channel on the faces of these lamellae, not that it is an intrinsic or topological surface state; damage from ion milling is not excluded. The quoted 20 meV gap comes from a fit that misses the data by up to 19 %, the magnetoresistance explanation conflicts with that same fit, and the DFT+U spectrum differs several-fold in energy from the DMFT work it is said to agree with.

**In plain language.** The authors cut tiny bars of a plutonium compound and measured how they conduct electricity when cold. The thinner bar conducts relatively better, which means electricity travels along its surfaces. The data do not say whether that surface conduction is the special "topological" kind or something caused by how the bars were cut.

## 2. What the paper establishes
- Transport on two PuB6 lamellae cut from a two-phase button, a practical route for a transuranic compound (A-01, A-04, A-05).
- A crossover from activated-like behaviour to saturation or near-saturation (B-01), lower resistivity for the higher surface-to-volume lamella (B-09), similar fit energies and bulk prefactors in both (B-06, B-07), and a surface term that grows roughly in proportion to S/V (B-08).
- MR curves following about H^1.3 and H^1.4 at 2 K (C-01).
- DFT: metallic without SOC, a 61 meV gap with SOC at U = 0, narrower 5f weight with U, agreement with the prior LDA bands, and no imaginary phonons (D-01 to D-04, D-07, D-15).
- Literature statements that check out (B-13, C-06, E-04, E-05), and the modest statement that PuB6 remains a candidate (E-02, E-03, D-13).

## 3. Main problems

### 3.1 Critical
None.

### 3.2 Major

#### I-1: Transport does not identify the surface channel as topological, and the material as a topological Kondo insulator (B-11, E-01)
The plateau and area scaling (B-08) are what a topological surface would give, and a conducting skin left by plasma FIB milling could give them too. In SmB6, FIB-cut trenches raise the plateau resistance [C-010], and ion damage leaves a poorly conducting layer under which, its authors conclude, the surface state survives [C-011]. These show that surface preparation matters; they do not show that milling creates such a plateau, and for PuB6 the skin is a hypothesis not yet excluded. The paper gives no damage characterisation, no variation of preparation and no probe of spin or dispersion; no hybridization gap or moment screening is measured. The supported statement is "transport in FIB-prepared PuB6 is consistent with a topological Kondo insulator". Resolution: vary the final milling energy, add thicknesses, and probe the surface state directly.

#### I-2: The 20 meV gap rests on a two-channel form that does not follow the data (B-03, B-04)
Using the paper's parameters (with sigma_b read as of order 1e4 per ohm cm), the model against values read from Fig. 2a is 10-12 % high at 25-30 K and 15-19 % low at 50-60 K for S1, and 15 % low at 2 K for S2. Activation energies over different windows range from about 4-8 meV at low temperature to 12-20 meV near 50-60 K. In the form exp(-Delta/kBT), an intrinsic gap would be 2 Delta, about 40 meV; the paper does not say which convention applies. Resolution: windowed Arrhenius analysis with residuals and uncertainties, and an independent gap measurement.

![Fit and data](figures/fit_residuals.png)

*What to look at. Upper panel: points read from Fig. 2a of Gofryk et al., arXiv:2601.02312v1, against the paper's two-channel equation with its parameters (sigma_b taken as 13.9e3 and 11.9e3 per ohm cm). Lower panel: model minus data, per cent. Redrawn by the reviewer; reading uncertainty about 0.0002 ohm cm.*

#### I-3: The magnetoresistance interpretation conflicts with the paper's own fit (C-02, C-03, C-05)
The power law is attributed to quadratic bulk plus linear surface MR. At 2 K, where the MR is measured, the fitted bulk channel is about 1e-48 (S1) and 1e-44 (S2) of the surface channel, so there is no bulk term to add. The exponent alone cannot identify Dirac and conventional carriers. C-04 (minor) has the same difficulty. The conflict would go away if a bulk impurity band conducted at 2 K, but that is outside the model used. Resolution: MR against temperature and field angle, plus Hall data.

#### I-4: DFT+U does not reproduce the DMFT low-energy structure, and the calculations add limited support for topology (D-08, D-11, D-12)
Fig. 3c has a gap of about 97 meV with occupied 5f states mostly 0.3-0.7 eV below E_F. The LDA+DMFT calculation it is compared with has 5f quasiparticle bands within about 0.2 eV of E_F and a gap of order 15 meV [C-001]; the same source finds plain LDA close to DMFT near the gap, and a second DMFT study also has flat 5f bands at the Fermi level [C-006]. The non-magnetic solution used is stated to lie above metallic magnetic ones, the invariant and surface bands are in an unavailable supplement, and the phonons are compared with nothing (the effect of U on the lattice is said to be in that supplement). The supported statement is that a constrained non-magnetic GGA+U calculation gives an insulator with the same topological index as reported by DMFT. Resolution: overlay the two spectra, show the parity table, benchmark lattice constant and phonons.

## 4. Minor and cosmetic points
- A-03: the PuB4 lattice parameters (7.313, 4.098 A) are 2.9 % and 2.2 % above published single-crystal values (7.109, 4.009 A [C-002]), although called very close. A-02: the method behind a 0.001 A-level precision is not stated.
- B-05: sigma_s is in (ohm cm)^-1, not ohm m^-1; sigma_b needs exponent +3, not -3. As printed the model has no temperature dependence.
- B-02: the plateau sets in near 10 K, not 30 K.
- B-12: 100-120 meV is stated only here; the ratio to Delta_rho halves if the intrinsic gap is 2 Delta_rho.
- C-04: S1 having "more bulk weight" cannot explain MR at 2 K.
- D-05, D-06, D-09, D-10: cannot be evaluated without the supplement; figures use U = 4.5 eV while the computed U is 3.74 eV.
- D-14: the stated limitation of DFT+U is described the wrong way round.
- D-16: phonon softening is not shown to indicate d-f hybridization; flat rare-earth branches also occur in LaB6 [C-012].
- B-10 (cosmetic): resistivity falls because the surface share rises, not because bulk conductance falls.

## 5. Concerns raised at intake
None (standard review; the intake question was not asked because the run is automated).

## 6. References
Ref. 54 and Ref. 9 support their uses; Ref. 60 supports its statement (preprint). Ref. 31 supports the prediction and the LDA comparison but not close DFT+U agreement; Ref. 62 likewise; Ref. 61 supports parallel-channel MR but not the intermediate-exponent argument in this regime. Refs 32 and 69 could not be read.

## 7. Methods
Sound: single-phase grains isolated from a multiphase button; four-probe measurement with a large S/V contrast; disclosed DFT settings and ground-state caveat; dynamically stable phonons. Gaps: no surface-damage control, two samples, no uncertainties, a fit without residuals, one MR temperature, no Hall data, supplement not available, data on request only.

## 8. What would settle the open questions
No Critical finding. Most decisive first:
1. Same grain, several thicknesses and final FIB energies, with cross-sectional characterisation.
2. A surface-state probe (tunnelling, ARPES on a larger grain, or spin-sensitive transport).
3. Residuals and windowed activation analysis; independent gap measurement.
4. MR against temperature and angle, and Hall resistance.
5. Supplement with parity table and slab bands; overlay with DMFT.

## 9. Assessment of the headline claims
| Headline claim | Assessment |
|---|---|
| B-01: activated behaviour to low-temperature plateau | established |
| B-09: resistivity depends on S/V | established |
| B-03: gap about 20 meV | established in part |
| B-11: surface states supported | established in part |
| D-11: calculations support topology | established in part |
| D-12: GGA+U captures properties accurately | established in part |
| E-01: characteristics of a topological Kondo insulator | established in part |
| E-02: compelling candidate | established |

## Appendix A: Verdict for every claim
| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two-phase button | 1 | Supported | — | Medium |
| A-02 | PuB6 lattice parameter | 1 | Partially Supported | Minor | Medium |
| A-03 | PuB4 lattice parameters and agreement with literature | 1 | Contradicted | Minor | High |
| A-04 | No bulk measurements possible | 1 | Supported | — | High |
| A-05 | PFIB as a tool | 2 | Supported | — | Medium |
| B-01 | Activated to plateau | 2 | Supported | — | High |
| B-02 | Plateau below about 30 K | 1 | Partially Supported | Minor | High |
| B-03 | Gap of about 20 meV | 2 | Partially Supported | Major | Medium |
| B-04 | Two-channel description | 2 | Partially Supported | Major | High |
| B-05 | Fit parameters and units | 1 | Contradicted | Minor | High |
| B-06 | Similar gap in both samples | 1 | Supported | — | Medium |
| B-07 | Bulk term independent of geometry | 1 | Supported | — | Medium |
| B-08 | Surface term follows geometry | 2 | Supported | — | Medium |
| B-09 | Resistivity falls with S/V | 2 | Supported | — | Medium |
| B-10 | Why resistivity falls | 1 | Partially Supported | Cosmetic | High |
| B-11 | Surface states supported | 3 | Partially Supported | Major | Medium |
| B-12 | Comparison with the DFT gap | 1 | Partially Supported | Minor | Medium |
| B-13 | PuB4 literature values | 1 | Supported | — | High |
| C-01 | Power laws | 1 | Supported | — | Medium |
| C-02 | Bulk plus surface MR mechanism | 2 | Contradicted | Major | Medium |
| C-03 | MR characteristic of a TI | 2 | Unsupported | Major | High |
| C-04 | MR ranking by bulk weight | 1 | Partially Supported | Minor | Medium |
| C-05 | Mixed Dirac and conventional carriers | 2 | Unsupported | Major | Medium |
| C-06 | SmB6 linear MR | 1 | Supported | — | Medium |
| D-01 | GGA metallic | 1 | Supported | — | High |
| D-02 | SOC gap 60.7 meV | 1 | Supported | — | High |
| D-03 | Band inversion at X | 2 | Supported | — | Medium |
| D-04 | U localizes 5f | 1 | Supported | — | Medium |
| D-05 | Linear-response U | 1 | Cannot Evaluate | Minor | High |
| D-06 | Gap for U below 6.5 eV | 2 | Cannot Evaluate | Minor | High |
| D-07 | GGA agrees with LDA of Ref. 31 | 1 | Supported | — | Medium |
| D-08 | GGA+U agrees with LDA+DMFT | 2 | Contradicted | Major | Medium |
| D-09 | Z2 = (1,111) | 2 | Cannot Evaluate | Minor | High |
| D-10 | Surface band at X-bar | 2 | Cannot Evaluate | Minor | High |
| D-11 | Calculations support topology | 2 | Partially Supported | Major | Medium |
| D-12 | GGA+U captures properties accurately | 2 | Partially Supported | Major | High |
| D-13 | Cheaper than DMFT | 1 | Supported | — | Medium |
| D-14 | Why magnetic solutions win | 2 | Partially Supported | Minor | Medium |
| D-15 | Dynamical stability | 1 | Supported | — | Medium |
| D-16 | Phonons indicate d-f hybridization | 2 | Unsupported | Minor | Medium |
| E-01 | Characteristics of a topological Kondo insulator | 3 | Partially Supported | Major | Medium |
| E-02 | Compelling candidate | 2 | Supported | — | Medium |
| E-03 | Validation lacking | 1 | Supported | — | Low |
| E-04 | Predicted surface states | 1 | Supported | — | High |
| E-05 | CeB6 and YbB6 | 1 | Supported | — | Medium |

## Appendix B: Sources
| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Deng, K. Haule, G. Kotliar, Plutonium hexaboride is a correlated topological insulator, Phys. Rev. Lett. 111, 176404 (2013) | full_text | confirmed |
| C-002 | H. Choi et al., Experimental and theoretical study of topology and electronic correlations in PuB4, Phys. Rev. B 97, 201114 (2018) | full_text | confirmed |
| C-003 | P. Syers, D. Kim, M. S. Fuhrer, J. Paglione, Tuning bulk and surface conduction in the proposed topological Kondo insulator SmB6, Phys. Rev. Lett. 114, 096601 (2015) | abstract | confirmed |
| C-004 | S. Thomas et al., Weak antilocalization and linear magnetoresistance in the surface state of SmB6, Phys. Rev. B 94, 205114 (2016) | abstract | confirmed |
| C-005 | S. Singh et al., Linear magnetoresistance and surface to bulk coupling in topological insulator thin films, J. Phys.: Condens. Matter 29, 505601 (2017) | abstract | confirmed |
| C-006 | H. Lu, L. Huang, Quasiparticle multiplets and 5f electronic correlation in prototypical plutonium borides, J. Phys.: Condens. Matter 34, 215601 (2022) | abstract | confirmed |
| C-007 | V. Alexandrov, M. Dzero, P. Coleman, Cubic topological Kondo insulators, Phys. Rev. Lett. 111, 226403 (2013) | abstract | confirmed |
| C-008 | C.-J. Kang et al., Electronic structure of YbB6: Is it a topological insulator or not?, Phys. Rev. Lett. 116, 116401 (2016) | abstract | confirmed |
| C-009 | M. Neupane et al., Fermi surface topology and hot spot distribution in the Kondo lattice system CeB6, Phys. Rev. B 92, 104420 (2015) | abstract | confirmed |
| C-010 | M. V. Ale Crivillero et al., Systematic manipulation of the surface conductivity of SmB6, arXiv:2105.13057 (2021) | abstract | confirmed |
| C-011 | N. Wakeham, Y. Q. Wang, Z. Fisk, F. Ronning, J. D. Thompson, Surface state reconstruction in ion-damaged SmB6, arXiv:1502.04103 (2015) | abstract | corrected |
| C-012 | M. Amara, Dynamical splitting of cubic crystal field levels in rare-earth cage compounds, arXiv:1812.08722 (2018) | abstract | corrected |
| C-013 | P. A. Alekseev et al., Lattice dynamics of intermediate valence semiconductor SmB6, Europhys. Lett. 10, 457 (1989) | metadata | unverified |
| C-014 | H. A. Eick, Plutonium borides, Inorg. Chem. 4, 1237 (1965) | metadata | unverified |

## Appendix C: Limits of this review
- The Supplemental Material was not available (arXiv has no ancillary files; the publisher page returned HTTP 403). The published journal version was not opened.
- Refs 69 and 32 were not read. Cited sources were read as preprints or accepted manuscripts; publisher versions were not opened. Only C-001 and C-002 were read in full; for the others, "abstract" in Appendix B means the abstract and at most the relevant passages.
- Resistivity values were digitised from the figure; no numerical data are available. Band gaps were read from the vector figure file in the arXiv source.
- The judgements on diffraction precision (A-02) and on DFT+U (D-14) are the reviewer's, without a checked source.
- No exhaustive search for earlier experiments on PuB6 was made (E-03).
- Not every reference was record-checked; those without identifiers in the list were left unchecked.
