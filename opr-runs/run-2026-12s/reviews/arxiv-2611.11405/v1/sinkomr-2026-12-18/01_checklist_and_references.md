# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: RPCVD growth with enriched precursor; SIMS isotope depth profiling (ppm level); AFM; cross-sectional HRTEM/FFT; vacuum annealing as an interdiffusion/thermal-stability test; Hall-bar magnetotransport with SdH analysis (LK effective mass, Dingle quantum lifetime); spin-qubit control (Rabi, Ramsey, Hahn echo) and randomized benchmarking in a Si-MOS double dot. Ad hoc items were written for SIMS, the annealing test, SdH/Dingle analysis, and qubit coherence/RB. Not written for: AFM and HRTEM (routine here; covered by core cards). No user concerns (standard review).

### Core cards (all apply; none dropped except as noted)

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis code available or the analysis described well enough to redo? | C-AVAILABILITY 2 | SIMS quantification, Dingle, RB fits |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY 1 | 29Si ppm, mobility, τq, T2*, RB |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | τt, Γ, fidelities |
| P-5 | Calibration of each instrument described? | C-UNCERTAINTY 3 | SIMS standards, thermometry, B-field, density |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | natSi reference qubit/Hall bar; unannealed vs annealed |
| P-7 | Protection against expectation (blinding, fixed analysis)? | C-CONTROLS 2 | RB fits, window choice |
| P-8 | Is each ordinary alternative tested by measurement, not only argued? | C-CONTROLS 3 | roughening vs interdiffusion; vacancies vs SiO voids; nuclear vs charge noise |
| P-9 | Every processing step between raw data and plotted result described? | C-PROCESSING 1 | SIMS depth/concentration conversion, SdH background, Dingle/LK, RB |
| P-10 | Unprocessed data shown or available? | C-PROCESSING 2 | SdH raw traces, LK data |
| P-11 | Do features survive reasonable processing changes? | C-PROCESSING 3 | Dingle slope, RB decay fit |
| P-12 | Tier-3 claims: evidence excludes ordinary explanations? | C-EVIDENCE 1 | none of the claims is tier 3; answered "not applicable" |
| P-13 | More than one independent line of evidence per headline claim? | C-EVIDENCE 2 | purity (SIMS only + precursor assay), window, qubit |
| P-14 | Each conclusion matched to a specific result, no stronger? | C-EVIDENCE 3 | abstract last sentence, Sec. II.C summary, Discussion |
| P-15 | Any value beyond established limits or best reported values? | C-EVIDENCE 4 | mobility, Γ, T2*, T2 Hahn, fidelity vs literature |
| P-16 | Same samples and values everywhere (abstract, text, captions, listing)? | C-CONSISTENCY 1 | Γ 498/499, temperature, structures |
| P-17 | Can quoted derived numbers be recomputed? | C-CONSISTENCY 2 | τt, Γ, 99.997 %, ×46 echo ratio, RB F |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Fig. 4 "valleys ~10^-2 %", Fig. 5d onset, Fig. 2 sample |
| P-19 | Separate measurements show separate data? | C-CONSISTENCY 4 | Fig. 1b vs Fig. 4 as-grown; Fig. 3 vs 4 samples |
| P-20 | Number of independent samples/devices stated? | C-STATISTICS 1 | one wafer? one Hall bar? one qubit |
| P-21 | Effect sizes with uncertainties, not thresholds only? | C-STATISTICS 2 | window "below 950 °C" |
| P-22 | Analysis choices disclosed (which data shown, fits)? | C-STATISTICS 3 | representative profiles, fit windows |
| P-23 | Scatter consistent with quoted uncertainties? | C-STATISTICS 4 | SIMS trace noise, RB points |

### Ad hoc items

| Item | Question | Technique | Benchmark source | Applies to |
|---|---|---|---|---|
| P-24 | Is the 29Si level at tens of ppm reported with the SIMS detection limit, calibration standard and uncertainty, and is the ppm value consistent with the plotted trace? | SIMS | Sabbagh et al. [21 of paper] reports SIMS isotopes and states detection limits for C and O (C-001); judgement for the rest: not verified | A-01 |
| P-25 | Are chemical impurities (C, O, and dopants) of the epilayer reported, since they affect disorder, vacancy-oxygen centres and the 2DEG? | SIMS | C-001 (reports C, O below 4e17 and 1e18 cm-3) | A-01, B-03 |
| P-26 | Is SIMS depth resolution separated from true interdiffusion (e.g. by the as-grown profile, crater roughness, or cross-section TEM) before diffusion lengths or "atomically abrupt" interfaces are claimed? | SIMS/anneal | Bracht et al., PRL 81, 393 (C-005, record only, content unverified); judgement | A-03, A-04, B-04, B-05 |
| P-27 | Does the anneal test match the thermal steps of the device flow it is meant to bound (oxidation, implant activation, ALD), with the times and ambient stated? | anneal | C-001 (device flow includes P-implant activation anneal at 1000 °C in N2) | B-04, C-01, E-01 |
| P-28 | Is the density at which SdH/Dingle data were taken determined consistently (Hall, SdH period, quantum Hall plateaus) and does the Dingle plot (ln amplitude vs 1/B) accompany the quoted τq and the temperature of the LK data? | SdH | C-001 (Dingle plot shown, T = 1.7 K, nSdH compared with nHall) | C-01 – C-06 |
| P-29 | Are mobility and quantum lifetime compared with values for the same kind of structure, including the best values listed there? | Hall/SdH | C-001 Table I (peak mobility 8.3–23 × 10^3 cm²/Vs across Si MOS devices) | C-07, C-08 |
| P-30 | Is the coherence of the qubit compared with reference devices with a known 29Si content, and is the dominant noise source identified (e.g. by noise spectroscopy), before a coherence time is attributed to nuclear spins? | qubit coherence | Veldhorst et al. 2014 (C-002: T2* = 120 µs at 800 ppm 29Si); Yoneda et al. 2018 (C-003: T2* ≈ 20 µs, limited by charge noise) | D-03, D-04, D-06, E-01 |
| P-31 | Are RB fidelities given with uncertainties, number of random sequences, and fit method? | RB | C-003 (reports 99.926 ± 0.002 % average gate fidelity, pC = 0.99721 ± 0.00009) | D-05 |
| P-32 | Is the qubit device's material (wafer, structure, SIMS) the one characterised in the growth section? | qubit | judgement (no benchmark): unverified judgement | D-01, E-01 |

Items whose benchmark could not be opened beyond a record (C-005, C-004) are marked above as unverified judgement.

## Part B: Reference triage

Record check was run with `verify_citations.py` on the 35 references with a DOI (the paper gives no identifiers; DOIs were supplied by the reviewer and then checked against the Crossref record by title/author/year). Result: 34 matches, plus [10], [11], [39], [40], [23] resolved by a title search in Crossref.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] Veldhorst 2014 | Source of the "T2* ≈ 1 µs in natural silicon" value; benchmark for DQD/RB | p. 1, p. 6 | matches (Crossref); arXiv:1407.1950 found | none | high (a Major verdict on D-04/E-01 leans on a comparison to it) |
| [21] Sabbagh 2019 | Benchmark for Γ (480 µeV) and "cleanest" mobility | p. 6, p. 7 | matches | none | high (sole outside benchmark for C-03, C-07) |
| [26] Yoneda 2018 | Benchmark for fidelity/coherence ("competitive with early single-qubit demonstrations on laboratory-grown 28Si [7,26]") | p. 8 | matches | none | high (D-06) |
| [11] "Sabbagh … J. Cryst. Growth 509, 118–125" | Industrial 28Si CVD precedent | p. 1 | mismatch: Crossref record for this title is Mazzocchi, V. et al., J. Cryst. Growth 509, 1–7 (2019), doi:10.1016/j.jcrysgro.2018.12.010 | none found | medium (comparison/novelty E-02) |
| [16] Bracht 1998 | Self-diffusion data for the anneal interpretation | p. 4 | matches | none | medium (B-07) |
| [17] Ural 1999 | same | p. 4 | matches | none | medium (B-07) |
| [14] Tromp 1985 | Basis of the oxide-decomposition model | p. 4 | matches | none | medium (B-02) |
| [18] Thompson 2012 | Dewetting/Rayleigh instability | p. 4–5 | matches | none | medium (B-06) |
| [15] Watkins–Corbett 1961 | Si-A centre | p. 4 | matches | none | low |
| [12] Klos 2024 | "atomically abrupt interfaces" | p. 3 | matches | none | medium (A-04) |
| [7] Tyryshkin 2012 | cited for coherence gain; also in "competitive with early single-qubit demonstrations on laboratory-grown 28Si [7,26]" | p. 1, p. 8 | matches | none | medium (D-06) |
| [19], [20] Ando 1982, Shoenberg | SdH theory | p. 5–6 | [19] matches; [20] book, not checked | none | low |
| [40] Hu 2023 | DQD fabrication | p. 5 | resolved by title search to Hu et al., APL 122 (2023), doi:10.1063/5.0137259 (matches) | none | low |

Background, low priority, record matches: [1]–[5], [8], [9], [10] (Abrosimov; DOI 10.1088/1681-7575/aa7a62 found by title search), [13], [22], [24]–[25], [27]–[30], [32]–[38], [39] (Wild et al.; DOI 10.1063/1.3701588). Record notice: [31] Zwerver et al. carries a correction according to the Crossref record (cited only as background for CMOS compatibility; no claim leans on its content). [10] and [39]: the paper's own text has the record right; the supplied guesses of DOI were corrected by title search. Not checked: [20] (book).

Incomplete or placeholder citations: none. Reference [23] (Stuyck et al.) is in the list but never cited in the text. Reference [11] has the wrong first author and page range against the Crossref record. A statement carries no citation at all: "this high-purity isotopic material platform has previously enabled an ultrafast coherent qubit operation in a collaborating group" (p. 4).

Relevant work not cited: Veldhorst et al. (2014), already cited as [6], reports T2* = 120 µs at 800 ppm 29Si, which belongs next to the paper's own T2* in the discussion of what 29Si content does; and Yoneda et al. [26] attributes free-induction dephasing in a 800 ppm device to charge noise (opened in this run). These are already in the reference list; no uncited source is needed for the review's findings.

## Reading list for Phase 4 (fixed in Phase 2)

[21], [6], [26] (opened in full); [11] (record only); [16], [14] (record only; content not reachable in this run).
