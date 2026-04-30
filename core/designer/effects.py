import numpy as np
from PIL import Image


def apply_grain(img: Image.Image, intensity: int = 25) -> Image.Image:
    arr = np.array(img, dtype=np.int16)
    noise = np.random.randint(-intensity, intensity + 1, arr.shape, dtype=np.int16)
    arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
    return Image.fromarray(arr)
