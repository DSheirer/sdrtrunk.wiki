# sdrtrunk User Manual

This manual describes sdrtrunk version **1.0** and later. Each chapter is a separate wiki page, also linked from the
sidebar. This page explains the key concepts and points you to the chapter that covers each feature.

New to sdrtrunk? Start with [Getting Started](Getting-Started).

## Contents

| Chapter | What it covers |
|---|---|
| 1. [Getting Started](Getting-Started) | Download, install drivers, first launch, calibration, first channel. |
| 2. [Primary Application Window](Primary-Application) | Menus, toolbar, spectrum and waterfall, audio panel, Now Playing, Calls, Streaming, Events, Map, Tuners tab, status bar. |
| 3. [Tuners & SDRs](Tuners) | Supported SDRs, driver setup, tuner editor, recording and network tuners, calibration, troubleshooting. |
| 4. [Playlist Editor](Playlist-Editor) | Playlists, channel configurations and every decoder's settings. |
| 5. [Aliases](Aliases) | Naming identifiers, and using aliases to control listening, recording, streaming and actions. |
| 6. [Streaming](Streaming) | Broadcastify, Rdio Scanner, Thinline Radio, OpenMHz, Icecast and Shoutcast streaming. |
| 7. [Radio Reference](Radio-Reference) | Importing systems, sites, talkgroups and agency channels from RadioReference.com. |
| 8. [Settings](Settings) | General, appearance, performance, tuner, audio codec, format, playback, recording, storage, database, map and web server settings. |
| 9. [Database and Web Server](Database-and-Web-Server) | The call, event and playlist database, backups, the web server and web API, and headless mode. |
| 10. [Icon Manager](Icon-Manager) | Standard and custom alias icons. |
| 11. [How-To Guides](How-To-Guides) | Step-by-step instructions for common tasks. |
| Appendix | [FAQ](FAQ), [Help / Support](Support), [Developers](Developing) |

## Concepts

### How sdrtrunk Works
sdrtrunk connects four building blocks:

1. **Tuners**: SDRs (or recordings) that capture a wide slice of radio spectrum. One SDR can supply many channels
   at the same time.
2. **Channels**: a channel configuration names a frequency (or frequencies) and the **decoder** used to decode it.
   When a trunking decoder sees a call, it automatically creates **traffic channels** to follow the call.
3. **Aliases**: names for the radio and talkgroup identifiers that the decoders produce. Aliases also decide what
   happens to each call: listen, record, stream, set priority or trigger an action.
4. **Outputs**: audio playback, recordings, event and message logs, and audio streams.

Channels, aliases and streaming configurations are stored together in a **playlist**, which you manage in the
[Playlist Editor](Playlist-Editor). Playlists, calls and decode events are stored in a
[database](Database-and-Web-Server#database).

### Where To Find Radio Signals
* **[RadioReference.com](https://www.radioreference.com)**: a crowd-sourced database of radio systems, sites,
  frequencies and talkgroups. With a [premium subscription](https://www.radioreference.com/premium/), you can import
  this data directly in the [Radio Reference](Radio-Reference) tab, and see nearby systems on the spectrum display
  and map.
* **[RTL-SDR.com](https://www.rtl-sdr.com/)**: news and a signal identification guide for the SDR hobby.
* **Explore**: tune a tuner manually, watch the spectrum and waterfall, and right-click a signal to work with it.

### Tuners & Software Defined Radios
An SDR captures a wide band of spectrum (for example, 10 MHz), and sdrtrunk decodes every channel inside that band
at the same time. Unlike a scanner, it doesn't have to pick one channel. sdrtrunk manages your SDRs as a pool and
automatically tunes them to cover the channels you start. See [Tuners & SDRs](Tuners).

### Channels and Decoders
A channel configuration holds everything needed to decode a channel: system/site/name labels, frequencies, the
**primary decoder** (e.g. P25 Phase 1, DMR, NBFM), optional **additional decoders** (e.g. MDC-1200 on an FM channel),
plus logging and recording options. See [Playlist Editor - Channels](Playlist-Editor#channels).

### Aliases
Radio protocols identify talkgroups and radios with numbers. An alias attaches a name, color and icon to one or more
identifiers, and also controls what sdrtrunk does with the matching calls:

* **Listen** or mute, and set the **priority** used when several calls compete for the speakers.
* **Record** the call audio.
* **Stream** the call audio to one or more streaming services.
* Run **actions**: beep, play an audio clip or run a script.

Aliases are grouped into **alias lists**, and each channel selects one alias list. See [Aliases](Aliases).

### Audio Playback
Decoded call audio is played on your computer's audio device in mono or stereo. Aliases control which calls play and
their priority. See [Primary Application - Audio Playback Panel](Primary-Application#audio-playback-panel) and
[Settings - Playback & Tones](Settings#playback--tones).

### Recording
* **Call audio recording** is turned on per alias. See [How To: Record Audio](How-To-Guides#how-to-record-audio).
* **Baseband I/Q, demodulated bitstream and MBE frame recordings** are turned on per channel. See
  [Playlist Editor - Recording](Playlist-Editor#recording-section).
* **Tuner (wideband) recordings** capture an SDR's entire bandwidth for later playback as a recording tuner. See
  [Tuners - Recording Tuners](Tuners#recording-tuners).

### Streaming
Call audio for selected aliases can be streamed to services such as Broadcastify Calls, Broadcastify Feeds,
Rdio Scanner, Thinline Radio, OpenMHz and Icecast/Shoutcast servers. See [Streaming](Streaming).
