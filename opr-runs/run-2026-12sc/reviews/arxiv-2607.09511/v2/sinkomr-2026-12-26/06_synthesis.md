# Review of "Coherent parity oscillations in coupled minimal Kitaev chains"

| | |
|---|---|
| Paper | arXiv:2607.09511v2 (24 Nov 2026); a published version exists (doi:10.1038/s41586-026-11309-6), not reviewed |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports time-domain parity oscillations between two two-site Kitaev chains in an InSb nanowire, coupled through a fifth dot and read out in single shot. The central observation holds: oscillations appear in both total-parity manifolds, their frequency follows the coupler voltage and the loop flux, and hybrid-gate detuning removes them in the pattern expected for two coupled chains. Three headline statements are stronger than the evidence: the two frequencies agree only to about 5 %, so equality is not shown; agreement with the model is qualitative; and "a qubit" has been shown with rotation about one axis only. A further comparison with a charge qubit does not reach a charge-qubit configuration (Minor). No finding is Critical.

**In plain language.** The experiment makes a two-state system switch back and forth in a controlled way and reads out which state it is in. That part is well shown. It is a first step toward a qubit rather than a complete one, and how closely it behaves like the ideal theory is described more strongly than it was measured.

## 2. What the paper establishes

- Single-shot parity readout of the coupled system, with about 5 % leakage (A-01, A-02, A-03).
- A way to tune each chain with pulsed charge-stability diagrams, checked in both parity manifolds (A-04, A-05, C-06).
- Coherent parity oscillations controlled by the coupler (B-01); at 9.8 mV, 26 ± 2 ns decay at 106.7 MHz, reproduced by an independent refit (B-02).
- Flux control with one h/2e period through the loop (B-06, B-07).
- Oscillations in both manifolds with opposite detuning selection rules (C-01, C-03, C-04, C-05, C-07).
- Single-dot and same-chain detuning behave differently, as two-site chains should (D-01, D-02).
- Qualitative reproduction by simulation (E-02), encoding in poor man's Majoranas of minimal chains (E-05), and open data and code that reproduce the quoted fits (E-07). No earlier demonstration was found, on a limited search (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Qubit" rests on rotation about one axis (E-03)

Initialization, readout and coupler-driven oscillation are shown, with about three periods within the decay time. There is no second rotation axis, no Ramsey or idle coherence time and no gate or readout fidelity. The established statement is coherent one-axis oscillation between parity states of two coupled minimal chains. A Ramsey experiment with a controlled z rotation would resolve it.

#### I-2: Equal frequencies are not shown; they agree to about 5 % (C-02)

The paper's own Fig. 3h values differ by 4.3 ± 0.6 MHz (fit errors). In a refit of the deposited data [C-006], f_odd exceeds f_even at 24 of 28 coupler voltages, by about 5 % on average. The body says "about 5 %" and the Fig. 3 caption "nearly equal"; the abstract says "equal". Residual Majorana overlap (|ε14/ε23| ≈ 0.026), a residual longitudinal term, or a difference between the separately calibrated even and odd sweeps could each produce the offset, and run-to-run spread of the frequency at nominally identical settings appears to be several percent. So neither equality nor a real difference is established. Interleaved, repeated even/odd measurements would settle it.

![Relative even–odd frequency difference against coupler voltage](figures/even_odd_offset.png)

*What to look at: most points lie above zero. Redrawn by this review from the figure data of Zatelli et al., Zenodo record 21280458 (CC BY 4.0), related to Fig. 3b of arXiv:2607.09511; independent fits, fit errors only.*

#### I-3: Agreement with the model is qualitative (E-01)

The simulations reproduce the trends, but noise widths were chosen to match, lever arms are assumed, nothing is overlaid and no decay time is predicted. With the assumed lever arm of 0.03 and one width metric chosen by this review, the measured detuning widths are about 25–75 % of the simulated ones; with a second metric the ratios run from about 30 % to above 100 %. The inner-pair sweep is narrower than the outer-pair sweep on both, where the model gives similar values, although unequal lever arms could cause that. This shows that "close agreement" has not been demonstrated, not that the model is wrong.

![Visibility width per detuning configuration, measured and simulated](figures/detuning_widths.png)

*What to look at: the pattern of bar heights differs, most for L2 and the inner pair. Computed by this review (Fourier-amplitude width metric) from the figure and simulation datasets of Zatelli et al., Zenodo record 21280458 (CC BY 4.0); related to Fig. 4 and Fig. ED10 of arXiv:2607.09511.*

## 4. Minor and cosmetic points

- B-03: inverse-detuning law holds only below about 10.8 mV (1.84 GHz predicted against 0.48 GHz measured at 11.2 mV); quoted K and V0 errors are about ten times too small (reduced χ² ≈ 89).
- B-04: the 55–100 ns decay times at low V_C come from traces with little oscillation amplitude; a maximum of about 30–40 ns remains.
- B-05: the assignment of two dephasing mechanisms is untested; later theory with shared authors says the data do not fix the dominant channel [C-005] (preprint).
- D-03: the outer-pair sweep is two to three times broader than same-chain sweeps, not clearly "on a similar scale".
- D-04: dependence on all four dots is shown; "confirming" the spatial distribution is stronger.
- D-05: the charge-qubit comparison is not established. The Fig. 4g,h sweeps span about ±12 µeV (assumed lever arm), less than the 20 µeV tunnelling and pairing of the paper's model, so the detuned dots need not drop out of the chains; in the inner-pair sweep the two resonant dots do not touch the coupler. A much wider outer-dot detuning, or a separately tuned double dot, would be a test. Minor because neither the abstract nor the conclusion rests on it.
- C-08 (cosmetic): Methods XI omits a factor of two in f = 2(ε23 ± ε14)/h.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Deep-dives: [3] supports the protection and poor man's Majorana statements [C-001]; [6] supports the Hamiltonian and the even/odd prediction [C-002]; [8] supports charge-noise dephasing in this platform in general, not the two-regime assignment [C-003]; [27] supports the readout method [C-004]. All read as arXiv versions. Reference [24] carries a correction notice on its record; no finding depends on it. References [28, 41, 45, 48] were not record-checked.

## 7. Methods

Sound: single-shot readout, flux and dual-manifold controls, disclosure of retuning and jumps, public data and code. Gaps: fit-quality cuts and reproducibility errors; one-axis control; visual-only model comparison; one device.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Ramsey and two-axis control (I-1).
2. Interleaved, repeated even/odd frequency measurements (I-2).
3. Measured lever arms, t and Δ, with model overlays including T2 against V_C (I-3, B-05).
4. Wider outer-dot detuning or a separately tuned double-dot control (D-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: coupler-controlled parity oscillations | established |
| C-01: oscillations in both manifolds | established |
| C-02: equal frequencies | established in part |
| E-01: close agreement with model | established in part |
| E-03: demonstration of a Majorana parity qubit | established in part |
| E-04: first coherent control | established |
| E-05: encoding in minimal-chain Majorana modes | established |

E-04 carries low confidence: priority rests on a limited search.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single-shot readout | 1 | Supported | none | High |
| A-02 | what readout resolves | 1 | Supported | none | High |
| A-03 | leakage 5 % | 1 | Supported | none | High |
| A-04 | charge-stability tuning | 2 | Supported | none | High |
| A-05 | odd-manifold verification | 1 | Supported | none | High |
| B-01 | parity oscillations | 2 | Supported | none | High |
| B-02 | T2 and f at 9.8 mV | 1 | Supported | none | High |
| B-03 | inverse detuning law | 2 | Partially Supported | Minor | High |
| B-04 | non-monotonic T2 | 2 | Partially Supported | Minor | High |
| B-05 | two dephasing regimes | 2 | Unsupported | Minor | Medium |
| B-06 | flux period | 1 | Supported | none | High |
| B-07 | coupling vanishes at π | 2 | Supported | none | High |
| C-01 | both manifolds oscillate | 2 | Supported | none | High |
| C-02 | equal frequencies | 2 | Partially Supported | Major | Medium |
| C-03 | diagonal selection | 2 | Supported | none | High |
| C-04 | single hybrid detuning | 1 | Supported | none | Medium |
| C-05 | parity-selective preservation | 2 | Supported | none | High |
| C-06 | both manifolds needed | 1 | Supported | none | High |
| C-07 | approximately parity independent | 2 | Supported | none | Medium |
| C-08 | frequency formula | 1 | Contradicted | Cosmetic | High |
| D-01 | single-dot detuning | 1 | Supported | none | High |
| D-02 | same-chain detuning | 1 | Supported | none | High |
| D-03 | cross-chain detuning scale | 1 | Partially Supported | Minor | Medium |
| D-04 | distributed over four sites | 2 | Partially Supported | Minor | Medium |
| D-05 | charge-qubit comparison | 2 | Unsupported | Minor | Medium |
| E-01 | close model agreement | 2 | Partially Supported | Major | Medium |
| E-02 | model reproduces main observations | 2 | Supported | none | Medium |
| E-03 | qubit demonstration | 3 | Partially Supported | Major | Medium |
| E-04 | first coherent control | 3 | Supported | none | Low |
| E-05 | encoded in Majorana modes | 3 | Supported | none | Medium |
| E-06 | protected qubit in longer chains | 2 | Supported | none | Medium |
| E-07 | data and code available | 1 | Supported | none | High |
| E-08 | exponential protection | 1 | Supported | none | High |
| E-09 | poor man's Majorana properties | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Leijnse & Flensberg 2012 | full text (arXiv) | confirmed |
| C-002 | Tsintzis et al. 2024 | full text (arXiv) | corrected |
| C-003 | Pan et al. 2025 | full text (arXiv) | confirmed |
| C-004 | van Loo et al. 2026 | full text (arXiv) | corrected |
| C-005 | Miles et al. 2026, preprint | full text (arXiv) | confirmed |
| C-006 | Zenodo data and code record | full text (README, figure datasets) | confirmed |

## Appendix C: Limits of this review

- One device's data; the published journal version was not opened.
- The raw-data archive and the theory-code archives on Zenodo were not opened; the simulation files among the figure datasets were.
- The reanalysis used assumed lever arms and a metric chosen by this review; Fig. 3h–j coupler amplitude was assumed to be 9.8 mV.
- Cited works were read as arXiv versions.
- The novelty search was limited. The source list covers the sources the findings rest on; core-checklist benchmark papers are not cited in the findings.
