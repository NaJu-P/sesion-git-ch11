import socket

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(('localhost', 5000))
servidor.listen(1)

print("[TCP] Servidor listo. Esperando conexión...")

conexion, direccion = servidor.accept()

print(f"[TCP] ¡Conexión establecida con {direccion}!")

datos = conexion.recv(1024).decode('utf-8')
print(f"[TCP] Mensaje recibido del cliente: '{datos}'")

conexion.sendall("Mensaje recibido correctamente por TCP".encode('utf-8'))
conexion.close()
servidor.close()
print("[TCP] Conexión cerrada")