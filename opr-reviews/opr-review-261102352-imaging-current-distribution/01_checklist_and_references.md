# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose "Applies when" line matches:

- T-MAGNETIC-IMAGING, `references/checklists/physics/condensed-matter/magnetic-imaging.md` (scanning SQUID images of current flow; current reconstruction).
- CL-SUPERCONDUCTIVITY, `references/checklists/physics/condensed-matter/superconductivity.md` (claims of proximity-induced superconductivity in Au fingers and bilayer regions from diamagnetic shielding; Tc values).
- T-TRANSPORT, `references/checklists/physics/condensed-matter/transport.md` (ITES–Ibias curves, resistance as %Rn).
- T-CRYOGENICS-THERMOMETRY, `references/checklists/physics/methods/cryogenics-thermometry.md` (millikelvin measurements; device temperature under bias).
- T-LOW-NOISE-ELECTRONICS, `references/checklists/physics/methods/low-noise-electronics.md` (lock-in detection of DR and AC flux, phase and sign of AC images).
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `references/checklists/physics/methods/reproducibility-across-samples.md` (one device of each design).
- T-IMAGE-ANALYSIS, `references/checklists/physics/methods/image-analysis.md` (deconvolution and regularized reconstruction of scanned images).

Techniques in the paper without a card: 2D London-equation modelling of the current distribution (used qualitatively; no headline claim rests on it alone, so no ad hoc items were written). The current-reconstruction method is covered by T-MAGNETIC-IMAGING §3 and T-IMAGE-ANALYSIS §5.

Cards considered and not selected: T-MAGNETOMETRY (bulk magnetometry, not used), T-SCANNING-PROBE (AFM-type probes), T-MODEL-FITTING (the only fit is the PSF multi-Gaussian; folded into P-22), quantum-information cards (no qubit or sensing-advantage claims).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY §1 | Data statement p5 |
| P-2 | Is the analysis code available, or described well enough to rewrite (reconstruction parameters)? | C-AVAILABILITY §2 | S5 |
| P-3 | Does each quantity have the same value wherever it appears (%Rn labels, Rs, Tc)? | C-CONSISTENCY §1 | Figs. 1–4, S7, S8 |
| P-4 | Can derived numbers (%Rn from ITES, Rs, Rn) be recomputed? | C-CONSISTENCY §2 | Figs. 1b, 3b |
| P-5 | Does each figure show what the text says, with readable scales? | C-CONSISTENCY §3 | Figs. 2, 4, 5, S5–S11 |
| P-6 | Are panels presented as separate measurements different data? | C-CONSISTENCY §4 | Figs. 2/S3, 4/S4, S7/S8 |
| P-7 | Is there a control in which the effect should be absent (zero-current flux image; leads-only DR reference)? | C-CONTROLS §1 | p2 background statement; Fig. S9 211 mK |
| P-8 | Are ordinary alternatives to each headline interpretation tested by measurement (Joule heating vs current; resolution blur; probe back-action)? | C-CONTROLS §3 | Abstract; p2–5 |
| P-9 | Is the evidence matched to the size of each claim? | C-EVIDENCE §1 | All headline claims |
| P-10 | Do independent kinds of measurement support each headline claim (DR, DC flux, AC flux, transport)? | C-EVIDENCE §2 | Figs. 2, 4, S5, S6 |
| P-11 | Does each conclusion in the abstract and summary correspond to a result, stated no more strongly? | C-EVIDENCE §3 | Abstract; p5 summary |
| P-12 | Is each processing step between raw data and plotted result described (background, reconstruction, regularization)? | C-PROCESSING §1 | S2, S5 |
| P-13 | Are unprocessed data shown alongside processed ones? | C-PROCESSING §2 | Figs. 2e–h, 4e–h, S7, S8 |
| P-14 | Do the features claimed survive reasonable changes to processing parameters (σ, PSF)? | C-PROCESSING §3 | S5 |
| P-15 | Is the number of independent devices stated, and is it enough for the generalizations made? | C-STATISTICS §1 | Both devices |
| P-16 | Is the scatter (noise) in images consistent with stated features, especially at low signal? | C-STATISTICS §4 | Figs. 2l, S5d,h, S6d,h |
| P-17 | Does each quantity (Tc, Rn, %Rn, Ic, Tc0) carry an uncertainty? | C-UNCERTAINTY §1 | p2–4, S1 |
| P-18 | Is calibration described (ITES readout, flux-to-current scale)? | C-UNCERTAINTY §3 | p1–2 |
| P-19 | Are sensor–sample distance and resolution stated and compared with the feature sizes claimed? | T-MAGNETIC-IMAGING §1 | S2; hourglass waist; 10 µm fingers |
| P-20 | Is the sensor response (flux to field/current) calibrated? | T-MAGNETIC-IMAGING §2 | S2, S5 |
| P-21 | Are the reconstruction assumptions, filters and regularization stated, and was the reconstruction checked? | T-MAGNETIC-IMAGING §3 | S5, Figs. S7, S8 |
| P-22 | What field and temperature did the device experience during imaging, and is it shown that the probe (field coil, sensor) did not change the state reported? | T-MAGNETIC-IMAGING §7 | S2; all in-transition images |
| P-23 | For proximity-induced superconductivity in Au fingers: is shielding shown with known field and is the superconducting phase identified? | CL-SUPERCONDUCTIVITY §2, §6 | Fig. 5 |
| P-24 | Which criterion defines each Tc, and do probes agree? | CL-SUPERCONDUCTIVITY §4 | Tc 98.5, 78.5 mK; Tc0 92.8 mK |
| P-25 | Is the criterion for the critical current stated? | CL-SUPERCONDUCTIVITY §5 | Ic ∼ 3.1 mA, ∼3.7 mA |
| P-26 | Does the paper consider that the bias current itself heats the device (excitation level, heating)? | T-TRANSPORT §6 | All in-transition images |
| P-27 | Is the device temperature known under the measurement conditions, or assumed equal to the bath? | T-CRYOGENICS-THERMOMETRY §2, §3 | "At fixed bath temperatures below Tc" |
| P-28 | Which thermometer gives the quoted temperatures? | T-CRYOGENICS-THERMOMETRY §1 | Tb values |
| P-29 | Is the lock-in phase reference stated and which output plotted (sign of AC images)? | T-LOW-NOISE-ELECTRONICS §5 | S4, Figs. S5, S6 |
| P-30 | Are lock-in time constants, filters and scan rate stated and consistent? | T-LOW-NOISE-ELECTRONICS §6 | S2 |
| P-31 | Are values rms, amplitude or peak-to-peak? | T-LOW-NOISE-ELECTRONICS §8 | Field-coil 86 µA; AC bias "peak-to-peak" |
| P-32 | How many devices were made and measured, and are both designs represented by more than one device? | T-REPRODUCIBILITY §1–2 | Both devices |
| P-33 | Is the measurement history (cooldowns, thermal cycles) stated? | T-REPRODUCIBILITY §5 | Not stated |
| P-34 | Is the pixel size calibrated and sampling adequate relative to claimed features? | T-IMAGE-ANALYSIS §3 | Scale bars only |
| P-35 | Do deconvolution/regularization create or change the claimed features (edge artifacts)? | T-IMAGE-ANALYSIS §5 | Figs. 2i–l, S5g,h |
| P-36 | Are scan-line artifacts and probe shape (teardrop PSF) handled? | T-IMAGE-ANALYSIS §4 | S2, Fig. S2b |

Dropped card items (do not apply): C-CONTROLS §2 (blinding: not usual for device imaging; noted, not applied); C-STATISTICS §2–3 (no significance testing; effect sizes not at issue); T-MAGNETIC-IMAGING §4–6 (electron, Kerr, X-ray imaging); CL-SUPERCONDUCTIVITY §1 (zero resistance of a new superconductor; not claimed), §3 (heat capacity); T-TRANSPORT §1–5 (Hall, resistivity conversion, contact configuration: the TES circuit is standard; §5 is the paper's subject itself); T-CRYOGENICS §4–7 (thermometer self-heating, RF, field, equilibration: no claim turns on them beyond P-27/28); T-LOW-NOISE §1–4, §7 (grounding, loading, noise floor, harmonics); T-REPRODUCIBILITY §3–4, §6–7; T-IMAGE-ANALYSIS §1–2, §6–8 (no segmentation or learned pipeline).

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` run on the 15 references with an identifier (output: 14 matches, 1 mismatch); references without an identifier were looked up in Crossref by title.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 15 Sadleir et al., PRL 104, 047003 (2010) | Cited as an example of models that "neglect" spatial variations | p1 | matches (Crossref doi:10.1103/physrevlett.104.047003) | none found | high (the abstract's framing claim rests on it) |
| 16 Sadleir et al., PRB 84, 184502 (2011) | Same | p1 | matches (doi:10.1103/physrevb.84.184502) | none found | high |
| 17 Swetz et al., APL 101, 242603 (2012) | Prior indirect inference of current distribution; transport inaccessibility | p1, p4 | matches | none found | high |
| 21 Vissers et al., APL 102, 232603 (2013) | Cited as a weak-link description of TESs | p1 | mismatch flagged by script on year only (arXiv 2012 vs journal 2013; not a real mismatch) | none found | medium (citation content looks unrelated: Q-12) |
| 25 Walker et al., IEEE TAS (2025) | Basis of ITES readout method | p1 | partial: Crossref gives vol. 35, pp. 1–6 (doi:10.1109/tasc.2025.3528914); paper gives no volume and "1–7" | none found | medium |
| 26 Kaczmarek et al., arXiv:2602.19399 (2026) | Basis of DR interpretation; proximity effects "studied in detail" | p2, p5, S1, S2 | matches | none found | high (interpretation of DR and Tc0) |
| 27 Weber et al., SuST 33, 115002 (2020) | Fabrication | p2, S1 | matches (Crossref) | none found | low |
| 29 Clement, Sethna, Nowack, arXiv:1910.12929 | Basis of reconstruction | p2, S5 | matches | none found | medium |
| 30 Ferguson et al., Nat. Mater. 22, 1100 (2023) | Basis of reconstruction | p2, S5 | matches (doi:10.1038/s41563-023-01622-0) | none found | medium |
| 31 Tinkham (2004) | London screening | p2 | not checked (book, no identifier) | — | low |
| 32 Bulaevskii et al., PRB 83, 144526 (2011); 33 Ezaki et al. (2018); 34 Fàbrega et al. (2024); 35 Bennett et al. (2014) | Possible dissipation mechanisms | p3 | all match | none found | low |
| 37 Bishop-Van Horn & Moler, CPC 280, 108464 (2022) | London modelling software | S2, S7 | matches (Crossref) | none found | low |

Background, low priority, record checked: refs 3, 5, 6, 9, 10, 19, 28, 36 match (script); 18, 20, 22, 23, 24 match by Crossref title search. Refs 1, 2 (book chapter, no identifier), 4, 7, 8, 11–14 not checked beyond reading the entry. Ref 6's second author "Nagayashi" matches the Crossref record. Ref 36's title is omitted in the entry (record: "Scanning SQUID microscopy in a cryogen-free dilution refrigerator").

### Incomplete or placeholder citations

- Refs. 1 and 2 are the same chapter (Irwin and Hilton, Cryogenic Particle Detection, 2005, pp. 63–150), entered twice in different formats.
- Ref. 25 lacks volume and DOI; pages given as 1–7 against 1–6 in the record.
- S5: "Figs. and show the residuals…" has empty figure references.

### Relevant work not cited

None identified with a specific source beyond those already cited. Ref. 26 (same group) already contains the DR temperature series and GL modelling that support several interpretations here; the paper cites it.
