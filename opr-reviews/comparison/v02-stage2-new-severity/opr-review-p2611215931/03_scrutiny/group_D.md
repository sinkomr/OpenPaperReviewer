# Group D: Programmable remanent phase bias (Fig. 5, End Matter A)

### D-01: The remanent phase bias can be programmed; operation as a Josephson phase battery

**Claim (verbatim).** "Controlled excursions of the axial magnetic field further allow the remanent phase bias to be programmed at zero applied field, enabling operation as a Josephson phase battery" (p. 2; End Matter A)

**Internal evidence.** Fig. 5b shows the difference phi_0^- - phi_0^+ between zero-field readouts after a negative and a positive excursion of equal magnitude H_D. It grows from about 0 (H_D <= 5 mT) to 0.2 pi (10 mT), 0.31 pi (20 mT), 0.38 pi (30 mT) and saturates at 0.41 +- 0.03 pi above 40 mT (reading +-0.03 pi, error bars similar). So the magnitude of the difference does depend continuously on the excursion, which supports "magnitude programmed by magnetic history" for the difference between two states. Not shown: each remanent phase on its own as a function of H_D, the stability in time, repeatability over write cycles, and operation at any gate voltage other than V_BG = 10 V, V_PG = 5 V. The saturated value (about 0.4 pi) is about half the branch separation at zero field in Fig. 2c (0.78 pi, C-05). The first measurement in the protocol follows a +200 mT saturation; whether successive excursions are independent of order is not tested.

**Literature.** The term and the effect were reported in an InAs nanowire SQUID by [20] (C-012): a charging and discharging loop with a remanent phase offset (about pi total change) set by the history of an in-plane field. The present paper cites [20] only among general phi_0 observations. The platform here (epitaxial EuS) is different; the phenomenon is not new.

**Alternatives.** Same as C-04: loop flux from trapped vortices after the +200 mT saturation and the 1 degree tilt, and reference-junction contributions. A purely magnetic origin is likely but not shown.

**Standard practice.** For a battery: retention over time (hours), cycling, and a statement of the write protocol (P-18, P-20); none beyond a single readout.

**Strongest reading.** The zero-field interference phase takes two values separated by up to about 0.4 pi, selected by the sign of the preceding field excursion, with the separation set by the excursion size up to saturation at about 30-40 mT.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 5a,b; paper: Fig. 2c; C-012
- **Would settle it:** time-resolved retention and repeated write cycles of each individual remanent phase, with a nonmagnetic control loop.
- **Summary:** A history-selected remanent state is shown once, with continuous dependence on excursion; retention, repeatability and the sensible absolute bias are not.

### D-02: Phase difference evolves continuously with excursion magnitude

**Check.** Fig. 5b shows eight points with a monotone rise then saturation; the first two points (1 and 5 mT, about 0.05 pi and 0.01 pi) are within error of zero. Error bars about +-0.03 pi. The sentence as written is a description of the plot; its magnitude is affected by the C-05 inconsistency but not its shape.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted difference rises smoothly and saturates; its size differs from Fig. 2c.

### D-03: Consistent with a gradual reconfiguration of the EuS magnetisation

**Check.** A hedged consistency statement. The saturation field of about 30-40 mT in Fig. 5b matches the saturation of the plateaus in Fig. 2c and the coercive-field scales (20-30 mT) reported for EuS hybrid wires ([41], [44]). No magnetometry or micromagnetic data for this device are shown, and trapped flux would also depend continuously on excursion size, so "consistent with" is satisfied but not discriminating.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The statement is only of consistency, which the data meet; it does not rule out loop flux.

### D-04: Write operation, remanent bias persists after removal of the field

**Check.** Each readout in Fig. 5a is taken at H_par = 0 after the field has been returned from the excursion; an H_perp sweep takes of the order of minutes, so persistence over at least that time is implied but not stated. "Setting a remanent phase bias" is the same relative-phase quantity as in C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Persistence over one readout is evident; longer retention is not tested.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (H-02)
- Registry changes made in this phase: none
