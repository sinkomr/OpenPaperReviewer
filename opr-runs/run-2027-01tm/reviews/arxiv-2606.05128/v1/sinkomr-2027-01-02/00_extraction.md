# Extraction

## 1. Bibliographic header

- Title: Quantum Hall effect in vacancy-engineered β-Ag2Te
- Authors: Mizuki Ohno, Veronica Show, Reiley Dorrian, Joseph Falson
- Venue: arXiv, cond-mat.mes-hall. Identifier arXiv:2606.05128, version v1 (3 Jun 2026), 16 pages. Publicly available.
- Landing page https://arxiv.org/abs/2606.05128v1 (fetched 2027-01-02): no correction, withdrawal or retraction notice; no ancillary files.

## 2. Abstract (verbatim from the arXiv listing; the PDF abstract is the same text)

"Accessing surface quantum transport in topological insulators is hampered by residual bulk conduction arising from lattice defects. Here, we demonstrate a novel synthesis pathway for realizing high mobility β-Ag2Te thin films where surface transport is dominant. An in-situ vacancy engineering step as part of the molecular beam epitaxy growth process acts to modify the stoichiometry and suppress donor-type defects, enabling continuous tuning of the sheet carrier density over more than an order of magnitude through the charge-neutrality point without an external gate electrode. In the lower-carrier-density films, a fully developed ν = 1 quantum Hall state is observed, and Landau-level energies extracted across samples collapse onto the E_N = v_F √(2eℏNB) relation, providing evidence for the massless Dirac dispersion of the top and bottom surface states. These results establish stoichiometry-driven vacancy engineering as a versatile lithography- and gate-free approach to accessing quantum Hall transport in epitaxial topological-insulator thin films."

## 3. Figures, tables, equations

- **Fig. 1 (p.3).** (c) XRD 21–29° for 0–15 min Te cap; (d) 2d(20-2) from about 7.377 Å (0 min) to 7.434 Å (16 min), ±0.002 Å read; (e) Rxx(T); (f) n2D(1.8 K) against cap time: about 1.3e13 cm^-2 (0 min) falling to about 3e11 (12 min), two-carrier points from about 12.5 min.
- **Fig. 2 (p.6).** (a–d) Rxx, Ryx to 14 T. 0, 5, 8, 11 min and 12, 13, 15 min. Read values: 11 min and 12 min Ryx reach −25.8 ± 0.2 kΩ and Rxx falls to 0 ± 0.1 kΩ; 8 min high-field Ryx ≈ −8.45 ± 0.1 kΩ (h/3e² = 8.60); 5 min flat part ≈ −4.8 ± 0.1 kΩ (h/5e² = 5.16). (e) µ against n2D, peak about 6–7e3 cm²/Vs near 0.9e12 cm^-2; guide lines µ∝n and µ∝n^-0.5; literature points.
- **Fig. 3 (p.8).** 8 min sample. SdH to 50 K; BF = 17 T; m_eff = 0.061 m0; τq = 96 fs; Rxx against B cosθ; BF(θ) to 60°.
- **Fig. 4 (p.9).** (a) BF(n2D), (b) m_eff(n2D), (c) τq(n2D), (d) E−E_DP(n2D), (e) n2D,QHE against n2D (0–2.5e12), (f) E−E_DP against plateau field B for ν = 3, 5, 7, with four dotted curves labelled N = 1–4.
- **Eq. (1) (p.10).** E_N = v_F √(2eℏ|N|B).

Exact values of Fig. 4 were taken from the vector paths of the PDF (`pdftocairo -svg`, axis calibration from the tick marks); they are listed in `05_methods.md`.

## 4. Methods

- Growth (p.12): MBE on Si(111), Ag/Te flux ratio about 2, 120 °C, ≈13 nm, ≈0.04 Å/s; Te cap at room temperature 0–16 min; CaF2 (~10 nm) and Ge (~5 nm) caps.
- XRD: Cu Kα θ–2θ. Transport: PPMS, 14 T, 1.8 K, 2 × 5 mm rectangular pieces, six indium/Al contacts, (anti)symmetrization.
- Analysis (p.13): ν from SdH minima; Lifshitz–Kosevich mass and Dingle time; E−E_DP = ℏ v_F k_F with sample-specific v_F = ℏk_F/m_eff, k_F = √(2eB_F/ℏ).
- Sample lists: abstract "lower-carrier-density films"; results "All films we report are β-Ag2Te films of 13–15 nm thickness"; Fig. 1 shows many samples at cap times 0–16 min; Fig. 2 shows seven; Fig. 3 one (8 min) plus several in 3(f); Fig. 4 "all measured samples" (31 points in 4(a), 27 in 4(b,d)); conclusion gives no list.
- Not stated: number of samples; how n2D was fitted (field range); Hall-bar voltage-probe geometry; how the field of a QH plateau was chosen; uncertainties on any quantity; how B_F was obtained for high-density samples; composition measurement.

## 5. Supplementary material

None supplied and none in the arXiv files. The text refers to Supplementary Notes S1, S2, S3, S6, S7, S8, S9, S12.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. High-mobility films with dominant surface transport by a new synthesis pathway (abstract). Tier 2.
2. The Te step modifies stoichiometry and suppresses donor defects (abstract). Tier 2.
3. Continuous gate-free tuning of n2D over more than an order of magnitude through neutrality (abstract). Tier 2.
4. Fully developed ν = 1 QH state (abstract). Tier 2.
5. LL energies collapse onto E_N = v_F√(2eℏNB) (abstract). Tier 2.
6. Evidence for massless Dirac dispersion of top and bottom surfaces (abstract). Tier 2.
7. Versatile stoichiometry-driven gate-free route to QH transport (abstract). Tier 2.
8. Dissipationless QHE attributable to Dirac surface states (conclusion). Tier 2.

## 8. Open questions

- Q-1: Do the dotted curves of Fig. 4(f) follow Eq. (1) with one v_F? (p.9–10)
- Q-2: Do m_eff and E−E_DP in Fig. 4 scale as √n2D? (p.9)
- Q-3: Does v_F = 4.0×10^5 m/s follow from B_F = 17 T and m_eff = 0.061 m0? (p.7)
- Q-4: What carries the difference between the Hall density and 2eB_F/h? (p.9)
- Q-5: Does reference [32] report that bulk conduction prevented quantization? (p.3–4)
- Q-6: Is µ ∝ n^-0.5 the short-range-disorder exponent? (p.7)
- Q-7: Was the composition measured at any point? (p.4–5)
- Q-8: Is Ryx(B) strictly linear from 0 to 11 min? (p.5)
- Q-9: Why does the Fig. 2(e) legend list a triangle for [8] while a square is plotted? (p.6)
- Q-10: How were B_F values near 50 T obtained for films whose Fig. 2(a) trace shows no oscillations? (p.9)
- Q-11: Why are ν = 1 plateaus absent from Fig. 4(f)? (p.9)
- Q-12: References [30] and [36] are the same work; [53] has no year. (p.15–16)

No text addressed to a reviewer or an AI system was found.
