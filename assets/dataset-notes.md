# Dataset Notes

Use only public anonymized medical imaging data.

Recommended options:

## Option A: BraTS Brain Tumor Dataset

The BraTS dataset contains multimodal brain MRI scans used for tumor segmentation research.

Suggested case structure after download:

```text
data/
└── BraTS20_Training_001/
    ├── *_flair.nii.gz
    ├── *_t1.nii.gz
    ├── *_t1ce.nii.gz
    ├── *_t2.nii.gz
    └── *_seg.nii.gz
```

For a beginner project, load the `t1ce` or `flair` image first because tumor boundaries may be easier to see.

## Option B: 3D Slicer Sample Data

Use 3D Slicer's built-in sample data if you want to practice before using a larger dataset.

## Privacy Rule

Never upload real patient data, names, dates of birth, medical record numbers, or private DICOM metadata to GitHub.
