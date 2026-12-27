# Reference [17]: Sarabi et al., PRL 116, 167002 (2016)

**Why it is on the reading list.** main outside support for claim A-05 (with [16]): the two-site "monopole moving between two locations" treatment of a TLF. Medium priority in Phase 1.

## 1. Record

Record check: matches. As cited: B. Sarabi, A. N. Ramanayaka, A. L. Burin, F. C. Wellstood, K. D. Osborn, Phys. Rev. Lett. 116, 167002 (2016). As found (Crossref, doi:10.1103/physrevlett.116.167002): same five authors, "Projected Dipole Moments of Individual Two-Level Defects Extracted Using Circuit Quantum Electrodynamics", Physical Review Letters 116(16), article number 167002, published 22 April 2016. arXiv:1501.05865v3 carries the journal reference "Phys. Rev. Lett. 116, 167002 (2016)".
Notices on the source: none found (the Crossref record shows no update or relation entries; the arXiv listing shows none). The publisher page was not opened.

## 2. Access

Level reached: full text (arXiv:1501.05865v3, 5 pages, dated 5 Apr 2016, the accepted version; read in this run with pdftotext). The Supplemental Material it cites ([28]) is not part of the arXiv file and was not read. Read at: https://arxiv.org/abs/1501.05865v3 (PDF: https://arxiv.org/pdf/1501.05865v3); record from https://api.crossref.org/works/10.1103/physrevlett.116.167002.

## 3. What the source reports

- System, material or population: two-level systems (TLSs) in a 125 nm PECVD silicon nitride (SiNx) film inside four parallel-plate Al/SiNx/Al capacitors that form an LC superconducting resonator at 6.0 GHz (dielectric volume 78 µm^3, sapphire substrate). This is an amorphous dielectric in a superconducting-circuit cQED device. It is not a semiconductor, not Si/SiGe and not ALD alumina.
- Method: a known, uniform dc field E_bias = V_bias/(2 d0) is applied across the film (60 mV, a range of 240 kV/m) while the resonator is probed in transmission at T <= 25 mK. TLSs follow the standard tunnelling model, with transition energy E = sqrt(D0^2 + (D + 2 p_z E_bias)^2) (Eq. 1). Only TLSs that show an energy minimum (so that the tunnelling energy D0 is known) are used. A fit gives each TLS's projected dipole moment p_z. Here p_z = p|cos(theta)| is the component of the dipole along the applied field and theta is the unknown angle. 60 values of p_z were extracted, each to about 1 %. The distribution of p_z is fitted with a "random-orientation defect model" with two dipole magnitudes. One strongly coupled TLS is also fitted with a Jaynes-Cummings model.
- Conditions or regime: millikelvin, microwave photon number about 0.4, TLS resonant with a 6 GHz resonator.
- Main results: p1 = 2.8 +/- 0.2 Debye and p2 = 8.3 +/- 0.4 Debye (one standard deviation; deviations of at most 7 %). One strongly coupled TLS has p_z = 6.0 Debye and g/2pi = 753 kHz. Converted at 1 Debye = 0.208 e-Angstrom (my conversion, not the source's): p1 = 0.58, p2 = 1.7 and the 6.0 Debye TLS = 1.25 e-Angstrom. The largest p_z on the histogram axis (Fig. 3) is 10 Debye (2.1 e-Angstrom). The source also quotes 3 Debye for an alumina Josephson-junction barrier (a value that assumes a 2 nm barrier) and 3.3 Debye for OH-correlated TLSs in bulk SiO2.
- How the source describes the defect: the TLS is a double well. It is "generally known to be charged atomic configurations that spatially tunnel" and the dipole is "alternatively described with a distance between the wells 2p/q for a tunneling charge q" (printed so). No charge q or well separation is given for any measured TLS, no position of any defect is determined, and no charge-sensing or electrostatic geometry is modelled. The words "monopole" and "point charge" do not occur in the text (searched).
- Limitations its authors state: only the projection p_z is measured, and the angle to the field is unknown. The two-magnitude description rests on a model fit to 60 values. Moments inferred for junction barriers depend on an unknown barrier thickness.

Supporting quotation: "The tunneling dipole can alternatively be described with a distance between the wells 2p/q for a tunneling charge q." (p. 2, just after Eq. 1)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Simulation framework, p. 2 to 3: "the calculated multipole moment of the changing charge configuration is approximated to that of a monopole moving between two locations, consistent with the treatment adopted in similar prior work [16, 17]." | that [17] (with [16]) treats a TLF as a monopole moving between two locations | A-05 |

This is the only place [17] is cited (searched the full text). Related passages that do not cite [17]: the 1 to 10 Angstrom displacement range, "a proxy for the electric dipole moment of the defect ... consistent with what has been measured experimentally [18]" (A-07), and the 3 to 4 e-Angstrom result (D-03).

## 5. Alignment

- Same system, material or population? No. SiNx dielectric in a superconducting resonator against ALD alumina over Si/SiGe, probed through a charge sensor.
- Same regime (temperature, scale, geometry, dose, population)? Different, but not a problem for the modelling statement. The source's dipole moments are measured at 25 mK in 125 nm films with an applied field of up to 240 kV/m. The paper's TLF sits 6 to 10 nm from a sensing dot. Defect-scale dipole physics is plausibly shared; the source does not test that.
- Same quantity? Partly. The source extracts p_z, the dipole component along one known field direction. The paper searches over a defect position, orientation (x, y or z only) and a dipole of 1 to 10 e-Angstrom with a full electrostatic simulation. The source gives a dipole magnitude and no location. So it is a precedent for the idea that a TLS is a tunnelling charge of dipole p, not for treating the change in charge configuration as a monopole that hops between two simulated positions.
- Experiment or theory, and does the paper treat it as the right one? Experiment on a dipole-moment distribution. The paper cites it as a modelling precedent, which is a stretch from what it measures, though the physical picture (a charge tunnelling between wells, p = q d) is the same one.
- Does the source report the opposite, or a null result? No.
- Magnitude check (not what the paper cites it for, but relevant to its dipole range): the largest moment in the source is 8.3 Debye (1.7 e-Angstrom). The paper's result of 3 to 4 e-Angstrom (14 to 19 Debye) and its search range of 1 to 10 e-Angstrom (5 to 48 Debye) lie above everything this source reports.

## 6. Citation verdict

Supports in part: [17] models a TLS as a double-well tunnelling defect characterised by a dipole moment p equivalent to a charge q tunnelling over a distance (a one-sentence equivalence), but it does not model a defect as a monopole hopping between two simulated locations and gives no position or electrostatic geometry.

## 7. Consequence

- A-05 (model, Tier 1): the citation supports a narrower statement than the sentence. What [17] supports is "a TLS is a tunnelling charge, equivalent to a dipole of moment p". It does not support "monopole moving between two locations" as a treatment already used. The verdict on A-05 should rest on [16] (read separately) and on the paper's own justification, and should not count [17] as an equal precedent. Because the paper writes that the configuration "may not physically correspond to a single charge moving", the sentence is hedged. This reference alone gives A-05 no ground for a lower verdict, and no ground for counting it as support for the exact wording.
- D-03 and P-26 (dipole size): [17] does not corroborate a dipole of 3 to 4 e-Angstrom. Its measured moments are 0.6 to 1.7 e-Angstrom (at most about 2.1 on its histogram axis), a different system. The paper does not cite [17] for the magnitude, so no claim's citation fails here, but the registry should not read [17] as backing the dipole range.
- No other claim verdict changes. No edit was made to the Phase 3 files.

Citation id in the citations table: C-006
