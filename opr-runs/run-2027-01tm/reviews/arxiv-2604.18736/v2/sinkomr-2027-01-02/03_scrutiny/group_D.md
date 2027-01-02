### D-01: no 1e to 2e transition with field

**Check.** Fig. 4d and the deposited sweep show the same peaks, spaced about 0.28 V, from 0 to 0.6 T apart from jumps. A 2e to 1e change would double or halve the number of peaks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d; C-001
- **Summary:** Peak number and spacing are field independent.

### D-02: equal even and odd mean spacings

**Claim (verbatim).** See registry (Sec. III).

**Internal evidence.** The means reproduce from the deposited sweeps with the authors' thresholds: 0.1657 and 0.1655 V (VG_003), 0.1764 and 0.1764 V (VG_001); standard errors of the difference 0.008 and 0.006 V (not stated in the paper). But these sweeps have a period of about 0.18 V, whereas Fig. 3b, Fig. 4a,b,d and the SI maps of the island show 0.27-0.34 V: visible in the paper (about 32 peaks over 10 V in Fig. 3b, histogram means 0.17 V in Fig. 4e) and in the data (medians 0.305 V against 0.176 and 0.180 V, ratio 1.7). The paper does not mention this. A lever arm or capacitance change, a different island, or a different gate configuration would each explain it; the files do not say. The factor is about 1.7 against the B = 0 map (0.305 V) and about 2 against the normal-state 0.6 T map (0.34-0.35 V); a normal-state island cannot have a period below one electron, so it is not a parity effect.

**Finite bias (found in Phase 7).** The two sweeps were not at zero DC bias. Their DC current rises with the differential conductance, from 59 to 73 pA in VG_003 and from 59 to 213 pA in VG_001 (linear-fit slopes 19 and 24 µV, r = 0.95 and 0.93; the zero-bias sweep of Fig. 4d gives 3 µV), and DC_voltage reads -32 µV. This indicates an offset of roughly +20 to +30 µV, comparable to the diamond half-height. The paper states no bias for Fig. 4e,f. Bias can split each Coulomb peak in two, which would halve the apparent spacing, so this was tested: cuts through the deposited maps at 0-70 µV keep a period of 0.29-0.35 V with broadened, not doubled, peaks; in the sweeps the minima between peaks are the same for odd and even intervals; and adjacent spacings are positively correlated. Split peaks are therefore not a demonstrated explanation. If they were the explanation, the even and odd means would compare the two parts of each split pair and could not test parity.

**Literature.** [C-003] shows what an even-odd analysis is meant to detect.

**Alternatives.** Global even/odd means are labelled by peak index, so each missed or spurious peak swaps the labels. At the authors' threshold VG_003 has 114 peaks (the text says 108, the number in VG_001) and nine spacings below 0.1 V; injecting a 40 mV alternation and applying those swaps leaves a global difference of about 2 mV. A local test does support the null for these sweeps: adjacent spacings are positively correlated (r = +0.37, +0.47), and the median |s_i - s_{i+1}| is 0.014-0.016 V (about 8-9 % of the period). Halving the prominence threshold on VG_003 gives a difference of -0.019 ± 0.011 V.

**Standard practice.** State device, configuration, peak-finding rule and uncertainty; analyse between jumps (P-2, P-13).

**Strongest reading.** The two sweeps analysed show no even-odd alternation above roughly 0.02 V; that they record the same island state as Figs. 3 and 4a-d, and at zero bias, is not shown.

**Defence pass (Phase 7).** The authors could say the sweeps are the same island after a change of gate coupling, for instance in another cooldown; the null would then hold for that state. The paper does not say so anywhere, and its null result D-04 rests on other data. Major stands for the statistical result; confidence is Medium because the cause is unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Fig. 4e,f; C-001
- **Would settle it:** Device, cooldown and DC-bias record for VG_001 and VG_003, and a diamond map taken with them.
- **Summary:** Numbers reproduce, but the sweeps have an unexplained period near 0.17 V (other data 0.27-0.35 V) and an unstated DC bias.

### D-03: out-of-plane field 0.1 T

**Check.** The notebook takes the 0.1 T histogram from VG_001, whose recorded field columns are B_x = 0, B_y = 0.2 T, B_z = 0; B_y is the out-of-plane axis in the deposited S3 files (10-30 mT). The published version also prints 0.1 T. Superconductivity is suppressed at either value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Confirm the magnet setting of VG_001 and correct text or metadata.
- **Summary:** The deposited sweep records 0.2 T, not 0.1 T.

### D-04: no charge-parity preservation

**Claim (verbatim).** See registry (Sec. IV).

**Internal evidence.** Diamonds show no alternation at 0 T (Fig. 3d, 4a, S2, S3) and the period does not change with field (Fig. 4d). This does not depend on the sweeps in D-02.

**Literature.** [C-005] and [C-003] show the 2e or even-odd signature that is absent here.

**Alternatives.** Charge jumps could hide a small alternation; regular stretches of the map exclude a large one.

**Standard practice.** Adequate for a null stated as 'not observed'.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; Fig. 4a,d; Fig. S2
- **Summary:** Maps and field sweep show no even-odd or 2e structure.

### D-05: broad distribution from charge jumps

**Check.** Abrupt jumps are visible in the deposited sweeps and maps and produce short spacings. The bulk of the spread and the 'trapped charges in oxides' origin are not tested; the paper hedges with 'likely'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e; C-001
- **Would settle it:** Repeat sweeps over the same range to separate static disorder from switching.
- **Summary:** Jumps are seen; their origin and share of the width are untested.

### D-06: consistent with a soft gap

**Check.** A low-lying odd-parity excitation E0 small against E_C removes 2e periodicity [C-003], and the island suppression is soft (Fig. 4c). Worded as consistency, with other causes listed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-003
- **Summary:** Consistent with the cited parity framework.

### D-07: leads as quasiparticle source

**Claim (verbatim).** See registry (Sec. III).

**Internal evidence.** None beyond the citation.

**Literature.** [35] studies all-superconducting single-Cooper-pair transistors and attributes poisoning to non-equilibrium quasiparticles in superconducting leads; it reports that others used normal-metal pieces to filter them [C-004]. A superconducting island with two normal-metal leads has shown 2e-periodic current at low bias [C-005].

**Alternatives.** With normal leads, parity is set by the island's lowest excitation against E_C, as the paper's preceding sentences say.

**Standard practice.** Cite a source on normal-lead islands (P-5).

**Strongest reading.** Quasiparticles poison parity; whether the normal leads add to this here is speculation, and normal leads do not by themselves forbid 2e periodicity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-005
- **Would settle it:** Comparison with a co-grown island with superconducting leads.
- **Summary:** [35] concerns superconducting leads; normal-lead islands have shown 2e periodicity.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
