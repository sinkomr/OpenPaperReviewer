# Review of "TLS loss in superconducting resonators on epitaxial hBN thin films"

| | |
|---|---|
| Paper | arXiv:2610.12556v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial (one notice on Ref. [43] known from its record only; no verdict rests on it) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares eight Nb coplanar-waveguide resonators on a sapphire chip carrying about 3 nm of MBE-grown hBN with eight on a bare sapphire chip. The measured numbers hold up: the low-power loss medians (4.50 and 1.65 ×10⁻⁶) and temperature-sweep medians (5.54 and 3.43 ×10⁻⁶) are recovered from the figures, and resonators on the hBN chip keep loss of a few 10⁻⁶. The conclusions go further than that. A 2.7-fold rise in loss, with more noise and slow frequency fluctuation, is not shown to be "minimal". Low resonator loss at very small participation does not show that hBN is a low-loss material. The assignment of the difference to the film rests on one chip of each, the film is not characterized in the paper, and the control chip's frequencies depart from the design pattern. Phonon blocking is not measured.

**In plain language.** The authors put a very thin crystal layer under superconducting circuits, hoping it will later shield them from vibrations in the chip. The circuits still work and lose only a few millionths of their energy per radian of oscillation. That is about two to three times more than without the layer. Whether the layer shields anything was not tested.

## 2. What the paper establishes

- Resonators were made and measured on both chips, co-sputtered and cooled together (A-01).
- Median loss at ⟨n⟩ ≈ 5 to 25 is as quoted, and all hBN-chip resonators stay at a few 10⁻⁶ (B-01, B-02). The control value is comparable to published Nb resonators (B-07, B-08).
- The temperature-sweep medians are reproduced from Fig. 4c (C-03), and a re-fit of the plotted points of Fig. 4b gives the same two values.
- Low-frequency frequency noise above the white background is visible (E-01), and the plotted hBN resonators fluctuate more over hours than the controls, with peaked Allan features (E-06, E-07).
- The layout was chosen for metal-substrate sensitivity (A-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Conclusions on device impact and material quality outrun the loss data (F-02, F-03, F-04)

Median Qᵢ at low power falls from about 6.1×10⁵ to 2.2×10⁵ and FδTLS rises 1.6 times (Figs. 3, 4c). TLS noise is about six times higher in the quoted means. The data support "a few 10⁻⁶ resonator loss with this film present", not "minimal degradation" or "without significantly degrading performance". No qubit was made. The loss is weighted by a participation of order 10⁻³, and the paper's own estimate for the hBN-containing interface is δ = 5.7×10⁻³ (an effective value for an assumed 6 nm lumped layer; its equality with the control's follows from that thickness), so the result does not establish hBN as a low-loss material. Resolution: state the factors, restrict the wording to resonator loss, and isolate the film loss with a parallel-plate or participation series.

#### I-2: Attribution to the hBN film rests on chips not shown to be equivalent (A-05, C-04)

One chip per condition. The hBN wafer went through 1300 °C growth under nitrogen plasma and the control has no stated equivalent. Table I shows hBN/control frequency ratios varying smoothly from 0.999 to 1.054. Against the simulated frequencies of the mask paper (arXiv:2204.07202), the hBN chip sits at a constant 0.925 while the control falls to 0.880 at R3. The cause is unknown; it could be in film, line width or etch, or a different mask revision. Resolution: metrology of both chips, or replicate pairs with an annealed control.

#### I-3: The tested film is not shown (A-02)

Structure, thickness and roughness are stated without data and referred to a manuscript in preparation. Fig. 7 is of exfoliated flakes. Resolution: cross-section of the measured stack.

## 4. Minor and cosmetic points

- B-04: two hBN resonators keep high loss at high power. hBN R3 stays near 5×10⁻⁶ and R6 near 1.65×10⁻⁶ at ⟨n⟩ ≈ 10⁶; R3's low-power δᵢ (9.1×10⁻⁶) exceeds its FδTLS (about 5.7×10⁻⁶). R3 is also the noise-study resonator. The paper says "majority" and the medians do not depend on either, but it should discuss both.
- D-01, D-02: the δMS estimates rest on unstated geometry and SA thickness. The participations (MS 3.4×10⁻⁴, SA 1.0×10⁻³) differ from the mask publication's (read as percentages: MS 2.6×10⁻³, SA 1.3×10⁻³), which states no thickness or permittivity, so the two may not be comparable. The paper cautions about these estimates and no conclusion uses them.
- F-05: phonon blocking for sensors is an untested hypothesis (framed as one in Sec. I); the abstract should word it so.
- E-03: "about 1.5 orders of magnitude" is contradicted by Fig. 11, which gives 1.1 to 1.3.
- E-05, E-04: the set means give a factor 5.7, with no per-resonator data.
- E-02: the control power exponent comes from two points.
- E-08: the Qᵢ correlation is asserted without data.
- B-03: the lowest-power loss is a lower bound on single-photon loss.
- B-05: the hBN loss-frequency correlation is 0.29 with R3 and 0.91 without it.
- B-06: the hBN spread is mostly R3; in the temperature sweep the hBN spread is the smaller one.
- C-01, C-02: the downturn near 1 K is far larger than the stated quasiparticle bound allows for those parameters; the hBN fit has structured residuals.
- C-05: the Ref. [67] values, in its preprint, are for lumped-element resonators from power sweeps.
- C-06: the two sweeps agree qualitatively (2.7 against 1.6).
- A-03: Fig. 7 has no scale bar and does not resolve the interface at 50 W.
- F-01: Ref. [38] gives an upper bound, not a value.
- Ref. [40] prints the first two authors in a different order from the record. The Crossref record of Ref. [43] lists a publisher correction (December 2022); the notice was not read.
- The text says both devices were measured simultaneously, yet the control timestreams had a splitter and warm amplifier that the hBN ones did not.

## 6. References

Refs. [42], [45], [54], [73] and [21] support their use. [38] supports in part (bound quoted as value). [67] supports in part (numbers present, but other resonator type and method in the preprint). For [45], its participation values differ from the paper's (its thicknesses are not stated).

## 7. Methods

Power sweep: broad and clearly plotted, but no TLS fit. Temperature sweep: stated window, reproducible values, unexplained high-temperature behaviour. Controls: co-processing is sound, replication absent. FEM: under-specified. Noise: sensible two-quadrature analysis, thin statistics. Film data and a data statement are missing.

## 8. What would settle the open questions

1. A film loss measurement independent of participation, and cross-sections of the measured stack.
2. A second chip pair, with an annealed bare-sapphire control, plus Tc and line-width metrology.
3. TLS-plus-residual fits for all 16 resonators, extended toward ⟨n⟩ = 1.
4. The FEM model, with thicknesses, set against the mask publication.
5. Per-resonator noise at matched ⟨n⟩.
6. A phonon-transmission or quasiparticle-burst measurement.

No finding is Critical. Items 1 and 2 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: resonators on MBE hBN and control made and measured | established |
| B-01: loss medians 4.50e-6 and 1.65e-6 | established |
| B-02: hBN resonators keep loss of order 1e-6 | established |
| C-04: hBN raises FδTLS by about 1.6 | established in part |
| F-02: hBN is a low-loss dielectric | established in part |
| F-03: minimal degradation of Q | established in part |
| F-04: feasible without significant degradation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | devices fabricated and measured | 2 | Supported | none | Medium |
| A-02 | film structure | 2 | Cannot Evaluate | Major | High |
| A-03 | 50 W sputtering mitigates damage | 1 | Partially Supported | Minor | Medium |
| A-04 | layout design intent | 1 | Supported | none | High |
| A-05 | same layout gives a 1:1 comparison | 1 | Partially Supported | Major | Medium |
| B-01 | median low-power loss | 2 | Supported | none | High |
| B-02 | hBN resonators keep loss of order 1e-6 | 2 | Supported | none | High |
| B-03 | lowest power represents qubit operation | 1 | Partially Supported | Minor | Medium |
| B-04 | high-power convergence, hBN or not | 1 | Partially Supported | Minor | High |
| B-05 | no correlation of loss with frequency | 1 | Partially Supported | Minor | Medium |
| B-06 | spread from hBN defects | 2 | Unsupported | Minor | Medium |
| B-07 | control on par with state of the art | 2 | Supported | none | Medium |
| B-08 | hBN loss near the literature range | 2 | Supported | none | Medium |
| C-01 | quasiparticle term negligible over whole span | 1 | Partially Supported | Minor | Medium |
| C-02 | TLS hook shape observed | 1 | Partially Supported | Minor | Medium |
| C-03 | median temperature-sweep loss | 2 | Supported | none | High |
| C-04 | hBN raises FδTLS by about 1.6 | 2 | Partially Supported | Major | Medium |
| C-05 | control Fδ close to published Nb CPW values | 2 | Unsupported | Minor | Medium |
| C-06 | power and temperature sweeps consistent | 1 | Partially Supported | Minor | High |
| D-01 | control metal-substrate loss tangent | 2 | Partially Supported | Minor | Medium |
| D-02 | hBN-interface loss tangent | 2 | Partially Supported | Minor | Medium |
| E-01 | noise beyond amplifier and white noise | 1 | Supported | none | Medium |
| E-02 | TLS noise power scaling | 1 | Partially Supported | Minor | High |
| E-03 | select pair differs by 1.5 orders | 2 | Contradicted | Minor | High |
| E-04 | mean TLS noise of the sets | 2 | Cannot Evaluate | Minor | High |
| E-05 | hBN noise larger by about one order | 2 | Partially Supported | Minor | Medium |
| E-06 | hBN resonators switch, controls steady | 2 | Supported | none | Medium |
| E-07 | Lorentzian-like Allan features | 2 | Supported | none | Medium |
| E-08 | correlation with Qi fluctuations | 2 | Unsupported | Minor | High |
| F-01 | exfoliated hBN loss tangent | 1 | Partially Supported | Minor | Medium |
| F-02 | hBN established as low-loss dielectric | 2 | Partially Supported | Major | High |
| F-03 | minimal degradation of quality factor | 2 | Partially Supported | Major | High |
| F-04 | feasible without significantly degrading performance | 2 | Partially Supported | Major | High |
| F-05 | would maximize phonon collection | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. R. H. McRae et al., Materials loss measurements using superconducting microwave resonators, Rev. Sci. Instrum. 91, 091101 (2020) | full_text | confirmed |
| C-002 | A. P. Read et al., Precision measurement of the microwave dielectric loss of sapphire in the quantum regime, Phys. Rev. Applied 19, 034064 (2023) | full_text | confirmed |
| C-003 | C. J. Kopas et al., Simple coplanar waveguide resonator mask targeting metal-substrate interface, arXiv:2204.07202 (2022) | full_text | confirmed |
| C-004 | D. J. Temples et al., Performance of a phonon-mediated kinetic inductance detector at the NEXUS cryogenic facility, Phys. Rev. Applied 22, 044045 (2024) | full_text | confirmed |
| C-005 | J. I-J. Wang et al., Hexagonal boron nitride as a low-loss dielectric for superconducting quantum circuits and qubits, Nature Materials 21, 398 (2022) | full_text | confirmed |
| C-006 | M. W. Olszewski et al., Low-loss Nb on Si superconducting resonators from a dual-use spintronics deposition chamber, arXiv:2503.13285 (2025) | full_text | confirmed |
| C-007 | M. C. de Ory et al., Low loss hybrid Nb/Au superconducting resonators for quantum circuit applications, Adv. Quantum Technol. 8, 2400699 (2025) | full_text | confirmed |
| C-008 | H. Deng et al., Titanium nitride film on sapphire substrate with low dielectric loss for superconducting qubits, Phys. Rev. Applied 19, 024013 (2023) | full_text | confirmed |
| C-009 | M. Checchin et al., loss tangent of high-resistivity silicon, Phys. Rev. Applied 18, 034013 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- Ref. [46] (film growth and characterization) is in preparation and was not available. No supplementary material or data were supplied.
- Every outside source that was opened was read as an arXiv version; published versions were not opened. The correction notice for Ref. [43] (C-009) is unverified: only the Crossref record was read. The Wiley page for Ref. [67] returned HTTP 403.
- Refs. [44] and [76] were checked as records only; the works [55–63] behind the range quoted for Nb resonators were not read.
- Values from figures were read by eye from 300 dpi crops; the re-fit of Fig. 4b uses such points.
- The comparison with the mask's simulated frequencies and participations assumes the paper used the published mask version.
- No finite-element simulation was run.
