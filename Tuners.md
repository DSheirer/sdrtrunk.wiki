# Tuners and Software Defined Radios (SDR)

<!-- TOC -->
* [Supported SDRs](#supported-sdrs)
* [How sdrtrunk Uses Tuners](#how-sdrtrunk-uses-tuners)
* [SDR Driver Setup](#sdr-driver-setup)
* [Tuners Tab](#tuners-tab)
  * [Tuner Table](#tuner-table)
  * [Tuner Editor](#tuner-editor)
  * [Frequency, PPM and Sample Rate](#frequency-ppm-and-sample-rate)
  * [Tuner-Specific Controls](#tuner-specific-controls)
* [Recording Tuners](#recording-tuners)
* [Network Tuners (rtl_tcp)](#network-tuners-rtl_tcp)
* [Preferred Tuners](#preferred-tuners)
* [Calibrating SDR Tuners](#calibrating-sdr-tuners)
  * [Calibrating Tuner PPM](#calibrating-tuner-ppm)
  * [Auto-Adjust PPM](#auto-adjust-ppm)
  * [Calibrating Tuner Gain](#calibrating-tuner-gain)
  * [Optimize Gain](#optimize-gain)
* [SDRplay RSP Tuners](#sdrplay-rsp-tuners)
* [Troubleshooting](#troubleshooting)
<!-- TOC -->

## Supported SDRs

| SDR | Notes |
|---|---|
| Airspy R1, R2, Mini | Bias-T supported. |
| Airspy Discovery HF+ | Bias-T supported. |
| bladeRF | All models, sample rates up to 122 MHz. |
| Funcube Dongle Pro / Pro+ | Bias-T supported. |
| HackRF One, Pro, Jawbreaker, RAD1O | |
| HydraSDR RFOne | R828D tuner, up to 10 MHz sample rate, Bias-T. |
| LimeSDR | |
| RTL-2832 dongles | E4000, FC0012, FC0013, FC2580, R820T/R820T2 and R828D tuners. |
| SDRplay RSP1, RSP1A, RSP1B, RSP2, RSPduo, RSPdx | Requires the SDRplay API. |
| rtl_tcp server | See [Network Tuners](#network-tuners-rtl_tcp). |
| Baseband recordings | sdrtrunk `.wav` and SDRSharp `.iq`. See [Recording Tuners](#recording-tuners). |

## How sdrtrunk Uses Tuners
An SDR captures a block of spectrum as wide as its sample rate, and sdrtrunk can decode any number of channels inside
that block at the same time. sdrtrunk manages your tuners as a pool. When a channel starts, including a traffic
channel created by a trunking decoder, sdrtrunk finds a tuner that can cover the frequency. Once a tuner is supplying
channels, sdrtrunk controls its center frequency and keeps all of its channels in range.

* **Startup**: sdrtrunk claims every supported SDR it finds, unless you have disabled that SDR.
* **Hot-plug**: on Linux and macOS, SDRs plugged in while sdrtrunk is running are detected and added automatically.
  On Windows, restart sdrtrunk after plugging in a new SDR.
* **Disabling**: a disabled SDR stays disabled across restarts. Some RTL-2832 dongles don't report a unique serial
  number, so moving one to a different USB port can change which dongle the setting applies to.
* **Edges and DC spike**: sdrtrunk avoids placing channels at the very edges of a tuner's bandwidth (filter roll-off)
  and on the center DC spike, where signal quality suffers.

## SDR Driver Setup
sdrtrunk uses LibUsb to talk to most SDRs. If your SDR already works with other SDR software on your computer, it
will usually work with sdrtrunk.

<details open><summary>Windows</summary>

* RTL-2832, Airspy, HackRF, HydraSDR and similar USB dongles need the **WinUSB** driver, installed with
  [Zadig](https://zadig.akeo.ie/). See also [RTL-SDR's Zadig articles](https://www.rtl-sdr.com/tag/zadig/).
* SDRplay RSP devices need the [SDRplay API](https://www.sdrplay.com/softwarehome/) (also installed with SDRuno).

</details>

<details open><summary>Linux</summary>

Install the udev rules file for each SDR you use into `/etc/udev/rules.d/`, then reload the rules (or reboot) and
reconnect the SDR. The rules files are in the sdrtrunk source repository under
[src/main/resources](https://github.com/DSheirer/sdrtrunk/tree/master/src/main/resources):

* `52-airspy.rules`, `52-airspyhf.rules`
* `52-hydrasdr.rules`
* `53-hackrf.rules`
* `65-limesdr.rules`
* `88-nuand-bladerf.rules`
* `funcube-dongle.rules`
* `rtl-sdr.rules`

Make sure the user account that runs sdrtrunk is allowed to access the devices (usually the `plugdev` group).

SDRplay RSP devices need the [SDRplay API](https://www.sdrplay.com/api/).

</details>

<details open><summary>macOS</summary>

USB SDRs normally work without extra drivers. SDRplay RSP devices need the [SDRplay API](https://www.sdrplay.com/api/).
See the [FAQ](FAQ#how-can-i-use-sdrplay-receivers-on-macos) if sdrtrunk doesn't find your RSP device.

</details>

## Tuners Tab
The **Tuners** tab in the main window lists your tuners. Select a tuner to open its editor on the right.

![Tuners tab with a HydraSDR selected](images/tuner_manager.png "Tuners Tab")

### Tuner Table
* **Status**: **Enabled** (in use), **Disabled** (turned off by you), or **Error** (a problem must be fixed before
  the tuner can be used).
* **Class**: the tuner family, for example RTL-2832, Airspy or HydraSDR.
* **Type**: the specific model or tuner chip.
* **Frequency**: the current center frequency.
* **Channels**: how many channels the tuner is supplying. **(LOCKED)** means the tuner is supplying channels, so its
  frequency and sample rate can't be changed until those channels stop.

Buttons below the table:
* **Add Recording Tuner**: adds a baseband recording as a tuner. See [Recording Tuners](#recording-tuners).
* **Add Network Tuner**: adds an rtl_tcp server as a tuner. See [Network Tuners](#network-tuners-rtl_tcp).
* **Remove Tuner**: removes the selected recording or network tuner.

### Tuner Editor

![Tuner editor buttons](images/tuner_editor_buttons.png "Tuner Editor Buttons")

* **Tuner** and **Status**: the selected tuner and its serial number.
* **Info**: shows information about the device.
* **Enable / Disable**: turns sdrtrunk's use of the tuner on or off. The setting is saved.
* **Record**: starts or stops a wideband baseband recording of the tuner. While recording, the editor shows the file
  size and path. Recordings roll over to a new file at 4 GB. See [Recording Tuners](#recording-tuners).
* **View Spectrum**: shows this tuner in the main window's spectral display.
* **New Spectrum Display**: opens this tuner in a separate spectrum window. You can open several windows for the same
  tuner, each zoomed to a different area.
* **Restart Tuner**: shown only when the tuner has an **Error** status. It tries to restart the tuner.

### Frequency, PPM and Sample Rate

![Tuner frequency control, PPM and sample rate](images/tuner_frequency_control.png "Tuner Frequency Control")

* **Frequency (MHz)**: the center frequency.
  **Minimum** and **Maximum** show the tuning range. You can tune manually only when the tuner isn't supplying
  channels. The message *Channel(s) active - frequency and sample rate controls are locked* tells you it is.
* **PPM**: frequency error correction in parts-per-million. See [Calibrating Tuner PPM](#calibrating-tuner-ppm).
* **Average Channel Error**: the average frequency error measured by the decoders that support auto-PPM.
* **Enable decoder(s) to auto-adjust PPM**: see [Auto-Adjust PPM](#auto-adjust-ppm).
* **Sample Rate**: the tuner's sample rate, which sets how much spectrum it covers. Higher sample rates cover more
  channels but need more CPU and USB bandwidth.

### Tuner-Specific Controls
Below the common controls, each tuner type has its own controls, such as gain mode and gain stages (LNA, mixer, IF,
master/linearity/sensitivity), AGC, **Bias-T** power for an external amplifier, and clock settings. See
[Calibrating Tuner Gain](#calibrating-tuner-gain) and [Optimize Gain](#optimize-gain).

## Recording Tuners
A recording tuner plays back a wideband baseband recording as if it were a live tuner. You can decode channels from
it, view its spectrum, and set up new channels offline. This is useful to capture an event and decode it later,
or to troubleshoot a decoding problem.

* **Create a recording**: click **Record** in a tuner's editor. The file format (sdrtrunk `.wav` or SDRSharp `.iq`) is
  set in [Settings - Recording](Settings#recording).
* **Add a recording tuner**: click **Add Recording Tuner** and select the file. sdrtrunk reads the center frequency
  from the file name; enter it yourself if it can't. The recording tuner stays available across restarts until you
  remove it.
* **Supported formats**: baseband recordings made by sdrtrunk (WAV, 16-bit I/Q) and SDRSharp `.iq` recordings.

## Network Tuners (rtl_tcp)
sdrtrunk can use an SDR attached to another computer through an **rtl_tcp** server.

![The Add Network Tuner dialog](images/add_network_tuner_dialog.png "Add Network Tuner")

1. Start `rtl_tcp` on the computer that has the SDR. For example: `rtl_tcp -a 0.0.0.0 -p 1234`.
2. In sdrtrunk's **Tuners** tab, click **Add Network Tuner**.
3. Select the **Type** (`rtl-tcp`), and enter the server's **Host**, **Port** and an initial **Frequency (Hz)**.
4. Click **Add**. The network tuner appears in the tuner table and can be used like a local tuner.

Network bandwidth limits the usable sample rate. A reliable wired network connection is recommended.

## Preferred Tuners
In a channel configuration, you can choose a **Preferred Tuner** for that channel (see
[Playlist Editor - Source Section](Playlist-Editor#source-section)). sdrtrunk uses that tuner if it is available and
can cover the channel's frequency. Otherwise, it picks another tuner.

## Calibrating SDR Tuners
**Calibrate every tuner before you try to decode signals.** Frequency error and badly set gain are the most common
causes of poor decoding.

### Calibrating Tuner PPM
Inexpensive SDRs have oscillator error that shifts every frequency slightly, and the error changes as the SDR warms
up. To correct it:

1. Click **View Spectrum** to show the tuner in the main window.
2. Let the SDR run for a few minutes so its temperature stabilizes.
3. Tune to a strong signal with a known, accurate frequency, in the same band you plan to decode. US NOAA weather
   radio (162.400 to 162.550 MHz) and P25 control channels are good references. The signal doesn't need to be in the
   center of the display.
4. Zoom in (mouse wheel) until you can clearly read the signal against the frequency scale.
5. Adjust **PPM** up or down until the signal is centered on its known frequency.

You can also adjust PPM while channels are decoding, if signals drift away from their channel overlays.

### Auto-Adjust PPM
Digital decoders such as P25 and DMR, and the MPT-1327 decoder, measure their channel's frequency error. With **Enable decoder(s) to auto-adjust PPM**
checked, sdrtrunk averages these measurements and adjusts the tuner's PPM periodically to keep it calibrated.
Auto-PPM only works if the tuner is calibrated well enough for the decoder to lock onto the signal in the first place,
so calibrate manually first.

### Calibrating Tuner Gain
Too little gain hides weak signals. Too much gain overloads the SDR, raises the noise floor and creates false signals.
To set gain:

1. Turn off automatic gain and set the gain controls to their minimum.
2. Watch the spectral display while you slowly increase gain.
3. Keep increasing gain while the signals rise above the **noise floor** (the baseline level where there are no
   signals).
4. Stop when the noise floor starts rising along with the signals. Back off a step if strong signals start
   producing spurious signals elsewhere in the spectrum.

### Optimize Gain
**Optimize Gain**, in the gain section of the tuner editor, can do this for you. It steps through the tuner's manual
gain settings and chooses the lowest gain that gives the channels that are active on the tuner their best
signal-to-noise ratio, without overloading the tuner, then saves that gain.

1. Start a channel on the tuner that has a steady signal, such as a trunked system's control channel.
2. Click **Optimize Gain**. The status beside the button shows the progress. It takes up to about a minute, and
   decoding can be disrupted while it runs. Click **Cancel** to stop it.
3. When it finishes, the editor shows the chosen gain and the result.

Optimize Gain is available for Airspy, bladeRF, Funcube Dongle Pro+, HackRF, HydraSDR, LimeSDR, RTL-SDR and SDRplay
RSP tuners.

## SDRplay RSP Tuners

### Setting Gain on RSP Tuners
SDRplay recommends turning on **AGC** and setting the gain to **maximum**. If the overload indicator flashes, lower the
gain one step at a time until it stops.

### SDRplay RSPduo
The RSPduo can run as a single tuner (up to 10 MHz sample rate) or as two tuners (each up to 2 MHz). Choose the mode in
[Settings - Tuners](Settings#tuners) (**RSPduo selection mode**), or from the RSPduo tuner
editor. Restart sdrtrunk after changing it.

* **Single Tuner 1** or **Single Tuner 2**: one tuner, using either antenna port.
* **Dual Tuner**: both tuners.

### SDRplay on macOS
See the [FAQ](FAQ#how-can-i-use-sdrplay-receivers-on-macos).

## Troubleshooting

### Dropped Samples at High Sample Rates (Airspy, HydraSDR and others)
Running a USB SDR at a high sample rate (for example, 10 MHz) can exceed what some CPU, USB port or hub combinations
can sustain. When samples are dropped, the waterfall shows horizontal lines extending out from signals, and decoding
suffers. In this screenshot, the lines from the signal at 451.250 MHz are caused by dropped samples:

![Waterfall showing horizontal lines caused by dropped samples](images/airspy_dropped_samples.png "Dropped Samples")

The same computer and Airspy, plugged into a USB port that can sustain the full 10 MHz sample rate:

![Waterfall with no dropped samples](images/airspy_full_sample_rate.png "No Dropped Samples")

You can confirm dropped samples with the Airspy command-line tool `airspy_rx`. In the first run below, the Airspy is on
an unpowered USB 3 hub and averages 9.9767 MSPS (about 23,000 samples dropped per second). In the second run, it is
plugged directly into the computer and delivers the full 10.0 MSPS:

![airspy_rx console output comparing a USB hub and a direct USB port](images/airspy_rx_console_test.png "airspy_rx Test")

**Fixes:**
* Try each USB port on your computer to find one that sustains the full sample rate.
* Use a powered USB hub, or a dedicated USB add-in card.
* Lower the sample rate.
* An older or slower computer may not be able to keep up at the highest sample rates.
