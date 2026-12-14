# UAS Monitoring - AIS Image Classification Toolbox
An ArcGIS Pro toolbox for detecting and mapping aquatic invasive species using high-resolution UAS imagery, including tools for image preprocessing, object-based image classification, and accuracy assessment. Developed by the Great Lakes Commission (GLC).

###Development status: Beta release (December 2026)
This version is being made available to project partners and invited testers for evaluation and feedback prior to public release. Tools, documentation, and recommended workflows may be revised in response to beta testing.

## About the Project
Unmanned aerial systems (UAS), or drones, offer opportunities to monitor aquatic invasive plants more quickly, safely and over larger areas, including in areas that are difficult to access on foot or by boat. However, the technical expertise and specialized software often required to analyze UAS imagery can present barriers to their effective use by natural resource managers.

This toolbox was developed as part of a 2024-2026 regional collaborative project, *Establishing knowledge gaps, best practices, and standard tools for invasive plant monitoring via UAS*. The project aims to improve understanding of the capabilities and limitations of UAS for AIS surveillance, develop best practices for imagery collection and analysis, and provide accessible tools for generating classified maps of vegetation cover.

The toolbox is intended to reduce the learning curve associated with image classification by providing a structured workflow, step-by-step documentation, and recommended parameter values where appropriate.

## Toolbox Overview
The toolbox implements a supervised, object-based image classification workflow in which imagery is divided into segments with similar image characteristics. User-provided training data are used to develop a Random Forest model and assign segments to vegetation or other land cover classes.

The toolbox supports both RGB and multispectral orthomosaic imagery and includes tools for:

* Preprocessing: Preparing imagery, calculating spectral indices, performing image segmentation, calculating texture metrics, and generating segment-level classification predictors.

* Classification: Defining training classes, evaluating class separability, and performing supervised image classification.

* Post-processing: Evaluating classification accuracy using independent test data.

Although developed primarily for aquatic invasive plant monitoring, the workflow may also be useful for other applications involving classification of high-resolution UAS imagery.

## Getting Started
The accompanying user manual provides software requirements, installation instructions, guidance on preparing input data, detailed descriptions of individual tools and their parameters, and recommendations for implementing the classification workflow.

Users are encouraged to review the manual before running the tools for the first time.

##Repository contents

* **toolbox/** — ArcGIS Pro toolbox and supporting files.

* **documentation/** — Toolbox user manual.

* **sample_data/** — Sample imagery, reference training data, and example outputs for exploring and testing the toolbox.

In the sample_data folder there are three sample images included to be used for beta testing with the toolbox. 
#### 1) Cuyahoga River - Ironhorse Saloon, OH - 8/30/2024
  - Imagery Type: RGB
  - Band Order: 1- Red, 2- Green, 3- Blue, 4- Alpha band
  - Target Species: Carolina Fanwort
  - Spatial Resolution:
#### 3) Dodge #4 Park, MI - 9-/12/2024
  - Imagery Type: RGB
  - Band Order: 1- Red, 2- Green, 3- Blue, 4- Alpha band
  - Target Species: Starry Stonewort
  - Spatial Resolution:
#### 4) Pam & Tommy's Small Pond, OH 2/29/2024
  - Imagery Type: Multispectral (MS)
  - Band Order: 1- Red, 2- Green, 3- Red-edge, 4- Near-infrared
  - Target Species: Yellow Floating Heart
  - Spatial Resolution:

## Dependencies

* To ensure the toolbox runs smoothly make sure you are running all tools on the most up to date version of ArcGIS Pro 3.8.1.

## Toolbox Installation and Manual

* Follow the toolbox manual included in the folder for instructions on how to download and install the toolbox to your ArcGIS Pro project. Information on all the tools is included in the manual and steps are outlined to walk users through each step of the process.

```
