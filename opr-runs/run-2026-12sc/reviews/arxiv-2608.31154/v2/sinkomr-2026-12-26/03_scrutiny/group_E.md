# Group E: Significance and imported statements

### E-01: State-of-the-art loss rates

**Claim (verbatim).** "used it to engineer state-of-the-art single and two-photon loss rates for the memory" (Conclusion, p. 5)

**Internal evidence.** Working point: κ2/2π = 0.48 MHz, one-photon loss κa/2π = 0.144 MHz under drive and (3.1 µs)⁻¹ off. The supplement calls that lifetime well below the state of the art. The 1-to-1 swap reaches 2g1/2π ≈ 85 MHz (Fig. 2a), which implies a very fast engineered one-photon channel (review inference), but no memory decay rate under it is measured or compared.

**Literature.** Marquet et al. report κ2/2π ≈ 2.16 MHz with κ1/2π ≈ 14 kHz, κ2/κ1 ≈ 150 [C-002]. Réglade et al. report g2/2π = 763 kHz, κb/2π = 2.6 MHz, κa/2π = 9.3 kHz, so 4g2²/κb ≈ 0.9 MHz (review calculation) [C-003]. Lescanne et al. had κ2/2π = 40 kHz, κ1/2π = 53 kHz [C-004].

**Alternatives.** The 'single' rate may mean the engineered 1-to-1 channel, which the spectroscopy suggests is fast; it is still not benchmarked. 'State of the art' could mean among dc-biased junction experiments on a high-Q mode; the paper cites no earlier such measurement and does not say so.

**Standard practice.** Benchmark table (P-16).

**Strongest reading.** A two-photon rate of about 0.5 MHz (up to about 1.5 MHz at the highest coupling), well above early parametric devices, below the best published.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; C-003; C-004; paper: Sec. VII A
- **Would settle it:** A comparison table of κ2, κ1 and κ2/κ1 against published devices, and a measured engineered one-photon decay rate.
- **Summary:** Faster two-photon dissipation is published, and no benchmark or measured engineered one-photon decay rate supports the claim.

### E-02: Two-photon dissipation characterized by tomography

**Claim (verbatim).** "We characterize the two-photon dissipation by Wigner tomography" (Abstract)

**Internal evidence.** Fig. 3b-c and 4a; control decay at minimal EJ; limits of the photon-axis calibration are stated (S V).

**Alternatives.** Flux pulse affecting the transmon calibration is handled by rescaling; see Topic 2.

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b-c; paper: Fig. S14
- **Summary:** Tomography versus time shows non-exponential pair loss and the associated phase-space evolution.

### E-03: A resource for reservoir engineering

**Claim (verbatim).** "establishing dc-biased junctions as a resource for reservoir engineering" (Abstract)

**Internal evidence.** Removal of pairs at about |α|²κ2 ≈ 2π×2 MHz against κa/2π = 0.05 MHz off.

**Literature.** Theory in ref. [53] anticipates it [C-001].

**Alternatives.** Two-photon-like decay from another mechanism is unlikely given the bias matching.

**Standard practice.** Met.

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: Fig. 2
- **Summary:** An engineered multi-photon loss channel far faster than the memory's own loss is demonstrated.

### E-04: A viable route to cat-qubit stabilization

**Claim (verbatim).** "a viable route to cat-qubit stabilization" (Abstract; p. 2)

**Internal evidence.** At the working point κ2/2π = 0.48, κφ/2π = 0.87, κa/2π = 0.144 MHz. At the strongest coupling κφ/2π = 12 MHz. The fixes proposed (longer filter, injection locking or dc-Josephson source, better bias line) are not tested.

**Literature.** Ref. [53] requires κφ < 4|g2|²/κb [C-001]; cat demonstrations work at κ2/κ1 of order 100 [C-002].

**The paper's reply.** The Conclusion names the dephasing and proposes a better bias line and source, and calls the two-photon drive a future step. The introduction, though, says that modest improvements in radiofrequency filtering suffice (p. 1), which the measured noise-induced dephasing does not support. The headline needs that narrowing.

**Alternatives.** The outlook may hold after redesign; the paper presents it conditionally in the introduction, not in the abstract.

**Standard practice.** Show a two-photon drive or at least a margin analysis (P-13).

**Strongest reading.** A candidate route: the dissipative ingredient exists; the coherence conditions are not yet met.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S3; paper: Fig. 4b; C-001; C-002
- **Would settle it:** Demonstrate a two-photon-driven steady state with κ2 well above κφ and κa, after the proposed circuit changes.
- **Summary:** No cat state is stabilized, and at the working point dephasing exceeds κ2 and κ2/κa is only about 3.

### E-05: Four-to-one swap hard for pumped couplers

**Claim (verbatim).** "the ability of the dc-bias approach to reach high-order processes that are difficult to isolate with pumped couplers [37]." (p. 3)

**Internal evidence.** Context for B-01.

**Literature.** Ref. [37] states the challenge of enabling specific multiphoton channels and reaches four-photon dissipation with a pumped circuit [C-005].

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** As claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Ref. [37] describes selective high-order dissipation as a challenge.

### E-06: 70 MHz two-to-one rate elsewhere

**Claim (verbatim).** "the 2-to-1 photon conversion rate can be as large as g2 /2π ≈ 70 MHz." (p. 1)

**Internal evidence.** Ref. [52] is a private communication.

**Literature.** The preprint of ref. [50] reports photomultiplication with cavity linewidths near 90 MHz and no g2 value [C-006].

**Alternatives.** The value may be right.

**Standard practice.** Show the derivation.

**Strongest reading.** Not judgeable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Give the calculation.
- **Summary:** The number is computed by the authors from ref. [50] and confirmed privately; the source states no g2 and the computation is not given.

### E-07: Quasiparticle multiphoton dissipation beyond 100 MHz

**Claim (verbatim).** "A different mechanism based on quasiparticle tunneling was shown to activate dissipation of packets of n photons at rates beyond 100 MHz in a lossy resonator [49]" (p. 1)

**Internal evidence.** Background only.

**Literature.** Ref. [49] gives γ2 ≈ 2π×65 MHz, about 2π×100 MHz with the Lamb shift included [C-007].

**Alternatives.** A higher value may appear in the published version.

**Standard practice.** None.

**Strongest reading.** Rates of order 65-100 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Cite the specific rate.
- **Summary:** The source quotes about 65 MHz for the two-photon rate, rising to about 100 MHz in a model with Lamb shift.

### E-08: Theory identified the Cooper-pair route

**Claim (verbatim).** "Recent proposals [53, 54] have identified the Cooper pair tunneling approach as a way to generate multi-photon dissipation and eventually stabilize cat qubits" (p. 1)

**Internal evidence.** Background.

**Literature.** [C-001], [C-008]; ref. [54] combines the dc bias with flux drives.

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** As claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-008
- **Summary:** Both works propose voltage-biased Josephson circuits for cat-type stabilization.

### E-09: dc bias scales better than microwave drive

**Claim (verbatim).** "a dc-voltage bias is more easily scaled than a microwave drive." (p. 1)

**Internal evidence.** The setup needs a 3.4 µF cryogenic filter, in-situ calibration of offsets and still shows noise that dephases.

**Literature.** Not addressed.

**Alternatives.** It may be true with better sources (refs. [72, 73]).

**Standard practice.** Quantify.

**Strongest reading.** A plausible expectation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, asserted
- **Would settle it:** An estimate of wiring, filtering and calibration per site.
- **Summary:** Asserted without argument; this device needs a heavily filtered, µV-stable line.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
