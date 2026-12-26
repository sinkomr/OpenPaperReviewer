# Phase 1: Checklist and reference triage

Mode: standard review, no user concerns. All seven core cards apply (the paper reports measured quantities and shows processed spectra); none dropped.

## Part A: Checklist

Techniques the paper uses: Raman spectroscopy (headline), X-ray photoelectron spectroscopy (headline), cross-sectional STEM-EDS (headline), MBE growth with in-situ AlOx capping as an oxidation control (headline), angle-resolved Raman (supporting), XRD/RHEED/PEEM/momentum microscopy (sample quality), DFT phonons (supporting). Ad hoc items were written for Raman, XPS, STEM-EDS and the capping control. Not written for: XRD, RHEED, PEEM, momentum microscopy, DFT phonons (none carries a headline claim) or for angle-resolved Raman, which is covered by P-19 under Raman.

### Core cards

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | Data availability statement, p. 16; Figs. 1, 3, 4, 5 |
| P-2 | Is the analysis described well enough to repeat (XPS fits, EDS quantification, Raman baseline and peak extraction)? | C-AVAILABILITY 2 | Methods pp. 13–15; Fig. 3, 4f, 5c |
| P-3 | Does each reported quantity (peak positions, binding energies, Te:Mn ratio, intensities) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Abstract; Figs. 1, 3, 4f, 5c |
| P-4 | Are uncertainties carried into derived quantities (peak-intensity growth rates, Te:Mn ratio, "Te enrichment")? | C-UNCERTAINTY 2 | Fig. 4f, 5c |
| P-5 | Is the calibration of each instrument described (Raman wavenumber axis, XPS binding-energy scale, EDS)? | C-UNCERTAINTY 3 | Methods pp. 13–15 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown absent there (never-exposed MnTe; capped MnTe; Te-free film)? | C-CONTROLS 1 | Fig. 5d, Fig. 3 "0 min", Fig. 1d |
| P-7 | Were steps taken against expectation (which spots, which spectra were shown; order of measurements)? | C-CONTROLS 2 | Figs. 1, 5 |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement, not only argued against (laser heating or photodecomposition without air; thickness or cap effects on laser dose; Te oxides; a contribution from intrinsic MnTe at ≈90 cm⁻¹)? | C-CONTROLS 3 | Abstract; pp. 9–12 |
| P-9 | Is each step between raw data and plotted result described (Raman normalization, baseline, XPS background, EDS ratio smoothing)? | C-PROCESSING 1 | Figs. 1, 3, 4f, 5 |
| P-10 | Are raw data shown or available next to the processed version? | C-PROCESSING 2 | Figs. 1, 3, 4 |
| P-11 | Do the features survive reasonable processing changes (peak positions, Te⁰/Te²⁻ shift, ratio peak in Fig. 4f)? | C-PROCESSING 3 | Fig. 3c, 4f |
| P-12 | Is evidence strong enough for each tier-3 claim (all peaks extrinsic; laser-induced Te nucleation; "unambiguous")? | C-EVIDENCE 1 | Abstract; pp. 11–12 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Abstract; Figs. 1–5 |
| P-14 | Does each conclusion in the abstract and conclusions match a specific result, stated no more strongly than that result? | C-EVIDENCE 3 | Abstract; pp. 11–12 |
| P-15 | Does any value lie beyond established limits or standard values (Te 3d binding energies; Te phonon frequencies; EDS ratios)? | C-EVIDENCE 4 | Figs. 1, 3c, 4f |
| P-16 | Are the same samples and values stated everywhere (26 min vs Fig. 5a; "films" vs one capped film; samples per figure)? | C-CONSISTENCY 1 | Abstract; pp. 3, 9–11; Fig. 1 |
| P-17 | Can quoted numbers be recomputed (lattice mismatch, XRD c, laser power density, Te:Mn)? | C-CONSISTENCY 2 | pp. 8–9, 13, SI |
| P-18 | Do figures show what the text says, with labelled axes (Fig. 5d y-axis, Fig. 3 y-axes, Fig. 4 maps)? | C-CONSISTENCY 3 | Figs. 3, 4, 5d, S2 |
| P-19 | Where two panels are separate measurements, do they show different data (Fig. 5a vs 5b "0 min"; Fig. S6 vs 5a)? | C-CONSISTENCY 4 | Figs. 5a/5b, S6 |
| P-20 | Number of independent samples per result, and what counts as one? | C-STATISTICS 1 | All figures |
| P-21 | Are effect sizes given with uncertainties (peak-height growth, laser acceleration)? | C-STATISTICS 2 | Fig. 5c |
| P-22 | Are analysis choices disclosed (which spots, which spectra shown, baseline)? | C-STATISTICS 3 | Figs. 1, 5 |
| P-23 | Is the scatter consistent with the measurement (Fig. 5c has no repeats)? | C-STATISTICS 4 | Fig. 5c |

### Ad hoc items (benchmark sources go through Phase 7)

**Raman spectroscopy (laser heating and photodecomposition as an alternative to air exposure).**

| Id | Question | Source | Where |
|---|---|---|---|
| P-24 | Is the laser power density at the sample stated, and is it shown by a power series, with a no-air (vacuum or inert) comparison, that the Te lines are not produced by laser heating or photodecomposition of the telluride? Tellurides are known to produce elemental-Te Raman lines under laser illumination. | ad hoc; benchmark: F. J. Manjón et al., Anomalous Raman modes in tellurides, J. Mater. Chem. C 9, 6277 (2021), doi:10.1039/D1TC00980J (paper's own ref. [28]; C-006; publisher text not reachable from this environment, so its use here is at the access level reached in Phase 4) | Fig. 5; pp. 9–12, 14 |
| P-25 | Are the Te line positions, widths and polarization selection rules compared quantitatively with a reference, within the resolution and calibration of the spectrometer, and is the 90 cm⁻¹ band (E mode of Te vs calculated MnTe E2g at 93.7–94.8 cm⁻¹) separated? | ad hoc; benchmark: ref. [28] (C-006) and the paper's ref. [30] (C-012; D.-Q. Yang et al., Phys. Status Solidi B 259, 2100625 (2022), doi:10.1002/pssb.202100625) | Figs. 1, S2, S7 |

**XPS.**

| Id | Question | Source | Where |
|---|---|---|---|
| P-26 | Are the Te⁰ and Te²⁻ components fitted with stated constraints, with an energy scale referenced to a stated line, a stated sample temperature and charging check, and is the Te-oxide region (≈575–577 eV) shown? | ad hoc; benchmark: M. Fairley et al., Systematic and collaborative approach to problem solving using X-ray photoelectron spectroscopy, Appl. Surf. Sci. Adv. 5, 100112 (2021), doi:10.1016/j.apsadv.2021.100112 (C-013; publisher not reachable; marked unverified judgement unless opened) | Fig. 3, S4; pp. 6–7, 14 |
| P-27 | Are intensity-ratio arguments (Te drop with Mn constant) supported by a stated attenuation model (inelastic mean free path, overlayer thickness) and measured areas, not by visual peak height? | ad hoc; benchmark: same as P-26 | Fig. 3; p. 7 |

**STEM-EDS.**

| Id | Question | Source | Where |
|---|---|---|---|
| P-28 | Is the Te:Mn ratio quantified (sensitivity factors, thickness, absorption, counting statistics), and is the apparent Te enrichment tested against interface roughness (projection through the lamella thickness), probe broadening, beam damage and Ga/oxidation artefacts of the lamella? | ad hoc; benchmark: M. Watanabe and D. B. Williams, The quantitative analysis of thin specimens: a review of progress from the Cliff-Lorimer to the new ζ-factor methods, J. Microscopy 221, 89 (2006), doi:10.1111/j.1365-2818.2006.01549.x (C-014; not opened in this run unless noted in Phase 7) | Fig. 4; pp. 8–9, 15 |

**Capping control.**

| Id | Question | Source | Where |
|---|---|---|---|
| P-29 | Is the capped film measured under the same laser power, spot, acquisition time and instrument as the uncapped film, and is it shown that the cap does not itself change laser absorption or heat sinking? | ad hoc; benchmark: none beyond P-24; marked unverified judgement | Fig. 5d; pp. 10–11 |

## Part B: Reference triage

References 1–52 (main) and SI 1–14 were checked with `scripts/verify_citations.py` on 2026-12-18 (52 main references with an identifier). Result: 50 match; 2 differ in a minor field. No reference was "not found". Record notices: one (ref. [14], Takegami et al., PRL 135, 196502: a correction notice is attached to the record; background reference only, no claim of this paper leans on it).

### Records that differ or carry a notice

- [27] Fahmy et al., arXiv:2512.18534: reference text gives "Feb. 19, 2026" and the title "Weyl Magnons in the Non-Coplanar Antiferromagnet MnTe$_2$"; the arXiv record is dated 2025 (arXiv number 2512) with the title "Towards the First Realization of Weyl Magnons in the Non-Coplanar Antiferromagnet MnTe$_2$". Probably a later version; background for the MnTe₂ statement.
- [42] Kim et al., IEEE Trans. Magn. 45, 2424 (2009): first author "W. Kim" in the text, "Woochul Kim" in the record. Form only.
- [14] Takegami et al.: record carries a correction notice (doi:10.1103/512v-n5f9). Background.

### References that carry weight

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [23] Uykur et al., arXiv:2603.06460 | Basis of "previously reported but unassigned Raman modes" (p. 3); the 175 cm⁻¹ MnTe₂ attribution (p. 2); "expected Raman spectrum for pristine MnTe" (p. 11); MnTe₂ origin of 175 (p. 11) | pp. 2, 3, 11 | matches | high |
| [25] Sheokand et al., arXiv:2605.26075 | Cited as reporting 120/140 as intrinsic modes (p. 2) and as the "expected" pristine spectrum (p. 11) | pp. 2, 11 | matches | high |
| [21] Wu et al., arXiv:2503.17742 | Same double use; the "leakage"/inversion-breaking interpretation of 175 cm⁻¹ | pp. 2, 11 | matches | high |
| [24] Zhang et al., J. Raman Spectrosc. 51, 1383 (2020) | Same double use; source of the ≈95 cm⁻¹ E2g assignment | pp. 2, 11 | matches | high |
| [32] Bey et al., Phys. Rev. Mater. 9, 074404 (2025) | Prior report that surface oxidation of MnTe/GaAs produces amorphous MnOx over a Te-rich, Mn-deficient region; basis of the mechanism (pp. 3, 7, 8, 11) | pp. 3, 7, 8, 11 | matches | high |
| [22] Thapa, Belashchenko, Mazin, Phys. Rev. B 114, 074416 (2026) | Theory: the 120/140 peaks are not Γ-point optical phonons; plasmonic origin proposed for 175 | pp. 2 | matches | medium |
| [28] Manjón et al., J. Mater. Chem. C 9, 6277 (2021) | Anomalous Raman modes in tellurides from Te; basis of the general mechanism | pp. 2, 3, 11, 12 | matches | high |
| [48] Shao et al., arXiv:2602.11645 | Only support for "The AlOx capping layer protects the MnTe surface from air-induced oxidation" (p. 11) | p. 11 | matches | high (validity of the capping control) |
| [49] Torun et al., Adv. Mater. 35, 2210446 (2023); [50] Capelo et al., J. Mater. Res. Technol. 13, 1296 (2021) | Sole outside support for laser-induced nucleation of Te nanocrystals (tier-3 claim H10) | p. 11 | match | high |
| [26] Wulferding et al., arXiv:2607.02114; [27] Fahmy et al. | MnTe₂ Raman origin of the 175 cm⁻¹ peak (with [23]) | pp. 2, 11 | match (with the note above) | medium |
| [39] Iwanowski et al., J. Alloys Compd. 491, 13 (2010); [44] Jiao et al., J. Supercond. Nov. Magn. 34, 1485 (2021) | Source of the Te²⁻ binding energy and the MnTe XPS line shapes (p. 6–7) | pp. 6–7 | match | medium |
| [30] Yang et al., Phys. Status Solidi B 259, 2100625 (2022); [SI 10] Wang et al., ACS Appl. Nano Mater. 5, 1767 (2022) | Te Raman mode positions and symmetries | p. 2; SI p. 22 | [30] matches; SI 10 not checked | medium |
| [45]–[47] Julien; Macrelli; Mironova-Ulmane | Mn-oxide Raman bands (506, 537 cm⁻¹) | pp. 9–10 | match | low (a weak supporting item) |
| [35]–[38] Eraky; Graf; Dupin; Cottre | XPS binding energies for O 1s of oxides and hydroxides | p. 6 | match | low |
| [40]–[43] Mori; Iwanowski (×2); Kim | XPS of MnTe | p. 6 | match (one first-name difference) | low |

**Low priority, background.** [1]–[20] (altermagnetism, Raman of magnets, MnTe experiments): all records match, except for the note on [14]. [29] Antony et al., [31] Fonseca et al. (anomalous Raman modes in other tellurides, cited as precedent): match. [33], [34] (photoemission of MnTe): match. [51] Bey et al., arXiv:2603.00242 (source of the lattice parameters in Table S1 and the SrF₂ growth): match. [52] Adel et al.: match. SI references 1–14 were not individually checked by the script (SI [1]–[4] background for the vibrational properties; [5]–[7] VASP and Phonopy; [8] = main [51]; [9] = main [52]; [10]–[14] Te Raman and Mn-oxide Raman, with [12]–[14] = main [46], [45], [47]).

### Incomplete or placeholder citations in the text

- None found: no "[ref]" or numbers without entries. Citation numbers in the Introduction at "[15] [16], [17],[18],[19],[20]" are well formed.
- Ref. [30] (Yang et al., Te Raman and infrared) is cited on p. 2 for elemental-Te modes (appropriate) and again on p. 5 in the group "[7], [30], [31],[32],[33],[34]" for near-E_F Te 5p states seen by photoemission; [30] and [31] (Fonseca, GaTe Raman) are not photoemission studies of MnTe. Cosmetic; noted for Phase 3.
- Sentence at p. 11: "and does originate from MnTe₂ phase impurities" reads as a dropped "not"; the context (the line is attributed to MnTe₂) suggests the intended meaning is that the line originates from MnTe₂, so the sentence is probably as intended but unclear.

### Relevant work the paper does not cite

No specific source that I could open in this run and name with confidence beyond those the paper already cites; none listed.

## Reading list for Phase 4 (provisional; fixed at the end of Phase 2)

[23] Uykur, [25] Sheokand, [21] Wu, [24] Zhang, [32] Bey (PRM), [48] Shao, [28] Manjón, [49] Torun and [50] Capelo, plus [22] Thapa if reachable. Publisher-hosted texts cannot be reached from this environment (network policy); arXiv texts can. Sources that can be reached only at abstract or metadata level will be recorded as such.
