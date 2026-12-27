# Scrutiny, group F: Context, novelty and prediction

### F-01: Typical monolayer pinning factor in the literature

**Claim (verbatim).** "previous studies on monolayer transition metal dichalcogenide (TMD) field-effect transistors have reported that S is typically around 0.1." (Introduction, p. 3)

**Internal evidence.** Refs. 11 and 23 are the same paper, as are 13 and 16.

**Literature.** Kim et al. report S = 0.11 for monolayer MoS2 [C-006]. Ref. [11] used 10 nm MoS2 flakes, not monolayers [C-007]; refs [13]/[16] studied natural MoS2 by conducting AFM and give about 0.3 on pristine regions [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable. Items: P-8.

**Strongest reading.** Values near 0.1 are reported for monolayer devices, not by all the cited works.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-005
- **Would settle it:** Cite only monolayer studies.
- **Summary:** True of some cited work; other references cited are not monolayer studies.

### F-02: Intrinsic pinning keeps S below 0.4

**Claim (verbatim).** "Intrinsic FLP, primarily governed by the interface between the top-layer TMD and metals,22 constrains S to values below 0.4.16" (Introduction, p. 3)

**Internal evidence.** The paper's own WSe2 WF fit (0.84) and Fig. 1a slopes are relevant: the former exceeds 0.4.

**Literature.** Bampoulis et al. measured about 0.3 on pristine natural MoS2; no 0.4 bound was found in the part read [C-005]. Liu et al. report barriers approaching the Schottky-Mott limit for laminated metals [C-008], so the bound is not general.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable. Items: P-8.

**Strongest reading.** Deposited-metal contacts in the cited study show S of about 0.3 or less.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-008
- **Would settle it:** Limit the statement to deposited contacts and the system measured.
- **Summary:** One measurement of about 0.3 does not set a general bound, and laminated contacts exceed it.

### F-03: The eWF is introduced by this work

**Claim (verbatim).** "we introduce and adopt the effective work function (eWF), precisely defined as WM/2D = WM - ΔVS." (Introduction, p. 3)

**Internal evidence.** The definition and relation are given. No earlier definition of this quantity is credited at this point, although p. 2 does attribute an 'effective' metal work function through dipole screening to ref. 5.

**Literature.** Farmanbar and Brocks define the potential step as WM - WM|MoS2 and write the electron barrier as WM - chi - ΔV with ΔV = WM - WM|MoS2, that is WM|MoS2 - chi [C-001, Eqs. 3-4], which is the eWF and A-01. Gong et al. describe metal work-function modification by the interface dipole [C-003]. Both are in the paper's reference list.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable. Items: P-8.

**Strongest reading.** The paper adopts a known quantity and names it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-003
- **Would settle it:** Credit the earlier definition and state what is new: the survey and the measurements.
- **Summary:** Cited 2016 work already defines this quantity and writes the barrier with it.

### F-04: Improved predictive capability

**Claim (verbatim).** "This framework, in conjunction with the linear Schottky-Mott relation, improves predictive capabilities in contact engineering." (Abstract; Conclusion)

**Internal evidence.** No prediction is made and then tested. In DFT the eWF comes from the same interface calculation that gives the barrier, so it adds no predictive step; on the experimental side eWF needs the stack to be made, and then follows the WSe2 metal-to-metal trend worse than the clean-metal WF (C-04). The DFT Tables 1 and S1 could serve as a lookup of eWF per metal/TMD pair.

**Literature.** Not needed.

**Alternatives.** A lookup of DFT barriers would predict equally well.

**Standard practice.** A held-out metal predicted before measurement would test it. Items: P-9.

**Strongest reading.** Tabulated DFT eWFs give a compact way to estimate barriers on pristine monolayers.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 3; paper: Table 1
- **Would settle it:** Predict barriers for metals not used in any fit, then measure them.
- **Summary:** No tested prediction; eWF requires the interface calculation or sample that already fixes the barrier.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
