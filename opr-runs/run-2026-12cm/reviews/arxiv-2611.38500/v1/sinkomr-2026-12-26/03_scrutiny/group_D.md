# Group D: Thermodynamic analysis

### D-01: exponent 0.5 and two rigid layers

**Claim (verbatim).** "Figs. 2c, 2d show that power laws for GITT only result for high voltages (dilute range) with exponents of 0.5 …" (p. 5)

**Internal evidence.** In Fig. 2c the fit runs through three points (1.78-1.66 V); I recompute a slope of 10 V-1, giving 1/n = 0.49 at 573 K. Fig. 2e: 0.5 over a short segment. The local slope varies continuously along each curve (about 0.9 at the lowest-Q points of 2e), so the value depends on the window. No uncertainty.

**Literature.** The group's later titania paper uses boundary exponents of 1/4 or less and bulk exponents of 1/2 or more for dilute storage [C-004].

**Alternatives.** Any dissolution Na → Na+ + e- into two sites gives Q ∝ a^(1/2) by mass action, in bulk intercalation as at an interface (the paper's own Eq. 6). An exponent of 0.5 therefore does not identify two rigid interfacial layers.

**Standard practice.** A fit over at least a decade in Q with a stated window (P-15).

**Strongest reading.** The highest-voltage points are consistent with 1/n ≈ 0.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 2e, Eq. 6, p. 5 ("Clear evidence of a job-sharing storage is provided by the thermodynamic analysis"); C-004
- **Would settle it:** capacity scaling with measured interface area at fixed voltage.
- **Summary:** A three-point slope of 0.5 is compatible with, but does not single out, interfacial storage.

### D-02: power law well fulfilled under current

**Claim (verbatim).** "the reason why the power law is practically well fulfilled for measurements under current (see Fig. S4-4)" (p. 5)

**Internal evidence.** Fig. S4-4a gives 1/n = 0.54, 0.50, 0.30 and 0.20 at 1, 10, 20 and 50 mA. A thermodynamic exponent cannot depend on current; 0.20 is below the model's 0.25-0.5 range. The caption itself requires current dependence of the overvoltage to be small; the data show it is not.

**Literature.** Not needed.

**Alternatives.** Ohmic and polarisation overvoltage reshape V(Q).

**Standard practice.** Rate independence shown (P-15).

**Strongest reading.** At 1-10 mA the initial slopes are near 0.5, which is what the sentence needs; the caption itself restricts the reading to currents where the overvoltage matters little. The 20 and 50 mA slopes show where that fails.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4-4
- **Would settle it:** extrapolation of the exponent to zero current with IR correction.
- **Summary:** Slopes are near 0.5 only at 1-10 mA; they fall to 0.30 and 0.20 at higher current.

### D-03: γ agrees with measured capacities

**Claim (verbatim).** "in all cases, the 𝛾 values are in approximate agreement with the measured capacities (Table S2-1)" (p. 5)

**Internal evidence.** I recompute γ from the slopes: 1.76, about 0.64 and 7.3 g/(A s), matching the figures (the SI's "−γ/(kT/e)" slope is a typo for −γkT/e). The fit windows end at 0.5-7 mAh/g, 1-4% of the capacities. Table S2-1 capacities (14, 22, 53 (A s)/g) equal the curve ends in mAh/g divided by 3.6 (54, 77, 189); multiplied by 3.6 they should be about 190, 280 and 680. The listed GITT compositions match the curve ends, so the column is mis-converted. γ-derived compositions (NaC18, 35, 8) differ from them by 2.5, 1.25 and 1.5 times.

**Literature.** γ formula from ref. 10, not opened.

**Alternatives.** ε = 10 and the separation s are assumed; thickness scales linearly with ε.

**Standard practice.** Propagate ε, s and fit-window uncertainty (P-11).

**Strongest reading.** γ-derived and end-point compositions agree within a factor of 2.5 under assumed parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S2-1, Figs. 2d, f, h
- **Would settle it:** a corrected table with stated s and uncertainties.
- **Summary:** Rough agreement only, and the capacity column is off by about 13.

### D-04: platelet thicknesses consistent with GITT values

**Claim (verbatim).** "such 𝛾 values are consistent with average plate thicknesses of 36 and 15 carbon layers … comparable with values derived by GITT (NaC45 and NaC12)." (p. 5)

**Internal evidence.** Every thickness-composition pair in Table S2-1 obeys x = N/2 (36→NaC18, 70→35, 15→8, 90→45, 56→28, 24→12). With two faces, this is one Na per carbon atom on each face, about 38 Na per nm². That is about six times the areal density of a single-face NaC6 layer and over four times that of a close-packed Na metal monolayer (about 8 per nm², hard-sphere radius 0.19 nm). At one Na per six face carbons, x = 3N: NaC12 needs platelets of about 4 layers and NaC45 about 15, not 24 and 90. The graphite side would also need 6 C/m² (about 600 µC/cm²) of charge.

**Literature.** Even hard carbon's best is NaC4.7 per carbon in the whole solid, using pore filling [C-002].

**Alternatives.** Much thinner sheets than assumed, or storage that is not a single interfacial layer (intercalation, plating).

**Standard practice.** Check areal density against packing limits (P-9).

**Strongest reading.** γ gives a length scale of 5-24 nm under the model; that length does not yield the stated compositions physically.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S2-1, Fig. S2-1
- **Would settle it:** measured interface area per gram of graphite, and the areal charge it implies.
- **Summary:** The stated compositions require one Na per carbon on each platelet face, which is not physical.

### D-05: the same analysis works at 25 °C

**Claim (verbatim).** "succeeds equally well with a power of 0.5 and 𝛾 values comparable to 300 °C" (p. 8)

**Internal evidence.** Fig. 2g is labelled 1/n = 0.30 (my recomputation: about 0.31), while Fig. 2h then uses n = 2. γ = 7.4 at 25 °C against 1.7 and 0.7 at 300 °C: ratios 4.4 and 10.6, where the invoked 1/T dependence gives 1.9.

**Literature.** Not needed.

**Alternatives.** Different microstructure or coating.

**Standard practice.** Use the fitted exponent (P-2).

**Strongest reading.** At 25 °C an initial linear region in F can be drawn with n = 2 imposed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2g, 2h, 2d, 2f
- **Would settle it:** replicate 25 °C fits with exponent left free.
- **Summary:** The paper's own panel shows 0.30, not 0.5, and γ differs far more than temperature explains.

### D-06: the model fully explains total charge and OCV

**Claim (verbatim).** "A percolation of graphite platelets of less than 50 nm thickness … fully explains the total charge as well as its dependence on OCV." (p. 8)

**Internal evidence.** The linear fits cover a few per cent of the charge; F(Q) then flattens and rises. At one NaC6-like layer per face, NaC12 needs platelets of about 4 layers (1.3 nm) on average, not the 15-90 layers of Table S2-1; a 50 nm platelet (about 150 layers) would give about NaC450, 5 mAh/g. "Less than 50 nm" is only an upper bound, and no thickness distribution or interface area is given.

**Literature.** Not needed.

**Alternatives.** As B-01 and C-01.

**Standard practice.** Fit the whole curve with a quantitative model (P-9).

**Strongest reading.** The low-charge part of V(Q) is compatible with an interfacial model. The paper attributes the later flattening to attraction and charge transfer (p. 5, SI 1), but only qualitatively, with the analysis deferred (SI 1c). The total charge could be interfacial only if the sheets were mostly a few layers thick.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2d, f, h; Table S2-1
- **Would settle it:** a model curve over the full range using measured interface area.
- **Summary:** The fits cover a few per cent of the charge, and the full capacity would need sheets only a few layers thick, which is not shown.

### D-07: tendency to underpotential deposition

**Claim (verbatim).** "At high storage, a tendency to under potential deposition is concluded." (abstract)

**Internal evidence.** The evidence is the flattening and rise of F = E + 2(kT/e) ln Q. At E = 0 this is simply 2(kT/e) ln Q. With E = 0 I get 0.39 V at 54 mAh/g, 0.52 V at 189 and 0.22 V at 77: exactly the curve ends of Figs. 2d, f, h. The rising branch therefore carries no information on interaction or neutralisation. Underpotential deposition means deposition positive of the Na potential; the large charge here sits at 0 V. SI 1c defers the analysis to "a following paper"; SI 1b is qualitative.

**Literature.** None needed.

**Alternatives.** Ordinary Na deposition at unit activity explains a 0 V plateau.

**Standard practice.** Evidence of a distinct feature at E > 0, or spectroscopy of neutral Na (P-13).

**Strongest reading.** At high charge the electrode is at the Na metal potential; the paper itself words this as a "tendency to plating" (p. 5), which the data cannot separate from plating itself.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 2d, f, h; SI part 1
- **Would settle it:** stripping features above 0 V, or operando 23Na NMR distinguishing quasi-metallic from ionic Na.
- **Summary:** The F(Q) upturn is the ln Q term at zero voltage, not evidence of underpotential deposition.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04, D-05, D-06
- Registry changes made in this phase: none
