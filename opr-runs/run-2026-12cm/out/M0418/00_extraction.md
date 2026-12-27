# Extraction: arXiv:2611.33429v2

## 1. Bibliographic header
- Title: Dancing dervishes, spinning skirts and whirling waves
- Authors (as printed): Paul R. Kaneelil, Sifan Yin, L. Mahadevan
- Server: arXiv cond-mat.soft, arXiv:2611.33429v2 (v1 24 Nov 2026, v2 1 Dec 2026; PDF dated 2 December 2026). Publicly available, CC BY-NC-ND 4.0.
- Notices on the landing page (https://arxiv.org/abs/2611.33429v2): no correction or withdrawal notice seen.
- Scope check: the paper reports new measurements (spinning-sheet experiments with 3D profilometry), so it is in scope.

## 2. Abstract (verbatim)
"Inspired by the patterns seen in the tunic of a whirling dervish or the long skirt of a Kathak dancer, we study the emergence of dynamical patterns in a soft heavy spinning elastic sheet. Using experiments, we show that the initially draped sheet can pass through three archetypal states as it rotates: a gravity-dominated draped rotation state, a flat state, and finally a whirling state marked by retrograde rotation of wavy patterns relative to the rotating frame. A minimal theory shows how gravity-induced curvature renormalizes the elastic stiffness and gives rise to a whirling resonance frequency that is a fractional-power geometric mean of elastic and gravitational frequency scales, and is independent of the sheet thickness in the gravity-dominated limit. Our experiments and theory yield a phase diagram for the dynamical states of spinning sheets, illustrating how externally induced geometry can qualitatively transform the stability of elastic continua."

The listing abstract is the same (with LaTeX \emph markup).

## 3. Figures, tables, equations
- Fig. 1 (p.1): photographs of a dervish and a Kathak dancer; caption gives 0.7 to 1.33 Hz.
- Fig. 2 (p.2): profilometry reconstructions and kymographs. Colour scales: (b-d) -25 to 25 mm; (e-f) -40 to 15 mm. (e)i shows m = 4 draped.
- Fig. 3a (p.3): Ωs/Ω vs So, with hysteresis inset. Whirling-branch values from about 0.08 to 0.5 (read ±0.02 from the embedded raster).
- Fig. 3b (p.3): So_c^w vs Gr/ε; 4 HDPE, 3 rubber, 10 VPS points; open circles are theory ×5.5. Fit b ≈ 0.60, R² = 0.99, for Gr/ε > 2.5e3; dashed 2/3 with c2 = 6.6.
- Fig. 4 (p.5): phase diagram, So = c1 Gr (c1 = 35) and So = c2 (Gr/ε)^(2/3) (c2 = 6.6); cross-sections at ε ≈ 0.004 and 0.0125.
- Fig. S1 (SI p.4): bending, stress and shell fractions of λ; stress ≈ 0.57.
- Fig. S2 (SI p.5): So_c^f vs Gr; fitted exponent 0.90, R² = 0.7; c1 = 35.
- Eq. (1) linear shallow-shell operator; Eq. (2) cubic; Eq. (3) So_c = c2 (Gr/ε)^(2/3); Eq. (4) Ω_c = √c2 (E g² / (12(1-ν²) ρ R⁴))^(1/6).
- SI S4-S29: von Kármán equations, base state (S11-S19, bending neglected in S18), perturbation (S20-S29).
- SI video description: Gr ≈ 17, ε ≈ 0.02: draped So ≈ 72, flat So ≈ 972, whirling So ≈ 3600.

## 4. Methods
- Materials: HDPE h = 0.42 mm, ρ = 968.8 kg/m³, E = 1.3 GPa (measured), ν = 0.46 [14]; natural rubber h = 1.57 mm, ρ = 920, E = 1.9 MPa, ν = 0.5; VPS h = 0.5, 0.65, 1.3 mm, ρ = 1070, E = 0.2 MPa, ν = 0.5 (p.1-2).
- R ∈ [5, 12] cm; clamp radius 1.6 cm; 9 V DC motor; Fourier transform profilometry (Yaber Y30 projector, Phantom v7.3 camera); only an annular region reconstructed.
- Fig. 3b legend radii: 5, 6, 7, 8, 9.5, 10, 12 cm.
- Theory: m = 2, ν = 0.5, α = 0.2; MATLAB eigenvalue solution.
- Left unstated: number of sheets and runs; how Ω was measured and its uncertainty; camera frame rate; profilometry resolution and calibration; sweep step and dwell time; the criterion for the flat and whirling onsets; meaning of the error bars in Figs. 3b and S2; source of E for rubber and VPS; which data are sequence 1 or 2; whether the theory's base state includes bending.

## 5. Supplementary material
Supplementary Information is appended to the PDF (5 pages). The SI video is referred to (p.2) but was not supplied; the arXiv listing shows no ancillary files.

## 6. Data and code availability
Code for the numerical results at https://github.com/paulkaneelil/rotatingSheets; no data statement. The repository was not opened (this session's GitHub access is scoped to another repository).

## 7. Headline claims
1. Draped sheet can pass through draped, flat and whirling states (abstract). Tier 1.
2. Whirling is marked by retrograde rotation of wavy patterns (abstract). Tier 1.
3. Gravity-induced curvature renormalizes stiffness and gives a whirling resonance (abstract; Eqs. 1-3). Tier 2.
4. Resonance frequency is a fractional-power geometric mean, independent of thickness (abstract; Eq. 4). Tier 2.
5. Critical whirling So follows a power law consistent with 2/3 (Fig. 3b). Tier 2.
6. Experiments and theory yield a phase diagram (abstract; Fig. 4). Tier 2.
7. Externally induced geometry can qualitatively transform stability (abstract). Tier 2.

## 8. Open questions
- Q-1 (p.1, p.5): the text says the dancer realizes all three states, but p.5 predicts no flat state for the dancer. Which holds?
- Q-2 (p.4): does the whirling condition survive if the sag-induced stretching stress, dropped in SI S18, is kept?
- Q-3 (p.3): how sensitive is b = 0.60 to the choice Gr/ε > 2.5e3 and to the two R = 9.5 cm points?
- Q-4 (p.5): does the data support the flat-plate plateau at small Gr/ε?
- Q-5 (p.5): is the larger discrepancy really for HDPE rather than rubber?
- Q-6 (p.4-5): are c1 and c2 the same for the three materials?
- Q-7 (p.5): where does the dervish's 0.36 Hz come from?
- Q-8 (p.5): does Re = 1e4 to 1e5 give Ωs/Ω = 0.09 to 0.2?
- Q-9 (SI S9-S10): is the factor 1/So in the stress resultants consistent with the stated scaling?
- Q-10 (SI video): a flat state at So ≈ 972 lies above both predicted thresholds for Gr = 17, ε = 0.02.
