# Review of "Interface and film engineering for improved spin-charge interconversion in sputtered GeTe nanodevices"

| | |
|---|---|
| Paper | arXiv:2611.31816v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper patterns sputtered GeTe into 100-250 nm spin-orbit read-out devices and reports a room-temperature transverse signal that reverses with the magnetization of the injector, rising with a Ti interlayer and with a second GeTe recipe. The signals and their ordering across the three stacks are shown. The claim that they exceed platinum at comparable size is contradicted by the cited platinum study, which reports about 31-32 mΩ at 95-110 nm width against a GeTe mean of 19.8 ± 4.8 mΩ and a best of 24.5 mΩ. The attribution to GeTe lacks a control, and the attribution of the second gain to crystallinity is confounded with a threefold change in resistivity and mobility and a stated change in composition.

**In plain language.** The researchers built very small devices that turn a magnetic state into a small voltage using a sputtered material, germanium telluride. The devices give a signal, and two changes to how they are made increase it. The signal is not larger than what an earlier study reports for platinum, and the reason for one of the increases has not been pinned down.

## 2. What the paper establishes

- A transverse signal that is odd in the injector magnetization, visible in the raw traces, in all three stacks at room temperature (C-01), with a correct treatment of constant offsets (C-02).
- Devices with sputtered GeTe patterned to 100 nm (B-01), imaged at 250 nm with no resolved Co or Fe penetration under the electrode when Ti is present (B-02).
- The Ti-interlayer stack gives about three times the output of the stack without it, with no overlap between devices (D-02); the GeTe2 stack gives about twice that of the GeTe1 stack (C-11); 100 nm devices exceed 250 nm devices (C-10).
- Both films are rhombohedral GeTe (A-01, A-02), with rotated domains in GeTe1 (A-04), and measured resistivities and densities (A-06, A-07).
- The paper states that spin Hall and Rashba-Edelstein origins are not separated (D-09) and that outputs are orders of magnitude short of logic requirements (D-10).

## 3. Main problems

### 3.1 Critical

#### I-1: The platinum comparison is contradicted by the cited source (D-05)

The abstract, p.8 and the conclusions say the signals exceed those reported for Pt at comparable device size, citing Ref. [38]. Extended Data Table 1 of that study's preprint [C-001] gives 30.6 ± 3.1 mΩ at 95 nm channel width, 32.0 ± 0.6 mΩ at 110 nm, and 300 ± 50 mΩ at 65 nm; its published abstract states 0.3 Ω at room temperature [C-002]. GeTe at 100 nm averages 19.8 ± 4.8 mΩ (best 24.5). At 230-270 nm Pt gives 9-14 mΩ (one inverted-stack device 5 mΩ), against 4-13 mΩ for GeTe at 250 nm. A few larger Pt devices give 5-6 mΩ. "Of the same order as Pt" is supported, but it reverses the comparison rather than narrowing it. Resolved by naming the Pt value and width meant, or removing the comparison.

### 3.2 Major

#### I-2: The signal is not isolated as conversion in GeTe (D-01, C-03, C-04)

No stack without GeTe is measured and no AHE angle is reported. The reciprocity test in S2 holds for any linear response, including anomalous and ordinary Hall voltages [C-009], so it cannot confirm a "genuine" conversion signal. The paper's own FEM (Fig. S7b) gives about 2.3 mΩ of AHE at 100 nm, about 70 % of the 3.2 mΩ of sample 1, although S4 calls the AHE a small part; Fig. S7c suggests less, and the parameters needed to reconcile them are missing. As a rough estimate of this review (not a simulation), fringing fields of 0.05-0.2 T could give of order 2-10 mΩ of ordinary Hall signal (2ΔR, before geometric factors) in this stack. The Ti-stack signals are larger than the AHE estimate, so a contribution beyond AHE is plausible there. A GeTe-free reference device and a measured AHE angle would settle it.

#### I-3: Film quality is not shown to cause the second gain (D-04, A-03, A-05)

GeTe2 is called better on XRD, but its trace in Fig. 1d still shows the 101 and 202 shoulders, only weaker, and its Raman peaks are broader. It has 3.1 times the resistivity and 3.3 times less mobility than GeTe1, and p.3 says the compositions differ. So texture is not the main or only difference. With an intrinsic spin Hall effect, the resistivity change alone could give a gain as large as observed (assumptions: equal diffusion length and injected spin current; 100 nm film values hold at 10 nm). The recipe effect stands; its cause is open.

#### I-4: The 3 to 24 mΩ figure mixes a typical and a best value (C-07)

Table 2 means are 3.2 and 19.8 mΩ, a factor of about 6. The value 24 mΩ is the best of three devices.

#### I-5: The proposed role of Ti is not tested (B-03)

Only a device with Ti was imaged, so suppression of intermixing is not shown for GeTe. The supporting precedent is for Sb2Te3 [C-003]. The interlayer is oxygen-rich in Fig. S5.

#### I-6: "FESO device" and "viable platform" go beyond the results (D-07, D-11)

Ferroelectric control, which defines FESO, was not obtained (p.8, S5); the abstract does not say so. Outputs are about 4000 times below the stated requirement, ferroelectric control was not obtained (S5), and yield is at most 15 %. The conclusions themselves say other materials must be identified for FESO. What is shown is that sputtered GeTe can be integrated into a read-out nanostructure with a measurable signal.

## 4. Minor and cosmetic points

- A-03: the GeTe2 trace keeps weak 101/202 shoulders, so it is predominantly, not wholly, c-oriented.
- A-08: the GeTe1 mobility uncertainty (±0.42) does not follow from the quoted resistivity and density uncertainties (about ±2.5); Hall slopes in Fig. 1f give densities 4-8 % below Table 1.
- A-09: the text of Ref. [30] read here gives no transport values and concerns sputtered, not epitaxial, films [C-006].
- A-10: S1 measures the whole stack, so it does not show metallic GeTe.
- B-04: yield and thickness-dependence statements have no data.
- C-05: the 15 nm curve of Fig. S7c does not cross zero in the plotted range.
- C-06: the spin Hall angles of 15 % and 30 % (S4 only) are not established: FEM inputs are missing, the two films share one simulated curve, λ could not be checked [C-007], and a study of epitaxial GeTe estimates about 1 % [C-004]. No conclusion rests on them.
- C-08: Table 2's 9.8 ± 2.5 mΩ follows from 13, 10, 9, 7, but Fig. 4d plots 12, 10, 9, 7; the 12.9 mΩ device of Fig. 4b is not there.
- C-09: sample 1 has no 250 nm data.
- D-03: Ref. [32] has no Ti interlayer [C-005].
- D-08: shunting as the reason for no switching is argued from a sketch.
- D-12: transferability is asserted.
- Legends of Fig. S2 read ΔR where the text says 2ΔR; reference [14] is dated 2023 and its record 2024; sections S2 and S4 are not referred to in the main text.

## 6. References

Ref. [38] contradicts the Pt comparison and supports the size scaling. Ref. [30] does not supply the transport values it is cited for, as far as its main article shows. Ref. [31] supports the barrier role only for Sb2Te3 with TiOx. Ref. [32] does not study a Ti layer. Ref. [24] supports ferroelectric control in epitaxial GeTe; Ref. [25] supports it in part (spin texture). The 9 nm diffusion length attributed to [S2] could not be checked. Other listed references were checked for record only or not at all.

## 7. Methods

Sound: raw transverse traces with visible steps, per-device points, offset-insensitive extraction, cross-sectional chemical mapping, and linear transport data on reference films. Gaps: no reference-stack control or measured AHE; films characterized on substrates and thicknesses unlike the devices, with compositions withheld; no interlayer-free cross-section; selection rules unstated; FEM inputs missing; no data statement.

## 8. What would settle the open questions

The first two resolve the Critical finding and the largest Major one.

1. State the Pt value and width meant, or make a Pt control with the same process (I-1).
2. Run the same process without GeTe, measure the AHE angle, and model fringing fields (I-2).
3. Image and measure interface resistance for the stack without Ti (I-5).
4. Give composition, texture fraction and resistivity of 10 nm GeTe1 and GeTe2 on TiN, and vary texture at fixed resistivity (I-3).
5. Report every device value, the number fabricated and the exclusion rule (I-4).
6. Publish the FEM inputs and the sensitivity to λ and interface resistance (C-06).
7. Demonstrate switching with an insulated sidewall (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: room-temperature conversion in sputtered GeTe devices | established in part |
| D-02: Ti interlayer raises the output | established |
| D-04: improved crystalline quality raises the output | established in part |
| C-07: output rises from 3 to 24 mΩ | established in part |
| D-05: output exceeds Pt at comparable size | contradicted |
| D-07: a FESO device was fabricated | established in part |
| D-11: GeTe is a viable platform for spin logic | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Raman modes of rhombohedral GeTe | 1 | Supported |  | High |
| A-02 | Out-of-plane polarization in the reference film | 1 | Supported |  | Medium |
| A-03 | GeTe2 is purely c-axis oriented | 2 | Contradicted | Minor | Medium |
| A-04 | Rotated domains in GeTe1 | 1 | Supported |  | Medium |
| A-05 | Main difference is domain orientation | 2 | Unsupported | Major | Medium |
| A-06 | Similar carrier density, different mobility | 1 | Supported |  | High |
| A-07 | Film resistivities | 1 | Supported |  | Medium |
| A-08 | Table 1 densities and mobilities | 1 | Partially Supported | Minor | Medium |
| A-09 | Agreement with epitaxial films of Ref. [30] | 1 | Unsupported | Minor | Medium |
| A-10 | Metallic transport in the GeTe films | 1 | Unsupported | Minor | High |
| B-01 | Devices patterned down to 100 nm | 2 | Supported |  | Medium |
| B-02 | No detectable intermixing with a Ti interlayer | 2 | Supported |  | Medium |
| B-03 | Ti suppresses intermixing | 2 | Unsupported | Major | High |
| B-04 | CoFe thickness avoids cracking and raises yield | 1 | Partially Supported | Minor | Medium |
| C-01 | Signal reverses with the CoFe magnetization | 1 | Supported |  | High |
| C-02 | Baseline does not affect the output | 1 | Supported |  | High |
| C-03 | Reciprocity confirms a genuine conversion signal | 2 | Unsupported | Major | Medium |
| C-04 | AHE is a small part of the signal | 2 | Partially Supported | Major | Medium |
| C-05 | FM thickness can cancel the AHE | 1 | Partially Supported | Minor | High |
| C-06 | Spin Hall angles of 15 % and 30 % | 3 | Unsupported | Minor | Medium |
| C-07 | Output rises from 3 to 24 mΩ | 2 | Partially Supported | Major | High |
| C-08 | Table 2 device statistics | 1 | Partially Supported | Minor | High |
| C-09 | All samples measured at both sizes | 1 | Contradicted | Minor | High |
| C-10 | Ordering across samples and sizes | 2 | Supported |  | High |
| C-11 | Sample 3 nearly twice sample 2 | 2 | Supported |  | Medium |
| D-01 | Room-temperature conversion in GeTe devices | 2 | Partially Supported | Major | Medium |
| D-02 | Ti interlayer raises the output | 2 | Supported |  | Medium |
| D-03 | Ti limits intermixing and favours injection | 2 | Partially Supported | Minor | High |
| D-04 | Improved crystalline quality raises the output | 2 | Partially Supported | Major | High |
| D-05 | Output exceeds platinum at comparable size | 3 | Contradicted | Critical | High |
| D-06 | First sputtered GeTe nanodevices | 2 | Supported |  | Low |
| D-07 | A FESO device was fabricated | 2 | Partially Supported | Major | High |
| D-08 | Shunting prevented ferroelectric switching | 1 | Partially Supported | Minor | Medium |
| D-09 | Spin Hall and Rashba-Edelstein not separated | 1 | Supported |  | High |
| D-10 | Signals far below cascading requirement | 1 | Supported |  | High |
| D-11 | GeTe is a viable platform for spin logic | 2 | Partially Supported | Major | Medium |
| D-12 | Process is simple, reproducible and transferable | 2 | Unsupported | Minor | Medium |
| D-13 | GeTe conversion is ferroelectrically controllable at room temperature | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | V. T. Pham et al., Spin-orbit magnetic state readout in scaled ferromagnetic/heavy metal nanostructures, preprint arXiv:2002.10581 (2020) | full_text | confirmed |
| C-002 | V. T. Pham et al., Spin-orbit magnetic state readout in scaled ferromagnetic/heavy metal nanostructures, Nature Electronics 3, 309 (2020) | abstract | confirmed |
| C-003 | S. Teresi et al., Spin-Orbit Readout Using Thin Films of Topological Insulator Sb2Te3 Deposited by Industrial Magnetron Sputtering, Advanced Functional Materials 33, 2303878 (2023) | full_text | confirmed |
| C-004 | S. Varotto et al., Room-temperature ferroelectric switching of spin-to-charge conversion in germanium telluride, Nature Electronics 4, 740 (2021) | full_text | confirmed |
| C-005 | V. T. Pham et al., Evidence of interfacial asymmetric spin scattering at ferromagnet-Pt interfaces, Physical Review B 103, L201403 (2021) | full_text | confirmed |
| C-006 | J. Lagrave et al., Large-Scale Growth of Self-Poled Ferroelectric Rashba Semiconductor alpha-GeTe(111) Thin Films, Advanced Science (2026) | full_text | confirmed |
| C-007 | X. Yang et al., Anisotropic Nonlocal Damping in Ferromagnet/alpha-GeTe Bilayers Enabled by Splitting Energy Bands, Physical Review Letters 131, 186703 (2023) | abstract | unverified |
| C-008 | C. Rinaldi et al., Ferroelectric Control of the Spin Texture in GeTe, Nano Letters 18, 2751 (2018) | abstract | confirmed |
| C-009 | H. H. Sample, W. J. Bruno, S. B. Sample, E. K. Sichel, Reverse-field reciprocity for conducting specimens in magnetic fields, Journal of Applied Physics 61, 1079 (1987) | abstract | confirmed |

## Appendix C: Limits of this review

- The supporting information of Ref. [30] was not read. [S2] and Ref. [25] were read as abstracts only, so the 9 nm value is unverified.
- Ref. [38] device values come from its arXiv preprint; only the published abstract was read.
- No raw data, FEM files or growth recipes are available. Values read from plots carry the stated reading uncertainties.
- References not listed in Appendix B were checked for bibliographic record only ([3] and [5] not at all).
- The fringing-field and resistivity estimates are order-of-magnitude calculations by this review.
