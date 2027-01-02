# Phase 0: Extraction

## 1. Bibliographic header

- Title: Modified-Exponential "Optimal Waveforms" (MEOWs): Mimicking true steady planar extensional flows in shear across materials by solving the inverse problem
- Authors as printed: Zhaofeng Peng, Clara Middleton, Sai Srivatsa Kumar Ganugapati, Sara Watson, Todd Emrick, Laurel Kroo
- Server: arXiv:2612.36138v1 [cond-mat.soft], 22 Dec 2026 (PDF dated 23 December 2026). 16 pages. Publicly available; licence on the listing CC BY-NC-ND 4.0.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2612.36138v1) on 2026-12-26. One version listed; no ancillary files.

## 2. Abstract

As printed in the PDF (p. 1):

> We introduce a new large-amplitude shear rheometry technique to mimic a true steady planar extensional flow in time by modifying the waveform known as Exponential Shear (originally posed by Doshi and Dealy in 1987). This new class of strain history (Eq. (2)), termed Modified-Exponential "Optimal Waveforms" (MEOWs), is designed to match the stress evolution of viscoelastic materials in time to steady planar extension, eliminating the need for "effective rates" of the material response as posed recently as corrections to project the transient and steady-state responses of exponential shear onto steady planar extension. Using our new closure approach, the transient extensional viscosity in response to this waveform collapses simply to the total principal stress divided by the (prescribed) constant Hencky strain rate for all viscoelastic materials: η+ = ∆σp/ε̇. While this approach of matching the principal polymer-stress difference (∆σp) via constitutive closure to construct the waveform requires some a priori knowledge of the material, the experimental benefit is significant: MEOWs achieve a much less aggressive waveform than exponential shear, which expands the range of accessible Hencky strain rates and amplitudes before reaching the physical limits of the rheometer (approximately εf = 25 for MEOWs at Wi = 2/3 vs. approximately εf = 6 in exponential shear for Wi = 2/3 for a sample fluid with relaxation time τ = 0.71 s). This opens a dramatically larger operational space where we have the capability to more precisely control coil-stretch dynamics in time, achieve finite extensibility, and hold polymer chains open for longer durations than in exponential shear across a range of extensional rates and materials. In this study, we demonstrate the construction of MEOWs with an example constitutive model (upper-convected Maxwell) for a polyisobutylene (PIB) Boger fluid. [...] Wi = 0.4–5). Finally, we demonstrate how sequences of alternating characterization (chirps) and large-amplitude actuation (MEOWs) drive polymeric liquids through path-dependent microstructural states. Specifically, we show an example where chain scission dramatically reduces the relaxation time of the fluid on each MEOW. Consequently, to mimic sequences of steady planar extensions at constant Weissenberg number (Wi = 1), both the Hencky strain rate and the shape of the MEOW are updated after each small-amplitude chirp [...]. This method may open a new field of sophisticated, flow-directed precision assembly and chemistry using polymeric liquids in sequences of strong flows.

The arXiv listing abstract is shorter: it omits the sentences from "In this study" to the chirp-MEOW sentence about path-dependent states, and the chain-scission, validation and outlook sentences.

## 3. Figures, tables, equations

- Eq. (1) exponential shear γ̇/2α = cosh(αt); Eq. (2) MEOW γ̇/2α = 1/sin 2θ; Eq. (4), (6) the UCM closure (p. 3–4).
- Fig. 1 (p. 3): schematic; (b) effective Wi at target 2/3 (MEOW flat at 2/3; exponential shear rises to about 1.17); (c, d) rate and strain for both waveforms, τ = 1 s.
- Fig. 2 (p. 6): simulated FENE-CR (L² = 1000, τ = 1 s, ηp = 1 Pa s) under approximate UCM MEOWs against planar extension. At Wi = 1, ε = 10: MEOW ≈ 1.1×10⁴ Pa s, planar ≈ 1×10³ Pa s. At Wi = 5: ≈ 4×10⁵ against ≈ 2×10³ Pa s.
- Fig. 3 (p. 7): motor, axial-force (20 N, N1 = 81.49 kPa) and torque limits, simulated.
- Fig. 4 (p. 9): experiments, 0.3 wt% PIB Boger fluid, ARES-G3, 25 mm, 1.00694° cone; τ = 0.71 s, ηp = 0.33 Pa s, ηs = 0.58 Pa s; n = 3. (a, c) σxy,p and N1; (b, d) extensional viscosity. Read from (d) at 400 dpi (±0.1 decade): flat faded segments at ≈1.2×10⁴ Pa s (Wi = 5, ε ≈ 5.9–6.5) and ≈6×10⁴ Pa s (Wi = 1, ε ≈ 10.2–11.4); peak ≈8.7×10⁴ Pa s (Wi = 2/3, ε ≈ 18.3–19.3, faded); afterwards Wi = 1 falls to ≈2×10⁴ (ε ≈ 15) and Wi = 2/3 to ≈3.5×10⁴ (ε = 25). Wi = 2/3 traces in (c) extend to t ≈ 34 s.
- Fig. 5 (p. 10): chirp–MEOW–chirp–MEOW at Wi = 1, τ = 0.71 and 0.077 s; MEOW 1 lasts 11.52 s (ε = 16.25), MEOW 2 0.914 s (ε = 11.86); faded segments mark the 20 N limit (from ε ≈ 10.2 and ≈ 10.6); birefringence frames at ε = 7.96–10.78.
- Fig. 6 (p. 13): asymptotes and error of the approximate waveforms (5 % contours; "No error is larger than 10%").
- Fig. 7 and Table I (p. 15–16): five-mode Maxwell fits. Pre-MEOW 1: ηp = 0.329 Pa s, η0 = 0.905, τ̄η = 0.712 s. Post-scission: ηp = 0.1586, η0 = 0.7351, τ̄η = 0.0771 s. Post-scission G' below about 4 rad/s is extrapolated ("x" symbols).

## 4. Methods

- Sample: one fluid, 0.3 wt% PIB Boger fluid, left over from an earlier project (ref. 26); aged (surface tension 31.8 mN/m now). Same batch in all experiments as far as stated.
- Protocols: exponential shear and MEOWs at Wi = 0.4, 0.5, 2/3, 1, 5, triplicate with reload and trim (p. 8). Chirp–MEOW sequence: 10 % strain optimally windowed chirps (83.78 s), imaging on a custom polarization system on an ARES-G2 (p. 10, abstract).
- Processing: ηs γ̇ subtracted from shear stress; cubic Savitzky–Golay smoothing, windows up to 0.10 s (σ) and 0.50 s (N1); viscosity per repeat then averaged; images divided by median of early frames.
- Waveforms: piecewise approximate strain, Eq. (A34), fed to TRIOS Arbitrary Wave.
- Not stated: temperature of the tests; number of repeats of the chirp–MEOW sequence; whether commanded strain was verified against delivered strain for MEOWs; how the post-scission G' extrapolation was done; inertia/compliance treatment.

## 5. Supplementary material

None supplied and none referred to; appendices are in the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. MEOWs match the stress evolution of viscoelastic materials to steady planar extension, without effective rates (abstract) — tier 3.
2. η+ = ∆σp/ε̇ for all viscoelastic materials (abstract) — tier 3.
3. MEOWs are much less aggressive than exponential shear (abstract) — tier 2.
4. Accessible strain εf ≈ 25 against ≈ 6 (abstract) — tier 2.
5. Larger operational space: finite extensibility, longer holding, across materials (title, abstract) — tier 3.
6. Finite extensibility reached and plateaus observed with MEOWs (Sec. IV) — tier 3.
7. Over twice the strain range (Sec. IV) — tier 2.
8. Chirp–MEOW sequences drive path-dependent states (abstract) — tier 2.
9. Chain scission reduces τ on each MEOW (abstract) — tier 3.
10. Rate updated after each chirp to keep Wi = 1; the same constant Wi achieved in each cycle (abstract, Sec. V) — tier 3.

## 8. Open questions

- Q-1 Do the Fig. 4(d) plateaus differ from the 20 N limit divided by α? (p. 9)
- Q-2 Is the effective extension rate computed from the measured stresses equal to α? (p. 9)
- Q-3 Do measured stresses agree with UCM as the text says? (p. 8–9)
- Q-4 Does εf = 25 lie within the instrument limits? (p. 1, 9)
- Q-5 What fixes the post-scission τ, given extrapolated G'? (p. 15)
- Q-6 How can the waveform shape change between two cycles at the same Wi? (p. 1, 11)
- Q-7 Are there images after the force limit and during the rest of MEOW 1? (p. 10)
- Q-8 Has a plateau at finite extensibility been reported before in a torsional rheometer, including in ref. 2? (p. 8)
- Q-9 Does Fig. 2 show a plateau for the MEOW-driven FENE-CR fluid? (p. 5–6)
- Q-10 Is the stated waveform error "under 5%" consistent with Fig. 6(b)? (p. 11, 13)
