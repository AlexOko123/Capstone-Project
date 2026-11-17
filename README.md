# Applied Data Science Capstone (Fall 2026) - Group 1

**Project:** Latent Geometry & Directional Consistency of Hypothesis-to-Conclusion Inference in Language Models  
**Group Members:** Tyler Kelly, Oko Alexander, Thompson Kemp, Austin Caldwell

---

## Overview

This repository investigates the geometric properties of hidden representations in large language models (specifically Qwen2.5 and BGE). We test whether semantic transitions—such as moving from a scientific **Hypothesis ($X$)** to its verified **Conclusion ($Y$)**—can be modeled by an invariant linear translation vector in activation space:

$$\Delta v = h_{\text{conclusion}} - h_{\text{hypothesis}}$$

---

## Directory Structure

```
dscapstonef26/
├── .gitignore                             # Git ignore rules
├── README.md                              # Main project documentation
├── requirements.txt                       # Python dependencies
│
├── data/                                  # All project datasets
│   ├── raw/                               # Raw scraped arXiv CSV files
│   ├── processed/                         # Cleaned & paired hypothesis/conclusion datasets
│   └── embeddings/                        # Extracted model activations & difference vectors
│       ├── layer24/                       # Primary Layer 24 benchmark datasets (N = 154)
│       ├── experiments/                   # Exploratory and sample extraction passes
│       └── metrics/                       # Rayleigh coherence, isotropy, and magnitude metrics
│
├── docs/                                  # Project reports and reference documents
│   ├── reports/                           # Project Proposal and Check-In reports (PDF)
│   └── references/                        # Technical documentation and slide decks
│
├── notebooks/                             # Jupyter research and analysis notebooks
│   ├── Cross-ModelActivationAddition.ipynb
│   ├── Hypothesis_to_Conclusion_Directional_Distributions.ipynb
│   ├── Layer24_Vector_Distributions_and_Variance.ipynb
│   ├── MockEaglePipeline.ipynb
│   ├── QwenMasterPipeline.ipynb
│   └── archive/                           # Preserved non-canonical / previous iterations
│
├── outputs/                               # Final research deliverables
│   ├── figures/                           # Publication figures (PNG)
│   └── interactive/                       # Standalone interactive Plotly HTML visualizers
│
├── scripts/                               # CLI entrypoint wrappers and pipeline builders
│   ├── pp.py                              # Preprocessing CLI runner
│   ├── build_directional_notebook.py      # Builds 48-layer directional distributions notebook
│   └── build_layer24_notebook.py          # Builds Layer 24 geometry & variance notebook
│
└── src/                                   # Core reusable Python package library
    ├── scraping/                          # arXiv API scraping & section extraction
    ├── preprocessing/                     # Scientific text cleaning & feature extraction
    ├── embeddings/                        # Activation extraction for Qwen & BGE models
    ├── analysis/                          # Outlier detection (MAD) & difference magnitude
    └── visualization/                     # PCA & UMAP latent trajectory visualizers
```

---

## Setup & Quickstart

### 1. Environment Setup
```bash
# Clone the repository
git clone https://github.com/Tyler-k-05/dscapstonef26.git
cd dscapstonef26

# Initialize and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Linux/macOS
# or: .venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Preprocessing Data
Run the preprocessing pipeline on raw arXiv papers:
```bash
python scripts/pp.py data/raw/arxiv_extracted_final.csv --output-dir data/processed
```

### 3. Running Notebook Builders
Regenerate and pre-render the comprehensive analysis notebooks:
```bash
# Generate 48-layer directional distributions notebook
python scripts/build_directional_notebook.py

# Generate Layer 24 geometry & variance decomposition notebook
python scripts/build_layer24_notebook.py
```

### 4. Interactive Visualizations
Interactive 3D latent trajectory maps and heatmaps are located in `outputs/interactive/`:
- `outputs/interactive/interactive_3d_latent_space_pca.html`
- `outputs/interactive/interactive_3d_latent_space_umap.html`
- `outputs/interactive/interactive_directional_distributions.html`
- `outputs/interactive/heatmap_difference_magnitude.html`
- `outputs/interactive/hypothesis_conclusion_magnitude.html`
