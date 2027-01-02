# Review of "Systematic modulation of superconducting gap dynamics in YBCO|BNT|YBCO Josephson Junctions through THz field interaction and BNT ferroelectric barrier"

| | |
|---|---|
| Paper | arXiv:2607.12394v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all (every outside source the review relies on; several as abstracts only) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Josephson coupling across a 40 nm Bi0.5Na0.5TiO3 (BNT) barrier between YBa2Cu3O7 (YBCO) films, a large rise of the critical current under 1.5 THz radiation, and an enhanced superconducting gap. None of these is established. The main reason is that the paper's own data are inconsistent with the claims: the junction I-V curves in Fig. 4b show no zero-voltage branch, the electrode resistivity in Fig. 4a does not reach zero until about 10 K, the Ic(B) field geometry and period do not fit a junction, the THz I-V curves in Fig. 5 carry no current at zero voltage, and the tunnelling features are far narrower than thermal broadening at the stated temperatures would allow for a normal-metal tip.

**In plain language.** The authors say a thick ceramic layer between two superconductors lets a supercurrent pass, and that terahertz light strengthens it. The graphs shown do not demonstrate a supercurrent, and several of them disagree with one another or with basic physics. New and complete raw measurements would be needed before any of the main conclusions could be accepted.

## 2. What the paper establishes

- The BNT target gives a perovskite powder pattern (A-01, partly).
- The BNT surface before the top electrode is smooth at the nanometre scale (A-08), and a reflectivity model with about 100/41/105 nm layers fits the data (A-06, partly).
- The plotted film permittivity is higher than the target's with a broad maximum near 38 K (B-01, partly; method not described).
- The pump-probe signal ΔE falls toward zero near 90 K (F-04, partly).

## 3. Main problems

### 3.1 Critical

#### I-1: The data do not show a supercurrent through the junction (C-01, C-02)

Fig. 4b is a set of straight I-V lines through zero: about 6.7 Ω at 10 K, so about 0.27 mV at the quoted Ic of 40 µA. The "zero-voltage plateau" label sits on no plateau. The SI V(I) plot (p. 53) does show a plateau, but its resistive slope is about 19 mΩ, about 350 times smaller, and its stated 1 µV threshold is crossed near 93 µA, not 40 µA. The electrodes are also in question: in Fig. 4a the resistivity falls smoothly from 91 K to near zero only at about 10 K, and its normal value of 100 mΩ·cm is hundreds of times the 185 µΩ·cm at 300 K reported for an optimally doped YBCO film [C-006]. The sharp transition in SI Fig. S5 is for a standalone electrode, not the layers of Fig. 4a. Raw V(I) and R(T) of one named junction would settle this.

![Fig. 4b: junction I-V curves](figures/fig4b.jpg)

*What to look at: every curve passes straight through the origin; the dashed ±40 µA lines mark no plateau. From Fig. 4b of Singh et al., arXiv:2607.12394v1; the embedded image, unchanged.*

#### I-2: Josephson coupling across 40 nm is not shown (C-04, C-07, C-08, H-02)

The Ic(B) curves are stated to be measured with the field normal to the films, which in an ideal stacked junction threads no flux through the barrier. Their peak heights (1.0, 0.8, 0.6, 0.4, 0.2) disagree with the zero-field Ic(T) of Fig. 4f, and the SI resistance map shows no field lobes. The period estimate is wrong by 100 (I-6). Direct tunnelling through 40 nm is negligible (transparency about 10⁻⁴⁰ for an assumed 0.05 eV barrier and free-electron mass). Stacked cuprate junctions with BaTiO3 barriers lose coupling above 2 nm [C-001], and a review of high-Tc SNS junctions (metal interlayers) found little evidence for a conventional proximity effect in most of them [C-004]. Microshorts are not excluded: AFM and reflectivity average over areas and cannot see sparse filaments. A thickness series with in-plane Ic(B) and area scaling of Rn would decide it.

#### I-3: The THz enhancement of Ic is not demonstrated (B-05, D-01, D-04)

Fig. 4f plots Ic ≈ 468 µA at 1.5 THz up to about 55 K, but Fig. 5 shows zero current between 0 and 3.1 mV under 1.5 THz at the same temperatures. No I-V data from which the plateau was extracted are shown. The source is femtosecond-laser based, and no repetition rate or timing is given; the 1.3 mJ pump pulses suggest a kHz-range amplifier, and with picosecond pulses the duty cycle would then be about 10⁻⁹, so a dc Ic would not reflect the field except through heating or slow relaxation. The polarization "increase from 33.4" uses a baseline that the 30 K loop does not reach (about 29 µC/cm²; 33-34 is the 10 K loop), and no method for measuring polarization under THz is given. The proposed mechanism rests on these two curves peaking together.

#### I-4: The optical conductivity behaves opposite to a superconductor (F-03)

In Fig. 6b the imaginary conductivity is about 0.1×10⁴ Ω⁻¹cm⁻¹ and flat at 30 K and largest, with a 1/ω-like rise, at 90 K. A superconducting condensate gives the reverse (standard electrodynamics, with the curves taken as the film conductivity).

![Fig. 6b: imaginary conductivity](figures/fig6b.jpg)

*What to look at: the 30 K curve (black) lies flat near zero while the 90 K curve is highest. From Fig. 6b of Singh et al., arXiv:2607.12394v1; the embedded image, unchanged.*

#### I-5: The enhanced gap is not established (G-01)

With a normal-metal tip, as the methods describe, tunnelling conductance at 30-90 K is smeared over about 3.5 kBT, 9-27 meV. Fig. 7 shows peaks under 1 mV wide, sharpest at 90 K. The methods give a measurement temperature of about 4 K, the SI table gives 1.77 meV at 30 K, the SI spectra (p. 55) have no coherence peaks at all, and tabulated YBCO gaps are of order 20 meV [C-005]. Raw spectra with temperatures and fit parameters are needed.

### 3.2 Major

#### I-6: Numbers and derivations that do not follow (C-05, D-02, E-01, E-02, E-03, E-04, F-01, F-02, G-02)

- Φ0/(4×20 µm²) is 0.26 G, not 26 G; the plotted period is 5 G.
- The Josephson plasma frequency from the paper's Ic, area and thickness is 0.015-0.1 THz for εr 200-2000, not near 1.5 THz.
- The model equations mix voltages and energies and are not compared with data; Table S1 (P 1-9 µC/cm², resonance 0.35-0.45 THz) contradicts the measured values; the SI model gives Ic ∝ P/εr, opposite in εr to its caption.
- Eq. 11 is dimensionless and cannot yield barrier heights in eV.
- A 1.5 THz pair-breaking threshold implies Δ = 3.1 meV, not ≤1.8 meV; the Table 2 gaps follow neither Eq. 13 nor BCS; a finite gap is quoted at Tc.

#### I-7: Structural evidence conflicts with the described stack (A-02, A-03, A-07, A-09)

The XRD labels put BNT(110) at angles that disagree with the target and reuse "(003)" at three angles; the SEM dark layer is about 1 µm by its scale bar, not 40 nm; the EDS maps show Y and Cu in a single band at the barrier position.

![SI TEM and EDS maps](figures/figS_eds.jpg)

*What to look at: the Y and Cu maps (bottom) show one band at the same height as Ti and Bi. From the SI TEM/EDS figure (p. 50) of Singh et al., arXiv:2607.12394v1; the embedded image, unchanged.*

#### I-8: Zero-field and THz response data contradict or do not support the text (B-02, B-03, B-04, C-03, C-06, D-06, F-05, G-04)

The STO reference reads flat near 100 although STO is a quantum paraelectric [C-003]. The THz permittivity plot is unreadable and falls to about zero above 2 THz. Quoted polarizations do not match the loops. Zero-field Ic rises with temperature below 40 K (the paper notes a slight rise) and is twice the I-V value. The SI map is periodic in current. The step patterns have no zero-voltage current and persist at 90 K. The SI spectra lack the described coherence peaks, so no THz-induced gap change can be read from them.

#### I-9: Reproducibility is asserted without data (A-10)

"More than ten" junctions within ±10% in Ic are stated with no table or figure.

## 4. Minor and cosmetic points

- A-04: N = 100 cells is 117 nm, not 101 nm. A-05: SrTiO3 puts YBCO in tension, not compression [C-007].
- D-03: at 2 THz Ic falls to about a fifth of the zero-field value, which the text calls saturation or slight suppression.
- D-05: hf/2e at 1.5 THz is 3.1 mV, not µV.
- G-03: the charge-accumulation mechanism, hedged as "likely", has no measurement behind it.
- A-06, B-01, F-04: missing fit parameters, measurement method and pump conditions.
- H-01: the priority statement was not checked.
- References [29]/[30], [28]/[69], [24]/[70] repeat; Figs. 9 and 10 are cited but absent; SI figure numbers do not match the text.

## 6. References

[11] supports ferroelectric-barrier junctions in part (GdBCO, coupling only to 2 nm). [12] is described as a Nb/BFO/Nb study; its abstract reports cuprate junctions and a redox mechanism. [89] reports, for optimally doped YBCO, gaps of order 20 meV and no pseudogap above Tc, so it does not support the meV-scale feature at 90 K. [51] was read only as an abstract, which does not show long-range transport; its year is given as 2002 against a 1997 record. [22], a dielectric study of SrTiO3, is cited for BNT-YBCO lattice matching, which its abstract does not address; its subject is also at odds with the flat SrTiO3 curve in Fig. 2a. Other references were not opened.

## 7. Methods

Reflectivity and AFM are the soundest measurements. Structural indexing, transport, THz coupling, ferroelectric measurement and spectroscopy each lack method detail needed to repeat them, and several outputs conflict with one another (05_methods.md).

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Raw R(T) of both electrodes and raw V(I) at each temperature for one named junction, with and without THz (I-1, I-3).
2. In-plane Ic(B), a barrier-thickness series and area scaling (I-2).
3. THz repetition rate, field at the device, measurement timing, power series and a non-ferroelectric control (I-3).
4. Raw σ(ω) with references at each temperature (I-4).
5. Raw, unoffset dI/dV spectra with temperatures and fit parameters (I-5).

Then: re-indexed XRD, full-stack STEM-EDS, capacitor measurement details.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: BNT polarization 33.4 to 46.4 under 1.5 THz | not established |
| C-02: zero-voltage supercurrent branch | contradicted |
| C-04: Fraunhofer Ic(B) | contradicted |
| C-07: intrinsic Josephson coupling across BNT | not established |
| C-08: sharp interfaces exclude defect transport | not established |
| D-01: Ic plateau, 468.2 µA at 1.5 THz | contradicted |
| D-04: polarization-driven barrier modulation | not established |
| F-03: optical conductivity consistent with superconductivity | contradicted |
| G-01: gap 1.3 against 1.05 meV | contradicted |
| H-02: BNT a promising tunable barrier | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Target phase | 1 | Partially Supported | Minor | Medium |
| A-02 | Film orientation | 2 | Unsupported | Major | High |
| A-03 | Trilayer c-axis epitaxy | 2 | Contradicted | Major | High |
| A-04 | Thickness from fringes | 2 | Unsupported | Minor | Medium |
| A-05 | Sign of substrate strain | 1 | Contradicted | Minor | High |
| A-06 | XRR thicknesses | 2 | Partially Supported | Minor | Medium |
| A-07 | TEM/EDS uniformity | 2 | Contradicted | Major | High |
| A-08 | AFM roughness | 1 | Supported | none | Medium |
| A-09 | SEM layers | 2 | Contradicted | Major | High |
| A-10 | Device reproducibility | 2 | Unsupported | Major | High |
| B-01 | Film dielectric peak | 2 | Partially Supported | Minor | Medium |
| B-02 | STO substrate permittivity | 1 | Contradicted | Major | Medium |
| B-03 | THz permittivity resonance | 3 | Unsupported | Major | High |
| B-04 | Zero-field polarization values | 2 | Contradicted | Major | High |
| B-05 | THz-enhanced polarization | 3 | Unsupported | Critical | High |
| C-01 | Electrode superconductivity | 2 | Contradicted | Critical | High |
| C-02 | Zero-voltage branch | 3 | Contradicted | Critical | High |
| C-03 | Ic(T) trend | 1 | Contradicted | Major | High |
| C-04 | Fraunhofer pattern | 2 | Contradicted | Critical | Medium |
| C-05 | Period estimate | 2 | Contradicted | Major | High |
| C-06 | Resistance map | 2 | Contradicted | Major | High |
| C-07 | Intrinsic coupling through 40 nm | 3 | Unsupported | Critical | High |
| C-08 | Defects excluded | 3 | Unsupported | Critical | High |
| D-01 | Ic plateau under 1.5 THz | 3 | Contradicted | Critical | High |
| D-02 | Josephson plasma resonance | 3 | Unsupported | Major | Medium |
| D-03 | Response at 2 THz | 1 | Partially Supported | Minor | High |
| D-04 | Polarization-driven barrier mechanism | 3 | Unsupported | Critical | High |
| D-05 | Step voltage value | 1 | Contradicted | Cosmetic | High |
| D-06 | Shapiro-like steps | 3 | Unsupported | Major | Medium |
| E-01 | Model framework | 2 | Unsupported | Major | Medium |
| E-02 | Fitted parameters | 2 | Contradicted | Major | High |
| E-03 | Model sensitivity | 2 | Contradicted | Major | High |
| E-04 | Barrier heights | 3 | Unsupported | Major | High |
| F-01 | Pair-breaking threshold | 2 | Contradicted | Major | Medium |
| F-02 | Gaps from conductivity | 2 | Contradicted | Major | High |
| F-03 | Conductivity consistent with superconductivity | 2 | Contradicted | Critical | High |
| F-04 | ΔE order parameter | 1 | Partially Supported | Minor | Medium |
| F-05 | Thermal resistance from BNT | 2 | Unsupported | Major | Medium |
| G-01 | Enhanced gap | 3 | Contradicted | Critical | High |
| G-02 | Agreement with BCS | 2 | Contradicted | Major | High |
| G-03 | Charge accumulation mechanism | 3 | Unsupported | Minor | Medium |
| G-04 | THz suppression of the gap | 3 | Unsupported | Major | High |
| H-01 | Priority statement | 2 | Cannot Evaluate | Minor | Low |
| H-02 | BNT as tunable barrier | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Navarro et al. 2020 (arXiv copy) | full_text | confirmed |
| C-002 | Rouco et al. 2020 | abstract | confirmed |
| C-003 | Müller and Burkard 1979 | abstract | confirmed |
| C-004 | Delin and Kleinsasser 1996 | abstract | confirmed |
| C-005 | Fischer et al. 2007 (arXiv copy) | full_text | confirmed |
| C-006 | Heine et al. 2021 (arXiv:2103.05511) | full_text | confirmed |
| C-007 | Cantoni et al. 2005 (arXiv:cond-mat/0501461) | full_text | confirmed |
| C-009 | Gross et al. 1997 | abstract | confirmed |

## Appendix C: Limits of this review

- Most of the paper's references carry no identifier and were not opened; verification covers only the sources in Appendix B.
- [12], [22], [51] and Delin and Kleinsasser were read as abstracts only.
- The repetition rate of the THz source is not given; the duty-cycle estimate assumes it.
- Plot values were read from the embedded figure images (about 120-245 dpi); no raw data exist.
- Possible reuse of data between Fig. 5 panels was not tested quantitatively.
- The Josephson plasma, thermal-broadening and two-fluid statements rest on textbook relations for which no source was opened.
