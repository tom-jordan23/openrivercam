# Is this the right approach for you?

This page helps a program or operations manager decide whether a camera-based
river monitoring station could meet their organization's needs. It is based only
on our experience with two stations in Indonesia in 2026: one in use and one
built and tested. We write about the technology. Decisions about how to use the
readings are for you and your partners. Unfamiliar words are in the
[glossary](GLOSSARY.md).

## What a station gives you

A camera on a pole beside a river records a short video every 30 minutes.
Software measures how fast the water surface is moving. From this and the shape
of the river channel, it estimates how much water is flowing, in cubic meters
per second. The results are sent over the mobile network to a server, which is a
computer on the internet that stores the results and shows them on a website.
The picture at the top of the [README](README.md) is an example.

<p>
  <img src="spring_2026_ID/docs/figures/explainer_how_it_works.svg" alt="Three steps: a camera on a pole records a short video of the river surface; software follows patterns on the surface to find how fast it moves; surface speed and the shape of the channel give the discharge, which is sent to a server and website" width="100%">
</p>

A station measures. It does not send an alert by itself. Alerts, alert levels and
response plans are separate work.

## It may be a good fit if

- You need regular readings at one fixed place on a stream, canal or river.
- A camera can see the water surface from a pole or wall, and you can get
  permission to use that spot.
- A university, a water or hydrology agency, or another technical partner can
  help set up the station and check the results.
- You have power at the site (from the electricity grid or from solar panels)
  and mobile phone signal.
- You want equipment made from parts that many suppliers sell. We designed the
  station so that any one part can be replaced with ordinary hand tools and no
  soldering. We have not timed this in the field.

## It may not be the right approach if

- You need an alert that works as soon as the equipment is installed.
- You have no technical partner to help with setup and checking.
- You cannot confirm permission to use the site.
- You need measurements that have already been checked against an independent
  method. An independent check means measurements made in a different way, for
  example by a specialist team with different equipment. We have not yet done
  this.
- You need many stations quickly. We have built two.
- You only need the water level. A staff gauge (a marked scale fixed in the
  river that people read by eye) or a water-level sensor may be simpler. A
  station like this adds a flow measurement and a picture of the river.

## What you will need

<p>
  <img src="spring_2026_ID/docs/figures/explainer_what_you_need.svg" alt="What you need: people (a site team, a technical partner and a data checker), money (about USD 1,300 to 1,350 for materials, USD 300 to 950 for a contracted survey, running costs not yet itemized) and time (a few months from installation to calibrated measurements)" width="100%">
</p>

**People.**
- Someone to install and look after the station. In our pilot, staff and
  volunteers of PMI (Palang Merah Indonesia, the Indonesian Red Cross) did this.
- A technical partner to survey the site and set up the measurement. A survey
  measures the exact positions of points on the riverbank and the shape of the
  river channel. The software uses these to learn the real size and position of
  what the camera sees. This step is called calibration. In our pilot, the
  partner was IPB (Institut Pertanian Bogor, a university).
- Someone to look at the data and check it, for example a university or a national hydrology agency.

We have not measured how many staff hours installation and upkeep need.

**Money.** These are planned costs from our parts lists. They are not audited
spending.
- About USD 1,300 to 1,350 in materials for one station. We built a solar version
  and a version powered from the grid. They cost about the same, but they include
  different items. A solar panel and battery are extra if the site does not
  already have them.
- About USD 300 to 950 for a site survey by a contractor. This is our estimate.
- Running costs are not yet listed in detail. They include a mobile data plan,
  a server, spare parts and staff time. Keep the data plan paid, because without
  it the station cannot send results. We have not worked out a yearly total. If
  you want to plan one, ask us and we will help you list the items.

**Time.** Plan for a few months between installing a station and having
measurements that are calibrated and ready to use.

## What we have shown, and what we have not

**Shown.** A station built from common parts has been in place at an urban canal
in Indonesia since April 2026 and has produced measurements, with some gaps in
the data. This page describes our pilot only. We do not know of other National
Societies that use this design, and we have not worked outside Indonesia.

**Not yet shown.**
- The measurements have not been checked against an independent measurement.
- No decision has yet been based on them.
- At our site, the software often could not work out the water level from the
  video on daytime recordings, so those recordings gave no measurement. The
  water level was not rejected on night recordings, but the night velocity
  vectors on the clips we checked scattered in direction, so we do not rely on
  night discharge ([finding](spring_2026_ID/findings/night_velocimetry.md)). We suggest a staff gauge or a water-level sensor next
  to the camera, so that the water level does not depend on the video alone.

## Questions to ask before you start

If the answer to some of these is "no" or "not sure," ask a partner for advice
before you start. A "no" does not close the question.

1. Do you know what the readings will be used for?
2. Is there a fixed place where a camera can see the water surface, with a pole
   or wall to mount it on?
3. Do you have written permission to use that place?
4. Is there mobile phone signal and a power supply?
5. Is there a partner who can survey the site and check the measurements?
6. Who will look after the station and the data over the long term?
7. Is there a budget for the survey, the data plan, the server and spare parts?
8. Can you start with one station as a pilot before you expand?

## Where to go next

- **To talk to the team:** ask your American Red Cross or PMI contact to introduce
  you, or open an [issue](https://github.com/tom-jordan23/openrivercam/issues) on
  GitHub (a free account is needed). See [CONTRIBUTING.md](CONTRIBUTING.md).
- **Technical staff and partners:** [technical limitations and what to plan
  for](LIMITATIONS.md), the [findings](spring_2026_ID/findings/README.md) and
  the [recommendations](spring_2026_ID/docs/RECOMMENDATIONS.md).
- **To build a station:** the
  [documentation index](spring_2026_ID/docs/README.md).
