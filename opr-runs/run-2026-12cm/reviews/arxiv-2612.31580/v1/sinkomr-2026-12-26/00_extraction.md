# Phase 0: Extraction

## 1. Bibliographic header

- Title: Deterministic real-space phase recovery and gigashot optical endurance of polar vortices
- Authors (as printed): Jialiang Chen, Alfred Zong, Sheng-Chih Lin, Swarit Ahmed Shadman, Sujit Das, Ramamoorthy Ramesh, Michael W. Zuerch, David J. Flannigan
- Server: arXiv, cond-mat.mtrl-sci; arXiv:2612.31580v1, submitted 18 December 2026; 36 pages. Publicly available.
- Landing page (https://arxiv.org/abs/2612.31580v1) opened in this run: no correction, withdrawal or retraction notice; no ancillary files.

## 2. Abstract (verbatim; the listing abstract matches the PDF apart from typography)

"Polar vortices in ferroelectric–dielectric superlattices promise ultradense, low-power nanoelectronics, yet harnessing them requires knowing how nanoscale defects govern ultrafast recovery and whether they survive repeated excitation. Here we use real-space ultrafast electron microscopy to resolve 10-nm polar-vortex pairs, isolated topological dislocations and orthogonal domain walls in freestanding PbTiO3/SrTiO3 superlattice membranes. Geometric phase analysis shows that the apparent strain around an isolated polar-vortex dislocation decays within one to two vortex periods, more compactly than a Volterra dislocation processed at the same resolution, and that domain walls are sharp to within the ~20-nm resolution. After above-bandgap femtosecond photoexcitation suppresses their diffraction-peak intensity by >95% within 20 ps, vortex arrays deterministically recover at the same nanometer positions within 5 μs across >10^8 cycles. Across 4.8 × 10^9 optical pulses, the recovered vortex contrast shows no measurable decay, establishing gigashot stability of polar-vortex order in freestanding oxide membranes."

## 3. Figures, tables, equations

- Fig. 1 (p. 3): geometry; 10 kHz, 10 min UEM image (896 nm) and FFT; 4 s thermionic TEM of an adjacent window. q1 ≈ 0.10 nm^-1, 2q1 ≈ 0.20 nm^-1. Caption: "~130 e− per packet".
- Fig. 2 (p. 5): dislocation and 89.1° wall; phase map with w = −1; strain map (scale ±18%); wall profile, wDW = 20.5 ± 0.8 nm.
- Fig. 3 (p. 8): 343 nm, 0.75 mJ/cm², 200 kHz pair at −65 ps and +20 ps. FFT peaks 15× (A) and 90× (B) above noise before, none after; off-axis mean ≈ 1.9. Fig. 3f: binned Atot against I0 (pre ≈ 130–500, post ≈ 40–100 a.u.).
- Fig. 4 (p. 9): 0.075, 0.30, 0.60 mJ/cm² at −100 ps. Fig. 4f (read at 300 dpi, ±0.05%): Mtot 2.57, 1.98, 2.17%; MA 1.61, 0.97, 0.93%; MB 2.24, 1.71, 1.94%.
- Fig. 5 (p. 11): 0.20 mJ/cm², 200 kHz, t = −2.5 ps, 20 ten-minute groups. 5e: Atot slope −0.26 ± 0.55% per 10^9 pulses; 5f: L ≈ 9.7 nm, fA ≈ 39%. 5d (read at 600 dpi, ±10 nm): the #15–20 wall (dotted) is at x ≈ 437 nm for y ≈ 230–290 nm, where the right edge of the 90% shot-noise band is at x ≈ 390–440 nm, narrowing toward y = 300 nm.
- ED Fig. 1 (p. 22): 2q1 audit. ED Fig. 2 (p. 23): 20 kHz, 90 s image; 1-FRC crossing 6.69 nm.
- ED Fig. 3 (p. 24): experimental and model strain maps, decay profiles, lobe aspect ratios. Measured from panels a, b at 600 dpi (±1 nm), full width × reach along tubes:

| contour | experiment | Volterra (ν = 0.30) |
|---|---|---|
| compressive 10% | 14.0 × 10.7 nm | 14.8 × 9.5 nm |
| compressive 6% | 21 × 18 nm | 24 × 14 nm |
| tensile 10% | 17 × 17 nm | 14.8 × 9.5 nm |
| tensile 6% | not closed inside 40 nm | 24 × 14 nm |

  ED Fig. 3e: tensile axial |ε| stays above the 5.4% floor out to 40 nm (≈ 6%); compressive axial reaches it near 19 nm.
- Equations: (1) modulation model; (2) winding integral; (3) beam current; (4) carrier density; (5)–(8) filter, demodulation, phase gradient, amplitude; (S1)–(S4) forward models.

## 4. Methods

- Samples: [(PbTiO3)16/(SrTiO3)16]n by RHEED-assisted PLD on 10 nm LSMO/SrTiO3(001), released and transferred to Si3N4. n = 5 on 10 nm Si3N4 (≈65 nm oxide; Figs. 1, 2, ED 1–3); n = 3 on 20 nm Si3N4 (≈38 nm; all 200 kHz pump–probe, Figs. 3–5). "freestanding" is defined as Si3N4-supported (p. 13). The abstract and conclusions say "freestanding"; the introduction says "lacking a bulk epitaxial heat sink and structural support" (p. 2). Number of membranes and regions per result: not stated.
- Instrument: 200 kV UEM; PHAROS laser, 240 fs; 343 nm pump at 4°; 258 nm photoemission from LaB6; Gatan OneView 4096², 0.218838 nm/pixel, 0.01837 e−/ADU.
- Fluence: F = 4Ep/(πD²), D ≈ 100 µm; on-axis peak 2F at the imaged field (p. 13).
- Timing: t = 0 by plasma lensing; σt = 1.4 ± 0.4 ps.
- Processing: hot-pixel despiking, axial clamping, Gaussian background subtraction, raised-cosine Fourier filters (rm = 0.050, 0.038, 0.020 nm^-1), noise-power debiasing, adaptive Wiener filter for display. Fig. 1b/2 use a 16-bit stack with "ImageJ 16-bit stack pre-conditioning" (SI p. 26).
- Unstated: what the ImageJ pre-conditioning is; window and membrane lateral size; temperature rise; order of acquisition of fluences and delays; pump history of each region; a laser-off image of any pumped region.

## 5. Supplementary material

Supplementary Notes 1–6, Supplementary References and Extended Data Figs. 1–3 are in the PDF. Not supplied: the named scripts, CSV files and raw data.

## 6. Data and code availability

To be deposited in DRUM "upon publication"; available from the corresponding authors on reasonable request until then.

## 7. Headline claims

1. Real-space UEM resolves 10 nm vortex pairs, dislocations and domain walls (abstract). Tier 2.
2. Apparent strain around the dislocation decays within one to two periods (abstract, p. 6, conclusions). Tier 2.
3. It does so more compactly than a Volterra dislocation (abstract, p. 6). Tier 3.
4. Domain walls sharp within ~20 nm (abstract). Tier 2.
5. >95% diffraction-peak suppression within 20 ps (abstract). Tier 2.
6. Deterministic recovery at the same nanometer positions within 5 µs across >10^8 cycles (abstract, p. 7, conclusions). Tier 3.
7. No measurable contrast decay over 4.8 × 10^9 pulses (abstract, p. 11). Tier 2.
8. Gigashot stability of polar-vortex order in freestanding oxide membranes (abstract, conclusions). Tier 3.

## 8. Open questions

- Q-1: Is any fringe position (phase) compared between two images, or with a laser-off image? (p. 7, p. 16)
- Q-2: Does the group-to-group "Bragg-carrier phase locking" in Fig. 5 remove the translation that phase recovery would need to exclude? (p. 16)
- Q-3: Is there any post-pump measurement at 0.20 mJ/cm²? (p. 11–12)
- Q-4: Is the +20 ps contrast loss separated from probe blurring by pump-induced fields? (p. 8)
- Q-5: Are the experimental strain lobes smaller than the Volterra lobes in absolute size? (ED Fig. 3)
- Q-6: Does 0.125 e−/pixel per 40 s frame at 10 kHz give ~130 e− per packet? (p. 3, p. 13)
- Q-7: Why do linear Bragg SNRs differ between the 16-bit stack (1,709) and its raw frames (69.7)? (p. 26–27)
- Q-8: Does the #15–20 wall stay inside the shot-noise band? (Fig. 5d, p. 12)
- Q-9: Is "within a few percent" consistent with the debiased intervals in Note 5? (p. 12, p. 33)
- Q-10: What is the steady-state temperature at 200 kHz? (p. 9–10)
- Q-11: Filename "-1555ps" versus stage tag −1,585.0 ps for the same delay (p. 16, p. 32)?
- Q-12: How is a net drift of 0.12 nm over 400 min verified, with 22–65 nm offsets elsewhere? (p. 16, p. 31)
- No text addressed to a reviewer or AI system was found. The paper discloses AI assistance in analysis code and drafting (p. 17).
