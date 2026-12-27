# Extraction

## 1. Header

- Title: Controlled Magnon Chirality and Its Reversal by Anisotropy in Altermagnetic FeF2
- Authors as printed: E. M. Smith, V. O. Garlea, D. Lederman, J. M. Tranquada, I. A. Zaliznyak, J. Sears
- Server: arXiv (cond-mat.str-el); identifier arXiv:2611.18182; version v1 (submitted 13 Nov 2026; paper dated 16 Nov 2026); publicly available; CC BY 4.0; 24 pages, 14 figures.
- Notices: the abstract page (https://arxiv.org/abs/2611.18182v1) shows one version and no withdrawal or correction.

## 2. Abstract (verbatim)

"In altermagnets, the exchange symmetry of two mutually compensating magnetic sublattices permits spin-polarized electronic bands and chirality-split magnon bands. Because these effects have opposite signs in domains related by time reversal, magnetic-domain control is essential for their observation and utilization. Using half-polarized neutron diffraction, we demonstrate that we can control magnetic domain imbalance in a single crystal of FeF2 by field cooling, and we relate this response to the established piezomagnetism in this material. Our half-polarized inelastic neutron scattering measurements directly resolve the altermagnetic splitting of chiral magnon bands. Strikingly, we observe a clear reversal of chirality near Q = (0.5, 0.5, 1), where the altermagnetic exchange splitting vanishes and no chirality is expected in a nonrelativistic exchange model. This reversal of the chirality is well explained by the presence of a transverse component of the single-ion anisotropy tensor, which rotates between Fe sublattices related by the crystal's altermagnetic 42 screw symmetry. These results allow us to resolve fine features of the spin Hamiltonian for FeF2 and show how symmetry-governed relativistic anisotropy can reshape altermagnetic spin dynamics, as well as providing an avenue for control of magnetic domains and the net chiral response."

The listing abstract matches.

## 3. Figures, tables, equations

| Item | Page | Shows | Values relied on |
|---|---|---|---|
| Fig. 1 | 2 | structure, domains, (2,2,1) rocking scans for ±Y, exchange paths | R = 1.58 ± 0.15, f = 0.63 ± 0.06 (text) |
| Fig. 2 | 3 | (H,H,1.5) sum, difference, LSWT; fits at (0.25,0.25,1.5) | component ratio difference/sum ≈ 0.27 ± 0.02 (read from d,e); splitting scale ~0.1 meV |
| Fig. 3 | 5 | (H,H,1) difference data, Ref. [14] model, new model; cuts at H = 0.39 and 0.5 | (d): positive near 9.55, negative near 9.77 meV; (e): negative near 9.66, positive 9.82 meV; peaks ≈ ±0.0012 ± 0.0005 |
| Fig. 4 | 7 | difference data after ±field cooling; fits | f = 0.65 ± 0.03 and 0.38 ± 0.03 |
| Table I | 6 | Hamiltonian parameters | J2 0.461(23), D 0.831(42), E −0.140(50) meV, J7a−J7b 0.010(3), J7a+J7b 0.016(4), J6 0.005(2), µeff 0.85(13) µ0, gxx 2.07, gxy 0.015, gzz 2.24 |
| Eqs. 1–6 | 3–4 | sum/difference intensities; Hamiltonian | Eq. 6: ±E[(Sx+Sy)² − (Sx−Sy)²] = ±2E(SxSy + SySx) |
| Fig. 5, 6 | 11–12 | polarization and κ calibration | P = 0.89 ± 0.01; κ = 0.81 ± 0.10; µ = 4.07 ± 0.50 µB |
| Fig. 7 | 13 | (2,2,1) at 10 K and 100 K | 100 K: R = 1 ± 0.12, f = 0.5 ± 0.07 |
| Eqs. C1–C9 | 13–14 | g-tensor and anisotropy relation | λ = −11.32, ρ = 0.1178 meV, lxy = 1.64, lzz = −0.65, C ≈ 0.04 |
| Fig. 8 | 15 | splitting and chirality maps | – |
| Figs. 9, 10 | 16 | LSWT for several E | chirality vanishes at E = −0.035 meV; flipped width 0.135 ± 0.03 r.l.u. |
| Table II, Figs. 11–13 | 17–19 | fit ranges, fits, J6 | ranges include ±H |
| Fig. 14 | 21 | fits at (0.25,0.25,1.5) for both cooling fields | 9.89 ± 0.01 and 9.97 ± 0.01 meV |

## 4. Methods

- Sample: one 3.5 g FeF2 single crystal (grown at UC Santa Barbara), the same crystal as Ref. [14]. Every list of samples in the paper names this one crystal.
- HYSPEC, half-polarized (Heusler array, Mezei flipper; no analysis). Diffraction: Ei = 20 meV, 360 Hz. INS: Ei = 13 meV, 360 Hz, resolution ≲ 0.15 meV above 9 meV. Two INS settings: 60° detector centre, 44° of sample rotation, 20 min per angle (+15 min over 19°); 75°, 52°, 20 min.
- Field cooling in 0.005 T along [1,-1,0]; reversed by warming to 100 K and cooling with field along [-1,1,0]. Guide-field coils supply both the cooling field and the polarization field.
- Data: SHIVER/Mantid; symmetrized about H = 0; modelling in Sunny (LSWT, 0.15 meV Lorentzian); fits with SciPy curve_fit (line shapes) and LsqFit.jl (Hamiltonian).
- Unstated: Sunny version; fit code; temperature of the 100 K diffraction control's analysis inputs; extinction correction; how the flipped-region width was measured; how Table I uncertainties were obtained; H integration used for Fig. 2(d,e); the field present during "zero-field" measurement.

## 5. Supplementary material

None referred to; appendices A–E are in the PDF. No ancillary files on the abstract page.

## 6. Data and code availability

No statement.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Domain imbalance controlled by field cooling | Abstract; Sec. II, V | 2 |
| Response related to piezomagnetism | Abstract; Sec. VI | 2 |
| Chiral magnon signal measured | Sec. III | 2 |
| Altermagnetic splitting directly resolved | Abstract | 2 |
| Chirality reversal near (0.5,0.5,1) | Abstract; Sec. III | 2 |
| Reversal explained by transverse single-ion anisotropy | Abstract; Sec. IV | 2 |
| Net chirality reversed by the cooling field | Sec. V | 2 |

## 8. Open questions

- Q-1 (p. 2): Is any zero-field-cooled data shown for the "spontaneous" imbalance?
- Q-2 (p. 13): Do the quoted uncertainties on f follow from those on R?
- Q-3 (p. 13): What does a domain fraction mean at 100 K, where there is no order?
- Q-4 (p. 6): How does ΔAM = 0.08 meV compare with the estimate in Ref. [14] on the same crystal?
- Q-5 (p. 4, 21): Are the splitting and f separately determined by the line-shape fit?
- Q-6 (p. 16): How does E depend on J7a−J7b and other inputs?
- Q-7 (p. 5, 18): Does the definition of E in Eq. (6) match the convention of the literature value it is compared with?
- Q-8 (p. 16): Is gxy = 0.015 ± 0.010 consistent with E = −0.14 ± 0.05?
- Q-9 (p. 14): Is Eq. (C9) dimensionally consistent with Eq. (C8)?
- Q-10 (p. 5): Are the zone-centre modes split, so that a net chirality can exist there?
- Q-11 (p. 7): Text says "forms of Eq. (5)" for fits of Eqs. (3), (4)?
- Q-12 (p. 9, 17): Are mirrored (symmetrized) points counted twice in the fits?
- Q-13 (p. 9): Is the sample really in zero field when the guide field is needed for polarization?
