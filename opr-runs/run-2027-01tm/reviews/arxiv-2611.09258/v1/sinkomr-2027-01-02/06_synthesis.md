# Review of "Non-trivial topological spin-polarized surface states induced nonreciprocal transport in the hourglass semimetal"

| | |
|---|---|
| Paper | arXiv:2611.09258v1 |
| Notices on the paper | none found (arXiv listing; Crossref record of doi:10.15302/frontphys.2027.035202) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES, magnetotransport, Raman and DFT on Ta3GeTe6 and concludes that spin-polarized surface states, created by inversion breaking at the surface, drive a nonreciprocal transport signal in this hourglass semimetal. The bulk DFT band crossings, the calculated spin-split surface states, the anisotropy seen in ARPES and Raman, the hole-like Hall sign and a field-odd second-harmonic voltage are shown. The central attribution is not: no measurement isolates a surface contribution or excludes thermal and geometric signals, and the model offered in support predicts no effect for the field direction labelled on the data (F-05, E-03). The hourglass dispersion and the Rashba pair are not established by the ARPES data (B-01, B-02), and several transport quantities disagree with one another by factors from 2 to 1000.

**In plain language.** The study says electrons in a thin flake of this crystal move more easily one way than the other in a magnetic field, and that the crystal's surface is the reason. There is a signal of the right general kind, but the tests that would show it comes from the surface, and not from heating or the sample's shape, were not done. Several plotted numbers do not agree with each other and should be checked before the sizes of any effects are trusted.

## 2. What the paper establishes

- The crystals have a composition close to 3:1:6 (A-01).
- ARPES maps show an anisotropic Fermi surface (B-04), and dispersing bands with crossing-like features consistent with earlier nodal-line work (narrower form of B-05 and B-08).
- The 22 nm flake is metallic (C-01), with a positive, hole-like Hall slope (C-05).
- The angular signal persists, decreasing, up to 50 K (D-04).
- A second-harmonic longitudinal voltage reverses with in-plane field (narrower form of D-01 and D-08).
- Raman modes show two- and four-fold polarization dependence (E-04).
- DFT gives bulk crossings near the Fermi level as expected for this family (F-01) and spin-split surface states (F-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The surface mechanism is not demonstrated (F-05, D-09)

The title claim joins a calculation (spin-split surface states) to a measurement (a field-odd signal) without a test that links them. The bulk is centrosymmetric and metallic. Opposite faces of a 22 nm flake carry opposite polar vectors, so their contributions cancel unless the faces differ, and the bulk shunts current; neither is discussed. No thickness, gate or substrate dependence, no estimate of the expected coefficient and no thermal control are reported. A Nernst voltage from Joule heating and a vertical temperature gradient has the same I², B and angle dependence as the second-harmonic signal [C-008]. A surface origin remains a reasonable hypothesis. Resolve with a thickness or gate series of the coefficient and a measured thermal background.

#### I-2: No hourglass is resolved in the ARPES data (B-01)

No cut, fit or overlay shows the split partner bands and neck that define an hourglass [C-002]. The comparison study on Ta3SiTe6 used a splitting near E_F as its support [C-003]. Prior theory makes the hourglass likely in this compound, but the abstract says ARPES confirms it. Resolve with high-resolution cuts along S–R and an overlaid calculation.

#### I-3: The two bands labelled as a Rashba pair are not one (B-02, B-03)

In Fig. 1g the α and β guides are both centred at Γ with minima near −0.15 and −0.20 eV. A Rashba coupling is odd in momentum [C-001], so the two branches must meet at k = 0. No spin-resolved data are taken, so the statement that these measured bands are spin-polarized has no experimental support; the calculation cannot supply it [C-007 shows the direct test in the sister compounds].

### 3.2 Major

#### I-4: The toy model agrees only qualitatively, and not in the labelled geometry (E-03)

Eq. (3) is R0[1 + χ p·(B×I) + αB²]. Figs. 2d,e are labelled H ⊥ ab, field along c, and the (001) surface polar vector p is along c. B×I is then perpendicular to p, so the χ term is zero. The text on p. 10 says instead the field was perpendicular to the c-axis, and p. 15 describes an in-plane field normal to the current; in that geometry the equation permits a field-odd term of the kind in Fig. 3e. That narrower statement stands. Fig. 2f has no stated coefficients and no data on its axes, so “quantitatively” and “excellent agreement” have nothing behind them. Resolve by stating the geometry and fitting Eq. (3) with its coefficients.

#### I-5: The evidence for direction-dependent magnetoresistance is inconsistent (D-01, D-02, D-03)

Fig. 2e is described as ±1 mA AC first-harmonic data, obtained by shifting the lock-in phase by 180°. A sinusoidal current has no polarity to select, and a current-linear resistance appears at the second harmonic. Fig. 2d, in the same labelled geometry with DC, shows no field-odd term. The traces in Fig. 2e differ by about 0.8 % at 9 T, while Fig. S6f gives ΔMR of about 0.0008 %. What survives is the field reversal of the second-harmonic signal in Fig. 3e. Resolve with raw lock-in data, a description of how each trace was obtained, and R_2ω against I and B.

#### I-6: The DC angle scans do not show unidirectional magnetoresistance (D-06, D-07)

A unidirectional term is proportional to I·B. In Fig. 3d the modulation stays near −5.5 % at 0.5 mA, does not grow monotonically, and differs about twofold from Fig. 3c at the same 9 T, 5 K and 3 mA. From Fig. 3e one expects of order 1 % at 3 mA, against 6–8 % plotted. A Hall voltage from sample tilt would be odd in B, sinusoidal and current-independent. Resolve with ±I scans and a tilt calibration.

#### I-7: Transport numbers are mutually inconsistent (C-06, C-07; also C-02, C-03)

The quoted 1.27 and 0.45 mΩ give 2.82, not 2.903, and Fig. 2c reads 0.515 at 2 K. Resistances of this size for a 22 nm flake imply a resistivity hundreds of times below copper at room temperature (geometry assumed). Fig. 2c implies about 5–6 % MR at 3 T where Fig. S6a shows under 1 %. The two-band parameters, put back into the two-band model, give about 190 % MR and a Hall signal about 200 times too small at 9 T and 2 K. The net hole density from the Hall slope is about 3.7×10¹⁹ cm⁻³, far below the quoted 9×10²¹ cm⁻³. Resolve with raw V/I data, device dimensions and a joint refit.

#### I-8: Non-saturating magnetoresistance is not a sign of topology here (C-04)

A few-per-cent, near-B² magnetoresistance is ordinary low-field behaviour. The work cited for the opposite statement explains its own non-saturating magnetoresistance with a semiclassical two-band model [C-005].

#### I-9: Nodal lines and topology are not established by these spectra (B-05, B-06, B-07, B-08)

A crossing-like feature is visible, but no series along a path shows a line, the cut labels put Γ and R (different kz) in one spectrum, and photon-energy intensity variation says nothing about topology. Nodal lines in this compound have been reported before [C-004], which supports a narrower statement. Fig. S4 cannot be used as evidence:

![Figure S4 of the paper: panel a peaks at the Fermi level, panel b peaks at -0.8 eV](figures/figS4.png)

*Panel a is brightest at 0 eV and empty below about −0.5 eV; panel b is zero at 0 eV and largest at −0.8 eV. From Fig. S4 of Muhammad et al., arXiv:2611.09258v1; cropped from the page, part of the caption visible.*

#### I-10: Raman data are not linked to resistance (E-05)

Room-temperature Raman on bulk crystals shows an anisotropic lattice. No resistance anisotropy or phonon scattering is measured, and the modes analysed are not populated at the transport temperatures.

#### I-11: Surface topology and theory–experiment agreement are asserted (F-02, F-04)

Fig. 4g shows surface-weighted features without an invariant or identification, and no calculated band is overlaid on any spectrum.


## 4. Minor and cosmetic points

- A-02: the plotted XRD positions, about 13.0°, 24.1°, 36.9° and 53.1°, do not have sin θ in the ratio 1:2:3:4 that (020)–(080) require. The composition (Fig. S1d) still identifies the crystals. Resolve with the raw diffractogram.
- C-02: 1.27 and 0.45 mΩ give 2.82, not 2.903, and Fig. 2c reads 0.515 at 2 K; the units need checking. The metallic behaviour stands.
- C-03: the MR is positive and unsaturated, but its size differs between Fig. 2c and Figs. 2d and S6a.
- G-01: spin-resolved ARPES had already shown spin-polarized surface states in Nb3XTe6, in a paper this one cites as ref. 17 [C-007]. The narrower gap stated next on p. 4, transport in relation to these states, is untouched.
- A-03: the STEM image alone does not show the zigzag chains or their cause.
- A-04: the stacking axis is b in the text and c in Fig. S2b and the transport geometry.
- C-08: the printed σxy formula has the same sign for electrons and holes.
- D-05: a sin θ dependence is one-fold, not two-fold.
- D-08: the parity in I of R_2ω follows from the sign convention for an AC amplitude.
- E-01: Eq. (1) is attributed to a magnetic-anisotropy paper [C-010]; the relevant source [C-012] is only in the SI list.
- E-02: χ ∝ Ps·αR is asserted.
- G-02: “premier platform” without a quantified, compared coefficient.
- The R_2ω formula is cited to a quantum-ring ground-state calculation [C-011].
- Text refers to Fig. 1(e) for the nonreciprocal MR (Fig. 2e), Fig. S5(f) for S6(f), and S6(b–i) for S7(b–i); “Ta3GeTe2” appears twice; panel 3f is labelled “T = 8T”; tick labels are misprinted in Figs. 3c, S6a and S6b; the CVT mass is given as 2 mg.

## 5. Concerns raised at intake

None: standard review (the run was automated and the intake question could not be asked).

## 6. References

Ref. 19 supports its use, and ref. 28 does on its abstract (its author name is given in the wrong order). Ref. 29 does not support the sentence it is cited for. Refs. 32 and 35, read as abstracts, are on unrelated subjects. Ref. 1's printed title differs from the title of its DOI record, and ref. 15 has a web address in place of a title. No retraction or correction notice was found among the references looked up.

## 7. Methods

Sound: EDS composition; the use of second-harmonic detection and field reversal; DFT bulk bands and surface spin splitting; declaring a data deposit. Gaps: no thermal, tilt or contact controls; one device; no kz, fit or overlay analysis in ARPES; a two-band fit that does not reproduce the data; inconsistent scales across transport figures; XRD indexing.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical findings.

1. R_2ω against current, field and angle on several flakes of different thickness (or under gating), with a thermal background measured or modelled (F-05).
2. ARPES cuts along S–R with MDC/EDC fits, kz assignment, overlaid DFT and spin resolution (B-01, B-02).
3. A stated field geometry and a fit of Eq. (3), with coefficients and uncertainties (E-03).
4. Raw transport files, device dimensions, lock-in settings, and a joint ρxx–ρxy refit.
5. ±I angle scans with tilt calibration.
6. Raw XRD with refinement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: ARPES confirms hourglass dispersions | not established |
| B-02: Rashba-split pair in ARPES | contradicted |
| B-08: non-trivial topological semimetal proved by ARPES | established in part |
| C-06: high hole carrier concentration | established in part |
| D-01: nonreciprocal transport observed | established in part |
| E-03: toy model agrees quantitatively | established in part |
| F-01: bulk Dirac-like and hourglass crossings in DFT | established |
| F-03: spin-split surface states in DFT | established |
| F-05: surface inversion breaking drives the transport | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition and crystal growth | 1 | Supported | none | High |
| A-02 | XRD indexing and phase purity | 1 | Partially Supported | Minor | Medium |
| A-03 | Structure imaged by STEM | 1 | Partially Supported | Minor | Medium |
| A-04 | Lattice axes | 1 | Partially Supported | Minor | High |
| B-01 | Hourglass dispersion confirmed by ARPES | 2 | Unsupported | Critical | Medium |
| B-02 | Rashba-split pair in ARPES | 2 | Contradicted | Critical | High |
| B-03 | Measured bands are spin-polarized | 2 | Unsupported | Major | High |
| B-04 | Anisotropic Fermi surface | 1 | Supported | none | High |
| B-05 | Nodal lines revealed by the R-point cuts | 2 | Partially Supported | Major | Medium |
| B-06 | Nodal-line analysis of Fig. S4 | 2 | Contradicted | Major | High |
| B-07 | kz maps and topology | 2 | Unsupported | Major | High |
| B-08 | Non-trivial topological semimetal proved by ARPES | 2 | Partially Supported | Major | Medium |
| C-01 | Metallic temperature dependence | 1 | Supported | none | High |
| C-02 | Resistance values and residual ratio | 1 | Contradicted | Minor | High |
| C-03 | Magnetoresistance size and shape | 1 | Partially Supported | Minor | High |
| C-04 | Non-saturating MR as a sign of topology | 2 | Contradicted | Major | High |
| C-05 | Hole-type Hall response | 1 | Supported | none | High |
| C-06 | High hole carrier concentration | 1 | Partially Supported | Major | High |
| C-07 | Two-band densities and mobilities | 2 | Contradicted | Major | High |
| C-08 | Two-band formula | 1 | Partially Supported | Minor | High |
| D-01 | Nonreciprocal transport observed | 2 | Partially Supported | Major | Medium |
| D-02 | ±1 mA AC magnetoresistance splitting | 2 | Contradicted | Major | High |
| D-03 | ΔMR linear in field | 2 | Partially Supported | Major | High |
| D-04 | Temperature dependence of the angular signal | 1 | Supported | none | Medium |
| D-05 | Two-fold anisotropy | 1 | Contradicted | Minor | High |
| D-06 | Sign reversal with field shows unidirectional MR | 2 | Unsupported | Major | High |
| D-07 | Monotonic current dependence | 1 | Contradicted | Major | High |
| D-08 | Parity of the second-harmonic resistance | 2 | Partially Supported | Minor | High |
| D-09 | Signal as a signature of spin–orbit and Rashba physics | 3 | Unsupported | Major | High |
| E-01 | Toy model from Onsager relations | 1 | Partially Supported | Minor | High |
| E-02 | Coefficient scales with spin polarization and Rashba strength | 2 | Unsupported | Minor | Medium |
| E-03 | Quantitative agreement of the toy model | 2 | Partially Supported | Major | Medium |
| E-04 | Anisotropic Raman modes | 1 | Supported | none | High |
| E-05 | Phonons establish symmetry-dependent resistance | 2 | Unsupported | Major | High |
| F-01 | Bulk band crossings in DFT | 1 | Supported | none | Medium |
| F-02 | Topologically non-trivial surface states | 2 | Partially Supported | Major | Medium |
| F-03 | Spin-split surface states in DFT | 1 | Supported | none | Medium |
| F-04 | DFT endorses ARPES | 2 | Unsupported | Major | High |
| F-05 | Surface symmetry breaking drives the nonreciprocal transport | 3 | Unsupported | Critical | High |
| G-01 | Surface spin–momentum locking unexplored in the family | 2 | Contradicted | Minor | High |
| G-02 | Premier platform for devices | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Manchon, H. C. Koo, J. Nitta, S. M. Frolov, R. A. Duine, New perspectives for Rashba spin-orbit coupling, Nat. Mater. 14, 871 (2015) | full_text | confirmed |
| C-002 | S. Li, Y. Liu, S.-S. Wang, Z.-M. Yu, S. Guan, X.-L. Sheng, Y. Yao, S. A. Yang, Nonsymmorphic-symmetry-protected hourglass Dirac loop, nodal line, and Dirac point in bulk and monolayer X3SiTe6 (X = Ta, Nb), Phys. Rev. B 97, 045131 (2018) | full_text | confirmed |
| C-003 | T. Sato et al., Observation of band crossings protected by nonsymmorphic symmetry in the layered ternary telluride Ta3SiTe6, Phys. Rev. B 98, 121111 (2018) | full_text | confirmed |
| C-004 | X. Ma et al., Nonsymmorphic symmetry protected nodal lines in layered topological semimetal Ta3GeTe6, Appl. Phys. Lett. 124, 151101 (2024) | abstract | confirmed |
| C-005 | R. Singha, A. Pariari, B. Satpati, P. Mandal, Magnetotransport properties and evidence of a topological insulating state in LaSbTe, Phys. Rev. B 96, 245138 (2017) | full_text | confirmed |
| C-007 | Q. Wan et al., Inherited weak topological insulator signatures in the topological hourglass semimetal Nb3XTe6 (X = Si, Ge), Phys. Rev. B 103, 165107 (2021) | full_text | confirmed |
| C-008 | C. O. Avci, J. Mendil, G. S. D. Beach, P. Gambardella, Origins of the unidirectional spin Hall magnetoresistance in metallic bilayers, arXiv:1806.05305 (2018) | full_text | confirmed |
| C-009 | P. He et al., Nonlinear magnetotransport shaped by Fermi surface topology and convexity, Nat. Commun. 10, 1290 (2019) | full_text | confirmed |
| C-010 | L. Wang et al., High voltage-controlled magnetic anisotropy and interface magnetoelectric effect in sputtered multilayers annealed at high temperatures, Sci. China Phys. Mech. Astron. 63, 277512 (2020) | abstract | confirmed |
| C-011 | Eerdunchaolu et al., Influence of Rashba SOI and polaronic effects on the ground-state energy of electrons in semiconductor quantum rings, Chin. Phys. Lett. 27, 017201 (2010) | abstract | confirmed |
| C-012 | G. L. J. A. Rikken, P. Wyder, Magnetoelectric anisotropy in diffusive transport, Phys. Rev. Lett. 94, 016601 (2005) | abstract | confirmed |

## Appendix C: Limits of this review

- Citation verification is marked all (every source was opened), but four sources (C-004, C-010, C-011, C-012) were read as abstracts only, after OpenAlex and arXiv title searches found no open copy. C-001–C-003, C-005, C-007 and C-009 were read as arXiv versions.
- Most of the paper's references were checked for record only, not for content.
- The published journal version was not opened (publisher host not reachable) or compared with v1.
- The data deposit (doi:10.58132/6XKAS5) was not inspected: its host is not allowed in the review environment.
- Values read from plots carry the reading uncertainties given; device dimensions are not stated, so the resistivity estimate uses an assumed w/L of 0.3–3.
- The copper resistivity used for scale is a textbook value that was not re-opened.
- One search found no earlier transport study of Ta3GeTe6; this is not proof that none exists.
