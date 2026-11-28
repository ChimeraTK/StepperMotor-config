#!/usr/bin/python3

import deviceaccess as da
import sys

if len(sys.argv) < 3:
    print("Usage: initMotorDriverHW.py <dMapFileName> <boardAliasName>")
    sys.exit(1)

dmap_file_name = sys.argv[1]
device_name = sys.argv[2]

da.setDMapFilePath(dmap_file_name)

print(f"Performing initialization of device {device_name}.")

for dev in ("CARRIER_BOARD", device_name):
    device = da.Device("CARRIER_BOARD")
    device.open()

    register_catalogue = device.getRegisterCatalogue()

    if register_catalogue.hasRegister("BSP.WORD_RESET_N"):
        if device.read("BSP.WORD_RESET_N") == 0:
            device.write("BSP.WORD_RESET_N", 1)
    elif register_catalogue.hasRegister("BOARD.0.WORD_RESET_N"):
        if device.read("BOARD.0.WORD_RESET_N") == 0:
            device.write("BOARD.0.WORD_RESET_N", 1)
    else:
        print("No reset register found on the carrier board. Please check the register catalogue.")
        sys.exit(1)

    device.close()
