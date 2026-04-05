import sys
from pymodbus.client.sync import ModbusTcpClient
from pymodbus.payload import BinaryPayloadBuilder
from pymodbus.constants import Endian

if len(sys.argv) < 3:
    print("Uso: python client.py <endereco> <valor1> [valor2 ...]")
    sys.exit(1)

address = int(sys.argv[1])
values = [float(v) for v in sys.argv[2:]]

client = ModbusTcpClient("10.20.71.30", port=502)
client.connect()

builder = BinaryPayloadBuilder(byteorder=Endian.Big, wordorder=Endian.Big)

for v in values:
    builder.add_32bit_float(v)

payload = builder.to_registers()

result = client.write_registers(address, payload)

if not result.isError():
    print("Escrito com sucesso:", values)
else:
    print("Erro:", result)

client.close()
