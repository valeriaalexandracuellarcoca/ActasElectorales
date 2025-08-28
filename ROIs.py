import cv2

def mostrar_coordenadas(event, x, y, flags, param):
    """Muestra coordenadas cuando se mueve el mouse"""
    if event == cv2.EVENT_MOUSEMOVE:
        print(f"Coordenadas: X={x}, Y={y}")

# Cargar imagen
imagen = cv2.imread("D:/2-2025/IA2/ActasElectorales/Actas_preprocesadas/acta (91)_preprocesada.png")

# Crear ventana y configurar callback del mouse
cv2.namedWindow('Coordenadas')
cv2.setMouseCallback('Coordenadas', mostrar_coordenadas)

while True:
    cv2.imshow('Coordenadas', imagen)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):  # Presiona 'q' para salir
        break

cv2.destroyAllWindows()