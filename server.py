import cv2
import socket
import numpy as np

# Configuración del socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(("0.0.0.0", 9999))

print("Servidor listo, esperando video...")

while True:
    # Recibir datos
    packet, _ = server_socket.recvfrom(65536)
    frame = np.frombuffer(packet, dtype=np.uint8)

    # Decodificar imagen
    frame = cv2.imdecode(frame, cv2.IMREAD_COLOR)

    if frame is not None:
        cv2.imshow("Video recibido", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
server_socket.close()
