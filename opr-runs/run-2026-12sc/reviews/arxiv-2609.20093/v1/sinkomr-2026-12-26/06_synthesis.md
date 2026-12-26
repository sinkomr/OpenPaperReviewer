# Review of "Type-I superconductivity in a quasi-2D topologically nontrivial YbBi2"

| | |
|---|---|
| Paper | arXiv:2609.20093v1 |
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

The paper reports superconductivity near 0.9 K in YbBi2, calls it type-I, and links it to light, nearly two-dimensional carriers with topological character. The superconductivity is well supported: zero resistance, diamagnetism, a heat-capacity jump and the magnetization curve agree, and the jump matches what the measured critical-field slope requires thermodynamically. The light orbit (0.07 me) is also established. The topological and "agrees with calculation" statements are weaker than written: the measured oscillation phase is not by itself a Berry phase, calculated frequencies miss the measured ones by 24-67%, and ARPES does not reach the pocket in question. Two internal disagreements (heat-capacity baseline, in-field transition temperatures) need to be resolved before γ and Hc(T) can be used.

**In plain language.** The material does become a superconductor at about one degree above absolute zero, and the evidence for that is good. The paper's further statement that its electrons have a special "topological" character rests mostly on computer calculation; the experiments are compatible with it but do not show it. Some plots in the paper disagree with each other and should be checked.

## 2. What the paper establishes

- Bulk superconductivity near 0.9 K with type-I character (B-01, B-03, B-04, B-05, B-07). The Rutgers relation applied to Fig. 1(f) gives 5.2 mJ mol⁻¹K⁻² against a measured jump of 5.8 (reviewer calculation), a strong consistency that the paper does not point out.
- Weak electron-phonon coupling from the McMillan estimate (B-09).
- dHvA and SdH oscillations, a light α orbit of 0.07 me and a roughly cylindrical α sheet; a three-dimensional Fγ sheet (C-01, C-02, C-07, C-08). The dHvA mass fit is well done and recomputes correctly.
- Calculated symmetry-protected degeneracy along Z-T and Wilson phases near π (D-07, E-01), as results of the model.
- A stoichiometric superconductor suited to further study of this question (F-01, F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The two heat-capacity panels disagree (B-08)

At the same temperatures, the normal-state C/T in Fig. 1(d) is about 0.9 mJ mol⁻¹K⁻² above the data and fit of Fig. 1(e): 7.2-7.3 against 6.4 at 0.95 K, many times the reading uncertainty of about 0.1. γ = 4.8 (B-08), which is fixed only to about 20% until this is resolved, and with it the jump ratio (B-06) and the density-of-states coupling estimate (D-06), depend on which is right. The zero-field evidence for bulk superconductivity survives either way. Showing both data sets on one axis, with crystals and addenda, would settle it.

![Fig. 1(d) and 1(e) side by side](figures/fig1de.png)

*Compare the normal-state level just above 0.9 K in (d), about 7.2, with the points at T² ≈ 0.9 in (e), about 6.3. From Fig. 1(d,e) of Górnicka et al., arXiv:2609.20093v1; cropped and resized.*

#### I-2: Heat capacity in field does not follow the plotted Hc(T) (B-10)

Fig. 1(f) puts the transition at 0.864 K in 5 Oe and 0.816 K in 10 Oe. The midpoints in Fig. 1(d) are about 0.895 and 0.862 K. The 5 Oe susceptibility (Tc = 0.87 K, Fig. 1(a)) agrees with Fig. 1(f). The phase-diagram parabola and Hc(0) = 51(1) Oe hold for the M(H) points, but the field scale is not confirmed by the second probe. Field calibration (remanence) and a combined Hc(T) plot would settle it.

#### I-3: The oscillation phase is read as a Berry phase and matched to a Wilson phase (C-10, C-11)

The fan intercept gives 0.82π under δ = 0, with no real uncertainty. For spin-degenerate orbits in a centrosymmetric spin-orbit metal the measured phase mixes Berry, orbital-moment and Zeeman terms [C-001], while the Wilson eigenphase 0.99π is geometric only. "Closely matches" is not shown; the calculated orbit also differs in frequency. A calculated total phase for this orbit and a phase with an error bar would decide it.

#### I-4: Agreement with the calculation is overstated (D-03, D-04, D-08, D-10)

- Table I: Fα is 29 T calculated against 38.1 T measured, although the masses agree (D-08); the other frequencies differ by -39% to +67% (D-11).
- The strong V-shaped band at Γ̄ with vertex near -0.47 eV in Fig. 4(b,c) does not appear in the projection of Fig. 4(d,e) (D-04).
- The ARPES momentum axes reach about ±0.5 Å⁻¹, despite Z̄ labels at the panel edges; the α orbit sits near kz = 0.71 Å⁻¹ (D-03).

So the data are compatible with, but do not confirm, the calculated topology (D-10). Overlays on common axes, ARPES at Z and a stated Fermi-level adjustment that reproduces the frequencies would settle it.

## 4. Minor and cosmetic points

- Inset resistivity (0.30 µΩ cm) and main panel (≈1.0 µΩ cm at 2 K) disagree (A-03).
- "Single-phase" alongside reported Bi (A-02); XRD evidence only in the missing supplement (A-01).
- N = 0.85 comes from the magnetization itself, with no dimensions (B-02); jump ratio inherits the baseline question (B-06); γ = 28 from ref. 23 not checkable (B-11).
- The plotted 4f peaks are at -0.81 and -2.10 eV, against -0.9 and -2.3 eV in the caption and calculation (D-02).
- A light mass alone does not show relativistic fermions (C-03).
- PDO: α and β poorly resolved (C-04); thermal fits do not follow the low-temperature α amplitudes (C-05); Fδ rises about twice as fast as 1/cos (C-09); earlier values not checkable (C-06).
- "Up to 20% smaller" masses is 23%, and frequency gaps are much larger (D-11).
- Density-of-states coupling check is sensitive to γ (D-06).
- Weak indices: band set not stated (E-02); strong-TI transition and topological superconductivity are prospects without evidence (E-03, F-03).
- Cosmetic: Fig. 2 caption panel letters are shifted against the figure; bands are called Fig. 3(a) but are 3(d); the band-111 sheet is 3(h), not 3(f); Eq. (2) text says n = 3 atoms "per unit cell" (it is per formula unit); refs. 22 and 26 are identical; ref. 24 reads "[URL]"; ref. 42 has no location; Fig. 1(d) label lacks the Δ in ΔC.

## 6. References

Refs. 30, 27 and 34 support their use; 19 and 36 support a narrower statement; ref. 23 could be read only as an abstract, so the values taken from it are unchecked. Alexandradinata et al. [C-001], not cited by the paper, bears directly on the phase analysis. The DOI record of ref. 10 shows a published correction [C-008] (record only; the notice was not read); no claim here leans on it.

## 7. Methods

Sound: multi-probe demonstration of superconductivity, the dHvA thermal fit, the explanation of photon-energy dependence. Gaps: heat-capacity baseline, field scale, PDO processing, like-for-like phase comparison, ARPES-calculation overlay. The paper has no methods section and no data statement, and its supplement was not available.

## 8. What would settle the open questions

Smallest set for the Major findings: items 1-4.

1. Both heat-capacity data sets on one plot with sample and addenda details (I-1).
2. Hc(T) from C, M and ρ with field calibration (I-2).
3. Calculated total oscillation phase and frequencies against Fermi-level shift for the α orbit; measured phase with uncertainty (I-3, I-4).
4. ARPES-calculation overlays, EF reference and momentum coverage near Z (I-4).
5. Raw PDO traces and backgrounds; methods section and supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Bulk type-I superconductivity | established |
| C-02: Cyclotron mass 0.07 me | established |
| C-07: Quasi-2D α sheet | established |
| C-10: Berry phase value | established in part |
| C-11: Match with Wilson phase | established in part |
| D-03: ARPES agrees with calculation | established in part |
| D-10: Topology consistent with data | established in part |
| F-02: Distinct platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Space group and structure | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Phase purity | 1 | Partially Supported | Minor | Medium |
| A-03 | RRR and sample quality | 1 | Partially Supported | Minor | Medium |
| B-01 | Bulk type-I superconductivity | 2 | Supported | none | High |
| B-02 | Meissner fraction | 1 | Partially Supported | Minor | Medium |
| B-03 | M(H) shape | 1 | Supported | none | Medium |
| B-04 | Resistive transition | 1 | Supported | none | High |
| B-05 | Tc from heat capacity | 1 | Supported | none | High |
| B-06 | Jump ratio and coupling | 1 | Partially Supported | Minor | Medium |
| B-07 | Sharpening in field | 1 | Supported | none | Medium |
| B-08 | Sommerfeld coefficient and Debye temperature | 2 | Partially Supported | Major | High |
| B-09 | McMillan coupling constant | 1 | Supported | none | High |
| B-10 | Critical-field curve | 2 | Partially Supported | Major | High |
| B-11 | Lower γ than earlier report | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Strong dHvA oscillations | 1 | Supported | none | High |
| C-02 | Cyclotron mass 0.07 me | 2 | Supported | none | High |
| C-03 | Relativistic fermions | 2 | Unsupported | Minor | Medium |
| C-04 | Four SdH frequencies | 1 | Partially Supported | Minor | Medium |
| C-05 | SdH effective masses | 1 | Partially Supported | Minor | Medium |
| C-06 | Agreement with previous report | 1 | Cannot Evaluate | Minor | Medium |
| C-07 | Quasi-2D α sheet | 1 | Supported | none | Medium |
| C-08 | Fγ three-dimensional | 1 | Supported | none | High |
| C-09 | Fδ quasi-2D | 1 | Unsupported | Minor | Medium |
| C-10 | Berry phase value | 2 | Partially Supported | Major | Medium |
| C-11 | Match with Wilson phase | 2 | Partially Supported | Major | Medium |
| D-01 | Photon-energy dependence | 1 | Supported | none | Medium |
| D-02 | Measured 4f energies against calculation | 1 | Partially Supported | Minor | Medium |
| D-03 | ARPES agrees with calculation | 1 | Partially Supported | Major | Medium |
| D-04 | Dirac-like band from projection | 1 | Contradicted | Major | Medium |
| D-05 | Flat bands at low photon energy | 1 | Supported | none | Medium |
| D-06 | Coupling from density of states | 1 | Supported | none | Medium |
| D-07 | Fourfold degeneracy along Z-T | 2 | Supported | none | Medium |
| D-08 | Calculated frequencies against experiment | 2 | Partially Supported | Major | Medium |
| D-09 | Assignment of the α orbit to band 111 | 1 | Supported | none | Medium |
| D-10 | Topology consistent with data | 2 | Partially Supported | Major | Medium |
| D-11 | Higher-frequency discrepancy | 1 | Partially Supported | Minor | High |
| E-01 | Wilson phase near π | 2 | Supported | none | Medium |
| E-02 | Weak topological indices | 2 | Partially Supported | Minor | Medium |
| E-03 | Possible strong-TI transition | 2 | Unsupported | Minor | Medium |
| F-01 | Ground state was open | 1 | Supported | none | Medium |
| F-02 | Distinct platform | 2 | Supported | none | Medium |
| F-03 | Route to topological superconductivity | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Alexandradinata, Wang, Duan, Glazman, Revealing the Topology of Fermi-Surface Wave Functions from Magnetic Quantum Oscillations, Phys. Rev. X 8, 011027 (2018) | full_text | confirmed |
| C-002 | Sun et al., Anisotropic giant magnetoresistance and Fermi surface topology in the layered compound YbBi2, Phys. Rev. B 105, 195114 (2022) | abstract | confirmed |
| C-003 | Salis, Huang, de Visser, Heat capacity of type I superconductivity in the Dirac semimetal PdTe2, Phys. Rev. B 103, 104502 (2021) | full_text | confirmed |
| C-004 | Zhao et al., Type-I superconductivity in YbSb2 single crystals, Phys. Rev. B 85, 214526 (2012) | full_text | confirmed |
| C-005 | Prozorov et al., Topological hysteresis in the intermediate state of type-I superconductors, Phys. Rev. B 72, 212508 (2005) | full_text | confirmed |
| C-006 | Malick et al., Observation of quantum oscillations, linear magnetoresistance, and crystalline electric field effect in quasi-two-dimensional PrAgBi2, Phys. Rev. B 111, 045144 (2025) | full_text | confirmed |
| C-007 | Liu et al., A magnetic topological semimetal Sr1-yMn1-zSb2 (y, z < 0.1), Nat. Mater. 16, 905 (2017) | full_text | confirmed |
| C-008 | Iwaya et al., Author Correction: Full-gap superconductivity in spin-polarised surface states of topological semimetal β-PdBi2, Nat. Commun. (2017) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material was not available (cited as "[URL]"; no arXiv ancillary files), so XRD, PDO raw data and several comparisons were not examined.
- The correction to ref. 10 [C-008] is known from its DOI record only.
- Ref. 23 was read only as an abstract; refs. 22 and 26 were not read. Values the paper takes from them are unverified.
- Refs. 16-18, 21, 25, 31, 33, 37, 40-46, 48-50 and 52-54 were not checked. McMillan and the Rutgers relation were used as textbook results without opening a source.
- Other sources read as arXiv versions, not the published ones.
- Values were read from rendered figures; no numerical data were available. No DFT calculation was repeated.
- The search for an earlier report of superconductivity was two web searches.
