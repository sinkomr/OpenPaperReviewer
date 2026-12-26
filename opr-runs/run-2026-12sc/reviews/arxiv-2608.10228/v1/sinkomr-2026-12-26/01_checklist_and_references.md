# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: polarization-dependent resonant soft X-ray scattering (RSXS), O K and Cu L3 X-ray absorption, powder X-ray diffraction, inelastic neutron scattering (lattice and magnetic), Fourier analysis of S(Q), linear spin-wave-type modelling. Ad hoc items cover RSXS, XAS site assignment, INS phonons and ladder magnetism.

| # | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 2–5 |
| P-3 | Do fitted intensities, energies and widths carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3; p. 6, 7 |
| P-4 | Is the photon-energy calibration described? | C-UNCERTAINTY | pp. 7–9 |
| P-5 | Is there a control without the claimed effect (no ladder holes) for the phonon and resonance? | C-CONTROLS | pp. 8–13 |
| P-6 | Are ordinary alternatives (structural modulation, chain origin, absorption, interference) tested? | C-CONTROLS | pp. 7–13 |
| P-7 | Are raw data and processing steps shown (background, normalisation, absorption, Fourier transform)? | C-PROCESSING | Figs. 2–4 |
| P-8 | Do the features survive other fitting and processing choices? | C-PROCESSING | Figs. 3, 4 |
| P-9 | Is the evidence strong enough for tier-3 claims, with independent lines that test the same thing? | C-EVIDENCE | abstract, p. 15 |
| P-10 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, p. 17 |
| P-11 | Are samples and values the same everywhere? | C-CONSISTENCY | x = 0 vs x = 11.5; peak energies |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2a, 4, 5 |
| P-13 | Is the number of crystals and repeats stated? | C-STATISTICS | methods |
| P-14 | RSXS: is the resonance profile corrected for absorption and analysed as a coherent scattering amplitude, not as a sum of absorption-like peaks? | ad hoc (Achkar et al., arXiv:1207.3667; Achkar et al., arXiv:1409.6787) | Figs. 2, 3 |
| P-15 | RSXS: are polarization ratios corrected for incidence and exit geometry? | ad hoc (arXiv:1409.6787) | p. 9 |
| P-16 | XAS: is the site and orbital assignment consistent with published polarization-dependent XAS of this compound? | ad hoc (Nücker et al., arXiv:cond-mat/0008320; Rusydi et al., arXiv:cond-mat/0604101) | pp. 7–9 |
| P-17 | RSXS: is the reflection distinguished from misfit modulation and known reflections of this composite crystal? | ad hoc (Zimmermann et al., arXiv:cond-mat/0406215; Rusydi et al., arXiv:cond-mat/0611730) | p. 7 |
| P-18 | Ladder magnetism: does the model respect the gapped singlet ground state and rung parity? | ad hoc (Notbohm et al., arXiv:cond-mat/0608109) | Fig. 5 |

No user concerns (standard review). No core card was dropped. INS phonon practice was covered by P-5, P-7 and P-8; no separate benchmark was opened for it.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs supplied from the reviewer's knowledge (the paper prints none). "matches" means first author and year agree with the record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [37] Nücker 2000 | source of the site assignment and of the hole count | pp. 6, 7, 9 | matches | high |
| [12] Scheie 2026 | magnetic data, absence of incommensurability, two-branch dispersion | pp. 11, 13, 14 | preprint arXiv:2501.10296 located | high |
| [32] Abbamonte 2004 | comparison: earlier ladder hole crystal | p. 7 | matches | high |
| [33] Rusydi 2008 | comparison: earlier chain modulation | p. 7 | matches | high |
| [34] Padma 2026 | corroboration from time-resolved data | p. 16 | the DOI tried was not found; preprint arXiv:2510.24686 located | high |
| [13] Padma 2025 | magnetic response of holes | p. 13 | matches | medium |
| [10] Chen 2013 | saturation said to contradict ZRS | p. 4 | matches | medium |
| [17] Peets 2009 | same | p. 4 | matches | medium |
| [36] Gotoh 2003; [40] Huang 2013 | hole count per supercell | p. 9 | matches | medium |
| [48] Hirsch 2014 | mechanism for pπ preference | p. 16 | matches | medium |
| [21] Bandur 2026 | motivation | p. 4 | matches | low |
| [46] Aligia 2018 | basis for J_diag | p. 14 | matches | medium |
| [47] in preparation | structural pinning mechanism | p. 16 | no public record | medium |
| [14]–[16] | early calculations favouring pπ | p. 3 | [14], [16] match; [15] not checked | low |

Background, low priority, record matches: [1], [3]–[9], [11], [18]–[20], [22]–[29], [35], [38], [39], [41]–[45]. [2] and [30] not checked (the DOI tried belonged to another work, so it was discarded; this says nothing about the reference). [31] not checked. No notice was reported for any record looked up.

**Incomplete citations:** [47] is "In preparation"; [12] carries no volume or page.

**Relevant work not cited:** Rusydi et al., "Experimental evidence of paired hole states in model high-Tc compounds", arXiv:cond-mat/0604101, which fits the same XAS with leg and rung oxygen sites and reads it as Zhang–Rice-type ladder holes. Notbohm et al., arXiv:cond-mat/0608109, the reference triplon measurement of the undoped ladder.
