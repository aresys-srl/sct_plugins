---
icon: lucide/plug-2
---

# Plugin

This python package is a plugin designed for **Sar Calibration Toolbox (SCT)** to allow quality processing on NISAR
L1 products (only RSLC).

==Plugin name:== ``sct-nisar-reader``

The main purpose of this package is to provide an SCT input protocol compliant object properly wrapping and composing
the NISAR product info allowing a seamless processing of this product format for every analysis integrated in the tool.

Supported NISAR acquisition modes:

- **SweepSAR** (RSLC only)
