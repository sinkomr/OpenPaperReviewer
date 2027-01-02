# Review of "Intertwined Charge Stripes and Majorana Zero Modes in An Iron-Based Superconductor"

| | |
|---|---|
| Paper | arXiv:2601.15873v2 (listed as Phys. Rev. Lett. 137, 136505 (2026); the arXiv text was reviewed) |
| Notices on the paper | none found on the arXiv listing or the DOI record |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports unidirectional conductance modulations around vortices in Co-doped BaFe2As2 films, two classes of vortex spectra (with and without a zero-bias peak), and a link between class and the position of the vortex on the stripe pattern, explained by a superconducting-modulation model. The modulation with its sign change between bias polarities, and the existence of vortices with and without zero-bias peaks, are well shown. A static charge order, a Majorana zero mode and a sorting of vortices by registry are established only in weaker forms. The weightiest reasons: the under-5% figure for exceptions to the registry rule cannot be recovered from the plotted data (12 of 60 at the mean wavelength), and the model's removal of the zero mode reproduces as a lattice fermion-doubling effect.

**In plain language.** Using a very fine microscope the paper sees striped patterns inside tiny magnetic whirlpools in a superconductor, and two kinds of whirlpool. The stripes and the two kinds are visible in the data. Whether the stripes are a new ordered state, whether one kind hosts an exotic "Majorana" state, and whether position on the stripes decides the kind are less certain than stated. The computer model offered as explanation has a technical flaw that appears to produce its key result.

## 2. What the paper establishes

- A fully gapped zero-field spectrum with two gap features (A-02) and multiple mirrored sub-gap peaks in vortex cores (A-03).
- A unidirectional modulation along a, absent along b, with Q ≈ 0.47 Å⁻¹ (B-02 in that part, B-06) and maxima that shift by about half a period between negative and positive energies (B-03). It is seen on several vortices, with unsymmetrized line cuts in the supplement.
- A class of vortices with half-odd-like levels and no zero-bias peak (C-02), alongside vortices with a zero-bias peak and side peaks (C-03 in that narrower form), down to 2.5 unit cells (C-05).
- A near-constant wavelength with a several-fold spread of level spacing (D-01), and a statistical correlation of vortex class with position on the modulation (D-02 in that form).
- A large sample (253 vortices counted by thickness) is a strength.

## 3. Main problems

### 3.2 Major

#### I-1: A static charge order is not separated from interference around vortices (B-01, B-04, B-05)

The evidence is an in-gap modulation that lives where the bound states live, plus weak stripes at -42 and -60 mV with a similar wavevector (0.45 ± 0.03 Å⁻¹; 1.46 nm, Fig. S4d, e). The latter are the paper's best case for an independent order, but no topograph or dispersion over a wide energy range is shown. Friedel-like oscillations around vortices and particle-hole asymmetric density of states are expected without any charge order [C-001], with a period of about π/kF [C-002]; with the paper's own kF ≈ 0.22 Å⁻¹ that is 1.43 nm (an order-of-magnitude match, not an identification). The paper's argument that simple bound-state oscillations would alternate between neighbouring levels does count against the simplest isotropic picture, but not against broadened, multiband or scattering origins. Its further argument, that the period stays fixed while δE varies fourfold, assumes the oscillating band is the one whose EF sets δE; no per-vortex kF is measured. "Strongly enhanced at the vortex core" is not quantified as a fraction of the local conductance. Resolution: zero-field, wide-energy maps and temperature dependence on the same film, and a normalized modulation amplitude against distance.

#### I-2: The integer ladder, the zero mode's Majorana character and the surface state rest on one underdetermined analysis (C-01, C-03, C-05, C-06)

Fig. 2a fits ten Gaussians whose widths (about 0.4-0.7 meV) are comparable to or larger than the 0.49 meV spacing; resolution, modulation and fit rules are not stated. No barrier dependence, width-versus-resolution test or direct observation of a surface Dirac cone is given; the comparable study reports the first two [C-003], and the cited band work measured other compounds [C-008]. Second-derivative maps (Fig. S8) support the low levels but reach only |μ| = 3. The surface state is inferred from the integer spectra and then used to interpret them.

Vortex #1 is called "Majorana vortex #1" (Fig. S5), yet its centre spectrum in Fig. 1e has no maximum at zero bias:

![Fig. 1e spectra at 0, 3, 6 and 9 nm from vortex #1](figures/fig1e_vortex1.png)

*Look at the top (r = 0) curve near zero energy: peaks lie to either side, with a dip at zero. From Fig. 1e of Liu et al., arXiv:2601.15873v2; cropped and enlarged.*

Zero-bias peaks consistent with Majorana modes are shown, including at 2.5 unit cells; Majorana modes are not established. Resolution: barrier and resolution tests, ARPES or surface-state interference on these films, and a table giving each labelled vortex's class.

#### I-3: A correlation with registry is shown; a near-complete sorting cannot be checked (D-02, D-03)

The reviewer inverted the 3D projection of Fig. 4a (05_methods.md, Topic 4, with script). At λ = 1.30 nm, 48 of 60 vortices follow the node/antinode rule and 12 do not; at λ = 1.23 or 1.37 nm, 19-20 do not. Letting each point take whichever λ in that range helps leaves 4 (6.7%). With λ scattered by the stated ±0.07 nm independently of class, the count is 12-24 (95% of draws). The stated "<5%" therefore depends on per-point values that the PDF does not give, and is not shown. The centre is found from a zero-bias maximum also for vortices without a zero-bias level, positions are sampled every 1.25-2.5 Å against a class boundary of about 1.6 Å, and no blinding is described. Resolution: publish λ, d, δE, class and uncertainties per vortex, with d measured blind to class.

#### I-4: The model's destruction of the zero mode appears to come from fermion doubling (E-03)

A reviewer rebuild of the SM Sec. 7 Hamiltonian with a plain sin k discretization reproduces Fig. S14 levels to about 0.01Δ, and every zero level is then fourfold (four Dirac cones). When the three extra cones are gapped with a Wilson term, the d = λ/4 dislocated case keeps a core zero mode (0.0004Δ at w = 1, against 0.05Δ in Fig. S14c). Separately, Fig. S14c's levels (±0.05, ±0.19, ±0.22Δ) are not a half-odd ladder, so even as published the model does not produce the conventional class. The authors' lattice settings are not stated; their code would settle it (05_methods.md, Topic 5, with script).

#### I-5: Novelty and tuning statements go beyond the evidence (F-01, F-03)

Charge-stripe order had been reported by STM in FeTe [C-005], strained LiFeAs [C-004, C-007] and 2-unit-cell FeSe [C-006]; the paper itself mentions the LiFeAs case. "Registry tuning" of Majorana modes is not demonstrated: one uncontrolled change after field cycling is shown.

## 4. Minor and cosmetic points

- A-01: a higher Tc than bulk does not by itself show less disorder; the films are strained.
- B-02: no lattice reference in the same data to show incommensurability (5aFe = 1.40 nm is close). The films' "orthorhombic" and "antiferromagnetic" axis labels are not measured; bulk crystals at this doping return to tetragonal below Tc [C-009].
- B-07: a modulation odd in energy vanishes at zero for any state, so its absence at E = 0 does not test charge neutrality.
- C-04, C-08: data for barrier independence and impurity robustness are not shown.
- C-07: the rule that sorts vortices, and any excluded cases, are not stated.
- D-06: mean level spacing does differ between classes in the plotted points (0.81 ± 0.06 against 1.03 ± 0.06 meV at λ = 1.30 nm, p ≈ 0.015), so "no correlation" is wrong. The distributions overlap and the sign runs against a chemical-potential explanation, so the paper's conclusion (p. 6; SM Sec. 4) stands.
- D-04, D-05: one switching event, one direction; "reversible" is not shown.
- E-01: gap modulations are weak, partly in a differently doped film; bumps on one side of Fig. S12b are about 2 nm apart, not 1.3 nm.
- E-02: |Δ|e^{iθ} is not mirror-odd under x → -x; the node-centred zero mode survives for a topological reason, not the stated symmetry match.
- F-02: the η-band kF was not found in the text of the cited preprints [C-013, C-014]. F-04: priority could not be judged.
- Labels: vortex numbers differ between panels and captions (Figs. S9, S11); a curve in Fig. S7b is mislabelled; Ref. [44] keeps a "[url]" placeholder.

## 6. References

[34] supports its use and sets the standard for this kind of measurement [C-003]. [30] and [31] support the expectation the paper contrasts with, and also show that oscillations and bias asymmetry arise without charge order [C-001, C-002]. [19] supports the statement about strain-induced stripes and runs against "elusive" [C-007]. Three works not cited report stripe order in iron-based materials [C-004, C-005, C-006]. [46] and the data deposit [70] were not opened.

## 7. Methods

Imaging and line cuts are sound for showing the modulation, with unsymmetrized data provided. Gaps: no independent test for static order (Topic 1); underdetermined level fitting and unstated classification (Topic 2); no barrier, resolution or surface-state test, and inconsistent labels (Topic 3); registry statistics without uncertainties or blinding (Topic 4); lattice model without stated doubler treatment (Topic 5). Data are deposited but were not opened; no code is cited (Topic 6).

## 8. What would settle the open questions

1. Per-vortex table (λ, d, δE, class, uncertainty) with a blind registry measurement. Settles I-3 and D-06.
2. The model code, rerun with the doublers removed. Settles I-4.
3. Zero-bias peak against barrier conductance and stated resolution; offset-free level fits. Addresses I-2.
4. Zero-field wide-energy maps and temperature dependence on the same film. Addresses I-1.
5. Surface-state ARPES or interference imaging on these films. Addresses I-2.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: incommensurate charge-stripe order | established in part |
| B-04: core states textured by the charge order | established in part |
| B-05: modulation enhanced in cores | established in part |
| C-01: integer ladder in vortex #2 | established in part |
| C-02: half-odd class without zero modes | established |
| C-03: Majorana zero mode in integer class | established in part |
| C-05: persists to 2.5 UC | established in part |
| D-02: type distinguished by registry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | high Tc means less disorder | 1 | Unsupported | Minor | Medium |
| A-02 | two full gaps | 1 | Supported | | High |
| A-03 | discrete mirrored core states | 2 | Supported | | Medium |
| B-01 | charge-stripe order discovered | 3 | Partially Supported | Major | Medium |
| B-02 | Q and incommensurability | 2 | Partially Supported | Minor | Medium |
| B-03 | sign change with bias | 2 | Supported | | High |
| B-04 | texture, not CdGM interference | 3 | Partially Supported | Major | Medium |
| B-05 | enhanced in cores | 2 | Partially Supported | Major | Medium |
| B-06 | none along b | 1 | Supported | | High |
| B-07 | zero mode neutrality | 3 | Unsupported | Minor | High |
| C-01 | integer ladder | 3 | Partially Supported | Major | Medium |
| C-02 | half-odd class | 3 | Supported | | Medium |
| C-03 | Majorana zero mode | 3 | Partially Supported | Major | Medium |
| C-04 | no splitting, barrier-independent | 2 | Partially Supported | Minor | High |
| C-05 | persists at 2.5 UC | 2 | Partially Supported | Major | Medium |
| C-06 | surface-state evidence | 3 | Partially Supported | Major | Medium |
| C-07 | two sequences at all thicknesses | 3 | Partially Supported | Minor | Medium |
| C-08 | impurity robustness | 2 | Unsupported | Minor | High |
| D-01 | constant λ, spread δE | 2 | Supported | | Medium |
| D-02 | registry distinguishes type | 3 | Partially Supported | Major | Medium |
| D-03 | under 5% deviate | 2 | Unsupported | Major | Medium |
| D-04 | displacement switches type | 2 | Partially Supported | Minor | Medium |
| D-05 | switching reversible | 2 | Unsupported | Minor | High |
| D-06 | no type-spacing correlation | 2 | Contradicted | Minor | Medium |
| E-01 | gap modulation | 2 | Partially Supported | Minor | Medium |
| E-02 | symmetry keeps zero mode | 2 | Partially Supported | Minor | Medium |
| E-03 | dislocation removes zero mode | 3 | Contradicted | Major | Medium |
| F-01 | charge order was missing | 3 | Contradicted | Major | Medium |
| F-02 | Q matches 2kF | 1 | Cannot Evaluate | Minor | Low |
| F-03 | registry tuning, architectures | 3 | Unsupported | Major | High |
| F-04 | first in such films | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hayashi et al., PRL 80, 2921 (1998) | full_text | confirmed |
| C-002 | Chen et al., PRL 126, 257002 (2021) | full_text | confirmed |
| C-003 | Kong et al., Nat. Phys. 15, 1181 (2019) | full_text | confirmed |
| C-004 | Yim et al., Nat. Commun. 9, 2602 (2018) | full_text | confirmed |
| C-005 | Li et al., arXiv:1408.0057 | full_text | confirmed |
| C-006 | Yuan et al., arXiv:2104.06822 | full_text | confirmed |
| C-007 | M. Li et al., Nature 606, 890 (2022) | full_text | confirmed |
| C-008 | P. Zhang et al., Nat. Phys. 15, 41 (2019) | full_text | confirmed |
| C-009 | Nandi et al., PRL 104, 057006 (2010) | full_text | confirmed |
| C-011 | Hosur et al., PRL 107, 097001 (2011) | full_text | confirmed |
| C-013 | Terashima et al., PNAS 106, 7330 (2009) | full_text | confirmed |
| C-014 | Y. Zhang et al., PRB 83, 054510 (2011) | full_text | confirmed |

## Appendix C: Limits of this review

- Preprint copies were read for all sources with a published version; published versions were not opened, nor the publisher's page of the reviewed paper. [C-003] carries a published Author Correction (doi:10.1038/s41567-020-0870-4), which changes only its acknowledgements.
- Ref. [46] was not reached; the data deposit [70] was not opened (host not allowed). Background references were not checked.
- The checklist's ad hoc items P-14 and P-15 rest on unverified judgement plus the reviewer's own calculations.
- The Fig. 4a analysis rests on digitized points and an assumed λ; the model check rests on a reconstruction with unstated lattice settings.
- A person with vortex-spectroscopy experience should check I-1, I-2 and I-4.
