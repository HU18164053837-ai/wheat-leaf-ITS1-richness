# Wheat leaf fungal richness | ITS1 data

Data accompanying *Reference tissue and sampling depth shape estimates of fungal richness differences in symptomatic wheat leaves*.

## Field collection

Huanggang, Hubei, China (2021). The 24 independently collected wheat leaf samples represent two cultivars (B7 = E172, B9 = E810145) and two visible symptom categories (R = asymptomatic, S = symptomatic), six samples per combination. Matching replicate numbers across groups do not indicate pairing. Symptoms are observational and do not establish pathogen identity.

## Download

[48 FASTQ files on GitHub Releases](https://github.com/HU18164053837-ai/wheat-leaf-ITS1-richness/releases/tag/its1-v1). Source ZIP excludes raw reads. Place the downloaded files in raw/ under this directory, or use GitHub CLI:

    gh release download its1-v1 --repo HU18164053837-ai/wheat-leaf-ITS1-richness --pattern '*.fq.gz' --dir raw
    python verify.py

## Files

- **raw/** (Release assets) — 48 gzip-compressed FASTQ files, 2,462,682 paired reads. Keep mates 1 and 2 together. Only the Huanggang ITS1 libraries are included.
- **metadata/** — BioSample and SRA metadata, MD5 checksums and a sample key. S1 codes were cross-checked by cultivar, symptom status and unique analytic ASV read total. A missing coordinate or unknown field was not imputed. The metadata are provided for reference and do not indicate an assigned accession.
- **processed/** — LOCAL_ASV_counts.csv (1,156 feature rows by 24 samples) and matching metadata, historical OTU counts and annotations, and asv/ for the broader feature set and filtering evidence. Match features and samples by ID, not column position. Do not add OTU and ASV counts together. Genus assignments are provisional.
- **tables/** — S1 sample summaries, S2 filtering and OTU comparisons, S3 depth and sampling dates, S4 abundance and aggregation sensitivity, S5 cross-study comparisons, S6 diagnostics and calibration, S7 rebinning. These are archived Phase 4F tables. D1 refers to a separate French study. Only derived results are provided for that study.
- **figure_data/** — figure source tables and derived plotting values, including version 5 outputs. Estimates depend on reference tissue, depth and retained samples. Missing estimates are not zeros.

## Integrity

Run Python 3 with `python verify.py` from this directory to check SHA-256, read pairing and sample counts. This is a data release. No manuscript, third-party raw reads, account files or upload credentials are included.
