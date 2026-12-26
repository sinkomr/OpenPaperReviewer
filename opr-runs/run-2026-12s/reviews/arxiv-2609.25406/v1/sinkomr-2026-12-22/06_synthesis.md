# Review of "Observation of the magnetic spin Hall effect in a ferromagnet"

| | |
|---|---|
| Paper | arXiv:2609.25406v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports all-electrical detection, in lateral spin valves, of a spin-charge conversion at a perpendicularly magnetized Pt/Co multilayer that reverses with the multilayer magnetization, with an effective magnetic spin Hall angle of (3.8 ± 0.6) %. The reversing signal is clearly seen, in both the direct and inverse configurations (C-02, C-03, C-05). The main limits are that the data do not separate a bulk multilayer effect from conversion at the Cu interface, and that the angle is model-dependent and cannot be recomputed (C-01, B-03, E-01). The advertised contrast with the conventional spin Hall effect also needs narrowing: the preset comparison cannot test reversal, because the x field erases the preset (D-02), and it was made on a different device (D-01). The novelty and generality statements are broader than the evidence.

**In plain language.** The researchers built tiny metal circuits to see whether a magnet can turn an electric current into a "spin" current that flips when the magnet is flipped. The flipping signal is there. One of the comparisons with the ordinary, non-flipping effect does not test what it says it tests, although other features of the same data give partial support. Where exactly the new signal arises, and how large it is, are less certain than stated.

## 2. What the paper establishes

- A non-local signal with spins polarized along y that changes sign when the multilayer is preset up or down, in both conversion directions, with equal step size (C-02, C-03, C-05), with step signs as reciprocity requires (C-04).
- The magnetization does not move during the small y-field sweeps (A-03), and the Py switching fields are clear (B-02).
- Conventional SHE and ISHE steps obey the expected reciprocity (D-03), and their sign relation differs from the y-polarized one (D-05). The steps between +x and −x also show a conversion that does not change sign with the magnetization (part of D-02).
- The angle is of the order of Pt values (E-02), and the geometry is non-orthogonal as symmetry allows (F-03).
- Recomputed with assumed literature-type parameters, Eq. (S1) returns the tabulated λ for devices D1 and D5, and, with the Py polarization fixed by the reference signal, similar shunting factors (about 0.075 and 0.085) give both tabulated angles.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Origin and magnitude are model-dependent (B-03, C-01, E-01)

- The fitted λ of 0.2–0.5 nm is two to four times shorter than Pt at the same resistivity would give [C-003], while 0.8 nm of Pt (2.8 nm with the cap) lies above the first Co layer; whether the cap was removed is not stated. It is an effective parameter. If it held inside the Pt, little spin would reach the Co (about 8 % past 0.8 nm); with Pt's own value, about 40 % would.
- The data therefore do not separate a bulk multilayer MSHE from conversion or spin rotation at the interface. An earlier experiment attributed a similar magnetization-rotated spin current to the region near the interface, while allowing a share from interfaces inside its multilayer [C-002]. Precession in the electrode's stray field is a further untested route; my order-of-magnitude estimate (about 0.1 rad against the 0.23 ratio to explain) suggests it is unlikely to account for all of the signal.
- x_PMA is not printed and the Cu and Py parameters are only referred to other work, so the angle cannot be recomputed; the device spread is 2.4–4.9 %, and the D2 row is inconsistent (σρ = 3.99 %, listed 4.45 %).

Resolve with spacer, cap and thickness series, a full input table and the corrected row.

#### I-2: The conventional-SHE comparison does not test preset reversal (D-02)

The paper presets the multilayer with ±2 T along z, then sweeps along x with a field that "saturates both the Py and PMA magnetizations along x" (p. 7). The preset is erased before the levels are read, so the red and blue traces of Fig. 4a are two repeats of one history. A narrower statement does stand: between +1 and −1 T both magnetizations reverse, and the finite ISHE and SHE steps show a conversion that keeps its sign when the magnetization reverses, since a purely odd conversion would give no step. An odd admixture is not excluded (the midpoints are not analysed), and nothing is shown for the perpendicular magnetization. The magnetic spin Hall observation does not depend on this comparison. Resolve by stating what the ±x step shows, or with two opposite magnetization states that survive the measurement.

#### I-3: Novelty and generality are stated too broadly (F-01, F-02)

Magnetization-odd spin conversion with this symmetry had been reported, by optical torque detection and spin-Seebeck-driven voltages, from a perpendicular Co90Fe10/Ni multilayer [C-002]; magnetization-dependent spin Hall signals had also been reported in YIG/Pt/Co/Pt [C-004, abstract only]. The introduction cites both and narrows its claim to unambiguous electrical isolation; the abstract does not. What appears new is the all-electrical lateral-spin-valve detection (my search was not exhaustive). One Pt-rich Pt/Co stack does not establish the effect for conventional ferromagnets in general.

## 4. Minor and cosmetic points

- The abstract says "measured in the same devices", but Fig. 4 is device D5 (Note 4), Table S1 lists D1–D4, and Fig. 3b is not D5 (D-01).
- Fig. 2b gives a 300 K coercive field near 0.035 T, not 0.15 T; the "similar" comparison with the 10 K AHE does not hold (A-01, A-02).
- Baselines of reciprocal traces differ by about 80 µΩ (Fig. 3) and 35–40 µΩ (Fig. 4b), which reciprocity does not allow for the measured resistance; the excitation mode is not stated (B-01).
- ΔR is defined as the full difference but plotted as half of it (E-04).
- Separations 600/250 nm and Py 20 nm against 582/207 and 30 nm (E-05).
- The 23 % ratio divides a four-device mean by another device (E-03); θ_SH and σ_SH differ from σρ by 4 % (D-04); anisotropy rests on one device (B-04).
- Ref. [25] should read Phys. Rev. Lett. 57, 1761; [26] IBM J. Res. Dev. 32, 317; [5] and [13] are one paper. Note 2 prints tanh(tλ); "Table I" means Table S1.

## 6. References

[6] and [13] support their use. [17] supports the Pt comparison. [21] (read as preprint) supports the anisotropy precedent. [14] was read as an abstract only; it reports explicit identification where the paper says signatures.

## 7. Methods

The lateral-spin-valve design with a reference device and preset reversal is sound and gives clear switching steps. Gaps: no stated excitation mode, unprinted model inputs, a control that does not vary magnetization, no non-magnetic or Pt-free comparison for the y-polarized signal, and no data statement.

## 8. What would settle the open questions

There are no Critical findings. In order of weight:

1. Cu/oxide spacer, cap and thickness series, and a ferromagnet without Pt.
2. Input table (x_PMA, λ, α, ρ) with propagated errors.
3. A conventional SHE comparison between opposite magnetization states that survive the measurement, or a restatement resting on the ±x step.
4. SHE and MSHE on the same device.
5. Excitation details and overlaid reciprocal traces.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: MSHE and MISHE identified in the multilayer | established in part |
| C-02: signals reverse with magnetization | established |
| C-05: TRS-odd character | established |
| D-02: conventional signals unchanged under reversal | established in part |
| E-01: θ_MSH = (3.8 ± 0.6) % | established in part |
| F-01: identification in ferromagnets had remained elusive | established in part |
| F-02: sizable switchable mechanism in conventional ferromagnets | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Perpendicular anisotropy | 1 | Partially Supported | Minor | High |
| A-02 | AHE reproduces the film loop | 1 | Contradicted | Minor | High |
| A-03 | Magnetization fixed during y sweeps | 1 | Supported | none | High |
| B-01 | LSV excludes spurious effects | 1 | Partially Supported | Minor | Medium |
| B-02 | Py switching fields | 1 | Supported | none | High |
| B-03 | Spin diffusion length of the multilayer | 2 | Partially Supported | Major | Medium |
| B-04 | Anisotropic absorption | 2 | Partially Supported | Minor | Medium |
| C-01 | Identification of MSHE and MISHE | 2 | Partially Supported | Major | Medium |
| C-02 | Sign reversal with magnetization | 2 | Supported | none | High |
| C-03 | Equal direct and inverse amplitudes | 1 | Supported | none | High |
| C-04 | Sign relation and reciprocity | 1 | Supported | none | High |
| C-05 | Time-reversal-odd character | 2 | Supported | none | Medium |
| D-01 | SHE measured in the same devices | 1 | Contradicted | Minor | Medium |
| D-02 | SHE unchanged under magnetization reversal | 1 | Partially Supported | Major | Medium |
| D-03 | SHE reciprocity | 1 | Supported | none | High |
| D-04 | Spin Hall angle | 2 | Partially Supported | Minor | Medium |
| D-05 | Contrast supports the T-odd assignment | 1 | Supported | none | Medium |
| E-01 | Magnetic spin Hall angle | 2 | Partially Supported | Major | Medium |
| E-02 | Comparable to Pt | 1 | Supported | none | High |
| E-03 | Ratio of MSHE to SHE | 2 | Partially Supported | Minor | Medium |
| E-04 | Definition of the amplitudes | 1 | Contradicted | Minor | High |
| E-05 | Device geometry | 1 | Partially Supported | Minor | High |
| F-01 | Novelty | 2 | Partially Supported | Major | Medium |
| F-02 | General mechanism in ferromagnets | 2 | Partially Supported | Major | Medium |
| F-03 | New spin-current geometries | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Salemi and Oppeneer 2022 | full_text | confirmed |
| C-002 | Humphries et al. 2017 | full_text | confirmed |
| C-003 | Sagasta et al. 2016 | full_text | confirmed |
| C-004 | Chuang et al. 2020 | abstract | confirmed |
| C-005 | Dolan et al. 2025 (preprint) | full_text | confirmed |
| C-006 | Büttiker 1986 | metadata | unverified |
| C-007 | Wang 2021 (preprint read) | abstract | confirmed |
| C-008 | Kimata et al. 2019 (record: has a publisher correction) | metadata | unverified |
| C-009 | Büttiker 1988 (record: page number) | metadata | unverified |

## Appendix C: Limits of this review

- [14] read as abstract only. Büttiker 1986 not opened; the reciprocity relation used is the one the paper states in Note 3.
- [16], basis of Eq. (S2), not opened.
- The λ and shunting-factor recomputations use Cu and Py parameters that I assumed, because the paper does not print them. With literature-type values of the Py polarization the model gives a smaller reference signal than measured, so the shunting-factor check sets the polarization from the measured signal.
- Kimata 2019 and Büttiker 1988 were checked as records only; only the correction notice and page number rest on them.
- Values read from plots carry the stated reading uncertainties. No raw data are available.
- The prior-work search was limited.
