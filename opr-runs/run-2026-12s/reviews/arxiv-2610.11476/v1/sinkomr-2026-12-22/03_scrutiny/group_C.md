# Phase 3: Group C, Data accumulation (ARIM-mdx and OMNES)

### C-01: Files in ARIM-mdx, metadata in OMNES

**Claim (verbatim).** "Measurement and analysis files are stored in the cloud-based ARIM-mdx data system, while OMNES manages metadata describing samples, preparation procedures, measurement conditions, instrument settings, data locations, and analysis histories." (Abstract, sentence 5; Sec. III)

**Internal evidence.** Described on pp. 4-5 and drawn in Fig. 3. No record, screenshot, schema or record count from OMNES is shown.

**Literature.** Ref. [26], read as arXiv:2409.06734, documents ARIM-mdx as a materials data platform with storage and analysis services [C-004]. It does not mention this beamline's records.

**Alternatives.** The description could be of intended rather than operating practice; the paper presents it as operating.

**Standard practice.** A schema and an example record would let a reader check it.

**Strongest reading.** The claim as written, as a description of the set-up.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 3; C-004
- **Summary:** An architecture description; ARIM-mdx is a documented platform.

### C-02: Units separated from values

**Check.** The JSON example on pp. 4-5 nests "unit" and "value" separately and is well formed. Ref. [25] advises one item per cell [C-005]. The example values (a 20 mm slit, 100 mL of 'Material A') are evidently placeholders and are not labelled as such.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp. 4-5; C-005
- **Summary:** The JSON example shows the separation; the practice is standard.

### C-03: Causality-based relational graph

**Claim (verbatim).** "OMNES organizes these records based on causal relationships among experimental and analytical processes, linking samples, measurements, raw data, processed data, and analysis results through a relational data model and visualizing their relationships as a graph." (Abstract, sentence 7; Sec. III)

**Internal evidence.** Fig. 3 is a drawn schematic with generic entries (Sample A, Measurement 001, Raw Data B). No schema, table definitions or graph exported from OMNES is shown. The vertical chain (sample, measurement, raw data, result) is causal; several side arrows are attribute links (C-04), which fits p. 5: the graph is "designed primarily based on the causal relationships between data". p. 5 also says OMNES "uses a graph database" over a relational one, while the abstract speaks of a relational model visualised as a graph.

**Literature.** Refs. [27]-[30] are general database references and do not document OMNES.

**Alternatives.** The picture is equally consistent with an ordinary relational schema drawn as a diagram.

**Standard practice.** Publish the schema and one real provenance graph (P-2).

**Strongest reading.** OMNES is described as storing linked metadata records that can be drawn as a graph.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 5
- **Would settle it:** The OMNES schema and the actual graph behind one measured spectrum.
- **Summary:** Linked records are sketched; no implemented database or consistent causal rule is shown.

### C-04: Edges transform node A into node B

**Claim (verbatim).** "a graph structure expressed as node A → node B can be understood to mean that the data stored in node A is “transformed” into the data stored in node B by the operation contained in the edge" (Sec. III, p. 5)

**Internal evidence.** p. 5 first says the graph is "designed primarily based on the causal relationships between data", and the vertical chain of Fig. 3 follows the rule. Of the side arrows, Raw Data B -> URL on ARIM-mdx ("Stored at") does not transform spectra into a URL; Measurement 001 -> Photon Energy, Position, Pressure ("Measurement conditions") points from the measurement to its own inputs; Analysis Result C -> Analysis Method ("Uses") points from output to the thing that produced it, against the causal direction.

**Literature.** Not needed.

**Alternatives.** The rule may be meant only for the causal chain, with side arrows as annotations; "primarily" allows that. The rule sentence itself is stated for any node A → node B and does not say which arrows are exempt.

**Standard practice.** Typed edges (causal step or attribute) with a consistent direction.

**Strongest reading.** The causal chain of Fig. 3 follows the transformation rule; the side links are attribute links that do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 5
- **Would settle it:** A statement of edge types, or a redrawn Fig. 3.
- **Summary:** Holds for the causal chain; Fig. 3 side arrows (Stored at, Measurement conditions, Uses) are attribute links that do not follow it.

### C-05: Provenance preserved and traceable

**Claim (verbatim).** "This causality-based organization preserves experimental and analytical provenance and clarifies how each result was derived from the preceding processes and data." (Abstract, sentence 8; Sec. III, p. 6)

**Internal evidence.** No result in the paper is traced to its raw data, sample and conditions. The paper's own Fig. 5 does not let a reader do so: the sample, spectrum, beamline conditions and processing behind each star are not given (D-05).

**Literature.** No external source documents OMNES.

**Alternatives.** Provenance is preserved only if every step is registered; how registration happens (automatic or by hand) is not said.

**Standard practice.** Show one end-to-end trace from a figure point to the raw file.

**Strongest reading.** A linked-record design can preserve provenance when records are complete; this is not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 5, p. 6
- **Would settle it:** The OMNES provenance record of one Fig. 5 star, down to the raw file and sample.
- **Summary:** Follows by design if records are complete; no trace of any result is shown.

### C-06: Uniform structure across raw formats

**Check.** A metadata layer that points to files is independent of their format; this follows from the design described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** A standard property of a separate metadata layer.

### C-07: Foundation for FAIR storage

**Claim (verbatim).** "OMNES, which transforms experimental records into a database, can serve as a foundation for data storage that satisfies the FAIR principles." (Sec. III, p. 6)

**Internal evidence.** The paper describes metadata and links. It describes no persistent identifier, access protocol, controlled vocabulary or usage licence, and no access to the data.

**Literature.** The FAIR principles require, among other things, globally unique persistent identifiers, a standardised access protocol, shared vocabularies and a usage licence [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Map each FAIR item to what OMNES does.

**Strongest reading.** OMNES supplies structured metadata and provenance, which are parts of what FAIR asks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-003
- **Would settle it:** A list of identifiers, protocol, vocabulary and licence used.
- **Summary:** Metadata and provenance help; identifiers, protocol, vocabularies and licence are not described.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
