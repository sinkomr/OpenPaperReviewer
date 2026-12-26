# Review of "Quasi-reversible microprocessor using adiabatic superconducting devices"

| | |
|---|---|
| Paper | arXiv:2612.32163v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes building superconducting AQFP logic from reversible gates while erasing unneeded outputs, demonstrates gates, an 8-bit adder and a 1-bit processor at 4.2 K and 100 kHz, and simulates the adder's energy. The gate measurements match their truth tables, and the processor's three output traces match the paper's 88-instruction table pulse for pulse. The broader statements go further than the evidence: the processor ran with instruction memory and next-address logic emulated and the address order fixed in advance; the 12% energy figure compares a simulated circuit on a hypothetical better junction process with a conventional adder on the real one, whose netlist is not given; no energy is measured and nothing is run above 100 kHz. In the adder waveforms one output bit is labelled 1 where the trace shows no pulse. No finding is Critical: each headline claim survives at least in a narrower form, and three (A-05, A-06, E-01) as written.

**In plain language.** The authors built small superconducting circuits that are designed to waste very little energy, and showed that they compute correctly at slow speed. The energy savings come from computer simulation, not from measurement. The "microprocessor" test exercised its memory registers and arithmetic unit, while outside equipment decided which instruction came next.

## 2. What the paper establishes

- The RQFP gate's logic mapping is bijective and, in simulation, physically reversible (B-01).
- RQFP, qr-MAJ and qr-AND gates work for all inputs at 100 kHz (B-06), with quoted margins (B-07), and compose into larger circuits (B-08).
- In simulation, the quasi-reversible adder's energy keeps falling as frequency is lowered while the irreversible one levels off (C-03, C-13, E-01), and erasure is a very small part of the total at GHz frequencies (A-04, A-05).
- The arithmetic checks out: the ideal 16 kBT ln2 (C-02), energies per junction (C-08), junction parameters (C-10).
- The processor's register file and arithmetic unit executed the supplied sorting sequence: all 23, 11 and 14 expected pulses of the three outputs are present at the predicted positions, with none extra (D-02, D-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: One adder output bit is labelled 1 but shows no pulse (C-01)

In Fig. 3d, row VS1, the tenth output cycle carries the label "1" while the trace stays at baseline. Every other "1" in the panel has a pulse. The text states the chip "operated correctly for the ten input vectors". Either the chip returned a wrong bit or the annotation is wrong; the paper shows only input bit B0 and gives the vectors by citation to a source whose full text was not accessible, so the expected value could not be checked. The authors' raw record and a table of the ten vectors with expected sums would settle it.

![Crop of the adder waveforms showing row VS1 with a labelled 1 and no pulse in the last cycle](figures/fig3d_vs1.png)

*Rows VS0, VS1 and VS2. Look at the middle row (VS1), far right: the "1" has a flat trace beneath it. From Fig. 3d of Yamae et al., arXiv:2612.32163v1; cropped, otherwise unchanged; reproduced for comment.*

#### I-2: The processor demonstration is open loop (D-01)

p. 8 says the instruction memory and next-instruction-address buffers were emulated by a pattern generator that supplied the operand addresses in a predetermined order. The NIA[0] output was observed but did not select any instruction, and the on-chip NIA buffers were not verified. The abstract and Conclusions call this a demonstrated microprocessor without that qualification; the Results give the reason ("To simplify the measurement procedure, we focused on the verification of the register file and ALU"). What is shown is a register file and 1-bit ALU executing one sorting sequence. An earlier AQFP processor, not cited, reported program branching on chip (abstract only read) [C-010]. A closed-loop run on several data sets would settle it.

#### I-3: The 12% energy figure is not like for like (C-06)

The numerator is the quasi-reversible adder with beta_c about 890; the denominator is the irreversible adder with beta_c about 190 (p. 6). Read from Fig. 3b, the irreversible adder at 890 would give about 15%; on the fabricated process the paper's own figure is 26%. The paper states the two junction settings on p. 6, and a large reduction survives on equal terms; but the irreversible adder is identified only as an 8-bit ripple-carry adder, without gate set, junction count or netlist. The better junction process is taken from a mixer-junction paper of which only the abstract was read; it does not give the values used (unverified) [C-008]. Stating ratios at equal junction parameters against a specified baseline would resolve it.

#### I-4: Feasibility and scalability rest on low-speed function plus simulation (E-02, E-03)

All measurements are at 100 kHz; the energy advantage is claimed at 1 GHz, is simulated at 0 K with nominal parameters, and only for the adder. No energy is measured. The largest circuit has 1722 junctions and no scaling analysis is given; a preprint the paper cites estimates that parameter spread raises dissipation above the ideal [C-002]. AQFP power has been measured at 1 GHz on an irreversible adder of more than 1000 junctions [C-007, abstract]. The Results use "scalable" for composing combinational and sequential logic (p. 7), which is shown; behaviour at larger size or speed is not. High-frequency operation with power measurement would settle it.

## 4. Minor and cosmetic points

- A-06 (note; the claim is Supported): the hardware side of the "balance" rests on construction (restoring garbage nearly doubles hardware, p. 2); no junction count or latency is given for the irreversible adder or a garbage-restoring one, so the cost relative to conventional logic cannot be read from the paper.
- B-02: the 33 kBT RQFP energy is given without simulation conditions.
- B-03: the factor of three between estimate and simulation is attributed to LIc and amplitudes without a test.
- B-04: for the gates as built, omitted buffers leave about 1e-22 J for one input, more than the 2 kBT ln2 quoted as the minimum (the paper notes the omission).
- C-04: a linear frequency dependence cannot exclude small nonadiabatic events.
- C-05: the netlist of the 26% baseline is not given.
- C-09: the junction-quality value could not be checked.
- D-04: the count of 90 erased bits cannot be verified, and no processor energy is simulated.
- Fig. 4c places one instruction every 120 us, 12 excitation cycles; the paper does not state the instruction period (Topic 4).

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Refs 27, 32, 33 and 34 (read in full or in the relevant parts) support their use. Refs 21, 23 and 28 support theirs at abstract level, each only in part (the abstract of ref 23 does not give the >100 kBT figure). Ref 40's ten test vectors and ref 43's junction values could not be read (the latter are unverified); refs 29-31, cited for quasi-reversible design, were not read. The cited preprint of ref 32 already describes reversible AQFP blocks with terminated outputs; the paper cites it only for erasure.

## 7. Methods

Gate and processor waveforms are clear and check out against expected values. The adder test shows too little of its inputs to be checked. Energy results depend on an unpublished baseline netlist, without spread over vectors or fabrication parameters. The processor's emulated parts are stated in the Results but not in the abstract. Data are available on request only.

## 8. What would settle the open questions

1. The ten adder vectors, expected outputs and raw VS1 record (I-1).
2. A closed-loop processor run with on-chip next-address selection (I-2).
3. Netlists and junction counts of both adders, with ratios at equal beta_c (I-3).
4. High-frequency operation with excitation-power measurement (I-4).
5. Monte Carlo over fabrication spread for energy and errors.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: avoid nonadiabatic switching and erase garbage immediately | established |
| A-06: a practical balance of energy and hardware | established |
| C-01: the 8-bit adder operated correctly | established in part |
| C-06: energy reduced to 12% of a conventional adder | established in part |
| D-01: a 1-bit quasi-reversible microprocessor demonstrated | established in part |
| E-01: reversible gates avoid large nonadiabatic dissipation | established |
| E-02: a scalable approach to large-scale computing | established in part |
| E-03: feasibility of ultralow-power computing systems | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Origin of dissipation in conventional computers | 1 | Supported | none | Medium |
| A-02 | Overhead of conventional reversible design | 1 | Supported | none | Medium |
| A-03 | Scale of AQFP dissipation at 1 GHz | 1 | Supported | none | High |
| A-04 | Erasure costs less than nonadiabatic switching | 1 | Supported | none | High |
| A-05 | Erase rather than restore garbage at GHz frequencies | 2 | Supported | none | Medium |
| A-06 | Balance of energy efficiency and hardware complexity | 2 | Supported | none | Medium |
| B-01 | RQFP gate is logically and physically reversible | 2 | Supported | none | High |
| B-02 | Simulated RQFP gate energy | 2 | Cannot Evaluate | Minor | Low |
| B-03 | Cause of the gap between estimate and simulation | 1 | Unsupported | Minor | Medium |
| B-04 | Minimum energy of the qr gates | 2 | Partially Supported | Minor | Medium |
| B-05 | qr gates are energy- and hardware-efficient | 2 | Supported | none | Medium |
| B-06 | Correct gate operation measured | 2 | Supported | none | High |
| B-07 | Measured gate operating margins | 1 | Supported | none | Medium |
| B-08 | Gates usable as building blocks | 1 | Supported | none | High |
| C-01 | 8-bit adder demonstrated correct | 2 | Partially Supported | Major | High |
| C-02 | Ideal minimum energy of the adder | 1 | Supported | none | High |
| C-03 | Frequency dependence of the two designs | 2 | Supported | none | High |
| C-04 | All non-erasing AQFPs operate adiabatically | 2 | Partially Supported | Minor | Medium |
| C-05 | Simulated adder energy at HSTP parameters | 2 | Partially Supported | Minor | Medium |
| C-06 | Energy reduced to 12% of a conventional adder | 2 | Partially Supported | Major | Medium |
| C-07 | Junction quality helps only the quasi-reversible design much | 2 | Supported | none | High |
| C-08 | Energy per junction | 1 | Supported | none | High |
| C-09 | Junction quality value for the high-quality process | 2 | Cannot Evaluate | Minor | Low |
| C-10 | Junction parameters and maximum frequency | 1 | Supported | none | High |
| C-11 | Thermal noise does not change mean dissipation | 2 | Supported | none | Medium |
| C-12 | Work is returned to the power supplies | 1 | Supported | none | Medium |
| C-13 | Benefit grows at lower frequency | 1 | Supported | none | High |
| D-01 | Quasi-reversible microprocessor demonstrated | 2 | Partially Supported | Major | High |
| D-02 | Supplied instruction sequence executed correctly | 2 | Supported | none | High |
| D-03 | Sorting program result | 1 | Supported | none | High |
| D-04 | Erased bits and ideal minimum of the processor | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | Instruction-set architecture | 1 | Supported | none | High |
| E-01 | Reversible gates avoid large nonadiabatic dissipation | 2 | Supported | none | Medium |
| E-02 | Scalable approach to large-scale circuits | 2 | Partially Supported | Major | Medium |
| E-03 | Feasibility of ultralow-power computing systems | 2 | Partially Supported | Major | Medium |
| E-04 | Erasure as an effective strategy | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takeuchi et al., Sci. Rep. 7, 75 (2017), doi:10.1038/s41598-017-00089-9 | full_text | confirmed |
| C-002 | Herr, arXiv:2504.04284 (2025) | full_text | confirmed |
| C-003 | Yamae et al., J. Appl. Phys. 135, 063902 (2024), doi:10.1063/5.0187756 | abstract | confirmed |
| C-004 | Takeuchi et al., Phys. Rev. Applied 4, 034007 (2015), doi:10.1103/PhysRevApplied.4.034007 | abstract | confirmed |
| C-005 | Yamae et al., J. Appl. Phys. 126, 173903 (2019), doi:10.1063/1.5119306 | full_text | corrected |
| C-006 | Yamae et al., Supercond. Sci. Technol. 32, 035005 (2019), doi:10.1088/1361-6668/aaf8c9 | abstract | confirmed |
| C-007 | Takeuchi et al., Appl. Phys. Lett. 114, 042602 (2019), doi:10.1063/1.5080753 | abstract | confirmed |
| C-008 | Noguchi et al., IEICE Trans. Electron. E95.C, 320 (2012), doi:10.1587/transele.E95.C.320 | abstract | unverified |
| C-009 | Thumann and Soloveichik, arXiv:2610.24435 (2026) | full_text | confirmed |
| C-010 | Ayala et al., IEEE J. Solid-State Circuits (2021), doi:10.1109/JSSC.2020.3041338 | abstract | confirmed |
| C-011 | Takeuchi, JST PRESTO final report (2019), paper ref 29 | none | unverified |
| C-012 | Takeuchi et al., ASC 2020 talk, paper ref 30 | none | unverified |
| C-013 | Yamae, PhD thesis (2023), paper ref 31 | none | unverified |
| C-014 | Takeuchi et al., IEICE J105-C, 329 (2022), paper ref 37 | none | unverified |
| C-015 | Likharev and Semenov, IEEE Trans. Appl. Supercond. 1, 3 (1991), paper ref 44 | none | unverified |
| C-016 | Mukhanov, IEEE Trans. Appl. Supercond. 21, 760 (2011), paper ref 45 | none | unverified |

## Appendix C: Limits of this review

- Not accessible or not read: ref 43 full text (abstract only), ref 40 full text and its test vectors, ref 28 full text, refs 29-31, 37, 44, 45. Other references were not opened.
- The irreversible adder, the simulation netlists and the raw waveform records are not available; no simulation was rerun.
- Values from Figs. 3b and 4c were read from the figure images (about 10% on energies).
- The record of ref 2 (a report DOI) was not found by the lookup script.
