# Review of "Sub-nanosecond reset time and timing jitter in superconducting Fe(Te,Se) microbridge photodetectors above 10 K"

| | |
|---|---|
| Paper | arXiv:2612.07899, version v1 (4 Dec 2026) |
| Notices on the paper | none found (arXiv record checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supporting Information (sections S1–S8, Tables S1–S2) cited throughout the paper was not supplied and is not attached to the arXiv record; five claims are Cannot Evaluate for that reason. Five outside sources stayed unverified (C-004, C-007, C-021, C-022, C-024); no verdict rests on them.

## 1. Summary

The paper reports an exfoliated, hBN-capped Fe(Te,Se) microbridge (≈1 µm × 8 µm × 36 nm, Tc ≈ 13 K) that gives sub-nanosecond voltage pulses under 68 ps, 531 nm laser pulses from 3.7 K to 10.1 K, does not latch, shows a system timing jitter of 115 ps at best (3.7 K) rising to 370–470 ps at 10.1 K, and needs pulses of order 10^4 absorbed photons to switch. The measurements themselves are shown clearly and their numbers check out: fast, latch-free optical responses above liquid-helium temperature in this material are established (B-09, E-01), as are the measured pulse-decay times and jitter values (B-03, C-01, C-02). What is not established is what those numbers mean for the device. The ≈200 ps "reset time" is the decay of the recorded output pulse, which the paper's own estimate shows is 20–200 times longer than the device's inductive time and which it says may be limited by the readout; recovery was not measured directly (B-04). The jitter model reproduces the high-temperature rise but not the flat 3.7–7 K data, and readout noise is not excluded (C-08). The "energy-threshold switch rather than single-photon detector" conclusion lacks the standard photon-number test, and its amplitude argument does not hold in this circuit (D-04). The single most important gap is the absence of a characterized readout impulse response and a direct recovery measurement.

**In plain language.** The authors made a tiny strip of an iron-based superconductor and showed that it gives a very fast electrical blip when hit by a bright, short flash of green light, even at about 10 degrees above absolute zero, warmer than most such detectors need. The blip is real and fast and the strip recovers on its own. But the reported speed (about 0.2 billionths of a second) may partly reflect the measuring electronics rather than the strip, and the claim that it can only respond to big flashes, not single particles of light, was not tested in the usual way.

## 2. What the paper establishes

- **Device and transport (Group A).** A Fe(Te,Se) bridge with Tc = 13.1 ± 0.1 K (A-03), consistent with the Ic(T) fit (A-07), a hysteretic I–V at low temperature with Ir/Ic = 0.88 (A-06), and a sheet resistance ≈417 Ω/□ comparable to SNSPD films (A-05). All derived numbers recompute.
- **Fast photoresponse up to 10.1 K (B-09).** Three independent kinds of record (single-shot oscilloscope traces, time-tagged arrival histograms, and count rates) show sub-ns responses at 10.1 K. Prior Fe-based photoresponses in the sources checked were bolometric and slower (E-06, C-015, C-017).
- **Measured pulse decay (B-03, B-07).** The recorded output pulses fall to 30% of peak in 206 ± 12 ps at 3.7 K and 268 ± 13 ps at 10.1 K, flat to 8 K and rising above; the definition follows the cuprate-detector literature (C-005).
- **Inductive estimate (B-06, B-08, E-05).** The paper's own Lk ≈ 0.37 nH and 1–9 ps L/R time recompute from the cited formula (C-002), and the Lk□ ≈ 44 pH comparison with MgB2 and SNSPD films is correct (C-014). The paper draws the right consequence: the measured τ30 is not an L/R time.
- **Latch-free operation (E-01).** Arrival histograms at 0.6–0.95 Ic at every temperature, including 3.7 K where the DC I–V is hysteretic, and regular pulse trains at 10.1 K show the device returns to the superconducting state between laser pulses (400 ns), against an expectation of latching for short wires (C-010, C-011).
- **Jitter values (C-01, C-02, C-03, C-04).** The measured system jitter, its bias and temperature trends, and the ≈12% effect of the 54 ps instrument contribution are as stated; not deconvolving is the right choice.
- **Not an efficient single-photon detector.** About 10^4 absorbed photons give only ≈50% switching probability at 10.1 K (D-07), so in its present form the device is not a practical single-photon detector (narrower form of D-04).
- **Candidacy (E-08).** As worded, a candidate platform for fast detectors at ≈10 K.
- The paper is open about its limits: it states that τ30 is not solely an L/R time, that bandwidth may limit reset and jitter, that the jitter model does not exclude other models, and that the two-probe configuration is a limitation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Reset time not shown to be the device's (B-04; also B-05, E-04).** The title and abstract present ≈206–268 ps as the device's reset time. The evidence is the 30% decay of the recorded output pulse (Fig. 2). The paper's own inductive estimate is 1–9 ps (p. 5), the readout bandwidth and passband for Fig. 2 are not given, the pulse has the shape of one lobe of a band-limited response with ≈2.2 GHz ringing on either side, and the 30% level (≈1 mV) lies within the ringing amplitude (≈0.5–1 mV, Fig. 2b). In the cited reset literature, recovery is tested as recovery of detection probability after an event (C-003, C-001), and the circuit model cited for the τ30 formula is stated to hold only when recovery is longer than line delays of a few ns (C-001). Recovery is shown here only on the 400 ns laser period. Resolution: the measured impulse response of the readout chain and a double-pulse (or rate-dependent) switching-probability measurement, which the paper itself proposes.

**Jitter model consistency is partial (C-08; C-06, C-05).** The abstract calls the jitter "qualitatively consistent" with a photo-induced electrothermal-instability model. The model's bias dependence is an empirical factor (p. 7), its only physical input λ ∝ (1 − T/Tc) is derived in the missing SI S5 (C-06), and it predicts a 1.55× rise from 3.7 to 7.0 K where the data are flat (Fig. 3c; the paper notes the overestimate). The paper names electrical noise as the first jitter contribution but never quantifies it; system jitter is known to follow the pulse SNR, which scales with absolute bias current (C-009), and absolute bias at fixed Ib/Ic halves between 3.7 and 10.1 K. The optical power for Fig. 3 is not stated, and amplitude walk could produce the late tails (C-05). Resolution: SNR and edge slope at each (T, Ib), with the electrical-noise jitter removed before fitting.

**Energy-threshold interpretation not demonstrated (D-04; B-01, E-07).** The abstract says switching statistics "show" an energy-threshold switch rather than a single-photon detector. A per-photon probability η ≈ 6 × 10⁻⁵ would reproduce both p ≈ 0.48 at 50 nW and "nearly every pulse" at 170 nW (p ≈ 0.89), so the statistics shown do not separate a threshold from a weak single-photon response. The amplitude argument relies on the SNSPD condition Rs ≫ Rload (C-003), but with Rc ≈ 0.4 kΩ in the loop the paper's own diversion fraction Rs/(Rs + Rc + Rload) runs from 48% (one square) to 89% (whole bridge), so amplitude growth with power is expected under either picture. The standard test, count rate versus attenuated power on a log–log plot (C-005, C-008), is not reported. The absorbed photon number rests on SI S1 (D-05). Relatedly, that the response is a resistive switch across the channel is inferred, not shown: amplitudes are uncalibrated and nearly equal at 3.7 and 10.1 K although the bias differs by ≈2× (B-01).

## 4. Minor and cosmetic points

- A-04: the two-probe I–V branch reaches Ic at ≈15–20 mV (≈0.6–0.8 kΩ), not the 0.4 kΩ used as Rc; contacts may be non-ohmic or part of the bridge dissipates. Order-of-magnitude estimates survive.
- E-02: the current-diversion explanation of latch-free operation is static; latching depends on return time versus cooling time (C-010), and the paper's 1–9 ps L/R estimate would favour latching. Untested.
- C-10: "fundamentally distinct" from vortex-crossing detection is not tested; switching is stochastic at 50 nW.
- C-05: late tails attributed to latency variation; amplitude walk not excluded.
- E-04: the reset comparison with low-Tc detectors compares an 8-square bridge with thousand-square meanders; the advantage is geometric.
- E-07: the projection to single-photon detection is arithmetic on an unmeasured scaling.
- No uncertainties on jitter points, photon numbers, Rc, J0 or r; counts per histogram and pulses per τ30 average not stated.
- The paper describes [53] as a "thermal-fluctuation" jitter model; the source attributes jitter to absorption position and Fano fluctuations (C-006).
- Device 2 jitter was extracted by a Gaussian fit, unlike Device 1, so 187 ps and 370–470 ps are not directly comparable (E-03).
- Reference [47] carries an erratum (APL 129, 199901, 2026) whose content could not be read (C-021).

## 6. References

- [47] Wang et al. 2025 (C-001): supports in part. The L/(Rload + Rseries) form and the latching risk of series resistance hold, in a ns, lumped-circuit regime unlike this device's; an erratum exists and could not be read.
- [40] Annunziata et al. 2010 (C-002): supports. The Lk formula is the source's eq 6 at T ≪ Tc.
- [45] Kerman et al. 2006 (C-003): supports in part. Reset and amplitude statements hold for Rn ≫ 50 Ω; the paper applies the amplitude argument outside that limit.
- [14] Charaev et al. 2023 (C-005): supports. Same τ30 convention; the source also applies the power-dependence single-photon test that this paper omits.
- [58] Skocpol et al. 1974 (C-004): could not access; no verdict rests on it.
- Other sources opened confirm the paper's uses: C-006, C-008, C-009, C-010, C-011, C-012, C-014, C-015, C-016, C-017, C-018.
- All 67 reference records match Crossref (verify_citations.py). Notices: erratum on [47]; Publisher's Notes on [25] and [41]; Crossref in-place correction flags on [3] and [53].

## 7. Methods

- RF readout and reset measurement: CPW design and the explicit L/R estimate are sound; the readout chain is uncharacterized and recovery is not measured (Topic 1).
- Jitter measurement: clearly described and correctly not deconvolved; the electrical-noise term, power, and uncertainties are missing (Topic 2).
- Optical calibration: incident numbers recompute; absorbed numbers and spot size are only in SI S1 (Topic 3).
- Transport: two-probe only, acknowledged; contact resistance appears current-dependent (Topic 4).
- Model fitting: eq 3 is presented candidly as partly empirical; no uncertainties or residuals (Topic 5).
- Single-photon test: missing (Topic 6).
- Preparation: glovebox transfer and in situ hBN capping are appropriate; Device 2 independently fabricated but its data and the device yield are unavailable (Topic 7).
- Availability: data on request; SI not posted (Topic 8).

## 8. What would settle the open questions

There are no Critical findings. Most decisive first:

1. Double-pulse switching probability versus pulse separation (≈0.1–10 ns) and the measured impulse response of the readout chain (B-04).
2. Switching probability versus mean absorbed photon number on a log–log plot over 1–2 decades at fixed bias and temperature (D-04).
3. Pulse SNR and rising-edge slope at each bias and temperature in the jitter chain, with the optical power stated, and electrical-noise jitter removed before fitting eq 3 (C-08).
4. Gain-calibrated pulse amplitude versus Ib at fixed optical energy (B-01).
5. Posting SI S1–S8 (spot size and absorptance, AFM, dark counts, eq 3 derivation, Device 2), which would resolve all five Cannot Evaluate verdicts.
6. Four-probe or contact characterization on Device 1 (A-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-09: fast photodetection above liquid-helium temperature, up to at least 10.1 K | established |
| E-01: self-resets without latching across the tested bias range | established |
| B-03: average τ30 of 206 ps at 3.7 K and 268 ps at 10.1 K (output-pulse decay) | established |
| B-04: sub-nanosecond device reset time (title) | established in part |
| C-01: minimum timing jitter ≈115 ps at 3.7 K | established |
| C-02: jitter 370–470 ps at 10.1 K | established |
| C-08: jitter qualitatively consistent with an electrothermal-instability model | established in part |
| D-04: energy-threshold switch rather than a single-photon detector | established in part |
| E-08: iron-based superconductors are candidates for fast photodetectors with simpler cryocoolers | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flake thickness 36 nm (AFM, SI) | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Bridge 0.9–1.0 µm × 8 µm | 1 | Supported | none | Medium |
| A-03 | Tc = 13.1 K, RN ≈ 3.9 kΩ | 1 | Supported | none | High |
| A-04 | Rc ≈ 0.4 kΩ from residual resistance | 1 | Partially Supported | Minor | Medium |
| A-05 | R□ ≈ 417 Ω/□, ρ ≈ 1500 µΩ cm | 1 | Supported | none | Medium |
| A-06 | Ic = 24.8 µA, Ir = 21.8 µA at 3.7 K | 1 | Supported | none | Medium |
| A-07 | Ic(T) fit, Tc = 13.3 K | 1 | Supported | none | High |
| A-08 | ∆0 = 1.99 meV from BCS ratio | 1 | Supported | none | Medium |
| B-01 | Photons switch the bridge to a resistive state | 2 | Partially Supported | Major | Medium |
| B-02 | 2.2 GHz oscillation is readout ringing | 1 | Supported | none | Medium |
| B-03 | τ30 = 206 ± 12 ps (3.7 K), 268 ± 13 ps (10.1 K) | 2 | Supported | none | Medium |
| B-04 | Device resets in 206 ps (sub-ns reset) | 2 | Partially Supported | Major | Medium |
| B-05 | Low square count + CPW permit fast reset | 2 | Partially Supported | Minor | Medium |
| B-06 | Lk ≈ 0.37 nH; L/R τ30 ≈ 1–9 ps | 1 | Supported | none | High |
| B-07 | τ30 flat to 8 K, rising above | 1 | Supported | none | Medium |
| B-08 | Rise above 8 K not from Lk | 1 | Supported | none | Medium |
| B-09 | Fast photodetection above LHe temperature | 2 | Supported | none | High |
| C-01 | Jitter 230 → 115 ps at 3.7–7 K | 2 | Supported | none | Medium |
| C-02 | Jitter 370–470 ps at 10.1 K | 2 | Supported | none | Medium |
| C-03 | 54 ps instrument term changes minimum by 12% | 1 | Supported | none | Medium |
| C-04 | Delay shift ≈250 ps from 3.7 to 10.1 K | 1 | Supported | none | Medium |
| C-05 | Tails characteristic of latency variation | 2 | Unsupported | Minor | Medium |
| C-06 | λ ∝ (1 − T/Tc) and eq 3 (SI S5) | 2 | Cannot Evaluate | Major | Medium |
| C-07 | Fit J0 ≈ 72 ps, r ≈ 3.5 | 1 | Supported | none | Medium |
| C-08 | Jitter consistent with electrothermal model | 2 | Partially Supported | Major | Medium |
| C-09 | No dark counts 0.6–0.95 Ic (SI S4) | 1 | Cannot Evaluate | Minor | Medium |
| C-10 | Fundamentally distinct from vortex-crossing | 2 | Unsupported | Minor | Medium |
| D-01 | Half of pulses respond at 50 nW, nearly all at 170 nW | 1 | Supported | none | Medium |
| D-02 | Mean amplitude 18 → 53 mV | 1 | Supported | none | Medium |
| D-03 | SNSPD amplitude independent of power | 1 | Supported | none | High |
| D-04 | Energy-threshold switch, not single-photon detector | 2 | Partially Supported | Major | Medium |
| D-05 | ≈1.1 × 10^4 photons absorbed (SI S1) | 1 | Cannot Evaluate | Minor | Medium |
| D-06 | Switching rate rises from 8 µA, saturates near 11 µA | 1 | Supported | none | High |
| D-07 | Plateau = per-pulse probability ≈0.48, lower bound | 1 | Supported | none | Medium |
| E-01 | No latching at any bias or temperature | 2 | Supported | none | Medium |
| E-02 | Current diversion explains latch-free operation | 2 | Unsupported | Minor | Medium |
| E-03 | Device 2 reproduces (SI S6, S7) | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | Reset shorter than low-Tc detectors | 2 | Partially Supported | Minor | Medium |
| E-05 | Lk□ ≈ 44 pH between MgB2 and SNSPD films | 1 | Supported | none | High |
| E-06 | Fast self-resetting Fe-based detector was an open question | 2 | Supported | none | Medium |
| E-07 | Narrowing/thinning cuts threshold ≈100× | 2 | Partially Supported | Minor | Medium |
| E-08 | Fe-based SCs are candidates for fast detectors with simpler cryocoolers | 2 | Supported | none | Medium |

Totals: 26 Supported, 8 Partially Supported, 3 Unsupported, 0 Contradicted, 5 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., APL 127, 212601 (2025) | full_text (arXiv) | confirmed |
| C-002 | Annunziata et al., Nanotechnology 21, 445202 (2010) | full_text (arXiv) | confirmed |
| C-003 | Kerman et al., APL 88, 111116 (2006) | full_text (arXiv) | confirmed |
| C-004 | Skocpol, Beasley, Tinkham, JAP 45, 4054 (1974) | metadata | unverified |
| C-005 | Charaev et al., Nat. Nanotechnol. 18, 343 (2023) | full_text (arXiv) | confirmed |
| C-006 | Vodolazov, PRApplied 11, 014016 (2019) | full_text (arXiv) | confirmed |
| C-007 | Gol'tsman et al., APL 79, 705 (2001) | metadata | unverified |
| C-008 | Natarajan, Tanner, Hadfield, SUST 25, 063001 (2012) | full_text (arXiv) | confirmed |
| C-009 | You et al., AIP Adv. 3, 072135 (2013) | full_text (arXiv) | confirmed |
| C-010 | Kerman et al., PRB 79, 100509(R) (2009) | full_text (arXiv) | confirmed |
| C-011 | Annunziata et al., JAP 108, 084507 (2010) | full_text (arXiv) | confirmed |
| C-012 | Chiles et al., APL 116, 242602 (2020) | full_text (arXiv) | confirmed |
| C-014 | Charaev et al., Nat. Commun. 15, 3973 (2024) | full_text (arXiv) | confirmed |
| C-015 | Jing et al., PRX 15, 031027 (2025) | full_text (arXiv) | confirmed |
| C-016 | Pagano et al., Nanomaterials 10, 862 (2020) | abstract | confirmed |
| C-017 | Rehm et al., IEEE TAS 23, 7501105 (2013) | full_text (arXiv) | confirmed |
| C-018 | Cherednichenko et al., SUST 34, 044001 (2021) | abstract | confirmed |
| C-021 | Wang et al., Erratum, APL 129, 199901 (2026) | metadata | unverified |
| C-022 | Homes et al., PRB 81, 180508(R) (2010) | metadata | unverified |
| C-024 | Bulaevskii, Graf, Kogan, PRB 85, 014505 (2012) | metadata | unverified |

## Appendix C: Limits of this review

- Supporting Information S1–S8 and Tables S1–S2 were not supplied and are not on arXiv; A-01, C-06, C-09, D-05 and E-03 are Cannot Evaluate, and amplifier, oscilloscope and optical-setup details could not be checked.
- Raw waveforms and time tags are available only on request; values were read from the figures.
- Published versions of most references were not reachable (publisher hosts blocked or paywalled); arXiv preprints were read instead, which may differ from the published text. The erratum on [47] could not be read.
- Skocpol et al. 1974 [58], Gol'tsman et al. 2001 [5], Homes et al. 2010 [25] and Bulaevskii et al. 2012 [57] were not opened.
- No independent literature search for prior Fe-based photodetectors was run beyond the paper's own references.
- No sub-agents were used: no sub-agent tool was available, so all phases, including verification, ran in a single context.
