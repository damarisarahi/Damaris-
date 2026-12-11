import socket
from game_logic import ganador

HOST = "0.0.0.0"
PORT = 5000


def recibir_mensaje(conexion):
    datos = b""

    while not datos.endswith(b"\n"):
        parte = conexion.recv(1)

        if not parte:
            raise ConnectionError("El cliente se desconectó.")

        datos += parte

    return datos.decode("utf-8").strip()


def enviar_mensaje(conexion, mensaje):
    conexion.sendall((mensaje + "\n").encode("utf-8"))


server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

try:
    server.bind((HOST, PORT))
    server.listen(1)

    print("================================")
    print("      TEAM 17 ARCADE SYSTEM")
    print("================================")
    print("Servidor iniciado correctamente.")
    print("Esperando al Jugador 2...")

    cliente, direccion = server.accept()

    with cliente:
        print("Jugador 2 conectado:", direccion)

        enviar_mensaje(
            cliente,
            "Conectado al servidor. ¡Elige tu jugada!"
        )

        opciones = ["piedra", "papel", "tijera"]

        while True:
            jugada1 = input(
                "\nJugador 1, elige piedra, papel o tijera: "
            ).lower().strip()

            if jugada1 in opciones:
                break

            print("Opción incorrecta. Intenta nuevamente.")

        enviar_mensaje(cliente, jugada1)

        jugada2 = recibir_mensaje(cliente)

        print("\nJugador 1:", jugada1)
        print("Jugador 2:", jugada2)

        resultado = ganador(jugada1, jugada2)

        enviar_mensaje(cliente, str(resultado))

        print("\n================================")
        print("RESULTADO:", resultado)
        print("================================")

except OSError as error:
    print("Error al iniciar el servidor:", error)

except Exception as error:
    print("Error:", error)

finally:
    server.close()
    print("Servidor cerrado.")
