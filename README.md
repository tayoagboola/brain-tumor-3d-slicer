# AI-Ready Brain Tumor Segmentation and 3D Model Creation Using 3D Slicer

This project demonstrates a beginner-friendly medical imaging workflow using **3D Slicer** to load brain MRI data, segment a tumor region, generate a 3D tumor model, and export AI-ready digital assets.

> **Note:** This project is for learning and portfolio demonstration only. It is not intended for clinical diagnosis or medical decision-making.

## Project Goal

The goal is to showcase hands-on experience with 3D Slicer and related medical-imaging workflows, including:

- Loading MRI/NIfTI or DICOM medical image data
- Viewing scans in axial, sagittal, and coronal planes
- Creating manual or semi-automated tumor segmentations
- Refining segmentation masks
- Generating a 3D model from a segmented tumor
- Exporting segmentation and model files for AI research workflows

## Tools Used

- 3D Slicer
- Segment Editor module
- NIfTI or DICOM MRI data
- Optional: Python for organizing exported files
- GitHub for project documentation

## Dataset

Recommended dataset options:

1. **BraTS 2020 Brain Tumor Segmentation Dataset**  
   Multi-modal MRI scans for brain tumor segmentation research.

2. **3D Slicer Sample Data**  
   Useful for quickly learning how to load medical images and practice segmentation.

For this portfolio project, use one anonymized public MRI case only. Do not upload private patient data.

## Folder Structure

```text
brain-tumor-3d-slicer/
├── README.md
├── docs/
│   └── workflow.md
├── screenshots/
│   └── add-your-screenshots-here.txt
├── assets/
│   └── dataset-notes.md
├── models/
│   └── exported-3d-models-go-here.txt
├── segmentations/
│   └── exported-segmentations-go-here.txt
└── scripts/
    └── organize_outputs.py
```

## Workflow Summary

1. Open 3D Slicer.
2. Load the MRI scan volume.
3. Open the **Segment Editor** module.
4. Create a segment named `Tumor`.
5. Use tools such as **Paint**, **Threshold**, **Grow from Seeds**, **Erase**, **Smoothing**, and **Islands**.
6. Review the segmentation in axial, sagittal, and coronal views.
7. Generate a 3D visualization.
8. Export the segmentation as `.nii.gz` or `.nrrd`.
9. Export the 3D tumor model as `.stl` or `.obj`.
10. Add screenshots and documentation to this repository.

## Expected Outputs

- `segmentations/tumor_segmentation.nii.gz`
- `models/tumor_model.stl`
- Screenshots of:
  - Original MRI view
  - Tumor segmentation overlay
  - 3D tumor model
  - Exported segmentation/model files

## Portfolio Summary

I created a practical 3D medical imaging workflow using 3D Slicer. I imported anonymized brain MRI data, segmented a tumor region, refined the segmentation, generated a 3D tumor model, and exported digital assets suitable for medical AI research and annotation workflows.

## Skills Demonstrated

- 3D Slicer navigation
- Medical image visualization
- Brain MRI interpretation at a basic technical level
- Tumor segmentation workflow
- 3D model generation
- AI-ready asset preparation
- Technical documentation

## Disclaimer

This project is for educational and portfolio purposes only. It is not medical advice and should not be used for diagnosis, treatment planning, or clinical decision-making.
