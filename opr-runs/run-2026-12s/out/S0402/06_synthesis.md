# Review of "Spin order and excitations in the collinear kagome antiferromagnet Y0.5Fe3Sn3"

| | |
|---|---|
| Paper | arXiv:2610.29708v1 |
| Notices on the paper | none found (arXiv listing; Crossref record of doi:10.1103/mjd4-ylmx) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport, magnetometry and neutron scattering on Y0.5Fe3Sn3 and proposes that an extra Hall signal comes from field-induced scalar spin chirality. The neutron data establish collinear c-axis antiferromagnetism from 1.5 to 300 K and mostly in-plane low-temperature spin fluctuations. The mechanism does not follow from them: no in-field texture is measured or computed, the chirality described cancels between the two magnetic layers, and the gap said to switch the effect off is not observed. The quoted ordered moment is at least about five times below what the plotted intensities imply.

**In plain language.** The material's magnetic order is well shown: neighbouring layers of iron point in opposite directions along one axis. The explanation offered for an unusual electrical signal is a hypothesis that the measurements do not yet support. Several numbers and figures need correcting.

## 2. What the paper establishes

- Antiferromagnetic order with moments along c, transition near 550-560 K (A-01), with no reorientation down to 1.5 K (A-02, C-01) and temperature-independent nuclear peaks as a control (C-02). Crystal quality is adequately shown (A-05).
- At 1.5 K, excitations above about 3 meV are predominantly in-plane (E-02) and isotropic within the plane (E-01); c-axis response stays much weaker at 300 K (E-04). The six-channel polarization analysis with raw data shown is a real strength.
- Bose-corrected low-energy intensity grows on warming (D-03).
- A collinear state has no static scalar chirality at zero field (F-01).
- A low-field departure of rho_yx from aB + bM(B) is visible at 5-30 K (part of B-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The chirality mechanism is not supported (F-02, F-07)

No neutron data were taken in a field and no spin model is computed. With B in the plane, the mirror between the two Fe layers combined with time reversal keeps B fixed and reverses the chirality of each kagome triangle, so the net kagome-plane chirality vanishes whatever the sublattice canting. A kagome-plane chirality would also give an emergent field along c, while the measurement (current along c, field in plane) needs an in-plane component. This is a derivation by the review from the structure the paper states. A different triplet geometry is not excluded but is not proposed. The comparison compound relies on field-polarized Yb spins [C-001], absent here. In-field diffraction and a spin model would decide it.

#### I-2: The gap said to suppress the signal is not shown (F-05)

The gap is placed below 2 meV, where nothing was measured. At 2-3 meV the in-plane response rises on warming (Figs. 4(e), 4(f), 6(b)). The bulk in-plane susceptibility and low-field magnetization do fall on warming (Figs. 2(c), 2(e)), so less canting at high temperature is plausible, but that does not show a gap or connect it to the 150 K limit, which is itself weak (I-4).

#### I-3: The two-gap structure is not shown (D-02)

No gap energies appear in any figure. At 1.5 K there is one broad maximum; the 4-10 meV plateau at 200-300 K is not identified with two gaps. The claim also sits uneasily with "gapless" in-plane excitations. High-resolution zone-centre scans with polarization would settle it.

### 3.2 Major

#### I-4: The Hall decomposition does not fix what is extra (B-01, B-03, B-04, F-06)

a, b and the fit window are not given. At 140 and 180 K both M(B) and rho_yx(B) are straight lines, so a and b cannot be separated and the residual vanishes by construction. The implied a runs from -0.33 (100 K) to +0.016 uOhm cm/T (180 K), against the stated negative single-carrier coefficient. Two magnetization components with different Hall coefficients (the reported weak ferromagnetism [C-002]) or multiband ordinary Hall response are not excluded. F-06 inherits this.

#### I-5: Dispersion shape and gap language outrun the resolution (D-01, D-05, E-06)

One Gaussian is imposed below 10 meV, widths grow from 3 to 10 meV, polarized scans at 10 meV are drawn split, and no resolution is given. A gapped or steep spin-wave cone seen with finite resolution gives a Y shape. A gap below 2 meV at 300 K rests on the downturn of one point, and "gapless" at 1.5 K on data that stop at 2 meV. The comparison work used 0.14 meV resolution [C-001].

#### I-6: The temperature evolution of anisotropy is overstated (E-03, F-04)

At 3 meV the raw c-axis signal grows 4.6-fold against a Bose factor of 9.1; chi'' falls from about 22 to 13 while the in-plane value rises. About half of M_y at 300 K is in-plane admixture. The excitations do not become clearly more isotropic. Related problems with the polarization data: the incoherent term rises from 0 to about 185 counts, and SF and NSF estimates of M_y differ (23 against 88 counts, Fig. S9).

## 4. Minor and cosmetic points

- C-04: the ordered moment of 0.34 muB per Fe is wrong. The Fig. 3 intensities give roughly 2-3 muB (about 1.7 against the weakest reference reflection, up to 3.4), and 0.34 muB would make the magnetic peaks over 25 times weaker. FeSn has 1.85(2) muB [C-003]; a calculation for YFe6Sn6 gives 2.2 muB [C-004]. It is rated Minor because no conclusion uses it, but it should be corrected.
- F-03: no Hall data for B along c are shown; the explanation of the field-direction dependence rests on the mechanism in I-1.
- A-03: chi_ab in Fig. 2(c) is about six times smaller than M/H from Fig. 2(e) at 180 K; the c-axis panels agree.
- A-04: magnetoresistance is largest near 20 K, not increasing down to 5 K.
- B-02: the text gives 20 Ohm^-1 cm^-1 at 5 K; Fig. 2(i) peaks near 70.
- C-03: "fully aligned" needs a quantified tilt limit.
- D-04: the Bose reference line in Figs. S4(h),(i) starts at zero; at 10 meV the data follow the Bose factor.
- E-05: the incoherent background is not temperature independent.
- Figs. S5(h)-(j) and S6(h)-(j), labelled 1.5 K and 300 K, show the same points; the 300 K raw values do not reproduce them. Correct panels are needed.
- Fig. S6 column titles give L = 1.5, its caption L = 0.5.
- The extra 3 meV peak is "spurious" in Fig. 5 and "magnetic in origin" in SM C. SM C cites a "Fig. S0".
- Definition of S against g = 2 in Eq. (10) is ambiguous between spin and moment.

## 6. References

Yao et al. [66] supports the description of YbFe6Ge6 but not the transfer of its mechanism to this compound [C-001]. The growth paper [70] confirms T_N and reports weak ferromagnetism; only its abstract was read, so the carrier-type and field-direction statements are unchecked [C-002]. Work on YFe6Sn6 [73], [72] was read as abstracts [C-005], [C-004]. FeSn work was brought in by the review [C-003]. Other references were not checked.

## 7. Methods

Diffraction direction analysis and six-channel polarization analysis with raw data are sound practice. The gaps are the Hall fit, the moment calculation, unstated resolution, several figure inconsistencies, and the absence of in-field neutron data or a model.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 to 3.

1. In-field (B in plane) polarized diffraction plus a spin model giving the Hall-tensor component measured.
2. Sub-meV-resolution scans at the zone centre from 1.5 to 300 K, for gaps and their temperature dependence.
3. Uniform in-plane response and zone-centre gap through 150 K against the Hall residual.
4. Hall and magnetization on one crystal with stated a, b, windows, multi-carrier and multi-component fits, and a control direction.
5. Table of integrated intensities and a moment refinement.
6. Corrected Figs. S4, S6, Fig. 2 scales and text values.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: AF order, T_N = 551 K, along c | established |
| B-01: extra Hall term beyond magnetization scaling | established in part |
| C-01: collinear c-axis order to 1.5 K | established |
| D-01: Y-shaped dispersion | established in part |
| D-02: two-gap structure | not established |
| E-02: in-plane dominance at low T | established |
| E-03: c-axis component grows markedly | established in part |
| E-04: c-axis component much weaker at 300 K | established |
| E-06: gapless in-plane excitations | established in part |
| F-02: canting and chirality drive the Hall term | not established |
| F-05: gap opening suppresses it | not established |
| F-07: platform for chirality-driven Hall effect | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | chi_c peak and prior work agree | 1 | Supported | none | High |
| A-02 | Neither susceptibility curve shows a step | 1 | Supported | none | Medium |
| A-03 | The anisotropy direction holds, but Fig. 2(c) and Fig. 2(e) disagree about sixfold in scal | 1 | Partially Supported | Minor | Medium |
| A-04 | Magnetoresistance is largest near 20 K and shrinks at 10 and 5 K. | 1 | Contradicted | Minor | High |
| A-05 | Sharp reflections, Laue pattern and rocking curves below 2 degrees support it. | 1 | Supported | none | High |
| B-01 | A low-field residual of a two-parameter fit is visible | 2 | Partially Supported | Major | Medium |
| B-02 | Text says about 20 Ohm^-1 cm^-1 at 5 K | 1 | Contradicted | Minor | High |
| B-03 | At 140 and 180 K M is linear in B, so a and b are not separately determined and a vanishin | 2 | Partially Supported | Major | High |
| B-04 | The plotted fit implies a from about -0.33 to slightly positive at 180 K, so a is not a st | 1 | Contradicted | Major | Medium |
| C-01 | Half-integer-L peaks, smooth order parameter and a near-zero spin-flip signal at (0,0,0.5) | 2 | Supported | none | High |
| C-02 | Nuclear peaks overlay at 1.5 and 300 K. | 1 | Supported | none | High |
| C-03 | No reorientation is shown | 2 | Partially Supported | Minor | High |
| C-04 | The intensities in Fig. 3 imply roughly 2-3 muB per Fe, not 0.34; no conclusion of the pap | 3 | Contradicted | Minor | High |
| D-01 | The maps look Y-shaped, but one Gaussian was imposed below 10 meV and unresolved branches  | 2 | Partially Supported | Major | Medium |
| D-02 | No two gaps or two gap energies are shown in any figure. | 2 | Unsupported | Critical | High |
| D-03 | Bose-corrected intensity at 3 meV rises about threefold in unpolarized data | 2 | Supported | none | Medium |
| D-04 | At 10 meV the data follow the Bose factor | 2 | Contradicted | Minor | High |
| D-05 | A downturn at one point near 2 meV is expected for gapless fluctuations too | 2 | Unsupported | Major | High |
| E-01 | M_y and M_z coincide within errors at (0,0,1.5) at both temperatures. | 1 | Supported | none | High |
| E-02 | M_y at (2,0,0.5) is near zero above about 4 meV while M_z is large. | 2 | Supported | none | High |
| E-03 | Raw intensity grows, but no more than thermal population | 2 | Partially Supported | Major | High |
| E-04 | M_y is a small fraction of M_z at all measured energies at 300 K. | 1 | Supported | none | High |
| E-05 | Fig. S9(g) shows the incoherent term rising from about zero to about 185 counts between 1. | 1 | Contradicted | Minor | High |
| E-06 | In-plane intensity extends down to 2 meV, the lowest energy measured | 2 | Partially Supported | Major | High |
| F-01 | Collinear order has zero scalar chirality, and the same argument is made for YbFe6Ge6. | 1 | Supported | none | High |
| F-02 | No in-field canting or chirality is measured or calculated, and kagome-layer chirality can | 3 | Unsupported | Critical | High |
| F-03 | The explanation of the field-direction dependence rests on the unshown chirality mechanism | 2 | Unsupported | Minor | Medium |
| F-04 | At 3 meV the c-axis to in-plane susceptibility ratio falls from about 0.37 to 0.12 on warm | 2 | Contradicted | Major | Medium |
| F-05 | No gap is observed; at the measured 2-3 meV the in-plane response rises on warming. Fallin | 3 | Unsupported | Critical | High |
| F-06 | A Hall residual occurs without reorientation, but that it is the same effect as in YbFe6Ge | 2 | Partially Supported | Minor | Medium |
| F-07 | Chirality is neither measured nor computed, so a chirality-driven effect is not establishe | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yao et al., YbFe6Ge6 | full_text | confirmed |
| C-002 | Liu et al., Y0.5Fe3Sn3 | abstract | confirmed |
| C-003 | Sales et al., FeSn | full_text | confirmed |
| C-004 | Rao et al., RFe6Sn6 | abstract | confirmed |
| C-005 | Cadogan et al., YFe6Sn6 | abstract | confirmed |

## Appendix C: Limits of this review

The published version (PRB 114, 204418) was not accessible; arXiv v1 was reviewed. Values read from plots carry the stated reading errors; no raw data were reanalysed. The IN20 archive was not downloaded. References beyond the five above were not checked. The moment estimate and the symmetry argument are the review's own derivations and merit a check by a specialist.
