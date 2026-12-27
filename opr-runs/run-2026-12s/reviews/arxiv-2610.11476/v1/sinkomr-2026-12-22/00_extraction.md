# Phase 0: Extraction

## 1. Bibliographic header

- Title: Generation, Accumulation, and Utilization of Data in the Automatically Controlled End-Station of a Soft X-ray Beamline
- Authors as printed: Yasunobu Ando, Masashige Miyamamoto, Keita Hiromori, Takeru Nakashima, Masafumi Horio, Masato Kotsugi, Iwao Matsuda
- Server: arXiv (cond-mat.mtrl-sci), arXiv:2610.11476v1, submitted 8 Oct 2026. Publicly available.
- Notices: the landing page https://arxiv.org/abs/2610.11476v1 (opened in this run) shows no correction, withdrawal or retraction, and no ancillary files.
- Scope check for this batch: the paper reports new measurements of its own (Fig. 5: spectra "measured by the PIONEER system"; Fig. 1 bottom: spatially resolved experimental XAS of c-BN, instrument not stated), so it is reviewed.

## 2. Abstract (verbatim)

Artificial intelligence (AI) is rapidly transforming materials exploration, yet reliable AI-assisted research depends on experimental data that retains their context, provenance, and machine-readable structure. High-throughput synchrotron measurements therefore require more than automated data acquisition: data generation, accumulation, and utilization must be connected within a continuous workflow. Here, we present a data-centric research framework that integrates the Process Informatics OperaNdo Experiment for Electronic Research (PIONEER) system, the Open Materials-data Network Entry System (OMNES), and machine-learning analysis. The PIONEER system automates sample handling, vacuum transfer, and scanning X-ray absorption spectroscopy at the BL08U soft X-ray beamline of NanoTerasu, systematically generating large volumes of spatially resolved spectral data. Measurement and analysis files are stored in the cloud-based ARIM-mdx data system, while OMNES manages metadata describing samples, preparation procedures, measurement conditions, instrument settings, data locations, and analysis histories. Tabular and JavaScript Object Notation formats are used according to the metadata structure, with numerical values stored separately from units to facilitate machine processing. OMNES organizes these records based on causal relationships among experimental and analytical processes, linking samples, measurements, raw data, processed data, and analysis results through a relational data model and visualizing their relationships as a graph. This causality-based organization preserves experimental and analytical provenance and clarifies how each result was derived from the preceding processes and data. The accumulated spectra can subsequently be processed using machine-learning methods, including dimensionality reduction and materials classification, and the resulting data can be registered back into OMNES. Previously reported machine-learning analysis of boron nitride XAS spectra is presented as an example of the analytical workflow that can be applied to data acquired at the beamline. By combining high-throughput measurement, causality-based data management, and machine-learning analysis, this framework provides a practical foundation for efficient spectral-data utilization and future AI-assisted experimental planning in materials research.

The listing abstract matches in substance. It is shorter: it writes "ML" for "machine-learning", "BN" for "boron nitride", and omits the last sentence of the paper's abstract ("By combining high-throughput measurement, ... this framework provides a practical foundation for efficient spectral-data utilization and future AI-assisted experimental planning in materials research.").

## 3. Figures and tables

- Fig. 1 (p. 2). Top: schematic of broad beam against micrometer-focused scanning beam. Bottom: two maps, "B K edge XAS" and "N K edge XAS", 10 x 7 pixels at 10 µm pitch (x 0–90 µm, y 0–60 µm), red/blue colour with no colour bar and no stated mapped quantity; two stacks of spectra (B K about 185–225 eV, N K 395–430 eV), arbitrary units, apparently many positions (70 pixels). Caption: "Sets of experimental XAS spectra of cubic boron nitride (c-BN)." Read from the 300 dpi crop: B K maxima near 198 and 215 eV (± 1 eV), N K maxima near 406.5, 410, 416.5 and 424 eV (± 0.5 eV). B K spectra are visibly noisier than N K.
- Fig. 2 (p. 3). Photograph of PIONEER: acrylic box with air robot, transfer chamber, UFO chamber with vacuum robot, main chamber.
- Fig. 3 (p. 4). Diagram of OMNES relations. Nodes: Sample A, Measurement 001, Raw Data B, Analysis Result C, Photon Energy/Position/Pressure, URL on ARIM-mdx, Analysis Method/Software, Chemical State / New Material Candidate. Arrows: "Measured with PIONEER" (sample to measurement), "Measurement conditions" (measurement to conditions), "Generates", "Stored at" (raw data to URL), "Analyzed to produce", "Uses" (result to method), "Suggests". It is a drawn schematic, not a screenshot of the database.
- JSON example (pp. 4–5): DataURL, Slit 20 mm, SynthesizedDate, Material A 100 mL.
- Fig. 4 (p. 6). PCA (PC1 42.8 %, PC2 23.8 %), MDS, t-SNE and UMAP of calculated BN XAS spectra, four classes (h-BN mono, h-BN bulk, c-BN, w-BN). "Reproduced from [37]". In (d) the four classes are separated; h-BN mono and w-BN each form two sub-groups.
- Fig. 5 (p. 7). UMAP map (dim. 1 about −5 to 17, dim. 2 about −1 to 17.5) of calculated spectra (markers: B vacancy, N vacancy, pristine) with three stars: c-BN(exp) near (10.1, 16.4), w-BN(exp) near (15.6, 6.9), h-BN(exp) near (15.2, 0.6), each ± 0.3, read from the 300 dpi crop. The h-BN star lies between the B-defect and N-defect calculated groups. No experimental spectra are shown for the three stars; no experimental monolayer h-BN. Caption: "Data measured by the PIONEER system are indicted by stars. Calculated data are from [37] courtesy of M. Kotsugi."
- Graphical abstract (p. 10). Schematic of the three stages with "Future AI-assisted planning".
- No tables; no numbered equations.

Numbers in text: main chamber 10^-7 Pa, transfer chamber 10^-5 Pa (p. 3); "tens of thousands of data points (approximately 100 spectra) daily" (pp. 3–4); micro-beams "on the order of micrometers" (p. 2).

## 4. Methods, as stated

- Beamline: BL08U, NanoTerasu, Sendai [16]; micro-beam by X-ray mirrors (p. 2).
- Automation: air robot (sample preparation and transfer), transfer chamber with automatic pumping, vacuum robot, gate valves, computer control (p. 3).
- Data: primary files in ARIM-mdx [26]; metadata in OMNES, tabular or JSON, relational tables with graph visualisation (pp. 4–5).
- ML: PCA, MDS, t-SNE, UMAP on calculated BN XAS spectra, taken from [37], "treated as black boxes" (p. 6).
- Samples: abstract: "boron nitride XAS spectra" (previously reported analysis); results p. 6: "h-BN, c-BN, and w-BN samples" measured with PIONEER; Fig. 1: c-BN; Fig. 4: calculated h-BN (mono, bulk), c-BN, w-BN; Fig. 5: one star each for h-BN, c-BN, w-BN. The conclusion names no sample. No sample source, form, thickness, orientation or characterisation is given.
- Left unstated: detection mode (electron yield or fluorescence), beam size on the sample, energy resolution and step, dwell time, energy calibration, incidence angle and polarisation, I0 normalisation, background subtraction, what the maps of Fig. 1 show, how experimental spectra were preprocessed and placed in the UMAP embedding, ML hyperparameters, unattended run length and failure rate, how OMNES records are created, OMNES access.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | A framework integrating PIONEER, OMNES and ML analysis is presented | Abstract | 2 |
| 2 | PIONEER automates sample handling, vacuum transfer and scanning XAS | Abstract; p. 3 | 2 |
| 3 | It systematically generates large volumes of spatially resolved spectral data | Abstract; pp. 3–4 | 2 |
| 4 | OMNES organises metadata by causal relationships, linked relationally and shown as a graph | Abstract; p. 5 | 2 |
| 5 | This preserves provenance and shows how each result was derived | Abstract; p. 6 | 2 |
| 6 | ML results can be registered back into OMNES | Abstract; p. 7 | 1 |
| 7 | The published BN ML analysis is an example workflow applicable to beamline data | Abstract; p. 6 | 2 |
| 8 | Experimental PIONEER data agree with the calculated clusters; the method identifies materials | p. 6, Fig. 5 | 2 |
| 9 | The framework is a practical foundation for spectral-data use and future AI-assisted planning | Abstract | 2 |
| 10 | Integration of AI and robots significantly boosts research efficiency | Conclusion | 2 |

## 8. Open questions

- Q-1 (p. 6–7): Were the experimental spectra behind the Fig. 5 stars measured with PIONEER at BL08U, or are they the experimental spectra already in [37]?
- Q-2 (p. 7): How were experimental spectra placed in the embedding of calculated spectra, and with what preprocessing and energy alignment?
- Q-3 (p. 7): Where are the three experimental spectra, and how many were measured per material?
- Q-4 (p. 6): Is a point outside existing clusters a "new substance", given noise, defects, mixtures, polarisation or calibration offsets?
- Q-5 (p. 4–5): Do the Fig. 3 arrows follow the stated rule that node A is transformed into node B?
- Q-6 (p. 5): Does OMNES use a graph database, or a relational database with a graph view?
- Q-7 (pp. 3–4): Over what period and with what success rate is the throughput of about 100 spectra a day reached?
- Q-8 (p. 3–4): Where are samples loaded: the acrylic box and transfer chamber, or "into the UFO chamber"?
- Q-9 (p. 2): What do the Fig. 1 maps show, and were they measured with PIONEER?
- Q-10 (p. 3): Is 10^-7 Pa comparable to the vacuum of outer space?
- Q-11 (p. 6): What shows that robot handling gives high reproducibility and data "of high quality"?
- Q-12 (refs): Ref. [13] has a doubled "https://doi.org/" prefix and no volume. Caption of Fig. 5 reads "indicted".

No text addressed to a reviewer or an AI system was found.
