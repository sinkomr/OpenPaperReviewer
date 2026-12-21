# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) pump-probe X-ray diffraction at an XFEL and at a synchrotron (Bragg and superlattice reflections); (2) time-resolved second-harmonic generation (SHG) in reflection; (3) fitting of a damped coherent oscillation (background subtraction, damped sinusoid, Fourier transform); (4) a Landau-type coupling model for displacive excitation of coherent phonons; (5) strain-wave propagation in a thin film; (6) static SHG polarimetry and static diffraction for sample characterization; (7) thin-film growth by sputtering. Ad hoc items are written for (1), (2), (3)-(4) and (5), which carry the headline.

Dropped core items (plainly not applicable): C-CONTROLS 2 (randomization and blinding of allocation or analysis: a single-sample instrument-physics measurement with no allocation); C-STATISTICS 2 (effect sizes versus significance thresholds: no hypothesis test is used). C-STATISTICS 1 is kept but read as the number of samples, scans and shots.

### Core items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2-3 and Supp. Figs. 4-7 available with an identifier? | C-AVAILABILITY 1 | Data availability, p. 28 |
| P-2 | Is the analysis (background model, fits, convolution, t0) described well enough to repeat? | C-AVAILABILITY 2 | Methods p. 27-28 |
| P-3 | Does each headline quantity (15 ps, ~1 ns, ~100 fs, 1.4 THz, φ, Dq, ΔI/I) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Figs. 2-3, p. 12-15 |
| P-4 | Are uncertainties carried into derived quantities (Vs, Dc/c, φ-based mechanism assignment, polarization rotation)? | C-UNCERTAINTY 2 | p. 14, 19, 21 |
| P-5 | Are calibrations described: time zero and jitter, fluence, detector, sample orientation? | C-UNCERTAINTY 3 | Methods p. 25-27 |
| P-6 | Is there a control comparison in which the effect should be absent (unpumped, different reflection, different fluence)? | C-CONTROLS 1 | Figs. 1-2, Supp. Figs. 4, 6 |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement rather than argued? | C-CONTROLS 3 | Discussion p. 19-24 |
| P-8 | Is every processing step (ROI, Gaussian fit, background subtraction, convolution) described? | C-PROCESSING 1 | Methods p. 27-28 |
| P-9 | Is the unprocessed data shown next to the processed version for the headline results? | C-PROCESSING 2 | Fig. 3a, Supp. Figs. 4-5 |
| P-10 | Does the oscillation (and the sub-100 fs collapse) survive reasonable changes of the background model and fitting window? | C-PROCESSING 3 | Fig. 3a-b |
| P-11 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H3-H6, H8 |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Fig. 2, Fig. 3 |
| P-13 | Does each conclusion in the abstract and final section correspond to a specific result, stated no more strongly than it? | C-EVIDENCE 3 | Abstract, p. 23-24 |
| P-14 | Is any value beyond an established limit or far beyond best reported values discussed? | C-EVIDENCE 4 | Sound velocity, mode frequency, ΔI/I |
| P-15 | Does each quantity have the same value, with units, everywhere it appears? | C-CONSISTENCY 1 | Figs. 2 vs Supp. Figs. 4-7; text vs figures |
| P-16 | Can derived numbers be recomputed from the given inputs? | C-CONSISTENCY 2 | Vs, Dc/c, f = 1/T, fluence scaling |
| P-17 | Does each figure show what the text says, with axes, units and error bars that allow checking? | C-CONSISTENCY 3 | Figs. 2-3 |
| P-18 | Where two panels or scans are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2b vs Supp. Fig. 7a; Supp. Fig. 4c vs Fig. 2a |
| P-19 | Is the number of independent samples, scans and shots stated, with what counts as one? | C-STATISTICS 1 | Whole paper |
| P-20 | Are the choices that affect the result (which scan is shown, ROI, fit window, exclusions) fixed in advance or disclosed? | C-STATISTICS 3 | Fig. 2b vs Supp. Fig. 7 |
| P-21 | Is the scatter consistent with the measurement noise (shaded bands, point-to-point scatter)? | C-STATISTICS 4 | Figs. 2a-e, 3a, Supp. Figs. 4-5 |

### Ad hoc items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-22 | Time-resolved diffraction: is time zero defined and common to the XFEL, SR and SHG experiments, so that "SHG and superlattice before lattice" is a statement about the same clock? | ad hoc; benchmark: Buzzi et al., Nat. Rev. Mater. 3, 299 (2018) [C-013] | Methods p. 25-27; Fig. 2 |
| P-23 | Time-resolved diffraction on a charge-order reflection: can the contributions of valence contrast and ionic displacement be separated (resonant versus off-resonant energy), and which energy was used? | ad hoc; benchmark: Rettig et al., Phys. Rev. B 99, 134302 (2019) [C-006]; Buzzi [C-013] | p. 11-12, 17-19, Methods p. 25-26 |
| P-24 | Thin-film strain wave: does the transit time agree with thickness over the sound velocity, with stated uncertainties, and is the heating (energy deposited, temperature rise) estimated and compared with the static temperature dependence of the measured quantities? | ad hoc; benchmark: Thomsen et al., Phys. Rev. B 34, 4129 (1986) [C-010] | p. 13-14, 21-23; Supp. Fig. 2b |
| P-25 | Coherent phonon analysis: does the phase argument discriminate displacive from impulsive generation (resonant excitation can give intermediate phases), and does the mode have the symmetry the mechanism requires (A1/fully symmetric)? | ad hoc; benchmarks: Zeiger et al., Phys. Rev. B 45, 768 (1992) [C-004]; Stevens, Kuhl, Merlin, Phys. Rev. B 65, 144304 (2002) [C-009] | p. 15-19, Fig. 3 |
| P-26 | Mode assignment: is the frequency tied to an independent phonon spectrum (Raman, infrared, calculation), and are the structure-factor sensitivities of the monitored reflections calculated for the proposed displacement pattern? | ad hoc; benchmark: Pizzi et al., ACS Nano 15, 12509 (2021) [C-012]; Rettig [C-006] | p. 16-18 |
| P-27 | SHG as a probe: is the pump-induced change in SHG separated from pump-induced changes of the linear optical response at the fundamental and SH wavelengths, and is the mapping of SHG intensity to the order parameter or polarization justified? | ad hoc; benchmark: Denev et al., J. Am. Ceram. Soc. 94, 2699 (2011) [C-011] | p. 14, 20-21; Supp. Notes 2, 4 |

No `user` items: standard review, no concerns given.

## Part B: Reference triage

Record checks were run once with `scripts/verify_citations.py` on all 55 references (DOIs found by Crossref search from the printed reference, then compared with the printed author, year and title; ref. 29 by its arXiv identifier). Every record exists and matches the reference as printed (55 of 55). "Not opened" means only the bibliographic record was reached in Phase 1.

### Priority references

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 25 Fujiwara 2021 | Theoretical basis and sole support for the Cm polar charge-ordered ground state, the SHG-versus-correlation-length link, the 12.9 μC cm^-2 and 16.5° numbers and the high-temperature decorrelation analogue | p. 7, 10, 18, 19, 21, 22; Supp. Note 1 | matches | none found | high |
| 42 Lee 2015 | Source of the key number Vs = 5.88 nm ps^-1 | p. 14 (cited in the text as "bulk LuFe2O4" + 42) | matches | none found | high |
| 47 Zeiger 1992 | Theoretical basis of the DECP assignment (cos dependence) | p. 18-19 | matches | none found | high |
| 22 Yu 2024 | Comparison and method basis: SHG scheme, in-plane collapse, long plateau, excitation scheme; prior LuFe2O4 result the paper builds on | p. 7, 11, 14, 27 | matches | none found | high |
| 46 Liu 2017 | Support for the statement that the 1.4 THz mode couples to charge order (a collective charge-density excitation at 0.85-1.15 THz); also a possible alternative assignment | p. 18 | matches | none found | high |
| 48 Rettig 2019 | Precedent for separating coherent lattice motion from charge order in a manganite | p. 18-19 | matches | none found | medium |
| 44 Tan 2012 | Source of the graphite 43 cm^-1 comparison frequency | p. 17 | matches | none found | medium |
| 45 Zhao 2013 | Source of the MoS2 32 cm^-1 comparison frequency | p. 17 | matches | none found | medium |
| 43 Pizzi 2021 | Source of the ~100 cm^-1 boundary between interlayer and intralayer modes | p. 17 | matches | none found | medium |
| 33 Beaud 2014 | Precedent: single time-dependent order parameter in a manganite | p. 9 | matches | none found | low |
| 35, 36, 37 Sakagami 2021, Yu 2023, Wang 2025 | Support for single-domain growth, film SHG and "nominally identical films" | p. 10, 24; Supp. | match | 37: erratum published (J. Phys. Soc. Jpn. 94, 118001, 15 Nov 2025; record only, content not opened; journal page not reachable) | medium |
| 51 Amano 2024 | Comparison: strain-wave-paced Mott transition in V2O3 | p. 23 | matches | publisher correction (doi:10.1038/s41567-024-02699-3), not opened | low |
| 8 Hoang 2025 | Support for "photoexcitation can reduce polarization faster than ions can move" and for the novelty framing | p. 4, 23 | matches | none found | medium |
| 31 Buzzi 2018 | Review: charge order melting ahead of the lattice | p. 8 | matches | publisher correction (doi:10.1038/s41578-018-0028-5), not opened | low |

### Background references (low priority)

Refs 1-7, 9-10, 12-21, 23-24, 26-28, 30, 32, 34, 38-41, 49-50, 52-55 are background, instrument descriptions or precedents. Record and notice checks: all match; ref. 11 (Chen 2016) has a published Comment (Durbin, Phys. Rev. B 97, 226101, 2018, on the diffraction modelling of the BaTiO3 intensity change; record only, relevant to the background sentence on p. 5 only); ref. 29 (Kikkawa et al., arXiv:2607.09425, a 2026 preprint on LuFe2O4, not YbFe2O4, cited on p. 7 for electronic reversal of polarization; the abstract speaks of reversing the charge-ordering direction and non-reciprocal resistivity; not peer reviewed). Reference 16 (Ikeda 2005) and refs. 26-27 (the polar-versus-nonpolar debate) are background; no claim of the paper depends on them.

### Incomplete or placeholder citations

None found. All 55 numbered references are cited in the text (checked by number); ref. 53 appears only in the Methods (p. 25) and 54-55 only in the Methods. The supplement's own reference list has 4 entries, all cited (Supp. refs 1-2 duplicate main refs 35 and 25, 3-4 duplicate 36-37).

### Relevant work not cited

- Thermal-expansion and temperature-dependence data for the c axis and charge order of the same film, which would allow a transient-temperature comparison, are not cited; none is named as a specific source here.
- Nothing else is named as a specific source whose absence a reader would expect.

## Reading list for Phase 4 (fixed at the end of Phase 2)

Refs 25, 42, 47, 22, 46, 48, 44, 45, 43. Ref. 42 can be reached at abstract level only; the others are opened at the access levels recorded in their deep-dive files.
