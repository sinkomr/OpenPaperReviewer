# Review of "Ising superconductivity and anomalous metallic states in a bulk crystal with artificial unidirectional stacking layers"

| | |
|---|---|
| Paper | arXiv:2607.01302, v1 |
| Notices on the paper | none found (arXiv listing: one version, no withdrawal) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a bulk crystal, Sr0.75Cl-NbS2, in which NbS2 layers are said to stack in the AA sequence, and reports superconductivity with an in-plane critical field above the Pauli limit, a clean limit, an anomalous metal with vanishing Hall response and spin-split bands. The layered structure, broken inversion symmetry in a probed flake, quasi-two-dimensional bands and in-plane fields above the Pauli estimate have support. The Hall evidence for the anomalous metal does not: the trace labelled Rxy is even in magnetic field, whereas a Hall resistance is odd, and no processing that would explain this is described. The clean-limit claim conflicts with the paper's own resistivity, no spin splitting is resolved, and the two sets of critical-field data differ by a factor of about 2.7.

**In plain language.** The authors grew a new layered superconductor and describe several unusual properties. The crystal and some of its basic behaviour are reasonably shown. Several of the more striking statements are not: a key electrical measurement does not look like the quantity it is said to be, and some numbers disagree with each other or with the plots.

## 2. What the paper establishes

- Two incommensurate sublattices (A-08) and a shifted 3R-type sequence in the Ba analogue (A-04).
- Straight photon-energy contours showing weak kz dispersion of the observed bands (E-02).
- A linear out-of-plane critical field versus temperature (C-02) and a low-temperature resistance plateau in the plotted data (D-01), a candidate anomalous metal of unestablished origin (D-04).
- In narrower form: probably AA-type registry of the NbS2 layers and broken inversion symmetry in a flake (A-01, A-05, A-06); in-plane resistive critical fields above the weak-coupling Pauli estimate (C-01, C-09); a large anisotropy of order several tens (C-07); a spin splitting expected from symmetry, not observed (E-06, C-10).
- Done well: STEM along two directions, SHG with a power-law check, and raw R(T) and R(B) curves at several criteria.

## 3. Main problems

### 3.1 Critical

#### I-1: The Rxy trace is not a Hall signal as presented (D-02, D-03)

In Fig. 3a,b the trace labelled Rxy/RN equals +1 at both +0.2 T and -0.2 T and resembles Rxx, including its shoulders, though the two are not identical. A Hall resistance changes sign with field. The normalization and any antisymmetrization are not described. A field-by-field ratio of antisymmetrized Hall values would be even, but it would be 0/0 at zero field, where the trace is smooth. A longitudinal pickup in the Hall contacts would give an even trace of this kind and has not been excluded. The inference of particle-hole symmetric bosonic transport (D-03) falls with it. The criterion for that inference uses antisymmetrized Hall data with a noise limit [C-003].

![Fig. 3a,b: Rxx and Rxy against field](figures/fig3ab.png)

*What to look at: the Rxy trace has the same sign at positive and negative field. From Fig. 3 of Liu et al., arXiv:2607.01302v1; CC BY 4.0; cropped.*

#### I-2: The clean limit conflicts with the paper's own resistivity (B-05, B-04)

Fig. S8c plots magnetoresistance in percent: 0.42 % at 0.5 T gives a mobility of about 1.3e3 cm2/Vs, not 5.67e5. A Drude estimate from 0.028 mOhm cm and about 4.5e21 cm-3 (from the nominal formula) gives about 50 cm2/Vs, and a mean free path of order 10 nm, below the coherence length of 41 to 60 nm. Hall data on a Ba analogue give 23 cm2/Vs [C-002]. Needed: Hall data on the same crystal, or quantum oscillations [C-005].

### 3.2 Major

#### I-3: A quantum-fluctuation origin of the metallic state is not shown (D-04)

The plateau is visible (D-01), but no excitation current, filtering or thermometry is reported, and filtering has removed comparable metallic states in other films [C-004]. Shoulders near 0.04 RN suggest more than one transition. Saturated values in Fig. S10c differ from Fig. 3c (at 0.04 T, about 0.43 against 0.05). What stands is a field-induced resistance saturation, a candidate anomalous metal. Needed: filtered, low-current measurements on a single-transition crystal.

#### I-4: No spin splitting is shown, and the Ising strength rests on a criterion-dependent fit (E-06, C-10, C-05, C-06)

Fig. 4 and S11 show no resolved splitting at K, and valley ARPES is deferred to future work, although the abstract says spin-split bands persist. A splitting is expected from the broken inversion symmetry but is not measured. The fitted field is 35.67, 50.26 or 83.99 T for criteria of 0.25, 0.50 and 0.75 RN, that is a half-splitting of 2 to 5 meV. The same kind of analysis gave about 660 T in monolayer NbSe2 [C-001]. Ising-type protection remains plausible; "strong" is not established.

#### I-5: The transport data sets disagree (C-01, C-07, C-09; also B-01)

Zero-field R/RN at 1.4 K is about 0.8, 0.38 or 0.18 depending on the figure. The in-plane field at 0.75 RN and 0.2 K is about 10.4 T in Fig. 2c and 3.8 T in Fig. S10a. The headline 10.65 T appears only in the abstract. Pauli-limit excess survives in both, so Ising superconductivity is supported in a weaker form, without angular dependence and without excluding spin-orbit scattering. The anisotropy of 77 is a ratio of extrapolations and changes with temperature, criterion and data set.

#### I-6: Stacking and point group are not fixed by the structural data (A-01, A-05)

HAADF shows Nb registry; S positions, a refinement and a space group are not given. The Sr-Cl sublattice is monoclinic and incommensurate, so D3h can describe only the NbS2 sublattice.

#### I-7: Bulk superconductivity is not demonstrated (B-06)

Only resistance is measured. Susceptibility or specific heat is needed.

#### I-8: The FFLO interpretation lacks its signatures (C-11)

One data set rises above a single fit; the higher-field set does not. No angular or vortex-dynamics signature is shown. The orbital FFLO mechanism cited rests on interlayer Josephson coupling [C-006]; the paper reports weak residual coupling (p.9) but describes pairs surviving independently in the layers.

## 4. Minor and cosmetic points

- Tc values differ between figures and no crystal is identified (B-01).
- The Ba comparison does not isolate stacking (B-02): the Ba sample is sulfur deficient, which the supplement names as the likely cause of its low Tc, and stoichiometric Ba0.75ClNbS2 is reported superconducting near 1 K, stacking sequence not stated [C-002].
- In Fig. 3e the BAM boundary sits at about twice B2 (0.080 against 0.041 T at 0.4 K), not "close to" it (D-06).
- The in-plane coherence length recomputes to about 60 nm (C-03); the out-of-plane value does not follow from a stated formula (C-04).
- Fig. 2f temperature spacing is inconsistent with the Tc of panel g; its coherence length is labelled perpendicular.
- The anisotropy of 77 is said to surpass bulk superconductors with an example of 220 (C-08) [C-008].
- Linear resistivity at high temperature is not a non-Fermi-liquid signature (B-03) [C-011].
- Unsupported or partly supported side statements: A-03, A-06, A-07, A-09, D-05, D-07, E-01, E-03, E-04, E-05, F-01, F-02. Priority (A-02) could not be evaluated.
- Cross-references: "Fig. S7" for Ba transport is S8; "Fig. S1" for SXRD is S2; "Fig. 3h" is 2h; Fig. 3a is 0.2 K in the panel and 0.1 K in the text; reference 9 year should be 2012.

## 6. References

Refs. 5 and 16 support their background use. Ref. 38 supports an orbital FFLO state in Ising superconductors with interlayer coupling; the paper's picture of independent layers does not match it. Ref. 7 gives a lower bound where the paper quotes a value; ref. 27 (abstract only) gives a number compatible in size but offered the wrong way round; the MoS2 value of ref. 28 was not found in the preprint. Work not cited that bears on the claims: the Ba superlattice study [C-002], the Hall criterion [C-003] and the filtering study [C-004].

## 7. Methods

Structure: good imaging and SHG, no refinement. Transport: rich raw curves, but data sets are not tied to crystals or conditions and disagree. Derived quantities: no equations or uncertainties. Hall: normalization and antisymmetrization absent. ARPES: sound for kz, not informative on spin splitting.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 and 2.

1. Antisymmetrized Hall resistance in ohms with noise floor (I-1).
2. Hall density and mobility on the measured crystal, or quantum oscillations (I-2).
3. Filtered and unfiltered R(T) and V(I) at several currents (I-3).
4. Spin-resolved or high-resolution ARPES at K (I-4).
5. A per-panel list of crystals and conditions; angle-dependent Bc2 on one crystal.
6. Structural refinement and thickness-dependent SHG.
7. Susceptibility or specific heat; matched-stoichiometry Ba crystals.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: AA stacking achieved | established in part |
| A-05: non-centrosymmetric D3h bulk | established in part |
| B-05: clean limit | contradicted |
| C-01: in-plane Bc2 far above Pauli limit | established in part |
| C-07: anisotropy about 77 | established in part |
| C-09: Ising superconductivity | established in part |
| C-10: strong Ising spin-orbit coupling | established in part |
| D-02: anomalous metal with vanishing Hall response | not established |
| D-04: quantum-fluctuation-driven metal | established in part (saturation only) |
| E-02: layer-decoupled quasi-2D bands | established |
| E-06: spin-split bands in the bulk | established in part (expected, not observed) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | AA stacking realized | 2 | Partially Supported | Major | Medium |
| A-02 | Never before realized | 2 | Cannot Evaluate | Minor | Low |
| A-03 | Sr-Cl network enforces reorganization | 2 | Partially Supported | Minor | Medium |
| A-04 | Ba analogue is 3R | 2 | Supported | none | Medium |
| A-05 | Non-centrosymmetric D3h bulk | 2 | Partially Supported | Major | Medium |
| A-06 | SHG unambiguous evidence | 2 | Partially Supported | Minor | Medium |
| A-07 | Uniform SHG means unidirectional bulk | 2 | Unsupported | Minor | Medium |
| A-08 | Incommensurate sublattices | 1 | Supported | none | High |
| A-09 | Air stability | 1 | Unsupported | Minor | High |
| B-01 | Tc onset and zero | 1 | Partially Supported | Minor | High |
| B-02 | AA stacking rather than spacing drives superconductivity | 2 | Unsupported | Minor | High |
| B-03 | Linear resistivity as non-Fermi-liquid signature | 2 | Unsupported | Minor | High |
| B-04 | Mobility 5.67e5 cm2/Vs | 3 | Contradicted | Major | High |
| B-05 | Clean-limit superconductivity | 2 | Contradicted | Critical | High |
| B-06 | Bulk Ising superconductivity (caption) | 2 | Unsupported | Major | High |
| C-01 | In-plane Bc2 10.65 T far above Pauli | 2 | Partially Supported | Major | Medium |
| C-02 | Linear out-of-plane Bc2 | 1 | Supported | none | Medium |
| C-03 | Coherence length 41.35 nm | 2 | Contradicted | Minor | High |
| C-04 | Out-of-plane coherence length 2.05 nm | 2 | Unsupported | Minor | Medium |
| C-05 | Ising field 35.67 T | 2 | Partially Supported | Major | Medium |
| C-06 | Consistent high Ising field across criteria | 2 | Partially Supported | Major | High |
| C-07 | Anisotropy 77 | 2 | Partially Supported | Major | Medium |
| C-08 | Anisotropy surpasses most bulk superconductors | 2 | Partially Supported | Minor | Medium |
| C-09 | Ising superconductivity | 2 | Partially Supported | Major | Medium |
| C-10 | Strong Ising SOC through the bulk | 3 | Partially Supported | Major | Medium |
| C-11 | Orbital FFLO state | 3 | Unsupported | Major | Medium |
| D-01 | Finite resistance plateau | 2 | Supported | none | Medium |
| D-02 | Vanishing Hall response | 3 | Unsupported | Critical | High |
| D-03 | Particle-hole symmetric bosonic transport | 3 | Unsupported | Major | High |
| D-04 | Quantum-fluctuation-driven anomalous metal | 3 | Partially Supported | Major | Medium |
| D-05 | Thermal fluctuations suppress the metal | 2 | Unsupported | Minor | Medium |
| D-06 | BAM close to B2 | 2 | Contradicted | Minor | High |
| D-07 | Emulates monolayer quantum criticality | 3 | Unsupported | Minor | Medium |
| E-01 | Bands resemble monolayer | 2 | Partially Supported | Minor | Medium |
| E-02 | Layer-decoupled quasi-2D bands | 2 | Supported | none | Medium |
| E-03 | Smaller pockets than 2H imply electron doping | 2 | Unsupported | Minor | Medium |
| E-04 | Tc suppression from density of states | 2 | Unsupported | Minor | Medium |
| E-05 | SHG and ARPES confirm inversion breaking | 2 | Partially Supported | Minor | High |
| E-06 | Spin-split bands persist in the bulk | 3 | Partially Supported | Major | Medium |
| F-01 | Stacking engineering as strategy | 2 | Partially Supported | Minor | Medium |
| F-02 | Scalable platform for thermodynamic studies | 2 | Unsupported | Minor | High |

## Appendix B: Sources

Citation verification: partial. C-001 to C-011 were opened and checked in Phase 7. The others are references of the paper that the review mentions; only their records were looked up.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xi et al., arXiv:1507.08731 | full text | confirmed |
| C-002 | Fan et al., arXiv:2411.12231 | full text | confirmed |
| C-003 | Breznay and Kapitulnik, arXiv:1712.00947 | full text | confirmed |
| C-004 | Tamir et al., arXiv:1804.04648 | full text | confirmed |
| C-005 | Devarakonda et al., arXiv:1906.02065 | full text | confirmed |
| C-006 | Wan et al., arXiv:2211.07745 | full text | confirmed |
| C-007 | Shi et al., arXiv:2411.12219 | full text | confirmed |
| C-008 | Farrell et al., ref. 27 | abstract | confirmed |
| C-009 | de la Barrera et al., arXiv:1711.00468 | full text | confirmed |
| C-010 | Lu et al., arXiv:1506.07620 | full text | confirmed |
| C-011 | Varma et al., ref. 39 | abstract | confirmed |
| C-012 to C-027 | The paper's refs. 2, 3, 23, 24, 32 to 36, 26, 17, 37, 42, 43, 9, 22 (see citations.json) | metadata | unverified |

## Appendix C: Limits of this review

- Values read from figures carry reading uncertainties of roughly 0.03 in R/RN and a few percent in field; raw data were not available.
- References 5, 7, 16, 28, 38 and the uncited sources were read as arXiv preprints; published versions were not opened. Ref. 27 was read as an abstract only.
- Background references were checked for their records only, not for what they support. Ref. 1 (book) was not checked. Refs. 2, 3, 23, 24 and 32 to 36 are mentioned in claim entries but were not opened.
- The preprint of the Ba comparison study [C-002] does not state its stacking sequence in the text read, and its supplement was not read.
- The crystallographic deposition of the comparison study was not opened.
- The novelty search for A-02 was short and cannot establish absence.
