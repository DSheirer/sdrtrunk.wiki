# sdrtrunk

sdrtrunk is a cross-platform Java application for decoding, monitoring, recording and streaming analog and digital
radio communications using Software Defined Radios (SDR). It can trunk-track multiple radio systems at once across
several SDR tuners, or decode from wideband baseband recordings, and it can play back, record and stream the
decoded call audio.

![The sdrtrunk primary application window decoding a P25 trunked radio system](images/application_overview.png "sdrtrunk Primary Application Window")

## Where To Start

| If you want to... | Read |
|---|---|
| Install and run sdrtrunk for the first time | [Getting Started](Getting-Started) |
| Learn how sdrtrunk works and find a feature | [User Manual](User-Manual) |
| Follow step-by-step instructions for a common task | [How-To Guides](How-To-Guides) |
| Set up your SDR tuners | [Tuners & SDRs](Tuners) |
| Get help or report a problem | [Help / Support](Support) and [FAQ](FAQ) |
| Build sdrtrunk from source | [Developers](Developing) |

## Supported Radio Protocols

| Protocol | Description |
|---|---|
| **AM** | AM demodulator with squelch, for aviation and other AM voice channels. |
| **APCO-25 Phase 1** | P25 C4FM and simulcast (LSM) decoder with automatic trunked channel following. |
| **APCO-25 Phase 2** | Phase 2 TDMA traffic channels, followed from a Phase 1 (FDMA) or Phase 2 (TDMA) control channel. |
| **dPMR** | dPMR (ETSI TS 102 658) 6.25 kHz simplex and repeater channels: voice, calling and called party IDs, status, short data and GPS positions. |
| **DMR** | DMR conventional and trunked (Tier III, Capacity Plus, Capacity Max, Connect Plus) systems, including talker aliases and text messages. |
| **NXDN** | NXDN 4800 and 9600 conventional and trunked systems (including Type-D). |
| **TETRA** | TETRA trunked mode (TMO) downlink control and traffic channels with automatic call following, and direct mode (DMO). |
| **EDACS Extended Addressing** | EDACS Extended Addressing (EA) trunked systems with automatic traffic channel following and ProVoice digital voice. |
| **Yaesu System Fusion (YSF)** | YSF repeater and simplex channels: DN and VW voice, callsigns, Digital Group ID (DG-ID) and GPS positions. |
| **Motorola Type II** | Motorola Type II (SmartNet/SmartZone) trunked systems with automatic following of analog voice calls. |
| **MPT-1327** | MPT-1327 trunked radio signaling with automatic traffic channel following. |
| **LTR-Standard** | Logic Trunked Radio (LTR) signaling. |
| **LTR-Net** | LTR-Net trunked radio signaling. |
| **Passport** | Passport trunked radio signaling. |
| **NBFM** | Narrowband FM demodulator with noise squelch and optional CTCSS/DCS tone squelch. |

The following additional decoders work alongside an NBFM (or LTR) channel:

| Protocol | Description |
|---|---|
| **CTCSS / DCS** | Continuous Tone Coded Squelch (CTCSS) and Digital Coded Squelch (DCS). |
| **Fleetsync II** | ANI, acknowledge, status, paging and GPS bursts. |
| **LJ1200** | LoJack data bursts on 173.075 MHz (US). |
| **MDC-1200** | MDC-1200 ANI bursts. |
| **Morse Code ID (CW)** | Morse code (CW) station IDs sent by repeaters and base stations. |
| **Pager** | POCSAG (512, 1200 and 2400 baud) and FLEX (1600, 3200 and 6400) pages. |
| **Tait 1200** | Tait CCDI GPS location bursts. |

Digital voice (P25, DMR, NXDN, TETRA, EDACS ProVoice, YSF and dPMR) requires the JMBE audio library. TETRA voice needs JMBE
version 3.1.0 or later, and EDACS ProVoice needs JMBE version 3.0.0 or later. sdrtrunk can build it for you; see
[Settings - Audio Codecs](Settings#audio-codecs).

## Supported Software Defined Radios

* **Airspy**: R1, R2, Mini, Discovery HF+
* **bladeRF**: all models, up to 122 MHz sample rate
* **Funcube Dongle**: Pro, Pro+
* **HackRF**: One, Pro, Jawbreaker, RAD1O
* **HydraSDR**: RFOne
* **LimeSDR**
* **RTL-2832**: E4000, FC0012, FC0013, FC2580, R820T, R820T2, R828D tuners
* **SDRplay**: RSP1, RSP1A, RSP1B, RSP2, RSPduo, RSPdx
* **Network tuners**: rtl_tcp servers
* **Recording tuners**: sdrtrunk (.wav) and SDRSharp (.iq) baseband recordings

See [Tuners & SDRs](Tuners) for driver setup and calibration.

## Requirements

sdrtrunk is released as a self-contained application bundle with its own Java runtime. You don't have to install Java.
Download, unzip and run the launch script.

Application bundles are available for 64-bit:

* **Linux**: x86-64 and ARM (aarch64)
* **macOS**: Intel (x86-64) and Apple Silicon (aarch64)
* **Windows**: x86-64 and ARM (aarch64)

Download the latest release from the [GitHub Releases](https://github.com/DSheirer/sdrtrunk/releases) page.

---
Nominative use of protocol names is for identification only. Registered trademarks are the property of their
respective owners. This application uses components from [JIDE Software](http://www.jidesoft.com).
