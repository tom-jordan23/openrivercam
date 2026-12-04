# Documentation

Guides for building, installing and operating the stations. Most are built to
PDF in English and Bahasa Indonesia; see [`pdf/`](pdf/). The Indonesian
translations are machine-generated, carry a disclaimer, and have not been
reviewed by a human translator.

To rebuild the PDFs:

```bash
./build_pdf.sh              # English
./build_pdf.sh --lang id    # Bahasa Indonesia
./build_pdf.sh --list       # what is registered, and versions
```

## If you are deciding whether to build one

| Document | Contents |
|---|---|
| [Recommendations](RECOMMENDATIONS.md) | What we would keep and what we would change (R1 to R37) |
| [Split camera and compute architecture](SPLIT_ARCHITECTURE_DESIGN.md) | A design exploration for future deployments |

See also [`SUITABILITY.md`](../../SUITABILITY.md) (a plain-language decision guide) and [`LIMITATIONS.md`](../../LIMITATIONS.md) at the top of the repository.

## If you are building one

| Document | Contents |
|---|---|
| [Assembly, Sukabumi](ASSEMBLY_SUKABUMI.md) · [Assembly, Jakarta](ASSEMBLY_JAKARTA.md) | Full build and commissioning guides |
| [Wiring, Sukabumi](WIRING_SUKABUMI.md) · [Wiring, Jakarta](WIRING_JAKARTA.md) | Power distribution, GPIO and relay wiring |
| [Sensor wiring guide](SENSOR_WIRING_GUIDE.md) | Temperature probe and rain gauge |
| [Modem verification](MODEM_VERIFICATION_SUKABUMI.md) | LTE modem bench test and AT commands |
| [Camera profile test](CAMERA_PROFILE_TEST.md) | Field procedure for camera settings |
| [Video configuration setup](VIDEO_CONFIG_SETUP.md) | Creating the ORC-OS video configuration |
| [orc-capture](ORC_CAPTURE.md) | The video capture pipeline |
| [Continuity checklists](CONTINUITY_CHECKLIST_SUKABUMI.txt) · [Jakarta](CONTINUITY_CHECKLIST_JAKARTA.txt) | Wiring checks before power-on |
| [Harness build sheet](HARNESS_BUILD_SHEET.txt) | Cable harness build |
| [`../BOM_Sukabumi.md`](../BOM_Sukabumi.md) · [`../BOM_Jakarta.md`](../BOM_Jakarta.md) · [`../BOM_Spares.md`](../BOM_Spares.md) | Bills of materials |

## If you are surveying a site

| Document | Contents |
|---|---|
| [Field survey guide](FIELD_SURVEY_GUIDE.md) | Survey checklist for camera calibration |
| [ORC-OS ground-control-point click procedure](ORC_OS_GCP_CLICK_PROCEDURE.md) | Entering survey points in ORC-OS |
| [`../../survey/`](../../survey/) | Survey procedures and the auto-fit tool |

## If you are operating a station

| Document | Contents |
|---|---|
| [Operator guide](OPERATOR_GUIDE.md) | Day-to-day operation, LED status, maintenance |
| [Troubleshooting](TROUBLESHOOTING.md) | Diagnostic flowcharts and command reference |
| [LED status specification](LED_STATUS_SPEC.md) | LED colors and patterns |
| [Reboot checklist](REBOOT_CHECKLIST.md) · [Jakarta](REBOOT_CHECKLIST_JAKARTA.md) | Checks after a reboot |
| [Door sheet, Sukabumi](DOOR_SHEET_SUKABUMI.md) · [Jakarta](DOOR_SHEET_JAKARTA.md) | Fuse map and pinout, to laminate inside the enclosure |
| [Exterior placards](EXTERIOR_PLACARDS.md) | Labels for the outside of the enclosure |
| [`../liveorc_server/`](../liveorc_server/) | Server operation, media volume, reprocessing |

## Test records

| Document | Contents |
|---|---|
| [Boot failure analysis, 2026-03-27](BOOT_FAILURE_ANALYSIS.md) | Boot sequence during bench bring-up |
| [USB power troubleshooting log](USB_POWER_TEST_CHECKLIST.md) | Diagnosing USB bus instability |
