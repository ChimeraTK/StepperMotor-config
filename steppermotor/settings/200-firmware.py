# Firmware deployment configuration for the stepper motor server.
#
# Two FPGAs are programmed on each FMC carrier card:
#   - the carrier card FPGA ("6s45", project fmc20_6s45)
#   - the PZT4 motor controller FPGA ("6s150", project uni_fmc_pzt4_ctrl)
#
# The device names below refer to the entries in the generated devMapFile.dmap.

FIRMWARE_6S45 = {
    "jenkinsFolder": "common",
    "project": "fmc20_6s45",
    "configuration": "default",
}

if "FW_VER_FMC20_6S45" in locals() and FW_VER_FMC20_6S45:
    # value from dynamic-settings (set by DeployTool)
    FIRMWARE_6S45["version"] = FW_VER_FMC20_6S45
else:
    FIRMWARE_6S45["version"] = "1.2.0"

# The controller firmware configuration depends on the carrier type and lane width.
FIRMWARE_6S150_CONFIGURATION = {
    "fmc20": "fmc20_md22_md22",
    "fmc25_70t": "fmc25_70t_md22_md22",
}

FIRMWARE_6S150 = {
    "jenkinsFolder": "common",
    "project": "uni_fmc_pzt4_ctrl",
}

if "FW_VER_UNI_FMC_PZT4_CTRL" in locals() and FW_VER_UNI_FMC_PZT4_CTRL:
    # value from dynamic-settings (set by DeployTool)
    FIRMWARE_6S150["version"] = FW_VER_UNI_FMC_PZT4_CTRL
else:
    FIRMWARE_6S150["version"] = "2.0.1"

DEPLOY_FW_POSSIBLE = True
