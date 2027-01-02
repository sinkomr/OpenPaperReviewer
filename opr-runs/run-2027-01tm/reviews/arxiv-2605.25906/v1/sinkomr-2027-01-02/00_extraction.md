# Phase 0: Extraction

## 1. Bibliographic header

- Title: Substitution modulated transition from semimetal to superconductor in ZrTe2−xSex with coexistence of nontrivial electronic topology
- Authors: V. M. Fim, C. F. Schuch, L. R. de Faria, L. T. F. Eleno, A. J. S. Machado, F. A. Santos, M. S. da Luz, S. S. Tsirkin
- Server: arXiv:2605.25906v1 [cond-mat.supr-con], 25 May 2026. Publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2605.25906v1, opened in this run). No ancillary files listed.

## 2. Abstract (arXiv listing, which matches the PDF in content)

This study explores the emergence of superconductivity in high-quality ZrTe$_{2-x}$Se$_x$ crystals, grown via the isothermal chemical vapor transport (ICVT) technique. Resistive, structural, and thermal measurements reveal that substituting Te with Se in the ZrTe$_2$ matrix induces a superconducting state at low temperatures. The critical temperature ($T_c$) exhibits a clear dependence on the selenium concentration, peaking at $x=0.15$ with a $T_c$ of $4.8$ K. Calorimetric data indicates that even a low Se substitution range is capable of modifying both the electronic contribution and the vibrational modes of the crystal lattice. Combined with ab initio calculations and Wannier Hamiltonian interpolation between ZrTe$_2$/ZrSe$_2$, we established an extensive phase diagram mapping the transition from charge density wave (CDW) to the state with coexistence between the Dirac semimetal and superconductivity (SC), up to the semiconductor phase. This coexistence suggests that ZrTe$_{1.85}$Se$_{0.15}$ could be a candidate platform for topological superconductivity, as it hosts a nontrivial $\mathbb Z_2$ invariant, with nonvanishing surface states in its $(001)$ planes.

## 3. Figures, tables and equations

- Fig. 1 (p. 3): 2×2×2 supercell for x = 0.125; Brillouin zone.
- Fig. 2a (p. 5): θ–2θ pattern with five peaks labelled (001)–(005) at 2θ ≈ 26.9, 40.9, 55.5, 71.1, 88.5° (±0.3°); inset rocking curve centred at ω ≈ 13.07°, FWHM 0.05°, called (003) in text and caption. Composition of the sample in the main pattern not stated.
- Fig. 2b (p. 5): ρ/ρ0(T), ρ0 at 5 K. Legend Tc: x=0.15, 4.6 K; 0.10, 4.2 K; 0.20, 3.8 K; 0.07, 3.5 K; 0.30, 2.4 K. Read from the 600 dpi crop: x=0.30 has ρ/ρ0 ≈ 0.89 at 2.0 K, ≈ 0.95 at 2.17 K, ≈ 0.98 at 2.35 K; x=0.07 levels off at ≈ 0.36 at 2 K; x=0.15 drops sharply at ≈ 4.4 K; zero resistance (within noise) for x = 0.10, 0.15, 0.20.
- Fig. 2c (p. 5): ρ(T) of x=0.15 at 0–4000 Oe; normal state ≈ 11.5 µΩ·cm. At 0 Oe, 90 % ≈ 4.35 K, 50 % ≈ 3.95 K, zero ≈ 3.0 K (±0.05 K). Inset M(T) in 10⁻⁴ emu/g, two branches, lower ≈ −4×10⁻⁴ at 2.6 K; measuring field not stated.
- Fig. 3 (p. 5): phase diagram; CDW band x < 0.055, SC dome through points 3.5, 4.2, 4.6, 3.8, 2.4 K; Dirac / trivial semimetal shading, boundary ≈ 0.45; semiconductor x > 1.
- Fig. 4 (p. 5): Cp/T against T², T² up to ≈ 890 K²; legend fit "Cp = 1.7547 + 0.9446T²" (mJ/mol K²), dashed line drawn over T² ≲ 140 K².
- Table I (p. 7): x=0.15: Tc 4.8 K, n(EF) 0.486, β 1.53, ΘD 156.3 K, λ 0.79. x=0.30: 2.4 K, 0.371, 0.94, 201.9 K, 0.58. ZrTe2: none to 1.8 K, 1.1. ZrTe1.75: 3.2 K, 2.1.
- Eqs. 7–10 (pp. 5–6): Debye fit, γ = (2π²/3)k²n(EF), β = 12π⁴Rn/5ΘD³, McMillan with µ* = 0.13.
- Fig. 5 (p. 6): DOS for x = 0, 0.125, 0.25; DOS at EF "from 0.985 to 0.931".
- Figs. 6–8 (pp. 7–9): unfolded and interpolated bands; Fermi surfaces to x = 1.05.
- Fig. 9 (p. 10): 14-layer slab surface states, x = 0, 0.15, 0.3, 1, 2.
- Fig. 10 (p. 10): Wilson loops; (a),(b) x=0.15: Z2 = 1, 0; (c),(d) x=0.45: 0, 0.
- Fig. 11 (p. 10): ELF, x = 0.125.
- Fig. 12 (p. 12): BdG slab spectrum with Δ = 1 meV put in, spin texture, Γ-point levels against Mz.

## 4. Methods

- Samples: ICVT crystals, 1050 °C, 7 days, I2 transport (p. 2). Sample lists: abstract names x = 0.15; p. 3–4 EDS "x = 0.07, 0.10, 0.15, 0.20, and 0.30"; Fig. 2b shows the same five; heat capacity text and Fig. 4 only x = 0.15; Table I x = 0.15 and 0.30. The Fig. 2a inset shows x = 0.10 crystals. Sizes given as 10×10×0.1 mm³ (p. 2) and 12×12×0.5 mm³ (p. 4).
- XRD (Panalytical Empyrean, Cu Kα), EDS (Hitachi SEM), PPMS-9: four-probe resistivity, relaxation calorimetry.
- DFT: GPAW and QE, PBE; vdW-DF3 supercells; Wannier interpolation linear in x; SOC added; WannierTools.
- Unstated: magnetometer, field and protocol for M(T); number of crystals per composition; EDS uncertainty and Zr:(Te+Se) ratio; lattice parameters of any measured crystal; excitation current; calorimetry sample mass; any CDW measurement.

## 5. Supplementary material

Not supplied. The text refers to "Supp. Material [47]" and "Fig. S2"; [47] is a link to a general WannierBerri tutorial repository. No supplement is on arXiv. No headline claim depends on it alone.

## 6. Data and code availability

Computational data: a GitHub repository ("paper-ZrTe2-xSex", linked in the PDF), to be moved to Zenodo after acceptance; experimental data on reasonable request. The repository was not opened.

## 7. Headline claims

1. Se substitution induces superconductivity (abstract) — tier 2.
2. Tc depends on x and peaks at x = 0.15, 4.8 K (abstract) — tier 2.
3. Calorimetry shows Se substitution changes γ and lattice modes (abstract) — tier 2.
4. A phase diagram from CDW through DSM + SC to semiconductor (abstract) — tier 2.
5. ZrTe1.85Se0.15 hosts a nontrivial Z2 invariant and (001) surface states (abstract) — tier 2.
6. It could be a candidate platform for topological superconductivity (abstract) — tier 2.
7. The nontrivial DSM coexists exactly with the SC phase (summary) — tier 2.

## 8. Open questions

- Q-1: Do the Fig. 2a Miller indices match the peak positions? (p. 5)
- Q-2: Which reflection was used for the rocking curve? (p. 4–5)
- Q-3: Does the x = 0.30 curve cross 90 % at 2.4 K? (p. 5)
- Q-4: Which x > 0.3 samples were measured? (p. 4)
- Q-5: What data show a CDW? (p. 4)
- Q-6: Does the Fig. 4 fit agree with Table I for x = 0.15? (pp. 5, 7)
- Q-7: Are the n(EF) values in Table I measured or calculated? (p. 7)
- Q-8: Could a specific-heat jump be seen in Fig. 4? (p. 5)
- Q-9: What superconducting fraction does M(T) imply? (p. 5)
- Q-10: Is Te deficiency excluded as the origin of superconductivity? (pp. 1–4)
- Q-11: Is 4.8 K the 90 % Tc? (pp. 4, 7)
- Q-12: Does the Z2 range in the text (x ≤ 0.45) agree with Fig. 10? (p. 9)
