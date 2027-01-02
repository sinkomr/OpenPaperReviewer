# Group C: Period dependence and FQAHE

### C-01: null at 8.8 nm

**Check.** Fig. 2N: the peak stays at 12 mV with scatter of about ±0.5 mV over 22 nm, far below the 12–20 mV seen in large-period devices. One R4G device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A clear, sensitive null in device A1.

### C-02: modulation vanishes below ~10 nm

**Claim (verbatim).** "this modulation vanishes below a ~10 nm moiré period" (Abstract; p. 5, Fig. 2O)

**Internal evidence.** Fig. 2O: R4G at 7.7, 8.3, 8.8 and 9.95 nm gives 0.6–1.0 mV; R4G at 10.5 and 13.6 nm gives 10.7 and 7.5 mV. All R5G points are at 12.0 nm or above (4.3–21.3 mV). So the zero side of the threshold is R4G only, and the step is fixed by two R4G devices, 9.95 and 10.5 nm. Layer number and period are confounded across the full set. Near equal period the values spread widely (4.3 at 12.0 nm, 15.7 ± 2.9 at 12.1 nm; 12.2 at 14.2, 19.6 at 14.3 nm). The plot does not show whether points are devices or regions, and error bars are undefined.

**Literature.** Lattice relaxation in graphene/hBN sets in near a 10 nm period [C-010], so a threshold there is plausible. Transport finds the Chern states weakening with shorter period, at layer-dependent values [C-004, C-005].

**Alternatives.** Layer number, hBN orientation (not stated; it changes the moiré strength [C-014]), bottom-gate or doping state and sample-to-sample strain all vary between points and could contribute.

**Standard practice.** Points for R5G below 12 nm, a stated orientation, the number of devices and a definition of the offset (P-4, P-9, P-11).

**Strongest reading.** In the R4G series, no offset above about 1 mV is seen at periods up to 10 nm, and offsets of 7–11 mV appear at 10.5 and 13.6 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2O, p. 5; C-014
- **Would settle it:** R5G devices below 10 nm, and more R4G devices between 9.5 and 11 nm, with orientation identified.
- **Summary:** The threshold is shown for R4G only, on few devices; R5G has no data below 12 nm.

### C-03: FQAHE only in aligned devices above ~10 nm

**Check.** The pentalayer report gives a period of about 11.5 nm [C-001]; the tetralayer twist angle is about 0.55 deg [C-002]; hexalayer devices are at 0.17–0.22 deg [C-003]. All are above 10 nm. 'Exclusively' describes the literature the paper cites.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cited reports are consistent with the summary.

### C-04: FQAHE on the moiré-distant side

**Check.** Stated in [C-001] and [C-002] for the reported devices, and confirmed with controlled orientation by [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Well documented.

### C-05: same threshold as the FQAHE

**Claim (verbatim).** "the same threshold below which the FQAHE is absent." (Abstract; p. 5)

**Internal evidence.** The paper's side of the comparison is Fig. 2O (see C-02). It gives no transport data and no value with uncertainty for the FQAHE side.

**Literature.** The three cited works report positive FQAHE observations at periods of roughly 11.5 nm and above [C-001, C-002, C-003]; none maps where the effect disappears. Later systematic work finds fractional states in tetralayer devices only at twist angles below 0.66 deg (period above about 12 nm), and an unquantized anomalous Hall state at 9.9 nm in a pentalayer device [C-004]. In hexalayer devices the integer Chern state at ν = 1 persists below 1.1 deg, and the fractional states need smaller angles [C-005].

**Alternatives.** Two quantities that both weaken as the period falls can appear to share a threshold without a common cause; the FQAHE also depends on D, layer number, temperature and disorder.

**Standard practice.** A threshold comparison needs both thresholds measured, with uncertainties, for the same layer number (P-6).

**Strongest reading.** Every reported FQAHE device has a period above about 10 nm, which is at or above the period where this paper sees offsets.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** C-001; C-002; C-003; C-004; C-005
- **Would settle it:** Transport and STS on devices spanning 9–13 nm with the same layer number and orientation.
- **Summary:** No FQAHE threshold at 10 nm is established; available systematics put fractional states at longer periods.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05
- Registry changes made in this phase: none
