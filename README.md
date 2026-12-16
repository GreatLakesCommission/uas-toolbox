# UAS Monitoring - AIS Image Classification Toolbox
An ArcGIS Pro toolbox for detecting and mapping aquatic invasive species using high-resolution UAS imagery, including tools for image preprocessing, object-based image classification, and accuracy assessment. Developed by the Great Lakes Commission (GLC).

### Development status: Beta release (December 2026)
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

### 1. Download the toolbox and user manual

- [**Download the toolbox (ZIP)**](https://github.com/GreatLakesCommission/uas-toolbox/releases/download/v0.1.0-beta.1/toolbox_beta_release.zip)
- [**Download the user manual (PDF)**](https://github.com/GreatLakesCommission/uas-toolbox/releases/download/v0.1.0-beta.1/Toolbox_Manual.pdf)

No GitHub account is required to download these files.

### 2. Install the toolbox

The toolbox requires ArcGIS Pro and additional Python packages. Follow the software requirements and installation instructions in the user manual before attempting to run the tools.

Extract the downloaded ZIP file to a local folder, keeping the toolbox and its supporting files together. We recommend working from a local drive rather than a cloud-synchronized folder such as OneDrive or SharePoint.

### 3. Explore the sample data and worked example

We recommend starting with the Dodge #4 Park RGB imagery and accompanying worked example, which provides intermediate and final outputs for the classification workflow.

- [Download Dodge #4 Park sample data](https://github.com/GreatLakesCommission/uas-toolbox/releases/download/v0.1.0-beta.1/dodge4_rgb.zip)
- [Download Dodge #4 Park worked example outputs](https://github.com/GreatLakesCommission/uas-toolbox/releases/download/v0.1.0-beta.1/dodge4_worked_examples.zip)
- [Explore all sample datasets and associated metadata](sample_data/README.md)

Users are also encouraged to test the toolbox with their own UAS imagery.

All downloads are available on the [beta release page](https://github.com/GreatLakesCommission/uas-toolbox/releases/tag/v0.1.0-beta.1).

## Repository contents

* **toolbox/** — ArcGIS Pro toolbox and supporting files.

* **documentation/** — Toolbox user manual.

* **sample_data/** — Sample imagery, reference training data, and example outputs for exploring and testing the toolbox.

## Sample data
Three sample datasets collected for this project by the Michigan Tech Research Institute (MTRI) are provided to support beta testing, including two RGB datasets and one multispectral dataset. One dataset includes a complete set of example intermediate and final outputs to illustrate the classification workflow. The additional datasets provide opportunities to practice applying the workflow to different imagery and site conditions.

See the sample data README for dataset descriptions, imagery characteristics, and attribution information.

## Beta testing and feedback
We welcome feedback on all aspects of the toolbox, including:
* Software compatibility and installation
* Tool functionality, errors, and processing performance
* Clarity of tool parameters and appropriateness of default values
* Usability of the overall classification workflow
* Quality and interpretability of classification outputs
* Clarity and completeness of the user manual
* Performance with imagery from different sensors, sites, and vegetation types.

When reporting an issue, please include the ArcGIS Pro version, tool name, relevant input data characteristics and parameter settings, and any associated error messages, where applicable.

Feedback may be provided directly to the GLC project team.

## Acknowledgments
This toolbox was developed by the Great Lakes Commission with input from the project's steering committee and technical working group. Sample UAS imagery and associated reference training data were provided by the Michigan Tech Research Institute.

This project is supported by funding from the U.S. Fish and Wildlife Service through the Great Lakes Restoration Initiative's Aquatic Invasive Species Interjurisdictional Grants program.
```
