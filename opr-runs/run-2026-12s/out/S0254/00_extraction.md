# Phase 0: Extraction

## Bibliographic header

- **Title (arXiv listing):** Single-particle detection of the Néel transition in LaCrO$_3$ microcrystals via widefield nitrogen-vacancy center magnetic imaging
- **Title (as printed in the v2 PDF, which differs):** Imaging antiferromagnetic domains through the Néel transition in single LaCrO3 microcrystals via widefield nitrogen-vacancy magnetometry
- **Authors:** Carson O. Patterson, Ethan Q. Williams, Eden Tzanetopoulos, Benjamin C. Li, Rachel T. Smith, Matthew Chang, Hideyuki Watanabe, Daniel R. Gamelin, Kai-Mei C. Fu
- **Venue:** arXiv preprint, cond-mat.mtrl-sci; identifier arXiv:2609.38529, version v2 (30 Nov 2026); public
- **Landing page:** https://arxiv.org/abs/2609.38529v2. No correction, expression of concern, withdrawal notice or ancillary file is listed.

## Abstract

"We resolve the antiferromagnetic Néel transition in individual LaCrO3 microcrystals using widefield nitrogen-vacancy (NV) magnetometry. Rare-earth orthochromites are canted antiferromagnets with rich, chemically tunable magnetic behavior, yet their magnetic ordering has been probed almost exclusively by ensemble techniques such as SQUID magnetometry and neutron diffraction. Here we image the stray magnetic fields of individual LaCrO3 microcrystals produced via molten salt synthesis. Repeated thermal cycling through the Néel transition produces multiple micron-scale magnetic domains. Their locations recur from one cooldown to the next, but the sign of the staggered magnetization is set independently each time. We also observe temperature-independent signals in half of the particles, which we attribute to localized ferromagnetic impurities that are hidden in ensemble measurements. These results establish single-particle NV magnetometry as a probe of the Néel transition, domain structure, and impurity phases in canted antiferromagnetic microcrystals, opening a route to correlating magnetic ordering and domain formation with particle morphology and defect structure."

The arXiv listing abstract is the same text.

## Figures and tables

- Fig. 1 (p. 4): setup; inset brightfield image of Particle 1 with 2 µm bar. Dark footprint about 5 × 6 µm (±1 µm, read from the 600 dpi crop).
- Fig. 2b (p. 5): Particle 1 maps at six temperatures, NV [1 -1 -1], scale ±3.5 µT. 2c: three normalized proxies; onset about 288–289 K, maximum at 284.4 K, |B| proxies fall to about 0.81–0.87 at 282 K; linewidth proxy 0.11 at 298 K. 2d: normalized <|B|> for P1–P5 with ensemble susceptibility; P3 falls to 0 at 290 K and rises to about 0.8 at 296–298 K; P2 and P4 onsets near 284–285 K.
- Fig. 3 (p. 7): Particle 1 maps at six field angles, 284 ± 2 K; pattern unchanged.
- Fig. 4 (p. 7): six cooldown maps, Particle 1, 283 ± 0.4 K.
- Fig. S1 (supp. p. 2): PL image, ODMR spectrum (24 dips), field-angle calibration.
- Fig. S2 (supp. p. 4): 3 h repeat; diamond vs set temperature; <|B|> at 3, 14, 40, 110 mW. Onsets read from the right panel: about 286 K at 110 mW, 288.5 K at 40 mW, 289–290 K at 14 and 3 mW (±1 K).
- Fig. S3 (supp. p. 5): one temperature-independent dipole-like particle; field-angle and temperature series.
- Fig. S4 (supp. p. 6): 40 cooldown maps (four field angles labelled 60°, 150°, 180°, 330°), first ten principal components, cumulative variance (0.20, 0.30, 0.38, 0.45, 0.50 for 1–5).
- Fig. S5 (supp. p. 7): PCA weights against angle, plotted at 60°, 150°, 240°, 330°.
- Fig. S6–S8 (supp. pp. 8–9): Yb PL; XRD with LaCrO3 and CrO2 references; SQUID FC/ZFC, transition near 288 K.
- Fig. S9 (supp. p. 10): brightfield of P1–P5.
- Fig. S10 (supp. p. 11): baseline-subtracted <|B|>, legend axes P1 [1 1 1], P2 [1 -1 -1], P3 [-1 -1 1], P4 [-1 -1 1], P5 [1 -1 -1]. Low-temperature maxima about 0.49, 0.41, 0.08, 1.48, 1.15 µT (±0.02).
- Fig. S11–S12 (supp. pp. 12–13): full map series for P1–P5.
- Fig. S13 (supp. p. 14): fast and slow cooldown maps of P1; they differ in pattern.
- Fig. S14 (supp. p. 14): cycling maps, P4 (4 cycles) and P5 (3 cycles).
- Fig. S15 (supp. p. 15): tracked regions of P1 and their curves.
- Equations: Mnet = 2 Mstag sin(β/2) (p. 3); f+ − f− = 2γ B∥ (supp. p. 2).

## Methods

- Samples: "1% ytterbium-doped LaCrO3 microcrystals with characteristic lengths of 10-50 µm" (p. 3). Results: "Magnetometry of eighteen particles revealed a range of behaviors: four showed no measurable stray field, nine showed magnetic signatures of similar magnitude above and below TN , and five showed magnetic signatures appearing only below TN" (p. 3). Conclusions: "eighteen individual LaCrO3 microcrystals" (p. 8). Supplement: full temperature sweeps for five of the nine non-transitioning particles (p. 4). Data shown: P1–P5 and one temperature-independent particle.
- Diamond: 150 nm 15N layer, He+ 25 keV, NV density about 1.7e16 cm^-3; 100 µm thick.
- Optics: about 100 mW at 532 nm, 25 µm spot, 110 nm pixels, about 400 nm resolution, 2-pixel Gaussian blur.
- ODMR: pulsed, 24 Lorentzians; bias about 1 mT; diamond temperature from zero-field splitting, −74.2 kHz/K, referenced to 298.15 K.
- Processing: crop, bias subtraction, baseline subtraction of the lowest <|B|>, normalization. Noise floor about 0.5 µT.
- Ensemble: SQUID (3.6 mg), XRD, Yb PL.

Left unstated: how the bias field is estimated and subtracted; linewidth values in MHz; how regions of interest and tracked "domain" regions were chosen; how the 18 particles were selected; registration of magnetic maps to brightfield images; image registration between cooldowns; raw data.

## Supplementary material

Appended to the PDF (16 pages) and read. Every supplementary item the main text cites is present.

## Data and code availability

No data or code availability statement.

## Headline claims

1. The Néel transition is resolved in individual microcrystals (abstract; tier 2).
2. Five of eighteen particles show signals only below TN (p. 3, conclusions; tier 2).
3. Cycling produces multiple micron-scale domains (abstract; tier 2).
4. Their locations recur (abstract; tier 2).
5. The sign is set independently each time (abstract; tier 2).
6. Domains are structurally pinned (p. 7, conclusions; tier 2).
7. Temperature-independent signals are due to localized ferromagnetic impurities (abstract; tier 2).
8. These impurities are hidden in ensemble measurements (abstract; tier 2).
9. Single-particle NV magnetometry is established as a probe of transition, domains and impurity phases (abstract; tier 2).

## Open questions

- Q-1: Why does the PDF title differ from the arXiv listing title? (p. 1)
- Q-2: Is Particle 3's low-temperature signal (about 0.08 µT) distinguishable from its high-temperature variation? (Fig. 2d, S10)
- Q-3: Why do the NV axes in Fig. S10 differ from Fig. 2d for P1, P2 and P5? (supp. p. 11)
- Q-4: Is the fourth field angle 180° (text, Fig. S4a) or 240° (Fig. S5)? (supp. pp. 6–7)
- Q-5: Is the stated 10–50 µm size consistent with Particle 1's image? (Fig. 1)
- Q-6: Where does the particle footprint lie on the magnetic maps? (Figs. 2b, 4)
- Q-7: Do the maps in Fig. S13 show "absence of any change" with cooling rate? (p. 7)
- Q-8: Does the canting-angle definition give Mnet ≈ 4e3 A/m? (p. 3)
- Q-9: How large is the linewidth change that a field gradient can produce? (pp. 4–5)
- Q-10: Where is the sign of individual recurring features tested? (p. 7, supp. p. 7)
- Q-11: Is the room-temperature reference of 298.15 K measured with the laser on? (supp. p. 3)
- No text addressed to a reviewer or an AI system was found.
