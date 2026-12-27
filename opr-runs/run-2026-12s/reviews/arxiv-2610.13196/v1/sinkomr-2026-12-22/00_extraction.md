# Extraction

## 1. Bibliographic header

- Title: Graphene double quantum dot as a solid-state two-level system in the THz range
- Authors (as printed): Alexis Wietzke, Solen Coeymans, Benjamin Hue, Simon Messelot, Aurélien Schmitt, Michael Rosticher, Kenji Watanabe, Takashi Taniguchi, Jerome Tignon, Sukhdeep Dhillon, Rebeca Ribeiro, Audrey Cottet, Matthieu Delbecq, Takis Kontos, Juliette Mangeney
- Server: arXiv, cond-mat.mes-hall. Identifier arXiv:2610.13196, version v1 (9 Oct 2026). Public.
- Landing page https://arxiv.org/abs/2610.13196v1 : no withdrawal, correction or retraction notice; no ancillary files seen.

## 2. Abstract (from the PDF)

Matter-based two-level quantum systems are fundamental building blocks of quantum technologies, underpinning applications in quantum computing, simulation, communication, and sensing. Today, most of these two-level quantum systems, including Rydberg atoms, trapped ions, superconducting circuits, molecules, and quantum dots, involve transition frequencies in microwave or optical domains. However, extending their transition frequency to the THz spectral range could provide numerous benefits, leveraging the unique properties of THz radiation. Here, we show that an hBN-encapsulated graphene double quantum dot realizes a two-level system with a transition frequency in the THz spectral range. Using low-temperature transport spectroscopy in the dark combined with modeling based on nonequilibrium Green’s function formalism, we demonstrate the formation of an artificial molecule, featuring bonding and antibonding states separated by an energy of up to 0.6 meV, corresponding to a resonance frequency of ∼0.145 THz. This approach provides direct access to important parameters of open double quantum dot systems, including tunneling rates, offering a practical alternative to conventional techniques such as photon-assisted tunneling, which are challenging to implement at THz frequencies. The realized 2D-material-based THz two-level system, compatible with direct on-chip integration, could serve as a key building block for future THz quantum technologies. Furthermore, by involving a single-electron transition, coupling these devices to a THz resonator could enable the exploration of ultra-strong light-matter interactions at the fundamental limit of a single transition coupled to a single cavity, beyond the reach of existing THz quantum systems based on collective transitions.

The listing abstract reads the same apart from typesetting.

## 3. Figures, tables, equations

- Fig. 1 (p. 6): A schematic; B SEM, 200 nm scale bar; C Coulomb peaks along ε1, ε2 at V_DS = 0.465 mV; D stability diagram, V_DS = 0.465 mV, Vt = -0.27 V, regions I and II. In B, read at 600 dpi: dot centre distance ≈ 180 ± 10 nm, dot diameter ≈ 105 ± 10 nm, neck width ≈ 30 ± 8 nm (text: 130 nm, 40 nm).
- Fig. 2 (p. 8): A stability diagram with model white lines; B schematic; C G_diff(V_DS, ε_avg) at ε_δ = 0, Vt = -0.246 V (large diamond half-height ≈ 1.8-2.0 mV read; small diamond ≈ 0.5-1 mV); D triangles at Vt = -0.25 and -0.28 V.
- Fig. 3 (p. 12): A one triangle pair, V_DS = 0.66 mV, Vt = -0.27 V, centred (4.536 V, 6.713 V); B detuning cut with Stoof-Nazarov and Green's-function curves (peak ≈ 5.85 ± 0.1 nA at ε_δ ≈ -0.03 meV; half width at half maximum ≈ 0.43 meV); C average-energy cut (maxima ≈ 6.4 and 6.0 nA; bar "E_m+2t" spans -0.6 to +0.6 meV).
- Eq. 1 (p. 10): I(ε_δ) = (e/h) Γ_R t² / [ε_δ² + Γ_R²/4 + t²(2 + Γ_R/Γ_L)].
- Eq. 2 (p. 10): G12 = t / [(ω-ε1+iΓ_L/2)(ω-ε2+iΓ_R/2) - t²].
- Eq. 3 (p. 11): I = (2e/ħ) ∫dω/2π (f_L - f_R) Γ_L Γ_R t² / |...|².
- Eq. 4 (p. 11): closed form of Eq. 3 with digamma functions, prefactor 2e/h.
- Values: E_CL = 1.83, E_CR = 2.54, E_m = 0.41 meV (p. 7); E_m = 0.60 meV (p. 9); white-line t ≈ 0.15 ± 0.05 meV (p. 7); SN estimate t = 0.22, Γ_R = 0.44 meV, Γ_L ≫ Γ_R, f = 0.107 THz (p. 10); Green's-function fit t = 0.30 ± 0.025 meV, f = 0.145 ± 0.012 THz (p. 11), Γ_L = 0.04, Γ_R = 0.28 meV (p. 11); kT ≈ 25 µeV; level spacing ≈ 1.7 meV (p. 7).

## 4. Methods

- Sample: one hBN/graphene/hBN etched DQD device appears in the data ("The studied devices", p. 4, plural; number of devices not stated). Bottom hBN ≈ 10 nm, top ≈ 50 nm; SiO2 285 nm; HSQ e-beam lithography, CHF3/O2 RIE; 1D edge contacts (p. 14).
- Measurement: DC transport in a 3He cryostat, base 280 mK (p. 5).
- Analysis: capacitance model for lever arms; charge-basis Hamiltonian for white lines (p. 14, details in Supplementary); SN fit restricted "essentially" to the right side; Green's-function fit over the full range.
- Unstated: lever arms; bias-voltage drop and source/drain potentials relative to ε_avg used in Eqs. 3-4; fit parameters and procedure (free offsets, weights), how the ± on t was obtained; measurement circuit and current calibration; number of devices; which triangle pairs were examined.
- Sample lists: abstract "an hBN-encapsulated graphene double quantum dot"; results "The studied devices"; conclusion "a DQD formed in an hBN/graphene/hBN heterostructure". Figures show data from one device geometry, in several gate regions.

## 5. Supplementary material

None supplied; none in the PDF (22 pages) or as arXiv ancillary files. Referred to for: electrostatic model and lever arms (p. 7), E_m = 0.60 meV (p. 9), white-line Hamiltonian (pp. 7-8, 14), derivation of Eq. 4 (p. 11).

## 6. Data and code availability

"All data and code needed to evaluate and reproduce the results in the paper are present in the paper and/or the Supplementary Materials." (p. 22)

## 7. Headline claims

1. An artificial molecule with bonding and antibonding states forms (abstract, p. 7) - tier 2.
2. The splitting is up to 0.6 meV, 0.145 THz (abstract, p. 11) - tier 3.
3. The device realizes a two-level system with a THz transition frequency (abstract, conclusion) - tier 3.
4. The approach gives direct access to tunneling rates of open DQDs (abstract, pp. 11, 13) - tier 2.
5. Coupling to a resonator could enable single-transition ultra-strong coupling (abstract, conclusion) - tier 3.

## 8. Open questions

- Q-1: Is Eq. 1's prefactor consistent with Γ and t given as energies? (p. 10)
- Q-2: Why do Eqs. 3-4 carry a factor 2 when the theory is stated to be spinless? (p. 11)
- Q-3: Where do the source and drain potentials sit relative to ε_avg in the fit, and how does t depend on it? (p. 11)
- Q-4: Is the fit unique in (t, Γ_L, Γ_R)? (p. 11)
- Q-5: Is the 1.2 meV bar in Fig. 3C a half width or a full width? (pp. 12-13)
- Q-6: Is 0.145 THz above all earlier condensed-matter two-level systems? (p. 11)
- Q-7: What does ref 37 report? (p. 3)
- Q-8: Does d ≈ 230 nm, measured on a single dot, apply to this DQD? (p. 13)
- Q-9: Do the SEM dimensions match the stated 130 nm and 40 nm? (p. 6)
- Q-10: The interdot Coulomb energy E_m equals 2t; what is the effect of neglecting it? (p. 10)
- Q-11: Is the Supplementary Material available? (p. 7)

No text addressed to a reviewer or an AI system was found.
