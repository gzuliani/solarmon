#!/usr/bin/env python3

from pymodbus.client import ModbusSerialClient

PORT = "/dev/ttyUSB_RS485"
UNIT = 1
REGISTER_TYPE = "holding"  # "holding" or "input"
RANGES = [
    # (start, count)
    (43, 1),
]


def main():
    client = ModbusSerialClient(
        port=PORT,
        baudrate=9600,
        bytesize=8,
        parity="N",
        stopbits=1,
        timeout=1,
    )

    try:
        if not client.connect():
            raise RuntimeError(f"Could not connect to {PORT}")

        read_registers = (
            client.read_holding_registers
            if REGISTER_TYPE == "holding"
            else client.read_input_registers
        )

        for start, count in RANGES:
            response = read_registers(start, count=count, slave=UNIT)
            if response.isError():
                raise RuntimeError(
                    f"Read failed at address {start}, count {count}: {response}"
                )

            for offset, value in enumerate(response.registers):
                address = start + offset
                print(f"{address}: {value} (0x{value:04X})")
    finally:
        client.close()


if __name__ == "__main__":
    main()
