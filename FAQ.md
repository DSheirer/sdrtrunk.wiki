# Frequently Asked Questions (FAQ)

<!-- TOC -->
* [General](#general)
  * [Nothing decodes, or decoding is poor. What should I check first?](#nothing-decodes-or-decoding-is-poor-what-should-i-check-first)
  * [Why do I see calls but hear no audio on P25, DMR, NXDN, TETRA, EDACS, YSF or dPMR?](#why-do-i-see-calls-but-hear-no-audio-on-p25-dmr-nxdn-tetra-edacs-ysf-or-dpmr)
  * [My aliases don't show up for calls. Why?](#my-aliases-dont-show-up-for-calls-why)
  * [What does "Audio segment detected with NO to identifiers" mean?](#what-does-audio-segment-detected-with-no-to-identifiers-mean)
* [Launching sdrtrunk](#launching-sdrtrunk)
  * [macOS](#macos)
* [Tuners](#tuners)
  * [What does "Unable to source channel from preferred tuner" mean?](#what-does-unable-to-source-channel-from-preferred-tuner-mean)
  * [What does "No Tuner Available" mean?](#what-does-no-tuner-available-mean)
  * [How do I set the gain on SDRplay RSP tuners?](#how-do-i-set-the-gain-on-sdrplay-rsp-tuners)
  * [How can I use SDRplay receivers on macOS?](#how-can-i-use-sdrplay-receivers-on-macos)
* [Decoders](#decoders)
  * [How do I recover the channel map for an MPT-1327 system?](#how-do-i-recover-the-channel-map-for-an-mpt-1327-system)
<!-- TOC -->

## General

### Nothing decodes, or decoding is poor. What should I check first?
1. **Tuner calibration**: correct the tuner's PPM error and set its gain. See
   [Calibrating SDR Tuners](Tuners#calibrating-sdr-tuners). This fixes most problems.
2. **Decoder settings**: for P25, choose **LSM** modulation for simulcast systems and **C4FM** for everything else.
3. **Signal quality**: select the channel in Now Playing and open the **Channel** tab. The demodulated symbols should
   form tight, separate horizontal bands. See [Channel Tab](Primary-Application#channel-tab).
4. **Dropped samples**: horizontal lines spreading out from signals in the waterfall mean the SDR is dropping samples.
   See [Troubleshooting](Tuners#troubleshooting).

### Why do I see calls but hear no audio on P25, DMR, NXDN, TETRA, EDACS, YSF or dPMR?
Digital voice needs the JMBE audio library. See
[How To: Install the JMBE Audio Library](How-To-Guides#how-to-install-the-jmbe-audio-library). TETRA voice needs
JMBE 3.1.0 or later and EDACS ProVoice needs JMBE 3.0.0 or later. Also check:
* The call isn't **ENCRYPTED**.
* EDACS: the channel's **ProVoice Voice Marker** matches the system. See
  [Playlist Editor - EDACS](Playlist-Editor#edacs-extended-addressing).
* Motorola Type II: only analog voice calls are played. Digital (APCO-25) voice calls are listed as events.
* The alias has **Listen** turned on.
* Audio isn't muted (the speaker button in the [audio panel](Primary-Application#audio-playback-panel)).
* The correct playback device is selected ([Playback/Tones](Settings#playback--tones)).

### My aliases don't show up for calls. Why?
The channel's **Alias List** must be the alias list that holds your aliases. Check the identifier type and protocol
too, for example **APCO-25 Talkgroup** for a P25 talkgroup. Use **View By: Identifier** in the
[Aliases](Aliases#view-by-identifier) tab to check your identifiers.

### What does "Audio segment detected with NO to identifiers" mean?
sdrtrunk decoded enough voice frames to make an audio segment (a call), but didn't decode any of the messages that
carry the call's radio or talkgroup identifiers. This usually means poor reception or decode quality.

## Launching sdrtrunk

### macOS
macOS may block the bundled `java` and `sdr-trunk` executables because they aren't from an identified developer.

**macOS 13.5.1 and later:**
1. Download and unzip the sdrtrunk bundle.
2. In Terminal, change to the bundle's `bin` folder and run `./java`. It is blocked.
3. Open **System Settings > Privacy & Security** and scroll down. You'll see a notice that *"java" was blocked from
   use because it is not from an identified developer*. Click **Allow Anyway** and authenticate.
4. Do the same for `./sdr-trunk`. If you get another notice about Java, click **Open**.

**macOS 13.4 and earlier:** in the bundle's `bin` folder, right-click `java`, choose **Open**, and accept the prompt.

## Tuners

### What does "Unable to source channel from preferred tuner" mean?
```
INFO  i.g.d.s.t.m.TunerManager - Unable to source channel [851187500] from preferred tuner [RTL2832 SDR/R820T 00000001] - searching for another tuner
```
A channel configuration names a **Preferred Tuner**, and sdrtrunk couldn't get the channel (often a traffic channel)
from that tuner. Either:

1. The preferred tuner is already tuned elsewhere and can't fit the new channel within its bandwidth together with its
   current channels. sdrtrunk tries other tuners. If none can tune it, the event shows **NO TUNER AVAILABLE**. Add
   another tuner, or raise the tuner's sample rate if it supports more.
2. The preferred tuner isn't connected anymore. Choose a different preferred tuner in the channel configuration.

### What does "No Tuner Available" mean?
No enabled tuner can cover the channel's frequency together with the channels it's already supplying. For example, a
10 MHz wide tuner centered for channels near 455 MHz can't also cover a channel at 465 MHz. Add a tuner, raise the
sample rate, or decode fewer channels that are spread far apart.

### How do I set the gain on SDRplay RSP tuners?
SDRplay recommends turning on **AGC** and setting the gain to **maximum**. If the **Gain Overload** indicator lights,
lower the gain until it stops.

### How can I use SDRplay receivers on macOS?
**SDRplay API 3.12 and later:** the macOS API (version 3.15, released May 2024) works with sdrtrunk with no extra
steps. If you installed an older API, download and install the current one.

If sdrtrunk logs `Discovered [0] RSP devices from SDRplay API` with an RSP connected, the SDRplay API service may
not be running. Load and check it:
```
$ cd /Library/SDRplayAPI/3.15.0
$ launchctl load plist/com.sdrplay.service.plist
$ launchctl list | grep sdrplay
-	78	com.sdrplay.service
```

**SDRplay API 3.11 and earlier:** create a symbolic link with the file name that Java expects, then restart sdrtrunk:
```
sudo ln -s /usr/local/lib/libsdrplay_api.so /usr/local/lib/libsdrplay_api.dylib
```

## Decoders

### How do I recover the channel map for an MPT-1327 system?
MPT-1327 control channels refer to traffic channels by **logical channel number** (1 to 1023). sdrtrunk needs a
channel map to convert channel numbers into frequencies. If you only know the control channel frequency, first set up
a channel to monitor it, and use the **Events** tab to note the channel numbers used in call events. sdrtrunk reports
that it doesn't know the frequency, but you only need the numbers for now. Then find the frequencies, using one or more
of these methods:

**Option 1: look up the license.**
1. Find the system operator's license (for example, from the FCC) and list every licensed frequency, including the
   control channel.
2. Create MPT-1327 channels on each of these frequencies and run them.
3. At the end of each call, the system sends CLEAR messages that tell radios to return to the control channel, by its
   channel number. That gives you your first confirmed number-to-frequency pair: the control channel.
4. Keep watching the control channel's call events, and match each call's channel number with the frequency that
   becomes active.

**Option 2: watch the spectrum.**
1. Watch the control channel's **Events** tab for channel grants.
2. Watch the spectrum for a channel that becomes active at the same time.
3. Create an MPT-1327 channel on that frequency to capture its CLEAR messages.
4. You now have the number-to-frequency pair for that traffic channel and for the control channel.

**Option 3: find neighbor control channels.**
Larger systems have several sites, each with its own control channel, and they usually share one channel map.
1. List every control channel frequency you can find.
2. Decode the control channel messages, and list the neighbor site control channel numbers they announce.
3. Sort both lists in numeric order. They often line up and give you several number-to-frequency pairs.
4. If they don't line up, the system probably uses overlapping channel ranges (see below).

#### Building the Channel Map
**UHF (around 450 MHz):** a common map starts at 450.000 MHz:
* Base: 450.0000 or 450.0125 MHz
* First: 1
* Last: 1023
* Step: 12500 Hz

**VHF (150 to 180 MHz):** VHF licenses usually don't follow a clean 12.5 kHz raster. Systems often divide the channel
numbers into several ranges with different base frequencies (often in blocks of 100 or 200) to map the numbers onto
their licensed frequencies. Some systems use other spacings, such as 20 kHz. For example:

| Range | Base | First | Last | Step |
|---|---|---|---|---|
| 1 | 150.000000 | 1 | 199 | 12500 |
| 2 | 150.006250 | 200 | 399 | 12500 |

Together, these ranges reach any frequency on a 6.25 kHz raster:
* 150.00000 = channel 1
* 150.00625 = channel 200
* 150.01250 = channel 2
* 150.01875 = channel 201

Once you know one pair, for example channel 215 = 152.6875 MHz, start with:
* Base: 152.6875
* First: 215
* Last: 1023
* Step: 12500

Then monitor the system. If a traffic channel has only static, the map is wrong for that channel number. Lower
**Last** to just below that number. Ranges often follow a pattern such as 1-199, 200-399, 400-599.

A range can be extended downward without changing its frequencies: base 152.6750 with first channel 214 maps channel
215 to the same 152.6875 MHz. Use this to test whether lower channel numbers belong to the same range.

A spreadsheet helps: calculate frequencies from channel numbers for different base frequencies, steps and ranges. If
you've recovered several pairs and still can't work out the map, ask for help on the
[support forums](Support) or on Radio Reference.
