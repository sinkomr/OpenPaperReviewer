# Review of "A superconducting LC resonator in a multi-tesla magnetic field for tabletop kHz gravitational-wave detection"

| | |
|---|---|
| Paper | arXiv:2610.31430v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes a superconducting LC pickup inside a 14 T solenoid as a kHz gravitational-wave detector, derives a three-loop noise model, reports Q ≃ 5 × 10^5 for a prototype coil and projects about 10^-21 Hz^-1/2. The ring-down measurement and the circuit algebra hold, and the numbers checked were reproduced. The projected strain sensitivity is not established. It assumes that a strain h produces flux N A B0 F h through the pickup without deriving it. The paper's own cited sources give no signal, or a cancelled leading term, for a coaxial pickup inside a solenoid in two limiting cases, and no case examined here gives the full amplitude. The paper states the coupling as an assumption; the projection is a circuit calculation conditional on it.

**In plain language.** The idea is to sense a passing gravitational wave through a tiny change in the magnetism inside a strong magnet. The electrical circuit is worked out properly and a test coil behaves as reported. But the paper assumes how strongly a wave would disturb the magnetism. The work it cites indicates that this depends on how the magnet and coil move, and that in some cases the disturbance largely cancels. The quoted sensitivity therefore should not yet be relied on.

## 2. What the paper establishes

- A prototype NbTi coil with Teflon capacitors has Q ≈ 5 × 10^5 at 1.5 kHz and 4.2 K, in zero applied field and inside a lead shield (C-02). Fig. 3 decay times reproduce it. The inductance agrees with a geometric estimate (C-01).
- The loading test is a good control: intermittent and continuous amplifier connection give the intrinsic and loaded values predicted by Eqs. (57)-(59) (C-03). Removing the shield lowers Q to about 1 × 10^5 (C-04).
- The three-loop model and noise referral are correct (B-01, B-02). The turn-number independence of the detector thermal floor is a useful design result.
- The 5 kHz optimized solution is reproducible: an independent calculation recovers the minima, ripple, noise impedance and Table III (E-02, E-03).
- The induced perturbation is proportional to B0 and h (A-01), and the angular pattern follows from axial symmetry (A-07). The AURIGA benchmark and earlier Q values are correctly reported (B-04, D-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The gravitational-wave-to-flux coupling is not established (A-02)

Eq. (10) sets the signal to N A B0 F h. Gauge invariance, argued in Sec. II, makes the flux well defined but does not fix its size; that depends on how magnet and pickup respond.

- **The paper's ref. [36]** (Domcke, Ellis, Rodd, arXiv:2408.01483v2, C-001): "Flux conservation through the superconducting magnet coils implies that for f ≫ fmin there will be no signal through a coaxial loop placed inside the magnet." Here fmin is the magnet's lowest mechanical resonance, and the loop is freely falling. Below fmin the same work finds gain up to order one.
- **Ref. [23]** (arXiv:2306.03125v3, C-002): for rigid apparatus with cylindrically symmetric field and pickup, the leading (ωL)^2 term cancels. **Ref. [29]** (C-003) reports the same for a circular pickup on a toroidal magnet.

Reviewer's derivation, for a long solenoid with persistent current:

1. Flux through the magnet, Φm = Nm B Am [Wb], is conserved.
2. Pickup flux is Φp = Np Ap B = (Np Ap / Nm Am) Φm.
3. If magnet and coaxial pickup both follow the wave freely, Ap and Am scale by the same factor, so δΦp = 0.
4. If both are rigid, only the direct electromagnetic term remains, at most (ωL/c)^2 and by [23] of order (ωL/c)^3: with L = 0.2 m at 5 kHz, ωL/c = 2.1 × 10^-5, cube 9 × 10^-15.
5. If one is rigid and the other responds freely, δΦp = ∓(h_zz/2) Np Ap B0 (rigid magnet: minus; rigid pickup: plus). This is of order h, half the assumed amplitude.

**The authors' best reply.** The paper says magnet and pickup are distinct bodies with resonances outside the band (Sec. II, p. 3), and calls the coupling assumed (Abstract; Secs. III, VII). Case 5 would satisfy the first, and would double the strain noise rather than remove the signal. But it needs magnet and pickup resonances on opposite sides of the whole 1-20 kHz band, which the paper neither states nor designs, and bodies of this size have modes inside the band (A-04). There the response depends on structure and placement and could be order one or resonantly enhanced. So the coefficient is unknown rather than shown to be zero; confidence is Medium.

**What would resolve it:** a mechanical and electromagnetic calculation of the actual pickup flux, probably with a symmetry-broken or differently placed pickup, then the same optimization.

### 3.2 Major

#### I-2: Mechanics, transduction and signal channel are asserted (A-03, A-04, A-05)

"Resonances lying outside the detection bandwidth" does not say above or below. For a 0.2 m body with sound speed 5 km/s, v/(2L) is about 12 kHz; scaling ref. [36]'s 1.4 kHz mode of a 1.2 m spool to a magnet about 0.3 m across gives about 6 kHz (rough estimates). Secs. II-III show the circuit, not that this pickup receives the flux (A-03). Sec. II cites [23] and [36] for the pickup Q making this drive dominant (A-05); neither says so, and a readout Q cannot by itself rank excitation mechanisms.

#### I-3: The projection is a conditional circuit result, not a detector sensitivity (E-04)

The paper states the condition (Abstract; Sec. V; Sec. VII: the sensitivity "remains conditional on experimental validation"), and the 5 kHz numbers follow from the stated model. It inherits I-1: it scales inversely with the coupling coefficient. It also assumes Q = 10^7 and ε = ħ.

## 4. Minor and cosmetic points

- C-05, D-02, D-03: Q = 10^7 at 14 T is undemonstrated, which the paper says. The prototype has no applied field and relies on a lead shield, which would be normal at tesla fields (critical field about 0.08 T, textbook value not checked here). Demonstrated Q values cited are 1.6-2.1 × 10^6 with no multi-tesla field (C-007 to C-009). The NbTi argument takes a 9 GHz film cavity at 2 T to kHz coils; its source uses Bc2 = 13 T for the film, below the 14 T design field (C-006). If Q stayed at 5 × 10^5, the detector thermal ASD at 5 kHz and 10 mK would rise from 2.7 × 10^-21 to 1.2 × 10^-20.
- D-05, D-06: feedback cooling is not a route to lower strain noise. Ref. [20] states: "feedback cooling of the modes does not improve the sensitivity of the system as GW detector" (C-004), since signal and thermal noise are suppressed alike. The sub-mK curves hold only for physically cold circuits at unchanged Q. The headline values are at 10 mK.
- A-06: the leading-channel statement has no estimate; the paper elsewhere calls the channel assumed.
- F-05: the outlook rests on the projection and compares no source strain with it; Sec. VII makes it conditional.
- E-04 also assumes ε = ħ. Ref. [38] reports 200 quanta at 1.5 K (C-010); with the same circuit that gives about 4.9 × 10^-20 at 5 kHz (the SQUID terms scale with ε, so re-optimizing does not remove this). The assumption is stated in the paper.
- "Order 10^-21" applies to the upper part of the band; Fig. 4 shows about 10^-20 at 1 kHz.
- B-03: Eqs. (49)-(50) need |D3/A2|.
- D-04: the thesis [46] could not be opened; its title concerns wireless power transfer.
- E-01: circuit parameters for the 39 solutions are not given.
- E-05: temperature sets differ (three in Eq. 62, four in Fig. 5).
- F-01: the 10^-23 requirement does not match the 10^-21 projections.
- F-02: g_B = 10^-4 m^-1 is unjustified; 1 m^-1 would give 10^-21.
- C-02: no uncertainty on Q.

## 6. References

Support their use: [19], [26] for the quoted Q, [43], [44]. In part: [29], [38], [45]. Do not support the use made of them: [36], [23]. Contradicts it: [20] (as a sensitivity route). Could not be read: [46].

## 7. Methods

Ring-down controls and circuit algebra are sound. Gaps: the transduction calculation, demonstrated-condition Q, treatment of effective temperature, a noise budget with mechanical thermal noise, and release of data and code.

## 8. What would settle the open questions

1. **(Resolves the Critical issue.)** Compute, then verify with a mechanical or field-injection model, the transfer from h to pickup flux for the actual magnet and pickup, including modes in 1-20 kHz.
2. Choose a pickup geometry with non-zero coupling and redo the optimization, with mechanical thermal noise.
3. Measure Q against field for a candidate wire and coil without a lead shield.
4. Show curves for demonstrated SQUID noise energy.
5. Report circuit parameters, code, traces and uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: induced field ∝ B0 h | established |
| A-02: flux N A B0 F h | not established |
| A-03: pickup converts it to readable flux | established in part |
| B-01: three-loop noise model | established |
| C-02: prototype Q ≃ 5e5 | established |
| E-03: further cooling gives modest gain | established |
| E-04: projected 10^-21 | established in part (conditional circuit result only) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Induced field proportional to B0 and h | 2 | Supported | none | High |
| A-02 | Flux signal N A B0 F h | 3 | Unsupported | Critical | Medium |
| A-03 | Pickup converts perturbation to readable flux | 2 | Partially Supported | Major | Medium |
| A-04 | Magnet and pickup assumption | 2 | Unsupported | Major | Medium |
| A-05 | Pickup Q makes the flux drive dominant | 3 | Unsupported | Major | High |
| A-06 | External flux is the leading channel | 2 | Unsupported | Minor | Medium |
| A-07 | Angular response | 1 | Supported | none | Medium |
| B-01 | Three-loop model and noise spectrum | 1 | Supported | none | High |
| B-02 | Detector thermal floor independent of turns | 1 | Supported | none | High |
| B-03 | Balanced noise impedance | 1 | Partially Supported | Minor | High |
| B-04 | AURIGA three-mode benchmark | 1 | Supported | none | High |
| C-01 | Coil inductance | 1 | Supported | none | High |
| C-02 | Intrinsic Q of prototype | 1 | Supported | none | High |
| C-03 | Loaded Q matches amplifier loading | 1 | Supported | none | High |
| C-04 | Dewar-wall loss without shield | 1 | Supported | none | Medium |
| C-05 | Prototype as benchmark of the concept | 2 | Partially Supported | Minor | Medium |
| D-01 | Q of 1e6 achievable at 1 kHz | 1 | Supported | none | Medium |
| D-02 | Q could reach 1e7 | 2 | Unsupported | Minor | Medium |
| D-03 | NbTi loss at 2 T need not degrade kHz resonator | 2 | Unsupported | Minor | Medium |
| D-04 | HTS wire may give 1e7 at 14 T | 3 | Cannot Evaluate | Minor | Low |
| D-05 | Feedback cooling as a route to 1e-21 | 2 | Contradicted | Minor | High |
| D-06 | 0.1 mK as effective mode temperature | 2 | Contradicted | Minor | High |
| E-01 | Optimized circuit solutions | 1 | Cannot Evaluate | Minor | High |
| E-02 | 5 kHz reference solution | 1 | Supported | none | High |
| E-03 | 5 kHz noise budget and cooling gain | 2 | Supported | none | High |
| E-04 | Projected sensitivity 1e-21 | 3 | Partially Supported | Major | Medium |
| E-05 | Temperature set of the comparison | 1 | Partially Supported | Cosmetic | High |
| F-01 | Magnet background requirement | 1 | Partially Supported | Minor | High |
| F-02 | Vibration noise estimate | 2 | Partially Supported | Minor | Medium |
| F-03 | Permanent magnet penalty | 1 | Supported | none | High |
| F-04 | Larger volume and better readout would help | 1 | Supported | none | Medium |
| F-05 | Concept could complement interferometers | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Domcke, Ellis, Rodd, arXiv:2408.01483 | full_text | confirmed |
| C-002 | Domcke et al., arXiv:2306.03125 | full_text | confirmed |
| C-003 | Pappas et al., arXiv:2505.02821 | full_text | confirmed |
| C-004 | Vinante et al., arXiv:0803.0470 | full_text | confirmed |
| C-005 | Baggio et al., arXiv:gr-qc/0502101 | full_text | confirmed |
| C-006 | Alesini et al., arXiv:1903.06547 | full_text | confirmed |
| C-007 | Kolevatov et al., arXiv:2511.03639 | full_text | confirmed |
| C-008 | Falferi et al., doi:10.1063/1.1144639 | abstract | confirmed |
| C-009 | Bonaldi et al., doi:10.1063/1.1149166 | abstract | confirmed |
| C-010 | Vinante et al., doi:10.1088/0264-9381/19/7/402 | abstract | confirmed |
| C-011 | Bignotto et al., doi:10.1063/1.1988107 | abstract | confirmed |
| C-012 | Utschick thesis (ref. [46]) | none | unverified |

The benchmark sources listed inside the core checklist cards are part of the method, are not cited for any statement here, and were not opened.

## Appendix C: Limits of this review

- arXiv versions were read in place of published ones; only the parts bearing on the use were read for most. C-008 to C-011 were read as abstracts only.
- [46] was blocked. [22], [42], [57], [53] full text and other background references were not opened.
- Critical fields of lead and of bulk NbTi wire are recalled textbook values, not verified.
- The mechanical-mode estimates and the coupling derivation are the reviewer's own, for an idealized long solenoid. A real finite solenoid with end effects can give a non-zero but geometry-dependent residual.
- The 5 kHz reproduction fitted four unreported parameters. Other frequencies were not reproduced.
- No raw data or code were available.
