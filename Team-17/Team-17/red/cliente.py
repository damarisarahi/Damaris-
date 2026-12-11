import socket

HOST = input("Ingresa la IP del servidor: ").strip()
PORT = 5000

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


def recibir_mensaje(conexion):
    datos = b""

    while not datos.endswith(b"\n"):
        parte = conexion.recv(1)

        if not parte:
            raise ConnectionError("El servidor cerró la conexión.")

        datos += parte

    return datos.decode("utf-8").strip()


def enviar_mensaje(conexion, mensaje):
    conexion.sendall((mensaje + "\n").encode("utf-8"))


try:
    cliente.connect((HOST, PORT))

    mensaje = recibir_mensaje(cliente)

    print("================================")
    print("   TEAM 17 ARCADE SYSTEM")
    print("================================")
    print(mensaje)

    opciones = ["piedra", "papel", "tijera"]

    while True:
        jugada = input(
            "Elige piedra, papel o tijera: "
        ).lower().strip()

        if jugada in opciones:
            break

        print("Opción incorrecta. Intenta nuevamente.")

    enviar_mensaje(cliente, jugada)

    jugada_servidor = recibir_mensaje(cliente)
    resultado = recibir_mensaje(cliente)

    print("\n================================")
    print("El servidor eligió:", jugada_servidor)
    print("================================")
    print("RESULTADO:")
    print(resultado)
    print("================================")

except ConnectionRefusedError:
    print("No se pudo conectar al servidor.")

except TimeoutError:
    print("La conexión tardó demasiado.")

except Exception as error:
    print("Error:", error)

finally:
    cliente.close()
