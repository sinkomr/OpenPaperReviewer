# Group C: Electric-field-switched nonlocal voltage

### C-01: Electric-field control

**Claim (verbatim).** "Here, we report electric field control of spin-charge conversion in the topological insulator Bi2 Te3 with the antiferromagnetic multiferroic BiFeO3 , employing a nonlocal spin transport device." (Abstract; title; Fig. 3B)

**Internal evidence.** Fig. 3B: V follows a hysteresis loop with remanent difference 3–4 µV on a ≈56.6 µV background, error bars ≈0.2 µV. Fig. 3C: ΔV is linear and odd in current (≈11 µV/mA). Published Fig. S9 [C-009]: the loop inverts on reversing current, although the raw voltage stays positive (about 56 and 94 µV). Fig. S10: a second-harmonic loop of only ≈0.13 µV at 400 µA, so a switchable thermal part is small. The P–E loop is of a capacitor device.

**Literature.** In nonlocal magnon transport the electrically driven signal is linear in current and the thermal one quadratic; harmonic separation is the usual test [C-008]. Electric-field control of magnon signals in BiFeO3 with other electrodes is in the literature [C-001].

**Alternatives.** (1) Leakage from injector to detector through BiFeO3, whose conduction may differ between polarization states: odd in current and hysteretic; not excluded (C-05). Against it: the signal falls for thin, resistive films, where leakage would be expected to raise it at equal current; the currents used for those films are not stated. (2) Thermal: excluded for the odd part. (3) Polarization-dependent interface charging of Bi2Te3: changes resistance, and would modulate a leakage signal; not tested.

**Standard practice.** No control device, no spacing dependence of the Bi2Te3 signal (Fig. 3D points scatter by about 40× at 2 µm), device count not stated (P-20, P-22). What the field controls is the nonlocal voltage; conversion efficiency is not separated from magnon transmission.

**Strongest reading.** A nonvolatile, electric-field-switchable, current-odd nonlocal voltage in a Bi2Te3/BiFeO3 device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, 3C; C-009; C-008
- **Would settle it:** First-harmonic current-reversed measurement with spacing dependence and measured BiFeO3 leakage resistance in both polarization states, plus a non-spin–orbit control electrode.
- **Summary:** A hysteretic, field-switchable, current-odd nonlocal voltage is shown; its attribution to magnon-mediated spin-charge conversion lacks key controls.

### C-02: Voltage follows polarization exactly

**Claim (verbatim).** "The VSCC exactly follows the ferroelectric polarization, which is indicative of the electric-field-controlled spin transport." (p.10, Fig. 3B)

**Internal evidence.** Read from Fig. 3B: on the down-sweep the voltage crosses mid-level near −165 kV/cm and P crosses zero near −210 kV/cm; up-sweep values agree within reading error.

**Literature.** None needed.

**Alternatives.** Different devices or pulse versus continuous-loop timing explain a shift.

**Standard practice.** The two quantities were measured differently.

**Strongest reading.** The voltage correlates with polarization state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3B
- **Would settle it:** P–E and voltage on the same device, overlaid with switching fields quoted.
- **Summary:** Both are hysteretic with the same sense, but the switching fields differ by about 45 kV/cm on one branch.

### C-03: Data free of field artifacts

**Claim (verbatim).** "Therefore, the data are free of artifacts due to the electric field." (p.10)

**Internal evidence.** Readout at zero applied field for 10 s after a pulse (published Fig. S5 [C-009]).

**Literature.** None needed.

**Alternatives.** Relaxing polarization or injected charge, and state-dependent leakage, persist at zero field.

**Standard practice.** No wait-time dependence.

**Strongest reading.** No applied-field pickup is present during readout.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.10; C-009
- **Would settle it:** Time dependence after poling and leakage resistance in each state.
- **Summary:** Remanent readout removes displacement current under bias, not trapped charge or polarization-dependent leakage.

### C-04: Sign reversal with current

**Check.** Fig. 3C and published Fig. S9 [C-009]. This excludes a purely Joule-heating origin of the switchable part. The preprint points to a "Fig. 5" that does not exist (Cosmetic).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3C; C-009
- **Summary:** ΔV is linear and odd in current, and the loop inverts when current is reversed.

### C-05: Leakage excluded

**Claim (verbatim).** "The resistance of the magnonic medium BiFeO3 is of the order of GΩ, which protects against any charge current leakage to the detector." (p.10)

**Internal evidence.** No measurement of the resistance is shown. Order-of-magnitude calculation (reviewer's, assumes a 24 nm wire like the 12–70 nm films): ρ ≈ 5 µΩ·m gives ρ/t ≈ 200 Ω per square and 100/1.5 = 67 squares, R ≈ 14 kΩ. At 0.7 mA the injector spans ≈10 V; across 1 GΩ up to ≈10 nA can flow; if that current ran along the detector it would give ≈0.1 mV, above the 4–8 µV signal. The real fraction depends on grounding and could be far smaller; the result scales inversely with the gap resistance.

**Literature.** No outside source is needed.

**Alternatives.** Ferroelectric films often conduct differently in the two states (speculation for this film).

**Standard practice.** P-28.

**Strongest reading.** Leakage is limited, not shown to be negligible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.10; Fig. 2B; Methods device dimensions
- **Would settle it:** Measured injector–detector resistance in both polarization states and the leakage-induced detector voltage.
- **Summary:** A GΩ value alone does not bound leakage voltage below a microvolt signal; no leakage measurement is shown.

### C-06: Second harmonic shows thermal magnons

**Claim (verbatim).** "The corresponding data is presented in Fig. S10 and is consistent with the presence of thermally generated magnons in the BFO/Bi2 Te3 heterostructure." (p.10, Fig. S10)

**Internal evidence.** Published Fig. S10 [C-009]: V2ω loop of ≈0.13 µV on −8.7 µV at 400 µA.

**Literature.** Second harmonic carries the Joule-driven signal [C-008].

**Alternatives.** A switchable Seebeck-type voltage in the electrode would also appear at 2ω.

**Standard practice.** The schematic shows Bi2Te3 electrodes; the caption says Pt injector and Pt strip.

**Strongest reading.** A small polarization-dependent thermal signal exists in the measured device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** State the device; give first- and second-harmonic data on the same Bi2Te3 device.
- **Summary:** A hysteretic 2ω loop is shown, but the caption describes Pt injector and detector, so which device it is remains unclear.

### C-07: Ferroelectricity unchanged for thin electrodes

**Claim (verbatim).** "The ferroelectric hysteresis remains the same at lower Bi2 Te3 thicknesses (Fig. S4), which reflects the robust ferroelectric and, consequently, the antiferromagnetic state in BiFeO3 ." (p.13)

**Internal evidence.** Published Fig. S8 [C-009]: remanent ±50–60 µC/cm² for both; shapes differ, attributed to series resistance.

**Literature.** None needed.

**Alternatives.** Polarization switching does not by itself show the antiferromagnetic order is unchanged after patterning.

**Standard practice.** The preprint cites Fig. S4, which in the published supplement is magnetoresistance.

**Strongest reading.** BiFeO3 switches under 5 and 25 nm electrodes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** Magnetic imaging or dichroism under the electrodes.
- **Summary:** Loops at 5 and 25 nm have similar remanent polarization; the antiferromagnetic state is not measured.

### C-08: Sign reflects Fermi-surface shift

**Claim (verbatim).** "Therefore, the sign reversal of VSCC directly reflects the reversal of the Fermi-surface shift and induced spin polarization." (p.18, Methods 0.2)

**Internal evidence.** Eq. 9 follows from V = ηI for any η. Methods 0.3 says the reversal may come from surface helicity or competing surface and bulk mechanisms.

**Literature.** None needed.

**Alternatives.** Bulk inverse spin Hall effect, or resistive leakage, is equally odd in I.

**Standard practice.** The paper states the ambiguity in the next section.

**Strongest reading.** The switchable voltage is linear-response in current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.18, Methods 0.3
- **Would settle it:** A measurement whose sign differs between surface and bulk conversion, such as gating through the Dirac point.
- **Summary:** Any linear conversion is odd in current, so oddness does not identify the surface Fermi shift.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
