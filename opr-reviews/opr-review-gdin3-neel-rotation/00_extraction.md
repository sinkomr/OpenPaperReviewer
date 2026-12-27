# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Field-Induced Néel Vector Rotation and Magnon Gap in the Frustrated Antiferromagnet GdIn3
- **Authors (as printed):** Dileep Kumar, Shovan Dan, Suman Nandi, Gourav Dwari, Sudipta Mondal, Atul Gangwar, R. Kulkarni, Sandip Chatterjee, A. Thamizhavel, Binita Mondal
- **Affiliations (as printed):** Munger University, Munger, Bihar; Department of Condensed Matter Physics and Materials Science, Tata Institute of Fundamental Research, Mumbai; Research Institute for Synchrotron Radiation Science (HiSOR), Hiroshima University; Department of Physics, IIT Madras; K.K.M. College, Jamui (Munger University); Department of Physics, IIT (BHU) Varanasi; Rajkiya Mahila Degree Mahavidyalaya, Sonpai, Jamui (Munger University)
- **Venue:** arXiv preprint, cond-mat.str-el
- **Identifier:** arXiv:2612.11246
- **Version reviewed:** v1 (submitted 7 Dec 2026; PDF dated 8 Dec 2026), 13 pages, 6 figures, two appendices (A, B).
- **Public:** yes (arXiv).
- **Notices:** The arXiv abstract page (https://arxiv.org/abs/2612.11246v1) was opened on 2026-12-12. It lists only v1, the comment "13 pages, 6 figures", no ancillary files and no correction, withdrawal or other notice.

## 2. Abstract (verbatim)

"We report the synthesis of high-quality GdIn3 single crystals grown by the In-flux method and present a comprehensive investigation of their structural, magnetic, and thermodynamic properties. X-ray diffraction confirms the cubic AuCu3-type structure (space group Pm3̄m). DC magnetic susceptibility measured along B ∥ [100] reveals a sharp cusp at the Néel temperature TN ≈ 46 K, confirming long-range antiferromagnetic order. Curie–Weiss analysis yields µeff ≈ 7.99 µB per Gd3+ ion, and a negative Weiss temperature θCW = −105.16 K, confirming dominant antiferromagnetic exchange. The molecular-field analysis incorporating competing nearest-, next-nearest-, and third-nearest-neighbor exchange interactions (J1, J2, and J3) provides a consistent phenomenological description of the experimentally determined characteristic magnetic temperatures and the reported C-type antiferromagnetic ground state. Isothermal magnetization at T = 2 K exhibits a distinct low-field anomaly near Bsf ≈ 0.5 T, consistent with a spin-flop-like transition involving a field-induced reorientation of the antiferromagnetic sublattice moments. Specific heat measurements display a well-defined λ-type anomaly at TN, with the recovered magnetic entropy approaching R ln(2S + 1) = R ln 8, confirming the full degeneracy lifting of the S = 7/2 multiplet. An analysis of the low-temperature magnetic specific heat suggests a finite magnon excitation gap of ∆/kB ≈ 28.45 K."

## 3. Structure

| Part | Location | Content |
|---|---|---|
| I Introduction | pp. 1-2 | RT3 compounds, RKKY, CEF; RIn3 family; earlier GdIn3 work [15-18]; aims. |
| II A Experimental details | p. 2 | Self-flux growth "as reported in earlier studies"; powder XRD (PANalytical, Cu Kα), FullProf; Laue orientation; MPMS3 SQUID (±7 T, 2-300 K); PPMS heat capacity. |
| II B Computational details | pp. 2-3 | VASP PAW, GGA-PBE + SOC; NM phase with Gd 4f in core (220 eV, 15×15×15 k); C-type AFM in 2×2×1 supercell with 4f explicit (360 eV, 9×9×15 k); band unfolding. |
| III A XRD and structure | p. 3 | Rietveld fit, AuCu3 type, Laue on (100), SEM image, Brillouin zone. |
| III B Electronic band structure | p. 3 | Metallic multiband; linear crossing along Γ-X "protected by C4z"; AFM unfolded bands; 4f manifold at -4 to -5 eV and +0.3 to +1.0 eV; Dirac crossing "persists". |
| III C DC magnetization | pp. 4-7 | χ(T) at 0.01-5 T along [100]; cusp at 46 K; plateau at B ≥ 1 T as spin-flop signature; "weakly first-order"; Bc′ = MS/χ(TN) ≈ 78 T; high-field study [15] (32 T); Curie-Weiss fit; f = 2.29; Hamiltonian Eq. (2); J1-J2-J3 molecular-field analysis Eqs. (3)-(9); M(B) isotherms; kink at 0.4-0.5 T; Néel vector rotation; possible E-type state; altermagnetism excluded; skyrmion speculation. |
| III D Heat capacity | pp. 7-9 | λ anomaly at 46 K; Debye-Einstein fit (γ = 19.18); entropy; low-T γ = 33.18 and β = 4.4, θD = 121 K; MFT jump 20.15 J/mol K exceeded; gap fit Eq. (19); ∆ = 28.45 K; Bc = ∆/gµB ≈ 21.18 T compared with 32 T; Goldstone discussion; MFT simulation of Cmag. |
| IV Summary | pp. 9-10 | Restates results; J3 = −0.00842 meV, J1 + 2J2 = 0.15507 meV; two Sommerfeld coefficients. |
| Appendix A | pp. 10-11 | Molecular-field expressions for TN and θCW; structure factors γn; solution for j3 and j1 + 2j2. |
| Appendix B | p. 11 | C-type vs G-type energy condition. |
| Acknowledgment | p. 11 | Funding; states ChatGPT used for language editing. |
| References [1]-[72] | pp. 12-13 | |

## 4. Figures, tables and numbered equations

- **Fig. 1** (p. 2): (a) Rietveld-refined powder XRD (a = 4.606(1) Å, RB 4.11%, RF 4.95%), optical photo inset; (b) structure; (c) Laue pattern on (100); (d) SEM image; (e) Brillouin zone. Supports structure and single-crystal claims.
- **Fig. 2** (p. 3): (a) NM band structure and atom-resolved DOS; (b) unfolded AFM bands and DOS, red box on occupied 4f. Supports metallicity, Dirac-crossing and 4f claims.
- **Fig. 3** (p. 4): (a) χ(T) at 0.01-5 T along [100], with labels "L⊥B" (high field) and "L∥B" (low field); (b) χ(T) and 1/χ at 0.1 T with Curie-Weiss fit (µeff = 7.99 µB, θp = −105.16 K). Supports TN, Curie-Weiss values and the spin-flop interpretation.
- **Fig. 4** (p. 5): (a) M(B) along [100], 2-60 K up to 7 T; (b) low-field enlargement 0-1 T; (c) cartoons of C-type and E-type structures. Supports the low-field anomaly.
- **Fig. 5** (p. 6): cartoon of Néel-vector rotation from C-type to hypothetical E-type.
- **Fig. 6** (p. 8): (a) Cp(T) at B = 0 with Debye-Einstein fit (Eq. 13); inset Cp/T vs T² with linear fit (Eq. 15) over roughly T² = 4-42 K²; (b) Cmag/T and Smag/R, with a dotted line labelled ln(8); (c) low-T Cmag (log temperature axis, 2 to about 14 K) with "T³ fit" and "Magnon fit", ∆ = 28.45 K; (d) Cmag with mean-field simulation. Supports entropy, jump, gap claims.
- **Eq. (1)**: Bc′ = MS/χ(TN). **Eq. (2)**: spin Hamiltonian with Deff. **Eq. (3)**: exchange Hamiltonian. **Eqs. (4)-(5)**: MFT TN and θCW for C-type. **Eqs. (6)-(9)**: C-over-G condition and J2 interval. **Eqs. (10)-(16)**: heat-capacity models; θD from β. **Eq. (17)**: MFT jump. **Eq. (18)**: magnon dispersions. **Eq. (19)**: Cmag = γT + βm T^n e^(−∆/T). **Eqs. (20)-(23)**: MFT ordered moment and Cmag. **Eqs. (A1)-(A18), (B1)-(B8)**: appendix derivations.
- No tables.

## 5. Methods summary

- **Samples:** GdIn3 single crystals by In self-flux "as reported in earlier studies [15, 16, 19, 20]". Starting-material purity, ratios, temperature profile, flux removal, crystal size and mass are not stated. Number of crystals measured is not stated.
- **Structure:** powder XRD at room temperature (PANalytical X'Pert PRO, X'Celerator, 40 kV / 30 mA, Cu Kα); Rietveld in FullProf; Laue back-reflection with W source; SEM image. No composition measurement (EDX/WDX) is reported, though the text says composition was "verified via powder XRD".
- **Magnetization:** MPMS3 SQUID, ±7 T, 2-300 K, B ∥ [100] only. Sample mass, shape, demagnetization correction, ZFC/FC protocol, sweep direction and hysteresis checks are not stated. The Curie-Weiss fitting range is not stated (the plotted fit line spans roughly 60-300 K in Fig. 3b).
- **Heat capacity:** PPMS (relaxation method assumed, not stated), B = 0 only. Sample mass, addenda, temperature range of the low-T fits, fit weights and parameter uncertainties are not stated. Phonon background from a Debye + Einstein fit in the paramagnetic region; Cmag = Cp − fitted background; Smag by integration from (presumably) 2 K.
- **Analysis:** molecular-field J1-J2-J3 model fixed by TN and θCW; Bc′ estimate; gap fit with Eq. (19) for n = 3 and n = −1/2; MFT Cmag simulation with S and TN as inputs.
- **DFT:** VASP PAW, PBE + SOC; NM with 4f in core; AFM C-type in 2×2×1 supercell with 4f explicit. No Hubbard U is mentioned; smearing, convergence tests and lattice parameter source are not stated.
- **Statistics:** no uncertainties on any fitted value except the lattice parameter; no goodness-of-fit numbers beyond RB, RF.

## 6. Supplementary material

None is referred to in the text, and none is listed on the arXiv page (no ancillary files). Nothing is missing.

## 7. Data and code availability

No statement on data or code availability.

## 8. Headline claims

1. High-quality single crystals grown by In flux (Abstract; Sec. II A) — tier 1.
2. Cubic AuCu3 structure confirmed by XRD (Abstract; Fig. 1) — tier 1.
3. Cusp at TN ≈ 46 K confirms long-range AFM order (Abstract; Fig. 3) — tier 1.
4. µeff ≈ 7.99 µB, θCW = −105.16 K (Abstract; Fig. 3b) — tier 1.
5. GdIn3 is a frustrated antiferromagnet, f ≈ 2.29 indicating "considerably high frustration" (Title; Sec. III C) — tier 2.
6. Molecular-field J1-J2-J3 analysis gives a consistent description of TN, θCW and C-type order (Abstract; Sec. III C; App. A, B) — tier 1.
7. Low-field anomaly at Bsf ≈ 0.5 T consistent with a spin-flop-like reorientation; compelling evidence for field-induced Néel vector rotation (Title; Abstract; Fig. 4b) — tier 2.
8. λ anomaly at TN; entropy approaching R ln 8 (Abstract; Fig. 6) — tier 1.
9. Gapped magnon spectrum, gapless spectrum ruled out, ∆/kB ≈ 28.45 K (Title; Abstract; Fig. 6c) — tier 3 (a 28 K anisotropy gap in an L = 0 Gd3+ Heisenberg magnet with a 0.5 T spin flop would exceed the expected scale by far).

## 9. Open questions

- Q-1. What fitting range and uncertainties lie behind θCW = −105.16 K and µeff = 7.99 µB, given that the exchange constants depend directly on θCW?
- Q-2. Is the 0.4-0.5 T anomaly hysteretic, and does it depend on field direction ([110], [111])? Only B ∥ [100] is measured.
- Q-3. If the spin flop is at 0.5 T, the k = 0 magnon gap implied by standard easy-axis AFM theory is gµB·0.5 T ≈ 0.67 K; how is this reconciled with ∆ = 28.45 K?
- Q-4. The paper's own relation Bc = ∆/gµB gives 21.18 T; the cited transition is at 32 T. Is a 34% (or 51%) difference "close agreement"?
- Q-5. The inset of Fig. 6(a) fits Cp = γT + βT³ over about 2-6.5 K with β = 4.4 mJ mol⁻¹ K⁻⁴ (θD = 121 K), while the paramagnetic fit gives θD ≈ 170 K. Is the extra T³ term magnons, which would contradict a 28 K gap?
- Q-6. What is the blue "T³ fit" in Fig. 6(c): which function, which free parameters, which range? It shows a large constant offset at 2 K.
- Q-7. Why are there two Sommerfeld coefficients (19.18 and 33.18 mJ mol⁻¹ K⁻²), and which is physical?
- Q-8. The dotted line labelled ln(8) in Fig. 6(b) appears at Smag/R ≈ 2.0, while ln 8 = 2.079. Where does Smag/R stand at TN and at 300 K?
- Q-9. In the NM calculation the 4f electrons are in the core; in the AFM calculation they are valence. Is the "emergence" of 4f bands in the AFM phase then a consequence of the method rather than of magnetic order?
- Q-10. No Hubbard U is used for Gd 4f; are the unoccupied 4f states at +0.3 to +1.0 eV a GGA artefact?
- Q-11. The text says "we have not performed additional spin-polarized DFT calculations", yet an AFM calculation with explicit 4f electrons is necessarily spin-polarized. What was done?
- Q-12. Refs. [15]-[17] are described as studies on polycrystalline GdIn3 and [17] as neutron powder diffraction; the titles of [16], [18], [19] and the record of [17] refer to single crystals. Is the description accurate?
- Q-13. Bc′ = MS/χ(TN) with χ(TN) = 0.0527 emu mol⁻¹ gives 74 T, not 78 T. Which value is meant?
- Q-14. Several reference records look wrong (e.g. [43] title, [57] identifier, [61] volume and year, [71] title, [16] page). Are these the intended works?
- Q-15. The Acknowledgment names "ChatGPT (OpenAI, GPT-6)" for language editing. This is noted as a disclosure only; no text addressed to reviewers or AI systems was found in the paper.

## 10. Summary

The paper grows GdIn3 single crystals from indium flux, confirms the cubic structure and measures magnetization along [100] and zero-field heat capacity. It finds antiferromagnetic order at 46 K, a Curie-Weiss temperature of −105 K, and fits a three-neighbour molecular-field exchange model to these two temperatures. At 2 K the magnetization shows a small anomaly near 0.5 T and the susceptibility above 1 T becomes flat, which the authors read as a spin-flop rotation of the Néel vector. The heat-capacity peak at TN and the magnetic entropy are analysed, and a fit to the low-temperature magnetic heat capacity is used to claim a magnon gap of 28.45 K, which the authors link to a 32 T transition reported earlier. DFT calculations show a metallic band structure with a Dirac-like crossing and localized Gd 4f states.
