from PIL import Image, ImageEnhance, ImageOps, ImageFilter

img = Image.open("REPLACE ME") # Replace the path with your image path (ex IMG_4139.png)

enhancer = ImageEnhance.Contrast(img)
factor = 1.25

img_contrasted = enhancer.enhance(factor)
bw_img = img_contrasted.convert('1')
inverted_img = ImageOps.invert(bw_img)
denoised_img = inverted_img.filter(ImageFilter.MedianFilter(size=1))

denoised_img.save('edited.png') # The path can be changed