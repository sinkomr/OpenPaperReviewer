# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Ambient-Pressure Organic Dirac Electron State in α-(BETS)2AuCl2
- **Authors (as printed):** Takuya Kobayashi, Kazuyoshi Yoshimi, Aoto Nishimoto, Shinji Michimura, Hiromi Taniguchi
- **Venue:** arXiv preprint; arXiv comment: "accepted for publication in J. Phys. Soc. Jpn. (Letter)"; related DOI 10.7566/JPSJ.95.043701 (Crossref: volume 95, issue 4, 2026)
- **Identifier and version reviewed:** arXiv:2602.21398v1 (24 Feb 2026); 5-page letter plus 6-page supplement in one PDF
- **Public:** yes
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2602.21398v1). Crossref lists no update for the published version. The publisher's page refused the request (HTTP 403), so the published text and any notice shown only there were not checked.

## 2. Abstract (verbatim)

"We report an ambient-pressure Dirac electron (DE) state in a new organic conductor, α-(BETS)2 AuCl2 (BETS = bis(ethylenedithio)tetraselenafulvalene). This salt exhibits characteristic transport properties, including large positive in-plane and anomalous negative interlayer magnetoresistance. These signatures closely resemble the high-pressure DE states of α-(ET)2 I3 (ET = bis(ethylenedithio)tetrathiafulvalene). First-principles calculations including spin-orbit coupling identify the electronic state as a quasi-three-dimensional massive Dirac semimetal with residual Fermi pockets. This discovery provides a valuable platform for exploring bulk Dirac fermions without the complexity of high-pressure measurements."

The arXiv listing's abstract matches.

## 3. Figures and tables

- **Fig. 1 (p. 1):** crystal structures of AuCl2 and I3 salts. Lattice (ref. 20, p. 5): a = 9.0953(5), b = 10.7799(6), c = 17.2891(9) Å, α = 103.632(2)°, β = 96.748(2)°, γ = 90.767(2)°, V = 1634.49(15) Å³, Z = 2, R1 = 0.0455, CCDC 2433895. I3 salt at 150 K (ref. 32): V = 1715.94(13) Å³. d001 = 16.672 Å vs 17.463 Å (p. 2).
- **Fig. 2 (p. 2):** (a) in-plane ρ∥(T), (b) interlayer ρ⊥(T), 0, 25, 50, 90 kOe, H ⊥ plane. Read from a 400 dpi crop (about ±3% on a value):
  - ρ∥ at 2 K: 0.064, 0.14, 0.33, 0.90 Ω cm (0, 25, 50, 90 kOe). Zero-field minimum ≈ 0.0144 Ω cm near 45 K.
  - ρ∥ zero field: a discontinuity near 58 K (≈0.0145 below, ≈0.0128 above), and small kinks near 135 K and 260 K.
  - ρ⊥ at 2 K: 4.2, 5.4, 11, 31 Ω cm. At 10 K: 0.76, 0.25, 0.13, 0.12. At 15 K: 0.44, 0.20, 0.13, 0.11. Zero-field minimum ≈ 0.30 Ω cm near 30 K.
  - The 90 kOe trace in (b) is noisy between about 7 and 30 K, with two separated sets of points near 7.5 K and 17–23 K.
  - Room temperature: ρ⊥ ≈ 1.15, ρ∥ ≈ 0.025 Ω cm; ratio stated as ∼46.
- **Fig. 3 (p. 3):** (a) DFT and Wannier bands, E_F = 4.30 eV; (b) Wannier functions; (c) tight-binding scheme; (d) in-plane transfer integrals with SOC. Largest spin-flip element |tb2(↑↓)| = 10.5 meV. No interlayer integral is listed.
- **Fig. 4 (p. 4):** bands with SOC projected on ka at eight kc. Gap ≈ 3–5 meV at each kc; valence maximum up to ≈ +2.5 meV and conduction minimum down to ≈ −2.5 meV relative to E_F.
- **Eq. (1) (SM p. 4):** vF from band derivative. AuCl2: vF = 3.0e4, 8.4e4, 5.4e3 m/s (x, y, z); I3: 2.9e4, 9.2e4, 5.9e2 m/s.
- **Table S1 (SM):** transfer integrals without SOC (meV), AuCl2 / I3: ta1 9.42/9.90, ta2 −18.9/−16.4, ta3 52.6/51.1, tb1 129/138, tb2 152/158, tb3 63.2/65.7, tb4 12.3/18.6.
- **Table S2 (SM):** cRPA interactions; U ≈ 1.36–1.41 eV, V ≈ 0.54–0.61 eV.
- **Fig. S1 (SM):** bands without SOC for both salts. **Fig. S2:** cones at fixed kz (AuCl2 kz/π = 0.69; I3 −1.00).

## 4. Methods

- Crystals: electrochemical oxidation of BETS in chlorobenzene with 5% methanol, TBA-AuCl2 electrolyte (SM p. 1).
- XRD at 150 K, Bruker D8 QUEST ECO, Mo Kα, SHELXT/SHELXL in Olex2 (SM p. 1).
- Resistivity: "standard four-probe method", PPMS, 25 µm Au wires, carbon paste; crystals "455 × 850 × 6 µm3 (for out-of-plane resistivity measurement) and 415 × 220 × 19 µm3 (for interlayer resistivity)" (SM p. 1).
- DFT: Quantum ESPRESSO, PBE, ONCV pseudopotentials, 80/320 Ry, 5×5×3 k mesh, H positions relaxed; Wannier90, four MLWFs; H-wave; RESPACK cRPA (SM pp. 1–2).
- I3 reference parameters: from ref. 12 of the SM, using the 30 K structure (SM p. 2); AuCl2 uses the 150 K structure.
- **Samples:** the SM names two crystal sizes (above), one for each current direction as far as the text says. Abstract, results and conclusion name only the compound. Figure 2 shows one data set per geometry.
- **Not stated:** number of crystals measured and reproducibility; measurement current and excitation; cooling rate; contact geometry; uncertainty from sample dimensions; field sweeps (none shown).

## 5. Supplementary material

Supplied: the 6-page supplement in the arXiv PDF (experimental and computational details, Tables S1–S2, Figs. S1–S2). No arXiv ancillary files. Nothing referenced in the main text is missing. The model parameters and data are said to be in a GitLab repository, which could not be reached from this run.

## 6. Data and code availability

"Crystallographic data … CCDC … No. 2433895. The data supporting the findings of this article are openly available at http://isspns-gitlab.issp.u-tokyo.ac.jp/k-yoshimi/alpha-bets2-aucl2." (p. 5)

## 7. Headline claims

1. Ambient-pressure Dirac electron state realized (abstract, summary), tier 3.
2. Large positive in-plane and negative interlayer magnetoresistance (abstract), tier 2.
3. These signatures closely resemble high-pressure α-(ET)2I3 (abstract, summary), tier 2.
4. Transport findings strongly indicate a Dirac-like state (p. 3), tier 3.
5. Calculations identify a quasi-3D massive Dirac semimetal with residual pockets (abstract, summary), tier 2.
6. AuCl2 alignment enhances interlayer coupling and lowers anisotropy (summary), tier 2.
7. Platform for bulk Dirac fermions without pressure (abstract, summary), tier 2.

## 8. Open questions

- Q-1: Does any measurement distinguish a Dirac dispersion from another small-carrier-number semimetal (Hall, quantum oscillations, field sweeps, angle dependence)? (pp. 2–4)
- Q-2: What is the ≈13% step in zero-field ρ∥ near 58 K? (p. 2)
- Q-3: Which of the two listed crystals is the in-plane one? Both are labelled interlayer/out-of-plane. (SM p. 1)
- Q-4: How many crystals were measured? (SM p. 1)
- Q-5: What is the noise and the double set of points in the 90 kOe ρ⊥ trace? (p. 2)
- Q-6: Was the salt reported before (SM ref. 1), and is "new" accurate? (p. 2, SM p. 1)
- Q-7: Do the 150 K (AuCl2) and 30 K (I3) structures make the comparison unfair? (SM p. 2)
- Q-8: Does anion length, not anion alignment, explain the interlayer contraction? (p. 2)
- Q-9: Is α-(BETS)2I3 really the only organic conductor studied at ambient pressure for Dirac behaviour? (p. 1)
- Q-10: Where are the interlayer transfer integrals behind |tc max| = 2.28 meV? (p. 3)
