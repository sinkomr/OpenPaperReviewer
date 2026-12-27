# Group D: Geometry and internal field

### D-01: Recipes transfer to longer electrodes

**Claim (verbatim).** "no such dependence is observed for forward switching, which indicates that poling recipes developed for short electrodes can be transferred directly to longer electrodes." (p.15, Fig. 7)

**Internal evidence.** Fig. 7b gives E_C,f = 32 kV/mm for 0.5, 1 and 3 mm electrodes.

**Literature.** No outside source needed.

**Alternatives.** Equality at 1 kV/mm resolution does not test domain duty cycle or uniformity, which define a poling recipe.

**Standard practice.** P-13: one device per length.

**Strongest reading.** Forward coercive field does not change detectably from 0.5 to 3 mm in the devices measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, p.15
- **Would settle it:** Periodic poling of long and short gratings with duty-cycle statistics.
- **Summary:** E_C is unchanged, but poling outcome was not compared.

### D-02: Capacitive and switching currents scale with area

**Check.** Capacitive plateaus in Fig. 7a are about 17.5, 8.5 and 6.4 µA for areas in the ratio 6 : 2 : 1, i.e. ratios 2.7 : 1.3 : 1. The switching peaks scale roughly with area; the capacitive current increases but not in proportion, as expected if pads and cabling contribute.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 7a
- **Would settle it:** Say 'increase with'.
- **Summary:** Capacitive current rises with length but does not scale with area.

### D-03: Voltage drop along electrodes

**Check.** Fig. 7a shows up to about 33 µA for the longest electrode. With 'a few hundred ohms' this is about 10 mV, not below 1 mV. The conclusion that it is negligible against 1.6 kV stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 7a, p.14
- **Would settle it:** Correct the number.
- **Summary:** The bound of 1 mV is exceeded tenfold, without consequence.

### D-04: Finger electrodes raise E_C by about 1 kV/mm

**Claim (verbatim).** "The comparison in Fig. 8 shows that finger electrodes increase the forward coercive field by about 1 kV/mm and broaden the switching transition." (p.19; Abstract "(ii) finger electrodes"; Fig. 8)

**Internal evidence.** Fig. 8: 32.0 against 30.9 kV/mm, a 1.1 kV/mm difference with a stated field resolution of 1 kV/mm. The finger loop starts switching earlier and is broader.

**Literature.** None needed.

**Alternatives.** Device-to-device scatter. In reply, three finger devices of different length all give E_C,f = 32 kV/mm (Fig. 7b), which suggests small forward scatter among finger devices. Only one planar device is shown, and E_C,b varies by 4 kV/mm among the three.

**Standard practice.** P-13, P-5: several devices of each geometry.

**Strongest reading.** In the one comparison shown, the finger device has E_C,f higher by about 1 kV/mm and a broader transition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Fig. 7b, pp.15–16, p.19
- **Would settle it:** Three or more devices of each geometry on the same chip.
- **Summary:** A difference at the 1 kV/mm field resolution, against one planar device, is not yet an established geometry effect.

### D-05: Coplanar geometry raises the coercive field

**Claim (verbatim).** "We identify three contributions to the high coercive fields: … and (iii) the coplanar surface-electrode geometry." (Abstract; p.19; Conclusion)

**Internal evidence.** No measurement varies this factor. Page 19 says the geometry 'likely contributes' via field decay with depth and that the experiments cannot quantify it; it puts the simulated effect at about 1 kV/mm or less. The data offered concern reverse switching, which the paper says does not affect forward poling.

**Literature.** The abstracts of refs. 80 and 19 [C-010, C-011] do not mention the field-decay numbers; full texts were not reachable.

**Alternatives.** The high forward field can arise from ramp rate and field estimate alone.

**Standard practice.** P-5: electrodes on etched sidewalls as the comparison.

**Strongest reading.** A depth-decaying field is expected to raise the applied field needed for full-depth switching, by an amount the paper estimates from simulation as about 1 kV/mm or less; it was not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.19; C-010; C-011
- **Would settle it:** Sidewall versus surface electrodes on the same film and ramp rate.
- **Summary:** The third 'identified' contribution is an expectation, not a measurement.

### D-06: Internal field depends on electrode geometry

**Claim (verbatim).** "the apparent internal field depends on the electrode geometry" (Abstract; p.12; Figs. 7, 8)

**Internal evidence.** E_int = 2.0 (finger) and 3.4 kV/mm (planar); 1, 3 and 2 kV/mm for lengths 3, 1 and 0.5 mm, non-monotonic. Reverse loops do not close and saturate at different levels, so the P = 0 crossing is not the half-switched point: using half the reverse swing gives about 3 and 4 kV/mm (read from Fig. 8).

**Literature.** Ref. 107 on waiting time and asymmetry [C-001] was available only as an abstract.

**Alternatives.** Device-to-device scatter, poling history, and the definition of E_C,b on an open loop.

**Standard practice.** P-13: replicates are absent.

**Strongest reading.** The apparent internal field differs among the devices measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 7, 8, p.12
- **Would settle it:** Replicate devices per geometry, with E_C defined at half of the switched charge.
- **Summary:** Differences are seen, but geometry is not separated from device scatter.

### D-07: Asymmetry is mainly extrinsic

**Claim (verbatim).** "This suggests that the loop asymmetry in TFLN is dominated by extrinsic effects, such as incomplete screening and hindered charge exchange or the measurement methodology, rather than by intrinsic polar defect complexes." (p.12; p.19)

**Internal evidence.** The argument is that a defect field cannot depend on electrodes.

**Literature.** None that settles it.

**Alternatives.** Device-to-device scatter; an intrinsic defect field plus a geometry-dependent part, which can coexist. In reply, bulk 5 mol% MgO:LN shows only 0–0.5 kV/mm (p.12), but film defects from ion slicing or annealing are not excluded. The paper's caveat on p.12 is not carried into p.19.

**Standard practice.** P-6: waiting-time or repeated-cycling series would separate relaxation from fixed defects.

**Strongest reading.** Geometry-related contributions to the asymmetry are plausible; their dominance over defects is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: p.12, Figs. 7, 8
- **Would settle it:** Cycling, waiting-time and annealing series on replicate devices.
- **Summary:** Dominance of extrinsic effects rests on a geometry dependence not yet established.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06, D-07
- Registry changes made in this phase: none
