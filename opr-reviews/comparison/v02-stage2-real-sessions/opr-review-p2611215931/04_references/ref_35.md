# Reference [35]: Liu et al., Nano Lett. 20, 456 (2020)

**Why it is on the reading list.** Added in Phase 2 because a Major verdict may rest on it: it is the only outside source cited for the EuS exchange field (p. 1) and, with [48], for the stray-field orbital sentence (p. 3, claim B-11), and it bears on the stray-field alternative to B-05 and on open question Q-3.

## 1. Record

Record check: matches. Authors (15, first Liu, last Krogstrup), title, journal (Nano Letters), volume 20, pages 456-462 and year 2020 (print 8 January 2020, online 26 November 2019) agree with the paper's reference [35]. Crossref gives DOI 10.1021/acs.nanolett.9b04187 and issue 1; the paper's entry omits the DOI and issue, which is not a mismatch.
Notices on the source: none found (the Crossref record carries no correction, expression of concern or retraction; only the supporting-information component 10.1021/acs.nanolett.9b04187.s001).

## 2. Access

Level reached: full text, of the arXiv preprint (arXiv:1910.03364v1, 29 pages including the Supporting Information), read at https://arxiv.org/pdf/1910.03364v1. The published Nano Letters page (pubs.acs.org) returned HTTP 403 and was not opened, so numbers below are those of the preprint; the published version could differ in details. Metadata of the published record was read in Crossref (C-181).

## 3. What the source reports

- System, material or population: MBE-grown InAs nanowires (about 10 um long, about 100 nm diameter) with about 4.5 nm EuS on two of the six side facets and about 6 nm Al on two facets (overlapping one EuS facet); transport device (Fig. 3) on wires with no EuS/Al overlap, EuS protected by AlOx and not removed; also EuS (about 20 nm) on selective-area-grown InAs nanowires.
- Method: scanning SQUID magnetometry at 5 K (pickup loop inner diameter 200 nm at about 700 nm height for single-wire images; 6 um at about 1 um height for the array map and Table S1); a cuboid-magnet stray-field simulation of one wire without superconductivity (SI section 2.2, Fig. S6-S7); tunnelling spectroscopy at 20 mK with field swept from +0.2 T to -0.2 T and back.
- Conditions or regime: SQUID images after cooling with 65 Oe (6.5 mT) "for saturation", or in zero field (Table S1); tunnelling hysteresis in an applied field along the device axis.
- Main results (EuS magnetisation and stray field):
  - Magnetisation direction/easy axis: "the magnetization directions are always along NW axis"; attributed to shape anisotropy ("like a single domain nano-bar-magnet"). For VLS wires the intrinsic direction is always along the axis; the source reports that a direction not along the wire was obtained only for SAG wires in arrays with thin EuS grown between the wires.
  - Domain state: the SQUID dipole images are described as "the feature of a single magnetic domain" at 5 K, with stray field lines running along the wire and concentrated at the two ends. This is for wires cooled in 65 Oe. Zero-field-cooled wires gave smaller signals (see below); the source does not state the domain state of those wires, but the difference shows that the stray signal depends on field history.
  - Saturation and remanence: about 65 Oe is the cooling field used "for saturation" of the VLS wires; for single SAG wires "only needs ~3 Oe to saturate magnetization". No full magnetisation loop or saturation magnetisation value is reported for the nanowires.
  - Coercive field and hysteresis: the tunnelling spectrum is hysteretic with the gap maximal near -30 mT and the two sweep directions identical above about 0.1 T; "a coercive field of ~30 mT, where the magnetisation is zero". Curie temperature 19 K (slightly above bulk EuS, 16-17 K).
  - Stray-field magnitude and field history (Table S1, 6 um pickup loop, about 1 um height, 15 wires): peak-to-peak magnetometry signal averages 24 mPhi0 after zero-field cooling and 61 mPhi0 after cooling with 65 Oe (individual wires 2-55 and 14-178 mPhi0). So the stray flux seen by a 6 um loop above a wire end is of order 0.02-0.2 Phi0, and about 2.5 times larger after a field cooling than after a zero-field cooling.
  - Simulation (SI 2.2): uniformly magnetised cuboid 10 um x 50 nm x 3 nm with "average NW magnetization 3 x 10^7 muB/um", which the authors call "not reliable ... but could be seen as a reasonable reference"; result: "most of the magnetic field are distributed at the dipole [the ends] and only minor stray field penetrates the NWs."
  - Exchange versus stray field: "Because the stray fields observed by scanning SQUID measurements are negligible ... we interpret that these results as arising from the ferromagnetic EuS induced exchange field". The paper's wording on the exchange field is hedged ("presumably", "indicates that the magnetic exchange fields are not negligible").
- Limitations its authors state: the magnetisation used in the simulation is an estimate with many assumptions; the simulation neglects superconducting Al; the hysteresis is attributed to exchange "presumably"; in a wire with EuS and Al overlapping, no transport was done (the transport wires have no overlap).

Supporting quotation: "Because the stray fields observed by scanning squid measurements are negligible and the device fabrication does not remove EuS (see Figure S8), we interpret that these results as arising from the ferromagnetic EuS induced exchange field" (p. 6, main text).

Estimate of the stray flux through the paper's loop (reviewer's calculation from the numbers above, not a result of [35]; script run in this session). Assumptions: loop in the chip plane, length equal to the 10 um wire, width 4.5 um^2 / 10 um = 0.45 um (area from the paper's 460 uT period, Phi0 = 2.07e-15 Wb); target wire uniformly magnetised along its axis with end poles of strength q = M x cross-section; magnetic-charge model; no screening by the superconducting Al.
- Pole strength: from bulk-saturated EuS (7 muB per Eu, about 1.2e6 A/m) on a 50 nm x 3 nm cross-section q = 1.8e-10 A m; from the SI value 3e7 muB/um (total moment 2.8e-15 A m^2 over 10 um) q = 2.8e-10 A m. mu0 q / Phi0 is then 0.11 and 0.17; the flux of one whole pole through an entire half-space is mu0 q / 2, about 0.06-0.08 Phi0.
- For a uniformly magnetised wire at the edge of a loop that is symmetric about the wire midpoint, B_z is odd in the position along the wire, so the net flux through the loop is zero. A net flux needs asymmetry (unequal ends, non-uniform or multi-domain magnetisation, wire not centred, loop not covering both ends).
- If only one pole region is inside the loop (a deliberately unbalanced case: a 1 um stretch at one end, wire 20-100 nm above the loop plane) the flux is about 0.013-0.020 Phi0, i.e. 0.03-0.04 pi rad of phase, with a field averaged over the loop of about 6-9 uT against the 460 uT period.
- Absolute ceiling, if one entire pole's half-space flux threaded the loop: about 0.06-0.08 Phi0, i.e. up to about 0.16 pi rad; switching the magnetisation reverses its sign (doubling the difference).
- Cross-check against the SQUID data: 0.024-0.18 Phi0 peak-to-peak through a 6 um (28 um^2) pickup loop positioned over a wire end at 1 um height is of the same order as this ceiling.
So the quantity [35] lets one estimate, flux of a few 10^-2 Phi0 at most, corresponds to roughly 0.1-0.3 rad against a measured delta phi0 of about 2 pi (about 12.6 rad) in the paper. This does not exclude a smaller offset, and does not address the in-plane axial-field cross-talk question (Q-1), but on these numbers the EuS stray flux alone is not a candidate for a phase shift of order 2 pi. Differences in the paper (2 nm EuS rather than 4.5 nm; 20 nm Al; saturation at 200 mT rather than 65 Oe; 20 mK rather than 5 K) are not covered by [35].

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "Introducing epitaxial EuS provides ferromagnetic exchange [35], with magnetic proximity strongly dependent on the shell geometry and electronic-state distribution [36-38]." (p. 1) | That epitaxial EuS on InAs/Al nanowires produces a ferromagnetic exchange field | (introductory statement; background to F-01 and B-05) |
| "Orbital effects arising from stray magnetic fields may also contribute to the phase shift [35, 48]." (p. 3) | That stray magnetic fields from the ferromagnetic shell can have orbital effects that add to the anomalous phase shift | B-11 |

## 5. Alignment

- Same system, material or population? Yes for the p. 1 use: InAs/EuS/Al nanowires from the same type of growth (EuS 4.5 nm in [35] against 2 nm in the paper; Al 6 nm against 20 nm). For the p. 3 use [35] reports the wire's stray field, not a Josephson phase.
- Same regime (temperature, scale, geometry, dose, population)? Partly. Stray field was imaged at 5 K after cooling in 65 Oe; exchange hysteresis at 20 mK in a transport device with no EuS/Al overlap. The paper's junction has EuS and Al overlapping on one facet, saturation at 200 mT, and a two-wire loop; [35] has no loop geometry.
- Same quantity? For the p. 1 sentence yes (exchange field inferred from the hysteretic gap; hedged "presumably"). For p. 3 no: [35] measures stray dipole flux and states it is negligible for penetration into the wire; it does not discuss orbital (vector-potential or flux) effects on a Josephson phase or on a loop. It does supply the numbers for the flux estimate above.
- Experiment or theory, and does the paper treat it as the right one? Experiment (scanning SQUID, tunnelling) with a simple magnetostatic simulation. The paper cites it for a possibility ("may also contribute"), a hedged use.
- Does the source report the opposite, or a null result? On stray field it reports a negligible stray field in the wire and field lines "ejected along the nanowires"; that is a statement about field in the wire, not a null result for orbital effects in a loop. It does not report the opposite of the p. 1 sentence.

## 6. Citation verdict

Supports in part. The p. 1 sentence (EuS provides ferromagnetic exchange) is supported, with the source's own hedge ("presumably", "not negligible"). The p. 3 sentence is supported only to the extent that [35] shows the EuS wires carry a measurable, history-dependent stray dipole field; [35] reports that stray field as negligible for the wire and says nothing about orbital effects on a phase shift.

## 7. Consequence

B-11: [35] does not turn the claim into Unsupported; the claim is a hedged possibility and [35] documents the stray field it refers to. Suggest the claim verdict stay at Supported or Partially Supported as a hedged possibility, with a note that the paper gives no estimate and that numbers from [35] bound the stray flux through a 4.5 um^2 loop at a few 10^-2 Phi0 (0.1-0.3 rad), far below 2 pi, for a symmetric wire; this narrows Q-3 but leaves the alternative explanation of B-05 by stray flux weak on these numbers. No change made to the Phase 3 files (none exist yet in 03_scrutiny; this file was asked not to edit other review files).

Citation id in the citations table: C-008

## Sources opened

### C-008
- Citation id: C-008
- Full reference: Y. Liu, S. Vaitiekenas, S. Marti-Sanchez, C. Koch, S. Hart, Z. Cui, T. Kanne, S. A. Khan, R. Tanta, S. Upadhyay, M. Espineira Cachaza, C. M. Marcus, J. Arbiol, K. A. Moler, P. Krogstrup, "Semiconductor-Ferromagnetic Insulator-Superconductor Nanowires: Stray Field and Exchange Field", Nano Letters 20, 456-462 (2020); read as the arXiv preprint v1.
- Identifier: doi:10.1021/acs.nanolett.9b04187; arXiv:1910.03364v1
- URL actually read: https://arxiv.org/pdf/1910.03364v1
- Access level: full_text (preprint version; published page not opened)
- Status: confirmed (supports the p. 1 statement it is cited for; supports the p. 3 statement only in part, see section 6)
- Supporting quotation: "Because the stray fields observed by scanning squid measurements are negligible and the device fabrication does not remove EuS (see Figure S8), we interpret that these results as arising from the ferromagnetic EuS induced exchange field"

### C-181
- Citation id: C-181
- Full reference: Crossref record of Y. Liu et al., Nano Letters 20(1), 456-462 (2020), online 26 November 2019, print 8 January 2020
- Identifier: doi:10.1021/acs.nanolett.9b04187
- URL actually read: https://api.crossref.org/works/10.1021/acs.nanolett.9b04187 (and a title search at https://api.crossref.org/works?query.bibliographic=...)
- Access level: metadata
- Status: confirmed (record matches the paper's reference [35]; no correction or retraction notice in the record)
- Supporting quotation: "Semiconductor–Ferromagnetic Insulator–Superconductor Nanowires: Stray Field and Exchange Field" (title field of the record)
