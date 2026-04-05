from pymodbus.server.sync import StartTcpServer
from pymodbus.datastore import ModbusSequentialDataBlock
from pymodbus.datastore import ModbusSlaveContext, ModbusServerContext


store = ModbusSlaveContext(
    hr=ModbusSequentialDataBlock(0, list(range(100)))
)

context = ModbusServerContext(slaves=store, single=True)

print("Servidor rodando - registradores 0 até 99")

StartTcpServer(context, address=("0.0.0.0", 5020))
