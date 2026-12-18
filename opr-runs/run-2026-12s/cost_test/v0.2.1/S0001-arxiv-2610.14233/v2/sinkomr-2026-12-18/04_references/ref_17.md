# Reference 17: Taskin et al., Phys. Rev. B 89, 121302(R) (2014)

**Why it is on the reading list.** High priority in Phase 1: same Bi2Te3-buffer system / alternative (bulk or buffer) explanation for the WAL signal (claims C-01, C-02, C-06, C-07, F-01)

## 1. Record

Record check: matches. The arXiv record 1305.2470v2 gives "Topological Surface Transport in Epitaxial SnTe Thin Films Grown on Bi2Te3", authors A. A. Taskin, Fan Yang, Satoshi Sasaki, Kouji Segawa, Yoichi Ando, journal ref Phys. Rev. B 89, 121302(R) (2014), DOI 10.1103/PhysRevB.89.121302 (arXiv comment: "final version, Phys.Rev.B, Rapid Communications").
Notices on the source: none found (none on the arXiv record; the publisher page was not opened).

## 2. Access

Level reached: full text (main text and Supplemental Material, 13 pages), as the arXiv v2 "final version". The published PRB page was not opened. Read at: https://arxiv.org/pdf/1305.2470v2

## 3. What the source reports

- System, material or population: MBE SnTe(111) films, 30 nm thick, on an MBE Bi2Te3 buffer on sapphire. The film in Figs. 2-3 is 30 nm SnTe on a 36 nm Bi2Te3 buffer. Bi2Te3 alone: 38-40 nm films (Fig. S1, Fig. S2). SnTe grown at 300 C, 0.4 nm/min. The Bi2Te3/SnTe lattice match is quoted as about 1.5%.
- Method: Hall-bar transport to +-14 T at 1.5 K and above, tilted-field Shubnikov-de Haas (SdH) oscillations, Landau-level fan analysis, Kiessig-fringe XRD for layer thicknesses, I-V across the SnTe/Bi2Te3 interface on a partly etched sample (Fig. S4).
- Conditions or regime: 1.5 K and up. Hall data show a sign change of the slope, so p- and n-type carriers coexist; there is no single-carrier Hall line. Bulk SnTe hole density is quoted from the literature as 1e20-1e21 cm^-3 (no film hole density is given in the main text I read).
- Main results:
  - SdH oscillations with two frequencies, F1 = 10.6 T and F2 = 14 T, that scale with B cos(theta) (2D), Berry phase pi (intercept 0.55), assigned to n-type Dirac electrons on the free SnTe surface. 2D densities are 2.6e11 and 3.4e11 cm^-2 per spin, m_c = 0.07 m0, mean free path 24 nm, SdH mobility about 2000 cm^2/Vs.
  - A "downward cusp" in rho_xx(B) at very low field is called "a reflection of the weak antilocalization behavior" (Fig. 2b). The cusp is shown and named only. In the text I read there is no HLN fit, no alpha, no L_phi and no angle dependence of the cusp.
  - The Bi2Te3 buffer is "degenerately n-type doped" (Fig. S1: n_b = 4e19 cm^-3, bulk mobility about 400 cm^2/Vs at 1.5 K and 100 cm^2/Vs at 300 K). The authors say the buffer "contains a lot of n-type carriers" but excluded it as the source of the SdH signal because its frequencies would be an order of magnitude higher.
  - Interface: I-V across the SnTe/Bi2Te3 junction is Ohmic with negligible interface resistance (Fig. S4). They conclude a broken-gap lineup, so there is no p-n barrier and the two layers are electrically in parallel. They also state they never saw low-frequency SdH oscillations in Bi2Te3 films on sapphire.
  - The authors do not separate the Bi2Te3 conductance from the SnTe conductance in the transport data (no buffer-only WAL analysis, no thickness series for transport). They separate the oscillations by frequency, 2D angle dependence and band-diagram arguments.
- Limitations its authors state: oscillations age away after six months in nitrogen; the Te versus Sn termination of the free surface is argued from electrostatics and not measured.

Supporting quotation: "Note that, even though the Bi2Te3 layer contains a lot of n-type carriers (see SM), such carriers cannot be the source of the SdH oscillations" (main text, SdH analysis, arXiv v2 p. 3)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Introduction, p. 2: "SnTe thin films have been synthesized using a variety of techniques, including molecular beam epitaxy [16-20], vapor transport [21], and sputtering [22]." | That SnTe thin films have been grown by MBE (one of five references in a range) | none (context). The Phase 1 note "same buffer system: comparison and parallel conduction, p. 3" is the review's own reason for reading it. The paper never discusses [17] by name. |
| Methods, p. 3: "a 10-nm-thick Bi2Te3 buffer layer was deposited in situ onto the Al2O3 substrate by thermal evaporation" | No citation attached to the buffer statement | A-01 (mismatch 6% to 2%, asserted without a reference), indirectly C-01, C-02, C-06, F-01 |

paper.txt contains no other occurrence of [17] (checked by search). The paper does not discuss conduction through its own buffer anywhere.

## 5. Alignment

- Same system, material or population? Partly. Same layer sequence (SnTe on Bi2Te3 on sapphire), same (111) SnTe orientation. Different growth: the source is MBE, the buffer is 36-40 nm and the SnTe 30 nm; the paper is a thermally evaporated 10 nm buffer and PLD SnTe nominally 50 nm, annealed at 100-200 C.
- Same regime (temperature, scale, geometry, dose, population)? The source gives 1.5 K data to 14 T. The paper has 2.5 K and 9 T. The source's Hall data are two-carrier. The paper's Hall data are linear to 9 T and analysed with a single carrier (p. 6), although the source shows that an n-type Bi2Te3 buffer coexists with p-type SnTe in the same sample.
- Same quantity? No. The source reports SdH oscillations and states that the cusp reflects WAL, with no alpha or L_phi. It does not supply numbers for the paper's HLN analysis.
- Experiment or theory, and does the paper treat it as the right one? Experiment. The paper uses it only as one of the MBE-growth references, which the source supports.
- Does the source report the opposite, or a null result? No. It does show something the paper does not address: in the same layer sequence a degenerate n-type buffer (4e19 cm^-3, about 400 cm^2/Vs) is in direct Ohmic contact with the SnTe.

Derived numbers (my arithmetic, not reported by the source): sigma = n e mu = 4e19 x 1.602e-19 x 400 = 2.6e3 S/cm. For a 36 nm buffer that is 9.2e-3 S = about 238 e^2/h. If the same n and mu held in a 10 nm layer, the sheet conductance would be 2.6e-3 S = about 66 e^2/h. This is an extrapolation: the source gives no data for 10 nm or for evaporated Bi2Te3.

## 6. Citation verdict

Supports. In the one place the paper cites it (the MBE growth list, p. 2) the source is an MBE SnTe thin-film paper. The source does not report WAL fits, a bulk WAL contribution or a buffer WAL separation, so it gives the paper no support for its WAL analysis; the paper does not claim it does.

## 7. Consequence

No citation-status change. For the Phase 3 claims C-01, C-02, C-06, C-07 and F-01 the source is outside evidence that an n-type Bi2Te3 buffer in this layer sequence is a degenerate conductor (4e19 cm^-3 at 36-40 nm) in direct Ohmic parallel contact with the SnTe, and that it was treated as a separate coexisting carrier species with a nonlinear Hall signal. The paper has no buffer-only control and no thickness series, so the buffer contribution to the cusp and to alpha is not excluded. This supports narrowing or marking Unsupported the interpretation of alpha as a count of SnTe surface channels (C-06, C-07, and the title claim F-01 where it rests on them); it does not by itself contradict them. The note under P-27 that [17] was a comparison for parallel conduction should read: [17] shows the buffer is conducting, and does not report WAL in it.

Citation id in the citations table: C-011
