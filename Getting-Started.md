# Getting Started

This page takes you from download to listening to your first decoded radio channel. sdrtrunk is a stand-alone
application bundle that includes its own Java runtime, so there is nothing to install. Download it, unzip it and run
it.

<!-- TOC -->
* [1. Download the Application Bundle](#1-download-the-application-bundle)
* [2. Unzip the Application Bundle](#2-unzip-the-application-bundle)
* [3. Install SDR Drivers](#3-install-sdr-drivers)
* [4. Launch sdrtrunk](#4-launch-sdrtrunk)
* [5. First Launch: Vector Calibration](#5-first-launch-vector-calibration)
* [6. Calibrate Your Tuner(s)](#6-calibrate-your-tuners)
* [7. Set Up Audio Playback](#7-set-up-audio-playback)
* [8. Install the JMBE Audio Library (Digital Voice)](#8-install-the-jmbe-audio-library-digital-voice)
* [9. Create Channels and Start Decoding](#9-create-channels-and-start-decoding)
* [Next Steps](#next-steps)
<!-- TOC -->

## 1. Download the Application Bundle
1. Open the [GitHub Releases](https://github.com/DSheirer/sdrtrunk/releases) page.
2. Select the latest release.
3. Expand the **Assets** section at the bottom of the release.
4. Download the bundle for your computer:

| Operating System | Asset name starts with |
|---|---|
| Linux, x86 64-bit | `sdr-trunk-linux-x86_64` |
| Linux, ARM 64-bit (e.g. Raspberry Pi 4/5) | `sdr-trunk-linux-aarch64` |
| macOS, Intel | `sdr-trunk-osx-x86_64` |
| macOS, Apple Silicon (M1 and later) | `sdr-trunk-osx-aarch64` |
| Windows, x86 64-bit | `sdr-trunk-windows-x86_64` |
| Windows, ARM 64-bit | `sdr-trunk-windows-aarch64` |

## 2. Unzip the Application Bundle
Unzip (or untar) the bundle into a folder of your choice using your operating system's built-in tools or an archive
utility such as [7-Zip](https://www.7-zip.org/).

## 3. Install SDR Drivers
sdrtrunk talks to most SDRs through LibUsb. Before launching, install the drivers or udev rules for your SDR(s), as
described in [Tuners - SDR Driver Setup](Tuners#sdr-driver-setup):

* **Windows**: most dongles need the WinUSB driver installed with [Zadig](https://zadig.akeo.ie/). SDRplay devices
  need the SDRplay API.
* **Linux**: install the udev rules files for your SDR(s) so that your user account can access the device.
* **macOS**: SDRplay devices need the SDRplay API. See the [FAQ](FAQ#macos) for macOS security prompts.

## 4. Launch sdrtrunk

<details open><summary>Linux / macOS</summary>

Open a terminal, change to the unzipped application folder, and run:

```
./bin/sdr-trunk
```

On macOS you may need to approve the bundled `java` and `sdr-trunk` executables in **System Settings > Privacy &
Security** the first time you launch. See the [FAQ](FAQ#macos).
</details>

<details open><summary>Windows</summary>

Open a command prompt, change to the unzipped application folder, and run:

```
bin\sdr-trunk.bat
```
</details>

**Tip:** you can also double-click the launch script in your file manager. Launching from a terminal or command
prompt is better while you get started, because any startup errors stay visible instead of closing with the window.

## 5. First Launch: Vector Calibration
On the first launch, sdrtrunk runs a short **vector calibration**. It benchmarks your CPU's SIMD instructions and
picks the fastest signal-processing implementation for your computer. Let it finish. It runs again only when a new
release adds calibrations. See [Settings - Performance](Settings#performance).

## 6. Calibrate Your Tuner(s)
**Do this before you try to decode anything.** Inexpensive SDR dongles have frequency error (PPM) and need gain
adjustment. Uncalibrated tuners are the number one cause of "it doesn't decode" problems. Follow
[Tuners - Calibrating SDR Tuners](Tuners#calibrating-sdr-tuners). Once a channel is decoding, the tuner editor's
**Optimize Gain** button can choose the gain for you (see [Tuners - Optimize Gain](Tuners#optimize-gain)).

![Tuners tab showing a HydraSDR tuner and its editor](images/tuner_manager.png "Tuners Tab")

## 7. Set Up Audio Playback
sdrtrunk uses your computer's default audio output and usually works without changes. If you hear nothing, choose
the audio device under **File > Settings... > Playback & Tones** and click **Test**. See
[Settings - Playback & Tones](Settings#playback--tones).

## 8. Install the JMBE Audio Library (Digital Voice)
Digital voice protocols (P25, DMR, NXDN, TETRA, EDACS ProVoice, YSF and dPMR) need the JMBE audio library, which is not included in the bundle. sdrtrunk
can download and build it for you: open **File > Settings... > Audio Codecs** and click
**Create Library**. See [Settings - Audio Codecs](Settings#audio-codecs).

## 9. Create Channels and Start Decoding
Everything sdrtrunk decodes is defined in a **playlist** of channels and aliases, which you manage in the
[Playlist Editor](Playlist-Editor). You can either:

* **Import from Radio Reference** (premium subscription required): search for your area and create channel
  configurations and talkgroup aliases automatically. See
  [How To: Import Trunked Systems from Radio Reference](How-To-Guides#how-to-import-trunked-systems-from-radio-reference).
* **Create a channel manually**: see [How To: Set Up a Channel](How-To-Guides#how-to-set-up-a-channel).

Click **Play** on a channel, then watch it in the **Now Playing** tab of the main window.

## Next Steps
* Read the [User Manual](User-Manual) to understand playlists, channels, aliases, recording and streaming.
* Use the [How-To Guides](How-To-Guides) for step-by-step setup tasks.
* If you get stuck, check the [FAQ](FAQ) and the [Help / Support](Support) page.
