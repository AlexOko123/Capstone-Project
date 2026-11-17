# Data Directory Structure & Catalog

This directory houses all datasets used throughout the project, organized strictly by lifecycle stage.

## Subdirectories

### 1. `raw/`
Immutable datasets scraped directly from arXiv using `src/scraping/arxiv_scraper.py`.
- `arxiv_extracted_machine_learning.csv`: Scraped cs.LG papers.
- `arxiv_extracted_multiagent_systems.csv`: Scraped multiagent systems papers.
- `arxiv_extracted_operating_systems.csv`: Scraped cs.OS papers.
- `arxiv_extracted_physics.csv`: Scraped physics papers.
- `arxiv_extracted_probability.csv`: Scraped math.PR papers.
- `arxiv_extracted_quantitative_finance.csv`: Scraped q-fin papers.
- `arxiv_extracted_final.csv`: Curated combined arXiv dataset.

### 2. `processed/`
Cleaned, deduplicated, and paired hypothesis-conclusion datasets produced by `src/preprocessing/`:
- `hypothesis_conclusion_clean.csv`: Production model-ready paired dataset ($X_{\text{hypothesis}}, Y_{\text{conclusion}}$).
- `hypothesis_conclusion_rejected.csv`: Audit log of discarded papers with reasons.
- `multifeature_clean.csv`: Multi-feature dataset with separate columns for abstract, intro, methods, results, and discussion.
- `multifeature_rejected.csv`: Rejection log for the multi-feature run.
- `reports/`: JSON audit reports (`preprocessing_report.json`, `multifeature_report.json`).
- `test_sample/`: Small testing subset used for rapid validation.
- `archive_nested_pass/`: Preserved outputs from earlier runs.

### 3. `embeddings/`
Latent hidden state activations and difference vectors extracted from transformer layers:
- **`layer24/`**: Primary Layer 24 benchmark vector sets ($N = 154$ pairs / 308 rows, $D = 5120$ continuous dimensions):
  - `qwen_single_hyp.csv`: Single hypothesis activation vectors.
  - `qwen_single_con.csv`: Single conclusion activation vectors.
  - `qwen_vector_diffs.csv`: Calculated difference vectors ($\Delta v = C - H$).
- **`experiments/`**: Exploratory extractions and sub-samples:
  - `qwen_vector_diffs_240pairs.csv`: Earlier 240-pair extraction pass.
  - `qwen_vector_diffs_sample.csv`: Lightweight 35-pair test run.
  - `qwen_single_hyp_240pairs.csv` & `qwen_single_con_240pairs.csv`: Corresponding activations.
- **`metrics/`**: Derived summary tables and statistical evaluations:
  - `layer_statistics_summary.csv`: Rayleigh coherence length ($R$), mean pairwise cosine similarity, and L2 norms across layers.
  - `difference_magnitudes_with_outliers.csv`: L2 norm magnitudes and Median Absolute Deviation (MAD) robust z-scores.
  - `magnitude_outliers.csv`: Filtered outlier pairs.
