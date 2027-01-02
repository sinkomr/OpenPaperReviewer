# Review of "Orbital Character Encoded in the Complementary Photoemission Intensities from Silicon Conduction and Valence Bands"

| | |
|---|---|
| Paper | arXiv:2612.02772v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses soft-X-ray ARPES on silicon with a buried arsenic δ-layer to show that the two-dimensional conduction-band states and the valence bands light up in different Brillouin zones, and explains this with a tight-binding photoemission model. The central observation holds: the conduction-band pockets appear and vanish in alternate zones along k⊥, the valence bands near their top do the opposite, and a reimplementation of the stated model reproduces this. Four points need narrowing or more evidence: the complementarity is measured mainly along k⊥ rather than throughout momentum space; the model-data agreement is not quantified; the decay with photon energy is not normalized to photon flux; and the discussion attributes the ±k0 asymmetry to the phase between the two silicon atoms, whereas in the model the total inter-atom phase is the same for both valleys and the asymmetry is s-p interference.

**In plain language.** Shining X-rays on silicon knocks electrons out, and how many come out depends on the direction and energy in a regular pattern. The paper shows that two kinds of electrons follow opposite patterns, and that part is convincing. How fast the signal fades at high energy, and some of the finer explanations, are not yet shown.

## 2. What the paper establishes

- The valence bands appear in both samples and the extra pocket only in the δ-layer sample (B-01, B-02).
- The pockets are present in zones 8, 12 and 16 and absent in 10 and 14 (C-01). The nulls between strong peaks are a good internal control.
- Near Γ the valence bands are bright in zones 10 and 14 and weak in 12 and 16 (C-02), so the two band edges are complementary in even-index zones (C-04).
- The stated model produces the alternation through the two-atom basis and the symmetry of the states (E-01), and reproduces the simulated peak heights of Fig. 2a when reimplemented (D-03).
- The −k0 pocket is weaker than +k0 in the two complete zones (D-01), and in the model this comes from momentum-dependent orbital phases (D-07).
- The model ties a decay to the atomic form factor, hedged as "at least in part" (D-06); omitted attenuation acts in the direction the paper says (D-04, D-05).
- The zone rule gives guidance on where to measure, including for hard X-rays (F-09), and a foundation for reading symmetry from intensities (F-10).
- A (110) measurement plane reaches zones where no symmetry rule forbids the conduction band (F-02), and the valley should be visible near 36-113 eV (F-03).
- The code is public (A-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measured decay is not separated from the instrument (D-02)

Intensities at photon energies from 380 to 1400 eV are compared after background subtraction "without further normalization" (p. 3). The beamline's theoretical flux at fixed resolving power falls over this range by about 1.6, 2.4 or 4, depending on the grating (Fig. 7 of [23], arXiv version, read from the plot, C-012); the grating is not stated. The +k0 peaks fall 1.05 → 0.78 → 0.27. The authors' best reply is that attenuation in the cap decreases with photon energy (p. 9), so it cannot cause the fall and correcting for it would steepen it; this is right. It does not remove flux or analyzer transmission, which in the worst case could account for the whole factor of four. **Resolve:** flux-normalize Fig. 2a.

#### I-2: Complementary extinction "across the full three-dimensional momentum space" is shown only in part (C-05)

Both bands are seen to alternate along k⊥. In-plane, the valence bands alternate in two vertical planes, but the 2DEG zones (±2,0,12) are outside the field of view (p. 8), the Fig. 4 caption says the −6 eV inversion is less evident in the data, and in odd-index zones Eq. (6) gives both bands the same factor. The model's rule covers all of momentum space; the measurements do not. A smaller related point: at −3 eV the central zone of Fig. 3b, called suppressed, is weaker than its neighbours but still carries a clear contour (C-03, Minor). **Resolve:** zone- and band-resolved measured ratios, with the zones and momentum range stated.

![Valence-band iso-energy maps at −3 and −6 eV](figures/fig3b_crop.png)

*Compare the central zone (0,0,12) with zones (0,0,10) below and (0,0,14) above: at −3 eV it has a clear contour, at −6 eV the ring is missing. From Fig. 3b of van Venrooij et al., arXiv:2612.02772v1; cropped and resized, nothing else changed.*

#### I-3: The model-data agreement is not quantified (C-07)

The abstract says the model "quantitatively accounts for the extinction patterns". The only numerical overlay is Fig. 2a, where the predicted nulls of zones 10 and 14 match the data baseline after the simulated k⊥ axis is rescaled. The valence-band maps are compared by eye and partly disagree; no ratio, residual or goodness-of-fit is given, and the well depth and width are not stated. **Resolve:** a table of measured and simulated zone ratios with uncertainties.

#### I-4: The intra-zone asymmetry is s-p interference, not an inter-atom phase (D-08)

The discussion says the total relative phase between the contributions of the two silicon atoms differs for ±k0, and the conclusion repeats it. In the convention of Eqs. (3) and (6), diagonalizing the stated Hamiltonian at (0,0,±0.74) gives relative phase 0 between the atoms for s, pz and s*. An author could answer that the Bloch phase k·τ does give ±67°, opposite for the two valleys and "not 0 or π"; that is so, but the final-state phase then leaves a total of −G·τ, identical for +k0 and −k0. Keeping one orbital type makes the two valleys equal (ratio 1.00); all together give 0.25 in zone 12. The abstract's shorter wording, "momentum-dependent orbital phases", stands (D-07). **Resolve:** replace the explanation, showing the coefficients.

## 4. Minor and cosmetic points

- The data DOI 10.5281/zenodo.8111549 was not registered on 2026-12-26 (A-04). Publish the deposit or correct it.
- "Perfect at only one momentum" holds for heavy and light holes, not for the conduction state, whose model cancellation is exact along Δ and in the Fig. 3 plane (D-09). Complete extinction at h+k+l = 4n applies to the p-like valence states at Γ; the s-like lowest valence band has the opposite parity (E-03).
- The conduction state is a mix of about 54% s and s* and 46% pz, not simply the antibonding p partner (E-02).
- Core corrections can change s/p weights, which control the asymmetry (A-02).
- Fig. 4 excludes a binary bright/dark swap only; an intensity inversion equals a G shift under Eq. (6) (C-06).
- The polarization data (Fig. S2) test mirror parity of the orbital combination, not the phase between the sublattices, contrary to the sentence on p. 9 (F-05).
- A method for the quantum metric of silicon is not shown (F-06).
- The disorder origin of the residual signal is asserted (D-10).
- Priority ("first") could not be confirmed or refuted; the selection-rule literature for non-symmorphic crystals is not cited (F-01).
- [23] is a beamline paper, not an ultraviolet ARPES study (F-04, cosmetic).
- Circular light does not remove polarization dependence (F-08).
- The grey band of Fig. 2a is undefined; Figs. 3-4 do not name their sample.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

[18], [14], [27], [36] and the code record support their use (the four papers read as preprints). [33] and [37] support theirs at the level of the abstract. [23] supports its beamline use and not its use as a UV ARPES study. The data DOI [38] does not resolve. [6], the basis of the structure-factor formalism, could not be read (record confirmed only, unverified). [31] and Pescia et al. 1985 (doi:10.1016/0038-1098(85)90314-X), the latter not cited by the paper, were confirmed as records only (unverified).

## 7. Methods

Sound: a bulk control for the 2DEG assignment, the zone nulls as an internal control, a polarization series, public and readable code, and a model that can be reproduced from its parameters. Gaps: no flux normalization; no numerical model-data comparison; unstated inner potential, envelope parameters and broadenings; samples of Figs. 3-4 not named; no sample count; data deposit unreachable.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Flux-normalized Fig. 2a (I-1).
2. Zone- and band-resolved measured intensities beside simulated ones, with uncertainties (I-2, I-3).
3. Coefficients at (0,0,±k0) and an orbital-by-orbital decomposition in the Discussion (I-4).
4. A registered data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: 2DEG pockets alternate with zone | established |
| C-04: Complementary extinction between band-edge states | established |
| C-05: Extinction extends across 3D momentum space | established in part |
| C-07: Model accounts quantitatively for the extinction | established in part |
| D-01: The −k0 valley is weaker than +k0 | established |
| D-02: Intensity decays with k⊥ | established in part |
| D-06: Decay is linked to the atomic form factor | established (as hedged) |
| D-07: Intra-zone modulations come from momentum-dependent orbital phases | established |
| E-01: Extinction reflects the two-atom basis and orbital symmetry | established |
| F-01: First observation and identification | not established |
| F-09: Guidance for HAXPES on buried δ-layers | established |
| F-10: Foundation for reading orbital symmetry and phase | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | IMFP damping only broadens k⊥ | 1 | Supported | none | Medium |
| A-02 | Core orthogonalization does not change what governs the interference | 2 | Partially Supported | Minor | High |
| A-03 | Valley position does not change the interference patterns | 1 | Supported | none | Medium |
| A-04 | Experimental data are publicly available | 1 | Contradicted | Minor | High |
| A-05 | Simulation code is publicly available | 1 | Supported | none | High |
| B-01 | Valence bands in both samples and a 2DEG in the δ-layer sample | 1 | Supported | none | High |
| B-02 | The extra pocket is the δ-layer 2DEG | 1 | Supported | none | High |
| C-01 | 2DEG pockets alternate with zone | 2 | Supported | none | High |
| C-02 | VB features strongest in zones 10 and 14 | 2 | Supported | none | Medium |
| C-03 | VB suppressed in the central zone at −3 and −6 eV | 2 | Partially Supported | Minor | Medium |
| C-04 | Complementary extinction between band-edge states | 2 | Supported | none | Medium |
| C-05 | Extinction extends across 3D momentum space | 2 | Partially Supported | Major | Medium |
| C-06 | Fig. 4 data separate inversion from a G-shift | 2 | Partially Supported | Minor | High |
| C-07 | Model accounts quantitatively for the extinction | 2 | Partially Supported | Major | Medium |
| D-01 | The −k0 valley is weaker than +k0 | 1 | Supported | none | Medium |
| D-02 | Intensity decays with k⊥ | 2 | Partially Supported | Major | Medium |
| D-03 | Model reproduces the asymmetry and a steeper decay | 2 | Supported | none | High |
| D-04 | The IMFP trend cannot cause the decay | 1 | Supported | none | High |
| D-05 | Decay discrepancy consistent with omitted IMFP | 2 | Supported | none | High |
| D-06 | Decay is linked to the atomic form factor | 2 | Supported | none | Medium |
| D-07 | Intra-zone modulations come from momentum-dependent orbital phases | 2 | Supported | none | Medium |
| D-08 | Asymmetry from the relative phase between the two atoms | 2 | Contradicted | Major | High |
| D-09 | Extinction is perfect at only one momentum per zone | 2 | Partially Supported | Minor | High |
| D-10 | Experimental residual is due to disorder | 1 | Unsupported | Minor | Medium |
| E-01 | Extinction reflects the two-atom basis and orbital symmetry | 2 | Supported | none | High |
| E-02 | CB is the antibonding partner of the VB p combination | 2 | Partially Supported | Minor | High |
| E-03 | Complete VB extinction at h+k+l = 4n | 2 | Partially Supported | Minor | High |
| F-01 | First observation and identification | 3 | Cannot Evaluate | Minor | Low |
| F-02 | A (110)-plane geometry reaches CB states in every zone | 2 | Supported | none | Medium |
| F-03 | CB observable at 36-113 eV | 2 | Supported | none | Medium |
| F-04 | [23] is a previous ultraviolet ARPES study | 1 | Contradicted | Cosmetic | High |
| F-05 | Polarization data show sensitivity to the sublattice phase | 2 | Unsupported | Minor | High |
| F-06 | Route to the quantum metric tensor | 3 | Unsupported | Minor | Medium |
| F-07 | Si orbital information is input to orbitronics | 1 | Supported | none | High |
| F-08 | Circular light removes polarization dependence | 1 | Partially Supported | Minor | High |
| F-09 | Guidance for HAXPES on buried δ-layers | 2 | Supported | none | Medium |
| F-10 | Foundation for reading orbital symmetry and phase | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Daimon et al. 1995 [6] | metadata | unverified |
| C-010 | Constantinou et al. 2023 [18] (preprint read) | full_text | confirmed |
| C-011 | Miwa et al. 2013 [14] (preprint read) | full_text | confirmed |
| C-012 | Strocov et al. 2010 [23] (preprint read) | full_text | confirmed |
| C-013 | Strocov 2003 [27] (preprint read) | full_text | confirmed |
| C-014 | Bernevig et al. 2005 [36] (preprint read) | full_text | confirmed |
| C-015 | Kim et al. 2025 [33] | abstract | confirmed |
| C-016 | Yeh and Lindau 1985 [31] | metadata | unverified |
| C-017 | Vos et al. 2006 [37] | abstract | confirmed |
| C-018 | doi.org handle response for the data DOI [38] | full_text | confirmed |
| C-019 | Code archive [39] | full_text | confirmed |
| C-021 | Pescia et al. 1985 | metadata | unverified |

## Appendix C: Limits of this review

- Raw data were not available (the data DOI does not resolve).
- Intensities were read from published rasters; the zone averages in C-03 are rough and carry no error bar.
- The reviewer's calculation omits spin-orbit coupling and the envelope integral, and uses the Vogl parameters for both bands; the authors' code was read, not run.
- [6] was not read; [31] and Pescia et al. were confirmed as records only; [33] and [37] were read as abstracts. Preprints were read for [14], [18], [23], [27] and [36].
- The search for earlier Si or Ge reports was limited, so priority (F-01) is open.
