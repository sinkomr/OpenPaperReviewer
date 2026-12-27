# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: on-chip photoconductive-switch (LT-GaAs) time-domain sampling of a zero-bias photocurrent; scanning-spot photocurrent; bias-dependent bi-exponential photocurrent fitting; contact engineering (thermal evaporation); femtosecond transient reflectance; FFT bandwidth extraction. Ad hoc items were written for time-domain photocurrent sampling, contact character and pump-probe interpretation. Core cards that plainly do not apply: none dropped (C-STATISTICS item 2 has no significance test to check and is answered "not applicable").

| Item | Question | Source | Where in paper |
|---|---|---|---|
| P-1 | Is the data and analysis detail (including the deconvolution and FFT) available or reproducible? | C-AVAILABILITY | Data availability; Fig. 1 |
| P-2 | Does each reported quantity (48.5 ps, 14.2 ps, 4.4/7.5 GHz, τph-ph, τPTE) carry an uncertainty, and is it carried through? | C-UNCERTAINTY | Fig. 1, 2c inset, 4c |
| P-3 | Is the calibration/instrument response (sampling circuit, time zero, delay line) described? | C-UNCERTAINTY | Methods p. 12 |
| P-4 | Is there a control in which the claimed effect (intrinsic, interfacial hot-carrier response) is absent: e.g. circuit-only or metal-only illumination, a known reference device? | C-CONTROLS | Fig. 1–2 |
| P-5 | Is each ordinary alternative to super-diffusion (PTE with a thermal-relaxation time, circuit or line response, metal heating) tested by a measurement, not only argued? | C-CONTROLS | Fig. 2–3 |
| P-6 | Is every step from raw trace to plotted/quoted number (background subtraction, deconvolution, FFT, fitting) described and shown unprocessed? | C-PROCESSING | Fig. 1b,c; Fig. 3 |
| P-7 | Do the headline numbers survive reasonable processing choices (fit window, baseline, 3-dB definition)? | C-PROCESSING | Fig. 1c |
| P-8 | Is the strength of evidence proportional for the tier-3 claims (super-diffusion, phonon bottleneck governs speed, paradigm)? | C-EVIDENCE | Abstract 4–6 |
| P-9 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | Fig. 2–4 |
| P-10 | Does each conclusion match a specific result, stated no more strongly? | C-EVIDENCE | Abstract; Discussion |
| P-11 | Does any value lie beyond established limits (D_hot, electron-hot-phonon lifetimes, bandwidth)? | C-EVIDENCE | p. 6, 9 |
| P-12 | Same samples and numbers everywhere (48.5 vs 44.6 ps; devices named; text/figure cross-references)? | C-CONSISTENCY | Fig. 1, 2c; p. 9 |
| P-13 | Can derived numbers be recomputed (bandwidth from lifetime, 3-dB level)? | C-CONSISTENCY | Fig. 1 |
| P-14 | Do figures show what text says (Fig. 3e caption, Fig. 4d, Fig. 4a phonon dispersion)? | C-CONSISTENCY | Fig. 3, 4 |
| P-15 | Are separate panels separate data (Fig. 1b vs 2b; Fig. 3a/b)? | C-CONSISTENCY | Fig. 1b, 2b, 3 |
| P-16 | Number of independent devices stated; unit of replication; scatter fits the measurement? | C-STATISTICS | all |
| P-17 | Effect sizes with uncertainties, analysis choices disclosed (which device, which fit component)? | C-STATISTICS | Fig. 3, 4c |
| P-18 | (ad hoc) Does the time-resolved photocurrent measurement separate the device response from the readout-circuit response, e.g. by a reference device or bias/line-length variation? Benchmark: C-002 (time-resolved photocurrent of a vdW device, ps response analysed against drift and recombination). | ad hoc | Fig. 1 |
| P-19 | (ad hoc) Is Ohmic (barrier-free) contact character shown by I–V and is evaporated-contact Fermi-level pinning considered? Benchmark: C-003. | ad hoc | Methods; Fig. 2 |
| P-20 | (ad hoc) Is the pump-probe decay assigned to phonon-phonon scattering with a defined fit component, fluence and probe resonance considered (carrier recombination, exciton annihilation, heating)? Benchmark: C-001 (short lifetimes ascribed to recombination and Auger scattering). | ad hoc | Fig. 4a,c |
| P-21 | (ad hoc) Is the 3-dB bandwidth defined by the electrical (0.707 amplitude) or optical (0.5) convention and consistent with the time constant? Benchmark: none beyond logic; marked unverified judgement. | ad hoc | Fig. 1c |

## Part B: Reference triage

Record check: Crossref lookups on 28 of 30 references by title/venue (the two exceptions in the table). Notices: none found on any record that was found.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [7] Wang 2015 | source of "speed limit" statement | p. 2 intro | matches; abstract opened (C-001) | high (contradicts statement) |
| [8] Kufer 2015 | support for slow response | p. 2 | matches (title shortened) | low |
| [12] Hong 2023 | basis of contacts and prior transient work | p. 2, 4 | matches (DOI 10.1038/s41377-023-01308-x) | medium |
| [14] Block 2021 | main support for super-diffusion (sole/ main support for headline claim) | p. 4–6, 9 | not found in Crossref (two queries) and not in web search; Block et al. found only as Sci. Adv. 5, eaav8965 (2019) by a third-party list | high |
| [15] Massicotte 2016 | used to say purely optical methods cannot probe extraction | p. 2 | matches (Nat. Nanotechnol. 11, 42, online 2015); abstract opened (C-002) | high (novelty claim) |
| [16] Allain 2015 | basis for contact statements | p. 2, 4 | matches | medium |
| [20] Liu 2018 | cited with [19] for the on-chip sampling platform | p. 3 | matches; abstract opened (C-003) | high (contact claim; mis-cited) |
| [21] Sung | support for Dhot ≫ Dcold | p. 3, 6 | mismatch: no Nature Materials 19, 171 paper with this title found; Sung et al. Nat. Phys. 16, 171–176 (2020) is a perovskite ballistic-transport paper (C-004) | high |
| [22] Tielrooij 2015 | support for "circumvent drift" | p. 3 | mismatch: title as printed "sub-picosecond timescale through efficient carrier thermalization", record: "femtosecond timescale through efficient carrier heating" (C-006) | low |
| [23] Klemens 1966 | theoretical basis | p. 9 | matches | medium |
| [24] Ridley 1989 | theoretical basis (hot phonon) | p. 9 | mismatch: record at SST 4, 1142–1150 has the title "Hot phonons in high-field transport", not the printed title | medium |
| [25] Nie 2014 | source for e–ph thermalization | p. 9 | mismatch: record title "Ultrafast Carrier Thermalization and Cooling Dynamics in Few-Layer MoS2" (printed: "...monolayer MoS2") (C-005) | medium |
| [26] Shi 2013 | cited for optical kinetics | p. 9 | matches | medium |
| [27] Lugli 1989 | theoretical basis | p. 9 | matches | low |
| [28] Wang Q 2018 | sole support for MoSe2 faster cooling | p. 10 | not found in Crossref (ACS Photonics 2018, three queries) | high |
| [5,6] Kaasbjerg, Li | support for phonon gap and mobility | p. 2, 9 | match | medium |
| [9–11, 13, 17–19, 29, 30], [1–4] | background | various | match, except: [19] title shortened ("...sources and applications" in record) | low |

Background references with a mismatch: [19] (title shortened only). Not checked: none.

Incomplete or placeholder citations: none, but the text cites "Fig. 4d" (p. 9; absent) and "Fig. 4a" for a phonon dispersion (p. 9; Fig. 4a is pump-probe data).

Relevant work not cited: standard on-chip photoconductive-switch time-domain photocurrent work on 2D materials other than [15] is not cited by name here; no specific source is claimed as missing.
