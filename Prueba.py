import numpy as np
from PIL import Image, ImageOps

def create_tif_with_frames():
    # Dimensiones de la imagen
    width, height = 512, 512

    # Crear el primer frame (escala de grises, 32 bits)
    frame1 = np.zeros((height, width), dtype=np.float32)
    square_size = 50  # Tamaño del lado del cuadrado
    x1, y1 = 75, 75  # Coordenadas iniciales del cuadrado
    frame1[y1:y1 + square_size, x1:x1 + square_size] = 1.0  # Color blanco en escala de grises

    # Crear el segundo frame (cuadrado expandido y trasladado)
    frame2 = np.zeros((height, width), dtype=np.float32)
    new_square_size = square_size * 1.5
    x2, y2 = x1 + 10, y1  # Trasladado 5 píxeles a la derecha
    frame2[y2:y2 + new_square_size, x2:x2 + new_square_size] = 1.0  # Color blanco en escala de grises

    # Crear el tercer frame (rotado, trasladado y reducido)
    frame3 = np.zeros((height, width), dtype=np.float32)
    reduced_square_size = square_size // 2
    x3, y3 = x2 + 20, y2 + 20  # Traslación de 20 píxeles en x y y
    temp_frame = np.zeros((height, width), dtype=np.float32)
    temp_frame[y3:y3 + new_square_size, x3:x3 + new_square_size] = 1.0  # Cuadrado expandido

    # Rotar 45 grados
    temp_image = Image.fromarray(temp_frame)
    rotated_image = temp_image.rotate(45, resample=Image.BICUBIC, fillcolor=0)

    # Reducir tamaño y trasladar hacia abajo
    reduced_image = rotated_image.resize((width, height), resample=Image.BICUBIC)
    reduced_frame = np.array(reduced_image, dtype=np.float32)
    final_y_offset = 20
    frame3[final_y_offset:, :] = reduced_frame[:-final_y_offset, :]  # Trasladar 20 píxeles hacia abajo

    # Convertir los frames a imágenes PIL
    image1 = Image.fromarray(frame1)
    image2 = Image.fromarray(frame2)
    image3 = Image.fromarray(frame3)     

    # Guardar como archivo TIFF con múltiples frames compatible con ImageJ
    image1.save("output.tif", save_all=True, append_images=[image2, image3], compression="none")

# Ejecutar la función
create_tif_with_frames()
