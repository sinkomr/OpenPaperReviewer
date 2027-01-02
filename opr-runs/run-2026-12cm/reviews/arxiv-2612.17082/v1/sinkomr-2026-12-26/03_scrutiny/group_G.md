# Group G: Range, novelty and significance

### G-01: Processes jointly produce nine decades

**Claim (verbatim).** "carrier trapping, defect screening and ionic migration jointly produce photoluminescence dynamics spanning nine orders of magnitude in time" (Abstract; §2.1; Conclusions)

**Internal evidence.** The timescale bars of Fig. 1C and Fig. 6B are schematics. No measurement in the paper isolates trapping, screening or ion migration: no temperature dependence, bias, composition change or spatial imaging. The range itself is judged under C-07.

**Literature.** The paper cites refs 15, 30, 31 and 35-37 for these processes (not opened); trapped-charge memory in PL [C-006].

**Alternatives.** Thermal effects, photo-ageing in air, photodoping without ion motion.

**Standard practice.** P-6, P-3.

**Strongest reading.** The composite shows illumination-history dependence over a wide range; the named processes are plausible contributors.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.1, §2.3, §2.6
- **Would settle it:** Temperature-dependent activation energies of the response components.
- **Summary:** Dynamics over many decades are seen; the assignment to these processes comes from literature, not from a test here.

### G-02: Broader than any previous physical reservoir

**Claim (verbatim).** "spanning nine orders of magnitude in time, a far broader range than previously reported for physical reservoirs" (Abstract)

**Internal evidence.** The paper's computing results cover: bit decoding 10 Hz-1 MHz (5 decades), NARMA2 with trimmed NMSE < 0.07 over about 3 decades of write time, speech at one encoding. Nine decades is the span of model features and fitted dynamics (C-07).

**Literature.** Nishioka et al. [C-001] report NMSE < 0.03 on NARMA2 from 1 µs to 50 ms period, about 4.7 decades; Huang et al. [C-002, abstract] report temporal tuning over more than 10². Two comparisons cannot establish "than previously reported for physical reservoirs"; no systematic survey is given.

**Alternatives.** Different definitions of range.

**Standard practice.** P-9.

**Strongest reading.** The history dependence detected here spans more decades than the operating ranges quoted for the two cited reservoirs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; paper: Fig. 2F, 4F
- **Would settle it:** Compare under one definition, e.g. range of rates at which a stated task reaches a stated error.
- **Summary:** Nine decades of fitted dynamics is compared with others' task-operating ranges; like for like the gap is small.

### G-03: Four orders wider than other photonic or ionic reservoirs

**Claim (verbatim).** "This range is four orders of magnitude wider than that reported for other photonic or ionic reservoirs.[10,24]" (§1, p. 3)

**Internal evidence.** 9 minus about 4.7 is about 4.3, so the arithmetic follows from [24]. The quantities differ: ref 24's range is where a task is solved; this paper's nine decades is mostly model fit. On task-based ranges the present device shows 3-5 decades.

**Literature.** [C-001] (preprint read), [C-002] (abstract).

**Alternatives.** Different definitions of range.

**Standard practice.** P-9.

**Strongest reading.** The detected history span exceeds the cited operating ranges.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; paper: Fig. 2F, 4F
- **Would settle it:** Same as G-02.
- **Summary:** The subtraction mixes a fitted-dynamics span with task-operating ranges.

### G-04: Rapid implementation on any data set

**Claim (verbatim).** "together with a full digital model for rapid implementation on any data set" (Abstract)

**Internal evidence.** One classification data set was optimised, and the surrogate was retrained for it (E-03). No other task used the twin.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** P-6.

**Strongest reading.** The twin was useful for one encoding problem.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.5
- **Would settle it:** Apply the frozen twin to further tasks.
- **Summary:** Shown for one data set, with a retrained surrogate.

## Group G summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
