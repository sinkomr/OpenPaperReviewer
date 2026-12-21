# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | p. 10 data statement; Figs. 3–4 |
| P-2 | Is the analysis code available, or described well enough to rewrite (ΔS21 construction, Kittel fit, gating)? | C-AVAILABILITY 2 | p. 3, 4, 6 |
| P-3 | Does each reported quantity carry an uncertainty (4πM_eff, resonance fields, ΔS21 peak)? | C-UNCERTAINTY 1 | p. 4–5; Figs. 2, 4 |
| P-4 | Are uncertainties propagated into derived quantities (4πM_eff with γ fixed; Kittel fields per harmonic)? | C-UNCERTAINTY 2 | p. 4–5, 8 |
| P-5 | Is calibration described (field calibration, VNA calibration plane, reference level of S21 in dB)? | C-UNCERTAINTY 3 | p. 3, 6; Figs. 1b, 3 |
| P-6 | Is there a control in which the effect should be absent, shown absent? | C-CONTROLS 1 | Fig. 3b; Fig. 4 7th/9th |
| P-7 | Were steps taken against expectation bias (blinding, pre-fixed analysis)? | C-CONTROLS 2 | whole paper |
| P-8 | Is each ordinary alternative to the headline interpretation tested by a measurement (direct EM-driven FMR, crosstalk, device-to-device differences)? | C-CONTROLS 3 | p. 7–8 |
| P-9 | Is every processing step described (gating, dB→linear, subtraction, log display, normalization)? | C-PROCESSING 1 | p. 3, 6 |
| P-10 | Are unprocessed data shown beside processed data for the headline result? | C-PROCESSING 2 | Fig. 3a/b vs 3c, Fig. 4 |
| P-11 | Do the features survive reasonable changes in processing (gate position/width, reference choice)? | C-PROCESSING 3 | p. 3, 6 |
| P-12 | Is the evidence for tier-3 claims (first observation, efficient magnon→phonon transfer, magnon pumping) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract; p. 10 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Figs. 2–4 |
| P-14 | Does each abstract and conclusion statement correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; p. 10 |
| P-15 | Does any value lie beyond an established limit (e.g. passive |S21| > 0 dB; transmitted power exceeding input to a passive section)? | C-EVIDENCE 4 | Figs. 1b, 3 |
| P-16 | Are the same samples and values used everywhere (dimensions, delay line, wavelength, frequencies)? | C-CONSISTENCY 1 | p. 3; Fig. 1 |
| P-17 | Can derived numbers be recomputed (λ from w,g; harmonic frequencies; Kittel fields; transit time vs gate)? | C-CONSISTENCY 2 | p. 3–5, 8 |
| P-18 | Does each figure show what the text says, with readable axes, units and labels? | C-CONSISTENCY 3 | Figs. 2a, 2b, 3, 4 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3a/3b |
| P-20 | Is the number of independent samples stated (devices, sweeps)? | C-STATISTICS 1 | p. 3, 6 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 4 |
| P-22 | Are analysis choices disclosed (choice of "representative" spectrum, harmonics shown, field windows)? | C-STATISTICS 3 | Fig. 2a; Fig. 4 |
| P-23 | Is the scatter consistent with the measurement (noise level of ΔS21 baselines; width of features)? | C-STATISTICS 4 | Fig. 4 |

No core item was dropped: every card applies to this experimental paper.

### Techniques used, and ad hoc items

Techniques that carry the headline: (1) SAW delay-line magneto-transmission with VNA time gating ("SAW-FMR"); (2) broadband conventional FMR with a Kittel fit. Ad hoc items were written for both. A third technique, thin-film deposition, gets no ad hoc item; it is covered by P-16 and the claims on deposition.

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | Is the time gate consistent with the acoustic transit time across the stated delay line, so that it isolates the SAW from electromagnetic crosstalk and multiple transits? | ad hoc | Dreher et al. 2012 [C-002]; Weiler et al. 2011 [C-003]; Zhao et al. 2020 [C-001] | p. 3 |
| P-25 | Is the field-dependent change normalized within the same device, e.g. S21(H)/S21(H_off), rather than only across devices? | ad hoc | Dreher et al. 2012 [C-002] | p. 6; Figs. 3–4 |
| P-26 | Is the dependence on field orientation θ measured, since it is the fingerprint that separates acoustically driven FMR from conventional (electromagnetically driven) FMR? | ad hoc | Weiler et al. 2011 [C-003]; Zhao et al. 2020 [C-001] | p. 3, 7–9 |
| P-27 | Is the field width of the SAW-FMR feature compared with the FMR linewidth of the same film at the same frequency? | ad hoc | Zhao et al. 2020 [C-001] | Fig. 2a vs Fig. 4 |
| P-28 | Are the SAW wavelength, the fundamental frequency and the known Rayleigh velocity of the substrate mutually consistent? | ad hoc | Zhao et al. 2020 [C-001] (3912 m/s on 127.86° Y-X LiNbO3); Dreher et al. 2012 [C-002] | p. 3; Fig. 1b |
| P-29 | In the Kittel fit, are γ and 4πM_eff both fitted (or γ justified for Co) and given with uncertainties? | ad hoc | unverified judgement (no benchmark source opened) | p. 4–5; Fig. 2b |

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on a list of all 30 references with DOIs found by Crossref bibliographic search (the paper gives no identifiers). Result: 29 matches, 1 mismatch. Notices were searched in the Crossref records found.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Zhao et al., Phys. Rev. Applied 13, 054032 (2020) | Background as cited (spin pumping "in paramagnetic/ferromagnetic heterostructures"); its title, "Phonon transport controlled by ferromagnetic resonance", concerns exactly the present topic, so it bears on the novelty claim | p. 2 | matches (doi:10.1103/physrevapplied.13.054032); author list as cited ends "A. Hoffman", record "Axel Hoffmann" | none found | high (bears on tier-3 novelty claim) |
| [1] Weiler et al., PRL 106, 117601 (2011) | Foundation of SAW-driven FMR; one of several supports | p. 2; also [1–12] for P = 10^(dB/10) p. 6 | matches | none found | high (method basis) |
| [2] Dreher et al., PRB 86, 134415 (2012) | Theory and experiment of SAW-FMR; one of several supports | p. 2 | matches | **Erratum**: Phys. Rev. B 98, 099901 (2018), doi:10.1103/physrevb.98.099901 (record found on Crossref; content not read) | high (theoretical basis; carries an erratum) |
| [16] Cunha et al., APL 106, 192403 (2015) | Cited as source of the Kittel equation (p. 4–5) and for microscopic magnon–phonon studies (p. 2) | p. 2, 4, 5 | matches | none found | medium (method; a three-magnon YIG paper cited for the Kittel formula) |
| [17] same work as [16] | Cited for "phonon pumping … provides a mechanism to control energy dissipation and access angular momentum" | p. 2 | matches, but it is a **duplicate** of [16] (same DOI) | none found | low |
| [27] McCurrie, Nature 216, 149 (1967); [28] Mosendz et al., PRL 104, 046601 (2010); [29] = [23]; [30] Hoffmann, IEEE Trans. Magn. 49, 5172 (2013) | Cited together as support for 4πM_eff = 6900 G of the Co film | p. 5 (text and caption) | all match; [29] is a **duplicate** of [23] | none found | medium (source of a number) |
| [13] Kapelrud & Brataas, PRL 111, 097602 (2013); [14] Streib et al., PRL 121, 027202 (2018); [15] Rezende, Fundamentals of Magnonics (2020) | Cited for "spin pumping reduces damping and enhances spin-wave propagation" | p. 2 | all match; [13] title misspelt "enhaced" | [13] has a Publisher's Note, PRL 111, 119902 (2013), doi:10.1103/physrevlett.111.119902 (record only) | medium |
| [4] Gowtham et al., PRB 94, 014436 (2016) | Background; reports the back-action of SWR on SAW propagation, relevant to novelty | p. 2 | matches | none found | medium |
| [25] Privorotskii et al., J. Appl. Phys. 50, 7732 (1979) | Cited for "reciprocal interconversion between spin currents and phonons" | p. 2 | **title mismatch**: cited "thin Ni films", record "thick Ni films" | none found | low |

### Background references, low priority

[3], [5]–[11], [18]–[24], [26]: records checked; all match except: [8] cited first author "Azovtesev", record "Azovtsev", article number cited "18 4401", record 184401 (script reports first-author mismatch); [23] cited volume "1", record volume 10; [5] first author given only as "Sasaki" (record R. Sasaki) and title ends "LiNbO3R"; [11] author names misspelt ("Duqueshe", "Leimaitre"); [26] "hgh-entropy". No notices found on any of these.

Several low-priority references are cited for statements their titles do not concern: [18] (surface anisotropy in nanowires) for phonon–spin angular momentum transfer; [19] (magneto-optical interactions) for phonon-mediated spin current generation; [20] (Rashba–Edelstein magnetoresistance) for the Einstein–de Haas effect; [21] (spin-to-charge conversion in YIG/metal) and [22] (exchange-coupled bilayers) for magnetostrictive phonon generation; [23], [24], [26] (magnetic interfacial effect; thermal control of damping; elastic moduli of a high-entropy alloy) for spin-current–phonon interconversion. These were judged from the titles and records only; none was opened, so this is recorded as an observation for the authors, not a verified finding.

### Incomplete or placeholder citations

- Duplicates: [16] = [17]; [23] = [29].
- "[1-12]" is cited for the dB-to-power conversion P = 10^(dB/10) (p. 6), a definition none of those works is needed for.
- No "[ref]" placeholders or citations without list entries were found.

### Relevant work not cited for the point it bears on

- Zhao et al. 2020 [12] is in the list but is not discussed as prior work on SAW transmission changes at FMR, although (by its title) it addresses the same question. Read in Phase 4.
- No uncited source is added.

### Reading list for Phase 4 (fixed after Phase 2)

[12], [1], [2], [4], [13]/[14], [28]. Arranged as one file each.
