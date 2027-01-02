# Phase 0: Extraction

## Bibliographic header
- Title: Low Loss Superconducting Resonators Enabled by Aluminum Microstructural Engineering and Dielectric Trimming
- Authors: Mahmoud Almansouri, Umar T. F. Alhuwaymel, Ibraheem AlYousef, Albaraa Shafi, Abdullah Albogime, Igor Getmanov, Ahmed Hajr, Atif Shamim
- Server: arXiv:2607.22265v2 [quant-ph], 28 Jul 2026; public. 15 pages.
- Notices: arXiv abstract page fetched; no withdrawal, comment on errors or ancillary files listed. Versions v1 and v2 exist; v2 reviewed.

## Abstract (verbatim)
"Material losses in superconducting circuits fundamentally limit qubit coherence times and resonator quality factors. Most research efforts focus on mitigating losses at circuit interfaces, including metal–substrate, substrate–air, and metal–air interfaces. However, the correlation between TLS and non-TLS losses with the intrinsic properties of the superconducting metal and the dielectric edge smoothness is not well studied. In this work, we link the aluminum film grain size to non-TLS losses and the dielectric trimming profile and roughness to TLS loss; both loss mechanisms are subsequently mitigated. To reduce metal-related losses, we engineer the aluminum microstructure by heating during deposition, increasing grain size and reducing grain boundary density. Beyond mitigating metal losses, we introduce a two-step etching technique, Tropic etching, to suppress dielectric TLS loss by producing an ultra-smooth silicon surface with minimal defects and redeposition. These results lay out the fabrication pathway for aluminum resonators with lower loss, demonstrating two-orders-of-magnitude improvement in quality factor from 6 × 10^4 to 2.3 × 10^6. Since aluminum is the basis for most high-coherence Josephson junctions and dielectric edges are inherent to all common device geometries, the improvements in aluminum microstructure and edge profiling, presented here, can enhance the performance of superconducting quantum devices."

## Figures, tables, equations
- Fig. 1 (p.4): process flow. Caption keeps an unresolved alternative "[using buffered oxide etch (BOE 7:1) / in dilute HF]".
- Fig. 2 (p.4): AFM of four films; colour-scale maxima 53, 57, 117, 226 nm.
- Fig. 3 (p.5): grain-size distributions; labels 102.5, 200.3, 376.5, 570 nm.
- Fig. 4 (p.5): STEM/EDS of 300 °C film; line profile across MA and MS; EDS resolution 20 nm (p.4).
- Fig. 5 (p.6): SEM of four edge profiles. Fig. 6 (p.7): SEM insets of bottom surface, SF6 only vs Tropic; no scale bars.
- Fig. 7 (p.7): frequency vs etch depth: designed 0, unetched 0.27, anisotropic 1.85, Rtropic 3.88, Stropic 4.25 µm; medians 6.32, 6.47, 6.74, 7.12, 7.29 GHz (±0.03, read).
- Fig. 8 (p.8): low-power Qi boxes, log axis (read, ±5%). Unetched RT: median 3.8e4, whiskers 2.5e4–6.1e4; 100 °C 9.3e4; 200 °C 2.7e5; 300 °C 4.0e5, whiskers 2.65e5–4.9e5, one outlier 7.2e5. 300 °C anisotropic 6.2e5 (3.9e5–7.9e5); Rtropic 6.8e5 (3.4e5–1.11e6); Stropic 1.0e6 (4.9e5–1.11e6), one outlier 2.3e6.
- Fig. 9b (p.9): Qi vs photon number, one Stropic resonator: 2.1e6 at ~1 photon, 2.3–2.4e6 near 10, ~6.7e6 at 1e5–1e6. Inset fit: dip to about −2.8 dB.
- Fig. 9c (p.9): stacked bars of loss tangent, non-TLS (hatched) and TLS, four temperatures × four etches. Segment heights (read, ±0.2e-6), in the order unetched/anisotropic/Rtropic/Stropic:
  - non-TLS: RT 26.2/1.15/0.7/1.1; 100 °C 10.4/3.4/3.4/4.4; 200 °C 2.7/0.85/1.7/4.4; 300 °C 1.5/1.0/1.35/0.65.
  - TLS: RT 0.95/0.6/0.65/0.5; 100 °C 1.1/0.4/0.5/0.85; 200 °C 0.9/0.6/0.5/0.05; 300 °C 1.1/0.7/0.5/0.4.
  - Inset, δTLS at 300 °C (means ± bars): unetched 4.1±0.5 (points 1.9–6.4), anisotropic 2.8±0.3 (2.15–4.4), Rtropic 3.0±0.6 (1.3–5.5), Stropic 1.8±0.3 (0.6–3.3), all ×1e-6.
- Fig. 10 (p.10): roughness bars; "peak-to-peak" 23, 37, 80, 165 nm; average 2, 5, 11, 22 nm. Caption says "Surface topography of a 300 °C aluminum film".
- Eq. 1–2 (p.8): 1/Qi = 1/QTLS + 1/Qnon-TLS; 1/QTLS = 1/Qlp − 1/Qhp. Eq. 3 (p.10): δTLS = δ0 tanh(ħf_res/2kBT) as printed.

## Methods (as stated, p.11)
- Si ρ ≥ 10 kΩ cm; piranha, BOE 7:1; 300 °C bake before deposition; 200 nm Al, e-beam, < 8e-8 mbar, 1 nm/s; substrate 25/100/200/300 °C, one wafer each.
- Photolithography; BCl3/Cl2 RIE; three silicon etches plus unetched. Sonication used on unetched and anisotropic, not on Tropic chips.
- Eight λ/4 resonators per chip, w/g = 30/15 µm, design 5.5–7 GHz, Qc (1.5–5)e5; flux-trapping holes.
- 10 mK, no magnetic shield beyond the fridge's copper shields; input attenuation ≈116 dB; text describes a reflection chain with circulator.
- AFM tapping mode; row-wise Rt averaged; watershed grain segmentation, size = maximum bounding dimension; scan areas 7.5–15 µm.
- Sample lists: methods/results give four deposition temperatures × four etch conditions (16 chips implied). Abstract gives none. Figs. 8 and 10 show unetched chips at four temperatures and four etches at 300 °C; Fig. 9c shows all 16.
- Not stated: fit model for Qi; Qc per resonator; number of grains; etch recipes (Note S1); how many resonators failed or were excluded; chips per condition.

## Supplementary material
Not supplied: Notes S1 (etch parameters), S2 (full measured data), S3 (3 µm Stropic control), S4 (loss decomposition), S5 (setup). The PDF ends with the references; arXiv lists no ancillary files; no published version is linked.

## Data and code availability
"available from the corresponding author upon request"; no code statement.

## Headline claims
1. Heating during deposition increases grain size (abstract; tier 1).
2. Grain size is linked to non-TLS loss (abstract, §2.4; tier 2).
3. Trimming profile and roughness are linked to TLS loss (abstract, §2.4; tier 2).
4. Tropic etch gives an ultra-smooth, low-defect surface (abstract; tier 2).
5. Qi improves from 6e4 to 2.3e6 (abstract, §1, §2.3; tier 2).
6. The two levers act independently on the two loss channels (§3; tier 2).

## Open questions
- Q-1: Is 6e4 → 2.3e6 a comparison of single best resonators, and how is 38× "two orders"? (p.1, 8)
- Q-2: Why does the introduction give 1.2 µm grain size and Fig. 3 570 nm? (p.3, 5)
- Q-3: Do the Fig. 9c inset values agree with the main bars and with 1/Qi of Fig. 8? (p.9)
- Q-4: Why do etched RT chips show ~1e-6 non-TLS loss when the unetched one shows 26e-6? (p.9)
- Q-5: Can a 20 nm EDS map exclude a nanometre-scale oxide? (p.4)
- Q-6: Does the fit inset's dip depth agree with Qi ~ 1e6 and Qc ≤ 5e5? (p.9, 11)
- Q-7: What changes with chamber pressure besides sidewall roughness, and was roughness measured? (p.6)
- Q-8: Is etch depth separated from profile? (p.8)
- Q-9: Does Eq. 3 give any frequency dependence at 10 mK? (p.10)
- Q-10: Why is the measurement chain described as reflection while S21 of a feedline is plotted? (p.11–12)
- No text addressed to a reviewer or AI system was found.
