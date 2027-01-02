# Phase 0: Extraction

## Bibliographic header
- **Title:** Optical writing of Dzyaloshinskii Néel-type skyrmions
- **Authors (as printed):** Dinar Khusyainov, Lukas Körber (spelled "Lucas" on the supplement title page), Sheng Li, Rein Liefferink, Thibaud Denneulin, András Kovács, Fabian Kammerbauer, Robert Frömter, Mathias Kläui, Dmytro Afanasiev, Alexey Kimel, Johan H. Mentink, Rafal E. Dunin-Borkowski, Theo Rasing
- **Venue:** arXiv preprint, cond-mat.mes-hall. arXiv:2611.20878v1, submitted 16 Nov 2026. Publicly available.
- **Notices:** the abstract page (https://arxiv.org/abs/2611.20878v1) shows no withdrawal, comment or ancillary files.

## Abstract (verbatim, from the PDF; the listing text is the same apart from typography)
"Ultrashort laser pulses offer a route to write nanoscale topological magnetic textures for information processing. Magnetic skyrmions are prototypical examples, yet optically generating them with controlled position, type, and, in particular, chirality remains challenging. This challenge arises because magnetic dipolar interactions, which often drive skyrmion formation, preserve the degeneracy between opposite chiralities, leaving no uniquely selected spin configuration. Here, we show that in an ultrathin Co/Pt film, sequences of picosecond circularly polarized laser pulses can write Néel-type, fixed-chirality skyrmions stabilized solely by the Dzyaloshinskii–Moriya interaction. Combining Lorentz transmission electron microscopy and magneto-optical microscopy, we comprehensively reconstruct their internal spin structure across multiple length scales, ranging from nanometres to micrometers. Using asymmetric skyrmion-expansion measurements, we determined the sign and magnitude of the Dzyaloshinskii–Moriya interaction and identified the written chirality. Our findings connect deterministic optical writing with the controlled spin structure of skyrmions, advancing optical control of topological textures for opto-spintronic applications."

## Figures, tables, equations
- **Fig. 1 (p. 2).** MO setup, MO images after 200 pulses at three fluences and two initial states, LTEM setup, LTEM defocus images. Panel b is labelled 1.73, 1.83, 2.00 mJ/cm²; the caption says 1.76, 1.88, 1.96. LTEM: tilt 30°, defocus −15 mm, 10 µm scale bars.
- **Fig. 2 (p. 3).** Tilt series. b: one deterministic domain, −15/0/15°, diameter ≈ 10 ± 2 µm (read against the 1 µm bar). c: one stochastic domain, −25/0/25°, diameter ≈ 1.4 ± 0.2 µm. No contrast at 0° in either. d: simulations (Néel no contrast at 0°, Bloch contrast at all tilts). f: induction maps, experiment vs Néel and Bloch simulations.
- **Fig. 3 (p. 4).** Azimuthal series (φ = 0, 60, 120°) of one deterministic domain; simulations with and without Bloch lines (100 nm scale bars).
- **Fig. 4 (p. 5).** b: symmetric expansion (caption ~50 mT; text p. 5 ~40 mT). c: asymmetric expansion, 33 mT, 0.1 s pulse, Hx ≈ 50 mT; original disk ≈ 32 ± 3 µm, right edge advances ≈ 52 ± 5 µm (corrected in Phase 7 from 33 ± 5) (read at 600 dpi against the 30 µm bar). d: micromagnetics, D > 0 ticked.
- **Eq. (1) (p. 6).** Dthr ≈ 2µ0 Ms² / (π²/(t ln 2) + π/Δ). Effective-medium value 0.2 mJ/m²; compared with Δ·Ms·B_DMI = 0.22 ± 0.11 mJ/m² (Ms = 1310 kA/m, Δ = 8.6 nm, "from [50]").
- **Fig. S1 (p. 15).** Out-of-plane Faraday loop, coercive field ≈ 22–24 mT.
- **Fig. S2 (p. 16).** Fluence (1.76–2.00) × pulse number (1–200) images, one image per condition.
- **Second figure labelled S3, helicity (p. 16).** One helicity, two initial states, 1.73–2.00 mJ/cm². "Up" nucleates from ≈ 1.79, "down" from ≈ 1.90.
- **Fig. S3, DMI (p. 18).** a: four Kerr images with three pulses between them. b: wall speed at Hx ≈ 0, 21.5, 47, 72.5 mT. Right edge ≈ 1e-4, 2e-4, 3.7e-3, 2.5e-2 m/s; left edge ≈ 1e-4, 1e-4, 9e-5, 1.4e-4 m/s (log axis, ±20 % reading). Left-edge error bars span about a factor of 2 to more than 10. Text: B_DMI = 20 ± 10 mT from the left-edge minimum. Positive Hx only.

## Methods (pp. 7, 15, 18)
- **Sample, as listed:** Ta(1.0)/MgO(2.0)/[Pt(3.0)/Co(0.85)]3/Pt(3.0)/Ta(5.0) nm on 50 nm SiN (Results p. 1, Methods p. 7, Fig. S1). Also called "ultrathin Co/Pt film" (abstract), "[Co/Pt]3" (p. 6) and "Pt/Co/Pt trilayer" (Methods, p. 7). One composition; number of chips or windows measured not stated.
- MO: white light, ×10 objective. Laser: 800 nm, 3 ps, 1 kHz, quarter-wave plate, Pockels cell; pulses 2 ms apart.
- LTEM: Titan 80-300 at 300 kV, Lorentz mode. Simulation: PyLorentz, Ms = 1 T, 3 nm, Cs 200 mm, defocus −100 µm.
- Micromagnetics: Ubermag/OOMMF, 200 nm × 200 nm × 8.55 nm, 80×80×1, f ≈ 0.3, Ms = 1310 kA/m, A = 14 "pJ/m³", D = ±1.2 mJ/m² [50], anisotropy value missing from the sentence, Bsat = 15 mT, Bz = 100 mT, in-plane field printed as "Bz = ±30 mT".
- Hysteresis: HeNe, photoelastic modulator, lock-in.
- **Not stated:** repeats per writing condition; laser spot size; helicity used for LTEM samples; residual field at the sample in the microscope; magnetization polarity of the Kerr bubble; sign convention of D; how wall speed and its error bars were computed; pulse length for each speed point; measured anisotropy, Ms and wall width of this film.

## Supplementary material
Included in the PDF (Supplementary I–III). Nothing referred to is missing. Two different figures are both numbered S3.

## Data and code availability
No data or code availability statement.

## Headline claims
1. Circularly polarized ps pulse sequences write Néel-type, fixed-chirality skyrmions stabilized solely by DMI (abstract). Tier 3.
2. Internal spin structure comprehensively reconstructed from nm to µm (abstract). Tier 2.
3. Written domains have the same internal structure/topology as Néel skyrmions, with no wall defects (pp. 4–5, 6). Tier 2.
4. B_DMI = 20 ± 10 mT from asymmetric expansion (pp. 6, 18). Tier 2.
5. DMI is positive; this fixes the written chirality (pp. 6). Tier 2.
6. D exceeds the threshold needed to suppress Bloch walls (p. 6). Tier 2.
7. Nucleation is deterministic or stochastic, controlled by background magnetization and fluence (conclusion). Tier 1.

## Open questions
- Q-1 (p. 6): D = 0.22 uses full Co Ms, the threshold 0.2 an effective-medium Ms. Are they comparable?
- Q-2 (p. 6): is 0.22 ± 0.11 the threshold (conclusion) or the measured D (results)?
- Q-3 (p. 18): does Fig. S3b resolve a minimum in the left-edge speed?
- Q-4 (p. 18): are the plotted speeds consistent with the images and 0.1 s pulses?
- Q-5 (p. 7): D = ±1.2 mJ/m² is attributed to [50]; does [50] report it?
- Q-6 (p. 7): simulated defocus −100 µm against −15 mm in experiment.
- Q-7 (p. 2): which fluences are shown in Fig. 1b?
- Q-8 (p. 5): symmetric-expansion field 40 or 50 mT?
- Q-9 (p. 1): has optical writing of DMI-stabilized Néel skyrmions been reported before?
- Q-10 (p. 4): are Bloch lines detectable in a ~10 µm domain under the experimental conditions?
- Q-11 (pp. 3–5): how many domains were examined?
- No text addressed to a reviewer or AI system was found.
