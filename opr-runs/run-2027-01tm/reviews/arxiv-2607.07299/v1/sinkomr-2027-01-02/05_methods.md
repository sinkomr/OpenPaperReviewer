# Phase 5: Methods deep-dive

## Topic 1: Hall readout and what it is sensitive to
**What the paper does.** Anomalous Hall loops (Fig. 2f) and R_xy after current pulses (Fig. 4) stand for the Néel state.
**What standard practice requires.** A demonstration that separates Néel reversal from switching of uncompensated interfacial spins [C-002].
**Assessment.** Gap. The Hall loops are clean, but no probe of L is used, and the bilayer symmetry allows a net moment along z as well as h (B-01).
**Claims affected.** B-05, D-05, G-02, H-05.
**What would close it.** XMLD-PEEM, NV magnetometry or equivalent on a device before and after pulses.

## Topic 2: Current switching
**What the paper does.** 10 ms pulses, 500 ms wait, 100 µA read; J assumes uniform current; H_x varied (Fig. 4).
**What standard practice requires.** Report of the switched fraction; anisotropy field for the threshold model [C-014]; control of heating [C-017].
**Assessment.** Sound: field-odd polarity over many fields and a zero-field null. Gap: the switched Hall amplitude (≤ 0.8 Ω) against the 170 K AHE of Fig. 2f (≈ 2.5 Ω) is not reported; H_K is not given; heating analysis is supplementary and unseen.
**Claims affected.** G-02, G-05, G-11.
**What would close it.** R_xy(H_z) on the switching device before and after, H_K, and several devices.

## Topic 3: Consistency between techniques
**What the paper does.** Compares PNR with SQUID (Figs. 3c, 2g) and quotes H_c from two places (Figs. 2f, 4e).
**What standard practice requires.** Same geometry and units before comparing.
**Assessment.** Gap. (a) PNR at 700 mT in plane against an out-of-plane hard loop; areal moment ≈ 1.8e−5 emu/cm^2 for one interface peak against m_i ≈ 0.6e−5 (calculation in E-03). (b) μ0H_c at 170 K: 68 mT (Fig. 4e) against ≈ 180 mT (Fig. 2f). (c) Figure of merit 11.8 is a slope, not the ratio (G-08).
**Claims affected.** E-03, E-07, G-08, G-09.
**What would close it.** In-plane magnetometry, device identities, a table of H_c and J_c.

## Topic 4: Polarized neutron reflectometry
**What the paper does.** Non-spin-flip data, field cooled in 700 mT in plane, Refl1D with DREAM.
**What standard practice requires.** NSF channels give the moment along the polarization axis [C-016]; element and coupling need other probes.
**Assessment.** Sound for the existence of in-plane magnetization; the data are public (doi:10.5286/ISIS.E.RB2400085-1, not opened). Gap: no element sensitivity; model alternatives are supplementary.
**Claims affected.** E-02, E-03, E-04, E-07.
**What would close it.** XMCD at Pt and Cr edges; publish the competing fits.

## Topic 5: Exchange bias and tunnel junction
**What the paper does.** In-plane AMR of a Fe trilayer after ±1 T out of plane; R(H_z) of an MTJ.
**What standard practice requires.** H_eb = (H_c+ + H_c−)/2 [C-002], training accounted for; layer assignment in a junction by control.
**Assessment.** Gap: the shown loops give −0.7, +1.6, −2.7, +1.6 mT, not ±5 mT; training is visible and not discussed; no non-magnetic-electrode control.
**Claims affected.** F-01, F-02, F-03, F-04.
**What would close it.** Tabulated coercive fields over repeated cycles; control junction.

## Topic 6: Magnetic order from SMR
**What the paper does.** y–z angular MR at 5 T, 300–390 K (Fig. 2d,e).
**What standard practice requires.** A negative SMR from an antiferromagnet needs L to turn perpendicular to H [C-015]; single-layer controls.
**Assessment.** Gap: CrSb and PtTe2 are both conducting; no control separates other MR terms; L is claimed to be along c.
**Claims affected.** C-04, C-05.
**What would close it.** Single-layer angle scans and an independent T_N.

## Topic 7: Availability, sample size and uncertainty
**What the paper does.** Data statement (main text, supplement; PNR DOI); code on request; error bars on Fig. 4d,e and PNR.
**What standard practice requires.** Numbers of devices and uncertainties on derived values.
**Assessment.** Partly sound. Numbers of samples or devices are not stated; AHC, T_N, TMR, 0.4 µB/Pt have no uncertainty. The supplement is published with the journal version and was not readable here.
**Claims affected.** D-04, C-05, E-04.
**What would close it.** Device counts, ρ_xx, a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties carried through | departs | Topic 7; D-04, E-04 |
| P-3 | Controls where effect absent | not enough detail to tell | D-02, D-06 |
| P-4 | Alternatives tested by measurement | departs | B-05, D-05, G-02 |
| P-5 | Processing steps described | departs | D-07 |
| P-6 | Strength of tier-3 evidence | departs | B-05, G-02 |
| P-7 | Conclusions match results | departs | H-05, H-07 |
| P-8 | Values consistent and recomputable | departs | Topic 3; F-01, G-08 |
| P-9 | Sample and device numbers | departs | Topic 7 |
| P-10 | Néel vector probed directly | departs | C-03, G-02 |
| P-11 | Switched fraction reported | departs | G-02 |
| P-12 | Ferromagnetic-like and thermal alternatives | not enough detail to tell | G-03, G-05 |
| P-13 | PNR geometry fits the claim | departs | E-03, E-07 |
| P-14 | Negative SMR physically possible | departs | C-04 |
| P-15 | Exchange bias definition and training | departs | F-01 |
| P-16 | TMR step assigned by measurement | departs | F-03 |

## Effect on verdicts

No verdict changed.
