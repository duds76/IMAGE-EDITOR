from PIL import Image, ImageOps

def apply_grayscale(image):
    return ImageOps.grayscale(image)

def apply_sepia(image):
    sepia = ImageOps.colorize(ImageOps.grayscale(image), '#704214', '#C0A080')
    return sepia

def apply_negative(image):
    return ImageOps.invert(image.convert("RGB"))