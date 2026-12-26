# Extraction

## 1. Bibliographic header

- **Title:** Probing van der Waals interactions with halo state spectroscopy
- **Authors as printed:** Julie Veschambre, Alexandre Journeaux, Maxime Lecomte, Alice Belmon, Jean Dalibard, Raphael Lopes, Charbel Karam, Maxence Lepers, Olivier Dulieu
- **Server:** arXiv, cond-mat.quant-gas. **Identifier:** arXiv:2612.30921v1, 18 Dec 2026. Publicly available.
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2612.30921v1), read 2026-12-26. Comments field: "7 pages, 3 figures. Companion paper: C. Karam et al. … submitted simultaneously". The PDF has 8 pages (letter, references, End Matter).

## 2. Abstract (verbatim)

"Magnetic lanthanide atoms are central to the study of dipolar quantum gases, yet their two-body interaction still lacks a quantitative microscopic description. Their collisions involve many strongly coupled molecular channels, and the strength of the anisotropic van der Waals interaction that couples them is uncertain by more than one order of magnitude. Using bound-state spectroscopy of 162Dy2 at magnetic fields between 0 and 30 G, we identify an open-channel-dominated halo state. This state, whose magnetic moment differs from that of the free atom pair by only 0.5 %, reaches threshold near 22 G, where it produces a broad loss resonance. Our coupled-channel calculations show that a small anisotropy, consistent with recent atomic-structure predictions, is sufficient to reproduce its binding energy over the full field range. The field dependence of the energy of this state further implies that the computed background scattering length is not constant but increases with magnetic field, in line with previously reported values."

The listing abstract is the same text.

## 3. Figures, tables, equations

- **Fig. 1 (p. 2).** (a) Atom number against B, 0.45–30 G, 6 mG steps; broad loss near 22 G. (b) E/h of near-threshold states; filled squares are the halo branch (43 points, 0.87–21.05 G, -3.17 to -0.023 MHz, taken from the vector graphics of Fig. 2). A second slowly varying branch sits near -12 MHz at about 20 G and flattens towards 30 G.
- **Eqs. (1)–(3) (p. 2–3).** Dipole-dipole operator and the channels |o⟩, |c0⟩, |c1⟩, |c2⟩. **Eq. (4) (p. 3):** C6(B) = (459/320)(ħ²a_dd/M)²/(g μB B).
- **Fig. 2 (p. 4).** Measured branch against calculations. Left: C6iso = 2250 a.u., k = 0.5, 0.625, 0.95. Right: C6iso = 2003 a.u., k = 8.1, 8.65, 8.95. Diamond: calibration point, 13.15 G, about -1.38 MHz.
- **Fig. 3 (p. 5).** RMS deviation against k. Minima 0.120(18) MHz at k = 0.625 and 0.236(44) MHz near k = 8.65; k = 1 gives 0.44(16); k = 8.55 gives 0.31(10). N = 50–56 in (a), 12–48 in (b).
- **No tables.**

## 4. Methods (as stated)

- Sample: non-degenerate 162Dy, 1.5 × 10^5 atoms, 350 nK, |J=8, mJ=-8⟩ (p. 2). The only sample, everywhere in the paper.
- Loss spectroscopy: hold "typically 500 ms", 6 mG steps, 129 resonances in 0–30 G (p. 2).
- Bound-state spectroscopy: intensity-modulated, spin-dependent light shift; h f = |E|; sign from position relative to the pole (p. 2).
- δμ: linear fit to 43 points outside crossings (p. 2).
- Theory: Zeeman + dipole + C6 iso/ani + C12/R^12; ℓ ≤ 4, 14 channels; MFGH; R = 5.5–10 000 a0 (p. 3). C12 fixed at 13.15 G; interpolated in k (p. 3, End Matter).
- RMS procedure: Akima resampling on 0.2 G grid, 58 points in 8 windows, nearest calculated state, cut at 0.5 MHz/G, block bootstrap (End Matter, p. 8).
- **Left unstated:** trap frequencies; modulation depth, duration and line-shape fit; per-point energy uncertainties (only their contribution to the RMS uncertainty, < 10 kHz, is quoted); magnetic-field calibration; how the loss feature was fitted; which crossings were excluded and by what rule in the data; method of the scattering-length calculation.

## 5. Supplementary material

None supplied or listed as ancillary files. The paper relies on Ref. [30] (printed as "arXiv:2612.XXXXX"); it was found as arXiv:2612.30919v1 and read. Ref. [51] is "in preparation".

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | An open-channel-dominated halo state is identified | title, abstract, p. 2 | 2 |
| H2 | Its δμ is 0.108(3) μB, 0.54 % of the open channel's | abstract, p. 2 | 2 |
| H3 | It reaches threshold near 22 G and produces a broad loss resonance | abstract, p. 2 | 1 |
| H4 | Coupled channels confirm it is dominated by the open channel | p. 2 | 2 |
| H5 | A small anisotropy, consistent with recent predictions, reproduces its energy over the full range | abstract, p. 4 | 2 |
| H6 | The computed background scattering length increases with field | abstract, p. 4 | 2 |

## 8. Open questions

- Q-1 (p. 2): are the states "halo" states (larger than R_vdW, |E| much below E_vdW) over the whole field range?
- Q-2 (p. 6, footnote 40): does the Zeeman energy dominate the ℓ = 2 centrifugal energy at r ≳ a_dd at "a few gauss"?
- Q-3 (p. 3): is C12 determined uniquely by one energy?
- Q-4 (p. 3): the calibration point at 13.15 G is not among the 43 squares; how much does the result depend on it?
- Q-5 (p. 4): the second family gives a = -82, 92, 41 a0; how does the energy then imply an increasing scattering length?
- Q-6 (p. 4): is the 270 a0 at 18 G a background value, or does it include the 22 G resonance?
- Q-7 (p. 4): does k = 1, the authors' own recent value, fit?
- Q-8 (p. 2): has this state's energy been measured before (Ref. [36])?
- Q-9 (p. 8): where does "below 10 kHz" come from?
- Q-10 (p. 6): Ref. [30] carries a placeholder identifier.
- Q-11 (p. 5): are the 136 G and 143 G predictions shown anywhere?
