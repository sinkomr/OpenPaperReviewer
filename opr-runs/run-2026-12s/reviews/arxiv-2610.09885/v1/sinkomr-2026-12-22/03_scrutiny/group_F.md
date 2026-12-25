# Scrutiny, group F: Macrospin simulations

### F-01: Simulations confirm mechanism

**Claim (verbatim).** "Macrospin simulations confirm the self-induced switching mechanism in the bilayer." (Abstract)

**Internal evidence.** χDL is set to zero on CMG and to 30×10⁻⁶ Oe cm²/A on MnGa. Given that input, both layers reverse.

**Literature.** Coupled LLG models of this type are standard [C-011].

**Alternatives.** Any torque source acting on MnGa gives the same simulated result.

**Standard practice.** A model is a consistency check; confirmation needs a measurement that could have failed (P-11).

**Strongest reading.** If a damping-like torque acts on MnGa only, strong antiparallel coupling lets both layers reverse together. An independent integration of the same equations for this review reproduces that.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9, Table 1, Fig. 4
- **Would settle it:** Present the simulations as illustration, and isolate the source experimentally.
- **Summary:** The model puts the torque on MnGa by hand, so it cannot confirm where the torque comes from.

### F-02: Torque acts only on MnGa

**Claim (verbatim).** "Based on experimental observations, the SOT acts exclusively on the MnGa layer, while the CMG layer serves as the spin current source." (p. 9)

**Internal evidence.** No layer-resolved torque measurement is reported.

**Literature.** Co2MnGa layers carry self-induced torque [C-001]; effective-field measurements cannot by themselves assign the torque to a sublattice [C-011].

**Alternatives.** Torques on both layers.

**Standard practice.** A layer-resolved probe, or a sensitivity run with torque on CMG.

**Strongest reading.** It is a modelling assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9; C-001; C-011
- **Would settle it:** Call it an assumption and test it by varying the torque on CMG.
- **Summary:** No measurement shows the torque acts only on MnGa.

### F-03: Damping-like torque input

**Claim (verbatim).** "The DL torque efficiency (χDL) is finite only in the MnGa layer, while the FL torque efficiency (χFL) is negligible and thus set to zero." (S8, p. 24; Table 1)

**Internal evidence.** Putting 30×10⁻⁶ Oe cm²/A on MnGa (450 emu/cm³, 3 nm) means a spin torque of θ = (2e/ħ)·Ms·t·χ = 1.22. If the measured field instead refers to the net moment (which reproduces about 0.22), the field on MnGa alone is about 0.22/1.22 of the input, near 5–6×10⁻⁶ Oe cm²/A. Either θSH = 0.24 or this input is inconsistent.

**Literature.** See [C-011].

**Alternatives.** The harmonic value could be a field on MnGa, in which case θSH = 0.24 is wrong.

**Standard practice.** Use one consistent definition (P-20).

**Strongest reading.** The input equals the measured bilayer value, with the FL term neglected. The text draws only qualitative results from the model (pp. 10–11), which survive a changed input; the effect on θSH is counted under E-04.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Eq. (2), p. 9
- **Would settle it:** Recompute either θSH or the simulation with one convention.
- **Summary:** Applying the bilayer-measured χ to MnGa alone implies θSH ≈ 1.2, about five times the reported 0.24.

### F-04: Layers stay antiparallel

**Claim (verbatim).** "The strong AFM exchange coupling ensures that their magnetizations remain antiparallel throughout the entire switching process." (p. 10; Fig. 4)

**Internal evidence.** Antiparallel moments would give trajectories that are point reflections and mz(CMG) = −mz(MnGa). In Fig. 4(a) the CMG trajectory covers the whole sphere; in Fig. 4(b) MnGa stays mostly in the lower hemisphere. In the Fig. 4(d) inset both curves are negative together at several times, for example near 0.05 ns. Integrating Eqs. (3)–(5) with Table 1 for this review gives departures from antiparallel of about 16–19° just above threshold and about 80° at 1.5×10¹² A/m².

**Literature.** Not needed.

**Alternatives.** None: it follows from the paper's own curves.

**Standard practice.** Plot the angle between the two moments.

**Strongest reading.** The layers end antiparallel, and are non-collinear in transit. Dropping the sentence leaves the reversal sequence and end states (pp. 10–11, Fig. 4) standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b,d)
- **Would settle it:** Plot the angle between the moments against time.
- **Summary:** The plotted CMG and MnGa trajectories are far from antiparallel during reversal.

### F-05: Coupled MnGa switches faster

**Claim (verbatim).** "the coupled MnGa exhibits a faster magnetization switching time than the decoupled MnGa, reflecting high-frequency spin dynamics." (p. 10; Fig. 4(d,e))

**Internal evidence.** No switching-time definition or J is given; the coupled case needs a larger J (Fig. 4f).

**Literature.** Not needed.

**Alternatives.** A larger drive alone switches faster.

**Standard practice.** Compare at stated equal J or equal overdrive.

**Strongest reading.** The plotted coupled trace first crosses mz = 0 earlier.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d,e)
- **Would settle it:** State J and a switching-time criterion for both.
- **Summary:** The current densities of the two time traces are not stated, so the times cannot be compared.

### F-06: Coupled layers need more current

**Check.** An independent integration gives the same ordering, with a ratio near 1.7 against about 1.8 in Fig. 4(f).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(f)
- **Summary:** An independent integration gives the same ordering, with a ratio near 1.7 against about 1.8 in Fig. 4(f).

### F-07: Agreement with experiment

**Claim (verbatim).** "This results in a higher effective energy barrier and therefore a larger required switching current density, in good agreement with experimental observations." (p. 11)

**Internal evidence.** Fig. 4(f) reads ±11×10¹² and ±6×10¹² A/m², that is 1.1×10⁹ and 6×10⁸ A/cm², against 3.5×10⁷ and 2.4×10⁷ A/cm² measured: factors of about 31 and 25. The simulation uses 4 kOe, while loops are shown at up to 2 kOe.

**Literature.** Macrospin thresholds usually exceed measured ones because of domain nucleation; this is recalled and was not checked.

**Alternatives.** The axis may be mislabelled by ten (F-08), leaving factors near 3.

**Standard practice.** State both values and the size of the gap.

**Strongest reading.** Model and experiment agree that coupling raises the threshold, which is the agreement the sentence on p. 11 names; a caveat on magnitude is enough.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(f); paper: p. 7
- **Would settle it:** Quote simulated and measured thresholds side by side at matched Hx.
- **Summary:** Only the ordering agrees; the plotted magnitudes exceed experiment by 25 to 30 times.

### F-08: Simulated switching thresholds

**Claim (verbatim).** "Magnetization switching curves of coupled and decoupled layers under +4000 Oe." (Fig. 4(f) caption, p. 11)

**Internal evidence.** Macrospin estimate for the decoupled layer: HDL,c ≈ HK/2 − Hx/√2 = 5000 − 2830 = 2170 Oe (a standard approximate formula, recalled), so J = 2170/30×10⁻⁶ = 7.2×10⁷ A/cm² = 7.2×10¹¹ A/m². Numerical integration of Eqs. (3)–(5) with Table 1 for this review (fourth-order Runge–Kutta, 0.2 ps step, start from equilibrium at 4 kOe, 3 ns current, 2 ns relaxation) gives thresholds between 0.6 and 0.7×10¹² A/m² (decoupled) and 1.0 and 1.2×10¹² A/m² (coupled). Fig. 4(f) shows about 6×10¹² and 11×10¹². The ratio matches; the scale differs by about ten.

**Literature.** Not needed.

**Alternatives.** An axis-label error (10¹² for 10¹¹), or parameters or units in the code that differ from Table 1.

**Standard practice.** Share the code and parameter file (P-2).

**Strongest reading.** Table 1 implies thresholds near 0.65×10¹² and 1.1×10¹² A/m². The one conclusion the text draws from Fig. 4(f), a higher coupled threshold (pp. 10–11), is reproduced.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, Eqs. (3)-(5), Fig. 4(f)
- **Would settle it:** Release the simulation script, or correct the axis.
- **Summary:** The stated parameters give thresholds about ten times below the plotted axis.

### F-09: MnGa first, then CMG

**Claim (verbatim).** "The SOT generated by CMG switches the MnGa layer, which in turn triggers the reversal of the CMG layer via strong antiferromagnetic exchange coupling." (Abstract; Conclusion)

**Internal evidence.** No time- or element-resolved measurement is reported; the text on p. 7 says "we propose". In Fig. 4(d) MnGa falls first by some picoseconds while CMG begins to move at once.

**Literature.** Coupled LLG models can describe such reversal [C-011].

**Alternatives.** Simultaneous reversal of the coupled system, or torques on both layers.

**Standard practice.** A layer-resolved measurement, or a model test with torque on each layer.

**Strongest reading.** A proposed picture, consistent with the model: torque on MnGa, with CMG following through exchange.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d); paper: p. 7
- **Would settle it:** Present it as a proposal in the abstract and conclusion.
- **Summary:** The sequence is not measured; it follows from the model assumption that only MnGa is torqued.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
