# Extraction

## 1. Bibliographic header
- Title: The heavy Fermi polaron III: Ramsey interferometry
- Authors (as printed): Michael Rautenberg, Tobias Krom, Eugen Dizer, Moritz Drescher, Olivier Bleu, Tilman Enss, Richard Schmidt, Manfred Salmhofer, Lauriane Chomaz, Matthias Weidemüller
- Server and id: arXiv:2612.11478v2 [cond-mat.quant-gas]; v1 7 Dec 2026, v2 10 Dec 2026 (the version reviewed). Public.
- Notices: the arXiv abstract page (fetched 2026-12-26) shows no correction or withdrawal notice and no ancillary files.

## 2. Abstract (verbatim)
"We investigate time-domain Ramsey and spin-echo interferometry with an ultracold atomic mixture of 133Cs atoms immersed in a bath of quantum-degenerate fermionic 6Li. The impurity is coherently coupled between a non-interacting state and a state with tunable interactions with the bath, allowing us to access distinct dynamical regimes from polaron formation dynamics to its longtime thermal dephasing. For various interactions, we find that the Fourier transform of the time-domain Ramsey response matches corresponding measurements in the frequency domain through injection spectroscopy. The Ramsey and spin-echo signals are well described by calculations based on a functional determinant approach assuming a static impurity, provided that finite-temperature effects are included. These thermal effects mask the power-law decay of the interferometric contrast associated with the Anderson orthogonality catastrophe."
The arXiv listing gives the same text apart from typography.

## 3. Figures, tables, equations
- Fig. 1 (p. 1): Ramsey protocol; three example phase scans with fitted |S| and phi.
- Fig. 2 (p. 2): injection spectrum against 1/(kF a), from ref. [31]; lines/arrows mark the Ramsey and spin-echo interactions.
- Fig. 3 (p. 3): (a) Ramsey |S| and phi against t/tauF at 1/(kF a) = -0.20(4), -0.01(4), +0.21(4), +0.39(5), with FDA curve and band; points to about 21 tauF. (b) spectra: injection data at -0.27(4), -0.01(4), +0.18(4), +0.31(5), Fourier transform of the Ramsey data, and of the FDA S(t). The figure is vector graphics; data points and curves were read from the vector paths (position accuracy about 0.1 pt, i.e. about 0.001 in |S|, 0.01 pi in phi, 0.01 in A*EF).
  - Spectral peaks (position hbar w/EF, height A*EF): Ramsey FT (-0.27, 1.44), (-0.38, 1.11), (+0.27, 0.78), (+0.23, 1.38); injection moving average (-0.29, 1.43), (-0.36, 0.90), (+0.25, 0.63), (+0.33, 0.78); FDA (-0.35, 1.60), (-0.45, 1.15), (-0.60, 0.74), (+0.32, 1.17).
- Fig. 4 (p. 4-5): |1 - S/S0|^(2/3) and phi/pi for t up to 3.3 tauF at the four Ramsey interactions, with Eq. (3) (solid) and the ref. [37] unitary result (dashed).
- Fig. 5 (p. 6): spin-echo |Se| (log) for 1/(kF a) = -1.08(7), -0.62(5), -0.20(4), +0.01(4), +0.20(4), +0.39(5); exponential fits for t > 7 tauF. Inset: hbar Gamma/EF = 0.039, 0.071, 0.125, 0.165 (0.125-0.205), 0.103 (0.066-0.141), 0.064 (0.059-0.070); FDA (grey, from Ramsey long-time fits) about 0.037, 0.062, 0.118, 0.153, 0.119, 0.089. Read from the vector paths.
- Fig. 6 (p. 6): spin echo at -1.08, -0.62, +0.01 on log-log axes with FDA T/TF = 0.2 (solid), T = 0 (dotted), t^(-3 alpha) (dashed).
- Fig. 7 (p. 8): FDA |S| and |Se| at 1/(kF a) = -1.0, -0.5, -0.2, T/TF = 0.2 and 0.
- Fig. 8 (p. 8): T = 0 spin echo, mass-gap model (M/m = 22) against FDA (M/m infinite).
- Eq. (1) (p. 4): A(w) = (1/pi) Re int_0^inf e^(iwt) S(t) dt.
- Eq. (2) (p. 5): tau_rec = (9 mCs / 16 mLi) tauF ≈ 12 tauF.
- Eq. (3) (p. 5): S(t) ≈ 1 - 8 e^(-i pi/4) (mLi/mr)^(3/2)/(9 pi^(3/2)) (t/tauF)^(3/2).
- Eq. (A1) (p. 7): M = |S| cos(phi_set - phi).

## 4. Methods
- Sample (p. 7): about 1000 133Cs impurities in Cs|2> in about 2e5 spin-polarized 6Li|2>; local EF = h x 32(4) kHz, tauF = 4.9(6) us, TF = 1.56(18) uK, T = 290(21) nK, T/TF = 0.19(3); kF = [3040(180) a0]^-1 (p. 3); nCs/nLi <~ 0.2 (p. 4).
- Interaction (p. 7): Li-Cs Feshbach resonance near 888.6 G, R* = 65.2 a0; reference state a = -41 a0.
- Pulses (p. 7): Raman, tau_pi/2 = 661 ns, Omega0 = 2 pi x 430(3) kHz (759 ns, 376(2) kHz for spin echo at about -1 and -0.6).
- Phase readout (p. 7): M fitted to |S| cos(phi_set - phi); typically > 40 shots per point; reference phase of bare Cs interleaved and subtracted; a full measurement takes up to 24 h.
- Coherence (p. 7): tau_ref = 88(5) tauF (Ramsey, no bath); tau_ref,e = 630(70) tauF (spin echo); S0 = 0.93.
- FT (p. 4): linear interpolation of |S| and phi, zero outside range, Monte Carlo over point errors; systematic EF uncertainty excluded.
- Injection (p. 4): Blackman pulse 372 us, FWHM resolution 0.135 EF; typically five measurements per point; Gaussian window 0.05 EF; rescaled to A(w).
- FDA (p. 3): experimental kF, T, a; multiplied by S0 exp(-t/tau_ref).
- Samples by section: abstract "various interactions"; Fig. 3 Ramsey at four values; Figs. 5-6 spin echo at six and three values; conclusion "various dynamical regimes".
- Not stated: how t is defined with finite pulses; how S0 was determined; number of repetitions per spin-echo point; fit weighting and cuts for Gamma (beyond t > 7 tauF and |Se| > 3e-2); fit window of the FDA Gamma; whether the spin-echo FDA includes tau_ref,e; spin-echo data used for tau_ref,e; impurity temperature and trap averaging.

## 5. Supplementary material
None supplied and none referred to; Appendices A-C are part of the PDF. Companion papers [29] and [31] carry experimental and injection-spectroscopy details.

## 6. Data and code availability
No statement.

## 7. Headline claims
1. The experiment accesses dynamics from polaron formation to thermal dephasing (abstract 2). Tier 2.
2. The FT of the Ramsey response matches injection spectra for various interactions (abstract 3; Sec. I B; Summary). Tier 2.
3. Ramsey and spin-echo signals are well described by static-impurity FDA with finite temperature (abstract 4; Summary). Tier 2.
4. Thermal effects mask the AOC power law (abstract 5; Sec. II). Tier 2.
5. Heaviest Fermi polaron in a stable alkali mixture (p. 2). Tier 1.
6. Thermal dephasing rates match FDA and confirm the sample temperature (p. 5). Tier 2.
7. Agreement excludes additional inhomogeneous dephasing and shows near-infinitely-heavy behaviour (Summary). Tier 2.
8. Early-time dynamics is interaction independent and follows two-body predictions (p. 5). Tier 2.

## 8. Open questions
- Q-1 (p. 3): Do the Ramsey amplitudes at late times lie within the FDA band, and by how much do they differ?
- Q-2 (p. 3-4): Is +0.4 really where the phase slope deviates most?
- Q-3 (p. 3): How much of the mismatch in spectral peak height at +0.39/+0.31 can the interaction difference explain?
- Q-4 (p. 4): Can a Fourier transform resolve a 2 pi phase ambiguity?
- Q-5 (p. 4): Is the 0.023 EF Ramsey resolution achieved with data ending near 21 tauF?
- Q-6 (p. 5): Does |S| (not |1 - S|^(2/3)) follow the ref. [37] curve at later times?
- Q-7 (p. 5-6): How sensitive is Gamma to the fit window, and what constrains it at +0.01 and +0.20?
- Q-8 (p. 6): Do the spin-echo data sit on the FDA T/TF = 0.2 curves?
- Q-9 (p. 5): Why does tau_rec > tau_th justify a static impurity up to 70 tauF?
- Q-10 (p. 4, 7): Footnote [34] says the relative uncertainty on 1/a is negligible; is the quoted +-0.04 on 1/(kF a) near zero consistent with that?
- Q-11 (p. 7): How is the time origin defined with 0.66 us pulses (0.13 tauF)?
- Q-12: No text addressed to a reviewer or AI system was found.
