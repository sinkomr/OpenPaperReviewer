# Review of "Towards Cryogenic AI Hardware: Over 99% Precision In-Memory Computing at 4 K with 3-bit Ferroelectric Hf0.5Zr0.5O2 Capacitors"

| | |
|---|---|
| Paper | arXiv:2611.23489v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-27) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures HZO ferroelectric capacitors from 300 to 4 K and uses the statistics of their polarization states to simulate capacitive multiplication and hyperdimensional classification. The device observations largely hold: stable loops after 4 K wake-up, lower leakage, narrower states, faster partial switching, and no loss of switched polarization over 10^9 cycles of 2 V stress. The computing and energy headlines hold only in much narrower form. The most important reason is that the computing results are simulations, quoted in the abstract at their most favourable setting without saying so: about 0.7 % multiplication error is for 2-bit × 3-bit products right after wake-up, and about 92 % accuracy is for bit errors in the test vectors only, where the error-free level is about 92.3 %. Several numbers also disagree with the paper's own figures, including the read and program energies.

**In plain language.** The authors cooled a tiny memory capacitor to near absolute zero and found it behaves more steadily there. The claims about doing AI calculations with it come from computer models built on those measurements, not from a working circuit. The best figures apply to the easiest cases. The energy numbers do not follow from the device's measured values.

## 2. What the paper establishes

- After wake-up at 4 K, P–V loops and programmed levels change little from 4 to 300 K (A-01, A-02), and the memory window changes by less than 15 % (A-08).
- Leakage falls strongly on cooling, about 98 % at 2.5 V (A-06, A-07), and cycle-to-cycle state spread is generally smaller at 4 K (A-04, C-09).
- Wake-up temperature changes both the charge window and the shape of the programming curve (A-11, A-10), and a 4 K wake-up improves some simulated 300 K metrics at the cost of charge (A-12, C-08).
- At 300 K the devices break down near 10^7 cycles while at 4 K no breakdown is seen (B-05), a clear contrast shown side by side, though the same 2 V switches less than half as much charge at 4 K as at 300 K (Fig. 7a), so the comparison is not at equal stress.
- The capacitance–voltage loop is open at 4 K (C-04).
- Reported simulation outputs that match their figures: metric trends with temperature (C-07) and the accuracies after cycling (D-04). The overall outlook, a candidate worth pursuing, is reasonable (D-09). Prior improvement at cryogenic temperature is correctly cited (E-04).

## 3. Main problems

### 3.1 Critical

None. Each headline claim that fails as written survives in a narrower form.

### 3.2 Major

#### I-1: Multiplication precision is simulated and configuration-specific (C-01, C-02, C-03)

The precision comes from Monte Carlo sampling of V−C products (p. 10). No matrix–vector multiplication, array or ADC is measured, and no intermediate capacitance state is reported: the state statistics are of switched polarization (Figs. 4a, 9a), and the only C–V data (Fig. 6b) give two zero-bias values about 4 % apart. A linear polarization–capacitance relation was measured by the same group on other, differently annealed devices at room temperature [C-001], which makes the premise plausible but not shown here. In Fig. 8b "over 99 %" applies to 4×4 and 4×8, the latter being 2-bit voltage × 3-bit capacitor, right after wake-up. 8×8 (3-bit × 3-bit) has about 22 % error, and 4×8 rises to about 24 % after cycling. Measured capacitance per state at 4 K and a small measured multiply-accumulate would resolve it; otherwise title and abstract should say simulated and give the configuration.

#### I-2: HDC accuracy applies to test-vector errors only, in software (D-01, D-02)

Bit flips are injected into ISOLET hypervectors (p. 13). About 92 % (4 K, after cycling; 91.5 % after wake-up) is for test vectors only, with error-free class vectors. The dashed reference in Fig. 9c is about 92.3 %, the error-free accuracy of this pipeline in [C-001]. With class vectors or both stored, the 4 K medians are about 48 % after wake-up and 70 % after cycling. The abstract should give the placement and the baseline.

#### I-3: Fatigue resilience and multilevel integrity (B-03, B-08, C-06, D-03)

After 10^8 cycles at 4 K the simulated error probability rises from about 0.5 to 9 % (4×4), 0.7 to 24.3 % (4×8), 26 to 62.5 % (4×16) and 22 to 53 % (8×8) (Fig. 8b). For the two widest configurations the rise is larger at 4 K than at 300 K. Intermediate states are tracked only to 10^6 cycles (Fig. 7b), not to 10^9. The HDC gain after cycling is attributed to a smaller σ that is not plotted anywhere, while the same states give worse multiplication. What does stand: linearity and R² degrade less at 4 K than at 300 K, and 4 K after cycling still beats 300 K fresh in error and linearity. State means and σ before and after cycling, at the quoted cycle counts, would settle it.

#### I-4: Switching-speed and endurance numbers are narrower than stated (A-05, B-02)

The 78 % shorter switching time is read at about 60 % switched polarization; the curves in Fig. 4b merge near saturation. The 10^9 endurance is one 4 K trace at 2 V, which switches about half the 3 V polarization. No loss occurs, but one branch changes by about +18 %, so "below 8 %" bounds loss only.

#### I-5: Energy estimates do not follow from the measured device (D-05, D-06, D-08)

Calculation from the paper's values. Read: Fig. 6b gives 28–33 fF/µm², so a 2500 µm² device is 70–83 pF, not 3 pF; 3 pF equals the zero-bias window (1.2 fF/µm² × 2500 µm²). ½CV² at 0.5 V is then about 10 pJ, about 26 times the quoted 0.37 pJ. Program: 2Pr ≈ 0.33 C/m² × 2.5×10⁻⁹ m² = 0.83 nC; times about 1.5 V gives about 1.2 nJ, about 1000 times the quoted 1 pJ. The system figure, 1.1 TOPS/W, is about 280–550 times below the digital cryogenic entries of Table I. "Ultra-low-energy" is therefore not shown; low static leakage is.

## 4. Minor and cosmetic points

- A-03: for 4 K wake-up the programming curves at 4 and 300 K coincide (Figs. 3c, 5b); only a gain of under 1 point in simulated linearity (Fig. 9b) supports better low-temperature linearity, and the mechanism is untested.
- B-07: "linearity remains constant" over 10^7 cycles should read changes slightly; the figure and caption give 10^8 and say linearity is influenced.
- A-09: Fig. 5a gives Pr about 43 % higher after 300 K wake-up, not 28 %; 28 % fits the reverse comparison.
- B-01: retention data end near 6×10^4 s, not beyond 10^5 s. The 3 V states (±24 µC/cm²) match the 300 K wake-up loop; say which wake-up was used.
- B-04: text says 3 V endurance stress; caption and values indicate 2 V.
- B-06: "absence of fatigue" for intermediate states is to 10^6 cycles.
- B-09: vacancy freeze-out is a hypothesis; leakage reduction does not show it.
- C-05: R² at 4 K after cycling (about 99.1 %) is below 300 K fresh (about 100 %), against the Fig. 8 caption.
- C-10: no 4 K metric for 300 K wake-up devices supports "remains identical".
- D-07: 1.1 TOPS/W has no model, and is given for "2 × 2" in the text and "2×3-bit" in Table I.
- E-01: the cause given for the degradation in [7] could not be checked.
- E-02: Table I puts 9.1 s retention in the SRAM row; it is the eDRAM result of [14] [C-004].
- E-03: PCM endurance 10^8 and ">10 %" MVM error were not found stated in [6]; its MVM result is simulated [C-002].
- E-05: which stack of [8] (superlattice or solid solution, which anneal) is not said [C-006].
- Cosmetic: unfinished sentence on p. 9–10; MW cited as Fig. 4c instead of 4d; switching time cited as Fig. 4d instead of 4b; Figs. 7c,d label as Pr values that match 2Pr; reference [1] lacks its opening bracket.

## 6. References

[10] defines the linearity score and supplies the method (supports) [C-001]. [17] makes the low-temperature linearity prediction (supports, preprint) [C-008]; [18] supports the prior-improvement statement [C-009]; [14] supports 603 TOPS/W and reports the 9.1 s retention [C-004]; the abstract of [16] gives no retention time [C-012]. [6], [8], [9], [13] support in part [C-002, C-006, C-007, C-005]. [7], [15] and [20] could not be read well enough [C-003, C-011, C-010].

## 7. Methods

Sound: PUND loops consistent across temperature; side-by-side 4 K and 300 K endurance (at equal voltage, not equal switched charge); all bit configurations and all three error placements reported. Gaps: no device count; σ from 10 pulses; inconsistent stress conditions; no per-state capacitance; simulation parameters, HDC baseline and energy inputs incompletely stated; no data or code statement.

## 8. What would settle the open questions

The first four resolve the Major findings (there are no Critical ones).

1. Capacitance of each programmed state at 4 K, with repeat reads and σ, before and after cycling.
2. A measured multiply-accumulate on a small array, or else wording that says simulated with configuration.
3. State-resolved endurance to 10^9 on several devices, with the stress voltage stated.
4. Recalculated energies with total capacitance, loop integral and an ADC model.
5. HDC baseline, dimension and word length; class-vector results in the abstract.
6. Endurance at matched switched charge at 4 and 300 K.
7. Data and code release.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: over 99 % precision with 3-bit | established in part |
| C-03: multilevel memories for capacitive CIM | established in part |
| D-01: cryogenic HDC demonstrated | established in part |
| D-02: up to 92 % accuracy at 4 K | established in part |
| C-01: MVM error below 1 % for 4×4, 4×8 | established in part |
| B-08: CIM and HDC resilient to fatigue | established in part |
| A-05: 78 % faster switching | established in part |
| B-02: endurance beyond 10^9, below 8 % | established in part |
| B-03: multilevel integrity preserved | established in part |
| A-12: benefits at 300 K after 4 K wake-up | established |
| D-08: reliable, ultra-low-energy, accurate platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | P-V stability after 4 K wake-up | 1 | Supported | none | High |
| A-02 | Analog programmability stable | 1 | Supported | none | High |
| A-03 | Linearity better at low temperature | 2 | Partially Supported | Minor | Medium |
| A-04 | State variability falls at low T | 1 | Supported | none | Medium |
| A-05 | Switching 78.2 % faster at 4 K | 1 | Partially Supported | Major | Medium |
| A-06 | Leakage diminished at low T | 1 | Supported | none | High |
| A-07 | Leakage drop of 98 % | 1 | Supported | none | High |
| A-08 | MW stable 4 K vs 300 K | 1 | Supported | none | High |
| A-09 | 28 % higher Pr for 300 K wake-up | 1 | Contradicted | Minor | High |
| A-10 | High linearity, higher voltage after 300 K WU and cooling | 1 | Supported | none | Medium |
| A-11 | Charge window depends on WU temperature | 1 | Supported | none | High |
| A-12 | Benefits at 300 K after 4 K wake-up | 2 | Supported | none | Medium |
| B-01 | Retention over 10^5 s | 1 | Contradicted | Minor | High |
| B-02 | Endurance beyond 10^9, degradation below 8 % | 2 | Partially Supported | Major | Medium |
| B-03 | Multilevel integrity preserved | 2 | Partially Supported | Major | High |
| B-04 | Endurance cycling at 3 V | 1 | Contradicted | Minor | High |
| B-05 | Hard breakdown at 300 K near 10^7 | 1 | Supported | none | Medium |
| B-06 | Intermediate states show no fatigue | 1 | Partially Supported | Minor | High |
| B-07 | 4 K linearity constant under cycling | 2 | Contradicted | Minor | High |
| B-08 | CIM and HDC resilient to fatigue at 4 K | 2 | Partially Supported | Major | High |
| B-09 | Vacancy freeze-out mechanism | 2 | Unsupported | Minor | Medium |
| C-01 | Near-ideal MVM for 4x4 and 4x8 | 2 | Partially Supported | Major | High |
| C-02 | Over 99 % precision with 3-bit | 2 | Partially Supported | Major | High |
| C-03 | Multilevel memories for capacitive CIM | 2 | Partially Supported | Major | High |
| C-04 | Open capacitive memory window at 4 K | 1 | Supported | none | High |
| C-05 | All metrics better at 4 K fatigued than 300 K fresh | 2 | Contradicted | Minor | High |
| C-06 | Cycling costs less precision at 4 K | 2 | Partially Supported | Major | High |
| C-07 | Cooling improves each accuracy metric | 1 | Supported | none | Medium |
| C-08 | 4 K wake-up lowers error, hurts R^2 | 1 | Supported | none | Medium |
| C-09 | Variability rises with temperature | 1 | Supported | none | Medium |
| C-10 | Linearity at 4 K independent of history | 2 | Unsupported | Minor | Medium |
| D-01 | HDC demonstrated at cryogenic temperature | 2 | Partially Supported | Major | High |
| D-02 | Up to 92 % accuracy at 4 K | 2 | Partially Supported | Major | High |
| D-03 | Fatigue improves 4 K accuracy through smaller sigma | 2 | Unsupported | Major | Medium |
| D-04 | Accuracy figures after cycling, both stored | 1 | Supported | none | Medium |
| D-05 | Read energy 0.37 pJ per device | 2 | Contradicted | Major | High |
| D-06 | Program energy 1 pJ per cell | 2 | Contradicted | Major | High |
| D-07 | 1.1 TOPS/W | 2 | Cannot Evaluate | Minor | Medium |
| D-08 | Ultra-low-energy platform | 2 | Partially Supported | Major | High |
| D-09 | Strong candidate | 1 | Supported | none | Medium |
| E-01 | Fe-FinFET HDC degraded at 10 K | 1 | Cannot Evaluate | Minor | Medium |
| E-02 | 9.1 s retention for SRAM Cryo-RNN | 1 | Contradicted | Minor | Medium |
| E-03 | PCM benchmark row | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | Prior improvement of retention and endurance | 1 | Supported | none | Medium |
| E-05 | Stack described in ref. 8 | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Paasio E et al., High-precision hyperdimensional computing enabled by in-memory computing using high-polarization ferroelectric Hf0.5Zr0.5O2 capacitors, Microsystems & Nanoengineering 12 (2026) | full_text | confirmed |
| C-002 | Lombardo D et al., Cryogenic in-memory computing with phase-change memory (2025) | full_text | confirmed |
| C-003 | Singh Parihar S et al., Cryogenic hyperdimensional in-memory computing using ferroelectric TCAM, IEEE JXCDC 11, 34 (2025) | abstract | confirmed |
| C-004 | Shu Y et al., eCIMC: a 603.1-TOPS/W eDRAM-based cryogenic in-memory computing accelerator, IEEE JSSC 59, 3827 (2024) | abstract | confirmed |
| C-005 | Wang WC et al., Cool-CIM: cryogenic operation of analog compute-in-memory for improved power-efficiency, IEDM (2023) | abstract | confirmed |
| C-006 | Li X and Majumdar S, Record high polarization at 2 V and imprint-free operation in superlattice HfO2-ZrO2, Adv. Mater. Technol. 11, e02027 (2026) | full_text | confirmed |
| C-007 | Paasio E et al., Cryogenic memory: improved ferroelectric switching speed at 4 K for fast write, ESTC (2026) | abstract | confirmed |
| C-008 | Paasio E, Ranta R, Majumdar S, A physics-based compact model for ferroelectric capacitors operating down to deep cryogenic temperatures, Adv. Electron. Mater. 11, 2400840 (2025) | full_text | confirmed |
| C-009 | Hur J et al., Characterizing HfO2-based ferroelectric tunnel junction in cryogenic temperature, IEEE Trans. Electron Devices 69, 5948 (2022) | abstract | confirmed |
| C-010 | Li X et al., Understanding fatigue and recovery mechanisms in Hf0.5Zr0.5O2 capacitors, Nanoscale 17, 6058 (2025) | abstract | confirmed |
| C-011 | Wang P et al., Cryogenic benchmarks of embedded memory technologies for recurrent neural network based quantum error correction, IEDM (2020) | abstract | confirmed |
| C-012 | Wang P et al., Cryogenic performance for compute-in-memory based deep neural network accelerator, ISCAS (2021) | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data or code; all plot values were read from rendered figures.
- [7], [9], [13], [14], [15], [16], [18], [20] were read as abstracts only; [8] and [17] as preprints. [3], [6] beyond the PCM row, and [19] were not analysed; no finding rests on them.
- Ad hoc checklist items P-15 to P-17 are unverified judgement.
- Phases 0–6 were done in one context; Phase 7 separately.
