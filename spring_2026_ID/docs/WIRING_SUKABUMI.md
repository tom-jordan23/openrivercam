# Wiring Diagram - Sukabumi Site

**Print and laminate for field reference**

---

## Contents

- [System Overview](#system-overview)
- [Power Distribution Detail](#power-distribution-detail)
- [PoE Camera Circuit](#poe-camera-circuit)
- [GPIO Connections](#gpio-connections-geekworm-g469)
- [PoE Camera Connection](#poe-camera-connection)
- [Complete Enclosure Layout](#complete-enclosure-layout)
- [Wire Color Code](#wire-color-code)
- [Terminal Block Labels](#terminal-block-labels)

---

## System Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           SUKABUMI SITE WIRING                              │
│                    Solar Power / PoE Camera (power-cycled)                  │
└─────────────────────────────────────────────────────────────────────────────┘

                                    ┌──────────────┐
                                    │  SOLAR PANEL │
                                    │    200W      │
                                    └──────┬───────┘
                                           │
                                           ▼
                        ┌──────────────────────────────────┐
                        │      EXISTING SOLAR SYSTEM       │
                        │  ┌────────────┐  ┌────────────┐  │
                        │  │  Charge    │  │  12V 50Ah  │  │
                        │  │ Controller │──│  Battery   │  │
                        │  └─────┬──────┘  └────────────┘  │
                        └────────┼─────────────────────────┘
                                 │ 12V Output
                                 ▼
┌────────────────────────────────────────────────────────────────────────────┐
│                          COMPUTE ENCLOSURE                                  │
│                                                                            │
│   12V IN ──┬──► DDR-60G-5 (12V→5V) ──► hardwired 5V ──► PI 5           │
│            │                                                               │
│            └──► DDR-60G-12 (12V→12V reg) ──► RELAY ──► PoE SWITCH       │
│                                                         │                 │
│   ┌─────────────────────────────────────────────────────┼───────────────┐ │
│   │                    PI 5 + HAT STACK                  │               │ │
│   │  ┌─────────────┐                                    │               │ │
│   │  │ Geekworm    │◄── GPIO terminals for relay,        │               │ │
│   │  │ G469        │    LED, button, sensors             │               │ │
│   │  ├─────────────┤                                    │               │ │
│   │  │ Witty Pi 5  │◄── RTC: CR2032 coin cell (0x51)    │               │ │
│   │  │ HAT+        │    Power scheduling via wp5 daemon │               │ │
│   │  ├─────────────┤                                    │               │ │
│   │  │   Pi 5      │◄── USB: Modem                      │               │ │
│   │  │   8GB       │    ETH: PoE Switch uplink          │               │ │
│   │  │             │    J2:  External power button      │               │ │
│   │  └─────────────┘                                    │               │ │
│   └─────────────────────────────────────────────────────┘               │ │
│                                                                            │
│   USB CONNECTIONS:                                                         │
│   └── USB ──► Quectel Modem (EXVIST mPCIe-USB)                           │
│                                                                            │
│   GPIO TO RELAY (Electronics-Salon 4ch SPDT, only CH1 used):             │
│   └── GPIO 24 ──► IN1 (PoE Switch power)                                 │
│   Relay 5V/GND from G469 Pin 2 (5V) / Pin 6 (GND)                       │
│   (CH2-CH4 available for future use)                                      │
│                                                                            │
│   STATUS LED (WS2812B NeoPixel, directly on GPIO):                        │
│   └── GPIO 18 ──► WS2812B data (RGB status LED, 5V)                      │
│                                                                            │
│   POWER BUTTON (Pi 5 J2 header, NOT GPIO):                                │
│   └── J2 ──► soldered pigtail w/ Dupont female ──► IP67 momentary switch │
│       Strain relief zip tie at G469 carrier back                          │
│       Brief press = power on (if halted) / clean shutdown (if running)    │
│       Hold ~10s = force power off (if frozen)                             │
│                                                                            │
│   ETHERNET CONNECTION:                                                     │
│   └── ETH Port ──► LINOVISION PoE Switch (uplink) ──► Camera via Cat6   │
│                                                                            │
│   ANTENNA:                                                                 │
│   └── Proxicast ANT-122-S02 Puck Antenna (12mm hole mount, IP67)         │
│       Main + Diversity SMA pigtails to modem U.FL connectors             │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘
           │                                         │
           │                                         │
           ▼                                         ▼
    ┌──────────────────────────┐            ┌────────────────┐
    │    ANNKE C1200 PoE       │            │   RAIN GAUGE   │
    │    CAMERA (IP67)         │            │   Hydreon RG-15│
    │  [Built-in IR, factory   │            │   (UART/GPIO)  │
    │   sealed, power-cycled   │            │                │
    │   with Pi via PoE]       │            │                │
    └──────────────────────────┘            └────────────────┘
```

---

## Power Distribution Detail

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         POWER DISTRIBUTION                                  │
└─────────────────────────────────────────────────────────────────────────────┘

SOLAR CONTROLLER 12V OUTPUT
          │
          │ (18 AWG wire, through SP13 DC power bulkhead)
          ▼
    ┌─────────────────────────────────────────────────────────────┐
    │                    TERMINAL BLOCK TB1                        │
    │   ┌─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐        │
    │   │ 12+ │ 12+ │ 12+ │ 12- │ 12- │ GND │ GND │ GND │        │
    │   │ IN  │ CPU │ CAM │ IN  │ OUT │     │     │     │        │
    │   └──┬──┴──┬──┴──┬──┴──┬──┴──┬──┴──┬──┴─────┴─────┘        │
    │      │     │     │     │     │     │                         │
    └──────┼─────┼─────┼─────┼─────┼─────┼─────────────────────────┘
           │     │     │     │     │     │
           │     │     │     │     │     └──► GND bus (all ground returns)
           │     │     │     │     │
           │     │     │     │     └──► button, sensors
           │     │     │     │
           │     │     │     └──► 12V return from all 12V devices
           │     │     │
           │     │     └──[FUSE 5A]──► DDR-60G-12 ──► RELAY ──► PoE Switch
           │     │
           │     └──[FUSE 5A]──► DDR-60G-5 (12V→5V) ──► hardwired 5V ──► Pi 5
           │
           └──► From solar controller 12V+


5V POWER PATH:
┌────────────────┐      ┌─────────────┐      ┌─────────────┐
│ 12V Terminal   │──►   │ DDR-60G-5   │──►   │ 5V Terminal │──► Pi 5 (Pin 2)
│ Block (TB1)    │      │ DC-DC Conv  │      │ Block       │──► Relay VCC (Pin 4)
│                │      │ 12V → 5V    │      │ (fused)     │──► WS2812B VCC
└────────────────┘      └─────────────┘      └─────────────┘

Witty Pi 5 HAT+ (CR2032 coin cell, I2C 0x51) handles RTC and power scheduling.

12V REGULATED PATH (CAMERA):
┌────────────────┐      ┌─────────────┐      ┌─────────────┐
│ 12V Terminal   │──►   │ DDR-60G-12  │──►   │ RELAY       │
│ Block (TB1)    │      │ DC-DC Conv  │      │ (GPIO-      │
│                │      │ 12V → 12V   │      │  triggered) │
└────────────────┘      │ regulated   │      └──────┬──────┘
                        └─────────────┘             │
                                                    ▼
                                             ┌─────────────┐
                                             │ LINOVISION  │
                                             │ PoE Switch  │
                                             │ (12V in)    │
                                             └─────────────┘
```

---

## PoE Camera Circuit

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         POE CAMERA CIRCUIT                                  │
└─────────────────────────────────────────────────────────────────────────────┘

                    ELECTRONICS-SALON 4ch SPDT RELAY MODULE
                    ┌─────────────────────────────────────┐
                    │  Coil: 5V from G469 Pin 2/Pin 6     │
                    │  GPIO 24 → IN1 triggers PoE relay   │
                    │  ACTIVE-HIGH (verified 2026-03-26):  │
                    │  GPIO HIGH = relay ON  = PoE ON     │
                    │  GPIO LOW  = relay OFF = PoE OFF    │
                    │                                     │
12V reg ──────────►│  NO (12V regulated in)              │
(from DDR-60G-12)  │  COM (12V switched out) ──────────►│──►
                    └─────────────────────────────────────┘
                                                          │
                    LINOVISION INDUSTRIAL PoE SWITCH       │
                    ┌─────────────────────────────────────┐│
                    │                                     ││
                    │  ┌─────────┐       ┌─────────┐     ││
12V switched ──────►│  │  12V+   │       │ UPLINK  │◄────┼┼── Short Ethernet
                    │  │  INPUT  │       │ (to Pi) │     ││    to Pi 5 ETH port
GND ───────────────►│  │  12V-   │       ├─────────┤     ││
                    │  │  INPUT  │       │  PoE    │◄────┼┼── Cat6 outdoor cable
                    │  └─────────┘       │  OUT    │     ││    to camera
                    │                    └─────────┘     ││
                    └─────────────────────────────────────┘│
                                              │            │
                                              │ Cat6 outdoor (shielded)
                                              │ through CNLINKO bulkhead
                                              ▼
                    ┌─────────────────────────────────────┐
                    │       ANNKE C1200 PoE CAMERA        │
                    │                                     │
                    │   • 12MP resolution                 │
                    │   • Built-in IR LEDs (auto on/off)  │
                    │   • Factory-sealed IP67             │
                    │   • RTSP stream to Pi               │
                    │   • DHCP IP: 192.168.50.100         │
                    │                                     │
                    └─────────────────────────────────────┘

OPERATION:
1. Witty Pi 5 wakes Pi on schedule (or button press) → Pi boots
2. GPIO 24 set HIGH → Relay CH1 energized → NO closes → 12V to PoE switch
3. PoE switch provides 48V PoE to camera over Ethernet
4. Camera boots (~45-60s), establishes DHCP IP
5. Pi captures 5s video via RTSP pull (orc-capture script)
6. Camera IR LEDs auto-enable in low light (built-in photocell)
7. Pi sets GPIO 24 LOW → relay de-energized → NO opens → camera off → Pi sleeps

NOTE: Active-high logic (verified 2026-03-26). Differs from ORC orc-gpio-relays.py
active-low convention — a PR will be submitted to make ORC polarity configurable.
At boot (GPIO unconfigured), relay defaults to de-energized = cameras off (fail-safe).

MANUAL POWER CONTROL (external power button on Pi 5 J2 header):
- Pi is off/halted: Brief press → powers on
- Pi is running:    Brief press → initiates clean shutdown
- Pi is frozen:     Hold ~10s  → forces power off

ADVANTAGE: Camera power-cycled with Pi saves solar budget.
Built-in IR eliminates need for separate IR light and relay.
DDR-60G converters provide regulated voltage from battery
(which varies 10-14V depending on charge state).
```

---

## GPIO Connections (Geekworm G469)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       GEEKWORM G469 GPIO MAP                                │
└─────────────────────────────────────────────────────────────────────────────┘

Geekworm G469 Terminal Block (top of HAT stack)
┌────────────────────────────────────────────────────────────────────────────┐
│                                                                            │
│  3V3  5V  SDA SCL GP4 GND GP17 GP27 GP22 3V3 GP10 GP9 GP11 GND ...       │
│   │    │   │   │   │   │   │    │    │    │   │    │   │    │             │
│   ○    ○   ○   ○   ○   ○   ○    ○    ○    ○   ○    ○   ○    ○   ...       │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘
         │   │   │   │    │    │
         │   │   │   │    │    └──► (available)
         │   │   │   │    │
         │   │   │   │    └──► (available)
         │   │   │   │
         │   │   │   └──► (available)
         │   │   │
         │   │   └──► GND bus (button, sensors)
         │   │
         │   └──► SHT40 SCL (I2C clock, addr 0x44)
         │
         └──► SHT40 SDA (I2C data)

Additional GPIO connections (active on G469 but not shown in header above):
  GP4  (Pin 7)  ──► DS18B20 1-Wire data (with 4.7kΩ pull-up to 3V3)
  GP18 (Pin 12) ──► WS2812B NeoPixel data (RGB status LED)
  GP24 (Pin 18) ──► RELAY IN1 (PoE switch power)
  5V   (Pin 2)  ──► Relay module VCC
  GND  (Pin 6)  ──► Relay module GND + WS2812B GND


STATUS LED WIRING (WS2812B NeoPixel, single addressable RGB LED):
┌────────────────────────────────────────────────────────────────────────────┐
│                                                                            │
│   5V terminal block              WS2812B NeoPixel                         │
│   (after DDR-60G-5 fuse)        (on removable bottom plate)              │
│   ┌─────────────┐               ┌──────────────┐                          │
│   │  5V output  │──── yellow ───│  VCC (5V)    │  ┐                       │
│   └─────────────┘               │              │  │ Dupont female         │
│   Geekworm G469                 │              │  │ connectors            │
│   ┌─────────────┐               │              │  │ (detachable)          │
│   │  GND (free) │──── black ────│  GND         │  │                       │
│   │  GPIO 18    │──── green ────│  DIN (data)  │  ┘                       │
│   └─────────────┘               └──────────────┘                          │
│                                                                            │
│   5V from terminal block (not G469) — G469 Pin 2/4 are occupied.         │
│   All wires terminate in Dupont female for plate removal.                 │
│   See docs/LED_STATUS_SPEC.md for color codes and config.                │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘


POWER BUTTON WIRING (Pi 5 J2 header — NOT GPIO):
┌────────────────────────────────────────────────────────────────────────────┐
│                                                                            │
│   Pi 5 J2 header (2-pin, near USB-C port)                                 │
│      │                                                                     │
│      └──────────────┐  (22 AWG, 2 wires)                                  │
│                     │                                                      │
│              ┌──────┴──────┐                                               │
│              │   BUTTON    │                                               │
│              │  (NO, IP67  │                                               │
│              │  momentary) │                                               │
│              └──────┬──────┘                                               │
│                     │                                                      │
│                     └──────────────► J2 Pin 2                              │
│                                                                            │
│   This is a dedicated hardware power header, NOT a GPIO pin.              │
│   Active low — button shorts the two J2 pins together.                    │
│                                                                            │
│   Brief press (halted) = power on                                         │
│   Brief press (running) = clean shutdown                                  │
│   Long press (3s, running) = enter maintenance mode                       │
│   Hold ~10s (frozen) = force power off                                    │
│                                                                            │
│   Single button handles power control AND maintenance mode.               │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘


RAIN GAUGE WIRING (UART):
┌────────────────────────────────────────────────────────────────────────────┐
│                                                                            │
│   Hydreon RG-15              Geekworm G469 / TB1                          │
│   ┌──────────────┐           ┌─────────────┐                              │
│   │  VCC         │───────────│  12V (TB1)  │  (7-24V input range)        │
│   │  GND         │───────────│  GND (TB1)  │                              │
│   │  TX (out)    │───────────│  GPIO 15/RX │  RS232 TTL 3.3V             │
│   │  RX (in)     │───────────│  GPIO 14/TX │  RS232 TTL 3.3V             │
│   └──────────────┘           └─────────────┘                              │
│                                                                            │
│   No level shifter needed. RG-15 signal is 3.3V TTL.                     │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘


SHT40 TEMPERATURE/HUMIDITY SENSOR (I2C):
┌────────────────────────────────────────────────────────────────────────────┐
│                                                                            │
│   SHT40 (I2C addr 0x44)     Geekworm G469                                │
│   ┌──────────────┐           ┌─────────────┐                              │
│   │  VCC         │───────────│    3V3      │                              │
│   │  GND         │───────────│    GND      │                              │
│   │  SDA         │───────────│  GPIO 2/SDA │                              │
│   │  SCL         │───────────│  GPIO 3/SCL │                              │
│   └──────────────┘           └─────────────┘                              │
│                                                                            │
│   STEMMA QT to bare wire cable (200mm). Inside enclosure.                │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘


DS18B20 WATERPROOF TEMPERATURE PROBE (1-Wire):
┌────────────────────────────────────────────────────────────────────────────┐
│                                                                            │
│   3.3V (Pin 17) ──[4.7kΩ]──┬── GPIO 4 (Pin 7, 1-Wire data)               │
│                             │                                              │
│                             │   ┌───────────────────────┐                  │
│                             ├───│  DS18B20 Waterproof    │                  │
│                             │   │  Temperature Probe     │                  │
│                             │   │  (stainless, 1m cable) │                  │
│   GND (Pin 39) ─────────────┼───│                        │                  │
│                    │   │  OUTSIDE enclosure     │                           │
│                    │   │  (through PG9 gland)   │                           │
│                    │   └───────────────────────┘                           │
│                    │                                                       │
│                    └── Pull-up resistor on Geekworm G469 terminals        │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘
```

---

## PoE Camera Connection

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         POE CAMERA CONNECTION                               │
└─────────────────────────────────────────────────────────────────────────────┘

INSIDE ENCLOSURE                    │    OUTSIDE ENCLOSURE
                                    │
┌─────────────────┐                 │    ┌─────────────────────────────────┐
│  Raspberry Pi 5 │                 │    │      ANNKE C1200 PoE            │
│                 │                 │    │      CAMERA (IP67)              │
│   ┌─────────┐   │  ┌───────────┐  │    │                                 │
│   │Ethernet │◄──┼──│LINOVISION │──┼────┼──► Camera via Cat6 outdoor     │
│   │  Port   │   │  │PoE Switch │  │    │    (factory-sealed housing)    │
│   └─────────┘   │  │(uplink)   │  │    │                                 │
│                 │  └───────────┘  │    │   [Built-in IR LEDs]           │
└─────────────────┘    │            │    │                                 │
                  PoE port          │    └─────────────────────────────────┘
                       │            │
                       │ Cat6       │
                       ▼            │
              ┌─────────────────┐   │
              │ CNLINKO         │◄──┘
              │ Ethernet        │
              │ Bulkhead (IP67) │
              │ (enclosure wall)│
              └─────────────────┘

CABLE DETAILS:
- Cat6 outdoor shielded cable (UV-resistant jacket)
- CNLINKO weatherproof ethernet bulkhead at enclosure wall (IP67)
- Apply dielectric grease to outdoor connections
- Secure cable to pole with UV-resistant cable ties
```

---

## Complete Enclosure Layout

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    ENCLOSURE INTERNAL LAYOUT (Top View)                     │
└─────────────────────────────────────────────────────────────────────────────┘

    ┌─────────────────────────────────────────────────────────────────────┐
    │ [Gore Vent]              [Puck Antenna]              [Gore Vent]    │
    │                          (12mm hole)                                 │
    │                                                                     │
    │  ┌──────────────────────────────────────────────────────────────┐  │
    │  │                        DIN RAIL                               │  │
    │  │  ┌──────────┐  ┌────────┐  ┌──────┐  ┌──────────────────┐   │  │
    │  │  │ PI STACK │  │LINOVIS.│  │ RELAY│  │  DDR-60G-5/12    │   │  │
    │  │  │ (2 HATs) │  │PoE Sw  │  │MODULE│  │  FUSE  │  TB1    │   │  │
    │  │  └──────────┘  └────────┘  └──────┘  └──────────────────┘   │  │
    │  └──────────────────────────────────────────────────────────────┘  │
    │                                                                     │
    │  ┌────────────────┐                                                │
    │  │  LTE MODEM     │                                                │
    │  │  + EXVIST mPCIe│                                                │
    │  │  (Velcro)      │                                                │
    │  └────────────────┘                                                │
    │                                                                     │
    │  [○]     [●]        [CNLINKO]   [SP13]    [PG9]   [PG9]           │
    │  LED    Power      PoE cam     12V in    Rain    DS18B20          │
    │  RGB    Button     (IP67)      power     gauge   probe            │
    │                                                                     │
    └─────────────────────────────────────────────────────────────────────┘

LEGEND:
[○] = WS2812B RGB LED (light pipe or diffused window)
● = Power button (panel mount, IP67 momentary, Pi 5 J2 header)
    Brief press = power on/off, long press (3s) = maintenance mode
[CNLINKO] = Weatherproof ethernet bulkhead (IP67)
[SP13] = Weatherproof DC power bulkhead (IP68)
[PG9] = Cable gland for sensor cables
```

---

## Wire Color Code

| Wire Color | Purpose |
|------------|---------|
| **Red** | 12V positive (+) |
| **Black** | Ground / 12V negative (-) |
| **Yellow** | 5V (Pi power to relay module VCC) |
| **Blue** | GPIO signal -- relay IN1 (PoE switch) |
| **Green** | GPIO signal -- WS2812B data (GPIO 18) |

---

## Terminal Block Labels

Print and attach to terminal blocks:

```
TB1 - MAIN POWER
┌────┬────┬────┬────┬────┬────┐
│12+ │12+ │12+ │12- │GND │GND │
│ IN │CPU │CAM │ IN │    │    │
└────┴────┴────┴────┴────┴────┘
```

---

**PRINT THIS DOCUMENT - LAMINATE FOR FIELD USE**

**Document Version:** 3.5
**Last Updated:** December 4, 2026
**Changes from v3.4:**
- Removed the USB flash drive from the diagrams. It was removed from the build because of a boot fault (`build_notes/sukabumi/known_issues.md`, issue 1); captures are stored on the SD card.

**Changes from v3.3:**
- Replaced 3x 12V relay-driven panel-mount LEDs (R/Y/G on GPIO 17/27/22 via relay CH2-4) with single WS2812B NeoPixel RGB LED on GPIO 18 (5V, no relay needed)
- Relay channels CH2-CH4 now available for future use; only CH1 (PoE switch) remains active
- Updated enclosure layout, GPIO map, wire color code table, and power distribution to reflect single-LED approach
- Added reference to docs/LED_STATUS_SPEC.md for color codes and behavior

**Changes from v3.2:**
- Power button: updated J2 wiring to reflect soldered pigtail with Dupont female connectors and strain relief zip tie (bolt-through method deferred)

**Changes from v3.1:**
- Removed separate maintenance button (GPIO 23) — maintenance mode now triggered by long press (3s) on J2 power button
- Enclosure layout updated: 1 button (power) instead of 2
- Removed maintenance button wiring section

**Changes from v3.0:**
- Added external power button wired to Pi 5 J2 header (dedicated hardware power control, not GPIO)

**Changes from v2.0:**
- Replaced Planet IPOE-260-12V PoE injector with LINOVISION PoE Switch + Electronics-Salon relay
- Added DDR-60G-5 (12V→5V for Pi 5, hardwired) and DDR-60G-12 (12V→12V regulated for PoE switch)
- Renamed Pi-EzConnect → Geekworm G469
- Replaced M.2 SSD with SanDisk 256GB USB flash drive
- Replaced DFRobot SEN0575 I2C rain gauge with Hydreon RG-15 UART (GPIO 14/15)
- Added SHT40 temp/humidity sensor (I2C) and DS18B20 temperature probe (1-Wire)
- Replaced SMA bulkheads with Proxicast ANT-122-S02 puck antenna (12mm hole)
- Replaced cable glands with CNLINKO ethernet bulkhead and SP13 DC power bulkhead
