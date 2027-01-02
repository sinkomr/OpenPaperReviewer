# Extraction

## 1. Bibliographic header

- **Title:** Spatial Mapping and Capacitor Trimming Developments to Improve Usable Pixel Yield in PRIMA FIRESS Kilo-Pixel Arrays
- **Authors (as printed):** Chris Albert, Jonathon Hunacek, Hien Nguyen, Ritoban Basu Thakur, Andrew Beyer, Charles (Matt) Bradford, Peter Day, Pierre Echternach, Byeong Ho Eom, Logan Foote, Marc Foote, Steve Hailey-Dunsheath, Reinier Janssen, Elijah Kane, Henry (Rick) LeDuc
- **Venue:** arXiv preprint (astro-ph.IM), arXiv:2608.02273v2, 4 August 2026. 9 pages. Publicly available.
- **Notices:** abstract page https://arxiv.org/abs/2608.02273v2 opened; no correction, withdrawal or comment shown, and no ancillary files listed. Submission history: v1 3 Aug 2026, v2 4 Aug 2026.

## 2. Abstract (verbatim)

"The Probe far-Infrared Mission for Astrophysics (PRIMA) will use 8 kilo-pixel kinetic inductance detector (KID) arrays in its spectrometer module. We present an improved resonant frequency to spatial position mapping system designed to preserve each array's mapping after transferring it from the mapping apparatus to the flight housing. Such a mapping is necessary for astronomical observations, and additionally allows us to laser trim the capacitive elements of KIDs to optimize resonance separation in frequency space. This increases the operating yield by eliminating collided resonances, reduces crosstalk, and reduces the sensitivity to frequency drift over time."

The listing abstract is the same text.

## 3. Figures, tables, equations

- **Fig. 1 (p. 3):** photograph of the mirror (Offner relay) mapping assembly with ray path; schematic of the 16-hole LED illumination of one unit cell (labels A to P).
- **Eq. (1) (p. 3):** multi-resonator S21 model with nonlinearity and asymmetry; fitted in chunks of 1 to 10 resonators.
- **Fig. 2 (p. 4):** |S21| data and fits, LED 56 on and off. Two dips at about 1573.18 and 1573.57 MHz; the left one shifts down by about 0.02 MHz with the LED on. Dip full width about 0.1 MHz (my estimate, ±30%), so Q_r of order 1.6e4.
- **Fig. 3 (p. 4):** top, measured LED response map of one resonator (brightest cell; the neighbouring cell to its right shows roughly half that colour level, others less); middle, spatial cost; bottom, predicted bank frequencies, measured about 0.993 GHz, chosen about 0.9943 GHz. Costs 1.15, 7.1, 20, 46.6, 63.4.
- **Fig. 4 (p. 5):** trimming setup with array installed; micrographs of two cut tines (4 µm scale bars).
- **Fig. 5 top (p. 6):** |S21| of part of "L240522.2 Die #6 Hybrid", about 870 to 990 MHz, before (offset) and after trimming, with expected shifts.
- **Fig. 5 top, dip depths (added in Phase 7, rough pixel reading):** for 21 untrimmed resonators the median minimum-over-baseline is about 0.095 before and 0.04 after.
- **Fig. 5 bottom (p. 6):** number of detectors with nearest-neighbour fractional spacing at least δx. Read from the embedded image (about ±5 counts):

| δx | pre-trim | post-trim | expected σ=0 | expected σ=3e-4 |
|---|---|---|---|---|
| 1e-5 | 914 | 932 | about 920 | about 921 |
| 1e-4 | 779 | 920 | | |
| 3e-4 | 581 | 908 | 915 | 897 |
| 5e-4 | 451 | 884 | 914 | 872 |
| 8e-4 | 287 | 842 | 899 | 729 |
| 1e-3 | 218 | 740 | 837 | 549 |
| 2e-3 | 62 | 41 | 57 | 40 |

- **Fig. 6 top (p. 7):** median S_xx and ±1σ band, 643 pixels, pre (2026-03-06) and post (2026-04-02). Medians read from the image (±5%):

| f (Hz) | pre (1/Hz) | post (1/Hz) | post/pre |
|---|---|---|---|
| 0.19 | 4.6e-16 | 3.4e-16 | 0.74 |
| 1 | 3.0e-16 | 2.5e-16 | 0.82 |
| 3 | 2.7e-16 | 2.3e-16 | 0.86 |
| 10 | 2.5e-16 | 2.1e-16 | 0.81 |
| 30 | 2.3e-16 | 1.8e-16 | 0.79 |
| 100 | 1.2e-16 | 8.2e-17 | 0.70 |
| 280 | 3.1e-17 | 2.0e-17 | 0.64 |

- **Fig. 6 bottom (p. 7):** median per-pixel change in S_xx, 89 untrimmed and 554 trimmed pairs; the two medians both sit near −0.4e-16 /Hz from 3 to 60 Hz and overlap (reading about ±0.2e-16).

## 4. Methods

- Array: 1008 KIDs, hex packed, 900 µm pitch, one feed line; 4×4 unit cells; 16 banks of 63; Al inductors (p. 2), Nb capacitor tines (p. 2).
- Mapper: 63 near-infrared LEDs (Kingbright APHHS1005F3C-70MAV), collimator with 500 µm holes, FR-4 gasket, Offner relay, all-aluminium, 125 mK; LEDs biased 3 to 5 V through 40 MΩ (p. 2, 3).
- Analysis: S21 sweeps with one LED on, then none; fits of Eq. (1); cost = spatial + frequency + quality; stable matching (ref. 19), iterated with frequency and optics models (p. 3, 4).
- Trimming: frequency allocation algorithm; linear tine-length model plus fitted correction terms; 532 nm laser, dual-axis stage, semi-automated (p. 4, 5).
- Samples: methods describe "Each FIRESS chip"; Fig. 1 shows the "short wavelength (24-43 µm) design"; results are on "a microlens-hybridized 25 µm-sensitive PRIMA kilopixel array" (p. 5), labelled L240522.2 Die #6 Hybrid in Figs. 5 and 6. The device in Figs. 2 and 3 is not named. The conclusion speaks of "A standard kilopixel array". One device carries all trimming data.
- Counts: 1008 designed; 921 identified; 914 matched; 876 high-confidence; 773 trimmed; 1023 laser shots; 643 pixels in noise comparison.
- **Left unstated:** criterion for "high-confidence"; collision criterion and resulting operating yield; resonator Q before and after trimming; responsivity or NEP; readout power, temperature and optical loading of the two noise measurements; how the 643 noise pixels were selected; noise estimator, record length; validation of the mapping against any independent truth; cryostat cycles and air exposure between measurements.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims (with tier)

1. Improved mapping system designed to preserve the mapping after transfer (abstract). Tier 2.
2. 914 of 921 identified resonances matched, 876 with high confidence (Sec. 3). Tier 2.
3. Post-trim spacing much more uniform, matching the target (Sec. 3). Tier 2.
4. High degree of frequency tuning control (Sec. 1). Tier 1.
5. Trimming increases operating yield (abstract). Tier 2.
6. Trimming reduces crosstalk (abstract). Tier 2.
7. Trimming reduces sensitivity to frequency drift (abstract). Tier 2.
8. No adverse effect of tine removal on detector performance (Sec. 1, 3). Tier 2.
9. The process is mature, efficient and accurate at high throughput (Sec. 4). Tier 2.

## 8. Open questions

- Q-1: What criterion defines a collision, and how many pixels are usable before and after? (p. 6)
- Q-2: Why does the post-trim curve of Fig. 5 reach about 932 resonators when 921 were identified? (p. 6)
- Q-3: How were the 643 pixels of Fig. 6 chosen? (p. 7)
- Q-4: Were the two noise measurements made at the same readout power, temperature and optical load? (p. 7)
- Q-5: Why does the noise ratio change with frequency, most above 60 Hz, if crosstalk is the cause? (p. 7)
- Q-6: What are Q_i and responsivity before and after trimming? (p. 5 to 7)
- Q-7: Are resonant frequencies the same with and without the mapper in place? (p. 2)
- Q-8: Does a stable matching give the "optimal global matching solution"? (p. 4)
- Q-9: Does ref. 14 report achieved lithographic trimming? (p. 2)
- Q-10: Do all the instruments in refs. 7 to 11 use about 1000 detectors per feed line? (p. 1)
- Q-11: Is the PRIMA wavelength range 24 to 261 µm? (p. 1)
- Q-12: How accurate is the mapping, and how is it known? (p. 4 to 5)
