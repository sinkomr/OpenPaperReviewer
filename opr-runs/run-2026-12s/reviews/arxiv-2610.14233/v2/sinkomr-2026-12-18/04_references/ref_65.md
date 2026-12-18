# Reference [65]: Akiyama et al., J. Phys.: Conf. Ser. 568, 052001 (2014)

**Why it is on the reading list.** High priority in Phase 1: benchmark and basis for the WAL/HLN analysis and for the comparisons of carrier density, mobility, 2alpha and dephasing exponent (claims B-05, B-06, C-02, C-03, C-05, C-06, C-08, C-09, D-03)

## 1. Record

Record check: matches. Crossref: Journal of Physics: Conference Series 568, 052001, published 2014-12-08; authors Akiyama, Fujisawa, Sakurai, Kuroda, as in the paper's reference [65] and as in the arXiv text I read (arXiv:1408.4226v1, 5 pages).
Notices on the source: none found (Crossref record shows no update relation; no separate retraction search done).

## 2. Access

Level reached: full text of the arXiv preprint v1 (text and figures read). The IOP page (https://iopscience.iop.org/article/10.1088/1742-6596/568/5/052001) returned only the abstract and the IOP PDF could not be text-extracted here, so the version of record was not read in full. Read at: https://arxiv.org/pdf/1408.4226 (landing: https://arxiv.org/abs/1408.4226). Citation id: C-009.

## 3. What the source reports

- System, material or population: one MBE (111) SnTe film on BaF2 (111), T_S = 220 C, Sn/Te flux ratio 1/20 (Te-rich), thickness 115 nm; no Bi2Te3 buffer.
- Method: four-probe and van der Pauw in a PPMS; Hall coefficient gives a hole density of 5.0x10^20 cm^-3 (single-carrier, 2 K); mobility 273 cm^2/Vs obtained not from the Hall data but from the quadratic high-field MR with Kohler's rule R(B)/R(0) = 1 + (mu B)^2. Transverse magnetoresistance only (field perpendicular to the film), no angle dependence and no parallel-field series. MR converted to sheet MC, DeltaG = 1/R(B) - 1/R(0), in units of e^2/h. HLN: Delta sigma = -(alpha e^2/(2 pi^2 hbar)) [ln(hbar/(4 B e l_phi^2)) - psi(1/2 + hbar/(4 B e l_phi^2))] (same prefactor as the paper's Eq. 1, since 2 pi^2 hbar = pi h), alpha "should be -0.5 per single transport channel for the symplectic case of the WAL, and 1 for the case of the WL". At 2-3 K the MC contains both WAL and WL parts and is fitted by the sum of two HLN terms (alpha, l_phi for WAL; beta, l_xi for WL); at 6 and 10 K only the WAL term. Fit field range |B| <= 0.3 T (Fig. 4). No beta B^2 term, no spin-orbit length.
- Conditions or regime: T = 2, 3, 6, 10 K.
- Main results: 2 K: alpha = -1.67, l_phi = 224 nm (WL term beta = 276, l_xi = 15 nm); 3 K: alpha = -2.13, l_phi = 235 nm; 6 K: alpha = -0.45, l_phi = 131 nm; 10 K: alpha = -0.52, l_phi = 86 nm. "With the increase of temperature, alpha approaches -0.5 and the phase coherent length l_phi decreases." Counting: "the total number of Dirac cones is four ... considering ... both the top and bottom surfaces ... the total number of the channel should be 8, resulting in the value of |alpha| = 4. However, |alpha| around 2 was obtained from the measurement at 2K, giving the number of channels in the SS around 4." Explanation offered: coupling between surface state and bulk, or between different surface states. No temperature exponent is derived or discussed (only four temperatures; my own arithmetic from the 6 K and 10 K values gives l_phi ~ T^-0.8 over that interval, not a result of the source).
- Limitations its authors state: the |alpha| deviation is explained only qualitatively; WAL and WL are superposed at the lowest T.

Supporting quotation: "the total number of the channel should be 8, resulting in the value of |alpha| = 4. However, |alpha| around 2 was obtained from the measurement at 2K, giving the number of channels in the SS around 4" (Results, p. 4 of the preprint)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "Assuming that both the top and bottom surfaces of the film contribute independently, the theoretical maximum for 2alpha could reach 8 [65,66]." (Results, p. 10) | Four Dirac cones per surface times two surfaces gives 8 channels (2alpha = 8) | C-08 |
| "The relatively higher values are comparable to those reported previously for SnTe thin films [22,65]." (Results, p. 10) | 2alpha of 2.7-3.5 is of the same size as earlier SnTe films | C-09, C-06 |

## 5. Alignment

- Same system, material or population? Same material and (111) orientation; MBE on BaF2(111), 115 nm, hole density 5.0x10^20 cm^-3 (close to the paper's 5.5x10^20 cm^-3 for the 100 C film), mobility 273 cm^2/Vs (about ten times the paper's 15-31 cm^2/Vs and from a Kohler-rule estimate, not a Hall mobility).
- Same regime (temperature, scale, geometry, dose, population)? WAL at 2-10 K, perpendicular field, but fitted at |B| <= 0.3 T versus the paper's 2 T, and with a second (WL) HLN term at 2-3 K.
- Same quantity? alpha with identical prefactor; the source's alpha is negative (-0.5 per channel). 2|alpha| at 2 K is 3.3; at 3 K 4.3; at 6 K 0.9; at 10 K 1.0. The source itself says "number of channels around 4" for |alpha| around 2 (2|alpha| = 4).
- Experiment or theory, and does the paper treat it as the right one? Experiment; used for (a) the channel count of 8 and (b) a numerical comparison of 2alpha.
- Does the source report the opposite, or a null result? No; but the source treats |alpha| of about 2 (2|alpha| about 4) as "much smaller than expected" (|alpha| = 4), i.e. the deficiency below the maximum is the finding, as in the paper's own reading.

Statement-by-statement check:
- (iii) "theoretical maximum for 2alpha could reach 8 [65,66]": supported by [65] for the (111) surface (four cones per surface, eight channels, |alpha| = 4). [66] (Pb1-xSnxTe nanowires) was not opened. [65] counts four cones as "three on the M points ... and one on the Gamma point", a (111)-specific count that matches the paper's (111) films.
- (iv) "comparable to those reported previously for SnTe thin films [22,65]": at 2 K the source's 2|alpha| = 3.3 (and 4.3 at 3 K) sits in or slightly above the paper's 2.7-3.5; so the statement is accurate for the lowest-temperature values, with these caveats: the source's value comes from a two-term (WAL plus WL) fit in a 0.3 T window on a 115 nm film, and at 6-10 K its 2|alpha| drops to 0.9-1.0 (the source reports this as the surface channel number decreasing with T). The comparison to a single 2 K value is therefore fair only at the lowest temperature, and the paper's 2alpha values at 2.5-10 K are not compared to the temperature dependence in the source.
- (i), (ii): [65] is not cited for these, but gives 5.0x10^20 cm^-3 (hole density, MBE) and 273 cm^2/Vs for a (111) MBE film; the paper's 100 C film (5.5x10^20 cm^-3 and 31 cm^2/Vs) is in the same density range.
- (vi) exponent: no information.

Prefactor / unit convention: identical prefactor to the paper's Eq. 1, DeltaG plotted in e^2/h. My own check (python3 -I, hand-written digamma, plot values read by eye): the single-term fits at 6 K (alpha = 0.45, l_phi = 131 nm) and 10 K (alpha = 0.52, l_phi = 86 nm) give DeltaG(0.3 T) = -0.23 and -0.16 e^2/h by Eq. 1 as written, against about -0.25 and -0.18 plotted in Fig. 4b. So the source's stated alpha, l_phi and its plotted DeltaG (in e^2/h) agree within about 10% with prefactor alpha e^2/(pi h); no factor-2 convention is hidden here (the 2-3 K curves include a second WL term and were not checked). The same test applied to the paper under review's own Fig. 3 gives a factor of about 2 discrepancy, see ref_18.md section 5.

## 6. Citation verdict

Supports. (C-08: supports the count of eight channels (|alpha| = 4) for a (111) film with both surfaces; C-09: supports the comparison at 2 K, with the caveats above.)

## 7. Consequence

- C-08: no change in verdict from this source; [65] confirms the factor 8 for (111) surfaces. See ref_19.md for the caveat that for hole densities of about 10^20-10^21 cm^-3 the same literature (Assaf et al.) expects a maximum of 4.
- C-09: the comparison to [65] stands for 2 K (2|alpha| = 3.3); [65] does not make the paper's temperature-dependent 2alpha comparable beyond that. Minor caveat.
- C-06: [65] is the one outside value at or above 3.3 for a (111) film; no change.
- B-05, B-06: [65] adds a supporting data point not cited by the paper (5.0x10^20 cm^-3 at 2 K, 273 cm^2/Vs by Kohler's rule).

Citation id in the citations table: C-009
