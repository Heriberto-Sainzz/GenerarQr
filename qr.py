import qrcode
img = qrcode.make("hola")
type(img)
img.save("some_file.png")