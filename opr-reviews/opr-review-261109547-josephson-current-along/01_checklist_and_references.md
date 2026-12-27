# Phase 1: Checklist and reference triage

Run note: no sub-agent tool was available in this run; Part A was written by the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected (paths relative to `references/checklists/`)

- Core: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.
- physics/condensed-matter/quantum-transport.md (T-QUANTUM-TRANSPORT): interference oscillations in Ic(B), claims about edge channels.
- physics/condensed-matter/transport.md (T-TRANSPORT): four-point dV/dI, current distribution.
- physics/condensed-matter/topological-semimetals.md (CL-TOPOLOGICAL-SEMIMETALS): the paper calls Ti2MnAl a Weyl semimetal and invokes topological surface/edge states.
- physics/condensed-matter/magnetometry.md (T-MAGNETOMETRY): VSM loops, compensation, inverted hysteresis.
- physics/condensed-matter/exotic-ground-states.md (CL-EXOTIC-GROUND-STATES): claim of a fully compensated ferrimagnetic, multidomain state.
- physics/condensed-matter/crystal-growth.md (T-CRYSTAL-GROWTH): levitation-melted ingot, single-crystal flakes.
- physics/condensed-matter/xrd.md (T-XRD): phase identification from powder XRD.
- physics/methods/reproducibility-across-samples.md (T-REPRODUCIBILITY-ACROSS-SAMPLES): single device shown.
- physics/methods/cryogenics-thermometry.md (T-CRYOGENICS-THERMOMETRY): 30 mK-1.2 K data.
- physics/methods/low-noise-electronics.md (T-LOW-NOISE-ELECTRONICS): lock-in dV/dI.
- physics/methods/model-fitting.md (T-MODEL-FITTING): linear fits of minima positions, smoothing.

Techniques without a card: Josephson-junction critical-current interferometry (Ic(B), Fraunhofer and SQUID-like patterns, IcRn, long-junction theory). Ad hoc items below. EDX composition (would be T-ANALYTICAL-EM) is only asserted, with no data, so it is covered by P-19.

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the Ic(B), dV/dI and M(H) data available? | C-AVAILABILITY 1 | All figures; no statement |
| P-2 | Is the smoothing and minimum-picking described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Figs. 5, 6 |
| P-3 | Are uncertainties given for Ic, ΔB, S, lateral distance? | C-UNCERTAINTY 1, 2 | Sec. III-IV |
| P-4 | Is there a comparison where the claimed effect (domain-wall channels) should be absent, e.g. a non-magnetic or non-topological flake in the same geometry, or a temperature above which domains change? | C-CONTROLS 1 | Sec. IV |
| P-5 | Are ordinary alternatives tested: Nb shorts, inhomogeneous interface contacts, flux trapping/avalanches in Nb, flux focusing, undersampled interference? | C-CONTROLS 3 | Sec. IV |
| P-6 | Is the strength of evidence matched to an exceptional claim (supercurrent along domain-wall chiral states)? Are there independent lines of evidence? | C-EVIDENCE 1, 2, 3 | Title, abstract, conclusion |
| P-7 | Do values exceed established limits (e.g. IcRn of a 2 µm long weak link vs Thouless energy and Nb gap)? | C-EVIDENCE 4 | Figs. 3, 5 |
| P-8 | Are quantities consistent across text and figures, and do derived numbers recompute (S from ΔB)? | C-CONSISTENCY 1, 2 | p. 5 |
| P-9 | Do figures show what text says (Fraunhofer pattern; minimum at zero field)? | C-CONSISTENCY 3 | Figs. 5, 6; p. 6 |
| P-10 | Is the result robust to processing choices (smoothing window)? | C-PROCESSING 3 | Fig. 6 |
| P-11 | Unit of replication: how many devices, cooldowns, sweeps? | C-STATISTICS 1, T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | Sec. III |
| P-12 | Is scatter in Ic(B) consistent with stated reproducibility at fixed field? | C-STATISTICS 4 | Fig. 5 |
| P-13 | Does the oscillation period agree with an area stated with its uncertainty, and are periodic and aperiodic contributions separated by field scale? | T-QUANTUM-TRANSPORT 3 | Fig. 6 |
| P-14 | Is current distribution between leads known (uniform vs filamentary)? | T-TRANSPORT 5 | Sec. IV |
| P-15 | Are Weyl nodes and their surface states in this material established experimentally, or only predicted? | CL-TOPOLOGICAL-SEMIMETALS 1, 2 | Introduction, Sec. IV |
| P-16 | Is the VSM moment shown well above the practical detection floor, with mounting, orientation, controls and remanent-field effects addressed? | T-MAGNETOMETRY 1, 4 | Fig. 2 |
| P-17 | Is disorder that could break compensation or mimic the state quantified? | CL-EXOTIC-GROUND-STATES 4 | Sec. II |
| P-18 | Is the order/domain state measured on the sample used for transport, at transport temperature? | CL-EXOTIC-GROUND-STATES 2, T-CRYSTAL-GROWTH 8 | Fig. 2 vs Figs. 3-6 |
| P-19 | Is measured composition reported against nominal; is the crystal single-grain? | T-CRYSTAL-GROWTH 5, 7 | Sec. II |
| P-20 | Does XRD establish phase purity and site order (L21 vs Hg2CuTi vs B2)? | T-XRD 1, 2 | Fig. 1 |
| P-21 | Is sample temperature at 30 mK verified (electron temperature)? | T-CRYOGENICS-THERMOMETRY 3 | Fig. 3a |
| P-22 | Lock-in settings, excitation (100 nA) relative to Ic, and frequency checks described? | T-LOW-NOISE-ELECTRONICS 6 | Sec. III |
| P-23 | For the linear fits of minima positions: residuals and uncertainties of the period? | T-MODEL-FITTING 4, 7 | Fig. 6 inset |
| P-24 | Is the perpendicular-field Ic(B) envelope compared with the Fraunhofer scale Φ0/(W L) expected for the junction area, including flux focusing by the Nb leads? | ad hoc; benchmark: Cuevas and Bergeret, PRL 99, 217002 (2007) (paper's ref 63); Tinkham, Introduction to Superconductivity (paper's ref 59; book, not opened) | Figs. 5a, 6 |
| P-25 | Is the parallel-field pattern compared quantitatively with a Fraunhofer form (zeros at nΦ0, central lobe twice the side-lobe width) and the in-plane direction stated? | ad hoc; benchmark as P-24 (unverified judgement for the book) | Fig. 5b, 6 |
| P-26 | Is the IcRn product compared with the long-junction scale (Thouless energy) for L = 2 µm? | ad hoc; benchmark: Dubos et al., PRB 63, 064502 (2001) (paper's ref 69) | Figs. 3, 5 |
| P-27 | Are field-sweep hysteresis and history (trapped vortices in Nb leads) checked, e.g. Ic(B) swept both directions? | ad hoc; benchmark: Brisbois et al., PRB 93, 054521 (2016) (paper's ref 66) | Fig. 5 |
| P-28 | Is the field step stated and fine enough to resolve the expected interference period? | ad hoc; benchmark: none needed (sampling theorem; logic) | Fig. 5 |

Dropped as plainly not applicable: T-QUANTUM-TRANSPORT 1, 2, 4, 5, 6, 7 (no conductance plateaus, WL, nonlocal, Coulomb blockade or shot noise); T-TRANSPORT 2-4, 6 (no resistivity, Hall); CL-TOPOLOGICAL-SEMIMETALS 3-7 (no magnetoresistance, quantum oscillations, Hall data); T-MAGNETOMETRY 2 (holder check is stated), 3, 5-7; CL-EXOTIC-GROUND-STATES 5-8; T-CRYSTAL-GROWTH 2-4, 6; T-XRD 3-8; T-CRYOGENICS-THERMOMETRY 1-2, 4-7; T-LOW-NOISE-ELECTRONICS 1-5, 7-8; T-MODEL-FITTING 1-3, 5-6, 8; T-REPRODUCIBILITY-ACROSS-SAMPLES 2-7; C-CONTROLS 2.

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on 40 references (identifiers printed in the paper, plus DOIs supplied by the reviewer for key references that the paper prints without one; every supplied DOI resolved to a record matching the reference). Output: 35 matches, 5 flagged. The four arXiv "year" mismatches (refs 38, 39, 40, 67) arise only because the reference text gives no year; authors and titles agree, so they are treated as matches. Ref 34 is a true mismatch (see below).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 35 Shi et al., PRB 97, 060406 (2018) | Theoretical basis: Ti2MnAl as a magnetic WSM | Intro p. 1; Sec. IV p. 5 | matches | none | high |
| 36 Noky et al., PRB 97, 220405 (2018) | Theoretical basis, with 35 | Intro; Sec. IV | matches | none | medium |
| 37 Esin et al., PRB 101, 155309 (2020) | Sole support: topological surface states and spin textures demonstrated in Ti2MnAl | Intro p. 1 | matches | none | medium |
| 38 Dar et al., arXiv:2607.15249 | Theoretical basis: domain-wall superconductivity / supercurrent | Intro p. 2; Sec. IV p. 6 | matches (no year in text) | none | high |
| 39 Hou et al., arXiv:2607.18159 | Theoretical basis: chiral edge states transfer supercurrent, anomalous Fraunhofer | Intro; Sec. IV; Fig. 7 | matches (no year in text) | none | high |
| 40-43 (Ozawa arXiv:2603.22568; Davier & Ramazashvili PRB 109, 224425; Saxena et al. Nat. Commun. 16, 10808; Liu & Balents PRL 119, 087202) | Theoretical basis: chiral states along domain walls with opposite Chern number | Intro; Sec. IV; Fig. 7 | 40, 43 match; 41, 42 not checked (no identifier printed) | none found | 43 high; 40 medium; 41, 42 low |
| 49 Opherden et al., PRB 98, 180403 (2018) | Sole support: inverted hysteresis indicates domain walls | Fig. 2 caption; Sec. II; Sec. IV | matches | none | high |
| 70 Cheong et al., npj Quantum Mater. 5, 3 (2020) | Source of a number: AFM domain size comparable to 10 nm | Sec. IV p. 5-6 | matches | none | high |
| 66 Brisbois et al., PRB 93, 054521 (2016) | Justifies excluding Nb-lead fluctuations | Sec. IV p. 5 | matches | none | medium |
| 28 Jeon et al., Nat. Mater. 20, 1358 (2021) | Justifies Nb-short argument (Ic field-independent) | Sec. IV p. 5 | matches | none | medium |
| 67 Kamphuis et al., arXiv:2609.15778 | Justifies Nb-short argument (asymmetry) | Sec. IV p. 5 | matches (no year in text) | none | low |
| 60-62 (Khaire PRB 79, 094523; Khasawneh SUST 24, 024005; Shvetsov JETP Lett. 115, 267) | Comparison: aperiodic Ic(B) in SFS junctions | Fig. 5 caption; Sec. III-IV | 60, 62 match; 61 not checked | 62: erratum doi:10.1134/s0021364022340057 | 60 medium; 61, 62 low |
| 24, 25 (Hart Nat. Phys. 10, 638; Pribiag Nat. Nanotech. 10, 593) | Method/comparison: SQUID-like Ic(B) from edge channels | Fig. 5 caption; Sec. IV | matches | none | medium |
| 63 Cuevas & Bergeret PRL 99, 217002 (2007); 59 Tinkham (book) | Basis: Fraunhofer pattern in SNS | Sec. III-IV | 63 matches; 59 not checked (book) | none | medium |
| 68, 69 (Kulik 1970; Dubos PRB 63, 064502) | Basis: no bulk supercurrent for ξ << L | Sec. IV | 69 matches; 68 not checked | none | medium |
| 72, 73 (Wang PRB 109, 235435; Wollman PRL 74, 797) | Basis: 0/π junction interpretation | Sec. IV p. 6 | 72 matches; 73 not checked | none | low |
| 64, 65 (Brandt; Brandt & Mikitik) | Justifies geometry/vortex argument | Sec. IV | matches | none | low |
| 47 Lukashev et al. J. Alloys Compd. 895, 162625 | Disorder breaks compensation | Sec. II | matches | none | low |
| 17-23 | Long-range supercurrent through topological surface states (several supports) | Sec. III-IV | 22, 23 match; others not checked | none | low |

Background, low priority (records checked where an identifier was available: 12, 26, 27, 30, 31, 33, 44, 46, 48, 52, 54-58, 64, 65 all match): refs 1-11, 13-16, 26, 27, 29-34, 44-48, 50-58, 64, 65, 71, 73. Only ref 34 does not match: the arXiv:2609.12931 record has first author "Jang" with a second author, while the paper lists "Joo Yull Rhee" alone (title agrees; misattributed authorship, background only). Ref 62 carries an erratum notice (background).

### Incomplete or placeholder citations

- None of the "[ref]" kind. Ref 4 and 3 are fine. Note: p. 6 cites Refs 28, 29 for "Nb-Mn3Ge-Nb" and then says "2 µm long Nb-CrSb-Nb junctions", a material not cited or discussed anywhere (Q-14).

### Relevant work not cited

None named: no specific source could be verified in this run as a necessary omission.
