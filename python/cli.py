import sys
from pymodbus.client.sync import ModbusTcpClient
from pymodbus.payload import BinaryPayloadBuilder, BinaryPayloadDecoder
from pymodbus.constants import Endian

IP = "10.20.71.30"
PORT = 502


def caput(address, values):
    client = ModbusTcpClient(IP, port=PORT)
    client.connect()

    builder = BinaryPayloadBuilder(byteorder=Endian.Big, wordorder=Endian.Big)

    for v in values:
        builder.add_32bit_float(float(v))

    payload = builder.to_registers()

    result = client.write_registers(address, payload)

    if not result.isError():
        print(f"✔ Escrito em {address}: {values}")
    else:
        print("Erro:", result)

    client.close()


def caget(address, count=1):
    client = ModbusTcpClient(IP, port=PORT)
    client.connect()

    result = client.read_holding_registers(address, count * 2)

    if result.isError():
        print("Erro:", result)
        client.close()
        return

    decoder = BinaryPayloadDecoder.fromRegisters(
        result.registers,
        byteorder=Endian.Big,
        wordorder=Endian.Big
    )

    values = []
    for _ in range(count):
        values.append(decoder.decode_32bit_float())

    print(f"✔ Lido de {address}: {values}")

    client.close()


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso:")
        print("  caput <addr> <valores...>")
        print("  caget <addr> [qtd]")
        sys.exit(1)

    cmd = sys.argv[1]
    addr = int(sys.argv[2])

    if cmd == "caput":
        values = sys.argv[3:]
        if not values:
            print("Erro: informe pelo menos um valor")
            sys.exit(1)
        caput(addr, values)

    elif cmd == "caget":
        count = int(sys.argv[3]) if len(sys.argv) > 3 else 1
        caget(addr, count)

    else:
        print("Comando inválido")
