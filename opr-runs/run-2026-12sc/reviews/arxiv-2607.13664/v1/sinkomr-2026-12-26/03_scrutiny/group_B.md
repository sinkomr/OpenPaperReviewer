# Group B: Quantization of the pulses

### B-01: equally spaced pulse heights

**Claim (verbatim).** "…the voltage pulses remain quantized at intervals of approximately 0.45 nV, forming discrete peaks regardless of Ib or Tb" (p. 3)

**Internal evidence.** All four panels of Fig. 4 show a comb of peaks; spacing read at 400 dpi is 0.44–0.48 nV at low index, falling to about 0.38 nV above 4 nV in panel (d) (see C-05). It equals Φ0·Rs/L = 2.07e-15 Wb / (9.8e-9 H / 2.13e-3 Ω) = 0.45 nV, if Rs = 2.13 mΩ (the value used in Fig. 5; not stated for Fig. 4).

**Literature.** Not needed.

**Alternatives.** Digitization or binning cannot give a comb whose spacing matches Φ0·Rs/L this closely. Photon number alone would give far fewer than 15–30 peaks.

**Standard practice.** Rs, the pulse-height estimator and the record count should be stated (P-4).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** A clear comb appears in all four panels with the expected spacing.

### B-02: first-step integral equals Φ0

**Claim (verbatim).** "For all experimental conditions, the minimum pulse integral remains almost constant and close to the magnetic flux quantum Φ0 = 2.07 × 10−15 Wb. The value does not depend on Rs." (p. 4)

**Internal evidence.** Fig. 5: 2.09–2.17 fWb at Rs = 2.13 mΩ over 1–6 µA and 52–98 mK; about 1.98 fWb at 21.4 mΩ (3, 4, 5 µA). The two shunts differ by a factor of 10 and the integrals by about 7 %, so independence holds at that level. No error bars. The 98 mK point uses the fast component only, as the caption says.

**Literature.** Flux-quantum area follows from the Josephson relation.

**Alternatives.** A resistive pulse of fixed energy would scale with Ib; Fig. 5(a) excludes that over a factor of 6 in Ib.

**Standard practice.** Uncertainties on Rs and the SQUID gain are absent (P-2); they do not change "close to Φ0".

**Strongest reading.** As written, to within about 5 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** The first step integrates to Φ0 within about 5 % over the tested currents, temperatures and shunts.

### B-03: minimum pulse is one phase slip

**Claim (verbatim).** "…the minimum-amplitude voltage pulse corresponds to a single phase-slip event, i.e., nVAP = 1" (p. 4)

**Internal evidence.** Fig. 5 shows area Φ0, which is a net 2π winding of the phase difference across the film. The label nVAP adds that one vortex–antivortex pair (or vortex) carried it.

**Literature.** Zotova and Vodolazov [C-001] note that a single vortex enters from the edge when the photon lands there, and a pair forms when it lands away from the edges.

**Alternatives.** (i) One vortex entering from an edge. (ii) A pair nucleated inside and separating to both edges. (iii) A short-lived hotspot or phase-slip line that resets superconductivity with one extra winding. For the circuit of Fig. 2(a), with ΔI the current diverted to the shunt, v_film = L dΔI/dt + Rs ΔI; integrating from ΔI = 0 back to ΔI = 0 gives Rs∫ΔI dt = ∫v_film dt = Φ0 Δφ/2π, and Δφ = 2πn whenever the film returns to the same superconducting current. So all three give area nΦ0 (P-9). Nothing in the paper separates them.

**Standard practice.** Identifying vortices needs a signature specific to them, for example a field dependence, edge or width dependence, or imaging.

**Strongest reading.** The smallest step is one net 2π phase slip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), Eq. (1), Fig. 5
- **Would settle it:** Step rates against a small perpendicular field of both signs.
- **Summary:** Area Φ0 shows one phase winding, not which object carried it.

### B-04: proportionality up to index 17

**Claim (verbatim).** "For case 1, the value of Φ is proportional to nVAP up to approximately 17, which clearly indicates that the observed signals in Fig. 3(b) are quantized according to nVAP" (p. 4)

**Internal evidence.** Fig. 6(a) shows the proportionality at 6 µA, Rs not stated, up to index about 17. Fig. 3(b) is a different data set (5 µA, 21.4 mΩ) and is not analysed in Fig. 6.

**Literature.** Not needed.

**Alternatives.** None for the Fig. 6(a) data.

**Standard practice.** The inference to Fig. 3(b) should be shown on Fig. 3(b) data (P-6).

**Strongest reading.** At 6 µA, 6 mK, integrals follow index × Φ0 to about 17.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(a), Fig. 3(b)
- **Would settle it:** The same integral-versus-index plot for the Fig. 3(b) records.
- **Summary:** The proportionality is shown, but for a different data set than the figure it is applied to.

### B-05: fast component is the flux traversal

**Claim (verbatim).** "In this case, all the values are proportional to Φ0 with nVAP, which shows that the first component of Eq. (3) can be attributed to the traversal of the magnetic flux quanta" (p. 4)

**Internal evidence.** Open symbols in Fig. 6(a) follow nΦ0. τfast = 5.06 µs is close to L/Rs = 4.6 µs, so the fast area is pulse height times a nearly fixed time; with equally spaced heights (B-01), proportionality to index follows. The fit of Fig. 6(b) gives 0.397 nV × 5.06 µs = 2.0 fWb, and a slow area 0.207 nV × 32.4 µs = 6.7 fWb. Residual structure between the two exponentials is visible near 50 µs.

**Literature.** Not needed.

**Alternatives.** Any fast transfer of nΦ0, of any microscopic origin (B-03).

**Standard practice.** Fit ranges, constraints and residuals should be given (P-4).

**Strongest reading.** The fast part of the pulse carries an area close to nΦ0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6, Eq. (3)
- **Would settle it:** A wide-bandwidth or higher-Rs record that separates the two processes in time.
- **Summary:** The decomposition yields nΦ0 areas but does not identify vortices.

### B-06: slow component is resistive

**Claim (verbatim).** "Therefore, the slow component can be attributed to the generation of a resistive change in the transition region after the traversal of the magnetic flux quanta." (p. 4)

**Internal evidence.** The argument is that τslow = 32.4 µs at 98 mK is close to the 29.1 µs ETF time constant measured at 117 mK. The paper also says that time constant grows with temperature, and Table I gives 4.82 µs at 6 mK, so the value at 98 mK should lie below 29.1 µs; it was not measured. A non-quantized second component is plainly present, and Fig. 6(a) filled symbols exceed nΦ0.

**Literature.** Not needed.

**Alternatives.** SQUID or bias-circuit response, or phonon and substrate heating.

**Standard practice.** Time constant measured at the same bias point (P-6).

**Strongest reading.** A slow extra component, probably thermal, follows the fast step at some bias points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 6
- **Would settle it:** Time constant and resistance measured at 98 mK and 3 µA.
- **Summary:** The extra component is real; the time-constant match offered for it compares different bias points.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-06
- Registry changes made in this phase: none
