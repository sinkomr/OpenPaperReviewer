# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) THz-pump / hard-X-ray-diffraction-probe at an XFEL, with rocking curves and 3D reciprocal-space maps; (2) THz generation and free-space field characterization by EO sampling; (3) THz-pump / 800-nm and 400-nm transmission probe; (4) THz-pump / SHG probe; (5) far-infrared reflectivity, Kramers–Kronig analysis and Lorentz-oscillator modelling of the dielectric function. Ad hoc items were written for techniques 1, 3, 4 and 5 (technique 2 enters through P-22). There are no user concerns (standard review).

Dropped core items: protection against expectation (C-CONTROLS 2: randomization and blinding do not plainly apply to a pump–probe physics measurement), and effect sizes against thresholds (C-STATISTICS 2: the paper draws no conclusion from a significance threshold; the issue of uncertainties is covered by P-3).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; data statement |
| P-2 | Is the analysis code available, or is the analysis (fits, field-odd/even decomposition, reciprocal-space mapping, Eq. 1) described precisely enough to repeat? | C-AVAILABILITY 2 | Figs. 2–3, Methods p. 16, Supp. Notes 1–3 |
| P-3 | Does each headline quantity (Δφ0, d33, ω, τ, r33, ΔI_SH/I0, Q33) carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | pp. 4–12 |
| P-4 | Are uncertainties and assumptions propagated into derived quantities (strain → d33, ΔT/T0 → Δn/n → r33, ΔI_SH → ΔP → Q33)? | C-UNCERTAINTY 2 | pp. 4, 11–12; Supp. Notes 6, 9, 10 |
| P-5 | Are the calibrations described: THz field strength and its conversion to the field in the crystal, X-ray photon energy and angle, detector geometry, arrival-time monitor? | C-UNCERTAINTY 3 | Methods pp. 14–16 |
| P-6 | Is there a measurement in which the claimed effect should be absent (a reference crystal, an orientation with no c-axis field component, or a no-sample signal) and is it shown to be absent there? | C-CONTROLS 1 | Figs. 3–4 |
| P-7 | For each headline interpretation (phonon-polariton oscillation, polariton-enhanced EO effect, departure of Q33), is each ordinary alternative tested by a measurement and not only argued? | C-CONTROLS 3 | pp. 7–13 |
| P-8 | Is each processing step described: normalization, waveform subtraction, field-odd/even separation, FFT windowing, fitting parameters and ranges? | C-PROCESSING 1 | Fig. 3, Eq. 1, Supp. Note 2 |
| P-9 | Is the unprocessed signal (single-shot or unsubtracted ΔI/I0 without the aE + bE² model; raw transmission traces) shown beside the processed? | C-PROCESSING 2 | Fig. 3a,b |
| P-10 | Does the 1.7 THz feature survive reasonable changes of the subtraction model and the fit window? | C-PROCESSING 3 | Fig. 3a,b |
| P-11 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | C-04, D-05, D-07, E-04, F-01 |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | pp. 7–13 |
| P-13 | Does each concluding statement trace to a specific result at the same strength? | C-EVIDENCE 3 | Abstract, p. 12 |
| P-14 | Is any value beyond established limits or far beyond other reports, and is it accounted for (effective r33 ≈ 12× static; "strain 10⁻⁵" with E-field)? | C-EVIDENCE 4 | p. 11; Supp. Fig. S5 |
| P-15 | Do the same samples and values appear consistently (fields 0.14/0.42/0.3/0.4 MV/cm, Δφ0, 1.5 vs 1.1% polarization change, k values, abstract vs text)? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can the quoted derived numbers be recomputed from the stated inputs? | C-CONSISTENCY 2 | pp. 4, 11–12; Supp. Notes 5, 6, 9, 10 |
| P-17 | Does each figure show what the text says, with axes, units and fields that allow checking (delay of Fig. 2, field scales, panel e/f lobes)? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-18 | Where panels are separate measurements, do they show different data (Fig. 4e vs 4h; S2a vs Fig. 3a)? | C-CONSISTENCY 4 | Figs. 3, 4, S2 |
| P-19 | Is the number of independent samples, scans and shots stated, and what counts as a replicate? | C-STATISTICS 1 | whole paper |
| P-20 | Were choices that affect the result (which delay for Fig. 2, which φ for Fig. 3, fit window, which waveform polarity) fixed in advance or disclosed? | C-STATISTICS 3 | Figs. 2–3 |
| P-21 | Does the scatter match the stated measurement (noise in Figs. 3a, 4f, S1a; curves vs data)? | C-STATISTICS 4 | Figs. 3, 4, S1, S2 |
| P-22 | ad hoc (XRD/THz geometry): Is every field-referenced coefficient (d33, r33, Q33) defined with the field inside the crystal, using the dielectric boundary conditions of the actual geometry (p-polarized obliquely incident THz on a z-cut crystal; in-plane polarization on an x-cut crystal)? Benchmark: standard electrodynamics of dielectric interfaces (textbook; **unverified judgement**). | ad hoc | pp. 4, 11–13 |
| P-23 | ad hoc (XRD): In a THz-pump X-ray rocking-curve study, is the response measured at several field strengths and delays, and is a peak shift attributed to strain only after separating tilt? Benchmark: C-002 (Chen et al., BaTiO3), which shows rocking curves at several delays, a field scaling, and the stated time-scale argument. | ad hoc | Fig. 2, Supp. Note 1 |
| P-24 | ad hoc (mode assignment): When a THz-driven oscillation is assigned to a lattice mode, is its frequency shown to be independent of the drive spectrum and wavevector-selection, and is its amplitude shown as a function of field? Benchmark: C-001 (Dastrup et al.), where the observed polariton frequency (3.9 THz) is set by the probe's wavevector selection, and the field dependence of the amplitude is shown. | ad hoc | Fig. 3, pp. 7–10 |
| P-25 | ad hoc (THz–optical transmission): Are velocity mismatch and absorption of the THz pulse through the crystal thickness taken into account when a transmission change is converted into an index change and an EO coefficient? Benchmark: C-003 (Lu et al.) stresses phase matching for THz-regime phonon-polariton nonlinearity; the rest is **unverified judgement**. | ad hoc | Fig. 4a–f; Supp. Note 6 |
| P-26 | ad hoc (THz-induced SHG): Is the SH intensity change separated from THz-induced changes of the linear transmission at ω and 2ω and of the phase mismatch before it is read as a change of the nonlinear polarization? Benchmark: none found; **unverified judgement**. | ad hoc | Fig. 4g–i; Supp. Note 9 |
| P-27 | ad hoc (dielectric modelling): Are the oscillator parameters used to compute a dispersion constrained by measured data in the frequency range where they are applied, and does the model dielectric function respect the known polar-mode structure? Benchmark: none found; **unverified judgement**. | ad hoc | Fig. 3d; Supp. Note 4, Table S1 |

## Part B: Reference triage

Record check: every reference with a DOI could be looked up. For references without a printed DOI the DOI was found by a Crossref bibliographic query and the record was then checked with `verify_citations.py` against the paper's reference text: 54 of 54 looked up (the main-text references [1]–[50] and four supplementary ones, [S5], [S10], [S11], [S13]): 53 match, one differs ([35]: record gives online publication 2025, the paper gives 2026; volume 17 is the 2026 volume, so this is a date convention, not an error). The other supplementary references were not checked (they are background for the SHG comparison list).

Notices found on records: [13] correction (doi:10.1103/57p8-7mh9 as listed by the script: a correction notice), [16] correction (doi:10.1038/s41567-025-02940-7), [S10] erratum (doi:10.1364/josab.616304, JOSA B 43, 2788 (2026); it concerns the column labelling for the 5 mol. % doped crystal, not undoped congruent LiNbO3; read via the Crossref abstract, C-012). A published Comment on [14] exists (Phys. Rev. B 97, 226101 (2018)); it was not read. None of these references is the sole support of a claim.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [30] Dastrup, Hall, Johnson, APL 110, 162901 (2017) | basis of method (THz drives polaritons through their IR activity); comparison: probe wavevector selection | pp. 2, 9–10; S9 | matches | none | high |
| [37] Warner, Onoe, Coquin, JASA 42, 1223 (1967) | source of a number (static d33 ≈ 6 pm/V; ε33 = 30, d33 = 6 in Supp. Note 10) | p. 4; S33 | matches | none | high |
| [38] Yamada, Niizeki, Toyoda, JJAP 6, 151 (1967) | source of a number (static d33 ≈ 16 pm/V; ε33) | p. 4; S34 | matches | none | high |
| [43] Kaminow, Johnston, Phys. Rev. 160, 519 (1967) | theoretical basis (sources of the EO effect) | p. 11 | matches | erratum (Phys. Rev. 178, 1528) named in the paper | high |
| [44] Wemple, DiDomenico, Camlibel, APL 12, 209 (1968) | source of a number (P_S = 0.71 C/m²) | p. 12; S32 | matches | none | high |
| [S11] De Toro, Serrano, Cabrera, Opt. Commun. 154, 23 (1998) | comparison/benchmark: static r33(632.8 nm) | Supp. Note 8 | matches | none | high |
| [S13] Yonekura, Jin, Takizawa, JJAP 47, 5503 (2008) | comparison/benchmark: dispersion of static r33 | Supp. Note 8 | matches | none | high |
| [39] Barker, Loudon, Phys. Rev. 158, 433 (1967) | cited as support for ISRS oscillations at 1.3–4.1 THz detected by an 800-nm probe (p. 9); theoretical basis of polariton dispersion (p. 9) | pp. 9 (twice) | matches the cited record | none | medium (cited for a statement the record cannot support: the 1967 date predates femtosecond 800-nm sources) |
| [36] Lyford et al., Acta Cryst. A71, 255 (2015) | one of several supports: PDI satellites; Darwin width | p. 5; S1 | matches | none | medium |
| [14] Chen et al., PRB 94, 180104(R) (2016) | comparison (delayed expansion in BaTiO3 film) | p. 10 | matches | a Comment exists (PRB 97, 226101); not read | medium |
| [34] Lu et al., Nat. Commun. 12, 3183 (2021) | one of several supports (phonon-polaritons enhance χ(2) at THz) | p. 2 | matches | none | medium |
| [41] Cavalleri et al., Nature 442, 664 (2006) | one of several supports (X-ray probe, LiTaO3 at 1.5 THz) | p. 9 | matches | none | medium |
| [40] Kojima et al., JJAP 55, 10TC02 (2016); [29] Bakker, Hunsche, Kurz, PRB 50, 914 (1994) | theoretical/background for A1 polariton branches | pp. 2, 9 | match | none | medium |
| [S10] Zelmon, Small, Jundt, JOSA B 14, 3319 (1997) | source of a number (refractive indices 2.1755 and 2.3321) | Supp. Notes 6, 8 | matches | erratum, doped crystal only (see above) | medium |
| [45] Hoang et al., Nat. Commun. 16, 7966 (2025); [42] Gollwitzer et al., PRL 135, 116906 (2025) | comparison/background | pp. 10, 12 | match | none | low |
| [47] Kida et al., ACS Photonics (2026), DOI 10.1021/acsphotonics.6c02028 | basis of THz source characteristics (waveform) | Methods p. 14 | matches (the record exists, so the "accepted for publication" status in the paper is now a published record) | none | low |
| [S12] Chelladurai et al., Frontiers in Optics 2022 (conference paper) | comparison: r33 at 0.27 THz in thin films | Supp. Note 8 | not checked (conference abstract, no DOI) | — | low |
| Other references [1]–[13], [15]–[28], [31]–[33], [35], [46], [48]–[50] | background | introduction, Methods | match, except as noted above | [13], [16] corrections, not relied on | low |

**Incomplete or placeholder citations in the text:** the supplementary-information address in "Additional information" (p. 18) is blank. The sentence "oscillations at 1.3 THz, 2.4 THz, 3.4 THz, and 4.1 THz in LiNbO3 detected by 800-nm probe [39]" (p. 9) cites a 1967 reflectivity study, while the corresponding supplementary sentence (Supp. Note 4) cites [S4]–[S8] (ISRS studies); [39] looks like a wrong number.

**Relevant work not cited:** none that can be named and verified in this run.

## Citation table started in this phase

C-001 [30] Dastrup et al. (full text read); C-002 [14] Chen et al. (full text read); C-003 [34] Lu et al. (full text read); C-004 [36] Lyford et al. (abstract); C-005 [39] Barker and Loudon (record only); C-006 [37] (record only); C-007 [38] (record only); C-008 [43] (record only); C-009 [44] (record only); C-010 [S11] (record only); C-011 [S13] (record only); C-012 [S10] erratum (Crossref abstract); C-013 refined LiNbO3 lattice constants, Acta Cryst. B (2017) (search-result snippet only, unverified). Details are in `citations.json`.
