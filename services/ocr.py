import easyocr
import numpy as np
from PIL import Image

reader = easyocr.Reader(['en'])


def extract_text(uploaded_file):

    image = Image.open(uploaded_file)

    image_array = np.array(image)

    result = reader.readtext(image_array, detail=0)

    return result