# 03 Scrutiny, group B: Resistive switching measurements

### B-01: Bipolar switching

**Check.** Six thicknesses show pinched loops with set at negative and reset at positive bias. "Filamentary" is judged under C-09.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. S3
- **Summary:** All shown loops are bipolar with set at negative bias.

### B-02: Forming-free

**Check.** First-cycle set voltages (about -0.6 to -1.1 V) are close to those at cycle 1000, so no higher first-sweep voltage is needed. This takes the "1st cycle" to be the first sweep ever applied, which is not stated; the number of devices is not given.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5a
- **Summary:** First sweep sets at a voltage like later sweeps.

### B-03: ON/OFF above 100

**Claim (verbatim).** "all fabricated devices showcase promising forming-free resistive switching with ON/OFF ratio of 102 measured across 103 cycles" (Conclusion; Abstract)

**Internal evidence.** Fig. 8 itself is labelled 75, 75 and 80 for the 25, 54 and 110 nm devices; the abstract says "over 102". From Figs. S4b and S5b, HRS/LRS at 0.1 V is about 92, 50, 80, 120, 51, 186. In the sweeps of Fig. 2, ratios at ±0.2 to ±0.5 V are mostly 20-90 (for example 25 nm, 1st cycle, about 30; 870 nm about 35-55). Only some readings exceed 100. In Fig. 8e the LRS rises to about 170 Ω, so the labelled 110 applies only to the start.

**Literature.** No outside source needed.

**Alternatives.** Read as an order of magnitude, the Conclusion's 10^2 matches the labels of 75-120; the abstract's "over 102" does not, and no ratio "across 103 cycles" is plotted.

**Standard practice.** Cycle-resolved HRS and LRS at one read voltage over many devices (P-10, P-11).

**Strongest reading.** The ON/OFF ratio is of order 10 to 100, above 100 in some devices at some reads.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8; Fig. 2
- **Would settle it:** HRS and LRS at 0.1 V for every cycle and several devices per thickness.
- **Summary:** Plotted data give ratios often below 100, including labelled 75 to 80.

### B-04: Endurance

**Claim (verbatim).** "The switching cycle was repeated over 1000 cycle to ensure the robust endurance feature of RRAM required for write, read, and erase operations" (Sec. 3.2, Fig. 2)

**Internal evidence.** Only cycles 1 and 1000 are plotted. No resistance-versus-cycle series is given. Between these two sweeps the HRS current changes by about two to four times (25 nm) and four to eight times (110 nm).

**Literature.** No outside source needed.

**Alternatives.** Intermittent failures or drift between the two cycles would not be visible.

**Standard practice.** An endurance plot of HRS and LRS against cycle number for several devices.

**Strongest reading.** The displayed devices still switch in the 1000th sweep.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. S3
- **Would settle it:** Endurance series.
- **Summary:** Two cycles are shown, not an endurance record.

### B-05: Retention

**Check.** In all six panels HRS and LRS remain well separated at 1000 s at 0.1 V. The data end at 1000 s, so "beyond" should be read as "up to"; drift is treated in B-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** States remain distinct to 1000 s.

### B-06: Retention quality

**Claim (verbatim).** "all the devices of SMTO studied show excellent retention features" (Sec. 3.2, Fig. 8)

**Internal evidence.** Four panels are flat. In Fig. 8a the HRS rises from about 1 kΩ to 7 kΩ and the LRS from 17 to 70 Ω; in Fig. 8e the LRS roughly doubles with fluctuations.

**Literature.** None needed.

**Alternatives.** Read disturb or filament relaxation, not examined.

**Standard practice.** Longer times or elevated temperature, several devices.

**Strongest reading.** All devices keep two separated states for 1000 s; two drift markedly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8a,e
- **Would settle it:** Repeat retention on more devices and longer times.
- **Summary:** Two of six devices drift strongly.

### B-07: Thickness trend

**Claim (verbatim).** "Figure S4 shows the reset voltage as well as magnitude of HRS increased with thickness of SMTO layer." (Sec. 3.2, Fig. S4)

**Internal evidence.** Reset voltage goes about 1.2, 1.35, 0.95, 1.45, 1.5, 1.46 V; HRS about 5.8k, 1.35k, 2.55k, 2.4k, 8.7k, 12.1k Ω. Neither is monotonic. The first HRS readings in Fig. 8 do rise with thickness except at 220 nm; the 25 nm point of Fig. S4b is close to the drifted value late in Fig. 8a.

**Literature.** None needed.

**Alternatives.** Device-to-device spread (one device each, apparently) may dominate.

**Standard practice.** Several devices per thickness with error bars.

**Strongest reading.** Both are higher for the thickest films than for most thinner ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Would settle it:** Statistics per thickness.
- **Summary:** Trends are not monotonic.

### B-08: Set voltage and termination

**Claim (verbatim).** "The set voltage peaking at mid-range thickness in Figure S5 might be plausibly due to the formation TiO terminated surface." (Sec. 3.3, Fig. S5a)

**Internal evidence.** No termination measurement is shown.

**Literature.** None opened.

**Alternatives.** Device-to-device and cycle-to-cycle spread; single-point extremum at 220 nm.

**Standard practice.** Statistics and a termination-sensitive measurement.

**Strongest reading.** The 220 nm device shows the largest set voltage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5a
- **Would settle it:** Repeat devices; angle-resolved XPS or ion scattering.
- **Summary:** No evidence for the proposed termination.

### B-09: Multi-state control

**Claim (verbatim).** "defect engineering offers control over single and/or multi-states memory" (Abstract)

**Internal evidence.** Several steps or plateaus appear during reset sweeps of thicker devices. No intermediate state is set, held and read back, and no defect variable is varied: only thickness.

**Literature.** Asapu and Maiti obtained multiple levels by varying the reset stop voltage (abstract) [C-004]; that was not done here.

**Alternatives.** Gradual or multi-step reset is common to filament devices.

**Standard practice.** Program several levels by stop voltage or compliance and show their retention and separation.

**Strongest reading.** Some thicker devices reset in several current steps during a sweep.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f; Fig. 8
- **Would settle it:** A multi-level programming and retention experiment with a doping or growth-condition series.
- **Summary:** Steps in sweeps are shown; programmable states and defect control are not.

### B-10: Enhancement from two filaments

**Claim (verbatim).** "This process of two filaments emanating from both the electrodes has shown enhancement in the resistive switching characteristics" (Abstract)

**Internal evidence.** No electrical data are shown for undoped STO or any other comparison device; STO25 appears only in XPS.

**Literature.** Refs 12, 13, 25 on Mn:STO devices are not used for a numerical comparison.

**Alternatives.** The paper's implied baseline is that a forming step is "usually" needed (p. 10), which is not a like-for-like comparison. Forming-free switching with the same ratios may occur in undoped PLD STO on Pt.

**Standard practice.** Same-geometry undoped devices measured with the same protocol (P-4).

**Strongest reading.** Mn-doped devices switch; no enhancement relative to anything is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 3.2 (no control devices)
- **Would settle it:** Undoped STO devices of matched thickness.
- **Summary:** No comparison exists for the claimed enhancement.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
