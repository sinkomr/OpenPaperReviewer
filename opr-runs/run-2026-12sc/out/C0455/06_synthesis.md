# Review of "Towards a monolithic platform for coupling superconducting circuits to low-loss microwave phonons in AlScN on 4H-SiC"

| | |
|---|---|
| Paper | arXiv:2607.14319v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes AlScN on 4H-SiC as a platform for superconducting circuits and surface phonons. It reports Al resonators on SiC exposed by etching away the AlScN, with internal quality factor Qi up to 8e4, and SAW delay lines on AlScN-on-SiC with losses of 1.02 ± 0.49 dB/cm (Sezawa) and 3.16 ± 0.18 dB/cm (Rayleigh) at 7 mK. Each half is measured and the basic results are credible: Qi of the best resonator, and much lower cryogenic than room-temperature acoustic loss. What is not shown is that the two work together: they are on different chips, and the AlScN kept on the etched chip is never measured. The loss-mechanism discussion for the resonators does not follow from the data, and the Sezawa lifetime of 7.6 us is uncertain by about a factor of two and rests on a high-drive measurement.

**In plain language.** The authors want one chip that holds superconducting circuits and tiny sound waves. They show that circuits work on one chip and that sound travels with little loss on another. They have not yet shown both on the same chip, and some numbers are less certain than the summary suggests.

## 2. What the paper establishes

- Al CPW resonators can be made on SiC after the AlScN etch (A-01), and the best one has Qi of about 7.5e4 to 8e4 over the measured power range (B-01).
- The etched chip gives a much higher Qi in resonator R4 than bare or TMAH-only SiC (B-13, one chip each).
- Rayleigh loss of about 3 dB/cm at 7 mK at the drive used (C-04), and group velocities that agree with the echo spacings (C-05).
- A Sezawa loss tens of times below the room-temperature value of the same group's earlier work (C-06).
- The length-series and multiple-echo design of the delay-line experiment separates reflection from propagation loss, and the two control chips for surface treatment are a useful design.
- The TFLN loss numbers quoted for comparison match their sources (D-01, D-02). No earlier millikelvin study of this kind was found in a limited search (C-12).

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands in some narrower form.

### 3.2 Major

#### I-1: Co-integration is not demonstrated (A-02, A-04, C-01)

The resonators are on the etched chip of Fig. 1b. The delay lines are on "a 14 by 11 mm AlScN-on-SiC chip" (Sec. III, Fig. 3a), with lengths up to 10 mm that cannot fit on the sub-millimetre squares retained on the resonator chip (size estimated from the scale bar). The paper does not say the delay-line chip went through the SiO2/plasma/TMAH/HF sequence, and nothing is measured on a retained region. So the retained regions as "functional piezoelectric elements", loss measured "on the retained AlScN-on-SiC regions", and "the same AlScN-on-SiC chip can simultaneously support" both are not shown. The etch is shown to be compatible with Al resonators (A-03), and "promising platform" (A-05) stands. **Resolve:** one die with transducers on a retained region and resonators on the etched SiC, measured after all steps.

#### I-2: The lifetime of 2.9 us is one resonator's internal-loss figure (B-02)

75000/(2 pi x 4.175 GHz) = 2.86 us reproduces the number. It is Qi/omega, not a time-domain or coherence measurement, and the other four resonators give 2.5, 1.6, 1.4 and 0.48 us. Sec. II says so, but the abstract speaks of "the resulting Al-on-SiC resonators". With the design Qc of 1e5 the loaded lifetime of this resonator would be about 1.6 us (estimate). **Resolve:** call it the best internal T1 and give the range, or measure ring-down.

#### I-3: The loss-mechanism conclusions from resonator width do not follow (B-04, B-06; also B-05, B-07, Minor)

- Resonators of identical cross-section differ by 2 to 3 times (R1 about 40e3 against R2 about 12e3 to 16e3; R3 35e3 against R4 75e3), as much as any width trend.
- For a CPW on a thick substrate, the fraction of electric energy in the substrate is about er/(er+1) = 0.91 for SiC (er about 9.7, assumed) at any width [C-001 quotes about 90 %]. Bulk dielectric loss therefore cannot by itself make wide lines worse. R4 reaching Qi = 75e3 caps bulk loss at 1/75000; R2 then needs about 7e-5 of additional loss from something else.
- The narrowest resonator changes only from 64e3 to 69e3 over nearly five decades of photon number, unlike the usual two-level-system signature.
- In Fig. 2b the same design goes from about 15e3 on bare SiC to about 80e3 on the etched chip, so surface condition can dominate the loss.

**Resolve:** computed participation ratios, several resonators per width on more than one chip, and power and temperature sweeps with a two-level-system fit.

#### I-4: The Sezawa lifetime is quoted without its uncertainty and measured only at high drive (C-03)

The abstract and outlook quote 7.6 us (about 8 us). The paper's own 1.02 ± 0.49 dB/cm propagates to about 5 to 15 us. The on-chip drive of -92.5 dBm corresponds to far more than one phonon in flight (order 1e2 to 1e5, depending on transducer efficiency; estimate), and no power dependence was measured, so the single-phonon loss, where two-level systems are not saturated, is unknown. The loss value itself (C-02) is stated with its uncertainty and stands as a fit at this drive; per-device data and residuals are not shown, and in the 3D plot of Fig. 4d device groups at the same echo number sit a few dB apart, against a propagation signal of about 4.6 dB. The conclusion that the loss is low compared with room temperature survives. **Resolve:** show peak power against length with residuals, repeat on more dies, and sweep drive power.

## 4. Minor and cosmetic points

- B-03 (Supported, note): R3 and R1 "low-power" values are at about 5 and 2 photons, not one.
- B-08: the vortex threshold and residual field are not given.
- B-09: silicon has no bulk piezoelectricity, but ref. 38 reports an interface piezoelectric loss channel in Al-on-silicon devices [C-002].
- B-10: ref. 39 compares surface treatments at one design, not widths [C-003].
- B-11: "factor of 4" is about 5 against bare SiC and 1.4 to 2.1 against TMAH-only SiC (Fig. 2b).
- B-12, B-13: Fig. 2c points are unlabelled; one chip per treatment, and the HF dip is not controlled.
- C-07: the 30x Rayleigh ratio could not be checked.
- C-08: K^2 was not measured cold.
- C-09: R = 0.071 implies 23 dB per echo by Eq. 2; Fig. 4c shows 4.5 to 15 dB. A 10 log instead of 20 log convention would explain it (hypothesis).
- C-10 (cosmetic): the pink markers of Fig. 3d are 0.19 us apart; Rayleigh round trips are 0.25 us.
- C-11: IDT reflection is not a measure of roughness scattering.
- D-03: 4.3 % is the simulated value in ref. 32; the measured value there is 6.08 ± 1.2 % (preprint) [C-005].
- D-04: the 8 % bound has no source or calculation.
- D-05: ref. 47 is a simulation-based design [C-004].
- D-06: no coupling-rate calculation supports "order 10 MHz"; it depends on transducer and qubit design as well as K^2, and the two K^2 supports fail (D-04, D-05). The wording is hedged ("in principle").
- D-07 (Supported, note): a real qubit's linewidth, not a bare resonator's, would set the threshold.
- Not a claim in the registry: measured resonator frequencies are 5 to 22 % below design and compressed into about 0.26 GHz (Table I); the paper does not explain this, and it matters for assigning resonances to geometries.

## 6. References

Refs. 28, 29 and 30 support their use. Ref. 37 supports weak piezoelectricity of SiC (abstract only). Ref. 32 supports the Sezawa baseline; the Rayleigh baseline was not in the copy read. Ref. 31 supports a few-percent K^2, not the exact 4.3 %. Ref. 38 supports the sentence it is cited for only in part (absent in bulk silicon, present at its interfaces). Refs. 39 and 47 do not support theirs. The group's own 4 K delay-line losses (ref. 30: 8 ± 40 and 24 ± 8 dB/cm on a 500 nm film) are not discussed beside the 7 mK values [C-006]; film, wavelength and line length differ, so they do not contradict them.

## 7. Methods

- Resonators: power sweeps are a strength; no fits, measured Qc, error bars or two-level-system analysis [C-012].
- Loss attribution: no participation ratios or replicates.
- Surface treatments: two controls, but one chip each and confounded steps.
- Delay lines: sound design (plane fit as in [C-008]); device variation and residuals not shown.
- One temperature and one drive level.
- No data or code availability statement.

## 8. What would settle the open questions

The first two form the smallest set that addresses most Major findings; there are no Critical findings.

1. One chip carrying both structures, processed once, with acoustic loss and K^2 measured on a retained region.
2. Delay-line loss against drive power, with per-device data, residuals and replicate dies.
3. A resonator participation-ratio series with replicates, plus an HF-only control chip.
4. Fit uncertainties, measured Qc and photon-number calibration for the resonators.
5. A coupling-rate calculation and the source of the 8 % bound (Minor).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: resonators made directly on exposed SiC | established |
| A-02: adjacent AlScN preserved for transduction | established in part |
| A-03: compatible with superconducting quantum circuits | established (resonators; qubits untested) |
| A-04: same chip supports resonators and phonons | established in part |
| A-05: promising monolithic platform | established as "promising"; integration not shown |
| B-01: Qi up to 8.0e4 and 7.5e4 | established |
| B-02: coherent lifetime 2.9 us | established in part |
| C-01: low loss on retained regions | established in part |
| C-02: Sezawa loss 1.02 ± 0.49 dB/cm | established, with its large uncertainty, at this drive |
| C-03: phonon lifetime 7.6 us | established in part |
| C-04: Rayleigh loss 3.16 ± 0.18 dB/cm | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Al resonators on exposed SiC | 2 | Supported | none | Medium |
| A-02 | Retained AlScN keeps its function | 2 | Partially Supported | Major | High |
| A-03 | Compatibility demonstration | 2 | Supported | none | Medium |
| A-04 | Same chip supports both | 2 | Partially Supported | Major | High |
| A-05 | Platform assessment | 2 | Supported | none | Medium |
| B-01 | Highest internal quality factors | 2 | Supported | none | Medium |
| B-02 | Coherent lifetime | 2 | Partially Supported | Major | High |
| B-03 | Low-power values of the other resonators | 1 | Supported | none | High |
| B-04 | Bulk loss dominates wide geometry | 2 | Unsupported | Major | High |
| B-05 | Surface TLS in narrow geometry | 2 | Unsupported | Minor | Medium |
| B-06 | Bulk SiC versus surfaces | 2 | Unsupported | Major | High |
| B-07 | Intermediate width is optimal | 2 | Unsupported | Minor | High |
| B-08 | Vortex loss excluded | 1 | Unsupported | Minor | Medium |
| B-09 | No piezoelectric channel in silicon | 1 | Partially Supported | Minor | High |
| B-10 | Silicon geometry trend | 1 | Partially Supported | Minor | High |
| B-11 | Factor of four | 1 | Contradicted | Minor | High |
| B-12 | Same trend for all resonators | 2 | Unsupported | Minor | High |
| B-13 | Surface preparation matters | 2 | Partially Supported | Minor | Medium |
| C-01 | Low loss at 4.05 GHz on retained regions | 2 | Partially Supported | Major | High |
| C-02 | Sezawa propagation loss | 2 | Supported | none | Medium |
| C-03 | Sezawa phonon lifetime | 2 | Partially Supported | Major | High |
| C-04 | Rayleigh loss and lifetime | 2 | Supported | none | Medium |
| C-05 | Group velocities | 1 | Supported | none | High |
| C-06 | Fiftyfold reduction, Sezawa | 2 | Supported | none | Medium |
| C-07 | Thirtyfold reduction, Rayleigh | 2 | Cannot Evaluate | Minor | Medium |
| C-08 | Strong coupling preserved at cryogenic temperature | 2 | Partially Supported | Minor | Medium |
| C-09 | Sezawa reflection coefficient | 1 | Contradicted | Minor | Medium |
| C-10 | Rayleigh echo markers | 1 | Contradicted | Cosmetic | Medium |
| C-11 | Roughness picture from reflections | 2 | Unsupported | Minor | Medium |
| C-12 | First cryogenic loss study | 2 | Supported | none | Low |
| D-01 | Mayor TFLN loss | 1 | Supported | none | Medium |
| D-02 | Lin suspended TFLN loss | 1 | Supported | none | Medium |
| D-03 | Demonstrated coupling of 4.3 % | 2 | Partially Supported | Minor | Medium |
| D-04 | Upper bound of 8 % | 2 | Unsupported | Minor | Medium |
| D-05 | Parity with suspended LiNbO3 | 2 | Unsupported | Minor | High |
| D-06 | 10 MHz coupling rates | 2 | Unsupported | Minor | Medium |
| D-07 | Strong-coupling threshold | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Wang, doi:10.1063/1.4934486 | full_text | confirmed |
| C-002 | H. Zhou et al., doi:10.1038/s41467-025-67066-z | full_text | confirmed |
| C-003 | C. T. Earnest et al., doi:10.1088/1361-6668/aae548 | full_text | confirmed |
| C-004 | P. Chiappina, doi:10.1364/OE.493532 | full_text | confirmed |
| C-005 | Y. Deng et al., doi:10.1063/5.0261975 | full_text | confirmed |
| C-006 | A. K. Behera et al., arXiv:2601.12418 | full_text | confirmed |
| C-007 | X. Du et al., doi:10.1109/jmems.2024.3430984 | full_text | confirmed |
| C-008 | F. M. Mayor et al., doi:10.1103/PhysRevApplied.15.014039 | full_text | confirmed |
| C-009 | Q. Lin et al., doi:10.1063/5.0324532 | full_text | confirmed |
| C-011 | P. L. Yu, doi:10.1109/fcs.2017.8088827 | abstract | confirmed |
| C-012 | C. R. H. McRae, doi:10.1063/5.0017378 | full_text | confirmed |

## Appendix C: Limits of this review

- Sources were read as preprints (refs. 28, 29, 31, 32, 38, 39, 47 and the benchmarks); published versions were not opened. Ref. 37 was read as an abstract only. The correction to ref. 28 was not read.
- The supplement of ref. 32 was not read.
- Plot values were read by eye from 300 to 600 dpi renderings; the 3D plots (Fig. 4b, 4d) could not be digitised.
- Raw data and code are not available, so no fit was repeated.
- Sizes of the retained squares are estimated from the scale bar of Fig. 1b.
- The novelty search was brief.
