
# Pixel Studio – Image Processing Tool

Pixel Studio is a simple image processing application developed using Python and Streamlit.

It allows users to upload images and perform common image processing operations through an easy-to-use web interface.

## Features

### 1. Image Upload
- Upload JPG, JPEG, PNG and WEBP images.
- Preview uploaded images.
- View image dimensions, format and file size.

### 2. Image Resize
- Change image width and height.
- Maintain the original aspect ratio.
- Preview resized images.
- Download resized images.

### 3. Image Crop
- Crop images using coordinate-based selection.
- Specify left, top, right and bottom positions.
- Preview cropped images.
- Download cropped images.

### 4. Image Compression
- Adjust image quality.
- Reduce image file size.
- Compare original and compressed file sizes.
- Download compressed images.

### 5. Image Conversion
- Convert images into JPEG, PNG and WEBP formats.
- Preview converted images.
- Download converted images.

## Technologies Used

- Python
- Streamlit
- Pillow (PIL)
- HTML and CSS (for interface styling)
- Unittest (for automated testing)

## Project Structure

```text
Image_Processing_Tool/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── image_processor.py
├── requirements.txt
├── README.md
│
├── tests/
│   └── test_image_processor.py
│
├── output/
│
└── venv/
```

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project folder

```bash
cd Image_Processing_Tool
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Run the Application

Start the Streamlit application using:

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## Run Automated Tests

Execute the following command:

```bash
python -m unittest discover -s tests -v
```

The tests verify:

- Image resizing
- Image cropping
- Image compression
- Image conversion
- Invalid input handling

## Limitations

- Image compression currently produces JPEG output.
- Image cropping uses coordinate-based selection.
- Supported conversion formats are JPEG, PNG and WEBP.
- Image processing is performed locally using Python libraries.

## Project Objective

The objective of Pixel Studio is to develop a beginner-friendly image processing application that demonstrates Python programming, image manipulation using Pillow, and web interface development using Streamlit.

---

**Developed using Python and Streamlit.**
