# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped as a whole; the randomisation/blinding item of C-CONTROLS does not apply and is dropped).

| # | Question | Source | Where |
|---|---|---|---|
| P-1 | Are raw data, fit code and fit parameters available? | C-AVAILABILITY | whole paper |
| P-2 | Do gaps, ω, Tc and 2Δ/kBTc carry uncertainties and say how they were obtained? | C-UNCERTAINTY | Figs. 3–5 |
| P-3 | Are uncertainties carried into Δavg and the ratios, including the choice of Tc? | C-UNCERTAINTY | Fig. 4 |
| P-4 | Is there a control or null comparison for two gaps, anisotropy and peak-dip-hump? | C-CONTROLS | Figs. 3, 5 |
| P-5 | Are ordinary alternatives (heating, critical current, barrier/broadening changes, strain) tested? | C-CONTROLS | Figs. 3, 5 |
| P-6 | Are normalisation and fitting described well enough to repeat, and do features survive other choices? | C-PROCESSING | pp. 2–5 |
| P-7 | Is each headline backed by evidence in proportion, stated no more strongly than the body? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do any values exceed or fall below established limits without comment (two-band weak-coupling bounds)? | C-EVIDENCE | Fig. 4 |
| P-9 | Do the same quantities have the same values in text, figures and captions, and can derived numbers be recomputed? | C-CONSISTENCY | pp. 2–6 |
| P-10 | Do figures show what the text says, with correct panels and axes? | C-CONSISTENCY | Figs. 1–5 |
| P-11 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 3, 5 |
| P-12 | How many crystals and junctions, and which carry each figure? | C-STATISTICS | p. 2 |
| P-13 | Are excluded or representative spectra and repeats disclosed? | C-STATISTICS | p. 3 |
| P-14 | Do the data scatter and follow model curves as the stated errors imply? | C-STATISTICS | Figs. 3m–r, 5m–r |
| P-15 | Is the contact shown to be in the spectroscopic (ballistic or diffusive) regime, and are conductance dips treated? Benchmark: Sheet et al. (S1); Daghero and Gonnelli (S2) | ad hoc (soft PCAR) | p. 2, Fig. 3 |
| P-16 | Are Z, Γ and the angular weighting of the BTK fits reported, and is the fit unique? Benchmark: S2 | ad hoc (BTK) | Figs. 3, 5 |
| P-17 | Is a sharp zero-bias peak distinguished from dip-distorted or broadened spectra before anisotropy is inferred? Benchmark: S2 | ad hoc (directional PCAR) | Fig. 5 |
| P-18 | Is Tc for 2Δ/kBTc taken from the same junction and criterion as the gaps? Benchmark: internal consistency with Fig. 2; Wen et al. (ref. 29) show the criterion matters under pressure | ad hoc (pressure PCAR) | Figs. 2, 4 |

Techniques: soft directional PCAR (P-15, P-17), BTK fitting (P-16), PCAR under pressure (P-18). Resistivity is standard and gets no ad hoc item.

## Part B: Reference triage

Records were checked against Crossref with `verify_citations.py` (the registry record for each DOI), and titles that differ were compared by hand. No correction or retraction notice was reported.

| Ref. | Role | Cited | Record | Priority |
|---|---|---|---|---|
| 20 | source of P1, P2 and the double dome | pp. 1, 3 | matches | high |
| 28 | TcR–P diagram (Fig. 2 caption), prior PCAR under pressure | pp. 2, 3 | matches (10.1007/s11433-022-1979-y) | high |
| 29 | prior PCAR under pressure; TcR–P | pp. 2, 3 | matches (10.1016/j.scib.2023.01.020); preprint arXiv:2211.15102 opened | high |
| 32 | excess conductance suppressed at 0.21 GPa; TcA = TcR; definition of ω | pp. 3, 4 | matches | high |
| 36 | ambient ab-plane anisotropy, gap minimum | pp. 4, 5 | matches (10.1088/1674-1056/ae27b0); preprint arXiv:2509.06066 opened | high |
| 30, 34, 35 | MgB2 comparison; 30 also the soft-contact protocol | pp. 2, 4 | match | medium |
| 31 | ballistic-contact resistance criterion | p. 2 | matches | medium |
| 33 | excess conductance above TcR | p. 3 | matches | medium |
| 37 | angular gap form | p. 5 | matches | medium |
| 38 | Ti-doping analogy | p. 5 | matches | medium |
| 39 | bosonic mode behind peak-dip-hump | p. 6 | matches | medium |
| 27 | Pb pressure gauge | p. 2 | **mismatch**: printed title is about CsV3Sb5; the record at PRB 109, 064510 is a PbTaSe2 study | medium |

Background, low priority: 1–12, 14, 15, 23–25 (records match where titles were comparable). Background with a record that does not match as printed: 13 (article number printed eaay3873, record eabb6003), 16, 17, 18, 19, 22, 26 (printed titles differ from the registry titles at the same journal, volume and page), 21 (printed "KV3Sb5", record "CsV3Sb5").

Incomplete or placeholder citations: none. The "[30]" for the soft-contact protocol is an MgB2 paper (soft contacts are used there).

Relevant uncited work: none named beyond methodological sources S1 (arXiv:cond-mat/0311648) and S2 (arXiv:0912.4858), which a reader would expect in connection with conductance dips.
