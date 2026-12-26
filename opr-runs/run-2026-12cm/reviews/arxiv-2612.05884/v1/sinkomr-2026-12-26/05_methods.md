# Phase 5: methods deep-dive

## M-1: calibration of the Hanle conversion

- **What was done:** ρ(t) converted to BN with Eq. (3), a Lorentzian without baseline, B½ quoted as 1700 G from a different setup, wavelength and power (Fig. 2).
- **Finding:** Fig. 2 requires a baseline of about 17.4 % to have that half width. Figs. 3 and 4 need polarization below the baseline. The absolute BN, and every temperature, depend on this (claims A-02, A-04, A-05, B-02, B-03). P-3, P-9.
- **What would fix it:** the Hanle curve at 671 nm and 3 mW, with its fitted function and parameters; ρ0 and B½ used in each fit.

## M-2: Overhauser scale and electron g factor

- **What was done:** Table 2 uses Eq. (18); bN is not stated.
- **Finding:** the numbers correspond to the bulk g ≈ −0.44 scale, while ge = −0.1 is used for τc. Field at full polarization scales as 1/|g|. (B-02, B-03). P-12.
- **What would fix it:** measure ge (quantum beats or Hanle width with lifetime) and recompute.

## M-3: demagnetization and cooling model

- **What was done:** Eqs. (4) and (5) fitted to BN(Bx), BN(Bz).
- **Finding:** Eq. (1) has Be² in the denominator; Eqs. (4) and (5) do not. Eq. (4) carries a spare 1/kB relative to Eq. (2); Eq. (5) lacks Bx. A fitted Be of 21 G cannot coexist with a 14 G width if Eq. (1) holds. Refits reproduce BL approximately (12–17 G); BKL is poorly fixed (about 30–60 G). (C-01, C-02, D-01, D-02). P-5, P-11.
- **What would fix it:** one consistent set of equations; Be from the zero crossing for both helicities; parameter uncertainties and residuals.

## M-4: test of the spin-temperature description

- **What was done:** demagnetization curves at two polarizations.
- **Finding:** the transverse field reappearing after demagnetization is the expected signature, and B-01 is supported. A dwell-time series would be a further control, not a condition. P-4, P-10.
- **What would strengthen it:** a dwell-time or reversibility series.

## M-5: reporting

No uncertainties on any fitted field or temperature; tpump and Bz of Figs. 4 and 5 not given; number of repeats and meaning of error bars not stated; no data or code statement (P-1, P-2, P-8).
