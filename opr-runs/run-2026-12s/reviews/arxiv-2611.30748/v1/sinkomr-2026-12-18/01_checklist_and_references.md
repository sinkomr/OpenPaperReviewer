# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven in `references/checklists/INDEX.md` apply (empirical paper, reported measured and derived quantities, processed data in Fig. 1f). No user concerns (standard review, no concerns). Dropped core item: C-CONTROLS item 2 (randomisation and blinding) does not apply to a hardware demonstration of device physics.

Techniques the paper uses: CVD growth of lateral heterostructures; HAADF-STEM and SAED; KPFM; two-terminal and three-terminal current-source I–V in ambient (probe station, Linkam stage); fit of an empirical avalanche multiplication law (Fig. 1f); scanning photocurrent mapping; pulsed-gate latching measurements; laser illumination. Ad hoc items were written for: the avalanche-multiplication fit, thyristor identification, KPFM-derived field, space-charge-limited conduction, and light-triggered switching. None were written for growth or STEM, whose claims here are routine.

| Id | Question | Source | Where in the paper |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1–4 available, and does the paper say where? | C-AVAILABILITY 1 | p. 12 (statement only: "Supplementary files available online") |
| P-2 | Is the analysis (the M extraction and fit in Fig. 1f, V_BO/V_H/ΔV definitions, slew-rate handling) described well enough to repeat? | C-AVAILABILITY 2 | Fig. 1f, Fig. 2d–g, Methods p. 12 |
| P-3 | Does each headline quantity (V_BO, ΔV, n, E_critical, thickness, optical reduction) carry an uncertainty and a stated way of getting it? | C-UNCERTAINTY 1 | Abstract, p. 4–5, Fig. 1d, 1f, 4c |
| P-4 | Are uncertainties carried into E_critical = V_BO/W and into n? | C-UNCERTAINTY 2 | p. 5 |
| P-5 | Are calibrations described (temperature of the Linkam stage vs the channel, laser power at the device, SMU accuracy at nA, KPFM)? | C-UNCERTAINTY 3 | Methods p. 12, Fig. 3, Fig. 4 |
| P-6 | Is there a control in which the effect should be absent (single-junction diode, two-junction device, undoped/uniform channel, different material pair) and shown to be absent? | C-CONTROLS 1 | Abstract sentence 3, p. 3 |
| P-7 | For each headline interpretation (avalanche trigger, regenerative feedback, photocarrier triggering, thermal-carrier triggering) is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | p. 4–9 |
| P-8 | Is every step from raw sweeps to the plotted/quoted numbers described (current-source sweeps, "M", fits, box-plot statistics)? | C-PROCESSING 1 | Fig. 1f, Fig. 2 |
| P-9 | Are the raw data for the headline results shown (all sweeps for the device in Fig. 1d, repeated sweeps)? | C-PROCESSING 2 | Fig. 1d, 2 |
| P-10 | Does the n = 32 result survive different fitting windows and definitions of M? | C-PROCESSING 3 | Fig. 1f |
| P-11 | Is the evidence for tier-3 claims (n = 32, E_critical, ESD protection) stronger than that for routine claims? | C-EVIDENCE 1 | Abstract, p. 2, p. 5 |
| P-12 | Does more than one independent measurement support each headline claim (avalanche, thyristor action, optical triggering)? | C-EVIDENCE 2 | p. 4–9 |
| P-13 | Does each sentence of the abstract and conclusion trace to a figure with the same scope? | C-EVIDENCE 3 | Abstract, Conclusion p. 10–11 |
| P-14 | Is any quoted value beyond an established limit or best-reported value (n = 32; V_BO = 183 V; field vs. SiO2 breakdown; blocking voltage per length) and is it accounted for? | C-EVIDENCE 4 | p. 4–5, Fig. 1 |
| P-15 | Are the same devices and values used in abstract, text, captions and conclusion and the arXiv listing (183 V, 175 V, V_H, n, 70 %, 1.2 nm)? | C-CONSISTENCY 1 | Abstract, p. 4–10 |
| P-16 | Can the quoted numbers be recomputed (E = V/W, % reduction, n from Fig. 1f, dI/dt from sweep settings)? | C-CONSISTENCY 2 | p. 5, 9; Fig. 1f, 2f–g |
| P-17 | Do figures show what the text says, with labelled axes and units (Fig. 1g inset axis, Fig. 3c, Fig. 4 spot size)? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-18 | Are separate panels separate data (Fig. 1d vs 1g vs 2d; Fig. 2e vs 3e)? | C-CONSISTENCY 4 | Figs. 1, 2, 3 |
| P-19 | Is the number of independent devices stated for each result, and the unit of replication (device, flake, growth)? | C-STATISTICS 1 | Fig. 2d–g, 3e, 4c |
| P-20 | Are effect sizes given with their uncertainties, and conclusions worded to match (a 70 % reduction at one power; scatter vs trend)? | C-STATISTICS 2 | p. 9, Fig. 3e, 4c |
| P-21 | Are the choices of the "representative" device and any excluded devices disclosed? | C-STATISTICS 3 | Fig. 1d vs 2d |
| P-22 | Is the scatter consistent with the measurement (V_BO ranges 45–86 V at CG = 0 V)? | C-STATISTICS 4 | Fig. 2d, 2e |
| P-23 | Avalanche-multiplication fit: is M defined from a baseline (M = I/I_sat or photocurrent ratio), is the fit window a sensible fraction of the voltage range, and is n compared with the range for known materials (about 2–6 in Ge, Si, GaAs) and for 2D FETs? Benchmark: Miller, Phys. Rev. 99, 1234 (1955) [C-ref 41], and the paper's ref. 36 (opened). | ad hoc | Fig. 1f |
| P-24 | Thyristor identification: is regenerative p-n-p-n action shown (α_pnp + α_npn → 1) with controls that separate it from thermal S-type negative differential resistance, filament formation or trap-related switching (pulsed I–V, power and self-heating bounds, junction-by-junction measurement, current-gain data)? Benchmarks: Moll et al., Proc. IRE 44, 1174 (1956) [doi:10.1109/jrproc.1956.275172]; Ridley, Proc. Phys. Soc. 82, 954 (1963) [doi:10.1088/0370-1328/82/6/315]. | ad hoc | p. 4–7, Fig. 1d, 2 |
| P-25 | Avalanche signature: beyond a positive temperature coefficient, is multiplication shown as a function of bias on an isolated junction (photocurrent gain M(V), noise, electroluminescence), and is the V_BO temperature coefficient compared in size with that of established avalanche junctions? Benchmark: Sze and Gibbons, Appl. Phys. Lett. 8, 111 (1966) [doi:10.1063/1.1754511]. | ad hoc | Fig. 1e, 1g |
| P-26 | KPFM-derived width and field: KPFM gives a surface potential in equilibrium; is a depletion width at breakdown bias derived with a model, with the tip-resolution limit stated, and is a peak field (not V/W) used? Benchmark: Melitz et al., Surf. Sci. Rep. 66, 1 (2011) [doi:10.1016/j.surfrep.2010.10.001]. | ad hoc | p. 3, 5 |
| P-27 | Space-charge-limited conduction claim: does the reported I–V follow the SCLC form (J ∝ V² trap-free; steeper power law with traps), not an ohmic line? Benchmark: Lampert, Phys. Rev. 103, 1648 (1956) [doi:10.1103/physrev.103.1648]. | ad hoc | p. 7, Fig. 3c |
| P-28 | Light-triggered switching: is photothermal heating separated from photocarrier effects (power and wavelength dependence, spot size, absorbed power), and is the spot size consistent between the Methods and the figure? Benchmark: Ridley 1963 (as for P-24). | ad hoc | p. 9–10, Fig. 4 |

Ad hoc items with benchmarks that were not opened in this run (APS, IOP, Elsevier and IEEE pages were not reachable) stay on the list as unverified judgement unless Phase 7 opens them.

## Part B: Reference triage

Record check ran `verify_citations.py` on all 43 references that have, or were matched to, a DOI or an arXiv identifier (Crossref and arXiv records; DOIs for refs. 1–3, 5–16, 18, 22–29, 31–33, 36–39, 41–45 were found by Crossref bibliographic search and then confirmed by the script against the reference text; refs. 2, 6 and 9 needed a second attempt with the right DOI). Result: 42 match, 1 mismatch. Ref. 10: cited as 2024, the record shows online 2023 (the print volume is 2024); cosmetic. Ref. 34: the title differs from the current arXiv listing (the paper gives the v1 title, the listing now shows the v3 title); the v1 title matches the paper. Refs. 17, 19 and 35 (books) have no DOI check except 35 (matches); refs. 17 and 19 are marked not checked. No correction, expression of concern or retraction was reported by the script for any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 36 Verma et al., npj 2D Mater. Appl. 2025 | basis of a method (the empirical M law) and source of the claim that high n reflects reduced screening | p. 5 (twice: "empirical model36", "quantum confinement ... 36,37") | matches | none found | high |
| 38 Baliga, IEEE TED 1981 | sole support for the SCLC attribution | p. 7 | matches | none found | high |
| 34 Vandoolaeghe et al., arXiv 2025 | sole support for "built-in potentials ... critical for achieving thyristor functionality" | p. 3 | matches (v1 title) | none found | high |
| 37 Rosati et al., Nano Lett. 2025 | one of two supports for "quantum confinement at the 1D interface" explaining high n | p. 5 | matches | none found | medium |
| 35 Ramshaw, Power Electronics (1973) | theoretical basis for the thyristor J2 picture | p. 3 | matches (book) | none found | medium |
| 33 Sahoo et al., Nature 2018 | basis of the growth method | p. 2 | matches | none found | medium |
| 22 Sawano, 28 Hur, 29 Xie, 26 Agamy | context for conventional thyristors (organic, GaAs, SiC) | p. 1–2 | match | none | low |
| 39–45 (Miller 1957, Sze & Gibbons, Miller 1955, Logan, van Opdorp, Li, Kim ACS Nano 2022) | listed as a comparison/benchmark set; not cited in the text | list only | match (title of 42 not in the text, compared by hand) | none | low (not cited; see below) |
| 1–16, 18, 20, 21, 23–25, 27, 30–32 | background (2D electronics, ESD, thyristor applications) | p. 1–2 | all match except ref. 10 (year, cosmetic) | none | low |
| 17 Amerasekera & Duvvury, 19 Blicher | background books | p. 1–2 | not checked (no identifier) | not checked | low |

Incomplete or placeholder citations in the text:
- References 39–45 are in the list but are not cited anywhere in the text. The sentence that would cite them, "A comparison of different material-based thyristor's performance metrics shows excellent forward blocking voltage with efficient avalanche mechanism at sub-nm regime" (p. 9), has no table or figure behind it in the PDF.
- p. 5: "avalanche breakdown at the reverse-biased J2 (n1–p2) junction (Fig. 2c)": Fig. 2c is the pulsed-gate latching panel; this cross-reference is wrong.
- Fig. 1c caption calls the cathode "(C)" while the panel and text use K; Fig. 2b labels the leftmost domain n2, the rightmost p1, opposite to the layout in Fig. 1c (reading order only, not a physics error).

Relevant uncited work, only where a specific source can be named:
- Moll, Tanenbaum, Goldey, Holonyak, "P-N-P-N Transistor Switches", Proc. IRE 44, 1174 (1956), doi:10.1109/jrproc.1956.275172: the two-transistor regenerative-switching analysis that defines when a p-n-p-n structure latches. A reader would expect it, or an equivalent, because the paper's whole thyristor argument is that picture; it quantifies the condition (current-gain sum approaching unity) that the paper never evaluates.
- Ridley, "Specific Negative Resistance in Solids", Proc. Phys. Soc. 82, 954 (1963), doi:10.1088/0370-1328/82/6/315: the classification of S-type (current-controlled) negative resistance, including thermally driven filamentary switching, the main ordinary alternative to a regenerative avalanche trigger.
Both go through verification in Phase 7 like any other citation.
