# CR-001: Port DOOCS configuration changes to the EPICS server type

- Synopsis: Behaviour change: give the EPICS configuration of the existing
  stations the DOOCS motor-configuration file layout, without the DOOCS
  variable renaming and without DOOCS firmware deployment.
- Baseline: 37042e44ceb281d0ffbc1bb465ed191ed8a65d1c
- Status: DONE

## Requirements

`steppermotor/` is the DOOCS tree, `steppermotor-epics/` the EPICS tree. The
bullets below are the complete delta for the EPICS tree. Only the stations that
already exist there (MESA `LLRF`, TARLA `MOTORDRV`, TEST `SCAV2`) are in scope.
The XFEL, LAB and DEVEL stations added on the DOOCS side are not added to the
EPICS tree, because they never run with EPICS.

- Reference every motor configuration file through the `motor_config/`
  sub-directory, adding the prefix in the configuration template only.
- Move `steppermotor-epics/templates/mesamotor.xml` to
  `steppermotor-epics/templates/motor_config/`.
- Keep the MESA firmware at the baseline values: slot `3`, mapp base
  `controller_pzt4_md22_md22`, version `6s45_r2261` and module slots `MD22.0`,
  `MD22.0`, `MD22.1`, `MD22.1`. Moving it to the generic firmware is deferred
  to a separate discussion.
- Keep the TARLA and TEST firmware versions, mapp files, motor assignments and
  dmap entries unchanged.
- Keep all mapp files unchanged.
- Keep the hostlist, `dbGen`, the `.db` templates and all EPICS process
  variable names unchanged.
- Do not add a `CARRIER_BOARD` dmap alias or carrier mapp files: nothing on the
  EPICS side runs `initMotorDriverHW.py` or deploys carrier firmware.
- Do not add the DOOCS XFEL, LAB or DEVEL stations.
- Do not rename any EPICS process variable. The DOOCS property renaming in
  `steppermotorserver-DoocsVariableConfig.xml` has no EPICS counterpart and is
  out of scope.
- Do not port the DOOCS firmware deployment (`deploy_firmware.py`,
  `200-firmware.py` and their `MAKE_EXECUTABLE` entry). The shared deployment
  include drives DOOCS start and stop commands, so it cannot run an EPICS IOC.
- Leave the existing `initMotorDriverHW.py` symlink to the DOOCS script in
  place; its current target already has the updated reset handling.

## Specifications

### templates/ServerConfiguration.xml (modified)

Location: steppermotor-epics/templates/ServerConfiguration.xml

- Emit `motorDriverConfigFile` as `motor_config/${motor.config_file}`.
- Keep all other elements and keep emitting `motorDriverModuleName` from
  `motor.fmc_slot`.
- The path stays relative; the IOC runs in `WORKDIR`, as `templates/screen.cfg`
  sets with `chdir ${WORKDIR}`.

### templates/motor_config (modified)

Location: steppermotor-epics/templates/motor_config/

- Add `mesamotor.xml`, moved from `templates/mesamotor.xml`. The EPICS copy
  keeps its `##mako` first line, which the DOOCS copy lacks.
- Keep the existing `Limes122-MotorDriverCardConfig.xml` and
  `Limes122-MotorDriverCardConfig-Tarla.xml` symlinks unchanged; the TARLA
  stall-guard correction reaches the EPICS tree through them.

### templates/mesamotor.xml (removed)

Location: steppermotor-epics/templates/mesamotor.xml

- Remove the file from the template root; it now lives in
  `templates/motor_config/`.

## Test plan

- Manual configuration generation: run
  `config generate --type steppermotor-epics --host <host> --instance <station>`
  and inspect the generated `devMapFile.dmap`, `ServerConfiguration.xml` and
  copied template files. No test source file is added.
  - MESA `LLRF`: verify the dmap, firmware and module slots are unchanged and
    that `motorDriverConfigFile` is `motor_config/mesamotor.xml`.
  - TARLA `MOTORDRV`: verify the dmap, module slots and firmware references are
    unchanged, except that the motor configuration path is
    `motor_config/Limes122-MotorDriverCardConfig-Tarla.xml`.
  - TEST `SCAV2`: verify the same for its `llrf_resonance_ctrl` firmware and
    `motor_config/Limes122-MotorDriverCardConfig.xml`.
  - Verify that every referenced mapp file and motor configuration file exists
    in the generated output, that `templates/mesamotor.xml` is gone from the
    output root, and that no `CARRIER_BOARD` alias or deployment script is
    generated.
  - Reasoning: covers the changed template and the moved configuration file for
    every existing EPICS station. The three stations are generated to prove
    that their firmware, mapps and motor assignments are unchanged apart from
    the `motor_config/` path.
