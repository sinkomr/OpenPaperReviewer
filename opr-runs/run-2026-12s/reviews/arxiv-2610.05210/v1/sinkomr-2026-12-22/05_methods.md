# Methods deep-dive

## Topic 1: Sample preparation and surfaces

**What the paper does.** Step-wise e-beam deposition on hot Ge and SiGe in UHV (Sec. II C); different wet cleans for the two substrates (Sec. II B); nominal 30–40 nm of metal; one V pair grown continuously at 365 °C (Table I).

**What standard practice requires.** A comparison between substrates should hold the surface preparation and recipe fixed. V, Nb and Ta are prone to oxidation during metal–Ge reaction [C-005].

**Assessment.** Gap. The step-wise recipe is clearly stated and matched for Ta. The cleans differ, no vacuum desorption step is described, V is not matched, Nb differs in increment count and cap, and wafer identity is not given.

**Claims affected.** C-02, D-01, B-17, B-19.

**What would close it.** Same clean (or in-situ clean) on both substrates, step-wise V on SiGe, and a wafer list.

## Topic 2: STEM-EDX

**What the paper does.** One FIB lamella per imaged sample, exposed to air; compositions from EDX with stated uncertainties of about 10% (transition metals, Ge) and under 2% (others) (Sec. II E); Ta quantified from Ta-M and Ge-K lines (Sec. III A).

**What standard practice requires.** A stated quantification method and a reference check; independent composition for absolute values, as ref. [50] found EDS low by about 20 points [C-001].

**Assessment.** Sound for showing where the metal is: the profiles clearly separate reacted and unreacted layers, and the paper flags compositions as needing verification and states the Ta line-overlap issue. Gap for absolute values: integrating the profiles gives much less metal than nominal in the reacted Ge samples (A-05), and barrier Si differs by a factor of about two between samples (A-02). The same images show that the V/SiGe barrier is not 55 nm (A-01). The metal films carry 5–15 at.% O, not discussed; lamella surface oxidation could contribute.

**Claims affected.** A-01, A-02, A-04, A-05, B-02, B-03, B-07, B-13, C-04.

**What would close it.** RBS on one film per metal; wafer identity; SIMS or XPS depth profile for oxygen.

## Topic 3: Transport

**What the paper does.** Four-terminal in-line lock-in measurements on unpatterned films to 20 mK; Tc and Bc at 0.1 RN; maps of R against field and set temperature (Figs. 2a,c, 3a,c).

**What standard practice requires.** A stated RN definition, sample thermometry and absolute resistances.

**Assessment.** Largely sound. Values read back from the colour maps agree with Table I for Ta–Ge, Nb–Ge and Nb/SiGe. Gaps: 0.31 T at 0.8 K is below the plotted range (C-07); the continuous-V fields are not shown (B-18); RN is not defined although R has not saturated at the top of Fig. 3c; the maps use set temperature; no resistivity is reported; in-plane fields up to 5.5 T are described but no in-plane data appear; the Fig. 1 axis is labelled "RN[-]" for R/RN; V/Ge Bc is "Not measurable" without explanation.

**Claims affected.** C-07, B-18, C-10.

**What would close it.** R(T) and R(B) line cuts with resistance in ohms, and the missing rows.

## Topic 4: Controls and alternatives

**What the paper does.** Bulk Ge wafers processed in parallel as a metal–Ge reference; two measurement positions on V/Ge.

**What standard practice requires.** A test that separates the alloy barrier from the interface and a test that separates residual-metal superconductivity from the reacted layer.

**Assessment.** The Ge reference is a good design and lets reaction depth be compared directly. It does not isolate the alloy from surface oxide (D-01). The residual-film reading is inferential (C-14), and the paper words it as a suggestion.

**Claims affected.** C-02, D-01, D-02, C-04, C-08, C-11.

**What would close it.** Interface-matched controls; a metal-thickness series; removal of the unreacted metal.

## Topic 5: Sampling, uncertainty and consistency

**What the paper does.** One specimen per condition (number of growths not stated); Tc and Bc without uncertainties.

**What standard practice requires.** Stated number of growths and uncertainties on headline values.

**Assessment.** Gap, but minor for the conclusions: differences between Ge and SiGe in reaction depth are far larger than plausible sample-to-sample scatter. Table I and the text otherwise agree; the Table I caption's description of continuous annealing differs from Sec. II C.

**Claims affected.** B-04, E-04.

**What would close it.** Repeat growths and stated uncertainties.

## Topic 6: Availability

**What the paper does.** States that scripts, raw transport and TEM data are on Zenodo [71].

**What standard practice requires.** A DOI or URL.

**Assessment.** Gap: no identifier is printed.

**Claims affected.** E-06.

**What would close it.** The DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data identifier | departs | E-06; Topic 6 |
| P-2 | Code and analysis | not enough detail to tell | E-06 |
| P-3 | Uncertainties stated | departs | A-04; Topic 5 |
| P-4 | Propagation to derived values | departs | B-03, B-07 |
| P-5 | Calibrations described | departs | A-04, A-05; Topic 3 |
| P-6 | Matched comparison | departs | C-02, D-01 |
| P-7 | Alternatives tested | departs | D-01, C-04, C-08 |
| P-8 | Processing described | not enough detail to tell | C-10; Topic 3 |
| P-9 | Criterion dependence | not enough detail to tell | Topic 3 |
| P-10 | Evidence in proportion | complies | headline claims |
| P-11 | Conclusions match results | complies | E-04, E-05 (B-19, E-03 narrowed) |
| P-12 | Values beyond limits | complies | no value exceeds a known limit |
| P-13 | Consistency of samples | departs | A-01, C-02 |
| P-14 | Recomputable numbers | departs | A-05, D-09 |
| P-15 | Figures show what text says | departs | C-07, A-01 |
| P-16 | Separate panels, separate data | complies | no repeated traces or images seen |
| P-17 | Number of samples | departs | Topic 5 |
| P-18 | Scatter against noise | complies | Figs. 1a, 1c noise is consistent with lock-in data |
| P-19 | Unshown results | departs | B-18, D-10 |
| P-20 | EDX cross-check | departs | A-05, B-07 |
| P-21 | Oxygen and Tc | departs | C-04, C-11 |
| P-22 | Phase identification | departs | B-03, C-08 |
| P-23 | Transport details | departs | Topic 3 |
| P-24 | Depth resolution | departs | C-01 |

## Effect on verdicts

No verdict changed.
