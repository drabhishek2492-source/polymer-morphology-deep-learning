# Code and results for: Deep Learning for Polymer Morphology Analysis: Physics-Based Training Data, Morphology Classification, Phase Segmentation and Domain-Size Estimation in Polymer Blends and Block Copolymers

Authors: Abhishek Kumar, Chetna Shukla, Md Daniyal, Shruti Aggarwal, Syed Anas Ansar

Zenodo DOI: [10.5281/zenodo.24758184](https://doi.org/10.5281/zenodo.24758184)

## How to run
1. Open the notebook in Google Colab.
2. Choose **Runtime > Run all**.

The notebook is divided into numbered sections and prints its progress. It saves its results after every section, so a run can be paused and resumed where it stopped.

## Data
No outside data are needed. The notebook generates the physics-based image dataset (Cahn-Hilliard / Ohta-Kawasaki phase-field simulations with a microscope model) itself.

## Contents
* `Paper1_Polymer_Morphology_Colab.ipynb`: the Colab notebook (data generation, models, results and figures).
* `results/`: result tables (CSV), `results.json` and the figures used in the paper (`results/figures/`, PDF and PNG).
* figures/make_fig1.py regenerates Figure 1 of the paper (python make_fig1.py)
* `requirements.txt`: Python packages imported by the code (Colab already provides most of them).

## Licence
Code: MIT (see `LICENSE`). Results, tables and figures: CC BY 4.0.
