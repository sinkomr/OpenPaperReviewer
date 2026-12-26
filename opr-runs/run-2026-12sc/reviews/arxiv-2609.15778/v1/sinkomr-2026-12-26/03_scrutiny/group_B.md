# Group B: exclusion of other origins

### B-01: the contacts are not the source

**Claim (verbatim).** "We confidently discard the possibility that the superconductivity is induced by the contacts." (p. 3)

**Internal evidence.** The Hall bar shows zero four-terminal dV/dI along a central wire of several µm (Fig. 1a, Fig. 3a). The two device types use different metal stacks (both contain Ti). No Shapiro steps (Fig. 7).

**Literature.** Inverse and ordinary proximity effects of normal leads are established [C-012], but produce weakened regions or short-range pairing.

**Alternatives.** A long proximity junction. Reviewer estimate with the paper's numbers: D = vF·l/3 = 8.8e5 × 6e-9/3 = 1.8e-3 m²/s. Thouless temperature ħD/(kB·L²) = 0.54 mK at L = 5 µm and about 3 mK at L = 2 µm, far below the 8 mK and 40–50 mK measurement temperatures. No supercurrent is expected across such lengths.

**Standard practice.** A control wire with non-Ti contacts would be a cleaner test (P-6); it is optional given the length estimate.

**Strongest reading.** The claim as written, on length grounds; the paper's own supporting arguments are weaker (B-02 to B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Supp. C
- **Summary:** Micrometre-scale zero resistance is far beyond the reach of contact proximity at these temperatures.

### B-02: the lead measurement

**Claim (verbatim).** "This measurement demonstrates that the titanium/palladium leads used for these devices are not intrinsically superconducting" (Supp. A)

**Internal evidence.** Fig. 5b is linear with 1 mV at about 128 nA, about 7.8 kΩ. A 30 nm Pd lead a few squares long is expected to be of order tens of ohms, so almost all of this is presumably series wiring and filtering in a two-terminal measurement. A lead going superconducting would change the slope by well under 1 % and could not produce a flat V = 0 region, which is the test the caption applies. The flat parts at ±1 mV are clipping.

**Literature.** Not applicable.

**Alternatives.** A superconducting segment in series with a large resistance gives the same line.

**Standard practice.** A four-terminal measurement of a lead, or a two-terminal slope against temperature and field.

**Strongest reading.** The two-terminal path through a contact is ohmic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** a four-terminal or temperature-dependent measurement of the lead.
- **Summary:** A 7.8 kΩ two-terminal line cannot reveal a superconducting metal lead.

### B-03: no Josephson signatures

**Claim (verbatim).** "no signatures of Josephson-junction behaviour are observed, both in DC and radiation experiments" (p. 3)

**Internal evidence.** Fig. 7b shows no steps on one loop; two more devices are said to agree but are not shown. The text gives 4.4 GHz "indicated with a white arrow", while the arrow in Fig. 7a sits near 3.5 GHz. No calibration shows that rf current reaches the device rather than only heating it.

**Literature.** Shapiro steps are a standard junction signature.

**Alternatives.** Steps can be hidden by heating; the paper reports heating.

**Standard practice.** A reference junction in the same setup (P-6).

**Strongest reading.** No steps were resolved in the map shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Supp. D
- **Would settle it:** steps seen on a reference junction under the same drive; corrected frequency.
- **Summary:** Absence shown for one device without a positive control; frequency label disagrees with the arrow.

### B-04: coherence-length estimate

**Claim (verbatim).** "confirming that superconducting transport does not take place by means of a Josephson current." (Supp. C)

**Internal evidence.** Eqs. 2–5 recompute: kF = 1.1e9 m⁻¹, vF = 8.8e5 m/s, ξ0 = 6.1 µm, l ≈ 6 nm, ξD ≈ 160 nm. But ξD is the coherence length of a superconductor; decay of contact-induced pairs into a normal wire is set by the normal-metal length sqrt(ħD/(2π kB T)), about 0.2 µm at 50 mK and 0.5 µm at 8 mK. The exp(−x/ξD) factor of 1.8e-7 is therefore not the relevant suppression.

**Literature.** Not checked beyond the textbook relation.

**Alternatives.** Not applicable.

**Standard practice.** Compare L with the normal coherence length or Thouless energy (P-4).

**Strongest reading.** A 5 µm Hall bar is too long for a supercurrent from the contacts; the conclusion holds, the estimate offered is the wrong one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. C
- **Would settle it:** the estimate redone with the normal-metal length for each device length.
- **Summary:** Right conclusion for long wires, using a length that does not govern proximity decay.

### B-05: titanium Tc

**Check.** Bulk Ti superconducts at 0.39 K; dirty films often much lower [C-013]. "Tc < 300 mK" is not a general bound, and 0.39 K exceeds the 350 mK quoted for the devices. B-01 does not depend on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-013
- **Would settle it:** Tc of a co-deposited Ti/Au and Ti/Pd film.
- **Summary:** Holds for many thin films, not as a bound on Ti.

### B-06: longest reported coherence length

**Check.** Klett et al. report a 120 nm length obtained from weak antilocalization (phase coherence at 2 K) and from induced superconductivity in Nb/SnTe junctions [C-010]. It is not a measured superconducting coherence length of SnTe, and "longest reported" is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-010
- **Would settle it:** wording as a phase-coherence or proximity length.
- **Summary:** The cited 120 nm is a phase-coherence/proximity length.

### B-07: Sn vacancies excluded

**Claim (verbatim).** "we exclude Sn vacancy doping as a likely source for the observed superconductivity." (p. 3)

**Internal evidence.** Densities are about 2e20 cm⁻³. The main text says this "approximately corresponds to the reported onset" and that the measured Tc exceeds the predicted one by two orders of magnitude; Supp. B says the density is "an order of magnitude too low" for 100–200 mK. The two framings disagree, and no predicted value at 2e20 is given.

**Literature.** Sn1−δTe superconducts up to 0.3 K at densities of order 1e21 cm⁻³ [C-001]; SnTe with about 1e20 vacancies has Tc < 0.3 K [C-002]. The primary sources [37], [38] were not opened (no open copy).

**Alternatives.** A locally higher hole density near the interface is not addressed.

**Standard practice.** State the predicted Tc at the measured density (P-8).

**Strongest reading.** Uniform vacancy doping at 2e20 is unlikely to give 100–350 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: p. 3, Supp. B; C-001
- **Would settle it:** measured Tc per device set against the published Tc(n).
- **Summary:** Plausible exclusion; "two orders of magnitude" is not shown and the two passages disagree.

### B-08: interface mechanism unlikely

**Check.** The paper words this as "unlikely". The mechanism of Tang and Fu arises from misfit-dislocation arrays in (001) TCI/trivial heterostructures [C-011]; these wires are (111) on InP. The density argument compares a sheet-density scale with a bulk density and is weak, and SnTe/InP is itself strongly mismatched, but the hedged conclusion is reasonable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-011; paper: pp. 3–4
- **Summary:** Hedged judgement, consistent with the (001) geometry of the cited mechanism.

## Group B summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-07, B-08
- Registry changes made in this phase: none
