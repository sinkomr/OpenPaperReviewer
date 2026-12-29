# Group E: Control and DAQ software

### E-01: Modular software over all instruments

**Check.** Fig. 7a shows the five instrument types in one dashboard. The switches, attenuator and phase shifter are not instruments in this list (see D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Screenshots show the listed instruments under one interface; code is not available.

### E-02: Reuse across instruments

**Claim (verbatim).** "the same modular approach has already been reused across 10 instrument types in this and related setups at our institute" (Sec. 3, p. 6)

**Internal evidence.** Asserted; neither code nor the list of the ten types is given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3, p. 6
- **Would settle it:** Publish the code or list the types.
- **Summary:** No list or code is supplied.

### E-03: Web monitor survives restarts

**Claim (verbatim).** "This decoupling keeps the remote monitor operational and the measurement history intact even if the desktop application is restarted, the operator is away, or the control PC is power-cycled" (Sec. 3, p. 6)

**Internal evidence.** Persistence of the history and independence from the GUI process are plausible from the design. The database is described as local SQLite, and the paper does not say the web server and database run on another machine; if they run on the control PC, a power cycle stops the monitor.

**Standard practice.** State the host of the web server and database.

**Strongest reading.** History persists and the web front end is independent of the GUI process.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 6
- **Would settle it:** A deployment diagram.
- **Summary:** With a local SQLite database, nothing shows the monitor stays up while the control PC is off.

### E-04: Temperature history recorded

**Claim (verbatim).** "The same database also supports long-term recording to track temperature stability and uniformity across the conduction-cooling chain." (Sec. 3, p. 6; Fig. 7b)

**Internal evidence.** Fig. 7b shows two days of four temperature traces near 300, 360, 380 and 385 K. These are not cryogenic temperatures and are not explained; the channels may be test inputs or uncalibrated sensors. The logging function is shown, its use on a cooling chain is not.

**Standard practice.** Label the channels and sensor calibration.

**Strongest reading.** The software logs multi-channel temperature histories.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b, Sec. 2.1
- **Would settle it:** A labelled cooldown log.
- **Summary:** Logging is shown; no conduction-cooling chain was recorded.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
