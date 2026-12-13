# Playlist Editor
The playlist editor is where you set up everything that sdrtrunk decodes. A **playlist** holds your channel
configurations, aliases and streaming configurations. Playlists are stored in the
[database](Database-and-Web-Server#database). The editor has five tabs:

| Tab | Purpose | Documentation |
|---|---|---|
| **Playlists** | Create, copy, import, export and select playlists. | [Playlists](#playlists) (this page) |
| **Channels** | Create channel configurations, choose decoders, start and stop decoding. | [Channels](#channels) (this page) |
| **Aliases** | Name talkgroups and radios, and control listening, recording, streaming and actions. | [Aliases](Aliases) |
| **Streaming** | Set up audio streaming services. | [Streaming](Streaming) |
| **Radio Reference** | Import systems, talkgroups and channels from RadioReference.com. | [Radio Reference](Radio-Reference) |

For step-by-step instructions, see the [How-To Guides](How-To-Guides).

<!-- TOC -->
* [Opening the Playlist Editor](#opening-the-playlist-editor)
* [Playlists](#playlists)
* [Channels](#channels)
  * [Channel Table](#channel-table)
  * [Channel Configuration Editor](#channel-configuration-editor)
  * [Source Section](#source-section)
  * [Decoder Section](#decoder-section)
  * [Additional Decoders Section](#additional-decoders-section)
  * [Logging Section](#logging-section)
  * [Recording Section](#recording-section)
<!-- TOC -->

## Opening the Playlist Editor
Open the playlist editor from **Tools > Playlist Editor**, or with the **Playlist** toolbar button in the main
window.

## Playlists
The **Playlists** tab lists the playlists in the [database](Database-and-Web-Server#database), with the number of
**Channels** and **Aliases** in each and when it was last **Modified**. Only one playlist is active at a time. The
**Selected** column marks the active playlist. Changes are saved to the database automatically.

The first time you run a version of sdrtrunk that stores playlists in the database, your existing playlist files
(`.xml`) are imported. sdrtrunk no longer writes playlist files, so the files are left as they were.

* **Select**: makes the selected playlist active. All decoding channels stop, the current playlist is unloaded, and
  the selected playlist is loaded.
* **New**: creates a new, empty playlist.
* **Clone**: makes a copy of the selected playlist under a new name.
* **Rename**: renames the selected playlist.
* **Import**: imports a playlist file (`.xml`) as a new playlist. The file isn't changed.
* **Export**: saves the selected playlist to a playlist file (`.xml`), for example to share it or to use it with an
  older version of sdrtrunk.
* **Delete**: deletes the selected playlist from the database. Playlist files are not deleted.

If the database isn't available at start-up, no playlist is loaded. sdrtrunk loads the playlist (and auto-starts its
channels) when the database connects. Database [backups](Settings#database) include your playlists.

**Tip:** clone your playlist before making big changes, so that you have a backup. See
[How To: Create a Copy of Your Playlist](How-To-Guides#how-to-create-a-copy-of-your-playlist).

## Channels
A channel configuration contains everything needed to decode a channel: labels, frequencies, the decoder and its
settings, the alias list, and logging and recording options.

![Channels tab](images/channel_editor.png "Channels")

### Channel Table
* **Search**: filters the table by system, site, name or protocol.
* **View Channels**: **All** channels, only channels that are **Playing**, or only **Auto-Start** channels.
* Columns: **System**, **Site**, **Name**, **Frequency**, **Protocol**, **Playing** (check mark while decoding),
  **Auto-Start** and **Alias List**.

Buttons:
* **New**: creates a channel. Choose the decoder from the menu. **P25 Phase 2** has a submenu: *Trunked System - FDMA
  Phase 1 Control Channel*, *Trunked System - TDMA Phase 2 Control Channel*, or *Individual Phase 2 Channel*.
* **Clone**: copies the selected channel, for example to add another frequency with the same settings.
* **Delete**: deletes the selected channel. If it's decoding, you are asked to stop it first.

![The New channel menu](images/channel_new_menu.png "New Channel Menu")

### Channel Configuration Editor
Select a channel in the table to edit it in the lower panel.

* **System**: an optional system label, used to group channels. Channels that monitor different sites of the same
  system should use the **same** system name. Duplicate call detection depends on it (see
  [Settings - Call Management](Settings#call-management)).
* **Site**: an optional site label.
* **Name**: the channel name.
* **Auto-Start**: starts the channel automatically when sdrtrunk starts.
* **Start Order**: the order in which auto-start channels start.
* **Alias List**: the alias list used for this channel's calls and events. See [Aliases](Aliases).
* **New Alias List**: creates a new alias list and selects it.
* **Auto-Add Talker Aliases** (P25, DMR and NXDN): adds each decoded talker alias to the alias list
  as a radio alias in the **Talker Alias** group, named with the talker alias, and renames it when the radio's talker
  alias changes. Only radio aliases in that group are renamed: move an alias out of the group to keep a name of your
  own. Takes effect when the channel is (re)started.
* **Play / Stop**: starts or stops decoding.
* **Save**: saves your changes.
* **Reset**: discards your unsaved changes.

### Source Section
* **Frequency (MHz)** or **Frequencies (MHz)**: the channel frequency, for example `460.5`. Trunking decoders (P25,
  DMR, NXDN, TETRA, Motorola Type II, MPT-1327) accept several frequencies. Click **Add** for another field, and **Remove** to delete one.
  List the control channel and its alternates, and sdrtrunk moves through them until it finds an active control
  channel.
* **Frequency Rotation Delay (ms)**: how long sdrtrunk stays on each listed frequency before moving to the next
  while looking for an active channel.
* **Preferred Tuner**: optionally, the tuner to use for this channel. It is used when it is available and can cover
  the frequency. Otherwise, another tuner is used.

### Decoder Section
The decoder section depends on the protocol you chose for the channel.

#### Common Settings for Digital Voice Decoders (P25, DMR, NXDN)
* **Max Traffic Channels**: the maximum number of traffic channels the decoder may create at once. Raise it up to the
  number of channels at the site if your computer can handle the extra processing.
* **Ignore Data Calls**: don't create traffic channels for data calls.
* **Ignore Encrypted Calls**: don't create a traffic channel when the call grant says the call is encrypted.
* **AMBE/IMBE Audio**:
  * **Comfort Noise Volume**: the level of comfort noise inserted during silent audio frames, from 0.0 (none) to 1.0.
  * **Tone Volume**: the volume of decoded tones (DTMF, Knox and other tone frames), from 0.0 (none) to 1.0.
  * **AGC**: automatic gain control to even out call audio volume.
  * **Use Legacy Tone Levels**: uses the tone levels from earlier sdrtrunk versions.

Digital voice needs the [JMBE audio library](Settings#audio-codecs).

#### P25 Phase 1
Use this decoder for P25 Phase 1 conventional channels and trunked control channels, **including P25 Phase 2 systems
that use an FDMA (Phase 1) control channel**. sdrtrunk follows Phase 2 traffic channels automatically.

* **Modulation**: **C4FM** for repeaters and non-simulcast trunked systems. **LSM** for simulcast trunked systems.

#### P25 Phase 2
Use this decoder for P25 systems with a TDMA (Phase 2) control channel, or to monitor one Phase 2 traffic channel.

* **WACN**, **System** and **NAC**: needed only to decode an *individual* Phase 2 channel. When sdrtrunk follows calls
  from a control channel, it detects these values automatically.

![P25 Phase 2 decoder](images/channel_editor_p25p2.png "P25 Phase 2 Decoder")

#### DMR

![DMR decoder](images/channel_editor_dmr.png "DMR Decoder")

* **Ignore CRC Checksums (RAS)**: for systems that use Restricted Access System (RAS) CRC masking.
* **Use Compressed Talkgroups**: only for Hytera Tier III trunked systems.
* **Logical Channel Number (LCN) to Frequency Map**: required for Connect Plus and Tier III systems that don't
  broadcast actual frequencies. Each entry maps an **LCN** to a **Frequency** (the **IDs (TS1/TS2)** column shows the
  logical slot numbers). Use **Add** and **Delete** to edit the map.

#### dPMR
Use this decoder for a dPMR (ETSI TS 102 658) 6.25 kHz channel: a dPMR446 simplex channel, or a conventional
repeater output (Mode 1 and Mode 2). It decodes voice, the calling and called party IDs, status messages, short data and
slow data text, and GPS positions. sdrtrunk doesn't follow calls on dPMR Mode 3 trunked systems: their control
channel messages are listed as events only.

* **AMBE Audio**: the same **Comfort Noise Volume**, **Tone Volume**, **AGC** and **Use Legacy Tone Levels**
  controls as the [other digital voice decoders](#common-settings-for-digital-voice-decoders-p25-dmr-nxdn).

dPMR audio needs the [JMBE audio library](Settings#audio-codecs). The *To* identifier is the called party (a
talkgroup or a radio) and the *From* identifier is the calling party. Messages and events show each 24-bit address
as its decimal value followed by the 7 character dialled form, for example `1806845(1234567)`, where a `*` in the
dialled form marks a talkgroup. Aliases use the decimal value (0 to 16,777,215). GPS positions sent by the radio are
plotted on the [map](Primary-Application#map). Alias dPMR calls with **Called Party** and **Radio ID** identifiers in
the [alias editor](Aliases).

#### NXDN

![NXDN decoder](images/channel_editor_nxdn.png "NXDN Decoder")

* **Mode**: **4800** or **9600** baud, or **TYPE D**.
* **Talker Alias Encoding**: the character set used for talker aliases, for example UTF-8 (Latin/English) or BIG5
  (Taiwan).
* **Channel to Frequency Map**: optional channel number to downlink frequency map for channel-mode systems. Leave it
  empty for Direct Frequency Access (DFA) systems.

#### TETRA
Use this decoder for a TETRA base station downlink (trunked mode) control channel, or for a direct mode (DMO) channel.

* **Mode**: **Trunked (Base Station Downlink)** for a TETRA network's main control carrier. sdrtrunk follows calls
  onto other traffic carriers automatically. **Direct Mode (DMO)** for radio-to-radio direct mode channels.
* **Speech Codec**: **TETRA ACELP (Standard)** for most networks, or **AMR 4.75 kbps**. TETRA audio needs JMBE
  version 3.1.0 or later. See [JMBE Audio Library](Settings#audio-codecs).
* **Max Traffic Channels**: the maximum number of traffic carriers followed at the same time. Each traffic channel
  follows the calls on all four timeslots of its carrier.
* **Ignore: Data Calls** / **Encrypted Calls**: don't follow data calls, or calls that the grant marks as encrypted.

TETRA radio and talkgroup identifiers (SSI) can be aliased with the **TETRA** protocol in the [alias editor](Aliases).

#### EDACS Extended Addressing
Use this decoder for EDACS Extended Addressing (EA) wideband (9600 baud) control channels. sdrtrunk follows calls onto
traffic channels automatically. EDACS Standard and Networked addressing, narrowband and SCAT systems are not
supported.

* **LCN Frequencies**: EDACS control channels refer to channels by logical channel number (LCN), so sdrtrunk needs
  the frequency of each LCN. Enter one frequency per line, LCN 1 first, in Hz (`851175000`) or MHz with a decimal
  point (`851.175`). Leave a line empty for an LCN that isn't used. Lines that aren't a frequency are shown in red.
  When you [import an EDACS system from Radio Reference](Radio-Reference), the list is filled in from the site
  frequencies.
* **Voice Mode**: **Auto (Analog/Digital by grant)** (default) plays each call as analog or ProVoice according to the
  channel grant. **Analog (NBFM)** or **ProVoice (Digital)** treats every call as that type.
* **Traffic Channels**: the maximum number of traffic channels the decoder may create at once.
* **ProVoice Voice Marker (hex)**: ProVoice voice frames carry a 4 digit marker value, and frames without it (the
  signaling at the start and end of a transmission) aren't played. The default `2175` is common, but your system may
  use a different value. The marker of each frame is shown in a traffic channel's decoded messages, so you can read
  the value for your system there. Leave it empty to play every frame.
* **ESK**: turn on for a system that uses EDACS Security Key (ESK).

ProVoice audio needs JMBE version 3.0.0 or later. See [JMBE Audio Library](Settings#audio-codecs).

#### Yaesu System Fusion (YSF)
Use this decoder for a Yaesu System Fusion (C4FM) amateur radio repeater output or simplex channel. It decodes voice in
both DN (half rate, V/D mode) and VW (full rate, Voice FR mode) modes, the source and destination callsigns, the
Digital Group ID (DG-ID) and GPS positions. YSF channels are conventional, so there are no traffic channels to follow.

* **AMBE/IMBE Audio**: the same **Comfort Noise Volume**, **Tone Volume**, **AGC** and **Use Legacy Tone Levels**
  controls as the [other digital voice decoders](#common-settings-for-digital-voice-decoders-p25-dmr-nxdn). Tone
  Volume applies only to DN mode audio.

YSF audio needs the [JMBE audio library](Settings#audio-codecs). Calls are shown with the talking
station's callsign as the *From* identifier and the DG-ID (0 to 127) as the *To* talkgroup. Most repeaters use
DG-ID 0. GPS positions sent by the radio are plotted on the [map](Primary-Application#map). Alias YSF calls with a
**Callsign** or a **Digital Group ID (DG-ID)** identifier in the [alias editor](Aliases).

#### Motorola Type II
Use this decoder for Motorola Type II (SmartNet and SmartZone) 3600 baud control channels. sdrtrunk follows analog
voice calls onto traffic channels automatically. Digital (APCO-25) voice calls on a Type II system are listed as
events and aren't played. Encrypted (SECURENET) group calls are listed as encrypted and aren't followed.

* **Bandplan**: the band plan the system uses to turn channel numbers into frequencies: **800 MHz Rebanded**,
  **800 MHz Domestic**, **800 MHz Splinter**, **800 MHz International**, **800 MHz Intl Splinter**, **900 MHz** or
  **Other Band Trunking**.
* **Traffic Channels**: the maximum number of traffic channels the decoder may create at once.
* **Site (0 = any)**: the site number of the site that this channel is for. A control channel frequency can be
  received from a neighboring site that reuses it. When the site is set and the control channel announces another
  site, the calls of that site are not followed. 0 (the default) follows the calls of any site. When you import a
  site from [Radio Reference](Radio-Reference), **Import Site ID** sets it for you.
* **Analog De-emphasis**: de-emphasis for the traffic channel audio, from **None** to **Heavy (750 µs)**. The default
  is **Medium (150 µs)**. More de-emphasis removes more hiss but makes voices duller.
* **Base Freq (MHz)**, **Spacing (kHz)** and **Lowest Channel**: only for **Other Band Trunking** (for example VHF or
  UHF systems). The base frequency is the frequency of the lowest channel number. Calls aren't followed on these
  systems yet.

The traffic channel audio is filtered to remove the 150 baud low-speed data that is sent under the voice, which is
otherwise heard as a buzz between words.

Motorola Type II talkgroups are shown without the four status bits (emergency, patch, multi-select and encrypted), so
an alias for a talkgroup also matches its emergency and patched calls.

#### NBFM

![NBFM decoder](images/channel_editor_nbfm.png "NBFM Decoder")

* **Channel Bandwidth**: 7.5, 12.5 or 25.0 kHz. Most modern channels are 12.5 kHz.
* **De-emphasis**: restores flat audio from a pre-emphasized FM signal.
* **High-pass Audio Filter (300 Hz)**: removes DC offset and sub-audible signaling (CTCSS/DCS tones) from the audio.
* **Automatic Level Control**: tries to make each transmission the same volume.
* **Talkgroup To Assign**: a talkgroup number (1 to 65,535) attached to every call on this channel, so that you can
  use aliases to record and stream NBFM audio. See
  [How To: Use Aliases with the NBFM Decoder](How-To-Guides#how-to-use-aliases-with-the-nbfm-decoder).
* **Squelch Decoder Type**: **None**, **CTCSS** or **DCS**. With CTCSS or DCS, choose the tone or code. Audio passes
  only when the matching tone or code is present.

NBFM uses a noise squelch that you adjust in the main window's **Channel** tab. See
[How To: Set Up and Use NBFM Squelch](How-To-Guides#how-to-set-up-and-use-nbfm-squelch).

#### AM

![AM decoder](images/channel_editor_am.png "AM Decoder")

* **Channel Bandwidth**: 3.0 to 25.0 kHz.
* **Squelch Threshold**: the signal level (dB) that opens the squelch.
* **Squelch Auto-Track**: adjusts the squelch threshold automatically to follow the noise floor.
* **Talkgroup To Assign**: a talkgroup number attached to every call, for use with aliases.

#### MPT-1327

![MPT-1327 decoder](images/channel_editor_mpt1327.png "MPT-1327 Decoder")

* **Channel Map**: the channel number to frequency map for the system.
* **Channel Map Editor**: create or edit channel maps. See the [FAQ](FAQ#how-do-i-recover-the-channel-map-for-an-mpt-1327-system)
  for help working out an unknown channel map.
* **Max Traffic Channels**: see above.
* **Call Timeout Seconds**: the maximum time a traffic channel stays open. A traffic channel normally closes when the
  system signals the end of the call. This timeout closes it if that signaling is missed.

The decoder is designed for weak and noisy control channels:

* **Soft decision decoding**: the 1200 baud FFSK signaling is detected coherently, with symbol timing and carrier
  phase re-locked at each sync. A codeword that fails its CRC is repaired, when possible, by flipping its least
  reliable bits.
* **Sync tolerance**: once locked, the decoder accepts a sync with up to 2 bit errors at the expected position, and
  coasts over up to 4 codewords with a missed sync before it drops lock. Gaps in decoding appear in the **Messages**
  tab as **Sync loss** messages that give the number of bits that weren't decoded.
* **Frequency correction**: the decoder measures the channel's frequency offset at each control channel sync and
  requests a correction. The channel walks gradually to the signal's center frequency, and the **Channel** tab shows
  the remaining offset as the **Decoder** correction. The measurements also adjust the tuner's PPM when
  [Auto-Adjust PPM](Tuners#auto-adjust-ppm) is enabled.
* **Symbol display**: the **Channel** tab shows the demodulated bits as two bands, at +PI/2 (1 bits) and -PI/2 (0
  bits). See [Channel Tab](Primary-Application#channel-tab).

#### LTR and LTR-Net

![LTR decoder](images/channel_editor_ltr.png "LTR Decoder")

* **Direction**: **OSW** decodes the repeater output (repeater to radios, the default). **ISW** decodes the repeater
  input (radios to repeater).

#### Passport
The Passport decoder has no extra settings.

### Additional Decoders Section
Additional decoders decode digital bursts carried in the audio of an analog channel. They are available on NBFM, LTR
and LTR-Net channels:

* **Digital Coded Squelch (DCS)**: decodes DCS codes (NBFM).
* **Fleetsync II**: ANI, status and GPS bursts.
* **LJ1200 173.075**: LoJack bursts on 173.075 MHz (NBFM).
* **MDC1200**: MDC-1200 ANI bursts.
* **Morse Code ID (CW)**: Morse code (CW) station IDs (NBFM). See
  [How To: Decode Morse Code Station IDs (CWID)](How-To-Guides#how-to-decode-morse-code-station-ids-cwid).
* **Pager (POCSAG/FLEX)**: POCSAG and FLEX pages (NBFM). See
  [How To: Decode Pagers (POCSAG and FLEX)](How-To-Guides#how-to-decode-pagers-pocsag-and-flex).
* **Tait 1200**: Tait GPS bursts (NBFM).

### Logging Section
Event and message logs are written to the event log folder (**File > Open Folder > Channel Event Logs**).

![Logging and recording sections](images/channel_editor_logging_recording.png "Logging and Recording")

* **Call Events**: logs the events shown in the Now Playing **Events** tab.
* **Decoded Messages**: logs the messages shown in the Now Playing **Messages** tab.
* **Traffic Channel Call Events** / **Traffic Channel Decoded Messages**: the same, for traffic channels created by
  this channel.

### Recording Section
**Call audio recording is controlled by aliases, not here.** See [How To: Record Audio](How-To-Guides#how-to-record-audio).
These options record data for troubleshooting and analysis:

* **Baseband I/Q (.wav)**: the channel's raw I/Q samples.
* **Demodulated Bitstream (.bits)**: the demodulated bits (digital decoders). Open them with the
  [Message Recording Viewer](Primary-Application#message-recording-viewer).
* **MBE Audio CODEC Frames (.mbe)**: the IMBE/AMBE voice frames in JSON format (digital voice decoders).
* **Traffic Channel ...**: the same recordings for traffic channels created by this channel.

---
The Aliases, Streaming and Radio Reference documentation used to be on this page. It now has its own pages:
[Aliases](Aliases), [Streaming](Streaming), [Radio Reference](Radio-Reference) and [How-To Guides](How-To-Guides).
