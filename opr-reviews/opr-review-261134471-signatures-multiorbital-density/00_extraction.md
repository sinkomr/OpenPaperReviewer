# Phase 0: Intake and extraction

Intake: standard review; the request states a standard review and an automated run ("do a standard review, do not wait for answers"). No concerns were given, so no question was asked.

## 1. Bibliographic header

- **Title:** Signatures of multiorbital density waves in the electronic Raman response of bilayer nickelates
- **Authors and affiliations (as printed):** Lauro B. Braz (1,2), Ge He (3,4), Luis G. G. V. Dias da Silva (1), Ilya M. Eremin (2). (1) Instituto de Física, Universidade de São Paulo, Brazil; (2) Theoretische Physik III, Ruhr-Universität Bochum, Germany; (3) School of Mechanical Engineering, Beijing Institute of Technology, China; (4) Beijing Key Laboratory of Quantum Matter State Control and Ultra-Precision Measurement Technology, Beijing Institute of Technology, China.
- **Venue:** arXiv preprint, cond-mat.str-el. **Identifier:** arXiv:2611.34471. **Version reviewed:** v1 (submitted 25 Nov 2026; dated November 26, 2026 on the PDF). 18 pages (arXiv comment: "8+10 pages, 3+4 figures").
- **Public:** yes (arXiv).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2611.34471v1), opened 2026-12-12, shows no journal reference, no withdrawal, no later version and no ancillary files. No correction or retraction notice found.
- **Paper type:** a theory/computation paper (mean-field model calculation compared with published Raman experiments), although it reached the review in a batch of experimental papers.

## 2. Abstract (verbatim)

"Recent Raman scattering experiments on bilayer nickelates have revealed pronounced spectral features in the spin-density-wave state, whose microscopic origin remains controversial, with interpretations ranging from two-magnon excitations to electronic transitions across SDW-induced gaps. Here, we demonstrate that the multiorbital electronic structure of low-pressure bilayer nickelates naturally generates distinct orbital-selective Raman signatures in different symmetry channels. Using a two-orbital bilayer model incorporating the d3z2−r2 and dx2−y2 orbitals in the orthorhombic structure, we analyze the electronic Raman response of the multiorbital spin-spinless double stripe SDW state and show that the B2g response exhibits a peak at the energy scale (Mz2+Mx2)/2, associated with SDW gap openings in weakly hybridized bands. In contrast, the dominant peak in the B1g channel emerges at the multiorbital energy scale (Mz2^2 + Mx2^2)^1/2, reflecting the strongly hybridized character of the relevant electronic states. These distinct energy scales provide a unified interpretation of several Raman signatures observed in La3Ni2O7 and offer a means of disentangling the orbital contributions to the SDW order parameters. Our results highlight that in contrast to the superconducting state, Raman peak positions in the SDW state cannot generally be identified with a single SDW gap and establish symmetry-resolved electronic Raman scattering as a sensitive probe of multiorbital density-wave order."

(Subscripts and superscripts flattened from the PDF text layer; "spin-spinless" is as printed in the abstract, whereas the body uses "spin-large spin-low".)

## 3. Structure

| Section | Location | Contents |
|---|---|---|
| Abstract | p. 1 | As above. |
| I. Introduction | pp. 1–2 | Raman in cuprates/pnictides; experimental Raman on La3Ni2O7 [26–28]: B1g stronger and at higher energy than B2g, B1g broad/Gaussian, B2g sharp with shoulder, pressure suppresses B2g [28]; competing interpretations (He et al. [26] electronic; Gim et al. [27] two-magnon). Summary of results. |
| II. Theoretical model of the double stripe SDW state | pp. 2–5 | Eight-band Amam tight-binding model [37,38] plus staggered on-site potential ΔCO (Am2m charge order), Eqs. (1)–(2); Hubbard–Kanamori mean field, Eqs. (3)–(5); single QY=(0,π) order; Fig. 1 (T and P dependence of spin and charge modulation); Fig. 2 (band structure, gap scales, Raman vertices); comparison with µSR [39,40], NQR [35], ARPES [38,41]. |
| III. Raman signatures of a multiorbital SDW | pp. 5–7 | Raman vertex Eq. (6) from second k-derivatives of the TB Hamiltonian; symmetry decomposition (D4h, labels follow experiments); Fig. 3 (B2g and B1g spectra vs ΔCO, pressure, temperature; peak positions vs P; TSDW vs P); identification of (Mz2+Mx2)/2 and sqrt(Mz2^2+Mx2^2) scales; line shapes; ωpeak/TSDW; estimate Mx2/Mz2 ~ 0.15 from Ref. [26]; comparison with experiments. |
| IV. Conclusions | pp. 7–8 | Summary of central findings. |
| Appendix A | pp. 8–11 | Path-integral Hubbard–Stratonovich formulation, saddle point, free-energy Jacobian, numerical method (TRIQS, BFGS, Brent). |
| Appendix B | p. 11 | Order parameters vs ΔCO/U (Fig. 4). |
| Appendix C | pp. 11–13 | Electron–light coupling, Raman vertex, symmetry-channel conventions (Fig. 5), orbital-resolved vertices (Fig. 6). |
| Appendix D | pp. 13–15 | Derivation of the Raman response function (bubble with mean-field Green's functions); broadening 0+. |
| Appendix E | pp. 15–16 | Unscreened A1g response (Fig. 7). |
| References | pp. 16–18 | 59 references. |

## 4. Figures, tables and numbered equations

- **Fig. 1** (p. 3): (a) |Δ⟨S_in-plane⟩| vs T/tz⊥ for P = 0, 0.4, 0.9, 1.4 GPa; (b) |Δ⟨n_in-plane⟩| vs T (values 0.0505–0.053); (c,d) real-space schematics above and below TSDW. ΔCO/U = 0.06. Supports the spin-modulated (large–small) stripe claims and the claim that charge disproportionation is enhanced in the SDW state.
- **Fig. 2** (p. 4): (a,b) SDW-reconstructed bands along Y–Γ–X–M and −M–Γ–M, coloured by orbital weight, with arrows for Mx2, Mz2, ΔCO, sqrt(Mz2^2+Mx2^2), ωB2g, ωB1g; (c,d) real part of the d3z2−r2 Raman vertex in B2g and B1g. U/tz⊥ = 1.98, JH = U/4, T/TSDW ≈ 0.76. Supports the gap classification and the assignment of each channel to a region of the Brillouin zone.
- **Fig. 3** (p. 6): Im χ(ω) for B2g (a–c) and B1g (e–g): (a,e) vs ΔCO/U = 0–6% at T/TSDW = 0.76; (b,f) vs P = 0–1.4 GPa at ΔCO/U = 0.06; (c,g) vs T/TSDW = 76–100% at P = 0.4 GPa, ΔCO/U = 0.04; thin vertical lines mark (Mz2+Mx2)/2 (B2g) and sqrt(Mz2^2+Mx2^2) (B1g). (d) ωpeak/TSDW for B2g (about 2.35–2.45) and B1g (about 3.8–4.0) and their ratio (about 0.62, flat) vs P. (h) TSDW(P)/TSDW(0) rising from 1.0 to about 1.2 over 0–1.45 GPa. Central figure for every Raman claim.
- **Fig. 4** (p. 11): spin- and charge-density differences vs T for ΔCO/U = 0–6% (Appendix B).
- **Fig. 5** (p. 12): sketch of how the 1-Ni and 2-Ni Brillouin-zone conventions exchange B1g and B2g ("form factors used in this sketch are artificial").
- **Fig. 6** (p. 12): orbital-resolved Raman vertices for B2g and B1g.
- **Fig. 7** (p. 16): unscreened A1g response vs pressure (T/TSDW = 62%, ΔCO/U = 4%) and A1g vertices.
- **Eqs.:** (1)–(2) Amam and Am2m Hamiltonians; (3)–(4) order-parameter definitions; (5) mean-field Hamiltonian; (6) Raman vertex; (A1)–(A47) mean-field theory and free-energy derivatives; (C1)–(C6) electron–light coupling; (D1)–(D37) Raman response; no tables.

## 5. Methods summary

- **Model:** eight-band tight-binding model for the orthorhombic Amam phase (two eg orbitals × two in-plane Ni sites × two layers), hoppings up to third neighbours, taken from Refs. [37,38]; Am2m charge order added as a staggered on-site potential ΔCO/2 τz (Eq. 2); crystal-field splitting Δxz used as the pressure-tuning parameter (mapping to GPa via Ref. [38], not restated here).
- **Interactions:** Hubbard–Kanamori U, JH, U' = U − 2JH; U/tz⊥ = 1.98, JH = U/4 for all calculations. Unrestricted Hartree–Fock (static, orbital-diagonal, collinear saddle point), single QY = (0, π) ("We have checked that the orthorhombic structure induces a single-QY = (0, π) order" — check not shown).
- **Numerics:** free-energy minimisation/maximisation with BFGS (scipy), chemical potential by Brent's method; TRIQS for the non-interacting model. Electron filling, k-mesh, convergence criteria and value of tz⊥ in eV are not stated.
- **Raman:** non-resonant vertex γ = second k-derivative of the TB Hamiltonian in the orbital basis (Eq. 6); response = particle–hole bubble with self-consistent mean-field Green's functions (Eq. D23/D37), q → 0, broadening 0+/tz⊥ ≈ ".006 meV" (as printed). No RPA/vertex corrections or collective modes beyond mean field are evaluated in the formula used, although Appendix D says the result "is composed dressed bubble and ladder diagrams". A1g computed without Coulomb screening.
- **Symmetry channels:** D4h labels "chosen to match those used by the available experimental works"; Appendix C says the 2-Ni convention used here exchanges B1g and B2g relative to the 1-Ni convention.
- **Parameters varied:** ΔCO/U = 0–0.06; P = 0–1.4 GPa; T/TSDW = 0.76–1.00.
- **Statistics/uncertainty:** not applicable in the usual sense; no convergence or sensitivity tests (k-mesh, broadening, U, JH) are shown for the Raman spectra.
- **Comparison with experiment:** qualitative, against Refs. [26–29]; the experimental peak energies used for Mx2/Mz2 ~ 0.15 are not quoted.

## 6. Supplementary material

No supplementary file is referred to; the appendices are included in the PDF. arXiv lists no ancillary files. Nothing is missing on this count. The code ("our openly available code") is referred to but not supplied or linked.

## 7. Data and code availability

No data-availability statement. Appendix A: "In our openly available code, an example of application is given for the Q = (π, π) square lattice Hubbard model" — no URL, repository or version is given.

## 8. Headline claims

| # | Claim (verbatim) | Location | Tier |
|---|---|---|---|
| H1 | "the B2g response exhibits a peak at the energy scale (Mz2+Mx2)/2, associated with SDW gap openings in weakly hybridized bands" | Abstract; Sec. III p. 6; Sec. IV | 2 |
| H2 | "the dominant peak in the B1g channel emerges at the multiorbital energy scale (Mz2^2 + Mx2^2)^1/2, reflecting the strongly hybridized character of the relevant electronic states" | Abstract; Sec. III; Sec. IV | 2 |
| H3 | "These distinct energy scales provide a unified interpretation of several Raman signatures observed in La3Ni2O7" | Abstract; Sec. III p. 7 | 2 |
| H4 | "offer a means of disentangling the orbital contributions to the SDW order parameters" | Abstract; Sec. III p. 7 (Mx2/Mz2 ~ 0.15) | 2 |
| H5 | "Raman peak positions in the SDW state cannot generally be identified with a single SDW gap" | Abstract; Sec. I | 2 |
| H6 | "The calculated pressure and temperature evolution reproduces several key experimental trends, including the stronger B1g response, the higher energy of its dominant peak, and the contrasting pressure dependence of the two symmetry channels." | Sec. IV p. 8 | 2 |
| H7 | "In particular, the B2g peak softens relative to the SDW transition temperature under pressure, whereas the dominant B1g feature remains comparatively robust." | Sec. IV p. 8 | 2 |
| H8 | "our calculations establish that the principal symmetry-dependent spectral features can arise naturally from electronic particle–hole excitations in the reconstructed SDW state" | Sec. IV p. 8; Sec. III p. 7 | 2 |
| H9 | "the onset of stripe magnetic order on top of the charge-disproportionated electronic state generates a modulation of the local magnetic moments" | Sec. IV p. 7; Sec. II | 2 |
| H10 | "the pre-existing charge disproportionation substantially enhances the Raman response" | Sec. IV p. 8; Sec. III p. 5 | 2 |
| H11 | "establish symmetry-resolved electronic Raman scattering as a sensitive probe of multiorbital density-wave order" | Abstract; Sec. IV | 2 |

## 9. Open questions

- Q-1. Fig. 3(b) and 3(f): as plotted (legend: light = 0 GPa, black = 1.4 GPa), do the B2g and B1g peaks rise in intensity and shift up in energy with pressure, against the text's "increasing pressure suppresses the overall intensity and shifts the dominant peak towards lower energies" (B2g) and "remains comparatively stable in frequency, although its intensity decreases" (B1g)?
- Q-2. Fig. 3(d): the plotted ratio ωB2g/ωB1g looks flat at about 0.62; what supports "The resulting reduction of ωB2g/ωB1g"? And ωB2g/TSDW rises slightly (about 2.35 to 2.45); what supports "the B2g peak softens relative to the SDW transition temperature under pressure"?
- Q-3. Fig. 1(b): |Δ⟨n⟩| decreases on cooling (for P = 0 from about 0.0529 at the star to about 0.0517 at low T); what supports "Upon entering the SDW state, the charge disproportionation is further enhanced"?
- Q-4. Fig. 1(a) has absolute T/tz⊥ on its axis; what supports "Increasing pressure reduces the magnitude of the spin-density modulation at a given reduced temperature"?
- Q-5. Appendix D cites "Ref. [our paper]" — a placeholder citation.
- Q-6. "The approximate magnitude of the B1g ratio is consistent with recent experimental observations [29]": Ref. [29] is a structural study; which experimental value is meant, and is [29] the intended reference?
- Q-7. "the saturation of TSDW [Fig. 1(h)]": there is no Fig. 1(h); Fig. 3(h) shows TSDW still rising at 1.45 GPa.
- Q-8. Main text says the B1g/B2g labels "follow the polarization conventions of the experimental crystallographic coordinate system" and "should not be directly identified with ... an unfolded one-Ni Brillouin zone"; Fig. 5's caption says "The 1-Ni convention, used in the experiments". Which convention do Refs. [26–28] use, and is the channel assignment matched to it?
- Q-9. How was Mx2/Mz2 ~ 0.15 obtained: which experimental peak energies from Ref. [26], and inverted with which formula?
- Q-10. Are the vertical-line scales an analytic result or an empirical identification? Why the peak sits at M (not 2M) combinations for a particle–hole transition across an SDW gap, and what Mz2, Mx2 denote numerically (they are not tabulated)?
- Q-11. Appendix D says the response "is composed dressed bubble and ladder diagrams", but Eq. (D23)/(D37) is a single bubble with mean-field propagators. Are RPA/ladder vertex corrections (collective modes, consistency with the mean-field approximation) included?
- Q-12. Parameters differ between panels (ΔCO/U = 0.06 in Figs. 1, 3(b,f); 0.04 in Figs. 3(c,g), 7; T/TSDW = 0.62 in Fig. 7). Why, and are the conclusions robust to U, JH, broadening and k-mesh?
- Q-13. Value of tz⊥ in eV, electron filling and k-mesh are not stated; Fig. 3 y-axes are in eV^-1; "0+/tz⊥ ≈ .006 meV" is dimensionally inconsistent.
- Q-14. Sec. III end: "the similar pressure evolution of the peaks" vs abstract/conclusions "contrasting pressure dependence"; which is intended?
- Q-15. Fig. 7(a): the plotted A1g response does not appear suppressed with pressure, against "Pressure suppresses the A1g response and especially the composite multiorbital peak".
- Q-16. Code said to be "openly available" with no link.
- Q-17. Ref. [50] author list ends with "D. J. ino" (truncated); several references are arXiv preprints from 2026.
- Q-18. No text addressed to a reviewer or AI system was found.

## 10. Summary

The paper computes the electronic Raman response of a mean-field, eight-band model of low-pressure bilayer La3Ni2O7 with a pre-existing checkerboard charge order and a double-stripe spin-density wave whose moments alternate in size. It reports that the B2g channel peaks near the average of the two orbital-resolved order parameters, (Mz2+Mx2)/2, coming from weakly hybridized band crossings, while the stronger B1g channel peaks at sqrt(Mz2^2+Mx2^2), from strongly hybridized crossings along Γ–M. It argues that this reproduces the experimentally observed hierarchy of B1g and B2g peak energies, intensities, line shapes and pressure trends, so that the features can come from particle–hole excitations without invoking two-magnon scattering, and it uses the peak separation to estimate Mx2/Mz2 ~ 0.15 from experiment.
