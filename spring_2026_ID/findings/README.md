# Findings

Write-ups from the Sukabumi station. Each one is meant to be read without
prior context. They record what we measured, which software version we used,
and what we have and have not established. Counts and dates are as of the time
each was written.

Each entry carries a label for the part of the system it concerns:

| Label | Meaning |
|---|---|
| **Our station** | A choice in the hardware or integration we built |
| **ORC software** | Behavior of ORC, ORC-OS or LiveORC, at the version named |
| **Method** | A property of image velocimetry itself, including calibration |
| **Link** | The cellular connection between the station and the server |
| **Site optics** | Light and viewing geometry at the location |

Where a finding concerns software maintained by LocalDevices, it is written so
that it can be used by the maintainers.

## Water-level measurement

| Document | Label | What it establishes |
|---|---|---|
| [Daytime optical water-level failure](optical_wl_daytime_glint.md) | ORC software, site optics | In a 200-capture sample, every optical water-level rejection fell between 06:00 and 19:00 and none at night. Sun glint is the candidate cause; direct visual confirmation is pending. |
| [Optical water-level test, 2026-09-14](wl_method_test_2026-09-14/README.md) | ORC software | A local test on two days of mirrored video. Trying a hue-based method before a grayscale one passed nearly every clip. Passing the signal-to-noise gate does not by itself make a level correct. Not applied to the station. |
| [Validation plan](optical_wl_validation_plan.md) | ORC software, site optics | Draft plan for confirming the cause and testing a remedy across seasons. Not started. |

## Software behavior

| Document | Label | What it establishes |
|---|---|---|
| [Why a duty-cycled station does not clear its sync backlog](orc_os_backlog_sync_starvation.md) | ORC software | Source-verified against ORC-OS 0.6.0 and reproduced in a local harness. Relevant to anyone running ORC-OS on a duty cycle. |
| [LiveORC returns 500 on some video uploads](liveorc_video_500_timeseries_collision_2026-09-03.md) | ORC software | About 5.6% of uploads from the station. The cause is a one-to-one field collision in LiveORC. The clip is stored on the server, and the station records it as failed. |

## Upload behavior and the cellular link

| Document | Label | What it establishes |
|---|---|---|
| [Video sync: what three station grabs found](sukabumi_video_sync_failure_2026-09-01.md) | Link, ORC software | A five-second timeout exists but is not what interrupts uploads. About half the failures are connections reset by the network. |
| [The sync failures are not server-side](sukabumi_sync_server_side_cleared.md) | Link | Server-side causes checked and excluded, including the request size cap. |
| [The link is slow and not port-specific](sukabumi_link_path_probes_2026-09-02.md) | Link | Timed handshakes to two ports on one server. The station reaches the server over NAT64. |
| [The upload failures: three distinct faults](sukabumi_upload_failures_anatomy_2026-09-03.md) | Link, ORC software | Nine failures were three distinct faults, not one. Read this one first for the upload topic. |
| [An upload interruption in September](sukabumi_upload_outage_2026-09-02.md) | Link | Record of one interruption and its recovery. |

## Station operation

| Document | Label | What it establishes |
|---|---|---|
| [Wake cycle during the August interruption](sukabumi_duty_cycle_2026-08-28_outage.md) | Our station, Link | The station's wake cycle reconstructed from 5,714 recorded boots. It separates the behavior of the station from the availability of the uplink. |

Data files and the script that builds the PDF report are in this folder.
The overall list of recommendations drawn from these findings is in
[`../docs/RECOMMENDATIONS.md`](../docs/RECOMMENDATIONS.md).
