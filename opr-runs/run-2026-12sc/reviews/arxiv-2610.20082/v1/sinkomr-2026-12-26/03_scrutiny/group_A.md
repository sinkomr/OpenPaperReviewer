# Group A: context, design and premises

### A-01: first W-Al phonon-mediated KID

**Check.** A web search in this run (tungsten-aluminum bilayer KID; tungsten KID) turned up no earlier elemental W-Al phonon-mediated KID; its hits were not opened, apart from a Ti-Al bilayer KID paper [C-003]. A search cannot prove priority, and the paper words the claim "to the authors' knowledge".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No earlier W-Al phonon-mediated KID turned up in a limited search; the paper words it as best knowledge.

### A-02: W films can be integrated into KID fabrication

**Claim (verbatim).** See registry (Abstract).

**Internal evidence.** A W/Al resonator was made (Table III), resonates at 715.185 MHz with Qi = 31700, and responds to LED pulses (Fig. 3).

**Literature.** Proximity bilayers are an established KID route (Ti-Al) [C-003].

**Alternatives.** The W might not be the intended α phase, or might have intermixed with Al. That bears on what the film is, not on whether a working KID containing a sputtered W layer was made.

**Standard practice.** Film characterisation (phase, sheet resistance, Tc) is absent (P-16); it is needed for B-06 and B-08 but not for feasibility.

**Strongest reading.** A W/Al bilayer can be processed into a working KID.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A working resonator with a W/Al inductor that registers LED pulses is shown.

### A-03: thresholds near 1 eV

**Check.** Ref. 7 (read as arXiv:2410.16510v2) reports 375 meV baseline resolution for a Si athermal-phonon TES detector, consistent with thresholds of order 1-2 eV [C-006]. The sentence is about phonon-mediated TES-type detectors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited detector's 375 meV resolution is consistent with eV-scale thresholds.

### A-04: no phonon-mediated experiment has shown TES multiplexing

**Check.** A 2026 preprint reports proof-of-concept multiplexed readout of athermal-phonon TES background pulses as R&D, not an experiment [C-007]; it is dated after this paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Only R&D-stage demonstrations were found; the search was not exhaustive.

### A-05: low Tc and high sheet resistance raise responsivity

**Claim (verbatim).** See registry (Eq. 5).

**Internal evidence.** Eq. 5 follows from Eq. 2 with α ∝ Lk ∝ R/Tc and Δ0 ∝ Tc, so dφ/dE ∝ R/Tc^3. This needs α << 1 (α = Lk/(Lk+Lg) saturates) and fixed V, Q, N0, η. The device has α = 0.36, where d ln α / d ln Lk = 1 - α = 0.64.

**Literature.** Standard KID scaling.

**Alternatives.** Not applicable.

**Standard practice.** State the validity range.

**Strongest reading.** Lower Tc and higher R raise responsivity, as Tc^-3 and R only for α << 1 with other quantities fixed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** state α << 1 and the fixed quantities.
- **Basis:** paper: Eqs. 2-5
- **Summary:** The R/Tc^3 scaling holds only for small kinetic-inductance fraction and fixed Q, V and efficiency.

### A-06: α-W as the low-Tc candidate

**Check.** Tc ≈ 15 mK is the usual value for α-W, and thin sputtered W often contains the β phase (Tc of order 1-4 K); both are recalled here and not verified against a source. The paper reports no phase identification; this affects B-06, not the premise. The R_W/R_Al ≈ 4 sources (refs 25, 26) were not opened and are unverified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Premise matches common values; sources not opened and the film's W phase is not reported.

### A-07: thicknesses and matched active volume

**Check.** 4.8 mm² × 50 nm = 2.4e-4 mm³ = 4.0 mm² × 60 nm, matching Table I; Calder17's 60 nm and 4.0 mm² are in ref. 8 [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The active volumes recompute as equal and match the cited device.

### A-08: simulation describes Qc

**Check.** "This approach" is the first simulation, with Lk = 0 (p. 2). It gives Qc = 7.4 ± 1.0 k against 10.7 k measured (Table II, p. 3): 31% low, about 3 times the quoted systematic. Only the second run, with Lk fitted to the frequency, gives 11.2 ± 1.9 k. The frequency upper limit holds.

**Strongest reading.** The zero-Lk run bounds the frequency and gives Qc to within about 30%; Qc agrees once Lk is included.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, Table II
- **Would settle it:** say that Qc agrees only once Lk is included.
- **Summary:** The zero-inductance run the sentence describes gives Qc 7.4k against 10.7k measured; only the fitted-inductance run agrees.

## Group A summary
- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
