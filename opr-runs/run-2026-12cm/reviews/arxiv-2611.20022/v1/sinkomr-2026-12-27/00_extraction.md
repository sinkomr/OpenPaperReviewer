# Extraction

## 1. Bibliographic header
- Title: The microscopic origin of the hysteretic hydrogen adsorption in Double Wall Carbon Nanotubes bundles
- Authors: Carlos Cabrillo, Ricardo Fernández-Perea, Felix Fernández-Alonso
- Server: arXiv (cond-mat.mtrl-sci), arXiv:2611.20022v1, submitted 15 Nov 2026, 13 pages; publicly available
- Landing page https://arxiv.org/abs/2611.20022v1: no correction or withdrawal notice; no ancillary files.

## 2. Abstract
In a recent study we reported large hysteretic hydrogen adsorption in samples made out of Double Wall Carbon Nanotubes (DWCNT) at supercritical temperatures (50 K, 77 K and 150 K), a physical behavior of practical interest. Here, we center our efforts in elucidate its physical origin by means of neutron diffraction (ND) and computer simulations. After a detailed theoretical modeling of the ND signal we were able to quantitatively study how the nanostructure of the material reacts to the hydrogen loads. An expansion of the bundle structure with increasing hydrogen load was found. Taking advantage of the translational symmetry of a DWCNT bundle along the nanotube axis, a two dimensional numerical analogue of the system helped us to clarify the microscopic origin of the hysteresis. Two microscopic mechanisms are identified as responsible for the metastable hydrogen adsorption, one structurally static in character, namely, H2-load dependent effective energy barriers between interstitials, the other related to the structural deformation, namely, the opening/closing of the channels between interstitials with increasing/decreasing H2 loads owing to the concomitant bundle expansion/contraction.

(The listing's abstract matches the PDF.)

## 3. Figures, tables, equations
- Fig. 1 (p.5): pristine I(Q), log Q to ~50 Å⁻¹; main peak ~0.30 Å⁻¹.
- Fig. 2 (p.6): pristine data, model, Porod, inelastic terms; peak ≈ 4.0 a.u.; inset: components and a 31-disk bundle.
- Table 1 (p.7): R = 9.65 Å, σp = 0.17, nR = 10⁴, h = 3.6 Å, g = 3.07 ± 0.02 Å, x1w = 0.4, xfn = 0.75.
- Fig. 3 (p.7): loaded I(Q) and fits, 50 K (0.62, 2.3, 3.6, 4.2 MPa) and 77 K (1.4, 2.3, 3.7, 4.6 MPa).
- Fig. 4 (p.8), read from a 300 dpi crop (±0.01 Å): 50 K g = 3.07 (0 MPa) to 3.44 ± 0.12 (4.2 MPa), maximum 3.47 (desorption, 3.4 MPa). 77 K g = 3.07 (0 MPa), 3.15 (1.45 MPa), 3.30 (3.7 MPa), 3.25 (4.6 MPa); no points between 0 and 1.3 MPa.
- Fig. 5 (p.8): 2D-model potential along the C–B line, σ = 1.72 Å: wells −0.080 eV, barrier top +0.025 eV.
- Fig. 6 (p.9): 2D isotherms, rigid (σ = 1.5, 1.72, 1.8 Å) and flexible (σ = 2.1, 2.26, 2.5 Å) at 50, 77, 150 K; Monte Carlo crosses at 50 and 77 K only.
- Fig. 7 (p.10): probability of an above-barrier molecule vs local number: 0, 0, ≈0.11–0.19, ≈0.49–0.60 for 1–4.
- Eq. 6–10 (p.3–4): S(Q), form factors, paracrystal S2D; Eq. 11: σαβ² = (2σR²+σg²)|Rα−Rβ|/(2R+g); Eq. 12 (p.4): fit model (carbon only, plus Porod, exponential, constant).
- p.4 text: lattice constant d = 2(R + (1 − xfn)h + g).
- p.3: ρA = 4/(3√3 dcc²), dcc = 1.42 Å.

## 4. Methods
- Sample: one, MER Corp catalytic DWCNT, "purified, 5 wt% Fe"; 339.35 mg in an Al-foil sachet, TiZr flat cell; dried 5 days under vacuum (p.2). Characterisation in ref [14].
- Instrument: NIMROD (ISIS); Gudrun reduction; inelasticity by exponential plus constant; effective ΔQ/Q = 0.12 (p.3).
- Protocol: pristine at room temperature; ascending/descending H2 pressure ramp at 77 K, then the same at 50 K on the same sachet; nominal maximum 50 bar; 77 K final desorption by vacuum without He purge (p.2, p.7). H2 uptake not measured concurrently (p.2).
- Fit: Mathematica NonlinearModelFit; free Ainst, AP, Ain, γ, bck, σp, g; bundle size and several parameters scanned by hand; BIC and R² (p.4, p.6).
- Atomistic MD: 19 (10,10)@(15,15) DWCNTs, AIREBO, 0.1–10 MPa, 5–800 K, 2–150 ns (p.5).
- 2D MD: 19 disks r = 10.21 Å, 1800 Da, 200×200 Å² box, LJ ε = 2.126 meV (H2–H2), 40 meV (H2–disk), common σ scanned; k = 88.038 meV Å⁻²; Monte Carlo with 13 Å jumps (p.5–6).
- Unstated: equilibration time per experimental pressure point; H2 content in the beam at each point; ortho/para composition; σg; BIC and R² values; fitted values of σp, Ain, γ, bck under load; 2D time step, thermostat, number of runs, meaning of error bars in Fig. 6; temperature and sampling for Fig. 7.

## 5. Supplementary material
Simulation video [50], said to be on the Carbon journal page. Not supplied; no arXiv ancillary files. No published version of this paper was found.

## 6. Data and code availability
No statement.

## 7. Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Hysteretic H2 adsorption at 50, 77, 150 K (earlier study) | abstract | 1 |
| 2 | Bundle expands with H2 load | abstract, §3.2, §4 | 2 |
| 3 | Interstitials shown to be the main adsorption regions | §4 | 2 |
| 4 | 2D analogue clarifies the origin | abstract, §3.3 | 2 |
| 5 | Load-dependent barrier mechanism | §3.4, §4 | 2 |
| 6 | Expansion-driven gate mechanism | §3.4, §4 | 2 |
| 7 | These two mechanisms are responsible for the hysteresis | abstract, §4, title | 3 |

## 8. Open questions
- Q-1 Eq. 12 has no scattering term for adsorbed H2: how much does that bias g? (p.4)
- Q-2 Is g well separated from the exponential and constant background? (p.7)
- Q-3 "~7 %" and "~10 %" of what? (p.7)
- Q-4 Text gives 3.1 Å saturation at 77 K; Fig. 4 shows ~3.26–3.30 Å. (p.7–8)
- Q-5 Is d = 2(R+(1−xfn)h+g) or 2(R+(1−xfn)h)+g? (p.4)
- Q-6 "maximum pair distance of 5.29 Å" with 24 Å tube spacing? (p.6)
- Q-7 x1w = 0.4 and xfn = 0.75 both described as SWCNT proportion. (p.7)
- Q-8 Text "σp = 0.2 and g = 3.2 (see Table 1)"; table 0.17 and 3.07. (p.6)
- Q-9 Is 1800 Da the mass of a (10,10)@(15,15) cell? (p.5)
- Q-10 Would a 0.1 eV barrier give hysteresis on laboratory timescales? (p.9)
- Q-11 Flexible and rigid runs use different σ: what does their comparison isolate? (p.9)
- Q-12 Why does no H2 enter the atomistic bundle? (p.7)
- Q-13 Is the sample's irreversible compaction compatible with reading Fig. 4 as a reversible response? (p.10)
No text addressed to a reviewer or AI system was found.
