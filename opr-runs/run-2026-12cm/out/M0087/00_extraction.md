# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Mapping Nanodomains with Weak Reflections in Low-Dose 4D-SCED of Organic Solar-Cell Blends by Energy Filtering and Noise-Normalized Methods
- **Authors (as printed):** Mingjian Wu, Irene Kraus, Konstantin Dengel, Philipp Pelz, Erdmann Spiecker
- **Venue:** arXiv preprint (cond-mat.mtrl-sci); listing says "submitted to Microscopy and Microanalysis"
- **Identifier:** arXiv:2612.34810, v1 (21 Dec 2026), 36 pages with Supplementary Material. Public.
- **Notices:** none shown on the arXiv abstract page (https://arxiv.org/abs/2612.34810v1): no withdrawal, no later version. No ancillary files listed.

## 2. Abstract (verbatim)

"Ordered nanodomains in organic solar-cell blends can be mapped by scanning electron diffraction, but their lamellar reflections are weak, lie on the inelastic background near the unscattered beam and receive few counts. We use a fast hybrid-pixel detector behind a post-column imaging energy filter to record zero-loss filtered patterns at every probe position. Oriented crystallites are detected with two noise-normalized methods, the two-fold azimuthal harmonic of each ring and a likelihood-ratio test that fits the expected arc shape, and compared with virtual dark-field sectors and polar peak finding under one false-alarm rule. In polythiophene:fullerene films at equal dose, energy filtering raised detections of weak higher-order and as-cast lamellar reflections 1.5–2.3-fold; for strong reflections the gain ranged from the variation between areas to about twice the dose, depending on the noise reference. Normalized by the counting noise, sector dark-field analysis matched the harmonics and detected several times more than other established methods. The likelihood-ratio test detected 20–40% more and, for narrow arcs like the measured ones, needed about a third less dose. Its two-pair extension found a second crystallite within about 17 nm in a fifth of the annealed-film detections. Detection fractions are lower bounds, comparable only at equal dose."

The arXiv listing abstract is the same text.

## 3. Figures, tables and equations

- **Fig. 1 (p. 4):** A ray diagram; B single patterns F/U; C mean patterns; D radial I(q) F/U.
- **Table 1 (p. 5):** ten scans. Counts per binned pattern F 10.2–11.0 ×10³, U 16.0–16.6 ×10³; step 3.076 nm (annealed pair), 2.734 nm (others); dose 2.6 and 3.3 e Å⁻². Annealed pair and as-cast pair are the published datasets.
- **Eqs. 1–3 (p. 7):** radial harmonics; z; effective dose factor η = (⟨z²⟩_F − 2)/(⟨z²⟩_U − 2).
- **Fig. 2 (p. 6):** A two patterns with 2- and 3-fold harmonics; B static two-fold anisotropy; C, D Bragg vector maps; E z distributions; F noise factor α per radial bin.
- **Eqs. 4–5 (p. 9), Fig. 3 (p. 10):** GLRT model, template (σ_q 0.07 nm⁻¹, σ_θ 12°), threshold.
- **Table 2 (p. 12):** detection percentages, F/U. Key values (harmonics; GLRT): annealed (100) 47.0/44.2; 59.1/54.5; (200) 7.6/4.0; 13.0/5.8; (300) 11.5/7.3; 22.5/14.6; (010) 56.0/51.1; 67.7/60.3; as-cast (100) 19.5/9.6; 24.6/12.3; (010) 47.6/37.5; 65.5/52.5. vDF noise: annealed (100) 47.3/46.1, (200) 9.1/4.6, (300) 16.3/11.4; as-cast (100) 19.1/11.7. vDF MAD: annealed (200) 6.3/3.2, (300) 9.8/7.9; (100) 19.2/18.5.
- **Table 3 (p. 14):** F−U and η. η annealed (100) 1.23 (2.0 with 5- and 7-fold reference), (200) 2.30, (300) 1.94, (010) 1.35; as-cast (100) 2.31, (010) 1.48. α annealed (100) 3.19 F / 2.02 U. Arc counts U/F 1.16–1.55.
- **Fig. 4 (p. 13):** vDF maps and bars; anisotropy spectra.
- **Fig. 5 (p. 15):** maps, detection bars, injection recovery, template mismatch.
- **Table 4 (p. 16):** injection benchmark; amplitude for 20% recovery F/U: GLRT 0.54/0.60, harmonics 0.66/0.80, vDF noise 0.71/0.75.
- **Fig. 6 (p. 17):** as-cast maps, methods, six areas.
- **Fig. 7 (p. 18):** two-pair example, map, fraction (annealed about 19/18%, as-cast about 6.5/4%, read from panel C ± 0.5 point), separation histogram.
- **Tables S1–S4, S7–S9, Fig. S2 (pp. 25–29):** intervals, quiet blocks (GLRT 92.3%), width mismatch, per-area detections, Friedel symmetry, odd-order noise factors, in-band false alarms.
- **Note S1, Tables S5–S6, Fig. S1 (pp. 30–36):** two self-supervised denoisers on the same benchmark.

## 4. Methods

- **Samples:** P3HT:PC71BM 1:1 by weight, spin-coated from chloroform; one film as cast and one annealed 10 min at 150 °C (p. 3, p. 5). Abstract: "polythiophene:fullerene films". Conclusion: "P3HT:PC71BM films about 45 nm thick". Data shown for both films; annealed: one F/U pair plus two extra F areas; as-cast: six areas (F,F,F,U,U,F).
- **Instrument:** Spectra 200, 200 kV; CEOS CEFID filter; DECTRIS ARINA; 5 eV slit; αc nominal 0.85 mrad (not measured); z nominal 5 µm; footprint nominal 8.5 nm; 33.3 µs; 512×512; 12 pA; ≈2.5×10³ e per position (pp. 4–5).
- **Processing:** flat field, dead pixels, 2×2 real-space binning (250×240 patterns), mirroring, per-pattern ZB centre of mass, polar resampling (1 px × 5°, 96×72), mean-anisotropy subtraction, ridge regression on ZB core (r = 2–7 px), Gaussian pooling σ = 1 probe pitch (pp. 5–8).
- **Calibration:** q scale per scan from the (010) anisotropy maximum, d = 0.38 nm (p. 6).
- **Bands (nm⁻¹):** (100) 0.52–0.70; (200) 1.13–1.33; (300) 1.70–1.90; (010) 2.50–2.80; control 1.45–1.60; control2 0.85–1.00.
- **Threshold:** 99th percentile of the control band; 95% block bootstrap (10×10 patterns) (p. 11).
- **Injection:** template pairs in 3×3 blocks, 1190 blocks, annealed F and U; Poisson counts, no charge sharing (p. 11).
- **Not stated:** how arc widths were measured (fit model, whether "width" is σ or FWHM, outside the Fig. 5G axis); the amplitude of the single pairs injected to test false second pairs; which data they were injected into; the data behind the orientation agreement between methods and the quartile analysis of second pairs; EF-SAED (h00) and (010) spacings.

## 5. Supplementary material

Supplied within the PDF (Tables S1–S9, Figs. S1–S2, Note S1). Nothing referred to is missing.

## 6. Data and code availability

Raw data of the four main scans and analysis scripts at https://doi.org/10.5281/zenodo.25399416; package scatterem 0.7.0 at https://doi.org/10.5281/zenodo.25386252.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Zero-loss filtered patterns recorded at every probe position | Abstract; Conclusions | 1 |
| H2 | Filtering raised weak higher-order and as-cast lamellar detections 1.5–2.3-fold | Abstract | 2 |
| H3 | Strong-reflection gain from area variation to about 2× dose | Abstract | 2 |
| H4 | Noise-normalized sectors match harmonics and detect several times more than other established methods | Abstract | 2 |
| H5 | GLRT detects 20–40% more, needs about a third less dose for narrow arcs | Abstract | 2 |
| H6 | Second crystallite within about 17 nm in a fifth of annealed detections | Abstract | 2 |
| H7 | Detection fractions are lower bounds, comparable only at equal dose | Abstract | 1 |

## 8. Open questions

- Q-1 (p. 19): Is a detection fraction made with σ = 1 pooling a lower bound on any ordered fraction, when pooling enlarges small domains to about 17 nm (p. 14)?
- Q-2 (p. 33): Is the measured arc width of 10° a σ (p. 15, Fig. 5G) or a full width at half maximum (Note S1.5)?
- Q-3 (p. 2): Does a 100 nm film with a 100 nm mean free path lose "a half" of its electrons?
- Q-4 (p. 11): Do plasmon-loss electrons "stay largely within the arc" given arc counts U/F of about 1.2 against a total ratio of 1.5?
- Q-5 (p. 14): Do orientations agreeing on jointly detected patterns say anything about the additional detections?
- Q-6 (p. 14): Is the GLRT the best method at all narrow widths (Table S3, amplitude 1.5, 6°)?
- Q-7 (p. 16): Does every noise-normalized method double the as-cast (100) detections?
- Q-8 (p. 16): Are the as-cast second pairs above the misfit false rate?
- Q-9 (p. 19): Do the Kamijo false-alarm numbers in the Discussion agree with Note S1.4?
- Q-10 (pp. 12–13): How large is area-to-area variation for (200) and (300), which have one F and one U area?
- Q-11 (p. 20): Is "at most 8%" rms asymmetry consistent with the intervals in Table S7?
- Q-12 (p. 20): Are the replica scans behind Table S4 and Fig. 6F deposited?
- Q-13 (p. 14): What supports "a sixth of the dose", "92%", and the dose factors, given that injections have no charge sharing?
- Q-14: No text addressed to a reviewer or AI system was found. The Acknowledgments state AI coding assistants were used; this is a disclosure, not an instruction.
