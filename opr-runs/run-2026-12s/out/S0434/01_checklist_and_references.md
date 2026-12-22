# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: angle-resolved polarized Raman; multi-wavelength (resonance) Raman; HAADF-STEM; Laue diffraction. Ad hoc items were written for the first two.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties, propagated? | C-UNCERTAINTY | Table I, p.5–6 |
| P-3 | Are the spectrometers calibrated (frequency, polarization response)? | C-UNCERTAINTY | Methods |
| P-4 | Is there a comparison where the effect should be absent? | C-CONTROLS | p.6 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p.5–7 |
| P-6 | Is background subtraction and fitting described and robust? | C-PROCESSING | Table I, Fig. 4 |
| P-7 | Is the evidence proportionate; does more than one independent line support headline claims? | C-EVIDENCE | abstract |
| P-8 | Do abstract and conclusion match the results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do values agree across text, figures and table; can derived numbers be recomputed? | C-CONSISTENCY | p.1–8 |
| P-10 | Do figures show what the text says, with readable axes and scales? | C-CONSISTENCY | Figs. 1–4 |
| P-11 | How many crystals and flakes; what is the unit of replication? | C-STATISTICS | Methods |
| P-12 | Is the angular dependence fitted with a form derived from the Raman tensor (parallel configuration: |a cos²θ + b sin²θ e^{iφ}|²), with the configuration stated? | ad hoc (benchmark: Devereaux and Hackl 2007, C-006) | Eq. 1, Fig. 1e |
| P-13 | Is a resonance claim supported by intensities normalized to a reference over enough excitation energies (a resonance profile)? | ad hoc, unverified judgement | p.6, Fig. 4 |
| P-14 | Are low-frequency modes above the Rayleigh-filter cut-off at every wavelength used? | ad hoc, unverified judgement | Fig. 4d–f |
| P-15 | Is laser heating or damage excluded for a damage-prone material? | ad hoc (benchmark: Sandilands et al. 2010, C-009) | Methods |

No separate-measurement duplication item beyond P-10 was needed; no core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs found through Crossref, or by hand.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 38 Liu et al. 1992 | support for low-frequency SM modes | p.3 | matches | high |
| 34 Loa et al. 1996 | support for SM modes and their polarization | p.2–3 | mismatch (pages cited 306–314, record 248–252) | high |
| 52 Lo Sardo et al. 2025 | prior method; 118 cm−1 isolation | p.2, p.4 | matches | high |
| 21 Poccia et al. 2020 | indexing infeasible; a/b ambiguous | p.2 | matches | high |
| 53 Yelpo et al. 2021 | 27 cm−1 assignment | p.3 | matches | medium |
| 19 Subramanian et al. 1988 | 0.3% distortion | p.1, p.5 | matches | high |
| 54 Konstantinova et al. 2018 | lattice parameters | p.2 | matches | medium |
| 24 Gao et al. 2020 | superstructure bands; resonance profiles | p.1, p.5, p.6 | matches | high |
| 42 Boekholt and Güntherodt 1991 | resonance profiles | p.5, p.7 | not checked (no DOI found for the cited pages 965–966) | high |
| 26 Tajima et al. 1993 | in-plane optical anisotropy | p.1–2 | matches | medium |
| 25 Honma et al. 1991 | in-plane transport anisotropy | p.1–2 | matches | low |
| 55 Devereaux and Hackl 2007 | symmetry channels | p.4 | matches | medium |
| 30 Sandilands et al. 2010 | flake stability | p.1–2 | mismatch (record title names Bi2Sr2DyxCa1−xCu2O8+δ) | medium |
| 40 Figueruelo-Campanero et al. 2024 | prior flake Raman | p.2 | matches | medium |
| 50, 51 Moffat; Hofmann et al. | XRD scattering volume | p.2 | matches | medium |
| 57 Sherman and Ambrosch-Draxl 2000 | resonant Raman theory | p.5 | matches | low |

Other references are background, low priority. Records that did not match or were not confirmed: [1] first-author mismatch from a spacing artefact ("Mü ller"), not a real error; [9] cited as Nature vol. 352, the record with this title and pages is vol. 382; [37] not checked (no record located); [7], [32], [46] not checked (lookup rate-limited).

**Incomplete citations in the text:** none.

**Relevant work not cited:** Tokita et al., Sci. Rep. 14, 27102 (2024), doi:10.1038/s41598-024-78208-6: optical birefringence and dichroism of Bi2212 along a/b decrease when Pb substitution suppresses the supermodulation. A reader would expect it because it bears directly on whether the optical anisotropy is tied to the supermodulation (C-010).
