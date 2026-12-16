# Dodge #4 Park Worked Example of Tool Outputs

## Overview

This dataset provides a complete worked example of the outputs of the UAS AIS Classification Toolbox, from original RGB imagery through preprocessing, classification, accuracy assessment, and postprocessing. The imagery used was collected in September 2024 using an RGB camera on an Anzu Raptor UAS in an area of Dodge #4 State Park in southeast Michigan. The target invasive species in this imagery is starry stonewort.

The example includes original orthoimagery and AOI polygon inputs, intermediate processing products, manually labeled segment polygons, diagnostic reports, and final classified maps. Users can reproduce the entire workflow or use the provided intermediate datasets to explore individual tools without repeating all preceding processing steps.

Default tool settings were used unless otherwise noted below. Refer to the accompanying toolbox user manual for detailed instructions and parameter descriptions.

The classification represents an initial application of the toolbox rather than an optimized or independently validated map of vegetation at the site. The diagnostic and accuracy assessment reports illustrate how users can identify opportunities to improve classification results.

## 1. Original input data

| Dataset | Description |
|---|---|
| `Dodge4_00_orig_orthoimage.tif` | Original RGB orthomosaic. |
| `Dodge4_01_AOI_input_to_PP1` | Area of interest (AOI) polygon stored as a file geodatabase feature class. |

## 2. Preprocessing tools

### PP1 — Clip Imagery to AOI

The original orthomosaic was clipped to the area of interest. The output coordinate system and cell size parameters were left unspecified, allowing the tool to determine appropriate output settings automatically.

**Inputs:**

- Imagery: `Dodge4_00_orig_orthoimage.tif`
- AOI: `Dodge4_01_AOI_input_to_PP1`

**Output:**

- `Dodge4_02_PP1_output_raster` — Clipped and projected imagery (TIFF).

### PP2 — Calculate Band Indices

The greenness index (GI) was calculated from the clipped RGB imagery. Indices requiring additional spectral bands were not calculated.

**Input:**

- `Dodge4_02_PP1_output_raster`

**Output:**

- `Dodge4_03_PP2_output_GI` — Greenness index raster (TIFF).

### PP3 — Segment Imagery

The clipped imagery was segmented using the default band selection method and segmentation tuning parameters.

**Input:**

- `Dodge4_02_PP1_output_raster`

**Outputs:**

- `Dodge4_04_PP3_output_raster_segments` — Raster representation of the image segments.
- `Dodge4_05_PP3_output_polygon_segments` — Polygon representation of the image segments.

The provided polygon feature class also contains the map class labels and training/test assignments established during subsequent classification steps.

### PP4 — Calculate Texture Metrics

Segment-based texture metrics were calculated for the green spectral band (Band_2) of the clipped imagery. The optional texture raster was also generated to illustrate this output.

**Outputs:**

- `Dodge4_06_PP4_greenmetrics` — Table containing segment-level texture statistics for the green band.
- `Dodge4_07_PP4_output_raster_texture.tif` — Multiband raster representation of the calculated texture metrics.

### PP5 — Generate Segment Predictors

Spectral, band index, and texture information was combined into a single table of predictor variables for classification.

**Inputs:**

- Input rasters:
  - `Dodge4_02_PP1_output_raster`
  - `Dodge4_03_PP2_output_GI`
- Texture statistics table: `Dodge4_06_PP4_greenmetrics`

**Output:**

- `Dodge4_08_PP4_output_table` — Combined segment predictor table.

*Note: Despite the PP4 designation in its filename, this table is the output of PP5.*

## 3. Classification tools

### CL1 — Set Up Map Classes

Map classes were established for the segment polygon feature class (`Dodge4_05_PP3_output_polygon_segments`).

The following map classes were defined for the final classification:

- Grass
- Developed
- Woody vegetation
- Starry stonewort
- Barren
- Hornwort
- Fragrant water lily
- Arrowhead
- Buoy
- Shadow
- Muck

Starry stonewort was selected for the **Target map classes** parameter.

Following execution of CL1, representative segment polygons were manually assigned to map classes using visual interpretation of the imagery.

CL1 modifies the input feature class in place rather than generating a separate output feature class. The provided segment polygon dataset already includes these modifications and manually assigned labels.

### CL2 — Evaluate Class Separability

The labeled segment polygons and combined predictor table were used to evaluate pairwise class separability. The tool also established training and testing sample assignments using an approximately 80/20 split within each labeled class.

**Inputs:**

- Labeled segment polygons: `Dodge4_05_PP3_output_polygon_segments`
- Segment predictor table: `Dodge4_08_PP4_output_table`

All available predictor variables were retained except `Dodge4_02_PP1_output_raster_Band_4`, which represents the alpha band of the original imagery rather than a spectral measurement.

**Output:**

- `Dodge4_09_CL2_output_report.html` — Class separability assessment report.

The report includes pairwise separability scores, information on training sample availability, and recommendations for improving the classification. Some rare map classes have insufficient training samples to calculate separability scores.

### CL3 — Classification

The labeled segments and selected predictor variables were used to train a classification model and generate a classified map.

**Inputs:**

- Labeled segment polygons: `Dodge4_05_PP3_output_polygon_segments`
- Segment predictor table: `Dodge4_08_PP4_output_table`
- Segment raster: `Dodge4_04_PP3_output_raster_segments`

As in CL2, the alpha band predictor (`Dodge4_02_PP1_output_raster_Band_4`) was excluded from the predictor variables.

**Outputs:**

| Dataset | Description |
|---|---|
| `Dodge4_10_CL3_output_classified.tif` | Classified imagery. |
| `Dodge4_11_CL3_output_classification_results` | Segment-level classification results, including reference, predicted, and final map classes. |
| `Dodge4_12_CL3_output_variable_importance` | Table describing the relative importance of predictor variables in the classification model. |
| `Dodge4_13_CL3_output_classification_diagnostics.html` | Model diagnostics report, including model errors, variable importance, training data representativeness, and recommended actions. |

## 4. Postprocessing tools

### PO1 — Accuracy Assessment

Classification accuracy was assessed by comparing model predictions with manually assigned reference classes for the withheld testing segments.

**Input:**

- `Dodge4_11_CL3_output_classification_results`

**Output:**

- `Dodge4_14_PO1_accuracy_assessment.html` — Classification accuracy assessment report.

The report emphasizes detection of the target invasive species, starry stonewort, and includes both area-weighted and segment-count accuracy information. Supporting CSV outputs provide additional accuracy statistics and confusion matrices at full map class resolution.

### PO2 — Raster to Polygon

The classified raster was converted to vector polygons using the default tool settings.

**Input:**

- `Dodge4_10_CL3_output_classified.tif`

**Output:**

- `Dodge4_15_PO2_output_polygons` — Vector representation of the classified map.

### PO3 — Create Remap Table

A remap table was generated from the classified raster to support subsequent reclassification.

**Input:**

- `Dodge4_10_CL3_output_classified.tif`

**Outputs:**

- `Dodge4_16_PO3_output_remap` — Original remap table as generated by PO3.
- `Dodge4_17_PO3_output_remap_edited` — Copy of the remap table containing manually edited reclassification values.

Under normal circumstances, users can edit the original remap table directly. Both versions are provided here to illustrate the initial tool output and how the table can be modified before running PO4.

### PO4 — Reclassify

The classified raster was reclassified using the edited remap table to demonstrate how a detailed classification can be transformed into a map product tailored to a specific monitoring or management objective.

**Inputs:**

- Input raster: `Dodge4_10_CL3_output_classified.tif`
- Remap table: `Dodge4_17_PO3_output_remap_edited`
- Handling for classes not in remap table: Retain original class values (default)

**Output:**

- `Dodge4_18_PO4_output_reclassified.tif` — Reclassified map.

## 5. Using the worked example

The numbered dataset names indicate their approximate order of creation within the workflow.

To reproduce the example from the beginning, start with the original orthomosaic and AOI polygon and follow the processing sequence described above. Alternatively, use the supplied intermediate datasets as inputs to individual tools.

When experimenting with different training labels, predictor variables, segmentation settings, or reclassification schemes, create a working copy of the example data to preserve the original results.

The HTML reports can be opened directly in a web browser. Reviewing the CL2, CL3, and PO1 reports together provides an example of how class separability, model diagnostics, and withheld-sample accuracy can inform iterative classification refinement.
