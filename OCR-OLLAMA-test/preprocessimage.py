import pymupdf  # pymupdf
from PIL import Image
import io

pdf = pymupdf.open("ejtm-32-4-10813.pdf")
counter = 1

for page_num, page in enumerate(pdf, start=1):
    images = page.get_images(full=True)
    for img_index, img in enumerate(images, start=1):
        xref = img[0]
        base_img = pdf.extract_image(xref)
        image_data = base_img["image"]
        extension = base_img["ext"]

        # Load with PIL
        pil_img = Image.open(io.BytesIO(image_data))

        # Upscale by 2x
        upscaled = pil_img.resize(
            (pil_img.width * 4, pil_img.height * 4),
            Image.LANCZOS
        )

        upscaled.save(f"image_{page_num}_{img_index}.{extension}")
        counter += 1
