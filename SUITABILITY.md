# Would this suit your needs?

This page is for a National Society or other humanitarian organization that is
considering a camera-based river monitoring station and wants to know what our
experience can tell them.

**Scope.** It describes only what we saw at two stations in Indonesia in 2026,
one deployed and one built and held for testing. It is not a general
assessment of the OpenRiverCam software or of the measurement method. This was
a research project. We cover the technology only. Terms and abbreviations are in the [glossary](GLOSSARY.md). Questions of hydrology, law, privacy and
humanitarian decision-making belong to you and your partners.

**Reading the labels.** Every limitation below carries one label, so that a
problem with our hardware is not mistaken for a problem with the software or
the method.

| Label | Meaning |
|---|---|
| **Our station** | A choice in the hardware or integration we built. A different build could avoid it. |
| **ORC software** | Behavior of ORC, ORC-OS or LiveORC at the version we tested. These are developed by [LocalDevices](https://github.com/localdevices), and newer versions may differ. |
| **Method** | A property of image velocimetry (LSPIV) itself, including its need for a calibrated camera view. |
| **Link** | The cellular connection between the station and the server. |
| **Site** | Conditions at the location, such as light, viewing geometry and satellite visibility. |
| **Planning** | Something to arrange before building. It is not a limitation of any of the above. |

Where an item has more than one cause, it appears once per cause.

## What we built, and what we have shown

**Built.** A station with a sealed PoE camera, a Raspberry Pi 5 running ORC-OS,
a power-management board and a cellular modem. It sends video and measurements
to a LiveORC server. For each recorded clip, ORC produces an image like the one
at the top of the [README](README.md), with the surface velocity, the water
level and the discharge drawn on the camera frame. The Sukabumi station is
solar powered and wakes every 30 minutes. Materials cost about USD 1,340 for
the Sukabumi enclosure and electronics
([bill of materials](spring_2026_ID/BOM_Sukabumi.md)). This excludes the solar
panel, charge controller and battery, which were already installed at the site.
The mains-powered Jakarta station is about USD 1,333, including a new pole,
grounding and a UPS ([bill of materials](spring_2026_ID/BOM_Jakarta.md)). Both
are bill-of-materials totals, not audited spend.

**Shown.**
- The station can be built from commodity parts by non-specialist staff, and
  can be installed on a pole at an urban canal.
- The camera can be calibrated to a surveyed site. The accepted calibration
  has a camera-fit error of 0.037 m against a 5 cm target. This describes the
  calibration, not the accuracy of a discharge measurement.
- In clips where the water-level step failed, the surface-velocity step had
  already succeeded, but the whole run was discarded (R14). Of the steps in the
  chain, the water-level step was the one we examined most closely.

**Not shown.**
- We have not validated discharge against an independent measurement across a
  range of flows.
- No warning, anticipatory action or other humanitarian decision has yet been
  based on these data. A monitoring station is not an early-warning system.
  Thresholds, communication and response are separate work that we did not do.

## Screening questions

For each question, what we saw and where to read more.

| Question | What we saw | Label | Read more |
|---|---|---|---|
| Can the camera see the water surface clearly across the section? | At Sukabumi, an urban canal with buildings close on both banks, the view and the sun angle limited the result. | Site | R16 in [recommendations](spring_2026_ID/docs/RECOMMENDATIONS.md) |
| Does optical water-level detection work in daylight at your site? | At Sukabumi, every rejection in a 200-capture sample fell between 06:00 and 19:00. None fell at night. Sun glint is the candidate cause. | ORC software | [Finding](spring_2026_ID/findings/optical_wl_daytime_glint.md) |
| Do you have an independent water-level reference? | Our station had none, so a failed optical water level meant a lost measurement. | Our station | R1 |
| Can you survey the site to the accuracy the calibration needs? | The method needs an accurate survey. At Sukabumi, satellite positioning (RTK) gave a check-point spread of about 1 m on two attempts, and a total-station survey by IPB gave 3.7 cm. The cause of the RTK result was not established. | Method, Site | [Survey salvage notes](survey/Sukabumi_survey_salvage_methodology.md), R2, R19, R20 |
| Is the site allowed? | The Jakarta station was built for a site whose permission was expected but was not given in time. | Planning | R17 |
| Do you have mains power? | Solar with a duty cycle works, but it adds startup time at every wake and several ways to fail. | Our station | R11 |
| Is there cellular coverage, and a data plan you can keep funded? | The link was slow, and about half of the failed video uploads we examined ended in a connection reset. | Link | [Findings](spring_2026_ID/findings/README.md) |
| Who can climb the pole, survey the site and reach the server? | The build needs no soldering. The survey and the server need skills and capacity that our partners IPB and BHLK provided or offered. | Planning | R2, R29 |

## Limitations we saw

### Our station

- **Two systems control the wake cycle.** ORC-OS decides when to shut down. The
  power board decides when to start. When processing did not finish, shutdown
  was late. A missed wake could leave the next alarm unset. We recommend that
  one process control the whole cycle (R10, R12).
- **Timekeeping depended on a fragile connector.** The Raspberry Pi 5's
  real-time-clock battery connector broke on both boards, which is why a
  separate power board was reinstated late in the build. An industrial carrier board
  with integrated storage, clock and power is the single change we would make
  first (R37).
- **Storage.** The USB drive we chose caused a boot fault and was removed, so
  the operating system and the video shared one SD card. The disk then reached
  the point at which old files are deleted (R25, R13). We recommend NVMe
  storage.
- **The low-cost camera.** It meets its specification, but recorded video
  cannot be fetched over HTTP, so capture uses a live stream at about 15.5 Mbps
  against the 20 Mbps the processing chain wants. Its light fires on every
  power-on. We recommend checking these properties before buying (R25, R26).
- **No independent water-level reference** (R1).

### ORC software

These were found on ORC-OS 0.6.0, pyorc 0.9.4 to 0.9.9, and the LiveORC
version on our server. The findings are written so that the maintainers can
use them.

- **Optical water-level detection fails in daylight at our site.** A local test
  found that trying a hue-based method before a grayscale one passed nearly
  every clip, and that passing the signal-to-noise gate does not by itself make
  a level correct. This has not been applied to the station
  ([test](spring_2026_ID/findings/wl_method_test_2026-09-14/README.md)).
- **A failed water level discards the whole measurement**, including a
  velocity that was computed successfully (R14).
- **A duty-cycled station does not clear its upload backlog.** Source-verified
  on ORC-OS 0.6.0 ([finding](spring_2026_ID/findings/orc_os_backlog_sync_starvation.md)).
- **LiveORC returns an error on about 5.6% of video uploads** after storing
  them, so the station records a clip as failed that the server holds
  ([finding](spring_2026_ID/findings/liveorc_video_500_timeseries_collision_2026-09-03.md)).
- **Editing the ORC-OS database directly is not durable.** The dashboard can
  write its in-memory copy over the row (R23).
- **Server and station versions depend on each other**, and the video store and
  database must share one filesystem. A server upgrade obliges the stations to
  follow, which a duty-cycled remote station cannot do on demand (R15).

### Method

- **The result depends on the surveyed geometry.** The camera calibration and
  the channel cross-section are inputs that the processing cannot reconstruct
  afterward, so a survey error cannot be corrected later (R2).
- **The result depends on what the camera can see.** Site geometry, lighting
  and the position of the measurement line set limits that later work cannot change (R16).
- **We did not compare the method with other methods.** For questions about the
  method itself, see the
  [upstream documentation](https://openrivercam.org/documentation/).

## What to plan for

These are things that we would put in a plan before building. Several of them
were found only because someone did the work that revealed them.

- **Confirm site access in writing before building for that site** (R17).
- **Budget for the survey as skilled work,** with an independent check of a
  different kind that can fail while the team is still on site (R2, R19, R20).
  We estimate Rp 5 to 15 million per site (about USD 300 to 950) if the survey is contracted.
- **Fund the data plan and configure an alert on its balance.** The station depends
  on the uplink for everything it delivers.
- **Build health monitoring in from the start.** ORC-OS reports enough for one
  station watched by the people who built it. A fleet needs more (R4, R15).
- **Build a test station first,** mains powered, always on and within reach
  (R36).
- **Write the division of responsibility into the agreement:** who builds, who
  installs and maintains, who processes the data (R29).
- **Decide how long raw video is kept** before the fleet grows (R22).
- **Running costs are not itemized in this repository.** The bill of materials
  covers purchase price only. Budget data plans, server hosting, survey and
  staff time separately.

## What worked

- **The five design constraints:** commodity parts with more than one
  supplier, no soldering, no specialist skills, common hand tools, any part
  replaceable in five minutes (R30).
- **A factory-sealed camera.** The unit it replaced had failed from trapped
  humidity (R32).
- **Spare relay channels** for a siren, beacon or alert, left free on purpose
  (R31).
- **A recovery kit and bilingual documentation** kept with the station (R33).
- **Using the local staff-gauge zero and existing conventions** so output can
  be filed with the people who already run a network (R34).
- **An open software stack,** with no vendor lock-in in the processing chain
  (R35).

## Next steps

- Read the [recommendations](spring_2026_ID/docs/RECOMMENDATIONS.md), the
  [findings](spring_2026_ID/findings/README.md) and the
  [trip retrospective](spring_2026_ID/LESSONS_LEARNED.md).
- Use the [glossary](GLOSSARY.md) for unfamiliar terms.
- To build a station, start with the
  [documentation index](spring_2026_ID/docs/README.md).
- To ask a question or tell us what you found, open an
  [issue](https://github.com/tom-jordan23/openrivercam/issues). See
  [CONTRIBUTING.md](CONTRIBUTING.md).
