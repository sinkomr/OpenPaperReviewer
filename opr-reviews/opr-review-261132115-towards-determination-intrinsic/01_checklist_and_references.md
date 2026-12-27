# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run; see 07_verification.md).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose `applies_when` matches:

- `physics/methods/model-fitting.md` (T-MODEL-FITTING): every quantity rests on a 5-component lineshape fit and on Arrhenius fits.
- `physics/condensed-matter/spin-resonance.md` (T-SPIN-RESONANCE): g-factors and linewidths are extracted from Larmor peaks (items 1 and 4 only; FMR, spin-pumping and microwave items do not apply).
- `physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): claims rest on a noise spectrum near the shot-noise floor.
- `physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): temperature dependence 3.2–15 K and a low-temperature saturation.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): all results come from one crystal and are compared with other laboratories' samples.
- `physics/condensed-matter/optical-spectroscopy.md` (T-OPTICAL-SPECTROSCOPY): the spatial-distribution argument rests on the absorption coefficient and on transmission (items 1 and 6 only).

Considered and not selected: `condensed-matter/ultrafast-spectroscopy.md` (the single PL spectrum only locates probe energies; no claim rests on PL lifetimes or yields); `condensed-matter/crystal-growth.md` (no claim about phase purity or stoichiometry; representativeness is covered by the reproducibility card); `methods/sample-environment.md` (field-at-sample calibration covered by T-SPIN-RESONANCE item 1).

Techniques with no card: optical spin noise spectroscopy with homodyne detection (headline technique) — ad hoc items AH-1 to AH-5 below.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | all figures |
| P-2 | Is the analysis (fit code, constraints) available or described well enough to reimplement? | C-AVAILABILITY 2 | Secs. III–VII |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Table I vs text vs figures |
| P-4 | Can derived numbers be recomputed from given inputs? | C-CONSISTENCY 2 | Eqs. (3)–(8), Table I |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3, 4, 6, 7, 8 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 5(b) vs 7(a) lowest T (stated to be the same spectrum); Fig. 8 |
| P-7 | Is there a control where the effect should be absent (e.g. zero-field or off-resonance reference spectrum)? | C-CONTROLS 1 | Sec. II, III |
| P-8 | Is each headline interpretation tested against ordinary alternatives by measurement, not argument? | C-CONTROLS 3 | Secs. IV, VI, VII |
| P-9 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | HF dominance; spatial distribution |
| P-10 | Do abstract and conclusions match the body in scope and qualification? | C-EVIDENCE 3 | Abstract, Secs. VIII–IX |
| P-11 | Is each processing step between raw spectra and plotted results described? | C-PROCESSING 1 | background/shot-noise normalization, fits |
| P-12 | Do the features survive reasonable changes in processing/fit choices? | C-PROCESSING 3 | fixed σ = σ0; number of components |
| P-13 | Is the number of independent samples stated? | C-STATISTICS 1 | one crystal |
| P-14 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Sec. VI comparisons |
| P-15 | Are the analysis choices (which spectra shown, what was fixed) disclosed? | C-STATISTICS 3 | Secs. III–VII |
| P-16 | Is the scatter consistent with stated uncertainties? | C-STATISTICS 4 | Figs. 3, 6, 7 |
| P-17 | Does each reported quantity carry an uncertainty and say how it was obtained? | C-UNCERTAINTY 1 | Table I, Table II, Figs. 4, 6 |
| P-18 | Are uncertainties propagated into derived quantities, including model assumptions (masses, A, vc)? | C-UNCERTAINTY 2 | aloc, σ from aloc, D |
| P-19 | Is the calibration of field, frequency and power described? | C-UNCERTAINTY 3 | Sec. II |
| P-20 | Is the number of components and lineshape justified and matched to what the data resolve? | T-MODEL-FITTING 1 | 3 Voigt + 2 Lorentzians |
| P-21 | Are parameter correlations reported, and is each key parameter determined on its own? | T-MODEL-FITTING 2 | h1/h2 widths and areas; γa–Ea |
| P-22 | Are residuals shown? | T-MODEL-FITTING 4 | all fits |
| P-23 | Is the added component (second hole line) supported by a model-comparison criterion? | T-MODEL-FITTING 5 | Sec. III, VIII |
| P-24 | Are fixed parameters stated and is sensitivity to them shown? | T-MODEL-FITTING 6 | σ = σ0; fixed widths in Sec. VII; m = 0.2 m0 |
| P-25 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | Table I |
| P-26 | Are widths large compared with instrumental resolution/response? | T-MODEL-FITTING 8 | FWHM 30–90 MHz vs digitizer resolution |
| P-27 | How were the field at the sample and the frequency axis determined (g-factor calibration)? | T-SPIN-RESONANCE 1 | Fig. 3, Table I |
| P-28 | Which lineshape and linewidth definition are used and converted consistently? | T-SPIN-RESONANCE 4 | Eqs. (2)–(4) |
| P-29 | Is the background at the measurement frequency (spectrum without the spin signal) shown and subtracted? | T-LOW-NOISE-ELECTRONICS 2 | Sec. II, Fig. 2(c) |
| P-30 | Is the noise floor (shot-noise level) stated and compared with signal? | T-LOW-NOISE-ELECTRONICS 4 | "Shot noise units" in figures |
| P-31 | Which thermometer and calibration give the quoted temperatures? | T-CRYOGENICS-THERMOMETRY 1 | Sec. VI |
| P-32 | Is the sample at the thermometer temperature under probe illumination (laser heating)? | T-CRYOGENICS-THERMOMETRY 2 | Secs. V, VI (350 W/cm2 used for T dependence) |
| P-33 | How long was the system left to settle? | T-CRYOGENICS-THERMOMETRY 7 | Sec. VI |
| P-34 | How many samples were measured and is the one shown typical? | T-REPRODUCIBILITY 1 | Sec. II |
| P-35 | Are replicate results from independent preparations? | T-REPRODUCIBILITY 2 | all |
| P-36 | Are sample history and ageing (surface degradation) stated? | T-REPRODUCIBILITY 5 | Sec. VII (surface electrons) |
| P-37 | When results are compared with other laboratories, are sample and condition differences stated? | T-REPRODUCIBILITY 6 | comparison with [4], [5], [7] |
| P-38 | How is the absorption coefficient at the probe energies known? | T-OPTICAL-SPECTROSCOPY 1 | Sec. VII, [40] |
| P-39 | Is the probe polarization stated relative to the crystal axes in a birefringent, possibly twinned crystal? | T-OPTICAL-SPECTROSCOPY 6 | Sec. II |
| P-40 | (AH-1) Is the measurement shown to be non-perturbative, e.g. widths and areas extrapolated to zero probe power? | ad hoc; benchmark [C-009], [C-010] | Sec. V |
| P-41 | (AH-2) Is the carrier assignment of each line based on its g-factor over the field range, including sign and anisotropy? | ad hoc; benchmark [C-010], [C-005] | Sec. III |
| P-42 | (AH-3) Is the non-spin background removed by a reference spectrum (e.g. zero or high field) and is normalization to shot noise described? | ad hoc; benchmark [C-010] | Sec. II |
| P-43 | (AH-4) When amplitudes from Kerr (reflection) and Faraday (transmission) detection are compared, are the different spectral (detuning) responses of each signal accounted for? | ad hoc; benchmark [C-009], [C-004] | Sec. VII |
| P-44 | (AH-5) Is the hyperfine model (frozen nuclear field, Gaussian width = δe/√2) applied within its validity (δe T2 vs 1, field range)? | ad hoc; benchmark [C-004], [C-003] | Secs. III, VI |

Dropped card items: T-SPIN-RESONANCE 2, 3, 5–8 (microwave power, spin counting, FMR, damping, spin pumping, rectification: no such measurements); T-LOW-NOISE-ELECTRONICS 1, 3, 5–8 (grounding, impedance, lock-in phase, harmonics, gain chain: no claim on absolute electrical levels; the spectrum is normalized to shot noise); T-MODEL-FITTING 3 (weighting) is folded into P-25; T-CRYOGENICS 3–6 (device electron temperature, thermometer self-heating, RF wiring, thermometer magnetoresistance at mT fields: not relevant); T-REPRODUCIBILITY 3, 4, 7; T-OPTICAL-SPECTROSCOPY 2–5, 7, 8; C-CONTROLS 2 (blinding: not standard in this field; noted only); C-PROCESSING 2.

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on 39 references with DOIs found via Crossref (Ref. [10] has no DOI and was not checked). Result: 38 matches, 1 mismatch (Ref. [19]: the reference gives no year; the record is 2025). No correction or retraction was flagged by the script; a separate Crossref search found an erratum to Ref. [39] (Phys. Rev. B 106, 119901 (2022)), whose content could not be opened.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [4] Kotur et al., PRB 113, 245203 (2026) | Main support for two hole species; same-family claim; source of HF picture and A value; comparison | Intro, Secs. III, VI, VIII | matches | none found | high |
| [7] Kozlov et al., PRL 134, 256901 (2025) | Comparison: prior SN result that this paper reinterprets | Intro, Sec. II | matches | none found | high |
| [28] Zibinskiy et al., PRB 113, 205418 (2026) | Theoretical basis of Eqs. (5)–(7) | Secs. II, VI | matches | none found | high |
| [30] Glazov & Ivchenko, PRB 86, 115308 (2012) | Theoretical basis of Eqs. (1), (2), HF fingerprint | Sec. III | matches | none found | high |
| [29] Kirstein et al., Nat. Commun. 13, 3062 (2022) | Source of g-factor ranges for assignment | Sec. III | matches | none found | high |
| [3] Kirstein et al., ACS Photonics 9, 1375 (2022) | Source of A_Pb (with [4], [6]); power-dependence interpretation | Intro, Secs. V, VI | matches | none found | high |
| [6] Lagüe et al., Nano Lett. 26, 4126 (2026) | HF stronger for holes; iodine contribution weak; A_Pb; h1 absent in films | Intro, Secs. VI, VIII | matches | none found | medium |
| [5] Garcia-Arellano et al., J. Phys. Chem. Lett. 12, 8272 (2021) | Comparison for energy dependence of T2*; h1 absent in films | Intro, Secs. IV, VIII | matches (venue printed as "Phys. Chem. Lett.") | none found | medium |
| [27] Cronenberger et al., PRL 123, 017401 (2019) | Basis of diffusion analysis | Sec. VII | matches | none found | medium |
| [39] Cronenberger et al., PRB 103, 205208 (2021) | Basis of diffusion analysis | Sec. VII | matches | erratum PRB 106, 119901 (2022), content not read | medium |
| [32] Olivero & Longbothum, JQSRT 17, 233 (1977) | Source of Eq. (3) | Sec. III | matches | none found | medium |
| [36], [37] Park et al. (2024); Umari et al. (2014) | Source of m = 0.2 m0 | Sec. VI | matches | none found | medium |
| [40] De Wolf et al., J. Phys. Chem. Lett. 5, 1035 (2014) | Absorption varies ×100 over range | Sec. VII | matches (venue printed as "Phys. Chem. Lett."; title typo "ts") | none found | medium |
| [9], [15], [16], [18], [23]–[26], [33]–[35], [38] | Method/background support | various | matches | none found | low |

Background, low priority: [1], [2], [8], [11], [12], [13], [14], [17], [19], [20], [21], [22], [31] — records match except [19] (no year given; record 2025). [10] (Sov. Phys. Solid State 1972) not checked (no identifier).

### Incomplete citations

- Ref. [19]: no year.
- Refs. [5], [14], [40]: journal printed as "Phys. Chem. Lett." (J. Phys. Chem. Lett. per records).
- No "[ref]" placeholders.

### Relevant uncited work

None named with confidence.
