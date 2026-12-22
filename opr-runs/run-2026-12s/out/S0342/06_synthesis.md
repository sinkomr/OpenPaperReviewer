# Review of "Sub-nanosecond reset time and timing jitter in superconducting Fe(Te,Se) microbridge photodetectors above 10 K"

| | |
|---|---|
| Paper | arXiv:2612.07899v1 |
| Notices on the paper | none found (arXiv listing checked) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supporting Information was not available.

## 1. Summary

The paper reports laser-triggered voltage pulses from an exfoliated, hBN-capped Fe(Te,Se) microbridge from 3.7 to 10.1 K: latch-free operation, output pulses of about 0.2-0.27 ns, and total timing jitter of about 115 ps (3.7 K) to 370 ps (10.1 K). The switching and jitter measurements stand. Two headline statements need narrowing. The "reset time" is the width of the pulse after the readout chain, not a measured recovery of the device (B-03). The "energy-threshold switch" identification is made without the count-rate-versus-power curve that would separate it from a low-efficiency photon process (D-01); what is shown is that single-photon operation has not been demonstrated.

**In plain language.** A tiny strip of an iron-based superconductor gives a very short electrical pulse when hit by a laser, and recovers by itself, up to about 10 degrees above absolute zero. The pulses really are short, but how fast the strip itself recovers was not directly measured. The test that would show how many light particles are needed to trigger it was not done.

## 2. What the paper establishes

- Laser-synchronous switching up to 10.1 K with self-reset and no persistent latching (B-01, B-02).
- Total measured jitter and its bias and temperature trends, with a collapse of the 3.7-7 K data (C-01, C-03), reported without deconvolution and with the instrument term stated (C-04).
- Average output-pulse τ30 is flat to 8 K and rises above (B-05); the kinetic-inductance estimate is correct and too small to explain it (B-06, B-07).
- A two-parameter jitter expression follows the overall trends, and consistency is all the abstract claims (C-08, C-09). The paper says this does not exclude other models.
- The candidacy statement, as worded, is supported (E-01). No detection efficiency is quoted for a device that has not shown single-photon response.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The quoted reset time is a readout pulse width (B-03)

Fig. 2b shows a pulse whose rise from 30% of peak to maximum lasts about as long as its fall to 30% (≈0.2-0.25 ns each), while the paper's own L/R estimate is about 1 ps. Ringing of ±0.4 mV on a 3.5 mV peak sits near the 30% level, and the 10.1 K trace only just crosses it. A band-limited chain produces this shape; amplifier bandwidth has hidden the true shape of short devices before [C-003]. Such a limit only broadens a pulse, so the sub-ns scale is likely to hold, but the specific values belong to device plus chain. The paper says the readout may influence the pulse and limit the value (pp. 5-6, 9), but the title, abstract, summary and the low-Tc comparison use it as the device's reset time. The narrower statement that holds: the amplified pulse falls to 30% in about 0.2-0.27 ns, and the device recovers fast enough to respond at 2.5 MHz; recovery proper is defined by when a second event registers [C-017]. Resolution: the chain's impulse response, and a double-pulse or repetition-rate measurement.

#### I-2: The detection regime, and the 10^4-photon threshold, are not established (D-01, D-02)

No switching rate versus incident power is shown, although the abstract cites "switching statistics". The standard test is the power law of count rate against power [C-001]. The paper's best argument is that the amplitude keeps growing with power, whereas a single-photon nanowire's amplitude is set by bias and load [C-003]. But a photon process of very low efficiency would give both reported switching fractions (about half at 50 nW, about 0.89 at 170 nW by Poisson statistics), and the growth of a mean over noisy pulses does not by itself exclude it. The lowest power measured, 50 nW, already gives a response half the time, and the paper states that the extrapolated 35-40 nW onset is not intrinsic. The absorbed-photon number rests on the missing SI (D-06). Resolution: rate versus power over two or more decades at fixed bias and trigger level, with the spot size given.

## 4. Minor and cosmetic points

- The jitter-peak shift in Fig. 3a is about 0.30 ns (peak) or 0.38 ns (centroid), not ≈250 ps (C-02).
- The model's delay shift (≈0.15 ns) is under half the measured one, and its distributions lack the tail (C-07).
- Electrical-noise and time-walk jitter are not bounded. A rough estimate (assumed σ_V ≈ 4.8 mV, 0.35 ns edge) gives 75-220 ps FWHM for the two-stage-chain amplitudes of 53-18 mV, so the instability mechanism and the latency origin of the tail are not isolated (C-10, C-05). The optical power of the jitter data is not stated.
- The current-diversion argument for latch-free operation does not treat the fast current return (B-08).
- Ic near Tc lacks a criterion (A-06); retrapping data at 10.1 K are not shown (A-05).
- Fig. 4d: 11 µA is about 0.94 Ic, not 0.9 Ic (D-07).
- The scaling projection to single-photon sensitivity rests on the unestablished threshold (E-02).
- "Shorter than" low-Tc reset times compares a readout width with other definitions (E-03).
- The ≈1.5% and >10% cuprate efficiencies (E-07) and the NbSe2 shunt result (E-08) were not found in the versions of the sources that could be opened; this is not a finding that they are wrong.
- "Above 10 K" in the title rests on 10.1 K (B-01).
- Claims resting only on the missing SI: A-01, A-02, B-09, C-06, D-06.

## 6. References

Refs 15, 20, 25, 30, 32, 33 and 60 support their use [C-002, C-006 to C-011]. Ref 45 supports the L/R statement and also shows that bandwidth can set the measured shape [C-003]. Refs 14 (efficiency numbers) and 61 (shunt) could not be checked in the versions reached. Ref 47 [C-017] has a published erratum, seen as a bibliographic record only and unverified [C-018]; nothing in this review depends on its content. Ref 2 supports the sub-3 ps figure [C-016]. Refs 36, 37, 63 and 67 were not read.

## 7. Methods

Sound: a seven-temperature jitter survey, stated instrument jitter, stated limits of the two-probe layout and readout, a second device (data not seen). Gaps: readout response not characterized, no rate-versus-power curve, no noise-jitter term, pulse and count numbers not stated, data on request only.

## 8. What would settle the open questions

No finding is Critical. The first two resolve the Major findings.

1. Switching rate versus incident power at fixed bias and trigger level.
2. Impulse response of the readout and a double-pulse recovery measurement.
3. Noise amplitude and edge slope at each jitter point; optical power used.
4. The Supporting Information, with spot size and absorptance, dark-count integration time and Device 2 data.
5. An electrothermal circuit simulation for the latch-free mechanism.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: photodetection up to 10.1 K | established |
| B-02: self-reset without latching | established |
| B-03: reset times 206 and 268 ps | established in part |
| C-01: jitter 115 to 370 ps | established |
| C-09: qualitative consistency with the model | established |
| D-01: energy-threshold switch, not single-photon | established in part |
| E-01: candidates for fast photodetectors | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thickness | 1 | Cannot Evaluate | Minor | High |
| A-02 | Four-probe zero resistance | 1 | Cannot Evaluate | Minor | High |
| A-03 | Tc and RN | 1 | Supported | none | High |
| A-04 | Sheet resistance and resistivity | 1 | Supported | none | Medium |
| A-05 | Weak hysteresis at 10.1 K | 1 | Unsupported | Minor | Medium |
| A-06 | Critical current and fit | 1 | Partially Supported | Minor | Medium |
| A-07 | Gap estimate | 1 | Supported | none | High |
| B-01 | Photodetection up to 10.1 K | 2 | Supported | none | High |
| B-02 | Latch-free self-reset | 2 | Supported | none | Medium |
| B-03 | Reset times 206 and 268 ps | 2 | Partially Supported | Major | Medium |
| B-04 | Ringing origin | 1 | Supported | none | Medium |
| B-05 | Temperature dependence of τ30 | 1 | Supported | none | High |
| B-06 | Kinetic inductance estimate | 1 | Supported | none | High |
| B-07 | Rise above 8 K not kinetic inductance | 2 | Supported | none | Medium |
| B-08 | Current diversion prevents latching | 2 | Unsupported | Minor | Medium |
| B-09 | Device 2 | 2 | Cannot Evaluate | Minor | High |
| C-01 | Minimum jitter 115 and 370 ps | 2 | Supported | none | Medium |
| C-02 | Centroid shift | 1 | Contradicted | Minor | High |
| C-03 | Bias collapse of jitter | 1 | Supported | none | High |
| C-04 | Deconvolution | 1 | Supported | none | High |
| C-05 | Tail assigned to latency | 2 | Unsupported | Minor | Medium |
| C-06 | No dark counts | 2 | Cannot Evaluate | Minor | High |
| C-07 | Model reproduces trends | 2 | Partially Supported | Minor | High |
| C-08 | Model fit parameters | 1 | Supported | none | High |
| C-09 | Consistency with instability model | 2 | Supported | none | Medium |
| C-10 | Jitter set by instability | 2 | Unsupported | Minor | Medium |
| C-11 | Jitter versus state of the art | 1 | Supported | none | Low |
| D-01 | Threshold switch, not single-photon | 2 | Partially Supported | Major | Medium |
| D-02 | Threshold of 10^4 photons | 2 | Partially Supported | Major | Medium |
| D-03 | Incident photons | 1 | Supported | none | High |
| D-04 | Detection fraction at two powers | 1 | Supported | none | Medium |
| D-05 | Amplitude grows with power | 2 | Supported | none | Medium |
| D-06 | Absorbed photons | 2 | Cannot Evaluate | Minor | High |
| D-07 | Rate saturation bias | 1 | Partially Supported | Minor | Medium |
| D-08 | Bias dependence of switching energy | 1 | Supported | none | Medium |
| E-01 | Candidates for fast detectors | 2 | Supported | none | Medium |
| E-02 | Scaling projection | 2 | Unsupported | Minor | Medium |
| E-03 | Faster reset than low-Tc | 2 | Partially Supported | Minor | Medium |
| E-04 | Higher-Tc advantage | 1 | Supported | none | High |
| E-05 | Kinetic inductance position | 1 | Supported | none | High |
| E-06 | Cuprate efficiency at 20 K | 1 | Supported | none | High |
| E-07 | Cuprate efficiencies at 25 K and 16 K | 1 | Cannot Evaluate | Minor | Medium |
| E-08 | NbSe2 shunt | 2 | Cannot Evaluate | Minor | Medium |
| E-09 | Thin flakes superconduct | 1 | Supported | none | High |
| E-10 | Novelty | 2 | Supported | none | Low |
| E-11 | Background | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | I. Charaev et al., Single-photon detection using high-temperature superconductors, Nat. Nanotechnol. 18, 343-349 (2023) | full_text | confirmed |
| C-002 | R. L. Merino et al., Two-dimensional cuprate nanodetector with single telecom photon sensitivity at T = 20 K, 2D Mater. 10, 021001 (2023) | full_text | confirmed |
| C-003 | A. J. Kerman et al., Kinetic-inductance-limited reset time of superconducting nanowire photon counters, Appl. Phys. Lett. 88, 111116 (2006) | full_text | confirmed |
| C-004 | L. You et al., Jitter analysis of a superconducting nanowire single photon detector, AIP Adv. 3, 072135 (2013) | full_text | confirmed |
| C-005 | F. Incalza et al., Fast-recovery epitaxial NbN superconducting nanowire single-photon detectors with saturated efficiency at 1550 nm in liquid helium (preprint) | full_text | confirmed |
| C-006 | I. Charaev et al., Single-photon detection using large-scale high-temperature MgB2 sensors at 20 K, Nat. Commun. 15, 3973 (2024) | full_text | confirmed |
| C-007 | F. Tang et al., Quasi-2D superconductivity in FeTe0.55Se0.45 ultrathin film, J. Phys. Condens. Matter 31, 265702 (2019) | full_text | confirmed |
| C-008 | C. Yue et al., Nanoscale inhomogeneous superconductivity in Fe(Te1-xSex) probed by nanostructure transport, ACS Nano 10, 429-435 (2016) | full_text | confirmed |
| C-009 | C. C. Homes et al., Electronic correlations and unusual superconducting response in the optical properties of FeTe0.55Se0.45, Phys. Rev. B 81, 180508(R) (2010) | full_text | confirmed |
| C-010 | V. Tsurkan et al., Physical properties of FeSe0.5Te0.5 single crystals grown under different conditions, Eur. Phys. J. B 79, 289-299 (2011) | abstract | confirmed |
| C-011 | A. J. Annunziata et al., Reset dynamics and latching in niobium superconducting nanowire single-photon detectors, J. Appl. Phys. 108, 084507 (2010) | full_text | confirmed |
| C-012 | G. J. Orchin et al., Niobium diselenide superconducting photodetectors, Appl. Phys. Lett. 114, 251103 (2019) | full_text | confirmed |
| C-013 | S. Pagano et al., Iron-based superconducting nanowires: electric transport and voltage-noise properties, Nanomaterials 10, 862 (2020) | full_text | confirmed |
| C-014 | R. Jing et al., Bolometric superconducting optical nanoscopy (BOSON), Phys. Rev. X 15, 031027 (2025) | full_text | confirmed |
| C-015 | J. Chiles et al., Superconducting microwire detectors based on WSi with single-photon sensitivity in the near-infrared, Appl. Phys. Lett. 116, 242602 (2020) | full_text | removed |
| C-016 | B. Korzh et al., Demonstration of sub-3 ps temporal resolution with a superconducting nanowire single-photon detector, Nat. Photonics 14, 250-255 (2020) | full_text | confirmed |
| C-017 | H. Wang et al., Controlling the recovery time of the superconducting nanowire single-photon detector with a voltage-controlled cryogenic tunable resistor, Appl. Phys. Lett. 127, 212601 (2025) | full_text | confirmed |
| C-018 | Erratum to C-017, Appl. Phys. Lett. 129, 199901 (2026) | metadata | unverified |

## Appendix C: Limits of this review

The Supporting Information (S1-S8, Tables S1-S2) was not available. Plot values were read from rendered figures. Sources were mostly read as preprints or accepted manuscripts, and by searching the relevant passages rather than in full; published versions may differ. References not listed in Appendix B were not opened. The novelty search was short.
