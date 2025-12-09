import cv2
import socket

# Configuración del socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_ip = "192.168.1.20"  # Cambia por la IP del servidor
server_port = 9999

# Capturar video de la cámara
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (320, 240))

    # Codificar imagen como JPEG
    _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 50])

    # Enviar por socket
    client_socket.sendto(buffer.tobytes(), (server_ip, server_port))

    cv2.imshow("Transmitiendo...", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
client_socket.close()
