import socket

servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor.bind(('localhost', 5001))

print("[UDP] Servidor listo. Escuchando datagramas en el puerto 5001")

datos, direccion = servidor.recvfrom(1024)
print(f"[UDP] Datagrama recibido desde {direccion}: '{datos.decode('utf-8')}'")

servidor.sendto("Datagrama UDP recibido".encode('utf-8'), direccion)
servidor.close()