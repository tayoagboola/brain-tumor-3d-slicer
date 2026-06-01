# 3D Slicer Brain Tumor Segmentation Workflow

## 1. Install 3D Slicer

Download and install 3D Slicer from the official website.

## 2. Download a Public MRI Dataset

Use a public anonymized MRI dataset such as BraTS or 3D Slicer sample data.

Do not use or upload private patient data.

## 3. Load the MRI Volume

In 3D Slicer:

1. Open 3D Slicer.
2. Click **Add Data**.
3. Select the MRI file, usually `.nii`, `.nii.gz`, `.nrrd`, or DICOM folder.
4. Click **OK**.
5. Confirm that the scan appears in the red, yellow, and green slice views.

## 4. Create a Tumor Segment

1. Go to **Segment Editor**.
2. Click **Add** to create a new segment.
3. Rename the segment to `Tumor`.
4. Choose a visible color for the segment.

## 5. Segment the Tumor

Use one or more tools:

- **Paint**: manually mark tumor areas slice by slice.
- **Erase**: remove incorrect labels.
- **Threshold**: select intensity ranges if tumor is visually distinct.
- **Grow from Seeds**: create semi-automated segmentation using foreground/background seeds.
- **Smoothing**: clean rough borders.
- **Islands**: remove small disconnected regions.

## 6. Review the Segmentation

Check the tumor mask in all three views:

- Axial
- Sagittal
- Coronal

Make sure the segmentation follows the visible tumor boundary as closely as possible.

## 7. Generate a 3D Model

1. Ensure the segment is visible.
2. Enable 3D visibility in Segment Editor.
3. Adjust smoothing if the model looks rough.
4. Take a screenshot of the 3D view.

## 8. Export Files

Recommended exports:

- Segmentation mask: `.nii.gz` or `.nrrd`
- 3D model: `.stl` or `.obj`
- Slicer scene: `.mrml`

Suggested names:

```text
segmentations/tumor_segmentation.nii.gz
models/tumor_model.stl
```

## 9. Add Screenshots

Add screenshots to the `screenshots/` folder:

```text
screenshots/01-original-mri.png
screenshots/02-tumor-segmentation-overlay.png
screenshots/03-3d-tumor-model.png
screenshots/04-exported-files.png
```

## 10. Write a Short Result Summary

Example:

> This project demonstrates a complete 3D Slicer workflow for brain MRI tumor segmentation. I loaded an anonymized MRI scan, created a tumor segmentation, refined the mask, visualized it in 3D, and exported the final segmentation/model files for AI-ready asset preparation.
