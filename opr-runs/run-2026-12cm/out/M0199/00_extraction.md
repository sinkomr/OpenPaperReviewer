# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Continuous Cosserat Composites with Helical Fibers Rotate Acoustic Waves
- **Authors (as printed):** Wenbing Wu, Wenting Cheng, Hongju Jung, Jun Lu, Andrea A. Poli, Fan Liu, Ellen M. Arruda, Xiaoming Mao, Nicholas A. Kotov
- **Server:** arXiv, cond-mat.soft; **identifier:** arXiv:2612.20353v1 (submitted 13 Dec 2026); publicly available.
- **Notices:** none found on the abstract page (https://arxiv.org/abs/2612.20353v1). No ancillary files.
- This is an experimental paper (new stroboscopic-imaging measurements), so it is inside the batch's scope.

## 2. Abstract (verbatim)

"Circular polarization of sound waves requires coupled transversal and rotational motion enabled by architected lattices. However, their acoustic properties are drastically altered by ambient media. Implementing Cosserat theory, here we demonstrate continuous composites that rotate polarization of acoustic waves due to twisted carbon nanotube inclusions with millimeter scale chirality. These materials reveal transverse-wave polarization rotation exceeding 90° across 2–20 kHz. The direction of polarization rotation is tunable and reversed depending on the fiber helicity, which originates as predicted due to the splitting of left- and right-circularly polarized shear modes. The non-porous composite architecture allows the acoustic rotation to persist nearly unchanged in water, which enables these continuous Cosserat composites to be used for biomimetic propulsion, noise control, and biomedical diagnostics in liquid environments."

## 3. Figures, tables and equations

Values read from plots were taken from panels rendered at 300 dpi or more; reading uncertainty about ±2–3° unless stated.

- **Fig. 1** (p. 5): fabrication and set-up schematics, SEM of yarns, photo. Schematic shows two-strand yarns.
- **Fig. 2** (p. 7): (a) input/output Lissajous traces, 2–18 kHz; at 18 kHz output is a ~10 nm cloud. (b–d) x, y vs time at 10 kHz, amplitude ~15–28 nm. (e) α(f), three L and three R samples; at 16 kHz means ≈ +45 and −49°, individual R ≈ 27–54°, L ≈ −27 to −74°.
- **Fig. 3** (p. 10): (a,b) simulated dispersion (LH above RH at equal k); (c,d) mode shapes and top/bottom motion, drawn with a three-strand helix; (e) simulated α, ±6.3° at 16 kHz; (f) f_LH, f_RH at k = 0.8π/p versus d = 150–550 µm at p = 1.2 mm: f_LH − f_RH ≈ 0.14, 0.28, 0.39, 0.47, 0.53, 0.54, 0.52, 0.46, 0.37 kHz (±0.03); (g) same versus p, about 0.45–10 mm; no crossing visible.
- **Fig. 4** (p. 14): (a) measured α(f), 10 mm, 500 µm, p = 1.4–6.4 mm; at 12 kHz ≈ 21, 36, 49, 65, 55°. (b) simulated, p = 0.9, 1.6, 2.2, 3, 5 mm; at 12 kHz ≈ 10, 19, 37, 56, 72°. (d) measured vs d (5 mm). (e) simulated vs d. (g) measured vs height; 10 mm, p ≈ 2 mm: R ≈ +74°, L ≈ −132° at 12 kHz; 5 mm: R ≈ +41, L ≈ −53°; L 10 mm ≈ −115° at 10 kHz; 2.5 mm data reach 18 kHz. (h) simulated; 10 mm ≈ 15° at 12 kHz. (j) α at 12 kHz vs pitch (axis labelled µm), diameter, height. (k) air vs water, one sample: air 3, 9, 17, 23, 28, 32° (2, 4, 6, 10, 12, 16 kHz); water 2, 10, 16, 17, 19, 30, 27, 37° (2–16 kHz).
- **Eqs. 1–4** (p. 11): circular basis, superposition, Ψy/Ψx = tan(Δk z/2), Δk = k_L − k_R.
- **Table S1** (p. 26): PDMS ρ 1030 kg m⁻³, E 2.4 MPa, ν 0.499, η 0.05; yarn ρ 1300, E 10 GPa, ν 0.3, η 0.02.
- **Fig. S1–S3** (pp. 26–28): calibration, DIC example (S2c Δx = −12.7 ± 0.4 nm, S2d Δy = 25.4 ± 0.5 nm; red dot in S2e at x ≈ −6, y ≈ 28 nm), noise ~2 nm.
- **Fig. S4** (p. 28): PDMS-only control at 1 Hz, 1, 2, 4, 6, 8, 10, 20 kHz. At 20 kHz the output cloud runs from the origin to about (9, 10) nm, roughly 40° from vertical; input about 6°.
- **Fig. S5** (p. 29): simulated α, rectangular vs trapezoidal section, p = 800 µm, d = 160 µm, L = 5 mm.
- **Fig. S6–S8** (pp. 29–30): sample and water-cell photographs.

## 4. Methods

- Samples: DexMat CNT yarn, hand-twisted; PDMS 10:1, 70 °C 4 h; razor-cut pillars ~1 × 1 mm, L = 2.5–10 mm; d = 150, 300, 500 µm; p ≈ 1–6.4 mm.
- Sample lists: "A typical sample consisted of a 300 μm-diameter and a helix pitch of 2 mm CNT yarn... height of 5 mm and a cross section of 1 mm x 1 mm" (p. 8); pitch series 500 µm, p = 1.4–6.4 mm, 10 mm, right-handed (p. 15); diameter series 150/300/500 µm, 5 mm, both hands (p. 15–16); height series 2.5/5/10 mm, 500 µm (p. 16); water: 5 mm, 500 µm, p ≈ 3 mm (p. 14).
- n = three independent samples for Figs. 2e, 4a, 4d, 4g; one sample for 4k; one achiral PDMS pillar.
- Measurement: cyanoacrylate on a piezo; 2–20 kHz in 2 kHz steps; 20 Hz camera, 20× objective, LED duty 1.5%, 12 phase points over five cycles; Ncorr DIC.
- FEM: COMSOL Solid Mechanics (classical linear elasticity), Floquet unit cell and finite pillar, 1–20 kHz.
- Not stated: helix radius or cross-sectional geometry of the modelled inclusion; geometry of Figs. 3a–e; how α is fitted and unwrapped beyond 90°; sign convention of image y axis; ellipticity of output; orientation of input polarization relative to the sample cross-section; where on the transducer the input was imaged; measured transverse wave speed; yarn eccentricity.

## 5. Supplementary material

Supplied in the PDF (Table S1, Figs. S1–S8). Nothing referred to is missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. A-02 Cosserat composite continua realized (tier 2).
2. C-01 handedness-dependent rotation observed (tier 2).
3. C-03 rotation exceeding 90° across 2–20 kHz (tier 2).
4. C-04 rotation direction reverses with helicity (tier 2).
5. D-01 effect arises from LCP/RCP splitting (tier 2).
6. E-07 geometry gives systematic control (tier 2).
7. F-01 rotation persists in water (tier 2).
8. C-06 no rotation in achiral controls (tier 1).

## 8. Open questions

- Q-1: Does any sample exceed 90° other than the 10 mm left-handed ones? (p. 14)
- Q-2: Are the outputs in Fig. S4 at 20 kHz aligned with the input? (p. 28)
- Q-3: Why do nominally similar samples give 36° and 74° at 12 kHz? (Fig. 4a, 4g)
- Q-4: Why are left and right samples unequal in magnitude? (Figs. 2e, 4d, 4g)
- Q-5: Why do Figs. 4b and 4h disagree for the same stated geometry? (p. 14)
- Q-6: Is the sign of Eq. 4 consistent with Eqs. 1–3 and Fig. 3b? (p. 11)
- Q-7: Is the splitting in Fig. 3f monotonic in d? (p. 10)
- Q-8: Was the input polarization angle varied, to exclude linear birefringence? (p. 19)
- Q-9: Where is the measured wave speed used to choose E? (p. 26)
- Q-10: Is the modelled helix one strand (Methods) or three (Fig. 3c,d)? (p. 20)

No text addressed to a reviewer or an AI system was found.
