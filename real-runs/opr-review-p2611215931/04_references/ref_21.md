# Reference [21]: Reinhardt et al., Nat. Commun. 15, 4413 (2024)

**Why it is on the reading list.** High priority in Phase 1 | main outside support for claim D-04 (with [46]), and the method precedent for the gate-controlled interferometer measurement behind B-01, B-05 and C-01

## 1. Record

Record check: matches. Cited as S. Reinhardt, T. Ascherl, A. Costa, J. Berger, S. Gronin, G. C. Gardner, T. Lindemann, M. J. Manfra, J. Fabian, D. Kochan, C. Strunk, N. Paradiso, "Link between supercurrent diode and anomalous Josephson effect revealed by gate-controlled interferometry", Nat. Commun. 15, 4413 (2024). Crossref gives the same twelve authors in the same order, the same title, Nature Communications, volume 15, article number 4413, issued 2024-05-23, DOI 10.1038/s41467-024-48741-z. The arXiv record is arXiv:2308.01061 (v1, 2 August 2023). No differing field.
Notices on the source: none found. A Crossref query for records that update this DOI (filter `updates:10.1038/s41467-024-48741-z`) returned 0 results; the record has no `update-to` or relation entries. (The Nature page itself returned HTTP 429 and was not read.)

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/2308.01061 (arXiv v1, 2 August 2023, 17 pages, main text plus Supplementary Information, converted with `pdftotext`; Fig. 1 was viewed as an image). The published Nature Communications version was not opened (publisher page blocked by the proxy with HTTP 429). Differences between the v1 preprint and the published version, if any, were not checked, so statements below are about the v1 text.

## 3. What the source reports

- System, material or population: a planar 2D system, not a nanowire: an epitaxial 5 nm Al film on an InGaAs/InAs/InGaAs quantum well (7 nm InAs, 2DEG with proximity-induced gap about 130 µeV, Al Tc about 2 K), no magnetic material. An asymmetric dc SQUID of a large ungated reference junction JJ1 (28 µm wide, 120 nm long, Ic,1 = 2.48 µA from the circuit model) and a small top-gated junction JJ2 (2.7 µm wide, 100 nm long, Ic,2 about 400 nA at Vg = 1 V, B_y = −100 mT). The two junctions are mutually perpendicular, so an in-plane field along y (parallel to JJ2's width, perpendicular to its current along x) gives magnetochiral effects in JJ2 and none in JJ1 (field parallel to JJ1's current). Loop area 1150 µm².
- Method: interferometric measurement of φ0 of JJ2 and, on the same junction, of the diode efficiency η from the positive and negative critical currents of JJ2, as functions of gate voltage Vg, in-plane field B_ip (magnitude and angle θ, set by a piezo rotator under a 2-axis vector magnet, T = 40 mK) and temperature. Interpreted with a short-ballistic multichannel BdG model with Rashba SOI plus a Zeeman delta layer (kF about 3 × 10⁸ m⁻¹, α_R about 15 meV nm, |g| about 12, assumed barrier Z = 0.5).
- How φ0 is extracted. Not by a sinusoidal fit. The gate Vg = −2.5 V pinches JJ2 off (Ic,2 = 0) and gives a zero-current baseline of the SQUID critical current Ic(Bz). For each Vg, B0(Vg) is the crossing, with positive slope, of the Ic(Bz) curve with that baseline; at this crossing the supercurrent in JJ2 vanishes, "therefore its gauge invariant phase difference is, by definition, the anomalous shift φ0". Δφ0 ≡ 2πA_loop[B0(Vg) − B0(Vg = −1.5 V)]/Φ0, relative to Vg = −1.5 V (the first gate value with visible oscillations), so only relative shifts are reported. The probe junction is the small gated JJ2; the reference JJ1 is not gated. Positive-bias critical current Ic⁺ is used for φ0 (Fig. 1d–f); Ic,2⁺ is the maximum of Ic⁺ minus the baseline and Ic,2⁻ is taken from the opposite-polarity oscillation at opposite Bz (Fig. 2a–c). The zero-crossing definition does not depend on the harmonic content of JJ2's current-phase relation. The SQUID oscillations do not reproduce the CPR of JJ2 because of kinetic-inductance screening (an Al sheet inductance of about 30 pH, geometric inductance small); the Supplementary circuit model shows the crossing point with the baseline is unaffected by screening for different Ic,2 (Fig. S2b), while the absolute φ0 and the absolute η are affected. Ic is defined with a dV/dI = 6 Ω threshold; "Using a different definition for the threshold has no visible effect on the results."
- Flux offsets, field alignment and in-plane-field cross-talk. (i) Bz offset: set from the point-inversion symmetry of R(I, Bz) ≈ R(−I, −Bz). (ii) Before every new in-plane field or angle the sample is heated above Tc and field-cooled in zero Bz; Bz resolution is below 50 nT via a high-precision current source; each gate sequence is cycled about 40 times and averaged. (iii) Using differences between gate voltages at a fixed in-plane field cancels any common flux offset. (iv) The authors state that the absolute φ0 is hard to determine because it "requires a reproducible Bz control on the microtesla scale, while an in-plane field of the order of tens or hundreds of millitesla is swept", and that they could extract Δφ0 only for B_ip ≥ 100 mT because screening hinders φ0 at lower field. The loop lies in the plane of the chip and the field is rotated in that plane; no figure quantifies a misalignment angle.
- Controls shown. (a) Angular dependence at fixed |B_ip| = 100 mT (Fig. 1g; Fig. S4): Δφ0 follows −ẑ·(B_ip × I), i.e. it is largest and of opposite sign for B_ip ⊥ I (θ = 90° and 270°), and for B_ip ∥ I (θ = 180°, 0°) the Ic(Bz) curves cross the baseline at nearly the same Bz, so B0(Vg) is constant: the authors state that for B_ip ∥ I the curves cross the baseline with positive slope nearly at the same Bz. In Fig. 1g the θ = 180° (green) points stay within about ±0.03π. The Supplementary figure S4 shows Δφ0 versus sin θ. (b) The pinched-off JJ2 serves as the zero-supercurrent baseline. (c) Temperature independence of Δφ0 up to 0.8 K (Fig. 3c). The device contains no magnet, so there is no counterpart of a nonmagnetic control junction; the field-parallel-to-current configuration plays the role of the in-situ null.
- Main results: φ0 shift and diode effect are both linear in B_y at small field, both gate-tunable between Vg = −1.5 V and 1.0 V, and both obey the magnetochiral form −ẑ·(B_ip × I). Size and gate dependence of φ0: |Δφ0| increases monotonically (non-linearly) with Vg, reaching about 0.2π to 0.25π (about 0.6 to 0.8 rad) at Vg = 1 V relative to −1.5 V for |B_ip| = 100 mT and B ⊥ I (read from Fig. 1g, reading uncertainty about ±0.02π). The authors attribute the trend to the gate-dependent built-in field and hence Rashba coefficient α_R. The magnitude of φ0 and η predicted by the ballistic theory "is smaller than the one measured in our and in other experiments"; they suggest disorder or an enhanced SOI from image charges. The diode efficiency η is affected by a screening-induced offset, so they use its gate slope ∂η/∂Vg, which is linear in B_y up to about 50 mT and then suppressed; Fig. 3 shows the supercurrent rectification strongly suppressed already above about 100 mK while Δφ0 is temperature independent within accuracy up to 0.8 K.
- Link between the diode effect and φ0. "The φ0-shift is a necessary but not sufficient condition for the supercurrent nonreciprocity." The symmetry between the positive and negative parts of the CPR is broken only if there are multiple ballistic channels, each with its own φ0,i ∝ v_F,i⁻² (the source cites [14, 27] for the multichannel requirement and [12] for the velocity scaling), and each with a skewed (non-sinusoidal) CPR; "otherwise the sum of sinusoidal CPRs would always lead to a sinusoidal –i.e., reciprocal– CPR". The supercurrent diode effect "requires in fact the presence of higher harmonics in the CPR" and is therefore strongly sensitive to transparency and temperature, whereas φ0 is not. The mechanism is the combination of Rashba SOI and a Zeeman field (here from an applied in-plane field). The authors also say the purely orbital mechanism (Cooper-pair momentum from the in-plane flux) "cannot be ruled out" and could coexist, although the strong gate dependence means the Rashba mechanism "must certainly play an important role".
- Limitations its authors state: φ0 measured only relative to a reference gate voltage, only for B_ip ≥ 100 mT; screening makes absolute φ0 and η unreliable; possible spurious η offset; magnitude of φ0 and η larger than the ballistic theory; orbital contribution not excluded; a single SQUID device.

Supporting quotation: "The 𝜑0 -shift is a necessary but not sufficient condition for the supercurrent nonreciprocity. To break the symmetry between positive and negative part of the CPR, multiple ballistic channels are needed [14, 27]." (Sec. II, after Fig. 2)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 3: "In spin–orbit-coupled Josephson junctions, such nonreciprocity is closely linked to anomalous phase shifts, with higher harmonics of the current–phase relation providing the additional ingredient required for the diode effect [21, 46]." | In spin–orbit-coupled junctions the diode effect is linked to φ0, and higher harmonics of the CPR are the further ingredient | D-04 (and D-03, which leans on it) |
| p. 1: "Such behavior [φ0 ≠ 0, π] has been observed in semiconductor quantum dots, topological insulators, and semiconductor–superconductor heterostructures [17–21]." | φ0 has been observed in a semiconductor–superconductor heterostructure | B-05 |
| Used by the paper only implicitly (the review's Phase 1 benchmark, not cited for it by the paper): gate-controlled interferometer measurement of φ0 with a larger reference junction and a gated probe junction | not stated by the paper | B-01, B-05, C-01 |

## 5. Alignment

- Same system, material or population? No for the system, yes for the statement's generic scope. [21] is a planar InAs 2DEG/Al device with an applied in-plane field; the paper's device is an InAs/EuS/Al nanowire junction with a remanent exchange field and a diode effect at zero applied field. The sentence cited says only "in spin–orbit-coupled Josephson junctions", which [21] satisfies.
- Same regime? No in field and geometry. In [21] both φ0 and η vanish at zero in-plane field and grow linearly with it (a Zeeman-driven, field-induced effect), a short ballistic multichannel junction, and the cited link is shown as a trend with gate and temperature. [21] says nothing about a field-free diode, remanent magnetisation, a ferromagnet, or nanowires.
- Same quantity? Yes for the link (φ0 and η on the same junction, with the diode effect also needing higher harmonics). The quantity [21] measures as φ0 is the gate-induced shift Δφ0 of the zero-supercurrent phase relative to a reference gate voltage, not the phase of a fitted sinusoid; the paper's phase φ0 is the phase of a sinusoidal fit to the switching-current oscillations (B-01) and is reported as a field-induced excursion. [21] is therefore not a precedent for the sinusoidal-fit extraction, and its own measurement is designed to be independent of CPR harmonics and of a common flux offset.
- Experiment or theory, and does the paper treat it as the right one? Both: an experiment with a supporting minimal theory. The paper treats it as support for the diode–φ0 link, which is correct.
- Does the source report the opposite, or a null result? No. It reports that φ0 is necessary but not sufficient for the diode effect, which is what the paper's sentence says. For method use, [21] reports its own controls (B ∥ I null, angular dependence, reversal of sign with field direction, baseline from a pinched-off junction) and states the difficulty of absolute φ0 with microtesla Bz control under tens of mT of in-plane field; the paper's main text shows no counterpart control (see the registry and checklist items P-23, P-24).

## 6. Citation verdict

Supports. [21] reports that the anomalous phase and the diode effect are linked in a spin–orbit-coupled junction, that φ0 is necessary but not sufficient, and that higher harmonics of the CPR are the additional ingredient; the paper's p. 3 sentence says the same thing in the generic form [21] supports. The differences in system (2DEG, applied Zeeman field) and in phase-extraction method (zero-supercurrent crossing, not a sinusoidal fit) matter for how far the paper's own measurement inherits [21]'s validity, not for this citation.

## 7. Consequence

No claim file was edited. D-04 is supported by [21] (the verdict on the second citation [46] was not examined here). For the method claims, [21] is not evidence that the paper's sinusoidal-fit extraction (B-01) is valid; it shows a published design that avoids the fit and the harmonic issue, reports a field-parallel-to-current null and sign-reversal controls, and states that determining φ0 needs microtesla control of Bz while the in-plane field is swept, which bears on B-05, C-01 and the cross-talk concern behind B-02 and B-03 (no verdict change made here).

Citation id in the citations table: C-002

## Sources opened

**C-002**
- Citation id: C-002
- Full reference: S. Reinhardt, T. Ascherl, A. Costa, J. Berger, S. Gronin, G. C. Gardner, T. Lindemann, M. J. Manfra, J. Fabian, D. Kochan, C. Strunk, N. Paradiso, Link between supercurrent diode and anomalous Josephson effect revealed by gate-controlled interferometry, Nat. Commun. 15, 4413 (2024)
- Identifier: doi:10.1038/s41467-024-48741-z; arXiv:2308.01061
- URL actually read: https://arxiv.org/pdf/2308.01061 (arXiv v1)
- Access level: full_text
- Status: confirmed
- Supporting quotation: "The 𝜑0 -shift is a necessary but not sufficient condition for the supercurrent nonreciprocity. To break the symmetry between positive and negative part of the CPR, multiple ballistic channels are needed [14, 27]."

**C-111**
- Citation id: C-111
- Full reference: Crossref bibliographic record for S. Reinhardt et al., Nat. Commun. 15, 4413 (2024)
- Identifier: doi:10.1038/s41467-024-48741-z
- URL actually read: https://api.crossref.org/works/10.1038/s41467-024-48741-z (and the query https://api.crossref.org/works?filter=updates:10.1038/s41467-024-48741-z&rows=3, which returned 0 results)
- Access level: metadata
- Status: confirmed
- Supporting quotation: "Link between supercurrent diode and anomalous Josephson effect revealed by gate-controlled interferometry"

**C-112**
- Citation id: C-112
- Full reference: arXiv record for S. Reinhardt et al., arXiv:2308.01061v1 (cond-mat.supr-con), same title
- Identifier: arXiv:2308.01061; doi:10.1038/s41467-024-48741-z
- URL actually read: https://export.arxiv.org/api/query?search_query=ti:%22gate-controlled+interferometry%22+AND+ti:%22supercurrent+diode%22 (arXiv API record of https://arxiv.org/abs/2308.01061v1)
- Access level: metadata
- Status: confirmed
- Supporting quotation: "Link between supercurrent diode and anomalous Josephson effect revealed by gate-controlled interferometry"
