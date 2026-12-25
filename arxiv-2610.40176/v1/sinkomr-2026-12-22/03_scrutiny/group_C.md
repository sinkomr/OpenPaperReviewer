# Group C: Lattice baseline and magnetic entropy

Reviewer's recalculation used below: Eqs. 3-5 were summed numerically (60^3 points per octant) with the paper's parameters. It reproduces the Fig. 1 baselines (PrB6, 12.1 meV: 7.01 J/(K mol) at 30 K; LaB6: 1.11 at 20 K).

### C-01: LaB6 fit

**Check.** The fit line follows the LaB6 data in Fig. 1, and Ref. [28] reports 14.6 and 44.5 meV (C-005). 14.6/13.6 = 1.07, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-005
- **Summary:** Reproduced by the reviewer and consistent with the earlier publication.

### C-02: INS-based estimates of the rattling energy

**Check.** Solving Eq. 6 with ħΩ0* = 44.2 meV and m/M = 2.137 gives 10.87 and 11.49 meV for 10.2 and 10.7 meV. The input energies of Refs. [25], [26] were not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The arithmetic reproduces.

### C-03: The entropy determination is detailed

**Claim (verbatim).** "…enable a detailed determination of the thermal variation of the magnetic entropy." (Abstract)

**Internal evidence.** Latent heats are measured and the baseline is modelled. But ħω0 for PrB6 is chosen using the PrB6 data themselves (12.1 meV, outside the INS estimates 10.9-11.5) so that the baseline does not overshoot above 25 K (p. 14). No uncertainty band is given on Smag.

**Literature.** The same approach was used for CeB6 (C-004).

**Alternatives.** Other baselines: the reviewer's recalculation gives an entropy of the baseline between 6.8 and 30 K of 2.15 (12.1 meV), 2.44 (11.5) and 2.78 J/(K mol) (10.9). The last overshoots the data.

**Standard practice.** Show Smag for a range of baseline parameters (P-23, P-11).

**Strongest reading.** Smag below about 15 K is well determined (baseline small). Above about 20 K it depends on the tuned parameter at the level of a few tenths of J/(K mol).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 14-15, Figs. 1, 4
- **Would settle it:** Smag curves with uncertainty for ħω0 across the admissible range, or an independent PrB6 phonon determination.
- **Summary:** Detailed at low temperature; above about 20 K it rests on a parameter tuned on the same data.

### C-04: Doublet-like entropy just above TN

**Claim (verbatim).** "Immediately above… (TN = 6.7 K), the magnetic entropy per Pr3+ is close to that of a doublet…" (Abstract)

**Internal evidence.** Fig. 4: 5.85 ± 0.1 J/(K mol) at 6.8 K against R ln 2 = 5.76 and R ln 3 = 9.13. The baseline there is 0.02 J/(K mol), so it does not enter. The 0.3 offset from SCEF at high T could shift this value. Anchoring instead at R ln 3 at 30 K and subtracting the measured rise gives 6.2 J/(K mol) (6.2-6.8 across the three baselines, the upper end from the overshooting one).

**Literature.** The triplet ground state is taken from Ref. [12], not opened; Ref. [2] also lists PrB6 among hexaborides with less paramagnetic entropy than the triplet implies (C-003).

**Alternatives.** The entropy deficit itself can arise from short-range order; that bears on the cause (F-01), not on the value.

**Standard practice.** P-23.

**Strongest reading.** As claimed: roughly 5.9-6.5 J/(K mol), far below R ln 3.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The deficit survives a change of anchor and baseline.

### C-05: More than 30 K needed to reach R ln 3

**Claim (verbatim).** "Temperatures in excess of 30 K are required to reach the entropy of the threefold-degenerate ground state." (Abstract)

**Internal evidence.** Fig. 4: 8.6 at 20 K, 8.76 at 25 K, 8.81 at 30 K, then flat near 8.8 to 40 K, never reaching 9.13 until the excited levels contribute. The curve has levelled off by about 25 K. The flatness from 30 to 40 K follows from tuning the baseline to the data there.

**Literature.** Not applicable. The Discussion itself speaks of the triplet value "at 30 K" (p. 21), against "in excess of 30 K" in the Abstract.

**Alternatives.** A different ħω0 moves S(30 K) - S(20 K) by several tenths, comparable to the remaining rise.

**Standard practice.** P-11.

**Strongest reading.** The entropy is still well short of the plateau at 10 K (7.4) and recovers most of it by 20-25 K; the temperature at which R ln 3 is "reached" is not resolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 4, pp. 14-15, p. 21
- **Would settle it:** Smag(T) with a baseline fixed independently of the PrB6 data.
- **Summary:** Recovery is gradual; the "in excess of 30 K" threshold depends on the tuned baseline and offset.

### C-06: Consistency with the CEF scheme above 30 K

**Claim (verbatim).** "above 30 K, the experimental magnetic entropy is consistent with the published CEF level scheme…" (p. 15)

**Internal evidence.** Smag runs parallel to SCEF with a 0.3 J/(K mol) offset. The reviewer's CEF calculation reproduces SCEF. But the parallelism between 30 and 60 K is largely set by choosing ħω0 and adding the same CEF Schottky term to the baseline.

**Literature.** Ref. [12] scheme, not opened.

**Alternatives.** Any baseline tuned to the high-temperature data would give agreement.

**Standard practice.** P-7: a test should not use what it tests.

**Defence.** The paper states both the adjustment of ħω0 (p. 14) and the 0.3 J/(K mol) offset (p. 15), but still lists the agreement as a conclusion (p. 15).

**Strongest reading.** A baseline exists, with a plausible ħω0, under which the data agree with the scheme to within 0.3 J/(K mol).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 14-15
- **Would settle it:** Same as C-05.
- **Summary:** The agreement above 30 K is largely by construction, so it is not an independent check.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05
- Registry changes made in this phase: none
