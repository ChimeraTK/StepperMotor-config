##mako
<%include file="deploy_firmware.include"/>

## Program the FPGAs on each FMC carrier card.
## The carrier card FPGA (fmc20_6s45) is programmed first, then the controller
## FPGA (uni_fmc_pzt4_ctrl). Both are accessed through the same PCIe backend/slot.

% for device_name, device in motor_cfg.devices.items():

<%
    cddTorso = f'pci:pcieunis{device.slot}'
    fw6s150Configuration = FIRMWARE_6S150_CONFIGURATION[device.type]
%>
executeFirmwareDeploymentStep('${FIRMWARE_6S45["jenkinsFolder"]}', '${FIRMWARE_6S45["project"]}',
    '${FIRMWARE_6S45["configuration"]}', '${cddTorso}', '${FIRMWARE_6S45["version"]}')

executeFirmwareDeploymentStep('${FIRMWARE_6S150["jenkinsFolder"]}', '${FIRMWARE_6S150["project"]}',
    '${fw6s150Configuration}', '${cddTorso}', '${FIRMWARE_6S150["version"]}')

% endfor
