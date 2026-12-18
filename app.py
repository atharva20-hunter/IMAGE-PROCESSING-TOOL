
import streamlit as st
from PIL import Image, UnidentifiedImageError
from io import BytesIO

from image_processor import (
    resize_image,
    crop_image,
    compress_image,
    convert_image
)


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Pixel Studio | Image Processing Tool",
    page_icon="🖼️",
    layout="wide"
)


# ---------------------------------
# CUSTOM STYLING
# ---------------------------------

st.markdown("""
<style>

.stApp {
    background: #F8FAFC;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

.main-title {
    font-size: 40px;
    font-weight: 800;
    color: #3730A3;
    letter-spacing: -1px;
}

.subtitle {
    font-size: 16px;
    color: #64748B;
    margin-top: 6px;
}

h2, h3 {
    color: #1E293B;
    font-weight: 700;
}

.feature-card {
    background: #FFFFFF;
    padding: 26px;
    border-radius: 15px;
    min-height: 155px;
    margin-bottom: 18px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 10px rgba(15, 23, 42, 0.04);
}

.feature-card h3 {
    color: #3730A3;
    font-size: 20px;
    margin-bottom: 12px;
}

.feature-card p {
    color: #64748B;
    font-size: 14px;
    line-height: 1.7;
}

[data-testid="stFileUploader"] {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 14px;
    padding: 12px;
}

[data-testid="stFileUploader"] section {
    background: #F8FAFC;
    border: 1px dashed #A5B4FC;
    border-radius: 10px;
}

.stButton > button {
    background: #4F46E5;
    color: #FFFFFF;
    border: none;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #3730A3;
    color: #FFFFFF;
    border: none;
}

.stDownloadButton > button {
    background: #0F766E;
    color: #FFFFFF;
    border-radius: 9px;
    border: none;
    font-weight: 600;
}

.stDownloadButton > button:hover {
    background: #115E59;
    color: #FFFFFF;
}

section[data-testid="stSidebar"] {
    background: #EEF2FF;
    border-right: 1px solid #E0E7FF;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 16px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
}

.stNumberInput input {
    border-radius: 8px;
}

hr {
    border-color: #E2E8F0;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# APPLICATION HEADER
# ---------------------------------

st.markdown(
    '<div class="main-title">🖼️ Pixel Studio</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your all-in-one image processing workspace</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------------------------
# SIDEBAR NAVIGATION
# ---------------------------------

st.sidebar.title("🖼️ Pixel Studio")
st.sidebar.caption("IMAGE PROCESSING TOOL")

operation = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Resize Image",
        "Crop Image",
        "Compress Image",
        "Convert Image"
    ]
)

st.sidebar.divider()

st.sidebar.caption(
    "Process your images easily with Python."
)


# ---------------------------------
# IMAGE UPLOAD
# ---------------------------------

st.subheader("Upload Your Image")

uploaded_file = st.file_uploader(
    "Choose an image to get started",
    type=["jpg", "jpeg", "png", "webp"],
    help="Supported formats: JPG, JPEG, PNG and WEBP"
)

image = None

if uploaded_file is not None:

    try:
        image = Image.open(uploaded_file)
        image.load()

        image_width, image_height = image.size
        image_format = image.format
        file_size = len(uploaded_file.getvalue())

        st.success("Image uploaded successfully!")

        st.write("### Image Information")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Width", f"{image_width} px")

        with col2:
            st.metric("Height", f"{image_height} px")

        with col3:
            st.metric("File Size", f"{file_size / 1024:.2f} KB")

        st.write(f"**File Name:** {uploaded_file.name}")
        st.write(f"**Image Format:** {image_format}")

        st.write("### Original Image Preview")

        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True
        )

    except (UnidentifiedImageError, OSError, ValueError):
        image = None
        st.error("Invalid or corrupted image. Please upload another image.")


# ---------------------------------
# HOME PAGE
# ---------------------------------

if operation == "Home":

    st.markdown("""
<div style="background:linear-gradient(120deg,#3730A3,#6366F1);padding:32px;border-radius:16px;margin-bottom:28px;">
<p style="font-size:13px;letter-spacing:2px;font-weight:600;color:#C7D2FE;">WELCOME TO PIXEL STUDIO</p>
<h1 style="color:white;font-size:32px;margin:8px 0;">Make every image better.</h1>
<p style="color:#E0E7FF;font-size:15px;margin-bottom:0;">Resize, crop, compress and convert your images using simple processing tools.</p>
</div>
""", unsafe_allow_html=True)

    st.subheader("Your Image Tools")

    st.caption(
        "Choose a tool from the sidebar to start processing your image."
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:

        st.markdown("""
<div class="feature-card">
<h3>📐 Resize Image</h3>
<p>Change image dimensions according to your needs. Maintain the original aspect ratio or set custom dimensions.</p>
<span style="color:#6366F1;font-size:12px;font-weight:600;">IMAGE DIMENSIONS</span>
</div>
""", unsafe_allow_html=True)

        st.markdown("""
<div class="feature-card">
<h3>✂️ Crop Image</h3>
<p>Remove unwanted portions of an image using simple coordinate-based cropping.</p>
<span style="color:#6366F1;font-size:12px;font-weight:600;">IMAGE EDITING</span>
</div>
""", unsafe_allow_html=True)

    with col2:

        st.markdown("""
<div class="feature-card">
<h3>📦 Compress Image</h3>
<p>Reduce image file size by adjusting image quality while keeping the original dimensions.</p>
<span style="color:#6366F1;font-size:12px;font-weight:600;">FILE OPTIMIZATION</span>
</div>
""", unsafe_allow_html=True)

        st.markdown("""
<div class="feature-card">
<h3>🔄 Convert Image</h3>
<p>Convert images between JPEG, PNG and WEBP formats with a downloadable result.</p>
<span style="color:#6366F1;font-size:12px;font-weight:600;">FILE FORMATS</span>
</div>
""", unsafe_allow_html=True)

    st.divider()

    st.caption("PIXEL STUDIO | Simple. Clean. Effective.")


# ---------------------------------
# RESIZE IMAGE
# ---------------------------------

elif operation == "Resize Image":

    st.subheader("📐 Resize Image")

    if image is not None:

        original_width, original_height = image.size

        st.write("### Resize Settings")

        width = st.number_input(
            "New Width (pixels)",
            min_value=1,
            max_value=10000,
            value=original_width,
            step=1
        )

        height = st.number_input(
            "New Height (pixels)",
            min_value=1,
            max_value=10000,
            value=original_height,
            step=1
        )

        maintain_ratio = st.checkbox(
            "Maintain original aspect ratio",
            value=True
        )

        if maintain_ratio:

            calculated_height = round(
                width * original_height / original_width
            )

            st.info(
                f"Calculated height: {calculated_height} pixels. "
                "The entered height will be ignored."
            )

        if st.button("Resize Image", type="primary"):

            try:

                resized_image = resize_image(
                    image,
                    int(width),
                    int(height),
                    maintain_ratio
                )

                st.success("Image resized successfully!")

                col1, col2 = st.columns(2)

                with col1:
                    st.image(
                        image,
                        caption="Original Image",
                        use_container_width=True
                    )

                with col2:
                    st.image(
                        resized_image,
                        caption="Resized Image",
                        use_container_width=True
                    )

                st.write(
                    f"**New Dimensions:** "
                    f"{resized_image.width} × {resized_image.height} pixels"
                )

                output = BytesIO()

                output_format = image.format or "PNG"

                if output_format == "JPEG" and resized_image.mode not in ("RGB", "L"):
                    resized_image = resized_image.convert("RGB")

                resized_image.save(
                    output,
                    format=output_format,
                    quality=95
                )

                output.seek(0)

                original_name = uploaded_file.name.rsplit(".", 1)[0]

                st.download_button(
                    label="Download Resized Image",
                    data=output.getvalue(),
                    file_name=f"{original_name}_resized.{output_format.lower()}",
                    mime=f"image/{output_format.lower()}"
                )

            except (ValueError, OSError) as error:
                st.error(f"Unable to resize image: {error}")

    else:
        st.info("Please upload an image first to use the resize tool.")


# ---------------------------------
# CROP IMAGE
# ---------------------------------

elif operation == "Crop Image":

    st.subheader("✂️ Crop Image")

    st.write(
        "Select the coordinates to remove unwanted portions of your image."
    )

    if image is not None:

        image_width, image_height = image.size

        st.write("### Crop Settings")

        col1, col2 = st.columns(2)

        with col1:

            left = st.number_input(
                "Left Position",
                min_value=0,
                max_value=image_width - 1,
                value=0
            )

            top = st.number_input(
                "Top Position",
                min_value=0,
                max_value=image_height - 1,
                value=0
            )

        with col2:

            right = st.number_input(
                "Right Position",
                min_value=1,
                max_value=image_width,
                value=image_width
            )

            bottom = st.number_input(
                "Bottom Position",
                min_value=1,
                max_value=image_height,
                value=image_height
            )

        st.caption(
            f"Original image dimensions: "
            f"{image_width} × {image_height} pixels"
        )

        if st.button("Crop Image", type="primary"):

            try:

                cropped_image = crop_image(
                    image,
                    int(left),
                    int(top),
                    int(right),
                    int(bottom)
                )

                st.success("Image cropped successfully!")

                col1, col2 = st.columns(2)

                with col1:
                    st.image(
                        image,
                        caption="Original Image",
                        use_container_width=True
                    )

                with col2:
                    st.image(
                        cropped_image,
                        caption="Cropped Image",
                        use_container_width=True
                    )

                st.write(
                    f"**Cropped Dimensions:** "
                    f"{cropped_image.width} × {cropped_image.height} pixels"
                )

                output = BytesIO()

                output_format = image.format or "PNG"

                if output_format == "JPEG" and cropped_image.mode not in ("RGB", "L"):
                    cropped_image = cropped_image.convert("RGB")

                cropped_image.save(
                    output,
                    format=output_format,
                    quality=95
                )

                output.seek(0)

                original_name = uploaded_file.name.rsplit(".", 1)[0]

                st.download_button(
                    label="Download Cropped Image",
                    data=output.getvalue(),
                    file_name=f"{original_name}_cropped.{output_format.lower()}",
                    mime=f"image/{output_format.lower()}"
                )

            except (ValueError, OSError) as error:
                st.error(f"Unable to crop image: {error}")

    else:
        st.info("Please upload an image first to use the crop tool.")


# ---------------------------------
# COMPRESS IMAGE
# ---------------------------------

elif operation == "Compress Image":

    st.subheader("📦 Compress Image")

    st.write(
        "Reduce the file size of your image by adjusting its quality."
    )

    if image is not None:

        st.write("### Compression Settings")

        quality = st.slider(
            "Image Quality",
            min_value=10,
            max_value=95,
            value=70,
            step=5,
            help="Lower quality generally produces a smaller file."
        )

        st.info(
            "Higher quality preserves more image detail. "
            "Lower quality generally reduces file size."
        )

        if st.button("Compress Image", type="primary"):

            try:

                compressed_data = compress_image(
                    image,
                    quality
                )

                original_size = len(uploaded_file.getvalue())
                compressed_size = len(compressed_data)

                compressed_image = Image.open(
                    BytesIO(compressed_data)
                )

                st.success("Image compressed successfully!")

                col1, col2 = st.columns(2)

                with col1:
                    st.image(
                        image,
                        caption="Original Image",
                        use_container_width=True
                    )

                with col2:
                    st.image(
                        compressed_image,
                        caption="Compressed Image",
                        use_container_width=True
                    )

                st.write("### Compression Results")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Original Size",
                        f"{original_size / 1024:.2f} KB"
                    )

                with col2:
                    st.metric(
                        "Compressed Size",
                        f"{compressed_size / 1024:.2f} KB"
                    )

                with col3:

                    reduction = (
                        (original_size - compressed_size)
                        / original_size
                    ) * 100

                    st.metric(
                        "Size Reduction",
                        f"{reduction:.2f}%"
                    )

                original_name = uploaded_file.name.rsplit(".", 1)[0]

                st.download_button(
                    label="Download Compressed Image",
                    data=compressed_data,
                    file_name=f"{original_name}_compressed.jpg",
                    mime="image/jpeg"
                )

            except (ValueError, OSError) as error:
                st.error(f"Unable to compress image: {error}")

    else:
        st.info("Please upload an image first to use the compression tool.")


# ---------------------------------
# CONVERT IMAGE
# ---------------------------------

elif operation == "Convert Image":

    st.subheader("🔄 Convert Image")

    st.write(
        "Convert your image into another supported file format."
    )

    if image is not None:

        st.write("### Conversion Settings")

        output_format = st.selectbox(
            "Select Output Format",
            ["JPEG", "PNG", "WEBP"]
        )

        st.info(
            f"Original format: {image.format}. "
            f"Selected format: {output_format}"
        )

        if st.button("Convert Image", type="primary"):

            try:

                converted_data = convert_image(
                    image,
                    output_format
                )

                converted_image = Image.open(
                    BytesIO(converted_data)
                )

                st.success("Image converted successfully!")

                col1, col2 = st.columns(2)

                with col1:
                    st.image(
                        image,
                        caption="Original Image",
                        use_container_width=True
                    )

                with col2:
                    st.image(
                        converted_image,
                        caption=f"Converted Image ({output_format})",
                        use_container_width=True
                    )

                st.write(
                    f"**Converted Dimensions:** "
                    f"{converted_image.width} × {converted_image.height} pixels"
                )

                st.write(
                    f"**Converted File Size:** "
                    f"{len(converted_data) / 1024:.2f} KB"
                )

                original_name = uploaded_file.name.rsplit(".", 1)[0]

                extension = output_format.lower()

                mime_types = {
                    "JPEG": "image/jpeg",
                    "PNG": "image/png",
                    "WEBP": "image/webp"
                }

                st.download_button(
                    label="Download Converted Image",
                    data=converted_data,
                    file_name=f"{original_name}_converted.{extension}",
                    mime=mime_types[output_format]
                )

            except (ValueError, OSError) as error:
                st.error(f"Unable to convert image: {error}")

    else:
        st.info("Please upload an image first to use the conversion tool.")
