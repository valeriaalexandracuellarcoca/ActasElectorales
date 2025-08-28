import cv2
import numpy as np
import os
import matplotlib.pyplot as plt

def preprocesar_imagen(ruta_imagen, visualizar=False):
    """
    Función para preprocesar las imágenes de actas electorales
    """
    # Cargar imagen
    imagen = cv2.imread(ruta_imagen)
    if imagen is None:
        print(f"Error: No se pudo cargar la imagen {ruta_imagen}")
        return None
    
    # 1. Redimensionar (estandarizar tamaño)
    alto_estandar = 1000
    relacion = alto_estandar / imagen.shape[0]
    ancho_estandar = int(imagen.shape[1] * relacion)
    imagen = cv2.resize(imagen, (ancho_estandar, alto_estandar))
    
    # 2. Convertir a escala de grises
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    
    # 3. Aplicar desenfoque gaussiano para reducir ruido
    desenfocada = cv2.GaussianBlur(gris, (5, 5), 0)
    
    # 4. Aplicar umbralización adaptativa
    # Esto ayuda con variaciones de iluminación
    umbral = cv2.adaptiveThreshold(desenfocada, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                  cv2.THRESH_BINARY, 11, 2)
    
    # 5. Operaciones morfológicas para limpiar la imagen
    kernel = np.ones((2, 2), np.uint8)
    umbral = cv2.morphologyEx(umbral, cv2.MORPH_CLOSE, kernel)
    umbral = cv2.morphologyEx(umbral, cv2.MORPH_OPEN, kernel)
    
    if visualizar:
        # Visualizar los pasos
        plt.figure(figsize=(20, 10))
        
        plt.subplot(2, 3, 1)
        plt.imshow(cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB))
        plt.title('Imagen Original')
        plt.axis('off')
        
        plt.subplot(2, 3, 2)
        plt.imshow(gris, cmap='gray')
        plt.title('Escala de Grises')
        plt.axis('off')
        
        plt.subplot(2, 3, 3)
        plt.imshow(desenfocada, cmap='gray')
        plt.title('Desenfoque Gaussiano')
        plt.axis('off')
        
        plt.subplot(2, 3, 4)
        plt.imshow(umbral, cmap='gray')
        plt.title('Umbralización Adaptativa')
        plt.axis('off')
        
        plt.tight_layout()
        plt.show()
    
    return umbral, imagen

def procesar_lote_imagenes(carpeta_entrada, carpeta_salida, visualizar=False):
    """
    Procesar todas las imágenes en una carpeta
    """
    if not os.path.exists(carpeta_salida):
        os.makedirs(carpeta_salida)
    
    archivos = [f for f in os.listdir(carpeta_entrada) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    
    for i, archivo in enumerate(archivos):
        print(f"Procesando {i+1}/{len(archivos)}: {archivo}")
        
        ruta_completa = os.path.join(carpeta_entrada, archivo)
        resultado, original = preprocesar_imagen(ruta_completa, visualizar and i == 0)
        
        if resultado is not None:
            # Guardar imagen preprocesada
            nombre_salida = os.path.splitext(archivo)[0] + '_preprocesada.png'
            ruta_salida = os.path.join(carpeta_salida, nombre_salida)
            cv2.imwrite(ruta_salida, resultado)

# Ejemplo de uso
if __name__ == "__main__":
    # Configurar estas rutas según tu estructura de carpetas
    carpeta_actas = "Actas"
    carpeta_preprocesadas = "Actas_preprocesadas"
    
    # Procesar todas las imágenes (visualizar solo la primera)
    procesar_lote_imagenes(carpeta_actas, carpeta_preprocesadas, visualizar=True)