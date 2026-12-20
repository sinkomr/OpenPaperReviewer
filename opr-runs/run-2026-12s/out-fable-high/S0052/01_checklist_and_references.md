# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) SAW delay-line transmission measured with a vector network analyzer and time gating; (2) SAW-driven ferromagnetic resonance through magnetoelastic coupling, compared between a bilayer and a bare substrate and between harmonics; (3) conventional broadband FMR with a Kittel fit; (4) DC magnetron sputtering of the Co film. Ad hoc items were written for (1), (2) and (3), which carry the headline. No ad hoc items were written for (4): no claim depends on the deposition beyond the film's measured FMR.

Core-card items dropped: C-CONTROLS item 2 (randomization and blinding), which does not apply to a single-device physical measurement in any way the claims depend on; C-STATISTICS item 2 (effect sizes against thresholds), since the paper uses no significance test. Their substance (repeat measurements, uncertainty on the effect) is covered by P-9, P-12 and P-13.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1 to 4 available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Data Availability Statement, p. 11 |
| P-2 | Is the analysis (gating, conversion to linear units, subtraction, conversion back to dB) described precisely enough to repeat? | C-AVAILABILITY 2 | pp. 3, 6, 7 |
| P-3 | Does each reported quantity (4πMeff, resonance field, enhancement in dB, linewidth) carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | pp. 5 to 9 |
| P-4 | Are uncertainties carried into derived statements, such as the agreement between the enhancement field and the Kittel field? | C-UNCERTAINTY 2 | pp. 7 to 9 |
| P-5 | Is the calibration described: VNA calibration and reference level of S21, field calibration of the magnet in both set-ups? | C-UNCERTAINTY 3 | pp. 3 to 6 |
| P-6 | Is there a comparison in which the effect should be absent, and is it absent there (bare substrate; off-resonant harmonics; off-resonant fields)? | C-CONTROLS 1 | Figs. 3(b), 4 |
| P-7 | Is every ordinary alternative to magnon-to-phonon energy transfer tested by a measurement: electromagnetic crosstalk, interference between acoustic paths, a field-dependent phase or velocity change, device-to-device differences? | C-CONTROLS 3 | pp. 7 to 9 |
| P-8 | Is each step between raw S21 and the plotted maps described with its parameters (gate, normalization, subtraction, any smoothing)? | C-PROCESSING 1 | pp. 3, 6, 7 |
| P-9 | Are unprocessed traces (ungated S21, or S21 against field in dB for each device at fixed frequency) shown beside the processed ΔS21? | C-PROCESSING 2 | Figs. 3, 4 |
| P-10 | Do the features survive reasonable changes of gate position and width and of the normalization? | C-PROCESSING 3 | pp. 3, 7 |
| P-11 | For the tier-3 claims (net resonant enhancement; energy transfer from magnons to phonons), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | abstract; pp. 7 to 10 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | whole paper |
| P-13 | Does each sentence of the abstract and conclusion correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract; p. 10 |
| P-14 | Does any plotted value lie beyond an established limit (transmission above that of the unloaded line; S21 above 0 dB for a passive device), and does the paper account for it? | C-EVIDENCE 4 | Figs. 1(b), 3, 4 |
| P-15 | Are samples, lengths, frequencies and settings the same wherever they appear (film size, delay-line length, wavelength, harmonic frequencies, gate)? | C-CONSISTENCY 1 | pp. 3, 4; Figs. 1, 3, 4 |
| P-16 | Can the quoted numbers be recomputed from the values given (Kittel field at each harmonic; frequency from wavelength and velocity; transit time from length and velocity)? | C-CONSISTENCY 2 | pp. 3 to 9 |
| P-17 | Does each figure show what the text says, with axes and labels that allow a check (Fig. 2(a) fit curve; Fig. 2(b) axis; Fig. 3 3D maps; Fig. 4 field ranges)? | C-CONSISTENCY 3 | Figs. 2, 3, 4 |
| P-18 | Where figures are presented as separate measurements (Fig. 3(a) and 3(b); Fig. 3(c) and Fig. 4), do they show different and mutually consistent data? | C-CONSISTENCY 4 | Figs. 3, 4 |
| P-19 | Is the number of devices and of repeated measurements stated? | C-STATISTICS 1 | whole paper |
| P-20 | Are the choices that shape the result disclosed: which harmonic, which field range for each harmonic, which frequency cut, which trace is "representative"? | C-STATISTICS 3 | pp. 4, 8, 9; Fig. 4 |
| P-21 | Is the scatter in the traces what the measurement should give (noise on the ΔS21 baseline against noise on S21; peak shape)? | C-STATISTICS 4 | Fig. 4 |
| P-22 | SAW delay line: are the fundamental frequency and its harmonics those given by the IDT period and the substrate's Rayleigh velocity, f0 = v/λ? Benchmark: [C-003] reports λ = 12 μm, f0 = 325 MHz and v = 3912 m/s on the same cut; [C-002] reports 172 MHz and 3440 m/s on another cut. | ad hoc | p. 3; Fig. 1(b) |
| P-23 | Time gating: does the gate contain the first acoustic transit, at t = L/v, and exclude crosstalk (t ≈ 0) and triple transit (3L/v)? Benchmark: [C-001] (time-domain window against crosstalk and triple transit, 850 μm line), [C-003] (gate at 145 ns for a 438 μm line), [C-004] (SAW pulse at 0.7 μs in a mm-scale line). | ad hoc | p. 3 |
| P-24 | SAW-driven FMR: what sign and line shape does the resonance have in transmission? Benchmark: [C-001], [C-002], [C-004] report resonant attenuation; [C-002] ties the lost SAW power to the absorbed power by energy conservation; [C-003] reports dips and, in some devices, peaks. | ad hoc | Figs. 3, 4 |
| P-25 | SAW-driven FMR: is the dependence on the in-plane field angle shown, which [C-001] calls the fingerprint that separates acoustic FMR from other field dependences? | ad hoc | p. 3; Figs. 3, 4 |
| P-26 | SAW-driven FMR: is the field width of the acoustic resonance at least that of the conventional FMR line at the same frequency? Benchmark: [C-003] (SAW-driven linewidth about 1.7 times the waveguide-FMR linewidth). | ad hoc | Figs. 2(a), 4 |
| P-27 | SAW-driven FMR at several harmonics: does a resonance appear at each harmonic at its own Kittel field? Benchmark: [C-001] (absorption at 0.86, 1.55 and 2.24 GHz, shifting to higher field), [C-003] (5th, 7th and 11th harmonics following the Kittel formula). | ad hoc | pp. 8, 9; Fig. 4 |
| P-28 | Broadband FMR: are the fitted parameters (γ, 4πMeff, linewidth) given with uncertainties, and is the frequency range of the data wide enough for the use made of the fit (extrapolation below 3.5 GHz)? Benchmark: unverified judgement (no source opened for it). | ad hoc | p. 5; Fig. 2 |

## Part B: Reference triage

Record check: all 30 references were looked up on Crossref (by bibliographic search, then by DOI with the method's `verify_citations.py`; the paper gives no identifiers).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Zhao et al., Phys. Rev. Applied 13, 054032 (2020) | The closest prior work: SAW transmission controlled by FMR in Ni/LiNbO3. The paper cites it only for "electrical control and detection of magnetization dynamics in paramagnetic/ferromagnetic heterostructures" and, in a group [1-12], for the dB-to-power relation. The novelty claims (H1) stand or fall against it. | p. 2; p. 6 | matches | none found | high |
| [1] Weiler et al., Phys. Rev. Lett. 106, 117601 (2011) | Basis of the method (SAW-driven FMR, magneto-transmission of a delay line); benchmark for the sign of the effect; bears on the novelty claim. | p. 2; p. 6 | matches | none found | high |
| [2] Dreher et al., Phys. Rev. B 86, 134415 (2012) | Theory and experiment of SAW-driven FMR; benchmark for absorbed power and back-action; bears on the mechanism claim (H6, H10). | p. 2; p. 6 | matches | Erratum: Phys. Rev. B 98, 099901 (2018), doi:10.1103/PhysRevB.98.099901 (found by the Crossref search; its content was not opened) | high |
| [16] Cunha et al., Appl. Phys. Lett. 106, 192403 (2015) | Cited as the source of the Kittel equation and of γ = 2.8 GHz/kOe. | p. 5; Fig. 2 caption | matches | none found | medium |
| [27]–[30] | Cited for "4πM eff = 6900 G". [27] McCurrie, Nature 216, 149 (1967); [28] Mosendz et al., Phys. Rev. Lett. 104, 046601 (2010); [29] Silva et al., Adv. Mater. Interfaces (2023); [30] Hoffmann, IEEE Trans. Magn. 49, 5172 (2013). | p. 5; Fig. 2 caption | [27], [28], [30] match; [29] mismatch (volume: cited 1, found 10) | none found | medium |
| [7] Weiler et al., Phys. Rev. Lett. 108, 176601 (2012) | Background for "elastically induced spin pumping"; it is also a SAW-driven FMR experiment on a Co film, so it serves as a benchmark here. | p. 2 | matches | none found | medium |
| [4] Gowtham et al., Phys. Rev. B 94, 014436 (2016) | One of several supports for "phonon-induced ferromagnetic resonance (FMR)"; prior work on the back-action of the resonance on the SAW. | p. 2 | matches | none found | medium |
| [5] Sasaki et al., Phys. Rev. B 95, 020407(R) (2017) | One of several supports for "phonon-induced ferromagnetic resonance (FMR)"; prior work on field-dependent SAW absorption in Ni/LiNbO3. | p. 2 | matches (first author's initial missing; title has a stray "R") | none found | medium |
| [13] Kapelrud and Brataas, Phys. Rev. Lett. 111, 097602 (2013) | One of three supports for "spin pumping reduces damping". | p. 2 | matches ("enhaced" in the cited title) | Publisher's Note: Phys. Rev. Lett. 111, 119902 (2013) (found by the Crossref search; not opened) | medium |
| [20] Mendes et al., Phys. Rev. B 104, 014408 (2021) | Sole support for the sentence on the Einstein–de Haas effect. | p. 2 | matches | none found | low |
| [9] Holanda et al., Appl. Phys. Lett. 118, 022409 (2021) | Background for "phonon pumping" and "magnon–phonon signal transmission". | p. 2 | matches | none found | low |

Background, low priority: [3], [6], [8], [10], [11], [14], [15], [17], [18], [19], [21], [22], [23], [24], [25], [26]. All were found on Crossref. Records that do not match as cited: [8], first author spelled "Azovtesev" in the paper, "Azovtsev" in the record; [23], volume given as 1, record has 10; [25], title given as "…in thin Ni films", record has "…in thick Ni films". No correction or retraction notice was found on any of them.

Incomplete or placeholder citations:

- [16] and [17] are the same work (Cunha et al., Appl. Phys. Lett. 106, 192403), cited under two numbers.
- [23] and [29] are the same work (Silva et al., Adv. Mater. Interfaces 2202143), cited under two numbers.
- [5] lacks the first author's initial.
- No "[ref]" placeholders and no citation without a list entry.

Relevant work the paper does not cite: none named. The closest prior work known to this review, [12], is in the paper's reference list; the question is how it is used, which Phase 4 takes up.
