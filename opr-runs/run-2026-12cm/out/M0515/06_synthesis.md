# Review of "High Entropy Oxides as Room Temperature Anderson Insulators with Colossal Soft Gaps"

| | |
|---|---|
| Paper | arXiv:2611.18433v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that replacing Mn in La0.7Sr0.3MnO3 with Cr, Fe, Co and Ni turns a ferromagnetic metal into an insulator, and argues that this is an interacting Anderson insulator, native to the high-entropy lattice, up to 500 K. The evolution with composition is real in the data: resistivity rises by many orders of magnitude, ferromagnetism fades, ARPES quasiparticles broaden up to x = 0.2 and are gone at x = 0.8, and the x = 0.8 film follows exp[(T0/T)^(1/2)] to about 570 K. The mechanism is not established. The fitted T^(-1/2) slope implies a localization length of 1.8 Å, below the unit cell; the supplement shows exponent 0.75, not 1/2, for x = 0.4 at high temperature; the soft-gap fit has no background model or control; and oxygen vacancies and inhomogeneity are not excluded at the compositions that carry the claim.

**In plain language.** Mixing five metals into this oxide clearly makes it conduct much worse. The paper says the reason is a specific quantum effect of disorder. The measurements are compatible with that idea but do not show it is the cause, and some statements go further than the paper's own figures.

## 2. What the paper establishes

- Thin films with all five transition metals intermixed, with no grain boundaries or dislocations in the imaged cross-sections (A-01, A-02, A-04). Cross-sectional microscopy on films of the measured thickness, with surface segregation reported, is a sound part of the work.
- The T1 transition falls and a low-temperature upturn appears with x (B-01, B-02); x ≥ 0.2 films are far more resistive than the Mn, Co or Ni end members (E-06).
- Within the plotted windows the reduced activation energy gives p between 0.45 and 0.55 (B-04), and x = 0.8 keeps p near 1/2 to the highest temperature (B-07).
- LSMO magnetoresistance behaves as expected, MR grows with x, and ferromagnetism collapses (C-01, C-02, C-04).
- The four hole-pocket pattern persists to x = 0.2 and is lost at x = 0.8, with quasiparticle features broadening along the way (D-01, D-02, D-05).
- T1 and T2 approach each other near x = 0.3 (E-02).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every narrower form.

### 3.2 Major

#### I-1: The Efros–Shklovskii parameters are not physically established (B-08, B-09, B-11, B-12)

The slope for x = 0.8 gives T_ES = 52,258 K, which with the assumed ε = 5 gives ξ = 2.8 e²/(4πε0 ε k_B T_ES) = 1.8 Å (Table S3.2; recomputed). That is less than half the 3.85 Å cell; ξ reaches the cell size only if ε ≤ 2.3, and a larger ε makes it smaller. The 1.6 eV "Coulomb interaction" is the same slope divided by 2.8, and exceeds the e_g widths the paper reports. The cited overlap correction addresses T comparable to T_ES, not this limit [C-005, abstract; C-003]. The agreement of ξ with the compositional disorder length is shown for x = 0.4 and 0.8 only; x = 0.2 and 0.3 give 793 and 45 Å. The measured slope stands; reading it as a gap and a length does not, as written. An independent ξ and gap on the same film would resolve it.

#### I-2: Exponent 1/2 up to 500 K does not hold for x = 0.4 (B-06)

Fig. S3.1c gives p = 0.75±0.006 for x = 0.4 at high temperature, while the main text calls the deviation small and Fig. S3.1d fits one T^(-1/2) law from 75 to 500 K. The statement holds for x = 0.8 (B-07). Refitting x = 0.4 in separate windows, and restating its T_ES, would resolve it.

#### I-3: The mechanism, and its native origin, are not discriminated from alternatives (B-05, E-01, E-03)

p ≈ 1/2 also arises from percolative or granular-like tunnelling, which the paper says it cannot rule out below x = 0.30. Mott or charge-transfer localization and polaron trapping are not tested at x = 0.8; in model calculations Mott and Anderson insulators connect continuously [C-008]. Against oxygen vacancies the paper offers oxygen-rich growth, annealing, Mn 2p XPS at three compositions and hole counting up to x = 0.2; nothing quantifies oxygen or Co/Ni valence at x ≥ 0.4, and in another high-entropy oxide vacancies produce an insulator attributed to Mott–Anderson localization [C-009, preprint]. A field or doping study across x = 0.3–0.8 and x = 0.8 films annealed at varied oxygen activity would test this.

#### I-4: The soft Coulomb gap is not identified spectroscopically (D-10, D-11)

One integrated spectrum at 200 K is fitted. The fitted exponent runs from about 2.3 to 1.9 with fit range (Fig. S6.4; 2.3±0.1 over the claimed 350 meV), no background model or resolution convolution is given, and the same fit is not applied to the other compositions, whose spectra also fall toward E_F. Suppressed weight at x = 0.8 and broadening up to x = 0.2 are shown; a Coulomb-gap form is not. The identical fit on x = 0, with temperature and flux dependence on x = 0.8, would settle it.

#### I-5: Preserved band structure is shown only up to x = 0.2 (D-03, D-04)

The results say the deep bands at x = 0.8 keep dispersion like LSMO. In Fig. S6.1 the x = 0.8 carpet shows horizontal bands without visible momentum dependence, and its constant-energy map lacks the pattern seen at x ≤ 0.2. Resolved x = 0.8 momentum cuts would be needed. ARPES probes about 1 nm, so a disordered or segregated surface could produce this.

#### I-6: The Ioffe–Regel limit is not measured at x = 0.80 (D-09)

The abstract ties x = 0.80 to the limit, but k_F ℓ exists only for x = 0, 0.1, 0.2 (Table S6.2), where it reaches 1.25±0.44.

#### I-7: The class-wide statement rests on one series and an unmeasured potential (F-01)

No site-potential spread is measured or computed. The assumed 1–2 eV over a 1.0–1.2 eV bandwidth gives 0.8–2, which need not exceed the criterion of 1.5. Of the two works cited for the criterion, one treats no disorder [C-007, preprint]; the other gives a critical disorder for a non-interacting model [C-006, abstract].

## 4. Minor and cosmetic points

- Strain of the ~9 nm films is inferred from 50 nm films; Fig. S2.1c shows no resolved film peak (A-03).
- The x = 0 high-temperature exponent comes from a line that does not follow the curved data (B-03).
- The "~7,000 K" benchmark for the 7.5× record cannot be checked: the value near it in Ref. 37 is assigned there to Mott hopping [C-004, preprint], and Ref. 36 was read only as an abstract [C-010] (B-10).
- For x = 0.2 the hop length is below ξ with the standard expression (B-13).
- T2 from MR and transport differ by 25–45 K (C-03).
- M(H) loops cannot show isolated frustrated clusters (C-05).
- Bandwidth changes are within error bars (D-06).
- p_net in Table S6.1 subtracts 0.05, while a 0.2 Å⁻¹ sphere holds about 0.008 per cell (D-07).
- The x = 0.2 ARPES k_F ℓ implies a few mΩ·cm; the film has 0.6 Ω·cm (D-08).
- Mn valence fractions are not tabulated (E-04); no hysteresis data are shown (E-05).
- The forecast for other oxides and the capacitor proposal are hypotheses (F-02, F-03).

## 5. Concerns raised at intake

None (standard review).

## 6. References

Supporting their use: Refs. 11, 16, 26, 28, 54. In part: 40, 41. Not supporting: 37 (the value near 7,000 K is rejected as ES by its authors; preprint read; Ref. 36, cited with it, could not be judged), 56 (no disorder treatment; preprint read). Could not be judged: 8, 32, 36, 38, 39, 57. Ref. 32 was not reached at all, and the paper's muon statement is unverified here.

## 7. Methods

The Zabrodskii analysis and the composition series with an LSMO control are sound starting points (Topics 1, 5). Gaps: fit windows and realistic errors in the hopping analysis; no background or control in the gap fit; no in-plane lattice, composition or oxygen measurement of the thin films; probes taken on different stacks and thicknesses that disagree numerically at x = 0.2; no replicate count or data statement.

## 8. What would settle the open questions

Smallest set for the main issues: items 1–3.

1. Field, doping or thickness study at x = 0.3–0.8 that tests for a mobility edge, with an independent ξ.
2. x = 0.8 films annealed at varied oxygen activity, with XAS on all cations and O.
3. Temperature- and flux-dependent ARPES on x = 0.8 and x = 0.3–0.4, with the same fit applied to x = 0 and momentum cuts of the deep bands.
4. Separate-window refits of x = 0.4 and x = 0, with tabulated windows and ε-range errors.
5. Transport on the ARPES stack geometry, reciprocal-space maps and measured composition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: interacting Anderson insulator up to 500 K | established in part |
| D-09: mean free path driven to Ioffe–Regel limit at x = 0.80 | established in part |
| D-11: ARPES localization and soft gap | established in part |
| D-04: band structure and symmetry preserved | established in part |
| B-08: ES-VRH with T_ES > 50,000 K | established in part |
| B-09: interaction strengths to 1.6 eV | established in part |
| E-03: native, not defect-driven | established in part |
| F-01: HEOs naturally meet the Anderson criterion | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cation intermixing | 1 | Supported |  | High |
| A-02 | No extended defects imaged | 1 | Supported |  | Medium |
| A-03 | Strain of the thin films | 1 | Partially Supported | Minor | Medium |
| A-04 | Calculated disorder spacing | 1 | Supported |  | High |
| B-01 | T1 falls with substitution | 1 | Supported |  | High |
| B-02 | New low-temperature upturn | 2 | Supported |  | High |
| B-03 | High-temperature exponents | 1 | Partially Supported | Minor | High |
| B-04 | Low-temperature exponents | 2 | Supported |  | Medium |
| B-05 | p = 1/2 as a hallmark | 3 | Partially Supported | Major | Medium |
| B-06 | p ≈ 1/2 to 500 K for x ≥ 0.40 | 2 | Contradicted | Major | High |
| B-07 | x = 0.8 keeps p ≈ 1/2 | 2 | Supported |  | High |
| B-08 | Colossal T_ES | 3 | Partially Supported | Major | Medium |
| B-09 | Coulomb energy 1.6 eV | 3 | Partially Supported | Major | Medium |
| B-10 | 7.5 times higher than earlier values | 2 | Cannot Evaluate | Minor | Low |
| B-11 | ξ_loc agrees with disorder length | 2 | Partially Supported | Major | Medium |
| B-12 | Unit-cell localization and ES validity | 2 | Unsupported | Major | Medium |
| B-13 | x = 0.2 hop-length criterion | 1 | Partially Supported | Minor | Medium |
| C-01 | LSMO magnetoresistance | 1 | Supported |  | High |
| C-02 | MR grows with substitution | 1 | Supported |  | High |
| C-03 | Transport and MR temperatures | 2 | Partially Supported | Minor | High |
| C-04 | Ferromagnetism collapses | 1 | Supported |  | High |
| C-05 | Embedded frustrated clusters | 2 | Unsupported | Minor | Medium |
| D-01 | Pockets conserved to x = 0.2 | 2 | Supported |  | Medium |
| D-02 | x = 0.8 Fermi surface lost | 1 | Supported |  | High |
| D-03 | Deep bands dispersive at x = 0.8 | 2 | Contradicted | Major | Medium |
| D-04 | Band structure preserved | 2 | Partially Supported | Major | Medium |
| D-05 | Spectral weight grows diffuse | 2 | Supported |  | Medium |
| D-06 | Bandwidth reduction | 2 | Unsupported | Minor | High |
| D-07 | Doping unchanged | 2 | Partially Supported | Minor | Medium |
| D-08 | Approach to Ioffe–Regel limit | 2 | Partially Supported | Minor | Medium |
| D-09 | Mean free path at x = 0.80 | 3 | Partially Supported | Major | Medium |
| D-10 | Quadratic soft gap of 350 meV | 3 | Unsupported | Major | Medium |
| D-11 | ARPES localization and soft gap | 2 | Partially Supported | Major | Medium |
| E-01 | Anderson insulator to 500 K | 3 | Partially Supported | Major | Medium |
| E-02 | Critical point near x = 0.30 | 2 | Supported |  | Medium |
| E-03 | Native, not defect-driven | 3 | Partially Supported | Major | Medium |
| E-04 | Mn valence stable | 2 | Partially Supported | Minor | Medium |
| E-05 | No hysteresis from phase separation | 1 | Unsupported | Minor | High |
| E-06 | Not a rule of mixtures | 1 | Supported |  | Medium |
| F-01 | HEOs meet Anderson criterion | 3 | Partially Supported | Major | Medium |
| F-02 | Forecast for HEOs generally | 3 | Unsupported | Minor | High |
| F-03 | Breakdown suppression in capacitors | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hussey et al. 2004 (arXiv) | full_text | confirmed |
| C-002 | Lev et al. 2015 (arXiv) | full_text | confirmed |
| C-003 | Shklovskii 2024 (arXiv) | full_text | confirmed |
| C-004 | Lu et al. 2014 (arXiv) | full_text | confirmed |
| C-005 | Rodríguez et al. 2007 | abstract | confirmed |
| C-006 | MacKinnon and Kramer 1981 | abstract | confirmed |
| C-007 | Byczuk et al. 2012 (arXiv) | full_text | confirmed |
| C-008 | Byczuk et al. 2005 (arXiv) | full_text | confirmed |
| C-009 | Joshi et al. 2026 (arXiv) | full_text | confirmed |
| C-010 | Consiglio et al. 2024 | abstract | confirmed |
| C-011 | Mazza et al. 2021 | abstract | confirmed |
| C-012 | Shukla et al. 2014 | abstract | confirmed |
| C-013 | Przybytek et al. 2016 | abstract | confirmed |
| C-014 | Miertschin et al. 2026 | none | unverified |
| C-015 | Efros and Shklovskii 1975 | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. 32 was not reached (network policy, no matching Crossref record); C-05 does not rest on it.
- Ref. 36 full text was not reached (open copies refused by the network policy; allowing clok.uclan.ac.uk or knowledge.lancashire.ac.uk would let it be read), so B-10 is Cannot Evaluate; several references were read as abstracts or preprints. Findings on Refs. 37 and 56 rest on preprints.
- Ad hoc checklist items on ARPES, XPS and exponent discrimination are unverified judgement.
- No raw data are available. Values read from figures carry reading uncertainty (about ±10 K for transition temperatures, ±0.05 for plotted exponents of the gap fit).
- Supplementary text was supplied inside the PDF.
