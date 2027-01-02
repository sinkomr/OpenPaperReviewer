# Review of "Identifying open-orbit topological surface states in dual topological semimetal TaSb2"

| | |
|---|---|
| Paper | arXiv:2602.14887v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES, circular-dichroism ARPES, DFT and magnetotransport on TaSb2 (201̄), and claims open topological surface states that are spin-momentum locked and appear in transport as weak antilocalization. Bands with a likely surface character, a left-right dichroism reversal, large anisotropic magnetoresistance, a two-carrier Hall response and a low-field longitudinal cusp are shown. The topological reading does not stand. With the paper's own weak indices (0;111), the measured face, primitive (11̄1̄), is the one on which weak topology protects no surface state. The cusp is also many orders of magnitude too large for antilocalization in a metallic millimetre crystal.

**In plain language.** The authors looked at how electrons move on one face of a metal-like crystal. They do see interesting features there. But the mathematics they rely on says this particular face has no specially protected electron states, and the electrical signal they attribute to such states is far too big to come from them.

## 2. What the paper establishes

- The cleaved face is (201̄) (A-02), and cited calculations give TaSb2 a dual classification (A-01).
- Electron- and hole-like dispersions cross EF and the two-band fit gives near compensation (A-05); ARPES itself does not measure the densities.
- Circular dichroism changes sign between k and −k at 60 and 70 eV (C-01).
- Transport: twofold angular anisotropy (D-03), maximum MR with the field normal to the surface (D-04), a longitudinal MR that rises then falls (D-06), the downturn gone at 85° (D-07), and multiband, electron-dominated Hall response (D-08).
- High mobility with near-equal carrier densities accounts for MR of several hundred percent (E-06).

The simultaneous σxx/σxy two-band fit and the agreement among Figs. 4d, 4f and 4g are sound.

## 3. Main problems

### 3.1 Critical

#### I-1: The measured face has no weak-topology protection (C-03, E-07, C-04)

The paper states (ν0;ν1ν2ν3) = (0;111) and that (201̄) is primitive (11̄1̄). Fu and Kane show that surfaces with G = Gν mod 2 have no topologically protected surface states [C-002]. Using the parity table of Xu et al. [C-001], the four surface fermion parities of this face are all −1. The crystalline-insulator protection applies to (010) only [C-012]. Trivial surface states can still exist, so the observed bands are not ruled out; their topological label is. Earlier work also calls states on this face topological [C-004], without this evaluation. **Resolves it:** a surface-parity calculation for this face.

#### I-2: The cusp cannot be weak antilocalization (E-01, E-03)

With ρ ≈ 2.5 µΩ cm (Fig. 4a) and a crystal of millimetre size, the sheet conductance is about 4000 S for a thickness of 0.1 mm (thickness not stated). A 7% effect needs 280 S; interference corrections are of order e²/h, about 4e-5 S. Even 10 e²/h would need a crystal thinner than 0.2 nm. A bulk three-dimensional correction is about 2e-5. Nor can the surfaces dominate ordinary conduction: a generous Drude estimate for open contours on two faces (length 4 Å⁻¹, mean free path 1 µm) gives about 0.5 S, about 1e-4 of the bulk. Current jetting and classical orbital effects are not excluded [C-008], [C-009], [C-010]. **Resolves it:** contact-position and thickness tests.

#### I-3: Dichroism does not show spin-momentum locking or spin transport (C-02, E-10)

The sign reversal covers bulk-like bands as well as the marked one, and dichroism from topological surface states has been shown to change sign with photon energy through final-state effects [C-007]. No spin or spin-transport measurement is made. **Resolves it:** spin-resolved ARPES.

### 3.2 Major

#### I-4: Surface origin and openness of the contour are only partly shown (B-01, B-02, B-04)

The traced contour is a hand-drawn guide that does not follow the nearly straight slab-calculation lines; kz independence rests on straight guide lines, not fitted momenta. The positive-kx streak in Fig. 3a does stay nearly vertical, but "entirely of surface origin" is not established.

#### I-5: The photon-energy labels do not match the lattice period (B-05)

The (20-1) spacing of 5.07 Å [C-001] gives a period of 1.24 Å⁻¹. Γ̄ at 54 and 84 eV, or L̄ at 40 and 68 eV, differ by 0.84–1.03 Å⁻¹ for any inner potential from 0 to 20 eV under a free-electron final state [C-011]. No inner potential is stated.

#### I-6: Angular transport panels disagree (D-05)

Fig. 4c implies that MR with the field in the plane and normal to the current is about 0.6 of the normal-field value, while Fig. 4d gives about 0.02. The angular analysis needs one of the two corrected. Relatedly, and of minor weight (D-01), Fig. 4b gives about 1440% at 5 K and 7 T, whereas Fig. 4d near θ = 0 gives about 850% and the conductivities of Fig. 4g about 840% (720–1000% within reading error).

![Figures 4b and 4d side by side](figures/fig4b_4d.png)

*What to look at: the values at 7 T of the 5 K curve (left) and near 7 T of the −4° curve (right). From Fig. 4 of Changdar et al., arXiv:2602.14887v1; CC BY 4.0; panels (b) and (d) cropped and placed side by side.*

#### I-7: Chiral anomaly not supported (E-04)

The crystal is centrosymmetric and, per the paper, spin-orbit coupling gaps the nodal lines; no Weyl nodes are shown and current jetting is not excluded [C-008], [C-009].

#### I-8: Surface contribution to transport is not isolated (E-08)

Only the bulk role is shown.

## 4. Minor and cosmetic points

- The MR value of 1450% is not reproduced by the other panels (D-01; see I-6).
- The preprint of Ref. [32] reports no antilocalization and reads the negative MR as a chiral-anomaly signature [C-005]; the published version could not be opened. Ref. [62] does attribute a nanowire cusp to surface antilocalization [C-006] (E-02).
- Ref. [29] already reported surface states on this cleavage plane [C-004], against the "first time" statement; the transport part was not in that work (E-09).
- Agreement with bulk calculations is visual (A-03, A-04).
- Two crossings along L̄–X̄ rest on guides (B-03).
- Two-band errors omit systematics; the fit misses the data by 4–12% at the ends of the range, and ρxy(7 T) from its parameters is 7.1 against 5.6 µΩ cm measured (D-02).
- E·B consistency does not discriminate from current jetting (E-05).
- Fig. 2c uses 80 eV although the discussion is of the L̄ surface.
- Ref. [29] is cited as "11, 1"; the article number is 50. Refs. [28] and [30] are the same work. Ref. [37] concerns MoAs2, which is not a TmPn2 compound as the paper defines it.
- Data availability, crystal thickness, contacts and incidence geometry are not stated.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[23] supports the indices and supplies the parities that undo the surface claim. [25] supports the (010) TCI state. [29] contains the earlier surface-state report. [32] (preprint) does not support the antilocalization attribution. [62] (preprint) supports it for nanowires only. [43] gives the surface-selection rule.

## 7. Methods

Sound: XRD orientation check, wide photon-energy range, simultaneous tensor fit. Gaps: no inner potential or fitted kz dispersion; no surface-parity check; dichroism without geometry or spin resolution; no current-jetting test; panels without sample identification; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Surface-parity calculation for primitive (11̄1̄) with the authors' wave functions.
2. Longitudinal MR with several voltage-contact positions and crystal thicknesses.
3. Spin-resolved ARPES on the marked band.

Then: MDC fits of kF against kz with a stated inner potential; sample and temperature for each Fig. 4 panel; contact geometry and data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: bulk electron and hole bands, near compensation | established |
| B-02: open orbits entirely of surface origin | established in part |
| C-02: spin-momentum locking and topology from dichroism | not established |
| C-03: surface states protected by weak topology | contradicted |
| C-04: distinct topological surface states on two cuts | established in part |
| E-01: weak antilocalization | contradicted |
| E-03: surface states dominate low-field transport | contradicted |
| E-07: open surface states cause the antilocalization | contradicted |
| E-10: platform for spin-polarized topological transport | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dual topological phase | 1 | Supported | none | Medium |
| A-02 | Cleaved surface is (20-1) | 1 | Supported | none | Medium |
| A-03 | Bulk states near L and Y | 2 | Partially Supported | Minor | Medium |
| A-04 | Agreement along L-Y | 1 | Partially Supported | Minor | Medium |
| A-05 | Electron and hole bulk bands | 1 | Supported | none | Medium |
| B-01 | Open structure only in slab calculation | 2 | Partially Supported | Major | Medium |
| B-02 | Open orbits entirely of surface origin | 2 | Partially Supported | Major | Medium |
| B-03 | Number of crossings | 2 | Unsupported | Minor | Medium |
| B-04 | Negligible kz warping | 2 | Partially Supported | Major | Medium |
| B-05 | High-symmetry photon energies | 2 | Unsupported | Major | Medium |
| C-01 | Dichroism reverses with k | 1 | Supported | none | High |
| C-02 | Spin-momentum locking and topology | 3 | Unsupported | Critical | High |
| C-03 | Topological surface states from weak topology | 3 | Contradicted | Critical | High |
| C-04 | Distinct surface states on two lines are topological | 3 | Partially Supported | Major | Medium |
| D-01 | Large MR value | 1 | Partially Supported | Minor | Medium |
| D-02 | Two-band compensation values | 1 | Partially Supported | Minor | Medium |
| D-03 | Anisotropy minimum for I parallel B | 1 | Supported | none | High |
| D-04 | Maximum for field normal to surface | 1 | Supported | none | Medium |
| D-05 | Angular evolution in Fig. 4(d) | 1 | Partially Supported | Major | High |
| D-06 | LMR turns negative above 3 T | 1 | Supported | none | High |
| D-07 | Negative component vanishes 5° away | 1 | Supported | none | Medium |
| D-08 | Multiband, electron dominated | 1 | Supported | none | High |
| E-01 | Cusp is weak antilocalization | 2 | Contradicted | Critical | High |
| E-02 | Prior WAL in TaSb2 and TaAs2 attributed to surface states | 1 | Partially Supported | Minor | Medium |
| E-03 | Surface states dominate low-field transport | 3 | Contradicted | Critical | High |
| E-04 | Chiral anomaly | 3 | Unsupported | Major | High |
| E-05 | Angle sensitivity supports E·B mechanism | 2 | Partially Supported | Minor | Medium |
| E-06 | Compensation drives large MR | 1 | Supported | none | Medium |
| E-07 | Open FSs are topological and cause WAL | 3 | Contradicted | Critical | High |
| E-08 | Both surface and bulk set transport | 2 | Partially Supported | Major | High |
| E-09 | First isolation of the surface states | 3 | Contradicted | Minor | High |
| E-10 | Platform for spin-polarized transport | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., PRB 93, 195106 (preprint) | full_text | confirmed |
| C-002 | Fu and Kane, PRB 76, 045302 (preprint) | full_text | confirmed |
| C-003 | Fu, Kane, Mele, PRL 98, 106803 (preprint) | full_text | confirmed |
| C-004 | Lee et al., Nano Converg. 11, 50 | full_text | confirmed |
| C-005 | Li et al., PRB 94, 121115 (preprint) | full_text | confirmed |
| C-006 | Roy et al., Adv. Mater. 37, 2418279 (preprint) | full_text | confirmed |
| C-007 | Scholz et al., PRL 110, 216801 (preprint) | full_text | confirmed |
| C-008 | Arnold et al., Nat. Commun. 7, 11615 (preprint) | full_text | confirmed |
| C-009 | dos Reis et al., NJP 18, 085006 (preprint) | full_text | confirmed |
| C-010 | Liang et al., PRX 8, 031002 (preprint) | full_text | confirmed |
| C-011 | Damascelli et al., RMP 75, 473 (preprint) | full_text | confirmed |
| C-012 | B. Wang et al., PRB 100, 205118 (preprint) | full_text | confirmed |

## Appendix C: Limits of this review

- Sources other than [29] were read as arXiv preprints; published versions were not opened. For [32] the APS accepted manuscript returned HTTP 403.
- The checklist cards' own benchmark sources are not relied on and were not verified.
- Plot values were read by eye from 300–600 dpi renders; no raw data are available.
- The surface-parity result was rechecked in verification but uses the parity table of another group's DFT, not the authors' calculation.
- Crystal thickness is not stated; the size estimate assumes 0.1 mm and is insensitive to it over many orders of magnitude.
- Calculations in the paper were not reproduced. References [56]–[58] and background references were not read.
