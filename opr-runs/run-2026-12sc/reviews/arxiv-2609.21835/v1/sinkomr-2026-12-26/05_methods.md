# Phase 5: Methods

## Topic 1: AFM topography and derived geometry

**What the paper does.** One ECR Nb/Cu film; tapping-mode AFM at 512 × 512 pixels; one 5 µm scan shown; slope map per ref. [22]; local depth from peak or trough planes (pp. 2, 4, 6).

**What standard practice requires.** Stated levelling and filtering, several positions, distributions of depth and slope, and a note on tip convolution (unverified judgement).

**Assessment.** Instrument and tip geometry are well described, and local slope is a sensible descriptor. Gap: no levelling, scan statistics or depth distribution; the stated 30 nm depth is about twice the line profile; 10 µm and 1 µm scans are listed but not shown.

**Claims affected.** A-02, A-04, A-05, C-09.

**What would close it.** Histograms of δ and θ over several scans and films.

## Topic 2: Barrier-suppression model

**What the paper does.** London image-vortex model with conformal mapping, periodic and isolated grooves; isolated-groove version applied to the map.

**What standard practice requires.** λ ≫ ξ and ξ ≪ δ ≪ λ [C-001]; near κ ≈ 0.7 [C-003] a nonlocal, nonlinear stability treatment [C-009].

**Assessment.** Arithmetic is sound: Figs. 3 and 4 reproduce. Applicability to clean Nb is a gap, and using the isolated-groove form for a periodic surface raises the severity.

**Claims affected.** C-01, C-03, C-05, C-06, C-08, D-03.

**What would close it.** A GL or Eilenberger calculation for one representative groove; both conformal maps reported.

For a periodic triangle wave the integral is compact. With a = 2θ/π, the vortex image-plane position v0 solves (δ/tan θ) ∫0^v0 tanh^a(πs/2) ds = ξ, and η = ξ tan θ/(δ v0) [dimensionless; δ, ξ in nm]. This was used for the recomputations here.

## Topic 3: Field-enhancement and diffusion numerics

**What the paper does.** Maxwell–London solutions (Eqs. 19–22) and Fickian diffusion (Eq. 21) with constants from [33, 43, 44].

**Assessment.** Largely sound: an independent finite-element solution gives β = 1.395 (paper 1.41) and dosed minima 1.254 and 1.169 (paper 1.26, 1.17). Gaps: mesh and solver are not described; the dose-independent initial part of Fig. 12 does not reproduce; the unit of a should read Ω m per at.%.

**Claims affected.** D-01, D-02, F-01, F-02, F-03.

**What would close it.** Code release with a convergence test.

## Topic 4: From local model values to cavity performance

**What the paper does.** Compares extreme values with bulk EP defects and states that corrugation limits gradient and Q0.

**Assessment.** Gap: no RF or penetration-field data, no Q calculation, no control surface, alternatives not tested.

**Claims affected.** B-04, C-06, G-02, G-03.

**What would close it.** Films differing in corrugation, measured for penetration field.

## Topic 5: Uncertainty and availability

**What the paper does.** No uncertainties, data or code statement; supplement referred to but absent.

**Assessment.** Gap. **Claims affected.** E-03 and all quantities.

**What would close it.** Post the supplement, topography file and code; give spread on δ, θ, η, β.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 5; E-03 |
| P-2 | uncertainties carried through | departs | Topic 5 |
| P-3 | AFM calibration described | departs | Topic 1 |
| P-4 | comparison surface or control | departs | Topic 4; F-03 |
| P-5 | alternative explanations tested | departs | Topic 4; G-02 |
| P-6 | processing described and robust | departs | Topic 1; C-05 |
| P-7 | evidence proportionate to claims | departs | G-02, D-03 |
| P-8 | conclusions match results | departs | E-02, C-06 |
| P-9 | values agree and recompute | departs | A-04; F-01 |
| P-10 | number of samples and scans | departs | Topic 1 |
| P-11 | model validity conditions | departs | Topic 2 |
| P-12 | like-for-like bulk comparison | departs | B-05, C-08 |
| P-13 | numerics converged, reproducible | not enough detail to tell | Topic 3 |
| P-14 | tip and pixel effects | not enough detail to tell | Topic 1 |
| P-15 | measured Nb length scales | complies | A-02 |

## Effect on verdicts

No verdict changed.
