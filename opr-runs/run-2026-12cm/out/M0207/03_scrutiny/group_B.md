# Group B: Process and capacitor response

### B-01: as-deposited film

**Check.** ED Fig. 3a shows no grain contrast and Fig. 3b shows only TiN reflections before crystallization; ref 26 (abstract) reports seed crystallites at elevated ALD temperature [C-008]. The sparse nanocrystallites are taken from that work and not imaged here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Mostly amorphous as-deposited state shown; recipe is cited.

### B-02: field-driven crystallization below 200 °C

**Claim (verbatim).** "an external field applied to the as-deposited, largely amorphous HZO during device fabrication drives crystallization into the ferroelectric phase at low (< 200°C), process-compatible temperatures." (p. 3; Abstract)

**Internal evidence.** At a 140 °C chuck temperature, Pr rises from about 0 to about 33 µC/cm² with time under field (ED Fig. 1c), C-V changes from a flat 2.2 µF/cm² to a butterfly (ED Fig. 1d), and TEM and GIXRD show crystalline HZO.

**Literature.** Field-induced crystallization of amorphous Hf-rich films was reported before: in ref 17 after a 450 °C nucleation anneal [C-001], and in ref 20 (abstract) [C-002].

**Alternatives.** Heating by leakage and switching current, and thermal crystallization at 140 °C without a field, are not tested by a control. Deposition at 250 °C without crystallization makes the second unlikely.

**Standard practice.** A zero-field sample held at 140 °C for the same time and a temperature estimate would complete the demonstration (P-3); this is optional for the claim as written.

**Strongest reading.** Crystallization under a 2.6 MV/cm bipolar field at a 140 °C chuck temperature is shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; ED Fig. 1c,d; Fig. 3b
- **Summary:** Electrical and structural data show crystallization under field at 140 °C.

### B-03: 80 to 180 °C range

**Claim (verbatim).** "holding the device at a temperature in the range of 80°C to 180°C" (p. 4)

**Internal evidence.** The only temperature with data, captions and methods is 140 °C. No figure shows 80 °C or 180 °C.

**Literature.** Not cited.

**Alternatives.** Not applicable.

**Standard practice.** P-8, P-10: a stated range needs data across it.

**Strongest reading.** EFC is demonstrated at 140 °C.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; ED Fig. 1; Methods p. 16
- **Would settle it:** Pr versus time curves at 80 °C and 180 °C.
- **Summary:** No data at any temperature but 140 °C.

### B-04: saturation time and its dependence

**Claim (verbatim).** "Crystallization reaches saturation on timescales of hundreds of seconds, depending on temperature and frequency" (p. 4)

**Internal evidence.** ED Fig. 1c shows saturation by a few hundred seconds at one condition. No temperature or frequency series is shown. At the 100 s used for EFC samples, Pr there is about 25.5 against about 33 at 500 s, so about 77% of the final value.

**Literature.** Not cited.

**Alternatives.** The 100 s samples may retain untransformed material; not tested.

**Standard practice.** P-8, P-10.

**Strongest reading.** Saturation takes hundreds of seconds at the one condition shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 1c
- **Would settle it:** Kinetics at several temperatures and frequencies.
- **Summary:** Dependence on temperature and frequency is asserted without data; 100 s is short of saturation in ED Fig. 1c.

### B-05: crystallization field versus switching field

**Check.** 2.6 V for crystallization against RTA coercive voltages near 1.3 V and loop saturation by about 2.5 to 3 V (Fig. 1c, ED Fig. 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two fields are comparable in the loops shown.

### B-06: higher remanent polarization

**Claim (verbatim).** "EFC produces a higher remanent polarization (32.2 vs. 19.7 µC/cm2) and a steeper switching slope around the average coercive field in the polarization-voltage hysteresis loop" (p. 4; Abstract)

**Internal evidence.** Loop intercepts read about ±32.5 (EFC) and ±20 µC/cm² (RTA), matching 32.2 and 19.7. Fig. 1e gives switchable polarization of about 57-61 (EFC) and 30-42 (RTA), the same ordering by a wide margin. One capacitor each; no spread given.

**Literature.** Not cited.

**Alternatives.** Leakage inflating a P-V value: the PUND pulses (ED Fig. 2a) show well-separated switching peaks. Device selection: not addressed.

**Standard practice.** P-2, P-10: add the number of capacitors and the scatter.

**Strongest reading.** EFC capacitors shown have clearly higher remanent polarization than the RTA capacitors.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,e
- **Summary:** The difference is large and seen in both PV and pulsed cycling.

### B-07: wake-up complete at 10^6 cycles

**Claim (verbatim).** "this is required to ensure complete polarization “wake-up” of the RTA-processed device" (p. 4; Fig. 1c caption)

**Internal evidence.** In Fig. 1e the RTA switchable polarization is about 40.5 µC/cm² at 10^6 cycles and about 42.5 at 10^8, still rising (500 kHz; the wake-up treatment was at 1 MHz, so the comparison is approximate).

**Literature.** Ref 27 (abstract) describes wake-up itself [C-013].

**Alternatives.** Frequency dependence of wake-up may explain part of the difference.

**Standard practice.** P-8.

**Strongest reading.** 10^6 cycles brings the RTA device close to, about 95% of, its value at 10^8.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-013
- **Would settle it:** Cycle RTA to saturation before comparing.
- **Summary:** The RTA polarization is still rising after 10^6 cycles.

### B-08: narrower switching peak

**Claim (verbatim).** "EFC produces a much narrower switching current peak (0.45 MV/cm vs. 0.75 MV/cm)" (p. 4; Abstract)

**Internal evidence.** Read from ED Fig. 2b,c, the widths are about 0.50 and 0.46 V for EFC (mean 0.48 MV/cm over 10 nm) and 0.87 and 0.72 V for RTA after wake-up (mean 0.80 MV/cm), against 0.45 and 0.75 stated. The stated values are about 7% lower, with a reading uncertainty of about 0.05 V; the fit used is not described.

**Literature.** Not cited.

**Alternatives.** A series resistance or RC limit would broaden the larger-current EFC peak rather than narrow it.

**Standard practice.** P-2, P-5: state the fit, the polarity and the number of devices.

**Strongest reading.** The EFC peak is about 40% narrower than the RTA peak for the capacitors shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 2b,c
- **Summary:** The narrowing is visible in the raw current peaks.

### B-09: 5 nm films

**Check.** ED Fig. 2d shows a square EFC loop for 5 nm at ±1.5 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Loop shown for one 5 nm capacitor.

### B-10: little wake-up or fatigue

**Check.** Fig. 1e: EFC changes from about 57 to 61 µC/cm² (about +8%) up to 10^8 cycles, against about +44% for RTA. Shown to 10^8 cycles only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plotted data over the range shown.

### B-11: 14-day stability

**Check.** ED Fig. 1e: the loops immediately after EFC and after 14 days nearly coincide, with a small shift of the positive coercive voltage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loop retained after 14 days of storage.

### B-12: cycling state of the Fig. 1c loops

**Claim (verbatim).** "Both capacitors were subject to an additional 10⁶ cycles of polarization switching at 1 MHz to ensure complete wake-up." (Fig. 1c caption, p. 9)

**Internal evidence.** Fig. 1c states that both capacitors had 10^6 additional cycles. ED Fig. 2e labels its EFC loop "as-crystallized" and its RTA solid loop "after wake-up (10^6 cycles)". The EFC curve of the two panels is the same trace: after normalizing each to its own extent, 95% of pixels lie within 0.5% of the axis span of the other curve, including the small step at 0 V. Cycling changes the EFC polarization by several per cent (Fig. 1e), so two measurements in the two states would not coincide this closely.

**Literature.** Not cited.

**Alternatives.** Both panels could replot one measurement, in which case one label is wrong.

**Standard practice.** P-9.

**Strongest reading.** The two panels show one EFC measurement.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c; ED Fig. 2e
- **Would settle it:** State which cycling state the EFC loop was measured in.
- **Summary:** The same EFC loop is labelled both as-crystallized and after 10^6 cycles.

## Group B summary

- Verdicts: 8 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-06, B-08
- Registry changes made in this phase: added B-12
