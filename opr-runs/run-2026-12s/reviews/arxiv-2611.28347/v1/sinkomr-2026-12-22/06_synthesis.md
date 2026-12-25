# Review of "Wireless readout and control of cavity magnon-polaritons via photonic modes delocalised across a gap"

| | |
|---|---|
| Paper | arXiv:2611.28347v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper couples two planar ring resonators across an air gap, puts a small YIG sphere on one, and reads the magnetic resonance through the other. The central observation holds: the magnon line is visible in the reflection of the sphere-free ring and it reshapes the transmission from 4 to 18 mm. Some quantitative and explanatory statements need narrowing or more evidence: the coupling J beyond 10 mm, the quoted hybrid-mode couplings, the stated reason why the modulation grows, and the 16 dB figure. The coupling (21.8 MHz) is well below the ring half-width (62 MHz), so "polaritons" here means the induced-transparency regime, not resolved branches; the paper should say so.

**In plain language.** A tiny magnet placed on one circuit can be "seen" from a second circuit held up to about 2 cm away, and this is shown convincingly. The two mix only weakly, and some of the headline numbers are stronger than the data shown support.

## 2. What the paper establishes

- Remote excitation and readout of the magnon, coupled in the induced-transparency regime, through wirelessly coupled rings (F-01, F-02, F-03).
- A transmission link persisting to 18 mm (A-05), with the magnon visible from the ring that carries no magnetic material (C-01).
- In the assembled pair ring 2 is the lower ring, and at 18 mm each mode is seen mainly from its own ring (C-02).
- A magnon-induced change in transmission of about +3/−5 dB at 6 mm and +6/−10 dB at 18 mm (D-01), with group delay and advance of tens of ns at most (D-05), and visibly larger dB contrast in transmission than in reflection (C-08).
- A position dependence of the coupling that follows the standing-wave picture in its main trend (B-01, B-02, B-05), with the upper crossing unseen at large d (C-04).
- Done well: the input-output derivation is laid out step by step, the sphere-position sweep acts as a built-in null, backscattering is measured on a separate two-arm ring, and the full four-parameter set is shown in the supplement.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: J beyond 10 mm is not determined (A-03)

J at large d follows from port-dip offsets with the bare detuning of 20.2 MHz. With that detuning and J = 27 MHz the model gives a 36 MHz offset, not the 57 MHz read from Fig. 1(b) (calculation). The assembled pair evidently has a larger detuning than the bare values (ring 2 near 6.18, ring 1 near 6.23 GHz; loading by the sphere's rod is one possible cause [C-002]), so the pair (Δ, J) is not fixed by these data. The transmission level still suggests J of some tens of MHz. Resolution: a global complex fit per separation with free ring frequencies.

#### I-2: The quoted mode couplings have no shown extraction (C-03)

17.0→18.5 and 13.5→12.0 MHz have no fits or uncertainties. They are compatible with a simple two-mode model (predicted 16.1→17.8 and 14.7→12.6 MHz, calculation), but changes of 1.5 MHz are small against 60 MHz linewidths, and an upper-mode value is quoted at 12 mm although that crossing is called unresolved beyond 10 mm. Resolution: show the fits.

#### I-3: The stated cause of the growing modulation is not shown to account for it (D-02)

With the paper's parameters Eq. (6) gives about +1.6/−7.4 dB at 6 mm and +1.7/−8.7 dB at 18 mm (calculation): the stated direction, but not the measured near-doubling. Resolution: fit Eq. (6) with in-situ parameters and overlay.

#### I-4: "16 dB peak-to-peak" combines extrema at different frequencies (D-03)

6.4 + 9.6 dB are extrema of opposite sign at different frequencies in Fig. 4(c). At one frequency the field sweep spans about 10 dB (±1, from the colour map). Resolution: plot |S12| against field at fixed frequency and quote that range.

## 4. Minor and cosmetic points

- Regime wording (B-03, F-01): g0 = 21.8, κl = 62.1, κm = 3.9 MHz place the system in induced transparency [C-001]; a single ring's two eigenfrequencies do not split (g < 29 MHz, calculation). The paper gives these rates and states that exchange is dissipation-limited (p.8), and ref. 15 uses "polariton" in this regime [C-002], but "clear avoided crossing" should be reworded and the regime named.
- Storage time (D-04): 20 ns is the uncoupled magnon; near resonance it is about 7-14 ns (calculation), still longer than the rings' 1.3 ns [C-001].
- 15.5→19.5 MHz in transmission has no shown extraction (C-05); the trend is carried by Fig. 4.
- Supplementary model comparison uses identical rings, g0 = 10 MHz and hand-set couplings and is visual (E-01); the paper notes discrepancies.
- Bare values put ring 2 higher in frequency, the assembled pair puts it lower; state the in-situ frequencies (A-06).
- Fig. 1(b) gives a 277 MHz splitting at 4 mm, implying J ≈ 138 MHz, not 107.8 (A-01, A-02).
- Simulated J is 1.2-2 times below measured; "excellent agreement" overstates it (A-04).
- Bare-ring spectra not shown; no uncertainties (A-06).
- |cos θ| departs by up to about 6 MHz at 90° and 180° (B-02); a weak signature remains at the node (B-04).
- Asymmetry attribution not unique (C-06); an unfed ring 2 was not measured (C-07).
- Supplement's g0 ≈ 10 MHz conflicts with 21.8 MHz (E-02).
- Positive delay is 17.8 ns, not "tens" (D-07); 300-530 times transit is not three orders (D-06).
- Store-and-retrieve is untested outlook (D-08).
- Data statement reads "DOI TBC" (F-04).
- Presentation: Fig. S7 caption omits 8 mm and mislabels panels; S8 caption says 10 mm where panels say 8; S4 caption mentions dashed lines not visible; p.6 points to Note C for S22 (it is in Note D); Eq. (S19) appears to swap S11 and S22; "acquired acquired"; p.6 "twice their linewidth" corresponds to about one full linewidth for Ω ≈ 120 MHz.

## 6. References

Refs. 3, 15, 29 and 33 support their use [C-001, C-002, C-003, C-005]; ref. 33 was read only in abstract and introduction. Ref. 25 supports the general statement, read in abstract only [C-004]. Ref. 15 is also prior work with a two-resonator plus YIG device; its mention of rod loading bears on I-1. Other records with identifiers matched on lookup (one surname-format flag, one failed lookup); their content was not checked.

## 7. Methods

Sound: derivation, θ sweep, backscattering characterisation, full S-matrix shown. Gaps: VNA calibration and port terminations unstated; dip-position extraction; regime wording; qualitative model and simulation validation; undescribed processing of Fig. 4; one assembly, no uncertainties, no data DOI.

## 8. What would settle the open questions

1. Global complex fit of all S-parameters per separation, with in-situ ring frequencies, J, g and linewidths and uncertainties (I-1, I-2, I-3). This is the smallest set resolving most Major points.
2. |S12| against field at fixed frequencies (I-4).
3. A pulsed ring-down for the storage time.
4. A remote-readout null with the rings detuned, and an unfed ring 2.
5. Release the data with a DOI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: remote readout of cavity magnon-polaritons | established |
| F-02: readout from millimetres to centimetres | established |
| F-03: route to remote interrogation | established |
| A-05: band persists to 18 mm | established |
| C-01: magnon seen from the empty ring | established |
| C-02: coupling moves with the mode on ring 2 | established |
| C-03: quoted mode couplings | established in part |
| D-01: transmission modulation values | established |
| D-02: reason the modulation grows | established in part |
| D-03: 16 dB control by field | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | J at 4 mm | 1 | Contradicted | Minor | Medium |
| A-02 | Tracking modes gives J | 1 | Partially Supported | Minor | Medium |
| A-03 | J beyond 10 mm from port dips | 2 | Unsupported | Major | Medium |
| A-04 | Simulation reproduces J(d) | 2 | Partially Supported | Minor | High |
| A-05 | Band persists to 18 mm | 1 | Supported | none | High |
| A-06 | Bare-ring values | 1 | Partially Supported | Minor | Medium |
| B-01 | cos θ coupling to the driven pattern | 2 | Supported | none | Medium |
| B-02 | g0 and its angular dependence | 2 | Partially Supported | Minor | High |
| B-03 | Clear avoided crossing | 2 | Partially Supported | Minor | Medium |
| B-04 | No signature at nodes | 1 | Partially Supported | Minor | High |
| B-05 | Backscattering unimportant for qualitative behaviour | 1 | Supported | none | Medium |
| C-01 | Magnon seen from ring 1 | 2 | Supported | none | High |
| C-02 | Mode migrates with its ring | 2 | Supported | none | Medium |
| C-03 | Mode couplings 17.0-18.5 and 13.5-12.0 MHz | 2 | Partially Supported | Major | Medium |
| C-04 | Upper crossing lost beyond 10 mm | 1 | Supported | none | Medium |
| C-05 | Transmission coupling 15.5 to 19.5 MHz | 2 | Unsupported | Minor | Medium |
| C-06 | Asymmetry from lossy coupling | 1 | Partially Supported | Minor | Medium |
| C-07 | Ring 2 needs no wire | 2 | Partially Supported | Minor | Medium |
| C-08 | Transmission gives higher contrast | 1 | Supported | none | Medium |
| D-01 | Transmission modulation values | 2 | Supported | none | Medium |
| D-02 | Why modulation grows | 2 | Partially Supported | Major | Medium |
| D-03 | 16 dB peak-to-peak by field tuning | 2 | Partially Supported | Major | Medium |
| D-04 | 20 ns storage time | 2 | Partially Supported | Minor | High |
| D-05 | Delay and advance values | 2 | Supported | none | Medium |
| D-06 | Three orders longer than transit | 1 | Partially Supported | Cosmetic | High |
| D-07 | Delays of tens of nanoseconds | 2 | Partially Supported | Minor | High |
| D-08 | Store and retrieve proposal | 2 | Unsupported | Minor | Medium |
| E-01 | Coupled-mode model agrees with data | 2 | Partially Supported | Minor | High |
| E-02 | Model parameters match main text | 1 | Contradicted | Minor | High |
| F-01 | Remote readout of cavity magnon-polaritons | 2 | Supported | none | Medium |
| F-02 | Readout at mm to cm separations | 2 | Supported | none | High |
| F-03 | Route to remote interrogation | 1 | Supported | none | Medium |
| F-04 | Data available | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., PRL 113, 156401 (2014), arXiv version | full_text | confirmed |
| C-002 | Smith et al., exceptional antimodes, arXiv:2510.16163 | full_text | confirmed |
| C-003 | Li et al., PRL 128, 047701 (2022), arXiv version | full_text | confirmed |
| C-004 | Kurs et al., Science 317, 83 (2007) | abstract | confirmed |
| C-005 | Probst et al., RSI 86, 024706 (2015), arXiv version | abstract | confirmed |
| C-006 | JCGM 100:2008 (dropped from the methods notes) | none | removed |

## Appendix C: Limits of this review

- Figure values were read from rendered colour maps and plots; dip frequencies, linewidths and ranges carry roughly the uncertainties quoted, and no raw data exist to check them.
- The review's own calculations use the paper's simplified model without backscattering.
- Journal versions of the opened references were not read; ref. 25 was read in abstract only; other references were checked for record only.
- The checklist core-card benchmark sources were not reopened; no finding rests on them.
- No search for authors or for other reviews of this paper was made.
