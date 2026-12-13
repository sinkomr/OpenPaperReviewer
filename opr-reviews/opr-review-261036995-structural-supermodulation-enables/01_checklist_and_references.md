# Phase 1: Checklist and reference triage

## Part A: Checklist

Cards selected (paths relative to `references/checklists/`):

- Core, all: `core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.
- `physics/condensed-matter/vibrational-spectroscopy.md` (T-VIBRATIONAL-SPECTROSCOPY): the paper bases claims about crystal orientation, symmetry and mode anisotropy on polarized Raman spectra.
- `physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): the b-axis assignment rests on HAADF-STEM images of FIB lamellae.
- `physics/condensed-matter/van-der-waals-materials.md` (T-VAN-DER-WAALS): the paper studies an exfoliated flake and proposes a tool for twisted heterostructures.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): extrema positions and their uncertainties come from sinusoidal fits.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): every result rests on one bulk crystal and one flake.

Techniques with no card: Laue back-reflection orientation (used only to define a four-fold reference frame; T-XRD covers phase and lattice-parameter claims, which the paper does not make from its own diffraction data); excitation-energy-dependent (resonant) Raman, which carries headline H-3/H-4 and gets ad hoc items below.

Dropped card items (plainly not applicable): C-CONTROLS-2 protection against expectation (no allocation in this kind of experiment; noted only), C-EVIDENCE-1 (no tier-3 claims), C-EVIDENCE-4 (no value beyond established limits), C-STATISTICS-2 (no significance testing), T-VIBRATIONAL-SPECTROSCOPY-7 (no ratio used to quantify defects, size or doping) and -8 (no infrared), T-ELECTRON-MICROSCOPY-4 (no SAED or CBED in the main text; simulated diffraction is in missing SI), -5 (no size distributions), -6 (no SEM), T-VAN-DER-WAALS-2, -3 (no twisted device measured), -5 (no strain/doping claim), -6 (no contacts), -8 (no comparison with theory in a given dielectric environment), T-MODEL-FITTING-5 (no model comparison), -8 (fitted quantity is an angle, not a width), T-REPRODUCIBILITY-ACROSS-SAMPLES-6 (no interlaboratory comparison), -7 (no round robin).

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Fig. 1e, Fig. 4 and Table I available, and where? | C-AVAILABILITY-1 | Whole paper; SI S1 and S4 missing; no data statement |
| P-2 | Is the analysis (background subtraction, fit settings, r computation) described well enough to repeat? | C-AVAILABILITY-2, C-PROCESSING-1 | Methods, Eqs. 1–4 |
| P-3 | Does each reported quantity (extremum angles, r values, tensor ratios) carry an uncertainty, and how was it obtained? | C-UNCERTAINTY-1 | Fig. 1e text, Table I, p. 6 tensor ratios |
| P-4 | Are uncertainties from the Laue reference, sample mounting, stage rotation and lamella cut angle carried into the axis assignment? | C-UNCERTAINTY-2 | pp. 2–4, flake 14°/104° |
| P-5 | Is the polarization response of each Raman setup (analyzer, grating, polarization rotator) calibrated, and how does that enter r across the two instruments? | C-UNCERTAINTY-3 | Methods; Table I |
| P-6 | Is there a comparison in which the claimed anisotropy or resonance should be absent and is absent (for example a mode or sample without SM, or an isotropic reference)? | C-CONTROLS-1 | Table I (~61 and ~460 cm−1 at 532 nm); no SM-free sample |
| P-7 | Are ordinary alternatives to an SM-induced resonance tested by measurement: instrument-dependent polarization response, filter cut-off, intrinsic orthorhombic optical anisotropy, birefringence/absorption anisotropy? | C-CONTROLS-3 | pp. 5–7 |
| P-8 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE-2 | H-2 (Raman + STEM), H-4, H-5 |
| P-9 | Does each conclusion in the abstract and the conclusion match a result in the body, stated no more strongly? | C-EVIDENCE-3 | Abstract, Conclusion vs Fig. 3, Fig. 4, Table I |
| P-10 | Are unprocessed spectra shown alongside fitted curves for the results that carry the headline? | C-PROCESSING-2 | Fig. 1e (fits only), Fig. 2c |
| P-11 | Do the anisotropy values survive reasonable changes to background subtraction and peak integration? | C-PROCESSING-3 | Table I |
| P-12 | Does each quantity have the same value wherever it appears (lattice parameters versus orthorhombicity; r versus Fig. 1e modulation)? | C-CONSISTENCY-1 | pp. 1, 2, 5; Fig. 1e vs Table I |
| P-13 | Can derived numbers (factors ~5 and ~40, tensor ratios 1.5/2.2/1.1) be recomputed from Table I? | C-CONSISTENCY-2 | pp. 5–6 |
| P-14 | Does each figure show what the text says (flake xx/yy contrast in Fig. 3b; x′y′ weaker in Fig. 3f; axis labels)? | C-CONSISTENCY-3 | Figs. 1d, 3, 4 |
| P-15 | Are Fig. 1e and Fig. 2c separate data or the same fits shown twice, and is that stated? | C-CONSISTENCY-4 | Figs. 1e, 2c |
| P-16 | How many independent samples (crystals, flakes, spots, repeated scans) underlie each result? | C-STATISTICS-1, T-REPRODUCIBILITY-ACROSS-SAMPLES-1, -2 | Whole paper |
| P-17 | Are the choices of which spectra and which spots to show disclosed? | C-STATISTICS-3 | Figs. 3, 4 |
| P-18 | Is the spread in the angle data consistent with the quoted fit uncertainties (±1.1°, ±4.7°)? | C-STATISTICS-4 | Fig. 1e; data in missing SI S1 |
| P-19 | Are laser power at the sample, spot size and exposure given for each wavelength, and is it shown that heating or damage did not change relative intensities? | T-VIBRATIONAL-SPECTROSCOPY-1 | Methods ("power was adapted") |
| P-20 | Is the wavenumber axis calibrated, and what is the low-wavenumber cut-off of each setup relative to the ~27 and ~52 cm−1 modes? | T-VIBRATIONAL-SPECTROSCOPY-2 | Methods; Fig. 4d–f; Table I dashes |
| P-21 | How was the background removed and how were intensities defined (height or area, fit or integration)? | T-VIBRATIONAL-SPECTROSCOPY-3 | Eq. 4 "background subtracted" |
| P-22 | Are the assignments of the ~27, ~52, ~61, ~118, ~290, ~460 cm−1 modes supported by reference spectra and symmetry analysis? | T-VIBRATIONAL-SPECTROSCOPY-4 | pp. 2–3, Table I |
| P-23 | Are scattering geometry, incident and analysed polarizations relative to the crystal axes given, with angular dependence shown? | T-VIBRATIONAL-SPECTROSCOPY-5 | Fig. 1c, Fig. 4, Methods |
| P-24 | When the change of anisotropy with wavelength is attributed to resonance, are other causes (instrument, optics, filter, absorption depth) excluded? | T-VIBRATIONAL-SPECTROSCOPY-6 | pp. 5–7 |
| P-25 | Is the FIB preparation described and shown not to create or erase the modulation contrast? | T-ELECTRON-MICROSCOPY-1 | Fig. 2, Methods |
| P-26 | Is the electron dose given and beam damage excluded? | T-ELECTRON-MICROSCOPY-2 | Fig. 2 |
| P-27 | Is the interpretation of HAADF contrast (wave-like vs flat BiO layers) tied to imaging conditions and simulations, and is zone-axis identification shown? | T-ELECTRON-MICROSCOPY-3 | Fig. 2a,b; SI S2, S3 missing |
| P-28 | How was the flake thickness (~100 nm) determined? | T-VAN-DER-WAALS-1 | p. 4, Fig. 3 |
| P-29 | Are bubbles, folds or inhomogeneity in the probed flake region excluded? | T-VAN-DER-WAALS-4 | Fig. 3a |
| P-30 | Is the processing and air-exposure history of the flake stated, given the known degradation of Bi-2212 flakes? | T-VAN-DER-WAALS-7, T-REPRODUCIBILITY-ACROSS-SAMPLES-5 | p. 1, Methods |
| P-31 | Is the sinusoidal model (period, fixed or free w) justified for a Raman-tensor angular dependence, and are residuals shown? | T-MODEL-FITTING-1, -4, -6 | Eq. 1, Fig. 1e |
| P-32 | Are fit parameters xc and w correlated, and is the uncertainty from the covariance matrix appropriate? | T-MODEL-FITTING-2, -3, -7 | Eq. 3 |
| P-33 | Do sample-specific properties (doping, oxygen content, thickness) that could change resonance or anisotropy get reported for the crystal and flake? | T-REPRODUCIBILITY-ACROSS-SAMPLES-3, -4 | Methods |
| P-34 | For a resonance claim, are enough excitation energies measured, on one calibrated setup, to establish a resonance profile, and is it compared with the optical absorption or dielectric function of the material? | ad hoc (benchmark: Pimenta et al., Phys. Chem. Chem. Phys. 23, 27103 (2021), doi:10.1039/d1cp03626b) | H-3, H-4, Table I |
| P-35 | In an absorbing, anisotropic crystal, is the angular dependence analysed with complex Raman tensor elements and with the anisotropic absorption and birefringence of the material taken into account, before attributing intensity ratios to the tensor alone? | ad hoc (benchmark: Pimenta et al. 2021, as above) | p. 6 tensor ratios |

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on the 31 references below, using DOIs found through Crossref searches (the paper gives no DOIs). All 31 records exist and the script found no correction or retraction notice on any of them. Field mismatches found by hand are listed.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [34] Loa et al., SPIE 2696 (1996) | Main support for the ~27 and ~52 cm−1 modes being SM signatures that appear along b and for the a/b Raman differences | pp. 2–3 | mismatch: record (doi:10.1117/12.241777) gives pages 248–252 and five authors; paper gives 306–314 and four authors | none | high |
| [20] Poccia et al., PRB 84, 100504 (2011) | Support for SM along b and in-plane symmetry breaking; theoretical basis of the mechanism | pp. 1–3, 6 | matches (doi:10.1103/PhysRevB.84.100504) | none | high |
| [24] Gao et al., PRB 101, 014513 (2020) | Support for superstructure bands seen only along the modulation direction, used for the "accessible for light polarized along b" argument; also cited for resonance profiles | pp. 1, 5, 6 | matches (doi:10.1103/PhysRevB.101.014513) | none | high |
| [42] Boekholt and Güntherodt, Physica C (1991) | Main support for distinct resonance profiles of different phonons in Bi-2212 | pp. 5, 6 | mismatch: the record with this title and these authors is Physica C 181, 179–185 (1991), doi:10.1016/0921-4534(91)90352-y; the paper gives vol. 185, pp. 965–966; no record at that location was found | none | high |
| [52] Lo Sardo et al., Adv. Phys. Res. 4, e00108 (2025) | Basis of the method (118 cm−1 anisotropy for twist angles) | pp. 2, 4 | matches (doi:10.1002/apxr.202500108) | none | high |
| [54] Konstantinova et al., Sci. Adv. 4, eaap7427 (2018) | Source of lattice parameters a = 5.401, b = 5.397 Å | p. 2 | matches (doi:10.1126/sciadv.aap7427) | none | high (source of a number that conflicts with [19]) |
| [19] Subramanian et al., Science 239, 1015 (1988) | Source of (b − a)/a ≈ 0.3%, used to rule out static lattice anisotropy | pp. 1, 5 | matches (doi:10.1126/science.239.4843.1015) | none | medium |
| [53] Yelpo et al., JPCM 33, 185705 (2021) | Support for ~27 cm−1 mode assignment | pp. 2, 3 | matches (doi:10.1088/1361-648x/abed17) | none | medium |
| [21] Poccia et al., PRM 4, 114007 (2020) | Support for diffuse Laue and SM along b; flakes may alter SM | pp. 1–3 | matches (doi:10.1103/PhysRevMaterials.4.114007) | none | medium |
| [26] Tajima et al., PRB 48, 16164 (1993) | In-plane optical anisotropy of Bi-2212 | pp. 1, 2 | matches (doi:10.1103/PhysRevB.48.16164) | none | medium |
| [55] Devereaux and Hackl, RMP 79, 175 (2007) | Symmetry channels and assignment of the ~290 cm−1 B1g-like mode | p. 4 | matches (doi:10.1103/RevModPhys.79.175) | none | medium |
| [57] Sherman and Ambrosch-Draxl, EPJB 16, 251 (2000) | Theory of resonant Raman in cuprates | p. 5 | matches (doi:10.1007/s100510070227) | none | medium |
| [35]–[41], [43] Raman assignment papers | Assignment of ~118 cm−1 to Bi/Sr | p. 2 | all match | none | medium (one of several supports) |
| [56] Faulques (1997) | ~290 cm−1 assignment | p. 4 | matches | none | low |
| [9] Ding et al., Nature (1996) | Background | p. 1 | mismatch: record gives volume 382, pages 51–54; paper gives "vol. 352, no. 51-54" | none | low |
| [33] Tsutsui et al., PRL 91, 117001 (2003) | Cited for structure–property studies "mainly using X-ray diffraction [21, 33]" | p. 1 | matches; the record is a theory paper on resonant inelastic X-ray scattering, not X-ray diffraction | none | low |
| [28] Toda et al., PRB 90, 094513 (2014) | Cited for "The material loses oxygen" | p. 1 | matches; the record's title is on rotational symmetry breaking probed by femtosecond spectroscopy | none | low |
| [17] Fratini et al., Nature 466, 841 (2010) | Cited for Bi-2212's "hole-doped complex crystal structure" | p. 1 | matches; the record concerns La2CuO4+y | none | low |

Background, low priority: [1]–[8], [10]–[16], [18], [22], [23], [25], [27], [29]–[32], [44]–[51]. Of these, [22], [25], [30], [31], [32], [44], [49] were checked and match; the rest have no identifier in the paper and were not checked. [4] (Annual Review 2026) and [15] (Nature 650, 2026) are recent and were not checked.

**Incomplete or placeholder citations.** None of the form "[ref]". Reference entries have no DOIs. Bibliographic errors noted above for [9], [34], [42].

**Relevant work not cited.** Pimenta et al., "Polarized Raman spectroscopy in low-symmetry 2D materials: angle-resolved experiments and complex number tensor elements", Phys. Chem. Chem. Phys. 23, 27103 (2021), doi:10.1039/d1cp03626b: a reader would expect angle-resolved polarized Raman on an absorbing anisotropic crystal to consider complex tensor elements and their excitation-wavelength dependence, which this source reviews. To be verified in Phase 7.

## Reading list for Phase 4

High: [34], [20], [24], [42], [52], [54]. Medium, read if time allows: [19].
