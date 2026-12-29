# Group D: Scaling, temperature dependence and transport mechanism

### D-01: RN scales inversely with area

**Claim (verbatim).** "Fig. 4 (b) shows that the JJ RN at 300 K and 18 mK scales inversely with the junction area consistent with tunneling through the barrier." (p.6; Fig. 4(a,b))

**Internal evidence.** Log-log slopes −1.03 and −1.08. Table S1 RN×A = 18.3, 14.6, 15.7, 17.0, 17.0 kΩ·µm² (mean 16.5). Fig. 4(b)'s 18 mK points read about 940, 670, 310, 177 Ω (±5 %) against 1164, 800, 337, 216 Ω in the table, an unexplained mismatch.

**Literature.** No source needed.

**Alternatives.** Uniform leakage through distributed defects also scales with area, so this does not single out direct tunnelling.

**Standard practice.** One chip, one junction per size.

**Strongest reading.** RN falls close to 1/A for the junctions measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), Table S1
- **Summary:** Both datasets give near 1/A scaling despite differing values.

### D-02: Resistance–area product on cooling

**Claim (verbatim).** "The average resistance–area product RA increases 4.74× from approximately 3.3 kΩ.µm2 at 300 K to 15.7 kΩ.µm2 at 18 mK." (p.6)

**Internal evidence.** 15.7/3.3 = 4.76. But Table S1 gives a mean RA of 16.5 kΩ·µm², and the 18 mK points of Fig. 4(b) give about 14.5 kΩ·µm².

**Literature.** No source needed.

**Alternatives.** Different device sets for figure and table would explain it; none is stated.

**Standard practice.** A single dataset and a scatter estimate.

**Strongest reading.** RA rises roughly four- to fivefold on cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), Table S1
- **Would settle it:** Give the device list and values behind the average.
- **Summary:** The factor is about right; figure, table and text give different values.

### D-03: RA exponential in barrier thickness over three decades

**Claim (verbatim).** "the resistance–area product increases exponentially over three orders of magnitude with AlN barrier thickness t with a dependence RA(t) = RA(0) × exp(t/λR )." (p.6; Fig. 4(c); intro (current varies with thickness))

**Internal evidence.** Measured points run from about 0.8 (3 nm) to 500 kΩ·µm² (10 nm), 2.8 decades; the trend is clear. Error bars are drawn, but their meaning, the temperature, the device count and how the 3, 4, 6, 7 nm barriers were grown and verified are not given. The 5 nm point (≈2.6) is 5–6 times below the 18 mK value (14.5–16.5) and near the 300 K one (3.3). A point drawn as data at t = 0 equals the extrapolated intercept; no zero-thickness sample is described. The 10 nm devices of Fig. S6(b) read about 10 MΩ at 5 µm (RA ≈ 2e5 kΩ·µm²), not 500 (D-08).

**Literature.** No source needed.

**Alternatives.** Room-temperature values include a strongly temperature-dependent parallel channel (D-06), so the slope need not be that of tunnelling.

**Standard practice.** Sample list, temperature and error definition are basic to a thickness series.

**Strongest reading.** RA increases strongly with nominal AlN thickness in an unspecified measurement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c), Table S1, Fig. S6(b)
- **Would settle it:** State samples, temperature and error bars; remove or explain the t = 0 point.
- **Summary:** The trend stands; its conditions are unstated and it conflicts with other data.

### D-04: Thickness dependence corroborates barrier-mediated tunnelling

**Claim (verbatim).** "This corroborates barrier-mediated tunneling in the epitaxial NbN/AlN/NbN junctions." (p.6)

**Internal evidence.** λR = 1.09 nm means 2κ = 0.92 nm⁻¹ (the caption's 0.921). For a WKB barrier φ = (ħκ)²/2m*, with an assumed m* = 0.3 m0, φ ≈ 0.03 eV, very small for AlN (gap ≈6 eV); with the free-electron mass it is 0.008 eV. The paper does not comment on the slope; its polarization hypothesis (p.3–4, 'yet to be proven') is not applied to it quantitatively.

**Literature.** Sputtered NbN/AlN/NbN gives 2κ ≈ 9.84 nm⁻¹ and about 1 eV (Simmons estimate) [C-003].

**Alternatives.** Hopping through localized states (the paper's own analysis, p.6), or thickness-dependent defect or pinhole density, gives a slow decay.

**Standard practice.** The barrier height implied by a tunnelling fit should be stated and checked (P-15).

**Strongest reading.** Transport depends on the AlN layer; the slope does not indicate direct tunnelling through AlN.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); C-003
- **Would settle it:** Jc against STEM-measured thickness at 4 K or below, with the implied barrier height.
- **Summary:** The decay is about ten times weaker than for AlN tunnelling, which the paper does not address.

### D-05: BCS-like gap evolution (abstract)

**Claim (verbatim).** "a superconducting gap voltage of ∼3.7 mV with a BCS-like gap evolution with temperature" (abstract; p.7; Fig. 5(b) inset)

**Internal evidence.** Fig. 5 shows the conductance peaks moving smoothly to lower bias and vanishing by 8.08 K, and the inset points follow a BCS-shaped curve on an axis whose Tc is about 8.1 K. The electrodes' measured Tc are 10.48 and 10.82 K (D-10).

**Literature.** A monotonic, BCS-shaped closing is the usual behaviour.

**Alternatives.** A gap set by a weaker interface layer, or sample heating above the thermometer reading, would also give this.

**Standard practice.** The Tc behind the normalization must be stated.

**Strongest reading.** The gap closes smoothly with a BCS-like shape when scaled to a Tc near 8 K, not to the measured electrode Tc.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a,b), Fig. S3(a)
- **Would settle it:** Thermometry at the sample and data to above 11 K, with the Tc stated.
- **Summary:** The shape is BCS-like only for a Tc about 25 % below the films'.

### D-10: Agreement with an independent BCS curve

**Claim (verbatim).** "The BCS curve is calculated independently and is not fitted to the data, demonstrating excellent agreement between the measured gap evolution and conventional superconducting theory." (Fig. 5 caption; p.7)

**Internal evidence.** Data run from 20 mK to 8.08 K, yet the inset has points at T/Tc = 1.00 with Δ/Δ0 ≈ 0.04–0.18, and the 8.08 K curve is ohmic. So the axis uses Tc ≈ 8.1 K. With the measured 10.48 or 10.82 K, 8.08 K is T/Tc = 0.77 or 0.75, where the paper's formula gives Δ/Δ0 ≈ 0.74 or 0.77, a sum gap near 2.8 mV. The Tc used is not stated.

**Literature.** The interpolation formula is the standard one.

**Alternatives.** The FSE thermometer may read below the sample temperature, or the NbN next to the barrier may have a lower Tc than the films; neither is tested.

**Standard practice.** The normalizing Tc must be stated, with sample thermometry (P-17).

**Strongest reading.** The curve's shape matches once a Tc near 8 K is taken, which is not an independent prediction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a,b), Fig. S3(a)
- **Would settle it:** State the Tc used and re-plot against the measured electrode Tc.
- **Summary:** With Tc ≥ 10.5 K the gap should be about 75 % open at 8.08 K; it is closed.

### D-06: Hopping through oxygen states

**Claim (verbatim).** "it shows a tunnel resistance characteristic of Mott variable-range hopping Rvrh (T ) = R0 exp[(T0 /T )α ] with a characteristic energy that corresponds to the oxygen impurity eigenvalue in AlN, and with a concentration of oxygen that corresponds to what we measured" (p.6; SI S4, Figs. S4, S5)

**Internal evidence.** The fit (RTI, R0, T0, α; α = 0.31 and 0.28) over 80–400 K follows the data. No oxygen 'impurity eigenvalue' appears anywhere in the SI. The concentration estimate spans 1e18–1e22 cm⁻³ over the plotted ranges; 1e20 follows from the chosen lloc = 0.5 nm and ΔE ≈ 30–36 meV (recomputed ≈1.1e20; 1.4e19 at 1 nm). SI S4 itself says the origin 'remains unresolved', but the main text (p.6, p.7) states the oxygen correspondence without that caveat. The model needs R(18 mK) → RTI = 1.9 kΩ for 4 µm, but 1.16 kΩ was measured, below the 80 K value of ≈1.53 kΩ (other chip).

**Literature.** Refs. not opened.

**Alternatives.** Other thermally activated laws (Arrhenius, thermionic or trap-assisted conduction) were not compared.

**Standard practice.** A model comparison and the stated eigenvalue would be needed.

**Strongest reading.** R(T) from 80 to 400 K is described by a constant channel in parallel with a stretched-exponential one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6, SI S4, Figs. S4(c), S5
- **Would settle it:** Show the eigenvalue comparison and fit one junction continuously from 400 K to 4 K against alternative laws.
- **Summary:** The oxygen identification rests on a value not shown and on chosen parameters.

### D-07: Barrier origin of the cooling rise

**Claim (verbatim).** "We confirmed that the increase in the RA product upon cooling is not due to the resistivity of the NbN electrodes; it is due to the barrier." (p.6; Fig. S3(a))

**Internal evidence.** The electrodes are superconducting at 18 mK and cannot contribute there. At 300 K any electrode series resistance would add to R(300 K), so it cannot create the rise. The electrodes' own resistance rises only about 2× from 300 to 15 K.

**Literature.** No source needed.

**Alternatives.** The NbN/wiring interface is a further candidate; Fig. S6(a) addresses it only partly (D-09).

**Standard practice.** Met.

**Strongest reading.** The rise is not from electrode film resistance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(a), p.6
- **Summary:** Superconducting electrodes cannot supply the low-temperature resistance.

### D-08: 10 nm barrier control

**Claim (verbatim).** "These devices retain characteristic SIS-like nonlinear I–V behavior, with the normal-state resistance increasing systematically with decreasing junction area, while the characteristic gap voltage remains approximately unchanged across the different junction diameters." (SI S5, Fig. S6(b))

**Internal evidence.** Gap-like steps are visible. But at +6 mV the currents read about 0.01, 0.13 and 0.57 nA for 3, 4 and 5 µm: ratios ≈1 : 13 : 57 against area ratios 1 : 1.8 : 2.8. On the positive side the 5 µm curve steps near 3.4 mV against about 3.7 mV for 4 µm. R ≈ 10 MΩ at 5 µm gives RA ≈ 2e5 kΩ·µm², about 400 times Fig. 4(c)'s 10 nm point; the axis unit (nA) may be wrong.

**Literature.** No source needed.

**Alternatives.** Sparse conducting spots would give resistance that does not follow area; so would a unit or labelling error.

**Standard practice.** Area scaling stated as RA values.

**Strongest reading.** Thick-barrier devices show nonlinear curves whose resistance falls with size, far faster than area.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6(b), Fig. 4(c)
- **Would settle it:** Check the current unit and tabulate RN and RA for the 10 nm devices.
- **Summary:** Resistance does not scale with area and disagrees with Fig. 4(c).

### D-09: Insensitive to Ar milling

**Claim (verbatim).** "demonstrating that the junction response is insensitive to the milling duration and supporting its origin in the buried AlN tunnel barrier rather than the NbN/wiring-layer interface." (SI S5, Fig. S6(a))

**Internal evidence.** Legend: red 30 min, black 15 min. Caption and text: red current-biased, black voltage-biased. The curves differ by about 20 % at 5 mV and their supercurrents by about 3× (≈0.65 against ≈0.2 µA). One device each.

**Literature.** No source needed.

**Alternatives.** Device-to-device spread or the bias mode could produce both the similarity and the difference.

**Standard practice.** Same bias mode, one variable changed.

**Strongest reading.** Both devices show a gap step at a similar voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6(a) legend and caption
- **Would settle it:** Plot both devices under the same bias mode and correct the legend or caption.
- **Summary:** Gap structure is similar, but the curves are not nearly identical and the labels conflict.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
