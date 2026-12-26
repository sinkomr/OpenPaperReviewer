# Phase 1: Checklist and reference triage

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose "Applies when" line matches:

- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper reports Tc, zero resistance and critical fields of the film.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): resistance, magnetoresistance and harmonic transport.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): PLD growth and topotactic reduction; the mechanism relies on interfacial asymmetry.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): phase identification from XRD.
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): a BKT transition and a regime phase diagram are claimed.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): lock-in detection of the second harmonic; nanovoltmeter DC detection.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Tinkham, 3D mass, 2D GL and γ(T) fits.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): every result is from one film.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): measurements down to 2 K with up to 20 dBm RF applied near the sample.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): the claims depend on the field direction at the sample.
- `references/checklists/physics/optics-photonics/photodetectors.md` (T-PHOTODETECTORS): applied by analogy. The card is written for light detectors, but its items on incident power, thermal against rectifying mechanisms, responsivity, noise, NEP, bandwidth and a single operating point are the questions a microwave detector claim must answer.

Techniques in the paper with no card: harmonic (second-harmonic) nonreciprocal transport as such; near-field RF coupling from an on-chip emitter and microwave rectification. Ad hoc items P-72 to P-75 cover them.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat (γ, fits, antisymmetrization, attenuation correction)? | C-AVAILABILITY 2 | Figs. 2f, 2g, 4, 5 |
| P-3 | Does each quantity have the same value everywhere (detection limit −20 dBm against 0.3 mW; sample resistance 350 Ω; sign of VDC in Fig. 4b against 4c)? | C-CONSISTENCY 1 | Secs. 2.3, 2.4; Figs. 2, 4, 5 |
| P-4 | Can derived numbers be recomputed (few μW, responsivity, γ)? | C-CONSISTENCY 2 | Sec. 2.4; Fig. 2f |
| P-5 | Does each figure show what the text says, with readable axes and labels? | C-CONSISTENCY 3 | Figs. 2–5 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3c/3f, 5a/5b, 2c/2e |
| P-7 | Is there a comparison where the effect should vanish (B = 0, RF off, field parallel to current, emitter driven without RF) and is it shown to vanish? | C-CONTROLS 1 | Figs. 2c, 3f, 4e, 5b |
| P-8 | Were steps taken against expectation shaping the data (selection of frequencies, representative curves)? | C-CONTROLS 2 | Fig. 5 |
| P-9 | Is each ordinary alternative to the headline interpretation tested by measurement (thermoelectric, heating, contact or instrument rectification)? | C-CONTROLS 3 | Secs. 2.1, 2.3, 2.4 |
| P-10 | For tier-3 claims, is evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | no tier-3 claim; see close-out |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-12 | Does each conclusion in abstract and conclusion match a specific result, no stronger? | C-EVIDENCE 3 | Abstract; Sec. 3 |
| P-13 | Does any value lie far beyond those reported by others, and is that accounted for? | C-EVIDENCE 4 | bandwidth comparison, Sec. 2.4 |
| P-14 | Is every processing step described (antisymmetrization, scaling, fits)? | C-PROCESSING 1 | Figs. 2, 4, 5 |
| P-15 | Are unprocessed data shown for headline results (the symmetric part of VDC; raw R2ω)? | C-PROCESSING 2 | Figs. 2, 4 |
| P-16 | Do the features survive reasonable processing changes (γ = R2ω/Rω as Rω → 0)? | C-PROCESSING 3 | Fig. 2f |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | whole paper |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Tc, γ, bandwidth, power |
| P-19 | Are analysis choices (frequencies shown, which curves) disclosed? | C-STATISTICS 3 | Fig. 5 |
| P-20 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 3e, 5a |
| P-21 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | Tc, attenuation, detection limit |
| P-22 | Are uncertainties carried into derived quantities (incident power, responsivity)? | C-UNCERTAINTY 2 | Sec. 2.4 |
| P-23 | Is the calibration of the RF power at the sample described? | C-UNCERTAINTY 3 | Sec. 2.4; Fig. S8 |
| P-24 | Does resistance fall to zero within a stated resolution? | CL-SUPERCONDUCTIVITY 1 | Fig. 1d |
| P-25 | Which criterion defines each Tc and Bc2? | CL-SUPERCONDUCTIVITY 4 | Figs. 1d–f |
| P-26 | Does the transition move with field, with the critical-field criterion stated? | CL-SUPERCONDUCTIVITY 5 | Figs. 1e, 1f, 2b |
| P-27 | Is it shown that the claimed phase carries the superconductivity? | CL-SUPERCONDUCTIVITY 6 | Fig. 1c |
| P-28 | Which contacts carried current and sensed voltage for each data set; are contacts ohmic? | T-TRANSPORT 1 | Figs. 1b, 4a, 4d |
| P-29 | Does the current flow uniformly between voltage contacts? | T-TRANSPORT 5 | wire bonds through the cap |
| P-30 | What excitation current and frequency were used, and is the result independent of them? | T-TRANSPORT 6 | Fig. 2 |
| P-31 | Are growth conditions given in full? | T-THIN-FILM-GROWTH 1 | Sec. 4.1 |
| P-32 | How was film thickness determined? | T-THIN-FILM-GROWTH 2 | Sec. 4.1 ("about 10 nm") |
| P-33 | Was film composition measured? | T-THIN-FILM-GROWTH 4 | Sec. 4.1 |
| P-34 | Where a claim rests on an interface, is the interface measured? | T-THIN-FILM-GROWTH 6 | Sec. 2.1 mechanism |
| P-35 | Is the signal shown to come from the film, not the substrate or cap? | T-THIN-FILM-GROWTH 7 | STO cap, LSAT |
| P-36 | Is every peak assigned to the claimed phase? | T-XRD 1 | Fig. 1c |
| P-37 | How much secondary phase could go undetected? | T-XRD 2 | Fig. 1c |
| P-38 | For a film, is the phase claim supported by more than a symmetric 2θ scan? | T-XRD 8 | Fig. 1c; Fig. S1 |
| P-39 | Is there a measurement that couples to the claimed transition (BKT)? | CL-PHASE-TRANSITIONS 1 | Fig. 2a, 2g |
| P-40 | Is a sharp transition distinguished from a crossover? | CL-PHASE-TRANSITIONS 2 | Fig. 2g regimes |
| P-41 | For critical forms fitted (γ ∝ (T−TBKT)^−3/2), are range, critical point and robustness stated? | CL-PHASE-TRANSITIONS 5 | Fig. 2f inset |
| P-42 | Is the transition width intrinsic or from inhomogeneity? | CL-PHASE-TRANSITIONS 7 | Fig. 1d |
| P-43 | Is the background at the reference frequency shown with the sample response removed? | T-LOW-NOISE-ELECTRONICS 2 | Figs. 2, 4, 5 |
| P-44 | Is the noise floor stated and compared with the signal? | T-LOW-NOISE-ELECTRONICS 4 | Fig. 5a, 5b |
| P-45 | Which lock-in output and phase are plotted for R2ω? | T-LOW-NOISE-ELECTRONICS 5 | Fig. 2 |
| P-46 | Are time constants and sweep rates stated? | T-LOW-NOISE-ELECTRONICS 6 | Figs. 2, 3 |
| P-47 | Is the harmonic shown not to come from heating, source distortion or overload? | T-LOW-NOISE-ELECTRONICS 7 | Fig. 2 |
| P-48 | Are values rms or amplitude, and is the gain chain calibrated? | T-LOW-NOISE-ELECTRONICS 8 | γ definition |
| P-49 | Are instrument input impedance and loading considered (RF reaching the voltmeter input)? | T-LOW-NOISE-ELECTRONICS 3 | Fig. 4a |
| P-50 | Is each fitted model stated and justified? | T-MODEL-FITTING 1 | Figs. 1e, 1f, 2f, 2g |
| P-51 | Are residuals shown? | T-MODEL-FITTING 4 | Figs. 1e, 1f, 2f |
| P-52 | When one model is preferred (2D over 3D), what criterion is used? | T-MODEL-FITTING 5 | Fig. 1e |
| P-53 | Which parameters were fixed and on what basis (TBKT, RN, Tc)? | T-MODEL-FITTING 6 | Fig. 2f inset |
| P-54 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | all fits |
| P-55 | How many samples were made and measured, and how many showed the effect? | T-REPRODUCIBILITY 1 | whole paper |
| P-56 | Are replicates from independent preparations? | T-REPRODUCIBILITY 2 | whole paper |
| P-57 | Is ageing after reduction reported? | T-REPRODUCIBILITY 5 | nickelate films |
| P-58 | Is the comparison with other laboratories' values made on equal terms? | T-REPRODUCIBILITY 6 | Sec. 2.4 comparison |
| P-59 | Is the sample at the thermometer temperature under measurement conditions? | T-CRYOGENICS 2 | Figs. 4, 5 with RF on |
| P-60 | Is RF heating of the sample checked? | T-CRYOGENICS 5 | Figs. 4, 5 |
| P-61 | Is thermometry in field addressed? | T-CRYOGENICS 6 | Fig. 2 |
| P-62 | How long was the system left to settle? | T-CRYOGENICS 7 | Figs. 2, 4 |
| P-63 | How was the field direction at the sample determined (in-plane alignment)? | T-SAMPLE-ENVIRONMENT 1 | Figs. 2, 3 |
| P-64 | Are sweep directions and rates stated? | T-SAMPLE-ENVIRONMENT 3 | Figs. 2, 4 |
| P-65 | How was the power reaching the device found? | T-PHOTODETECTORS 1 (by analogy) | Sec. 2.4 |
| P-66 | Is the response shown to be rectifying rather than thermal (bolometric or thermoelectric)? | T-PHOTODETECTORS 3 (by analogy) | Secs. 2.3, 2.4 |
| P-67 | Is response shown against power with the linear range from measured deviation? | T-PHOTODETECTORS 4 (by analogy) | Fig. 5c, d |
| P-68 | Is noise measured, not assumed? | T-PHOTODETECTORS 5 (by analogy) | Fig. 5a |
| P-69 | Is an NEP given, from responsivity and measured noise? | T-PHOTODETECTORS 6 (by analogy) | Sec. 2.4 |
| P-70 | How was the bandwidth measured and what limits it? | T-PHOTODETECTORS 7 (by analogy) | Fig. 5a |
| P-71 | Are figures of merit given at one operating point (T, B, frequency)? | T-PHOTODETECTORS 8 (by analogy) | Figs. 4, 5 |
| P-72 | Is V2ω shown to scale as I², i.e. R2ω linear in the excitation current, as a γBI term requires? Benchmark: C-004 (R2ω against current amplitude shown for an LSNO superlattice), C-007 (definition V = a1I(1+γBI)). | ad hoc | Fig. 2 |
| P-73 | Is a thermoelectric (Nernst) contribution from a vertical temperature gradient, which has the same field and angle symmetry, excluded? Benchmark: C-011 (second-harmonic thermoelectric signals from current-induced vertical gradients), C-012 (Nernst signal from superconducting fluctuations in films). | ad hoc | Figs. 2, 3, 4 |
| P-74 | Is the RF current or power in the film estimated and VDC compared quantitatively with γ from transport? Benchmark: C-001 (equation shared by second harmonic and DC terms). | ad hoc | Sec. 2.3 |
| P-75 | Is the operating-frequency comparison with earlier rectifiers made between device limits rather than equipment limits? Benchmark: C-001, C-002. | ad hoc | Sec. 2.4 |

Dropped card items, and why: CL-SUPERCONDUCTIVITY 2 and 3 (shielding, thermodynamic signature: superconductivity of this compound is established and not claimed as new); T-TRANSPORT 2 (no resistivity is derived), 3 and 4 (no Hall data); T-THIN-FILM-GROWTH 3 (no in situ monitoring claimed), 5 (no strain claim), 8 (no ALD); T-XRD 3–7 (no intensities, lattice parameters, size, refinement or phase fractions used); CL-PHASE-TRANSITIONS 3, 4, 6 (thin film, no order or quantum-critical claim); T-LOW-NOISE-ELECTRONICS 1 (grounding: covered by P-43 and P-49); T-MODEL-FITTING 2, 3, 8 (no parameter values are reported to judge); T-REPRODUCIBILITY 3, 4, 7 (single sample; growth covered by P-31; no round robin); T-CRYOGENICS 1, 3, 4 (no claim below 2 K or on thermometry itself); T-SAMPLE-ENVIRONMENT 2, 4, 5 (no hysteresis, strain-cell or atmosphere claim); T-PHOTODETECTORS 2 (no quantum efficiency).

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on 43 references with DOIs (found by Crossref bibliographic search; ref. 26 DOI set by hand after the search returned a wrong record). Output: 42 matches, 1 mismatch (ref. 20, year). No correction, expression of concern or retraction was reported on any record. Ref. 37 is a book with no DOI: not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] Zhang et al., Nonreciprocal superconducting NbSe2 antenna, Nat. Commun. 11, 5634 (2020) | basis of method (γ definition, rectification equation); comparison benchmark (0.9 GHz) | pp. 5, 6, 7, 8 | matches (doi:10.1038/s41467-020-19459-5) | none | high |
| [43] Lou et al., Quantized radio-frequency rectification in a kagome superconductor Josephson diode, Nat. Nanotechnol. 21, 554 (2026) | comparison benchmark (4 GHz) | pp. 7, 8 | matches (doi:10.1038/s41565-025-02120-x) | none | high |
| [18] Lustikova et al., Vortex rectenna powered by environmental fluctuations, Nat. Commun. 9, 4922 (2018) | comparison benchmark | pp. 2, 7 | matches (doi:10.1038/s41467-018-07352-1) | none | high |
| [40] Nishida et al., Nonreciprocal charge transport in asymmetric oxygen-reduced La0.8Sr0.2NiO2 superlattices, Commun. Phys. 9, 200 (2026) | main outside support for the inversion-asymmetry mechanism; angular form | pp. 4, 5 | matches (doi:10.1038/s42005-026-02616-5) | none | high |
| [14] Hoshino et al., Nonreciprocal charge transport in two-dimensional noncentrosymmetric superconductors, PRB 98, 054510 (2018) | theoretical basis of vortex and paraconductivity nonreciprocity | p. 2 | matches (doi:10.1103/physrevb.98.054510) | none | high (theoretical basis of the γ(T) assignment) |
| [39] Li et al., Natl. Sci. Rev. 13, nwag068 (2026) | sole support for inhomogeneous superconducting landscape | p. 4 | matches | none | medium |
| [35] Ji et al., Nat. Commun. 14, 7155 (2023) | comparison (four-fold in-plane MR) | p. 5 | matches | none | medium |
| [41] Dong et al., APL Quantum 2, 016114 (2025) | comparison (sharp angular features) | p. 5 | matches | none | medium |
| [42] Choe et al., Nat. Commun. 10, 4510 (2019) | one of several supports (angular form) | p. 5 | matches | none | medium |
| [24] Goodge et al., Nat. Mater. 22, 466 (2023) | support for polar interface | pp. 2, 3 | matches | none | medium |
| [36] Geisler, PRB 108, 224502 (2023) | support for predicted Rashba coupling | pp. 2, 3 | matches | none | medium |
| [37] Tinkham, Introduction to Superconductivity (2004) | basis of method (2D Tinkham, 3D mass model) | p. 3 | not checked (book) | not checked | medium |
| [38] Harper and Tinkham, Phys. Rev. 172, 441 (1968) | basis of method (2D GL Bc∥) | p. 3 | matches | none | medium |
| [17] Ingla-Aynés et al., Nat. Electron. 8, 411 (2025) | comparison (superconducting rectifiers) | pp. 2, 8 | matches | none | medium |
| [44] Castellani et al., Nat. Electron. 8, 417 (2025) | comparison (superconducting rectifiers) | p. 8 | matches | none | medium |

Background, low priority: [1]–[13], [15], [19]–[23], [25]–[34]. Records match except [20] Puphal et al., Nat. Rev. Phys.: cited year 2026, Crossref record year 2025 (online publication date; the cited volume 8 suggests the 2026 issue), which is a form difference only. [9] Zhai et al., PRL 134, 236303 (2025) has the new-style DOI 10.1103/nshl-7b3z; record matches.

### Incomplete or placeholder citations

None. Every bracketed number has an entry. The forms used in the γ(T) fits of Fig. 2f (γ ∝ (T−TBKT)^−3/2 and γ ∝ (1−R/RN)^2) carry no citation at the point of use.

### Relevant work not cited

- Avci et al., Interplay of spin-orbit torque and thermoelectric effects in ferromagnet/normal metal bilayers, Phys. Rev. B 90, 224427 (2014) (C-011): shows that in-plane current produces a vertical thermal gradient whose second-harmonic thermoelectric voltages have the same symmetry as the effect sought. A reader would expect a harmonic-transport paper to address this.
- Pourret et al., Observation of the Nernst signal generated by fluctuating Cooper pairs, Nat. Phys. 2, 683 (2006) (C-012): superconducting films carry a Nernst signal from fluctuations near and above Tc, in the same regime where the paper's R2ω and VDC peak.
