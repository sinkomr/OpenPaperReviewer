# Review of "Magneto-transport and electronic structure studies of ternary antimonides, LaTSb2 (T = Cu, Ag)"

| | |
|---|---|
| Paper | arXiv:2610.04290v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistivity, magnetoresistance (MR), XPS/UPS and DFT+U results on single crystals of LaAgSb2 (a charge-density-wave, CDW, metal) and LaCuSb2 (no CDW). The basic data hold: metallic resistivity, CDW anomalies in the Ag compound only, near-linear MR to 9 T with a direction dependence, and d bands that need to be pushed deeper than plain GGA puts them. The interpretive claims mostly do not. The link between the Sb square net and the CDW rests on a change of 0.009 in the area of one small fit component, with no uncertainty and an unsettled assignment. Several statements also disagree with the paper's own tables: most fitted line widths of the Ag compound narrow on cooling, not broaden; the La 3d changes ascribed to the CDW gap also occur in the compound without a CDW; and the A1-A2 splitting is larger, not smaller, for Ag. The most important reason for caution is that small fit-parameter differences are interpreted without uncertainties or a working control.

**In plain language.** The authors measured how two closely related metals conduct electricity and how their electrons respond to X-ray and ultraviolet light. The basic measurements look reasonable. The explanations of what the small temperature changes mean are not yet supported, and some sentences do not match the paper's own numbers.

## 2. What the paper establishes

- Both crystals are metallic, and only LaAgSb2 shows resistivity anomalies at the CDW transitions (A-02, A-03).
- Both show MR that is close to linear at high field and does not saturate up to 9 T; it is larger for B along c (B-01, B-02). Averaging over ±B removes Hall pickup (B-06).
- The transverse MR of LaAgSb2 does not obey Kohler's rule, as earlier work found (B-03).
- For LaAgSb2, DFT+U with SOC at U = 5 eV gives the two Ag 4d groups that are observed (Figs. 4(a), 4(d)).
- The XPS valence bands change little between 300 and 30 K (C-01). DFT+U with U = 5 eV places the main d-band features near the measured energies (C-02), with an orbital decomposition (C-05).
- The He II Sb 4d line of LaAgSb2 has more than one component, as reported before (E-01); the Sb 3d fit areas are close to a 1:1 site ratio (E-06).
- The fitted Sb 4d positions shift by 30-40 meV in LaCuSb2 and hardly at all in LaAgSb2 (F-05).
- The tabulation of all fit parameters at two temperatures is useful and made several of the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The Sb square net is not shown to be linked to the CDW (E-08)

The argument is that the area of the Sb 3d component A3, assigned to the square-net site Sb1, rises in LaAgSb2 and falls in LaCuSb2 on cooling. Table IV gives 0.114 → 0.123 and 0.105 → 0.100, about one point of the line area, with no uncertainty, no repeat cleave and no temperature near the transition. Component A1 changes by more (0.552 → 0.509) and is not discussed. A3 lies 1.0 eV above A1, far more than the site splitting calculated for Sb 4d, so its assignment is not fixed by theory. The spectra in Fig. 8(a′) overlay almost exactly. The cited HAXPES report, which the paper says sees intensity near A3 rise below the transition, could not be opened. **Resolution:** a temperature series through 160-210 K on more than one cleave, with constrained fits and uncertainties, showing an onset absent in LaCuSb2.

### 3.2 Major

#### I-2: The line-width statements do not match the tables (F-06, F-07)

The abstract says LaCuSb2 sharpens as expected while LaAgSb2 broadens anomalously. In LaAgSb2 only Ag 3d5/2 broadens (1.07 → 1.15 eV); Sb 3d (three components) and La 3d (five) narrow, and Sb 4d is unchanged or narrower (Tables III-VI). In LaCuSb2 the main La 3d and Cu 2p lines narrow and Sb 3d A1 is unchanged, but Sb 3d A3 and Sb 4d B1 broaden. The text (Sec. IV C) limits its statement to the most intense peak, says the Ag-compound width "remains almost the same", and Fig. 11(b) shows the Ag 3d profiles coinciding. **Resolution:** widths with uncertainties from repeated measurements; otherwise withdraw the contrast.

#### I-3: The inequivalent-site evidence is weaker than stated, and the three-peak model only partly matches DFT (E-02, E-03)

Two Sb sites are given by the crystal structure. The He II line and the calculated splitting are consistent with them for LaAgSb2. The Al Kα lines show no resolved structure, and their fits are not unique: at 300 K the third component B3 sits 1.09 eV (Ag) and 0.89 eV (Cu) above B1, where Fig. 7(a) gives about 0.46 and 0.33 eV, and in LaCuSb2 B1 and B2 are 0.10 eV apart with widths near 0.6 eV. **Resolution:** constrained versus free fits with residuals, and a photon-energy series.

#### I-4: The La 3d fit does not show two Sb sites (F-01)

The two shake-down components are attributed to the two Sb atoms, but their equal area is imposed, not measured, they are 2.3 eV apart, and no calculation or control ties them to the two sites. The Abstract and Sec. V cite La 3d as showing the inequivalent sites. **Resolution:** a final-state calculation, or a La compound with one ligand site fitted the same way.

#### I-5: "Non-Fermi-liquid" does not follow from n > 2 (A-05)

A Fermi liquid with phonons has a phonon term that falls as T^5 far below the Debye temperature and follows no single power law in the crossover [C-011], so exponents above 2 are expected. The data show only that ρ0 + AT² is not enough. The two exponents also appear to come from different fit windows (A-04). **Resolution:** include a Bloch-Grüneisen term and show n against the window.

#### I-6: The MR mechanisms and the CDW anomaly in MR are not established (B-05, B-07, B-08)

Δρ at 9 T rises smoothly on cooling with no point between 180 and 250 K (Fig. 3f), and the B∥c value at 250 K (about 0.22 µΩ cm) disagrees with Figs. 3(b′) and 2(a), which give about 0.54. No quantum-limit condition is evaluated. With the measured cone velocities of 5.7e5 and 8e5 m/s [C-003], the level spacing v_F(2eħB)^1/2 is 62-87 meV at 9 T, below the roughly 100 meV depth of that Dirac point, while the MR is already linear at a few tesla. This does not exclude smaller pockets: Wang and Petrovic point to very small ones in LaAgSb2 and propose the quantum limit as one of two explanations [C-006]; the paper evaluates neither for its samples. The larger MR of LaAgSb2 may largely reflect its lower residual resistivity (0.9 against 3.7 µΩ cm): at equal B/ρ0 the Ag/Cu ratio falls from about 11 to about 3. **Resolution:** Hall and oscillation data, and a comparison at matched scattering.

#### I-7: Strong correlation is not shown, nor a need for SOC in LaCuSb2 (C-03, C-04)

For LaAgSb2 the paper's case holds: U = 5 eV moves the d band to the measured energies, and with SOC it splits into the two observed groups (Fig. 4(d), against one broad block in Fig. 4(c)). For LaCuSb2, Figs. 4(e) and 4(f) at U = 5 eV are nearly the same, so SOC is not shown to be needed. Pushing filled d bands deeper with U corrects a level position and does not by itself show strong correlation; Cu is itself assigned 3d10. **Resolution:** simulated spectra with a metric for each case; a beyond-GGA method without U.

#### I-8: The decrease of spectral DOS below T_CDW needs confirmation (D-01)

There is one spectrum below the transition (140 K). Between the two spectra above it (260 and 220 K) the curves already differ by about half as much as 220 and 140 K do. No control compound, cycling or uncertainty is given. **Resolution:** a cycled temperature series on two cleaves, with LaCuSb2.

## 4. Minor and cosmetic points

- The space group is P4/nmm, not "P4/mmmm" (A-01).
- The two exponents need their fit windows (A-04). The preprint of [6] shows n ≈ 2.8 under pressure, with no ambient point (A-06).
- The linear-to-quadratic crossover starts well below T_CDW (B-04).
- The lower calculated He I component is about 0.3 eV from the data (C-06).
- A nesting inference cannot come from angle-integrated data (D-02).
- The La 3d main-peak and shake-up changes ascribed to CDW gapping in LaAgSb2 also occur in LaCuSb2 (main peak +0.016 and +0.009, shake-up −0.034 and −0.035; F-02). The paper offers the reading as a possibility.
- The screening explanation for the Sb2 binding energy is untested (E-04). Oxygen under the S feature is not measured (E-05).
- Table IV gives a larger A1-A2 separation for Ag (0.20 eV) than Cu (0.17 eV); the text says the reverse (E-07, Contradicted).
- The Cu-compound DOS explanation for La 3d gives the same changes the opposite cause (F-03). Cu 2p excludes Cu2+ but not metallic Cu (F-04). The CDW explanation of broadening has no support from the Sb or La widths (F-08).
- The HAXPES report could not be checked (G-03). The ARPES-DFT agreement for LaAgSb2 is in [22], not [23] (G-04). The absence of earlier core-level work on LaCuSb2 could not be verified (G-05). The benchmark value needs a full fitting recipe (G-06).
- Presentation: panels 3(f′), 7(c′), 7(d′) do not exist; Fig. 10 caption says Ag where Cu is meant; Table V labels differ from the text; the title of reference [5] says LaAgSb2 where the work is on LaCuSb2; "Sawani et al." uses a first name; cyclotron frequency is called electron speed (methods topic 6).

## 5. Concerns raised at intake

None: the run was automated and this is a standard review.

## 6. References

Supports: [5] (with a wrong title in the reference list), [21], [22], [24], [34]. Supports in part: [6], [23], [29], [32]. Could not access: [25] and [36]; the DOI lookup also reports a correction notice on [36], not opened.

## 7. Methods

Sound: ρ(T) and dρ/dT, ±B averaging, a full U scan with and without SOC, in situ cleaving, and tabulated fit parameters. Gaps: fit windows and phonons in the transport analysis; no Hall data; unbroadened DOS comparison judged by eye; one temperature below T_CDW in the near-E_F study; no uncertainties, residuals or line shapes in the core-level fits; no data deposit.

## 8. What would settle the open questions

1. Core-level temperature series through the CDW transitions on two or more cleaves, constrained fits with uncertainties, LaCuSb2 as control. This resolves the Critical finding (I-1) and also tests I-2 and the La 3d temperature reading (F-02). It is the smallest decisive set.
2. Cycled He I/He II near-E_F series on both compounds (I-8).
3. Hall and quantum-oscillation data on the same crystals; MR compared at matched scattering (I-6).
4. Resistivity fit with a phonon term and a window study (I-5).
5. Photon-energy-dependent Sb core levels (I-3), a La 3d final-state calculation (I-4) and simulated valence spectra (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: positive temperature coefficient | established |
| A-03: CDW signatures in Ag only | established |
| A-05: deviation from Fermi liquid | established in part |
| B-02: linear MR in both | established |
| B-03: single band insufficient | established |
| C-03: U with SOC required | established in part (shown for Ag; SOC not shown for Cu) |
| D-01: DOS decrease below T_CDW | established in part |
| E-03: inequivalent Sb sites in core levels | established in part |
| E-08: Sb square net linked to CDW | not established |
| F-06: Cu lines sharpen | established in part |
| F-07: Ag lines broaden anomalously | established in part |

For F-07 the part that stands is only the Ag 3d5/2 fit width.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Space group | 1 | Contradicted | Cosmetic | High |
| A-02 | Metallic temperature coefficient | 1 | Supported | none | High |
| A-03 | CDW anomalies in the Ag compound only | 1 | Supported | none | High |
| A-04 | Fitted exponents | 2 | Partially Supported | Minor | Medium |
| A-05 | Deviation from Fermi-liquid behaviour | 3 | Partially Supported | Major | High |
| A-06 | Agreement with pressure studies | 1 | Partially Supported | Minor | Medium |
| B-01 | Anisotropy and size of the MR | 2 | Supported | none | Medium |
| B-02 | Linear, non-saturating MR | 2 | Supported | none | High |
| B-03 | Kohler's rule | 2 | Supported | none | Medium |
| B-04 | Linear to quadratic with temperature | 2 | Partially Supported | Minor | Medium |
| B-05 | Anomalous MR increase below TCDW | 2 | Unsupported | Major | Medium |
| B-06 | Symmetrisation | 1 | Supported | none | High |
| B-07 | Quantum-limit origin of linear MR | 3 | Unsupported | Major | Medium |
| B-08 | Dirac bands and CDW acting together | 3 | Unsupported | Major | Medium |
| C-01 | Temperature dependence of the XPS valence band | 1 | Supported | none | Medium |
| C-02 | DFT+U reproduces the valence band | 2 | Supported | none | Medium |
| C-03 | U with SOC required | 2 | Partially Supported | Major | Medium |
| C-04 | Strong correlations | 3 | Unsupported | Major | Medium |
| C-05 | Orbital character of the Ag features | 1 | Supported | none | Medium |
| C-06 | He I splitting of A1 | 2 | Partially Supported | Minor | Medium |
| D-01 | DOS decrease below TCDW | 2 | Partially Supported | Major | Medium |
| D-02 | Nesting | 2 | Unsupported | Minor | Medium |
| E-01 | More than one Sb 4d component | 1 | Supported | none | Medium |
| E-02 | Three-component fit agrees with DFT | 2 | Partially Supported | Major | Medium |
| E-03 | Inequivalent Sb sites seen in core levels | 2 | Partially Supported | Major | Medium |
| E-04 | Why Sb2 is at lower binding energy | 2 | Partially Supported | Minor | Low |
| E-05 | S and S′ are not oxygen | 1 | Partially Supported | Minor | Medium |
| E-06 | Site area ratio | 2 | Supported | none | Medium |
| E-07 | A1-A2 separation, Ag vs Cu | 2 | Contradicted | Minor | High |
| E-08 | Sb square net and the CDW | 3 | Unsupported | Critical | Medium |
| F-01 | La 3d shake-down doublet from two Sb atoms | 2 | Unsupported | Major | Medium |
| F-02 | La 3d changes in LaAgSb2 ascribed to the CDW gap | 3 | Unsupported | Minor | High |
| F-03 | La 3d changes in LaCuSb2 ascribed to a DOS increase | 2 | Unsupported | Minor | Medium |
| F-04 | Cu valence | 1 | Partially Supported | Minor | Medium |
| F-05 | Sb 4d temperature shift | 1 | Supported | none | Low |
| F-06 | Cu follows thermal sharpening | 1 | Partially Supported | Major | Medium |
| F-07 | Ag shows anomalous broadening | 2 | Partially Supported | Major | High |
| F-08 | Broadening explained by CDW environments | 3 | Unsupported | Minor | Medium |
| G-01 | Superconductivity mechanisms from literature | 1 | Supported | none | High |
| G-02 | Sb 4d splitting in the literature | 1 | Supported | none | High |
| G-03 | HAXPES satellite in the literature | 1 | Cannot Evaluate | Minor | Low |
| G-04 | ARPES literature on the CDW | 1 | Partially Supported | Cosmetic | Medium |
| G-05 | No prior core-level study of LaCuSb2 | 1 | Cannot Evaluate | Minor | Low |
| G-06 | Core levels as a benchmark | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Akiba and Kobayashi 2023 [5] | full text (arXiv) | confirmed |
| C-002 | Akiba et al. 2022 [6] | full text (arXiv) | confirmed |
| C-003 | Shi et al. 2016 [21] | full text (arXiv) | confirmed |
| C-004 | Rosmus et al. 2022 [22] | full text (arXiv) | confirmed |
| C-005 | Rosmus et al. 2024 [23] | full text (arXiv) | confirmed |
| C-006 | Wang and Petrovic 2012 [29] | full text (arXiv) | confirmed |
| C-007 | Feng et al. 2019 [32] | full text (arXiv) | confirmed |
| C-008 | Chamorro et al. 2019 [24] | full text (arXiv) | confirmed |
| C-009 | Datta et al. 2022 [34] | full text (arXiv) | confirmed |
| C-010 | Chainani et al. 2025 [25] | none | unverified |
| C-011 | arXiv:2407.01664 (phonon resistivity) | full text (arXiv) | confirmed |
| C-012 | Ślebarski and Deniszczyk 2022 [36] | metadata | unverified |

## Appendix C: Limits of this review

- The HAXPES report [25] (network refused the host) and [36] (no open copy) were not read. Only the Cannot Evaluate verdict on G-03 turns on [25]; it also bears on the confidence in E-08.
- The other sources were read as arXiv preprints, not the published versions. A-06 rests on a preprint figure, and the B-07 estimate uses preprint cone values.
- Only passages relevant to each use were read in the sources.
- Plot readings carry the uncertainties given in the extraction. No raw data were available.
- Two statements from recollection of the field (self-interaction in filled d bands; Cu versus Cu2O binding energies) are unverified and are not the sole basis of any verdict.
- No person has checked this review.
