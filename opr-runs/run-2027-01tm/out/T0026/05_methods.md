# 05 Methods deep-dive

## STS: conditions and set point

Temperature, lock-in amplitude and frequency, stabilization bias and current of the point spectra are not given (P-3, P-12). Without them the 10 meV width has no resolution scale: at 4.5 K the thermal width 3.5 kT is about 1.4 meV, at 40 K about 12 meV. Fig. 3d is in arbitrary units and Fig. 4a, e in nS, so the two pairs of spectra cannot be compared in amplitude.

## QPI

Missing: field of view, pixels, energy step, windowing, symmetrization, whether the transform is normalized, the line-cut width, and the q(k) relation (P-6, P-13). The Fig. 4 caption gives -400 mV, 500 pA for the topographs; the stabilization of the spectroscopic grids taken on them is not stated separately. Transformed dI/dV data can carry set-point features that depend on acquisition mode; Macdonald et al. show this on Ag(111), with the dispersing artefacts strongest for constant-current maps and weaker ones in grids [C-010]. Bears on E-01 to E-03. A usable test: the same cut after dividing by I/V, or at two stabilization biases.

## ARPES

One photon energy (21.2 eV) and one momentum cut are shown. Surface character (no kz dispersion) and in-plane anisotropy are therefore not tested by ARPES here (P-15). Resolution (4 meV) and temperature (below 10 K) are stated.

## Domain identification

The paper's causal chain is: shifted top layer, then changed band, then changed spectrum. The first link rests on topography at one boundary (C-02) and, for the data in Fig. 4e-h, on a uniform area whose registry cannot be read (C-08). The two inequivalent (001) terminations of NbIrTe4 [C-011, C-002] are the ordinary alternative to test.

## Slab calculations

Unrelaxed experimental geometry; SOC included; highlighted bands without a stated selection rule or surface weight; no LDOS (P-16). The captions call Fig. 4c, g charge-density distributions, but signed lobes are shown, which a density of a single state cannot have; it may be a real or imaginary part of a wavefunction or a difference density. This bears on D-04 and D-05.

## Data and code

No availability statement (P-1). Raw grids would let a reader test E-03 directly.
