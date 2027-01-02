# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: polarization-resolved Raman (mode assignment, intensities, linewidths), helicity-resolved magneto-Raman (DCP), DFT lattice dynamics, magnetometry. Ad hoc items were written for the first three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code for the main results available? | C-AVAILABILITY | p. 16 |
| P-2 | Do quoted quantities carry uncertainties and stated calibration (field, temperature, resolution)? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is there a control where the effect should be absent (zero field, above Tc, E modes, AFM crystal)? | C-CONTROLS | Figs. 3, 4, S8 |
| P-4 | Are ordinary alternatives to each interpretation tested by measurement? | C-CONTROLS | Figs. 2d, 3, 4 |
| P-5 | Are fitting, background handling and intensity definition described? | C-PROCESSING | Figs. 2–4 |
| P-6 | Does the strength of evidence match the claim? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do values agree between abstract, text, figures and supplement, and can they be recomputed? | C-CONSISTENCY | whole paper |
| P-8 | How many crystals, spots and repeats stand behind each result? | C-STATISTICS | Methods |
| P-9 | Are fitted linewidths compatible with the stated spectral resolution, and is the instrument response handled? | ad hoc (unverified judgement) | p. 2, Figs. 2c, 4b |
| P-10 | Are Stokes intensities corrected for the thermal occupation factor before temperature trends are read as coupling? Benchmark: Suzuki and Kamimura, whose intensity law is (n0+1)\|R+M<S0·S1>\|² [C-005] | ad hoc | Fig. 2d |
| P-11 | Is laser heating measured or bounded? | ad hoc (unverified judgement) | p. 14 |
| P-12 | Is the magnetic-field response odd in B, and is helicity-dependent instrumental response excluded? | ad hoc (unverified judgement) | Figs. 3, 4 |
| P-13 | Is the sample magnetization along the light path measured for each crystal on which DCP is interpreted through Mz? Benchmark: M(H) of the two kinds of crystal [C-001, C-002, C-003] | ad hoc | pp. 6–8 |
| P-14 | Does the DFT calculation compute the quantity it is compared with, for the same magnetic state? | ad hoc (unverified judgement) | Fig. 1b, conclusion |

No core card was dropped.

## Part B: Reference triage

The paper gives no DOIs. Records were looked up in Crossref by bibliographic query on 2027-01-02.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 13 | Source of FM crystals' properties, in-plane easy axis, Bc, 26 K | pp. 2, 6, 7, 8 | matches (10.1002/advs.202207121) | none seen | high |
| 4 | Support for FM phase as ideal Weyl candidate | pp. 2, 3 | matches (10.1103/physrevb.100.201102) | none seen | high |
| 15 | Support for magnetic phases and Weyl points | p. 2 | matches (10.1103/physrevb.101.140402) | none seen | high |
| 25 | Theoretical basis of the spin-phonon interpretation | p. 5 | matches (10.1143/jpsj.35.985) | none seen | high |
| 29, 30 | Support for "Mz is proportional to the external field" | p. 7 | matches (10.1038/s41467-020-17320-3); 30 not returned by Crossref (rate limit), found in OpenAlex as 10.1364/oe.25.030550 | none seen | high |
| 16 | Magnetic phases, spin-canted structure | p. 2 | matches (10.1103/physrevb.105.l140401) | none seen | medium |
| 35, 36 | Néel temperature, AFM phase | p. 8 | match | none seen | low |
| 17, 28, 31–34 | Helicity-resolved and magneto-Raman precedent, morphic effects | pp. 5, 7 | match for 17, 31–34; 28 not checked (rate limit) | none seen | medium |
| 24 | Anharmonic decay model | p. 4 | matches | none seen | medium |

Background, low priority: 1–3, 5–12, 14, 19, 21, 23, 26, 27, 37–40 (records found by Crossref match the cited work); 18, 20, 22 not checked (Crossref rate limit).

- **Incomplete or placeholder citations:** none. Ref. [20] is a conference abstract by overlapping authors on the same system.
- **Relevant work not cited:** D. Santos-Cottin et al., "EuCd2As2: A magnetic semiconductor" (arXiv:2301.08014) [C-004] reports a 0.77 eV gap in EuCd2As2, against the semimetal premise. M. C. Rahn et al. (arXiv:1803.07061) [C-002] gives the saturation fields of the antiferromagnetic phase.
