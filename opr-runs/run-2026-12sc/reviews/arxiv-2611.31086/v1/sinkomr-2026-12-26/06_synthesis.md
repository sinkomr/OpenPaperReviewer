# Review of "Optimization of Piezo Operation for Superconducting TESLA Cavities at EuXFEL"

| | |
|---|---|
| Paper | arXiv:2611.31086v1 (published as IPAC2025 THPS040, doi:10.18429/JACoW-IPAC2025-THPS040; running text matches) |
| Notices on the paper | none found on the arXiv abstract page or the DOI landing page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a live optimisation of the piezo drive that compensates Lorentz-force detuning on one EuXFEL RF station: a double-period sine instead of a single one, and a cubic spline in place of its abrupt start. The data support a real gain. Double-period pulses need the lowest amplitude; the best of them about halves it against single pulses at 275 or 300 Hz; the summed energy of the 30 cavities plotted falls by a factor of about 2.2; and the tabulated onset quantity ("inrush") falls about sixfold with unchanged settling time. The main limits are elsewhere. The "inrush" unit (mA/s) does not fit a millisecond pulse on a microfarad load, so the quantity that fell is unclear. No data show that the best frequency is the same for all cavities. Reliability, stability and sustainability are inferred, not measured. The most important gap is this last one: the paper's wider conclusions go beyond its energy and onset measurements.

**In plain language.** Small electric actuators squeeze accelerator cavities to keep them in tune. The authors found a drive signal that does this with about half the voltage and energy and a softer start, and their measurements largely support that. The paper does not show that the actuators will last longer or that the machine runs more steadily.

## 2. What the paper establishes

- Pulse shape and frequency change the required amplitude considerably (C-01).
- Double-period pulses need the lowest amplitude, C2 near 275 Hz lowest of all (C-04), and the chosen 275 Hz matches that minimum (C-03).
- C2 reduces the required amplitude by about two against conventional single pulses (C-05).
- Over 30 cavities the plotted double-pulse energies total less than half the single-pulse ones (C-06).
- The tabulated onset quantity falls from 200 to 33 with unchanged settling time and energy (part of D-01; D-02; E-02).
- The automated procedure brings the flat-top detuning of the cavity shown to within about 10 Hz (A-04); the drive requirements and fragility match DESY's earlier description (A-01, A-02, A-03).
- The spline construction, with C² joins and one free knot, is consistent (B-03).

Done well: a comparison made on the accelerator's own cavities under one RF condition, with a stated completion criterion, and per-cavity energies shown in full, including the cavities that gain nothing.

How far the factor of two goes (values read from Fig. 4, ±0.2 V):

| Comparison | Amplitude ratio | V² × periods, single ÷ double |
|---|---|---|
| C vs C2, 275 Hz | 2.0 | 2.0 |
| B vs C2, 275 Hz | 1.9 | 1.7 |
| B at 230 Hz (best single) vs C2 at 275 Hz | 1.6 | 1.3 |
| A, B, C vs C2, about 300 Hz | 1.8, 2.1, 1.9 | 1.6, 2.2, 1.8 |
| B vs B2, 275 Hz | 1.4 | 1.0 |
| B at 230 Hz vs B2 at 280 Hz | 1.25 | 0.8 |

It holds against single pulses at the two frequencies the paper names for operation. It would be smaller (1.6 in amplitude, about 1.3 in estimated energy) against a single pulse B retuned to 230 Hz, and B2 alone saves no energy against B. The energy column assumes the paper's scaling with amplitude squared and duration, and Fig. 4 names no cavity.

![Required amplitude against frequency for the five pulse types](figures/fig4_amplitude_vs_frequency.png)

*Compare the single pulses at 275-300 Hz with C2 (about half), and B near 230 Hz (15.5 V) with C2 near 275 Hz (9.6 V). Fig. 4 of M. Grecki et al., arXiv:2611.31086 (published version CC BY 4.0, doi:10.18429/JACoW-IPAC2025-THPS040); cropped.*

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Inrush" is not defined and its unit does not fit (D-01)

Table 1 gives 200 and 33 mA/s. With i = C dV/dt, C = 5 µF [C-001], amplitude 15 V and 275 Hz, the peak current is ωCV ≈ 0.13 A and the peak rate ω²CV ≈ 220 A/s (30-600 A/s for 1-10 µF and 10-20 V). A rate of 200 mA/s would move the current by about 1.5 mA in a 7 ms pulse. The entry may be a current step in mA or a rate in A/s; the paper does not allow a choice. The paper means the inrush at the pulse onset (Introduction, p. 2) and the ratio of the two entries does not depend on the unit, but the reader cannot tell what was reduced. The spline replaces the first quarter period only (Eq. 1), so it does not lower the peak current later in the pulse. Resolution: measured current traces for both drives and a definition of the tabulated quantity.

#### I-2: Optimal frequency per piezo is asserted without data (C-02)

The claim justifies one default of 275 Hz for all cavities. No per-cavity frequency result is shown, and cavity responses are reported to differ individually [C-002]. Resolution: the distribution of best frequency and the penalty at 275 Hz.

#### I-3: Reliability, stability and sustainability are not measured (E-01, E-04)

Less energy and a softer onset are lower loads on the piezo. No ageing, failure, temperature, vibration or detuning-stability comparison is shown. The reliability argument rests on a lifetime law whose sources could not be opened here [C-003], [C-004] (A-08) and on taking temperature as constant (A-07). Resolution: temperature, failure and stability records before and after.

## 4. Minor and cosmetic points

- A-06: the pulses of Fig. 1 have a period of 1.25 ms (800 Hz), while the text and Fig. 4 work at 200-400 Hz. Check the time axis.
- A-05: "demonstrated in Fig. 1" should be Fig. 2.
- A-07: the bath fixes the ambient, not the piezo's temperature, which depends on the drive [C-001], [C-005], [C-006]. At these amplitudes the rise is probably small (about 1 mW on assumed C and tan δ), but this is not shown.
- A-08: cited lifetime sources unread; applicability to pulsed cryogenic operation not argued.
- A-09: the "operational experience" on current slope is not shown.
- B-01: Fig. 5 has 30 of 32 cavities; Fig. 4 names none.
- B-02: a single 10 Hz threshold is applied to parameters in Hz, Hz/s and Hz/s².
- B-04: Eq. (2) adds quantities of different units, so w = 0.5 has no unit-independent meaning; it penalises voltage slope (current), not current slope.
- E-03: the deployment outcome is stated without data.
- E-05: procedure transferable; numbers shown for one station only.
- Also worth stating, although C-05 and C-06 stand: which single pulse, frequency and timing are the reference; how energy was obtained; why Table 1's 0.71 "mW" differs from Fig. 5 (means 0.96 and 0.44 mJ).
- Fig. 3 has no axis labels or units.

## 6. References

[2] (Piezo control for XFEL) was read and supports its use; it also supplies the capacitance estimate and treats piezo temperature as a limit. [3] (Schappert and Pischalnikov) was read and reports individually differing cavity responses. [4] and [5] could not be read, so the lifetime premise is unchecked. [1] and [6] were not opened (background). Two works not cited by the paper bear on self-heating [C-005], [C-006].

## 7. Methods

The amplitude scan is a sound design that lacks a named baseline, per-cavity amplitudes and residual detuning. Fig. 5 shows all cavities plotted but energy is undefined and disagrees with Table 1. The current figure has a unit problem. The spline joins are sound; its cost function is unit dependent. Thermal and lifetime premises are untested. Table 1's ± values are undefined and no data or code statement is given.

## 8. What would settle the open questions

1. Current waveforms with and without the smooth start, with the definition and unit of "inrush" (D-01).
2. Piezo temperature, failure and detuning-stability records (E-01, E-04, E-03).
3. Best frequency per cavity (C-02).
4. The single-pulse baseline, and per-cavity amplitude and energy for each pulse at its best setting (would firm up C-05 and C-06).
5. Energy definition and repetition rate reconciling Table 1 with Fig. 5; why two cavities are missing.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: configuration changes amplitude by tens of percent | established |
| C-04: double-period pulses most effective | established |
| C-05: amplitude reduced about twofold | established |
| C-06: net energy reduced about twofold | established |
| D-01: inrush reduced about 80 % | established in part |
| E-01: lower stress, better stability and sustainability | established in part |
| E-04: better efficiency, reliability, machine stability | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | drive requirements | 1 | Supported | none | High |
| A-02 | vulnerability and no replacement | 1 | Supported | none | High |
| A-03 | 300 Hz and the mechanical resonance | 1 | Supported | none | Medium |
| A-04 | near-zero detuning | 1 | Supported | none | High |
| A-05 | figure that demonstrates it | 1 | Contradicted | Cosmetic | High |
| A-06 | sample pulses of the search space | 1 | Contradicted | Minor | High |
| A-07 | voltage as the primary lifetime factor | 2 | Partially Supported | Minor | Medium |
| A-08 | exponential lifetime law | 2 | Cannot Evaluate | Minor | Low |
| A-09 | current slope and thermal runaway | 2 | Unsupported | Minor | Medium |
| B-01 | all 32 cavities characterised | 1 | Partially Supported | Minor | High |
| B-02 | stopping criterion | 1 | Partially Supported | Minor | High |
| B-03 | spline count | 1 | Supported | none | High |
| B-04 | cost function and weight | 2 | Partially Supported | Minor | High |
| C-01 | configuration matters | 2 | Supported | none | High |
| C-02 | optimal frequency is piezo independent | 2 | Unsupported | Major | High |
| C-03 | 275 Hz default | 1 | Supported | none | High |
| C-04 | double-period pulses most effective | 2 | Supported | none | Medium |
| C-05 | amplitude halves | 2 | Supported | none | Medium |
| C-06 | energy halves | 2 | Supported | none | Medium |
| D-01 | inrush reduction | 2 | Partially Supported | Major | Medium |
| D-02 | settling time and energy unchanged | 1 | Supported | none | High |
| E-01 | stress, stability, sustainability | 2 | Partially Supported | Major | High |
| E-02 | no change to hardware or control | 1 | Supported | none | Medium |
| E-03 | deployed without negative impact | 2 | Cannot Evaluate | Minor | High |
| E-04 | efficiency, reliability, stability | 2 | Partially Supported | Major | High |
| E-05 | applicable elsewhere | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Grecki et al., Piezo control for XFEL, arXiv:1803.09042 | full_text | confirmed |
| C-002 | Schappert and Pischalnikov, SRF2011 FRIOA01 | full_text | confirmed |
| C-003 | PI Ceramic lifetime test document | none | unverified |
| C-004 | Pertsch et al., ACTUATOR 2006 P11 | none | unverified |
| C-005 | Contreras-Martinez et al., NAPAC2019 WEPLM64 | full_text | confirmed |
| C-006 | Pischalnikov and Contreras-Martinez, arXiv:2305.06868 | full_text | confirmed |
| C-007 | Published version of the paper, IPAC2025 THPS040 | full_text | confirmed |

## Appendix C: Limits of this review

- [4] and [5] of the paper were not read (host blocked; not found by search). [1] and [6] were not opened.
- No raw data: values from Figs. 1, 2 and 4 were read from the images (about ±0.2 V, ±0.02 ms, a few Hz); Fig. 5 was digitised from the embedded image (about ±0.01 mJ).
- The current estimate assumes C from [C-001] (a nominal load figure); the cryogenic value at these amplitudes is not given in the paper.
- The self-heating estimate assumes C = 5 µF, tan δ = 0.02 and 20 drive cycles per second; none is given by the paper.
