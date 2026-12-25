# Group F: Kinetic inductance and significance

### F-01: kinetic inductance and significance

**Check.** Eq. (3) follows from LK = R h/(2 pi^2 Delta) at T << Tc [C-001]. Ref. 15 is listed as Appl. Phys. Lett. 96, 122501; the record with that title and authors is Nanotechnology 21, 445202.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III F, Eq. (3)
- **Summary:** The cited authors' work gives the same expression (venue in the reference list is wrong).

### F-02: kinetic inductance and significance

**Claim (verbatim).** "For the films with x = 0.27–0.32 and d ≈ 5–6 nm, the measured sheet resistance is approximately 200–360 Ω/□." (Sec. III F)

**Internal evidence.** Fig. 1 (read at 400 dpi, +-5 ohm/sq): x = 0.27: 312; x = 0.31: 326, 359, 474. The only point near 200 is at x = 0.23 (208).

**Alternatives.** A different, unlisted set of films.

**Standard practice.** P-2.

**Strongest reading.** Those films have R-square of about 310-470 ohm/sq.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Would settle it:** The R-square values used.
- **Summary:** Fig. 1 shows 312, 326, 359 and 474 ohm/sq in that composition window, none near 200.

### F-03: kinetic inductance and significance

**Claim (verbatim).** "Eq. (3) yields LK ≈ 42–79 pH/□." (Sec. III F; Sec. IV)

**Internal evidence.** LK = hbar R/(pi Delta). R = 200, Delta = 0.99 meV: 42 pH; R = 360, Delta = 0.95 meV: 79 pH. With R = 312 and 474 from Fig. 1: 66 and 104 pH/sq.

**Alternatives.** Delta/kTc above 1.76 would lower LK; a thin-film Tc below the thick-film value would raise it. Neither is measured.

**Standard practice.** LK measured, for example from a resonator, or R just above Tc with thin-film Tc (P-10).

**Strongest reading.** As written the figures do not hold. Narrower statement established: LK of order 1e2 pH/sq for 5 nm films near x = 0.3, as an estimate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Fig. 1; Eq. (3); Table I
- **Would settle it:** R just above Tc and Tc of the actual films, or a direct LK measurement.
- **Summary:** The arithmetic is right for 200-360 ohm/sq, but the plotted resistances give about 66-104 pH/sq.

### F-04: kinetic inductance and significance

**Claim (verbatim).** "these values represent a lower bound for the kinetic inductance." (Sec. III F)

**Internal evidence.** A gap ratio above the BCS value would lower LK and a larger low-temperature R would raise it; neither is measured or discussed.

**Strongest reading.** Using thick-film Tc tends to underestimate LK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III F
- **Would settle it:** Gap or LK measurement on the thin films.
- **Summary:** A lower thin-film Tc raises LK, but the bound also assumes Delta = 1.76 kTc and room-temperature R.

### F-05: kinetic inductance and significance

**Claim (verbatim).** "The roughly estimated kinetic inductance of approximately 42–79 pH/□ for films with x = 0.27–0.32 lies in a range relevant for SNSPDs." (Sec. IV)

**Internal evidence.** See F-03; no reference range for SNSPDs is stated.

**Strongest reading.** LK of order 1e2 pH/sq is usable in nanowire detectors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-02
- **Basis:** paper: Fig. 1; Sec. IV
- **Would settle it:** Corrected estimate with a cited comparison.
- **Summary:** The order of magnitude is plausible for SNSPD films, but the quoted numbers do not follow from the data.

### F-06: kinetic inductance and significance

**Claim (verbatim).** "These results characterize the accessible parameter space of our deposition process and provide a basis for the selection of film stoichiometry for detector fabrication." (Abstract)

**Internal evidence.** No thin-film Tc, critical current, device or selection rule appears; Tc comes from four thick films and composition is nominal.

**Alternatives.** Not applicable.

**Standard practice.** Tc(x, d) and R(T) in the device thickness range (P-5, P-10).

**Strongest reading.** A preliminary survey of R-square against d for two compositions and against x near 5 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II; Fig. 1; Sec. III F
- **Would settle it:** Corrected ranges, thin-film Tc(x) and a stated target window.
- **Summary:** A survey of R-square is given, but its stated ranges are wrong and no composition is measured or selected with a criterion.

### F-07: kinetic inductance and significance

**Claim (verbatim).** "The practical relevance of R□ for detector design lies in its relation to the kinetic inductance24 ." (Sec. III F)

**Internal evidence.** The statement is sound by Eq. (3) and [C-001]. Ref. 24 (arXiv version) studies the spectral cut-off of photon response and contains no mention of inductance [C-008].

**Strongest reading.** The relation holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** Cite a source that treats LK.
- **Summary:** The relation is correct, but the arXiv version of ref. 24 does not discuss kinetic inductance.

## Group F summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
