# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; none dropped, since the paper reports measured quantities and processed data):

| Item | Source | Question (short) | Applies at |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind the main results available and is the place stated? | p. 11 |
| P-2 | C-AVAILABILITY 2 | Is the analysis described well enough to repeat (gate, ΔS21, fits)? | p. 3, 6-7 |
| P-3 | C-UNCERTAINTY 1 | Does each reported quantity carry an uncertainty? | p. 5, Figs. 2-4 |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried into derived quantities (Kittel fit, ΔS21)? | p. 5-7 |
| P-5 | C-UNCERTAINTY 3 | Are calibration and reference levels of the VNA/S21 axis described? | p. 3, Figs. 1b, 3, 4 |
| P-6 | C-CONTROLS 1 | Is there a control in which the effect should be absent, and is it shown absent? | Fig. 3b, Fig. 4 |
| P-7 | C-CONTROLS 2 | Protection against expectation (ordering, blinding, analysis fixed in advance)? | whole paper |
| P-8 | C-CONTROLS 3 | Is each ordinary alternative to the interpretation excluded by a measurement? | p. 6-9 |
| P-9 | C-PROCESSING 1 | Is every step from raw S21 to ΔS21 described? | p. 6-7 |
| P-10 | C-PROCESSING 2 | Are unprocessed data shown for the headline result? | Figs. 3-4 |
| P-11 | C-PROCESSING 3 | Does the feature survive other gate and normalisation choices? | p. 3, 6-7 |
| P-12 | C-EVIDENCE 1 | Is the evidence strong enough for each tier-3 claim? | H1, H2, H3, H5, H8 |
| P-13 | C-EVIDENCE 2 | Do independent kinds of measurement support each headline claim? | whole paper |
| P-14 | C-EVIDENCE 3 | Is each conclusion no stronger than the result behind it? | abstract, p. 10 |
| P-15 | C-EVIDENCE 4 | Is any value beyond an established limit or far beyond others' values? | Figs. 1b, 3, 4 |
| P-16 | C-CONSISTENCY 1 | Are samples and values the same everywhere? | Figs. 1b, 3, 4; p. 2-3 |
| P-17 | C-CONSISTENCY 2 | Can derived numbers be recomputed from stated inputs? | p. 3, 5; Figs. 1b, 2b, 4 |
| P-18 | C-CONSISTENCY 3 | Do the figures show what the text says (labels, units, scales)? | Figs. 1-4 |
| P-19 | C-CONSISTENCY 4 | Do separate panels show different data? | Figs. 3a/3b, 3c/4 |
| P-20 | C-STATISTICS 1 | Number of independent samples and what counts as one? | whole paper |
| P-21 | C-STATISTICS 2 | Effect sizes with uncertainties? | Figs. 3c, 4 |
| P-22 | C-STATISTICS 3 | Analysis choices (which data shown, which windows) disclosed? | Fig. 4 |
| P-23 | C-STATISTICS 4 | Is the scatter what the measurement should give? | Figs. 2a, 2b, 4 |

User concerns: none (standard review; the intake question was not asked because the run is automated).

Techniques used by the paper that matter for the headline: (i) SAW delay-line magneto-transmission (S21 with time gating) on Co/LiNbO3; (ii) broadband microwave FMR with a Kittel fit; (iii) differential transmission against a bare-substrate reference. Ad hoc items were written for (i) and (ii) (up to five each allowed; six are given for the two together).

| Item | Source | Question | Applies at | Benchmark |
|---|---|---|---|---|
| P-24 | ad hoc | Is the effect shown to be magnetoelastically driven, by an angular dependence of the driving field (e.g. dependence on the angle θ between H and k, vanishing where the magnetoelastic driving field vanishes)? | p. 3, Figs. 3-4 | C-001, C-002 |
| P-25 | ad hoc | What sign and size does standard SAW-FMR give for the transmitted power at resonance (absorption), and, if the paper reports an increase, is there an energy source or an accounting for it? | abstract; p. 7-9 | C-002, C-003, C-001 |
| P-26 | ad hoc | Is the time gate matched to the acoustic delay L/v of the device so that it passes the SAW and rejects electromagnetic crosstalk? | p. 3 | C-001, C-002 |
| P-27 | ad hoc | Are the IDT harmonic frequencies consistent with the stated wavelength and a Rayleigh velocity for this cut (f_n = n·v/λ)? | p. 3, Fig. 1b | C-001 |
| P-28 | ad hoc | Is the width of the SAW-transmission feature in field consistent with the conventional FMR linewidth of the same film? | Fig. 2a, Fig. 4 | C-001, C-002 |
| P-29 | ad hoc | Are the Kittel parameters (γ, 4πMeff) measured or imported, and plausible for the material? | p. 5, Fig. 2 | unverified judgement (no opened source for the saturation magnetization of Co; see Phase 5) |

P-24 to P-28 name opened sources; P-29 stays on the list as an unverified judgement.

## Part B: Reference triage

The paper's 30-entry list was checked against Crossref (27 entries with a lookup, all "matches": first author, year and title). Entry [15] is a book (no lookup), [17] repeats [16], [29] repeats [23]. Remarks: [25]'s printed title says "thin Ni films" while the record says "thick Ni films"; [23]/[29] are printed with volume "1" while the record has volume 10; the record found for [2] carries an erratum (Phys. Rev. B 98, 099901 (2018), "Erratum: Surface acoustic wave driven ferromagnetic resonance in nickel thin films: Theory and experiment") and for [13] a Publisher's Note.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Zhao et al., Phys. Rev. Applied 13, 054032 (2020) | comparison / prior art for the novelty claim; same device class (LiNbO3 SAW delay line + FMR film) | p. 1 (as support for "electrical control and detection of magnetization dynamics in paramagnetic/ferromagnetic heterostructures") | matches | none found | high |
| [2] Dreher et al., Phys. Rev. B 86, 134415 (2012) | theoretical basis of SAW-driven FMR (absorption, phase shift) | p. 1 (one of [1-5]) | matches | erratum, Phys. Rev. B 98, 099901 (2018) | high |
| [4] Gowtham et al., Phys. Rev. B 94, 014436 (2016) | theoretical basis (back-action, attenuation) | p. 1 (one of [1-5]) | matches | none found | medium |
| [27]-[30] (McCurrie 1967; Mosendz et al. 2010; Silva et al. 2023 = [23]/[29]; Hoffmann 2013) | source of a key number (4πMeff = 6900 G) | p. 5, Fig. 2 caption | all match | none found | high |
| [16] Cunha et al. (YIG three-magnon, 2015) | cited for the Kittel equation | p. 5, Fig. 2 caption | matches | none found | medium |
| [1] Weiler 2011; [3] Thevenard 2014; [5] Sasaki 2017 | SAW-FMR background | p. 1 | match | none found | low |
| [20] Mendes et al. 2021; [21] Holanda et al. 2021; [22] Arana et al. 2020; [26] Laplanche et al. 2018; [25] Privorotskii et al. 1979 | cited for Einstein-de Haas, magnetostriction, spin-current/phonon interconversion | p. 1 | match; the record titles are about other subjects (see below) | none found | low |
| [6]-[11], [13], [14], [15], [17]-[19], [24] | background | p. 1 | match (book [15] not checked) | none found | low |

Reference [12] is on the reading list because the paper's novelty claim and its transmission result are directly comparable with it (the same type of device, the same quantity). References [28] and [29] (= [23]) were read in full for the source of 4πMeff; [27] and [30] were not opened beyond the record. Reference [2]'s erratum was not read.

Statements whose cited sources, by their record titles, are on other subjects (record check at metadata level only; not opened; citation ids in the citations table, status unverified): "Einstein–de Haas effect [20]" (C-008; record: Rashba-Edelstein magnetoresistance in 2D materials); "magnetostriction [21, 22]" (C-009, C-010; records: spin-Hall magnetoresistance in YIG/metal bilayers; exchange-coupled bilayers); "reciprocal interconversion between spin currents and phonons ... [23–26]" ([26] C-011; record: elastic moduli of a CrMnFeCoNi alloy); "magnon–phonon interactions investigated ... microscopically [16–18]" ([16]/[17] C-012; record: three-magnon process in YIG; [18] C-013: surface anisotropy of nanowires); "4πMeff = 6900 G [27-30]" ([27] C-006; record: Pt-Co permanent magnets, 1967; [30] C-007: spin Hall review; [28] C-004 and [29] = [23] C-005 were opened, Phase 4).

**Incomplete or placeholder citations in the text:** none; every citation number has an entry. Duplicates: [16] = [17] (identical text) and [23] = [29] (identical text).

**Relevant work not cited (named sources, opened this run):** Zhao et al. 2020 ([12] in the list) is cited, but not as SAW-transmission prior art; Dreher et al. 2012 and Gowtham et al. 2016 are in the list but not discussed for the sign of the transmission change at resonance. No further uncited source is asserted.
