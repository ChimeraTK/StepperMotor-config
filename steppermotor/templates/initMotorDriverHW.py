#!/usr/bin/python3

import deviceaccess as da
import sys

if len(sys.argv) < 3:
    print("Usage: initMotorDriverHW.py <dMapFileName> <boardAliasName> [bspName]")
    sys.exit(1)

dMapFileName = sys.argv[1]
deviceName = sys.argv[2]
# If bspName is given explicitly, only that prefix is tried. Otherwise the
# script auto-detects BSP. vs BOARD.0. from the register catalogue.
bspName = sys.argv[3] if len(sys.argv) > 3 else None

da.setDMapFilePath(dMapFileName)

print("Performing initialization of device " + deviceName + ".")

RESET_REGISTER_BASE = "WORD_RESET_N"
DEFAULT_PREFIXES = ("BSP", "BOARD.0")


def releaseReset(dev):
    """Open the named device and release its WORD_RESET_N. Exits on any failure."""
    try:
        device = da.Device(dev)
        device.open()
    except Exception as e:
        print(f"Could not open device {dev}: {e}")
        sys.exit(1)

    try:
        registerCatalogue = device.getRegisterCatalogue()

        candidates = ([bspName] if bspName else DEFAULT_PREFIXES)
        registerName = next((f"{prefix}.{RESET_REGISTER_BASE}" for prefix in candidates
                             if registerCatalogue.hasRegister(f"{prefix}.{RESET_REGISTER_BASE}")), None)
        if registerName is None:
            tried = ", ".join(f"{prefix}.{RESET_REGISTER_BASE}" for prefix in candidates)
            print(f"No reset register ({tried}) found on {dev}. "
                  "Please check the register catalogue.")
            sys.exit(1)

        if device.read(registerName) == 0:
            device.write(registerName, 1)
    finally:
        device.close()


# First release the reset on the FMC carrier board, so the motor driver FPGA is
# held out of reset. Then release the reset on the motor driver card itself.
for dev in ("CARRIER_BOARD", deviceName):
    releaseReset(dev)
