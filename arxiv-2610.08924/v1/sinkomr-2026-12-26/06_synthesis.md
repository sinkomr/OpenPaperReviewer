# Review of "Superconducting edge contact to a buried Ge quantum well"

| | |
|---|---|
| Paper | arXiv:2610.08924v1 |
| Notices on the paper | none found on the arXiv listing (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper contacts a Ge quantum well 70 nm below the surface through a dry- then wet-etched sidewall with evaporated Al, and reports Josephson junctions, quantum point contacts (QPCs), superconducting QPCs and field-dependence data. The central result holds: most devices have high contact quality, QPC first plateaus reach 1.75–1.95 × 2e²/h in most devices, junction scaling is ballistic, and a deeper etch raises the out-of-plane field scale by more than ten. Several statements are stronger than, or disagree with, the paper's own figures and table. The most important: two measured junctions of one chip have excess-current transparencies of 0.83 and 0.63 while the excess-current product is said to show no length dependence; one QPC said to follow the Beenakker prediction lies about 40% below it with the normal-state conductance the paper plots; and the "quantized supercurrent" is a step-like, uneven current, shown for one device after light-bulb illumination without the main text saying so.

**In plain language.** The researchers connected a superconductor to a buried electron-conducting layer from the side. The measurements show that the connection is mostly very good. Some statements are more sweeping or more precise than the data allow, and a few quoted numbers do not match the paper's own table and figures.

## 2. What the paper establishes

- An Al edge contact reaches the buried well with intact Ge lattice in the imaged lamella (A-02), and supercurrent does not require the oxide-deposition anneal (A-06, on a separate wafer).
- Josephson junctions carry supercurrent over L = 0.08–5.35 µm with ballistic scaling (B-15); Rn·W lies between the T = 0.8 and T = 1 lines for most devices (B-13); most excess-current transparencies are at or above 0.95 within the OTBK model (B-11); the Al gap is about 186–189 µeV (B-09); IswRn reaches 230 µV (B-04).
- QPCs show normal-state plateaus (C-01, D-01) and strong Andreev enhancement, above 1.7 × 2e²/h in 12 of 15 devices, removed by magnetic field (C-02, C-03, C-04, C-09, C-10, C-12).
- Switching-current rises line up with mode openings (D-03), and the paper's hedged account of their small size is reasonable (D-07).
- Field resilience is strongly anisotropic and changes with the etch, more than tenfold for Bz (E-01, E-03, E-04, E-05, E-07).
- As a demonstration at one depth, dry plus wet etching works across many devices (F-01). The velocity-mismatch estimate recomputes (F-02).
- Good practice visible in the paper: a full device table including failures, two or three independent transparency routes, matched-gate-voltage GS/GN measurement with a field-on control, and supplementary figures that show unfavourable data (Al defects, cooldown dependence).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Transparency is not uniformly near unity and not length-independent (B-10, B-14)

In Table S1 the QT2 TR junctions with L = 0.59, 0.89, 1.9 and 3.94 µm give IexcRn = 432, 364, 261 and 128 µV (T = 0.96, 0.92, 0.83, 0.63): a monotonic fall that the text does not discuss when it says IexcRn shows no systematic dependence on L. The other chip shows no trend. Of the 14 plotted junctions, 12 have T ≥ 0.92, so the abstract's "consistently exhibit near-unity interface transparency" holds for most, not all. The Rn·W route gives 0.8–1, and 11 of 31 measured non-split-gate junctions did not work (reviewer's count). What would resolve it: uncertainties and fit window for Iexc, per-chip symbols in Fig. 2g, a cause for the QT2 trend, and a yield statement.

#### I-2: Agreement with the Beenakker relation is overstated; D2 lies below it (C-05, C-06)

The paper says D2 "follows the prediction throughout". Points read from Fig. 3c (600 dpi) give GS/theory of 0.59–0.63 at GN = 0.02, 0.03, 0.1, 0.2 and 0.5 (units of 2e²/h); the reading uncertainty is about 5%. The log–log axes over four decades make this look small. Fig. S7b shows the same device below the T = 0 curve, and S7c a third device by up to a factor of about 4. The paper's best reply is Fig. S8d, where defining GN at −0.5 mV brings much of D2 to the curve; the plotted 50 mT definition and the other finite-bias choices mostly do not. The shape of the relation is followed; its value is not. What would resolve it: GS/GS,theory against GN for every device and a test of whether GN at 50 mT equals the zero-field transmission.

#### I-3: What the supercurrent steps show (D-04)

The switching current does rise in steps at the mode openings. The steps are not flat, not equal, and about 3–6% of eΔ/ħ, which the paper itself attributes to length and premature switching; they therefore do not measure contact quality. Fig. 4b reproduces the features of Fig. S9c, labelled "2nd cooldown, after bulb" illumination; before illumination (S9a, b) sharp switching-current peaks dominate at low mode number. Neither the Fig. 4 caption nor the main text says so. Step-like supercurrent in Al-contacted planar Ge was reported with transparencies of 0.6–0.7 [C-005, preprint]. What would resolve it: traces for all cooldowns with illumination history, and an Ic estimate independent of switching.

## 4. Minor and cosmetic points

- A-01: the SM calls the standard dry etch "low-anisotropy" and Figs. 1b, 5a show inclined sidewalls; only the deep etch is near vertical.
- A-03: Fig. S13 shows Al inside the QW next to contacts of measured devices; the main text's "abrupt" interface is the as-deposited one.
- A-04: one EDS line scan and no no-wet-etch control for the "effectiveness" of the preparation.
- A-05: half of the shortest measured junctions on one chip failed; "consistent fabrication" is not quantified.
- B-01: ℓ ≈ 13 µm exceeds every junction with supercurrent data, but not the 16.1 µm junction Table S1 lists as working.
- B-02: EJ/kB from Table S1 is about 0.17–18 K, not 2–11 K.
- B-03: four scattered short-junction points do not show a plateau.
- B-05: the cited planar Ge work reports IswRN up to about 400–480 µV (preprint) [C-001], against 230 µV.
- B-06: 1/L holds over about 0.8 decades (0.34–2.22 µm), not more than one.
- B-07: ξT from the paper's values at 10 mK is 21 µm, not 8 µm.
- B-08: the MAR fit misses the line shape in places; T is 0.95 or 0.89 depending on the model.
- B-12: Rn·W is flat only above about 0.3 µm.
- B-16: "no statistical difference" between gate geometries comes with no analysis.
- C-08: the paper's own T = 0.2 K curve (Fig. S7a) reproduces D1's excess conductance; thermal broadening is not excluded without an electron temperature.
- C-11: Fig. S5 peak positions have a median near 145 µeV; 110 µeV is D1's value.
- D-02: 2.5 and 1.3 nA are first steps; later ones are larger.
- D-05: the third and fourth plateaus in Fig. 4a are 7–8% below integers.
- D-06: T = 0.91–0.94 in the SQPC devices makes the interface a minor cause at most, but does not exclude it.
- E-02, E-06: the two mechanisms for the field response are not separated; the deep etch also changes plasma chemistry.
- Fig. S11: the panels labelled By and Bz appear to be interchanged, judging from Fig. 5g, h.

## 6. References

Refs. 53 and 54 support the IcRn comparison [C-002, C-003]. Ref. 33 (read as preprint) supports it in part: it also reports values up to about twice 230 µV [C-001]. Ref. 39 (preprint) supports the SQPC comparison [C-005]. Ref. 57 itself was not reached; its formula was confirmed in a later lecture review by the same author [C-004]. Of 70 main-list references with identifiers, 61 match the record and 9 differ only in "year", an artefact of truncated reference strings; no notices were reported.

## 7. Methods

Sound: cross-sectional imaging of real contacts, an annealing control, three transparency routes, a field-on normal-state control, stated thresholds and filtering, and a full device table. Gaps: no uncertainties on the derived quantities or Bc values, no stated exclusion rule or yield, no electron temperature, log–log presentation in place of residuals, several derived numbers that do not recompute, and no data or code availability statement.

## 8. What would settle the open questions

1. Ratio plot of GS to the Beenakker value for all QPCs, with the numerical data (I-2).
2. Per-chip IexcRn with errors and fit window; explanation of the QT2 series; yield (I-1).
3. Switching-current traces per cooldown and illumination state, with per-mode step heights (I-3).
4. Electron thermometry and temperature dependence of the low-GN excess.
5. Corrected ξT, EJ range, ℓ wording and εg; a data deposit.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-14: junctions consistently show near-unity transparency | established in part |
| B-15: length scaling characteristic of ballistic transport | established |
| C-04: first plateau approaches 4e²/h | established |
| D-04: contact quality manifested by quantized supercurrent | established in part |
| E-07: order-of-magnitude higher out-of-plane field scale | established |
| F-01: dry plus wet etching a robust strategy | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nearly vertical sidewalls | 1 | Contradicted | Minor | High |
| A-02 | Crystal intact at the contact | 1 | Supported | none | Medium |
| A-03 | Abrupt Al/Ge interface | 1 | Partially Supported | Minor | High |
| A-04 | Effectiveness of ex situ preparation | 1 | Partially Supported | Minor | Medium |
| A-05 | Consistent fabrication at 80 nm | 2 | Partially Supported | Minor | High |
| A-06 | Annealing not required | 1 | Supported | none | High |
| B-01 | Mean free path exceeds all lengths | 1 | Partially Supported | Minor | High |
| B-02 | Josephson energy range | 1 | Contradicted | Minor | High |
| B-03 | Short-junction plateau | 2 | Partially Supported | Minor | Medium |
| B-04 | Maximum IswRn | 1 | Supported | none | High |
| B-05 | Comparable to best Al/Ge values | 2 | Partially Supported | Minor | Medium |
| B-06 | 1/L over a decade | 2 | Partially Supported | Minor | High |
| B-07 | Thermal length 8 µm | 1 | Contradicted | Minor | High |
| B-08 | MAR line-shape fit | 2 | Partially Supported | Minor | Medium |
| B-09 | Gap from MAR positions | 1 | Supported | none | High |
| B-10 | No length dependence of IexcRn | 2 | Partially Supported | Major | High |
| B-11 | T from excess current | 2 | Supported | none | Medium |
| B-12 | RnW independent of L | 1 | Partially Supported | Minor | High |
| B-13 | T from RnW | 2 | Supported | none | High |
| B-14 | Near-unity transparency, consistently | 2 | Partially Supported | Major | Medium |
| B-15 | Ballistic length scaling | 2 | Supported | none | High |
| B-16 | Gate geometry no difference | 1 | Unsupported | Minor | High |
| C-01 | Normal-state plateaus | 1 | Supported | none | High |
| C-02 | Enhancement in most devices | 2 | Supported | none | Medium |
| C-03 | D1 plateau and T1 | 2 | Supported | none | High |
| C-04 | Plateau approaches 4e2/h | 2 | Supported | none | High |
| C-05 | GS follows Beenakker | 2 | Partially Supported | Major | Medium |
| C-06 | D2 follows throughout | 2 | Contradicted | Major | Medium |
| C-07 | Residual DOS | 2 | Supported | none | Medium |
| C-08 | Thermal broadening unlikely | 2 | Unsupported | Minor | High |
| C-09 | Zero-bias doubling and dip | 2 | Supported | none | High |
| C-10 | Gap edges and suppressed subgap | 1 | Supported | none | High |
| C-11 | Induced gap 110 µeV | 2 | Contradicted | Minor | High |
| C-12 | BCS DOS reproduces subgap | 1 | Supported | none | Medium |
| D-01 | SQPC normal-state plateaus | 1 | Supported | none | High |
| D-02 | Supercurrent step heights | 2 | Partially Supported | Minor | Medium |
| D-03 | Steps track mode openings | 2 | Supported | none | Medium |
| D-04 | Quantized supercurrent shows contact quality | 2 | Partially Supported | Major | Medium |
| D-05 | Plateaus within a few percent | 1 | Partially Supported | Minor | Medium |
| D-06 | Interface excluded as cause | 2 | Partially Supported | Minor | Medium |
| D-07 | Length and premature switching | 2 | Supported | none | Medium |
| E-01 | Anisotropy of standard contacts | 2 | Supported | none | High |
| E-02 | Cause of anisotropy | 2 | Partially Supported | Minor | Medium |
| E-03 | Deep-etch out-of-plane field | 2 | Supported | none | Medium |
| E-04 | Deep-etch Bx | 2 | Supported | none | Medium |
| E-05 | Deep-etch By | 2 | Supported | none | Medium |
| E-06 | Etch profile controls response | 2 | Partially Supported | Minor | Medium |
| E-07 | Order-of-magnitude enhancement | 2 | Supported | none | High |
| F-01 | Robust strategy | 2 | Supported | none | Medium |
| F-02 | Velocity-mismatch limit | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Valentini et al. 2024 (ref. 33), read as preprint | full_text | confirmed |
| C-002 | Xiang et al. 2006 (ref. 53), preprint | full_text | confirmed |
| C-003 | Ridderbos et al. 2018 (ref. 54), preprint | full_text | confirmed |
| C-004 | Beenakker, Les Houches lectures, arXiv:cond-mat/9406083 | full_text | confirmed |
| C-005 | Hendrickx et al. 2019 (ref. 39), preprint | full_text | confirmed |
| C-006 | Averin and Bardas 1995, preprint | full_text | confirmed |
| C-007 | Mortensen et al. 1999, preprint | full_text | confirmed |
| C-008 | Furusaki et al. 1992 | metadata | unverified |
| C-009 | Stehouwer et al. 2023 (ref. 44), preprint | full_text | confirmed |
| C-010 | Beenakker 1992 (ref. 57) | metadata | unverified |

## Appendix C: Limits of this review

- Published versions of the sources were not opened; preprints were read, and "full_text" means the copy was retrieved and the passages relevant to the use were read. Publisher and repository hosts research.tue.nl, ris.utwente.nl and hdl.handle.net were refused by the network settings.
- Ref. 57 (Beenakker 1992) and Furusaki et al. 1992 were not read.
- Values read from plots (Figs. 2, 3c, 4, 5, S5) carry the stated reading uncertainties; no numerical data are available.
- The device counts and yield are the reviewer's parse of Table S1.
- TEM interpretation rests on the printed images.
