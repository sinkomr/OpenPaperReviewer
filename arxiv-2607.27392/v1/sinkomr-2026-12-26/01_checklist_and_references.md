# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to reimplement? | C-AVAILABILITY | Eqs. 1–11, App. A |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | abstract, text, Figs. 1, 2, Table A1 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | λ(0), β, Qi ranges, fits |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2(a), 3, 4(b) |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 2–4 |
| P-7 | Is there a control in which the effect should be absent (e.g. a low-Tc s-wave resonator, a bare CeO2/sapphire reference)? | C-CONTROLS | whole paper |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Secs. III–V |
| P-9 | Is evidence in proportion to each claim; independent lines? | C-EVIDENCE | headline claims |
| P-10 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, Sec. VI |
| P-11 | Is every processing step described and robust to choices? | C-PROCESSING | Eq. 1 fits, App. A, Figs. 3, 4 |
| P-12 | Is the number of independent units stated; analysis choices (representative resonator) disclosed? | C-STATISTICS | two chips, ten resonators |
| P-13 | Uncertainties stated, propagated (including model and simulation), and calibrations described? | C-UNCERTAINTY | λ(0), σ1, β, drive power, thermometry |

(Expectation-protection item of C-CONTROLS dropped: blinding and randomization do not apply to a resonator characterization.)

Techniques with ad hoc items: superconducting-resonator loss/TLS spectroscopy; penetration-depth/paramagnetic analysis.

| Item | Question | Benchmark | Where |
|---|---|---|---|
| P-14 | Is power dependence reported against intraresonator photon number, down to the single-photon regime? | McRae et al., Rev. Sci. Instrum. 91, 091101 (2020), doi:10.1063/5.0017378 | Fig. 2(a) |
| P-15 | Is the TLS model used with the correct temperature dependence of both loss and frequency shift, including any background loss term? | same | Eqs. 2, 9, 10 |
| P-16 | Is the circle-fit model the standard one for complex Qc? | Probst et al., Rev. Sci. Instrum. 86, 024706 (2015), doi:10.1063/1.4907935 | Eq. 1 |
| P-17 | Does a paramagnetic-impurity fit give a moment density that is physically possible? | Prozorov & Giannetta, Supercond. Sci. Technol. 19, R41 (2006), doi:10.1088/0953-2048/19/8/R01 | Eq. 6, Table A1 |
| P-18 | Are Andreev-bound-state and impurity paramagnetism separated by their known signatures (orientation, dc field, 1/T form)? | same | Sec. III, V |

## Part B: Reference triage

Record checks by identifier lookup (scripts/verify_citations.py). DOIs were supplied by the reviewer where the paper gives none.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [8] McRae 2020 | basis of TLS expression | Sec. I, III, IV | matches | high |
| [11] Müller 2019 | basis of TLS expression (with [8]) | Sec. III | matches | medium |
| [14] Prozorov 2006 | theoretical basis, paramagnetism and ABS | Sec. I, III, V, VI | matches | high |
| [16] Barash 2000 | basis of ABS mechanism | Sec. III, VI | matches | high |
| [17] Zhuravel 2013 | ABS near surfaces | Sec. III | matches | medium |
| [18] Hosseini 1999 | source of number (τ ≈ 1 ps), σ1 comparison | Sec. II, IV | matches | high |
| [19] Velluire-Pellat 2023 | basis of Eq. 5, Qi comparison | Sec. II, III | DOI 10.1038/s41598-023-41472-z (author correction 10.1038/s41598-023-44720-4: spelling of an author name only) | high |
| [21] Fohmann 2026 | Qi comparison | Sec. II | matches | medium |
| [22] Duthaluru 2025 | Qi comparison | Sec. II | matches | medium |
| [26] Probst 2015 | basis of fit method | Sec. II | matches | medium |
| [35] Zhuravel 2018 | power scale for ABS suppression | Sec. III, V | matches | high |
| [36] Bonn 1993 | source of τ, σ1 comparison | Sec. IV | matches | high |
| [13] Hirschfeld 1993 | basis of T²/(T+T*) | Sec. I, III, IV, VI | matches | medium |
| [15], [34] Bobroff | moments from Li/Zn | Sec. I, III | match | medium |
| [31] Klein 1990 | Eq. 4, 7 | Sec. III, IV | matches | medium |
| [32] Wang & Lee 2002 | local moments | Sec. III | matches | medium |
| [38]–[40] | Kondo in cuprates | Sec. IV | match | medium |

Background, low priority: [1] (thesis; DOI supplied by reviewer not in registry, not checked further), [2], [3], [4], [5] (listed as 2026, arXiv record year 2025: probably a later version), [6], [7], [9], [10], [12], [20], [23], [24], [25], [27], [28], [29], [30], [33], [37], [41], [42], [43]. No retraction or expression of concern was found on any record looked up; those without a lookup are not checked.

- Placeholder citations: none.
- Relevant work not cited: M. Arzeo, F. Lombardi, T. Bauch, "Microwave Losses in YBCO Coplanar Waveguide Resonators at Low Power and Millikelvin Range", IEEE Trans. Appl. Supercond. (2015), doi:10.1109/TASC.2014.2364777. A reader would expect it because it measured a YBCO CPW resonator at 20 mK and low power. Abstract read.
