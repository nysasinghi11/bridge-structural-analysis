# bridge-structural-analysis
Python-based structural analysis and physical design of a matboard box girder bridge under moving train loads.
# Bridge Structural Analysis

A structural engineering design project combining Python-based analysis, detailed engineering drawings, and physical construction of a matboard bridge.

## Overview

This project involved designing and constructing a bridge capable of supporting a moving train load. The design process combined structural mechanics, computational analysis, and physical prototyping.

Python was used to analyze the bridge under moving loads, calculate internal forces and cross-sectional properties, and evaluate structural performance through stress and buckling calculations.

The final design was documented through detailed engineering drawings and physically constructed for an in-class load demonstration.

## Engineering Design

The bridge was designed using matboard and consisted of a built-up structural section with:

- Top and bottom flanges
- Vertical webs
- Internal diaphragms
- Reinforced splice connections
- Glue tabs and bonded connections

The engineering drawings document the component dimensions, material cut layout, cross-sections, connection details, and overall bridge geometry.

### Engineering Drawings

The complete drawing package includes:

- Material cutting and folding layout
- Bridge elevation, top, and bottom views
- Typical and diaphragm cross-sections
- Splice connection details
- Three-dimensional assembly drawing

See [`drawings/engineering-drawings.pdf`](drawings/engineering-drawings.pdf) for the complete drawing package.

## Python Structural Analysis

The Python program evaluates the structural behaviour of the bridge under moving train loads.

### Key Features

**1. Moving Load Analysis**
- Calculates support reactions as train loads move across the bridge.
- Evaluates shear forces and bending moments at different train positions.
- Identifies maximum shear and bending moment values.

**2. Cross-Sectional Analysis**
- Calculates cross-sectional area and centroid.
- Determines the second moment of area using the parallel-axis theorem.
- Calculates first moment of area for shear analysis.

**3. Stress Analysis**
- Evaluates tensile and compressive stresses.
- Calculates shear stresses in the webs and glue connections.

**4. Buckling Analysis**
- Evaluates multiple buckling failure modes.
- Calculates factors of safety for different structural components.

**5. Design Evaluation**
- Allows bridge dimensions and design parameters to be adjusted.
- Compares structural performance under different loading conditions.
- Identifies the governing failure mode based on calculated factors of safety.

## Physical Construction and Testing

The bridge was physically constructed based on the engineering drawings and evaluated through an in-class demonstration involving a moving model train load.

This provided an opportunity to connect the computational design process with a physical prototype. The demonstration was an educational evaluation rather than a controlled structural testing procedure.

## Technologies and Engineering Concepts

**Programming**
- Python

**Structural Engineering**
- Static equilibrium
- Support reactions
- Shear force and bending moment
- Centroid and second moment of area
- Tensile, compressive, and shear stress
- Buckling
- Factors of safety

## Running the Program

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/bridge-structural-analysis.git
cd bridge-structural-analysis
```

Run the Python analysis:

```bash
python bridge_proj_submission.py
```

The program evaluates the specified bridge designs and prints the calculated structural properties and factors of safety.

## Assumptions and Limitations

- The analysis uses the material properties and structural assumptions specified in the program.
- The calculations are based on an idealized structural model.
- Physical construction introduces variations that may not be fully represented in the computational model.
- The in-class load demonstration was not a controlled or certified structural test.

This project is intended as an educational engineering design and analysis exercise, not as a professional structural certification.

## Acknowledgements

Developed as part of a first-year engineering design project at the University of Toronto.

Course materials and project requirements provided the context for the design and analysis.
