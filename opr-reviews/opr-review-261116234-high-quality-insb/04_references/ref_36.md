# Reference [36]: Gül et al., Towards high mobility InSb nanowire devices, Nanotechnology 26, 215202 (2015)

**Why it is on the reading list.** High priority in Phase 1: basis of the mobility-extraction method and capacitance calculation (D-01, D-02) and the benchmark for D-03.

## 1. Record

Record check: matches (doi:10.1088/0957-4484/26/21/215202)
Notices on the source: none found

## 2. Access

Level reached: full text (arXiv version). Read at: https://arxiv.org/abs/1411.7285 (PDF https://arxiv.org/pdf/1411.7285).

## 3. What the source reports

- System, material or population: MOVPE-grown InSb nanowires (~100 nm diameter) on Si/285 nm SiO₂ back gates, Ti/Au contacts, 1-2.5 μm contact spacing.
- Method: two-terminal field-effect conductance at 4.2 K, 10 mV bias; fit of G(Vg) = (Rs + L²/(μC(Vg − Vth)))⁻¹ with μ, Rs, Vth free; C from a finite-element model including contacts and a ~20% quantum-confinement reduction; fit range restricted to G⁻¹ ≤ 100 kΩ.
- Conditions or regime: 4.2 K; dependence on evacuation time, substrate cleaning, sweep direction.
- Main results: average field-effect mobility ~2.5×10⁴ cm²/Vs over ~15 devices from several fabrication runs; forward sweeps give higher mobility than reverse (µf = 3.1, µr = 1.9 ×10⁴ cm²/Vs at L = 2 μm); mobility limited by adsorbates on the wire surface and/or substrate.
- Limitations its authors state: "the uncertainty in the calculated capacitance value affects the extracted mobility directly."

Supporting quotation (within the rubric's limit): "Here, the mobility µ, the interface resistances Rs, and the threshold voltage Vth are the free fit parameters. We restrict the fitting range to G−1 (Vg ) ≤ 100 kΩ." (Sec. 2)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 15, "we estimate C = 2.44 × 10-17 F using a finite element method following Ref. [36]" | the FEM capacitance method | D-02 |
| p. 15, fit formula | (implicitly) the mobility model | D-01 |

## 5. Alignment

- Same system, material or population? InSb nanowires on SiO₂/Si back gates; different growth (MOVPE vs. MBE) and diameter (~100 vs. ~135 nm).
- Same regime? 4.2 K in the source vs. <50 mK here; field-effect accumulation regime in both.
- Same quantity? Yes, field-effect mobility.
- Experiment or theory? Experimental method; used appropriately.
- Does the source report the opposite, or a null result? No. It reports that the method needs the capacitance uncertainty, sweep direction and several devices to be considered, which this paper does not report.

## 6. Citation verdict

Supports: the paper applies the method of [36] as described there, though without the fit-range restriction, quantum-capacitance correction or multi-device statistics that [36] reports.

## 7. Consequence

None to verdicts beyond those already given (D-01 Partially Supported; D-02 and D-03 Supported).

Citation id in the citations table: C-001
