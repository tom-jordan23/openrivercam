# OpenRiverCam in Indonesia: field deployment record

Camera-based river monitoring stations built for **Palang Merah Indonesia
(PMI)** and the **American Red Cross**, deployed in Indonesia in 2026.

<p>
  <img src="images/orc-output-day.jpg" alt="Output of the station for one clip: a frame from the station camera with the surveyed cross-section, surface velocity vectors, water level and discharge drawn over it" width="100%">
</p>

*What the station produces. For each recorded clip, ORC draws the surveyed
cross-section, the surface velocity vectors, the water level and the discharge on
a frame from the station camera. This clip is from Sukabumi, 14 July 2026. The
values are station output and have not been checked against an independent
measurement. Image: AmCross / PMI OpenRiverCam Team; overlay drawn by ORC.
In the text at top right, h_a is the height of the water surface above the survey
reference level, in meters (a level such as 614.80 m is an elevation, not a depth),
v_surf is the surface velocity, the bar over v is the mean velocity, and Q is the
discharge in cubic meters per second. A minus sign on a velocity depends on the
direction the cross-section is drawn in. The percentage after Q is the share of the
cross-section where the software could measure a velocity. The colored arrows show
velocity in meters per second, as in the legend at left.*

<p>
  <img src="spring_2026_ID/docs/figures/explainer_how_it_works.svg" alt="Three steps: a camera on a pole records a short video of the river surface; software follows patterns on the surface to find how fast it moves; surface speed and the shape of the channel give the discharge, which is sent to a server and website" width="100%">
</p>

*How a station measures river flow.*

This repository is the engineering record of that work: hardware designs, bills
of materials, wiring and assembly guides, survey procedures, operator
documentation in English and Bahasa Indonesia, and what we found in the field,
including what did not work. It was a research project, and we offer it as a
record that others can use as a starting point.

Partners: **PMI** (Palang Merah Indonesia, the Indonesian Red Cross), **IPB**
(Bogor Agricultural University) and **BHLK** (a hydrology partner institution).
Abbreviations and technical terms are explained in the [glossary](GLOSSARY.md).

<p>
  <img src="images/station-on-pole.jpg" alt="A river monitoring station on a pole: a solar panel above two enclosures and a camera on a side arm" height="360">
  <img src="images/reach-staff-gauge-and-targets.jpg" alt="The monitored reach: a painted staff gauge on the channel wall and checkerboard control targets along the channel" height="360">
</p>

*Photos: AmCross / PMI OpenRiverCam Team.*

**This is not the OpenRiverCam software.** The measurement software is
[ORC](https://github.com/localdevices/ORC) and its Raspberry Pi operating system
[ORC-OS](https://github.com/localdevices/ORC-OS), developed and maintained by
[LocalDevices](https://github.com/localdevices). We are grateful to the ORC
authors, particularly Hessel Winsemius, for an excellent open platform and for
their support throughout these deployments. What is ours is everything around
it: the station that carries the camera, and what we learned when it was installed outdoors.

---

## Start here

A National Society or other organization that wants to learn more can follow
four steps.

| Step | Your question | Read |
|---|---|---|
| **1. What is it?** | What does this do, and what did you build? | This page |
| **2. Is it the right approach for us?** | Would a station like this meet our needs, with our sites, staff and budget? | [**SUITABILITY.md**](SUITABILITY.md): a short guide in plain language, based only on our experience |
| **3. What did you learn?** | What went wrong, and what would you change? | For technical staff: [limitations and what to plan for](LIMITATIONS.md), the [findings](spring_2026_ID/findings/README.md), the [trip retrospective](spring_2026_ID/LESSONS_LEARNED.md), and the [numbered recommendations, R1 to R37](spring_2026_ID/docs/RECOMMENDATIONS.md) |
| **4. How would we build or run one?** | Parts, cost, assembly, operation (the bills of materials are examples, not a shopping list) | [Documentation index](spring_2026_ID/docs/README.md), the [bills of materials](#replicating-this-design), and the [operator guide](spring_2026_ID/docs/OPERATOR_GUIDE.md) |

Unfamiliar terms are in the [glossary](GLOSSARY.md).

---

## Status

**As of December 2026.** For detail, see
[`spring_2026_ID/README.md`](spring_2026_ID/README.md).

| Site | State |
|------|-------|
| **Sukabumi** | **Deployed and operating.** Solar powered, waking every 30 minutes. Calibrated from a total-station survey by **IPB**, applied 2026-06-11. The camera-fit error (RMSE) is **0.037 m**, against the project's target of 5 cm. The station sends sensor data and video to a LiveORC server, the ORC data server. Availability and video upload are still being improved. The station will continue to operate after the grant period. |
| **Jakarta** | **Built, not deployed.** Permission for the intended site was not obtained during the trip. The station is complete and software-ready and is held at Wisma PMI in Jakarta. It is offered as a **study and test unit** for IPB or BHLK, not for operational service, because it carries the design we now recommend changing. |

The RMSE describes the camera calibration. It is not the accuracy of a
discharge measurement, which we have not validated against an independent
measurement. No warning or humanitarian decision has yet been based on these
data. The station measures. Alerting and response are separate work.

---

## What we found

**Is it viable?** A station built from common parts has produced measurements at
one urban canal in Indonesia since April 2026, on a 30-minute cycle. The
approach works as a measurement tool. Three things are still open. The
discharge values have not been checked against an independent measurement. No
decision has yet been based on them. And the software's water-level detection
often failed in daylight at our site, so we recommend a separate water-level
reference (a staff gauge or a sensor) next to the camera.

**What skills and effort does it need?**
- **Building** is designed to need no custom parts and almost no soldering: screw
  terminals, plugs and headers throughout, with one small exception, a button
  lead on the Sukabumi build. Parts are common and replaceable.
- **The site survey is the skilled step.** It needs a survey partner, such as a
  university, and we estimate about USD 300 to 950 per site if contracted. Our
  first two attempts with satellite positioning were not accurate enough at this
  site. A total-station survey by IPB worked.
- **Plan for a few months** from installation to calibrated measurements.
- **Running a station** needs someone to look after it, a mobile data plan, a
  server and a person who checks the data. We have not yet measured the staff
  hours or itemized the running costs.

**Where might it be a good fit?** Where you need regular readings at one fixed
place on a stream, canal or river. A camera must be able to see the water
surface from a pole or wall. You need site permission, power, mobile signal and
a technical partner. We suggest starting with one pilot station. It is not the
right approach if you need an alert as soon as the equipment is installed, or
many stations quickly.

**Detailed findings:** the [`findings/`](spring_2026_ID/findings/README.md) folder
has eleven documents from the deployed station, each labeled by the part of the
system it concerns.

For more, see the [decision guide](SUITABILITY.md), the [technical limitations
and what to plan for](LIMITATIONS.md) and the [numbered
recommendations](spring_2026_ID/docs/RECOMMENDATIONS.md).

<p>
  <img src="images/camera-view-day.jpg" alt="Station output for a clip in good light: surface velocity vectors, the surveyed cross-section, water level and discharge drawn over a camera frame" height="240">
  <img src="images/camera-view-night.jpg" alt="Station output for a clip recorded at night: an infrared monochrome camera frame with the surveyed cross-section and surface velocity vectors drawn over it" height="240">
</p>

*Station output for two clips at Sukabumi: one by day (13 July 2026) and one at night (15 July 2026, 00:31 local time, infrared). The vectors are drawn in both, but the night vectors scatter in direction and only 26% of the cross-section is measured, so the night discharge is not reliable. None of the values has been checked against an independent measurement.*

---

## Replicating this design

This section is for a National Society or partner that wants to build a station
in its own country. Everything here comes from two stations in Indonesia. We have
not built or tested one anywhere else, so check each item against your own
suppliers, power, mobile network and site permissions. The costs below mix parts
ordered from abroad with parts bought locally in Indonesia, and your prices and
availability will differ. The build guides are in English and Indonesian.

**Read the recommendations before the build guides.**
[`RECOMMENDATIONS.md`](spring_2026_ID/docs/RECOMMENDATIONS.md) is the working
list of **R1 to R37**: what we would keep, what we would change, and why.
Several are substantial: an independent water-level reference rather than
optical detection alone (R1), mains power as the default rather than solar
(R11), and compute hardware with storage, power and timekeeping integrated
rather than assembled from separate boards (R37). 

| Material | Path |
|---|---|
| Bills of materials, costed. These are examples from our two builds, with prices from our own purchases, and are not a shopping list for your site. About USD 1,340 for the Sukabumi enclosure and electronics, which excludes the solar panel, charge controller and battery already installed at the site. About USD 1,333 for the Jakarta mains-powered station (USD 1,077 ordered abroad plus about USD 256 bought locally), which includes a new pole, grounding and a UPS. A spares kit for the PMI office is about USD 1,477 ([`BOM_Spares.md`](spring_2026_ID/BOM_Spares.md)). These are bill-of-materials totals, not audited spend. | [`BOM_Sukabumi.md`](spring_2026_ID/BOM_Sukabumi.md) · [`BOM_Jakarta.md`](spring_2026_ID/BOM_Jakarta.md) · [`BOM_Spares.md`](spring_2026_ID/BOM_Spares.md) |
| Assembly guides: full build and commissioning, English and Indonesian | [`ASSEMBLY_SUKABUMI.md`](spring_2026_ID/docs/ASSEMBLY_SUKABUMI.md) · [`ASSEMBLY_JAKARTA.md`](spring_2026_ID/docs/ASSEMBLY_JAKARTA.md) |
| Wiring: power distribution, GPIO, relay | [`WIRING_SUKABUMI.md`](spring_2026_ID/docs/WIRING_SUKABUMI.md) · [`WIRING_JAKARTA.md`](spring_2026_ID/docs/WIRING_JAKARTA.md) · diagrams for [Sukabumi](spring_2026_ID/diagrams/sukabumi/README.md) and [Jakarta](spring_2026_ID/diagrams/jakarta/README.md) |
| Survey procedures | [`survey/`](survey/) · [`Sukabumi_survey_salvage_methodology.md`](survey/Sukabumi_survey_salvage_methodology.md) |
| Component research: 37 documents on cameras, power, enclosures, humidity, cellular | [`spring_2026_ID/research/`](spring_2026_ID/research/) · [`rc-box/research/`](rc-box/research/) (research for the earlier platform) |

**Design constraints**, which we aimed for throughout and recommend keeping:
commodity multi-source parts only; no soldering or custom PCBs; assembly by
non-specialist personnel; common hand tools; any component replaceable in five
minutes. We have not timed a part replacement in the field.

<p>
  <img src="images/enclosure-interior.jpg" alt="Inside a built enclosure: DIN-rail components and wiring" height="300">
  <img src="images/total-station-survey.jpg" alt="Surveying the reach with a total station" height="300">
  <img src="images/camera-view-control-points.jpg" alt="The station camera view of the channel with the control points marked as green, yellow and red crosshairs, and the surveyed cross-sections drawn over the scene" height="300">
</p>

---

## Operating a station

Documentation is written in English and built to PDF in English and Bahasa
Indonesia: 13 English and 13 Indonesian documents in
[`spring_2026_ID/docs/pdf/`](spring_2026_ID/docs/pdf/). The Indonesian
translations are machine-generated, carry a disclaimer, and have not been
reviewed by a human translator.

| Document | For |
|---|---|
| [Operator Guide](spring_2026_ID/docs/OPERATOR_GUIDE.md) | Day-to-day operation, LED status, maintenance |
| [Troubleshooting](spring_2026_ID/docs/TROUBLESHOOTING.md) | Diagnostic flowcharts and command reference |
| [Field Survey Guide](spring_2026_ID/docs/FIELD_SURVEY_GUIDE.md) | Survey checklist for camera calibration |
| [Door sheets](spring_2026_ID/docs/DOOR_SHEET_SUKABUMI.md) | Fuse map and pinout, to laminate inside the enclosure |
| [Server runbooks](spring_2026_ID/liveorc_server/) | LiveORC server operation, media volume, reprocessing |

---

## Repository layout

```
README.md                 This page
SUITABILITY.md            Is this the right approach for you? (plain language)
LIMITATIONS.md            Technical limitations and what to plan for
GLOSSARY.md               Terms and abbreviations
LICENSE, NOTICE           Apache-2.0, and what it does not cover
images/                   Photographs, with credits

spring_2026_ID/           The 2026 deployment: most of the work
├── docs/                 Guides, PDF build pipeline, recommendations
├── findings/             Findings from the deployed station
├── research/             Component and design research
├── diagrams/             Wiring and system diagrams
├── liveorc_server/       Server deployment, runbooks, station-health tooling
├── pi/                   Raspberry Pi overlay, services, deploy.sh
├── camera/               Camera configuration tool and ISAPI templates
├── sukabumi_bringup/     Station bring-up scripts
├── build_notes/          Assembly notes and photographs
├── archive/              Pre-trip planning, kept for reference
├── BOM_*.md/csv          Bills of materials
└── LESSONS_LEARNED.md    Trip retrospective

survey/                   RTK and total-station procedures, auto-fit pipeline
```

You can skip these on a first read. They are working or earlier material:

```
internal/                 Working records: task lists, issue log, plans
rc-box/                   Earlier hardware platform specification and research
prior_work/               Research from before this deployment
```

---

## Partners

**Palang Merah Indonesia (PMI)** · **Institut Pertanian Bogor (IPB)** ·
**Balai Hidrologi dan Lingkungan Keairan (BHLK)** · **American Red Cross**

IPB carried out the total-station survey on which the Sukabumi calibration is
based.

---

## License and reuse

The code, documentation, build notes and installation instructions in this
repository are licensed under the [Apache License 2.0](LICENSE). Partner
institutions are welcome to study, copy and build on the design.

Two things are **not** covered by that license: the partner logos under
`spring_2026_ID/docs/logos/`, and the photographs in `images/`, which are
credited to AmCross / PMI OpenRiverCam Team. See [NOTICE](NOTICE).

## Questions and contributions

This repository is maintained, and we welcome questions, corrections and
reports of your own experience.

- **To contact the team:** open an
  [issue](https://github.com/tom-jordan23/openrivercam/issues) on GitHub. A free
  GitHub account is needed. If you work with the American Red Cross or PMI, you
  can also ask your contact there to introduce you.
- **To contribute:** open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Related projects

| Project | Link |
|---------|------|
| **OpenRiverCam documentation**, the upstream software documentation | [openrivercam.org/documentation](https://openrivercam.org/documentation/) |
| **ORC**, the river monitoring software | [github.com/localdevices/ORC](https://github.com/localdevices/ORC) |
| **ORC-OS**, Raspberry Pi OS for ORC field stations | [github.com/localdevices/ORC-OS](https://github.com/localdevices/ORC-OS) |
| **LocalDevices**, the organization behind both | [github.com/localdevices](https://github.com/localdevices) |

If you are looking for how the ORC software works, start with the documentation
site above. This repository covers what it took to install a station at a river.
