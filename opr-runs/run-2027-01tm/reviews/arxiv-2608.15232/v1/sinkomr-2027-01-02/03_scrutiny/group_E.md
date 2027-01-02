# Group E: Mechanism and significance

### E-01: spin current from surface states

**Claim (verbatim).** "highlighting efficient spin-current generation from the topological surface states." (Abstract)

**Internal evidence.** The support is the larger value with Bi2Se3 and the low-temperature rise; the rise is unresolved (C-04). No thickness series, Fermi-level tuning, angle-resolved or transport data identify surface states, and the buffer covers the surface with a metal.

**Literature.** Wang et al. [C-005] attributed a large low-temperature rise in Bi2Se3/CoFeB to surface states from its temperature dependence, torque direction, an out-of-plane torque and current-distribution analysis, with CoFeB in direct contact; that does not transfer to a stack with a Ta interlayer.

**Alternatives.** Bulk spin Hall effect of the conducting Bi2Se3; Rashba states at the interface; reaction or intermixing between Ta and Bi2Se3; growth-induced changes of the MML on the terraced film; thermal signals from Bi2Se3. None is tested.

**Standard practice.** Surface-state attribution needs thickness or gating dependence and exclusion of bulk and thermal contributions (P-7, P-9).

**Strongest reading.** Stacks grown on Bi2Se3 show a larger damping-like signal. The attribution to surface states is not shown in any narrower form; the larger signal with Bi2Se3 is a different claim, judged in C-03 and E-03.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4d; C-005
- **Would settle it:** Bi2Se3 thickness series (or Bi2Se3 replaced by a trivial conductor of equal resistance), with thermal contributions measured.
- **Summary:** No measurement separates surface states from bulk, interface or multilayer sources.

### E-02: partial attenuation

**Claim (verbatim).** "consistent with partial attenuation of spin transmission through the buffer." (Abstract)

**Internal evidence.** 5 against 8 mT per 1e12 A/m^2.

**Literature.** Ta's own current-induced field is sizeable and thickness dependent [C-003]; a diffusion length near 2 nm is quoted in [C-004].

**Alternatives.** (i) Ta carries 33-37 % of the current with 10 nm and its torque has the opposite sign, so it cancels part of the signal. (ii) Current density in Bi2Se3 per device current drops from 0.47 to 0.40 (C-06). (iii) Different magnetic state of the MML on thicker Ta. With 10 nm Ta, diffusion alone would leave about 0.7 %, not 60 %.

**Standard practice.** A buffer-thickness series with a Bi2Se3-free twin (P-18).

**Strongest reading.** The thicker buffer goes with a smaller signal; attenuation may contribute but is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; C-003; C-004
- **Would settle it:** Ta-thickness series with and without Bi2Se3.
- **Summary:** The drop can also come from current redistribution and Ta's own torque; it is far smaller than diffusive attenuation predicts.

### E-03: TI currents dominate

**Claim (verbatim).** "These observations underscore the dominant role of TI-derived spin–momentum-locked currents in driving large damping-like torques" (Abstract)

**Internal evidence.** The closest twin comparison, Bi2Se3/Ta(2)/MML against SiO2/Ta(2)/MML (about 8 against 1.4-2.7), shows that the Bi2Se3 stack has the larger signal. That supports a Bi2Se3-related source dominating this stack.

**Literature.** Not needed.

**Alternatives.** The substrates differ (sapphire/Bi2Se3 against SiO2), so growth, terraces, interface reaction and thermal gradients change together; bulk and interface mechanisms are open (E-01).

**Standard practice.** P-7, P-9.

**Strongest reading.** Bi2Se3-containing stacks show a damping-like field several times that of the controls; its microscopic origin is not identified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** A control with a non-topological conductor of matched resistance in place of Bi2Se3.
- **Summary:** Adding Bi2Se3 raises the signal, but 'spin-momentum-locked currents' as the mechanism is not shown.

### E-04: origin of the rise

**Claim (verbatim).** "This behaviour likely reflects the combined influence of the emergence of topological surface states (TSS) and the increased current shunting through the Bi2 Se3 layer as the temperature decreases." (Discussion, p. 15)

**Check.** C-04 finds no resolved rise. The surface states of Bi2Se3 exist up to room temperature; what changes on cooling is the share of conduction they and the bulk carry, which is not measured here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 4d
- **Would settle it:** A resolved rise, then a separation of surface and bulk conduction.
- **Summary:** The behaviour to be explained is not resolved, and surface states do not 'emerge' on cooling.

### E-05: intrinsic efficiency larger

**Claim (verbatim).** "implying that the intrinsic SOT efficiency of the TI is significantly larger than the nominal values extracted from the device-level current density." (Discussion, p. 14)

**Check.** J in Bi2Se3 over device average is f t_total/20 nm = 0.47-0.59 for the thin-Ta stack, so a torque wholly due to Bi2Se3 would be about 1.7-2.1 times larger per its own current. Its origin is not established (E-01). The text states 30-35 %; Fig. 2b gives 28-35 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Source separation (E-01).
- **Summary:** Holds by about a factor 2 only if the whole torque comes from Bi2Se3.

### E-06: exceptionally large torques

**Claim (verbatim).** "Beyond their fundamental significance, the exceptionally large torques observed here hold strong promise for technological applications" (Discussion, p. 15)

**Internal evidence.** No efficiency is computed; M_s is not given. The paper itself calls the values comparable to similar heterostructures (pp. 13-14). Estimate: ref 22 [C-004] gives M_s = 600 emu/cc for CoB plus 8 uemu/cm^2 per Pt interface, so M_s t = 6 x 0.6 nm x 600 kA/m + 6 x 8e-5 A = 2.6e-3 A. Then xi = (2e/hbar) M_s t (B_DL/J) = 3.0e15 x 2.6e-3 x 7.7e-15 = 0.06 at 290 K and 0.10 at 15 K (0.12-0.20 if B-01 applies). Per current in Bi2Se3 it is about twice as large.

**Literature.** Bi2Se3/CoFeB reached a torque ratio of about 0.42 below 50 K [C-005].

**Alternatives.** M_s of these films may differ; xi scales linearly with it.

**Standard practice.** Report xi, resistivity and power per torque when claiming application promise (P-11).

**Strongest reading.** The Bi2Se3 stack gives a moderate damping-like torque, larger than this paper's controls.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; C-004; C-005
- **Would settle it:** Measured M_s and a computed efficiency compared with published values.
- **Summary:** No efficiency is given; an estimate of about 0.06-0.1 is well below the 0.42 reported for Bi2Se3/CoFeB.

### E-07: agreement with literature

**Claim (verbatim).** "Taking current shunting into account, the measured torque values are comparable to those reported for similar ferromagnet/non-magnet heterostructures in the literature." (Discussion, pp. 13-14)

**Check.** Six references are cited without a single number, system or shunting conversion. The references were not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 13-14
- **Would settle it:** A table of literature values on the same normalization.
- **Summary:** No literature values or conversion are given, so the comparison cannot be tested.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
