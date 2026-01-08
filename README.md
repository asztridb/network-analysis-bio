# Network Analysis of Biological Interaction Data

This project demonstrates network-based analysis of biological interaction data using Python, with a focus on PageRank and personalized PageRank applied to a protein–protein interaction (PPI)-like network.

The goal is to illustrate how graph-based methods can be used to identify globally important proteins as well as proteins that are topologically close to a biologically relevant seed set.

---

## Project Overview

Biological systems can often be represented as networks, where nodes correspond to biological entities (e.g. proteins) and edges represent interactions.  
Network analysis provides powerful tools to explore such systems and to identify key components.

In this project:
- a PPI-like interaction network is constructed from an edge list,
- standard PageRank is used to identify global hub proteins,
- personalized PageRank is applied to emphasize proteins related to a selected biological process.

---

## Methods

### Network construction
- Nodes represent proteins.
- Edges represent protein–protein interactions.
- The network is built using `networkx`.

### PageRank
- **Standard PageRank** highlights globally well-connected proteins.
- **Personalized PageRank** biases the random walk toward a predefined set of seed proteins, revealing a functionally coherent subnetwork.

In the personalized analysis, the seed set consists of aging-related proteins:
- TP53
- SIRT1
- FOXO3

---

## Results (summary)

### Personalized PageRank highlights aging-related subnetworks

- Standard PageRank identifies global hubs such as TP53, BRCA1, AKT1, and EGFR.
- Personalized PageRank strongly prioritizes the seed proteins and their immediate network neighborhood, highlighting pathways related to DNA damage response and longevity signaling.
- The comparison demonstrates how personalized PageRank shifts the focus from global connectivity to biologically relevant local structure.

![Personalized PageRank on a PPI-like network](results/figures/toy_ppi_network_top_pagerank.png)

*Visualization of a toy protein–protein interaction network.  
Node size is increased for proteins with the highest personalized PageRank scores using TP53, SIRT1, and FOXO3 as seed proteins.*

---

## Repository Structure

```text
network-analysis-bio/
├── notebooks/
│   └── 01_network_analysis.ipynb
├── src/
│   ├── analysis.py        # PageRank computation
│   ├── viz.py             # network visualization
│   └── io.py              # path handling utilities
├── results/
│   └── figures/
│       └── toy_ppi_network_top_pagerank.png
├── data/
│   └── raw/               # toy interaction data (not tracked)
├── requirements.txt
└── README.md
```

---

## Technologies

- Python
- pandas
- networkx
- matplotlib

---

## Notes

The interaction network used in this repository is a small, illustrative PPI-like dataset created for demonstration purposes.  
The focus of the project is on methodology and interpretability rather than on comprehensive biological coverage.

---

## Possible Extensions

- Applying the pipeline to a real PPI dataset (e.g. STRING or BioGRID subnetwork)
- Comparing PageRank with other centrality measures
- Using alternative seed sets to study different biological processes
