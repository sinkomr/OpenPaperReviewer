# 05 Methods

## Topic 1: Bitter decoration as used here

**What the paper does.** ZFC to 4.3 K, 50 Oe along c, iron nanoparticles, 2.2 s pulse, no active temperature control; imaging by SEM and optical microscopy (Sec. II).

**What standard practice requires.** Report the field, temperature and dose, which the paper does; and treat the particle density as a nonlinear, field-biased map of stray field (unverified judgement; [23] was not opened).

**Assessment.** Sound in its reporting of deposition conditions, and sample and control were decorated. Gap: the 50 Oe field is comparable with the coercive field, the response is taken as linear without calibration, and the Nb control is not shown.

**Claims affected.** B-01, B-02, B-04.

**What would close it.** Runs at several fields and doses on one area; the Nb image.

## Topic 2: Image processing (Fig. 3)

**What the paper does.** Fourier filtering into two bands, binarization, periods with uncertainties (p. 3).

**What standard practice requires.** Spectra, filter shapes, cut-offs, threshold, and a mask or control for regions without signal.

**Assessment.** Showing the raw image beside the filtered ones is sound and let this review test them. Gap: nothing else is stated, Fig. 3f assigns stripes to blank areas, and λ2 depends on the pass band. See figures/fig3_filter_control.png.

**Claims affected.** C-04, C-05, D-02.

**What would close it.** Publish script and parameters; amplitude mask; apply the same pipeline to a blank image.

## Topic 3: Interpretation controls

**What the paper does.** Compares with CrBr3 and with lower-TC studies; no own comparison sample (p. 4).

**What standard practice requires.** Consider domain branching, and vary thickness [C-001, C-002].

**Assessment.** Gap: the central alternative is not discussed or tested.

**Claims affected.** D-01 to D-05, D-07.

**What would close it.** Thickness series on one crystal; depth-resolved composition.

## Topic 4: Transport

**What the paper does.** Four-probe lock-in ρ(T) and Hall loops (Fig. 1).

**What standard practice requires.** Identify the measured specimen; magnetization to fix TC and Hc [C-006].

**Assessment.** Largely sound: clear maximum and saturating anomalous Hall signal, with the saturation field matching µ0Ms ≈ 0.11 T estimated from [C-006] and [C-013]. Gap: it is not stated that the transport specimen is the decorated crystal.

**Claims affected.** A-01, A-02, A-03.

**What would close it.** State the specimen; show M(H) of it.

## Topic 5: Sample characterization, sampling and availability

**What the paper does.** One crystal; XRD and Raman cited, not shown; areas 1-4 chosen; repeats mentioned; no data or code statement.

**What standard practice requires.** Composition where defects carry the argument; number of regions and runs; representative images of the majority behaviour; data availability.

**Assessment.** Gap.

**Claims affected.** A-04, B-05, C-02, D-03, D-08.

**What would close it.** Composition data, a whole-face map, repeat images, deposited images.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis described | departs | Topic 2 |
| P-3 | Uncertainties and origin | departs | C-04, A-02 |
| P-4 | Scale and field calibration | not enough detail to tell (scale bars shown; no field calibration) | Topic 1 |
| P-5 | Control without the effect | departs | Topic 3 |
| P-6 | Alternatives tested | departs | D-01 |
| P-7 | Processing steps given | departs | Topic 2 |
| P-8 | Raw beside processed | complies (raw shown; Fig. 3f features not in raw) | C-05 |
| P-9 | Robustness to processing | departs | C-05, D-02 |
| P-10 | Evidence for tier 3 | departs | D-01 |
| P-11 | Independent measurements | departs | D-01; C-01 has SEM and optical of one deposition |
| P-12 | Conclusions within results | departs | D-02, D-07 |
| P-13 | Same samples and terms | departs | A-01, D-03 |
| P-14 | Numbers recomputable | departs (λ2 method dependent) | C-04 |
| P-15 | Figures show the text | departs | C-05 |
| P-16 | Separate panels, separate data | complies (3a,b are stated to be one field in two microscopes; 3c-f derived) | C-06 |
| P-17 | Numbers of regions and runs | departs | B-05, C-01 |
| P-18 | Choice of regions, majority shown | departs | C-02 |
| P-19 | Decoration field and response | departs | Topic 1, B-04 |
| P-20 | Domain branching considered | departs | D-01 |
| P-21 | Spectra shown and consistent | departs | C-03, C-04 |
| P-22 | TC criterion | departs (resistivity maximum only) | A-01 |

## Effect on verdicts

No verdict changed.
