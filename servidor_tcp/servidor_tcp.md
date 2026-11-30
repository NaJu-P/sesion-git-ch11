import socket

# 1. Crear socket TCP (AF_INET = IPv4, SOCK_STREAM = TCP)
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(('localhost', 5000))
servidor.listen(1) # Espera a 1 cliente

print("[TCP] Servidor listo. Esperando conexión...")

# 2. Aceptar la conexión (Aquí ocurre el Handshake de 3 vías de TCP)
conexion, direccion = servidor.accept()
print(f"[TCP] ¡Conexión establecida con {direccion}!")

# 3. Recibir datos
datos = conexion.recv(1024).decode('utf-8')
print(f"[TCP] Mensaje recibido del cliente: '{datos}'")

# 4. Responder y cerrar canal
conexion.sendall("Mensaje recibido correctamente por TCP".encode('utf-8'))
conexion.close()
servidor.close()
print("[TCP] Conexión cerrada.")


import socket

# 1. Crear socket UDP (AF_INET = IPv4, SOCK_DGRAM = UDP)
servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor.bind(('localhost', 5001))

print("[UDP] Servidor listo. Escuchando datagramas en el puerto 5001...")

# 2. Recibir datagrama (Recibe los datos Y la dirección del remitente al mismo tiempo)
datos, direccion = servidor.recvfrom(1024)
print(f"[UDP] Datagrama recibido desde {direccion}: '{datos.decode('utf-8')}'")

# 3. Responder directamente a esa dirección
servidor.sendto("Datagrama UDP recibido".encode('utf-8'), direccion)
servidor.close()