# Group G: Significance

### G-01: Thyristors unexplored on atomically thin platforms; first 2D thyristor

**Claim (verbatim).** "yet essential nonlinear circuit elements, such as thyristors, remain unexplored on atomically thin platforms. Here, we report an atomically thin reconfigurable electro-optical thyristor" (Abstract, p. 1)

**Internal evidence.** The introduction (pp. 1–2) reviews Si, GaAs, SiC thyristors and 2D logic, and cites no earlier 2D-material thyristor. It cites the organic thyristor [22] among "conventional thyristors based on Si, GaAs, and SiC", but that work is a bulk organic salt, not a Si/GaAs/SiC device [C-005] (citation-form error, see Phase 4).

**Literature.** One standard web search in this run for a van der Waals or 2D PNPN thyristor returned no earlier report besides this paper. That is not enough to establish priority, and recall is not evidence (rule 4). The organic thyristor [C-005] is a layered molecular conductor whose thyristor-like I–V is a bulk effect, so it does not contradict the claim about atomically thin platforms.

**Alternatives.** Earlier S-type NDR or snapback reports in 2D-material devices (e.g. avalanche or electrothermal switching in TMD FETs) might be described as thyristor-like by others; not searched systematically.

**Standard practice.** P-12: a priority claim normally cites the closest prior 2D NDR/switching work and states the difference.

**Strongest reading.** The paper reports a PNPN lateral TMD device with thyristor-like switching; whether it is the first cannot be decided from this review's search.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Depends on:** B-01
- **Basis:** paper: pp. 1–2; C-005
- **Would settle it:** a systematic literature search for 2D-material thyristors and S-type NDR switches.
- **Summary:** No earlier 2D thyristor turned up in one search, which cannot establish priority.

### G-02: High current-handling capability and intrinsic ESD protection

**Claim (verbatim).** "The LHS-based 2D thyristor enables controlled avalanche-driven switching with regenerative feedback, exhibits bistability and high current-handling capability, and provides intrinsic ESD protection within a 1.2nm channel." (p. 2)

**Internal evidence.** The largest current in the paper is 100 µA DC (Fig. 1d); most data are below 0.5 µA. No current density is given (device width not stated). ESD protection is defined by response to fast high-current pulses (nanosecond human-body-model or transmission-line pulses); the paper's fastest measurement is a millisecond gate pulse (Fig. 2c) and its sweeps last 0.2 s or more. No pulse, failure-current or clamping data are shown. The holding voltages (17–28 V across devices at CG = 0 V, Fig. 2d) and trigger voltages (45–86 V) would also have to fit a protection window, which is not discussed.

**Literature.** ESD testing standards (TLP, HBM) were not opened in this run; the requirement for pulsed testing is stated here as unverified judgement.

**Alternatives.** Not applicable.

**Standard practice.** P-14: a protection claim needs pulsed I–V, failure current and turn-on time.

**Strongest reading.** The device conducts up to 100 µA DC in the ON state after snapback; ESD protection and high current handling are not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-01, C-01
- **Basis:** paper: Fig. 1d; Fig. 2c, 2d; Methods p. 12
- **Would settle it:** transmission-line-pulse I–V up to failure, with turn-on time and failure current density.
- **Summary:** The highest current shown is 100 µA DC and no pulsed or ESD test is reported.

### G-03: New route to bistable switching, latching, ultralow standby power and adaptive logic

**Check.** Bistability is supported as an I–V characteristic (B-02); latching is partly supported (B-03). Standby (blocking-state) power is not reported; from the figures it is ≈ 183 V × 15 µA ≈ 2.7 mW at breakover in Fig. 1d and ≈ 60 V × 23 nA ≈ 1.4 µW in Fig. 3a (calculations), with no benchmark for "ultralow". No logic circuit or reconfiguration is demonstrated. As a statement of prospects it outruns the results.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** B-02, B-03
- **Basis:** paper: Abstract p. 1; Fig. 1d; Fig. 3a
- **Would settle it:** blocking leakage vs voltage with a stated benchmark, and a demonstrated logic or latch circuit.
- **Summary:** Standby power is not reported (estimated µW to mW from the figures) and no logic is demonstrated.

### G-04: Comparison of thyristor metrics shows excellent blocking at the sub-nm regime

**Check.** The comparison is not shown in the main text; refs [39]–[45] are listed but never cited and presumably support it in missing supplementary material. "Sub-nm regime" conflicts with the paper's own ~1.2 nm thickness (abstract, p. 2).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; reference list
- **Would settle it:** the comparison table with sources and the basis of comparison (voltage per thickness or per length).
- **Summary:** The comparison is referred to but not in the material available; "sub-nm" conflicts with 1.2 nm.

### G-05: Scalable, reproducible CVD process

**Check.** Reproducibility of switching is supported by device statistics (Figs. 2d, 2e, 2g, 3e, 4c), with wide spread (VBO 45–86 V at CG = 0 V). Growth reproducibility (runs, yield, domain-width control) and scalability (area, wafer-level growth) are not shown; the Methods describe a 1-inch tube furnace.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** A-01
- **Basis:** paper: Figs. 2d, 2e, 3e; Methods p. 11
- **Would settle it:** growth statistics over runs and substrate area.
- **Summary:** Device-to-device statistics show reproducible switching; growth scalability is not shown.

## Group G summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
