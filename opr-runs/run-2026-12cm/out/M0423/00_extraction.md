# Extraction: arXiv:2611.33007v1

## 1. Bibliographic header

- **Title:** Polar Streams through Active Condensation in Flocks
- **Authors (as printed):** Lauritz Hahn, Xinyu Dou, Ziqi Zhou, Jie Zhang, Marin Bukov, Ricard Alert
- **Venue:** arXiv preprint, cond-mat.soft
- **Identifier:** arXiv:2611.33007, version v1 (24 November 2026)
- **Publicly available:** yes (https://arxiv.org/abs/2611.33007v1)
- **Notices:** none seen on the abstract page (no comment, withdrawal or journal reference). No ancillary files.

## 2. Abstract (verbatim; the listing and the PDF agree)

"Two of the most paradigmatic phenomena in active matter are flocking, where particles align to move collectively, and motility-induced phase separation, where self-propulsion causes particles to condense even without attractive interactions. Here, using experiments on self-propelled Janus colloid dimers, we show that flocks can phase separate to form polar streams. These structures are elongated dense clusters of particles that flock along the stream's long axis, in contrast to the well-known transverse bands that form close to the flocking transition. We use particle-based simulations and hydrodynamic theory obtained through coarse-graining to identify the underlying mechanism, which we call active nematic condensation: Denser regions of the flock develop stronger polar and hence nematic order, which leads to further particle fluxes into the dense region. These results reveal a generic mechanism whereby flocks can condense into streams. Our findings uncover that flocks can be shaped by nematic order, which is usually not accounted for in the standard Toner-Tu equations. More broadly, our work shows that collective motion and phase separation can not only coexist but also cooperate in active matter."

## 3. Figures, tables and equations

- **Fig. 1 (p. 2), experiment.** a,b: cell and dimer sketch. c: dimers (20 µm bar). d: stream image (100 µm bar). e: chains (20 µm bar). f: PIV field. g: area-fraction map. h: speed distributions, outside peak ≈ 6.5 ± 0.5 µm/s, in-stream peak ≈ 14.5 ± 0.5 µm/s. i: area-fraction distributions, peaks ≈ 0.17 ± 0.01 and ≈ 0.38 ± 0.01. j,k: stream/band sketches. l: segmentation and stream angle. Text values (p. 3): speed ratio 1.95 ± 0.07, area-fraction ratio 2.33 ± 0.06, ψs = 6.7° ± 1.1°, 4 streams; streams up to ~1 mm long, 100 µm wide.
- **Fig. 2 (p. 3), model sketch.**
- **Fig. 3 (p. 5), simulation.** a: global polarity map with theory flocking line; markers at (φ0, v0) ≈ (0.018,15) ×, (0.053,15) square, (0.175,15) diamond, (0.175,3) star, (0.018,3) circle. b–f: snapshots. g: streaming parameter Σ map with theory streaming line; line minimum v0 ≈ 12.3 µm/s, ends at φ0 ≈ 0.175, v0 ≈ 16. At φ0 ≈ 0.17–0.22 and v0 ≈ 7.5–9, Σ ≈ 0–0.2 (colour reading). h: ψs distributions. i: chain-length distribution, exponent −2.73, lengths up to ≈ 2000 dimers.
- **Fig. 4 (p. 7), theory.** a: polarity growth rate a(φ0). b,c: mechanism sketches. d: contributions to B; P′ positive; polar term down to ≈ −1.6, nematic term down to ≈ −10 µm/s. e: B(v0) with extrapolated zeros at v0 ≈ 12–16 µm/s.
- **Extended Data Fig. 1 (p. 13):** three more experimental streams with masks. **2:** h = 0 simulations (φ0 ≤ 0.12). **3 (p. 14):** global and local order. **4:** aligned-pair energy, no minimum. **5 (p. 15):** g(r); panel c labelled "Stream (v0=15 µm/s, φ0=0.07)". **6:** cluster-cutoff dependence (rcl = 5.0 and 2.7).
- **Table I (p. 17):** Dr = 0.01 s⁻¹, dipoles, frictions, ℓ = 1.5 µm, 2h = 2.49 µm, λ = 120 µm.
- **Equations.** (1),(2) Langevin; (3)–(5) density, polarization, nematic order; (6),(7) flock steady state; (8) effective inverse compressibility B; S.53–S.61 coefficients; S.66–S.74 linear stability (p. 27). S.69a: δpx = a′p0 δρ/(2a − γ²p0²/4Dr).

## 4. Methods

- **Samples (experiment).** 3 µm silica spheres, 6 nm Ti + 5 nm SiO2 on one hemisphere, in deionized water; ITO coverslips with 25 nm SiO2, 120 µm spacer; 10 V, 30 kHz. "covering area fractions of around ϕ0 ≈ 0.17 − 0.22" (p. 1). Abstract: "self-propelled Janus colloid dimers". Results: "for 4 streams". Movie 1: "ϕ0 = 0.22 ± 0.01 and the self-propulsion speed is v0 = 8.44 ± 0.02 µm/s". Figures 1 and Extended Data 1 show data for streams; which of the four streams enter Fig. 1h,i is not stated.
- **Imaging and analysis (p. 11).** 10× and 20× objectives (768 × 576 µm and 384 × 288 µm), "20 ms time resolution", movies "at 17 frames per second". PIV flow field as proxy for orientation. Area fraction: binarize, 159 × 119 grid, "dividing the number of occupied pixels in each grid cell by the pixel count of an isolated dimer". Clusters: threshold at 1.5 × time-averaged value; ellipse fit; stream angle from ellipse axis and mean velocity.
- **Simulations (pp. 11–12).** N = 10⁴, periodic square box, Euler–Maruyama Δt = 10⁻⁵, T = 150 (4 h 10 min), rcut = 8, φ0 ∈ [0.002, 0.23], v0 ∈ [0, 18] µm/s. g(r,φ,θ) from 50 snapshots. Clustering cutoffs rcl = 5.0 (φ ≤ 0.07) and 2.7; clusters ≥ 5 % of particles and ≥ 1.2 φ0.
- **Unstated.** Meaning of the ± values; number of independent cells and preparations; duration and number of frames analysed; PIV window and overlap; how v0 was measured; dimer area A used in φ0; value of the saturation coefficient b used for Fig. 4d,e; fit used to extrapolate B; number of simulation runs per state point; initial conditions.

## 5. Supplementary material

Supplemental Material (S1–S5) is in the PDF. Supplementary Movies 1–7 are referred to and were not obtained (no arXiv ancillary files; the cited Zenodo record does not resolve).

## 6. Data and code availability

"The data and code associated with this manuscript are available under DOI:10.5281/zenodo.23953164." On 2026-12-26, https://doi.org/api/handles/10.5281/zenodo.23953164 returned responseCode 100 (handle not found) and https://zenodo.org/api/records/23953164 returned 404 "The persistent identifier is not registered."

## 7. Headline claims

1. Experiments show polar streams: dense elongated clusters moving along their long axis (abstract; Fig. 1). Tier 2.
2. Flocks can phase separate to form these streams (abstract; Sec. II, III). Tier 2.
3. Streams are distinct from transverse bands (abstract; p. 3). Tier 1–2.
4. The mechanism in the experiments is active nematic condensation (abstract; p. 7). Tier 2.
5. In the coarse-grained theory, B turns negative and nematic terms dominate (Fig. 4). Tier 2.
6. The mechanism is generic to dry flocks (abstract; p. 6, 8). Tier 3.
7. Nematic order shapes flocks and is not in standard Toner–Tu (abstract; p. 6). Tier 3.
8. Collective motion and phase separation coexist and cooperate (abstract; p. 8). Tier 2.

## 8. Open questions

- Q-1 (p. 27): does S.69a follow from S.68b,d? Homogeneous linearisation of Eqs. (4),(5) gives δpx = a′p0 δρ/(2a).
- Q-2 (pp. 6, 25): B contains p0² = a/(b + γ²/8Dr) with b undetermined; what b was used in Fig. 4d,e and the green line of Fig. 3g?
- Q-3 (pp. 5, 28): do the model and theory give streams at the experimental φ0 = 0.22, v0 = 8.44 µm/s?
- Q-4 (pp. 2–3): is there any experimental record of a flock turning into a stream?
- Q-5 (p. 2): in-stream speed (≈ 14.5 µm/s) exceeds the quoted self-propulsion speed 8.44 µm/s; how?
- Q-6 (p. 3): is a PIV velocity magnitude a particle speed in the dilute phase?
- Q-7 (p. 15): Extended Data Fig. 5c calls (15, 0.07) a stream; Movie 5 calls it a uniform flock.
- Q-8 (pp. 5, 28): Fig. 3d is marked at φ0 ≈ 0.05; Movie 5 says it is φ0 = 0.07.
- Q-9 (p. 18): typos in S.14–S.15 (8 for 16; 95 for 96)?
- Q-10 (p. 2): Fig. 1d scale bar versus stated field of view, and stream width versus "100 µm".
- Q-11 (p. 6): "standard Toner-Tu equations include terms only up to second order", yet Eq. (4) has −b|p²|p.
- Q-12 (p. 11): the area-fraction recipe as written gives a dimer count per cell, not a fraction.
- Q-13 (p. 9): does the data DOI resolve?
- Q-14: the paper states that Claude Opus 5.5 and GPT-5.3-Codex were used for code optimization, plotting and documentation (disclosure, p. 8; no text addressed to reviewers found).
