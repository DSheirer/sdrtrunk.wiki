# Primary Application Window
The primary application window is where you watch spectrum activity, listen to calls and monitor the channels that
are decoding.

<!-- TOC -->
* [Overview](#overview)
* [Menus](#menus)
* [Spectral and Waterfall Display](#spectral-and-waterfall-display)
  * [Display Settings Panel](#display-settings-panel)
  * [Spectrum and Waterfall Context Menu](#spectrum-and-waterfall-context-menu)
  * [Zooming and Panning](#zooming-and-panning)
  * [Radio Reference Hover Candidates](#radio-reference-hover-candidates)
* [Audio Playback Panel](#audio-playback-panel)
* [Now Playing](#now-playing)
  * [Decoding Channels Table](#decoding-channels-table)
  * [Choosing Table Columns](#choosing-table-columns)
  * [Details Tab](#details-tab)
  * [Events Tab](#events-tab)
  * [Messages Tab](#messages-tab)
  * [Channel Tab](#channel-tab)
* [Map](#map)
* [Tuners](#tuners)
* [Playlist Editor](#playlist-editor)
* [Streaming Status Panel](#streaming-status-panel)
* [Resource Status Panel](#resource-status-panel)
* [Message Recording Viewer](#message-recording-viewer)
<!-- TOC -->

# Overview
From top to bottom, the window contains:

* **Menu bar**: File, View and Screen Capture.
* **Spectral display and waterfall**: the frequency content of the selected tuner, with overlays for decoding
  channels.
* **Audio playback panel**: the call audio that is currently playing.
* **Tabbed views**:
  * **Now Playing**: the decoding channels and details about the selected channel.
  * **Map**: GPS positions reported by radios, and Radio Reference tower sites.
  * **Tuners**: your SDRs and their settings.
  * **Playlist Editor**: a shortcut that opens the [Playlist Editor](Playlist-Editor).
* **Streaming status panel** (optional): audio streaming activity.
* **Resource status panel**: CPU, memory and disk use.

![The primary application window](images/application_overview.png "Primary Application Window")

# Menus

![The File menu](images/menu_file.png "File Menu")

**File** menu
* **Reports**
  * **Processing Diagnostic Report**: creates a report of the state of the decoding channels and processing
    threads. Attach it when you report a performance or decoding problem.
  * **Thread Dump Report**: creates a Java thread dump for troubleshooting a frozen or unresponsive application.
* **Exit**: shuts down sdrtrunk.

![The View menu](images/menu_view.png "View Menu")

**View** menu
* **Playlist Editor**: opens the [Playlist Editor](Playlist-Editor).
* **Application Log Files**: opens a file browser at the application log folder.
* **Audio Recordings**: opens a file browser at the recordings folder.
* **Channel Event Log Files**: opens a file browser at the event log folder.
* **Icon Manager**: opens the [Icon Manager](Icon-Manager).
* **Message Recording Viewer (.bits)**: opens the [Message Recording Viewer](#message-recording-viewer).
* **Screen Captures**: opens a file browser at the screen capture folder.
* **User Preferences**: opens the [User Preferences](User-Preferences) editor.
* **Tuners**: selects which tuner is shown in the spectral display.
* **Disable Spectrum & Waterfall**: turns off the spectral display and waterfall and stops their FFT processing. Use
  **View > Tuners** to turn them back on.
* **Show Now Playing Channel Details**: shows or hides the Details/Events/Messages/Channel tabs below the Now
  Playing table.
* **Show Streaming Status**: shows or hides the [Streaming Status Panel](#streaming-status-panel).
* **Show Resource Status**: shows or hides the [Resource Status Panel](#resource-status-panel).

**Screen Capture** (keyboard shortcut **Alt+C**) saves a screenshot of the main window to the screen capture folder.
Use **View > Screen Captures** to find it.

# Spectral and Waterfall Display
The upper panel shows the selected tuner's spectrum: the current frequency content on top, and the waterfall
(recent history) below. Channels you are decoding, and traffic channels created by trunking decoders, appear as
overlays. Hover the mouse to read the frequency under the cursor.

![The spectral display and waterfall](images/spectral_waterfall_panel.png "Spectral and Waterfall Display")

## Display Settings Panel
Click the settings icon in the upper-right corner of the spectral display to open the **Display Settings** panel.
It closes automatically when the mouse leaves it, unless you pin it open with the pin icon. All settings are
remembered across restarts.

![The display settings panel](images/spectral_display_settings_full.png "Display Settings Panel")

* **Source**
  * **Tuner**: the tuner shown in the display.
* **Display**
  * **Spectrum / Waterfall**: show or hide each section.
  * **Pause**: freezes the waterfall so you can inspect a signal that has already gone by.
  * **Theme**: the color theme for the spectrum and waterfall, including high-contrast, monochrome and color-blind
    friendly palettes (Classic, Dark, Medium, Light, Green Phosphor, Amber, Grayscale, High Contrast Dark/Light,
    Viridis, Cividis, Inferno).
  * **dB Scale**: shows the decibel scale.
* **FFT**
  * **Size**: FFT size and the resulting frequency resolution (Hz per bin). Larger sizes show finer detail but use
    more CPU.
  * **Window**: the FFT window function. Some windows reduce "splatter" from strong signals.
  * **Frame Rate**: spectral updates per second. Lower values use less CPU.
  * **Averaging**: smooths the spectrum over successive FFTs, from **Fast** (no averaging) to **Slow**.
  * **Peak Hold**: keeps the peak level of each frequency bin.
* **Channels**
  * **Show**: which channel overlays to draw (for example, all channels or only processing channels).
  * **Hover Details**: shows channel details when you hover over a channel overlay.
* **Radio Reference**
  * **Hover Candidates**: shows nearby Radio Reference systems and frequencies when you hover over a signal (see
    [below](#radio-reference-hover-candidates)).
  * **Nearby**: how many cached Radio Reference frequencies are within range of your location.

## Spectrum and Waterfall Context Menu
Right-click anywhere in the spectrum or waterfall to open the context menu. The items depend on what is under the
cursor:

![Right-click menu in the waterfall over a decoding channel](images/waterfall_context_menu.png "Waterfall Context Menu")

![Right-click menu in the spectrum away from any channel](images/spectral_display_context_menu.png "Spectrum Context Menu")

* **View/Edit: _channel_**: opens the channel under the cursor in the [Playlist Editor](Playlist-Editor).
* **Disable: _channel_**: stops a decoding channel.
* **Radio Reference**: Radio Reference systems or frequencies near the cursor (premium subscription and a saved
  location required).
* **Zoom**: selects a zoom level.
* **Pause Waterfall**: freezes the waterfall.

## Zooming and Panning
* **Zoom**: scroll the mouse wheel to zoom in and out around the frequency under the mouse.
* **Pan**: left-click and drag to scroll across a zoomed display.

## Radio Reference Hover Candidates
If you have a Radio Reference premium subscription and have set **My Location** (see [Map](#map)), sdrtrunk builds an
offline cache of nearby Radio Reference data in the background. When **Hover Candidates** is on, hovering over a
signal shows a card with candidate systems or frequencies near that frequency, ordered by distance from your
location.

# Audio Playback Panel
The audio panel shows the call that is playing: a single **MONO** channel, or **LEFT** and **RIGHT** channels when
your audio device is set up for stereo playback. The panel shows the alias of the call that is playing.

* **Speaker button**: click to mute or unmute all audio playback. A red, crossed-out speaker means muted.
* **M**: shown in a channel when it is muted.

Right-click the audio panel for the context menu:

![The audio playback panel context menu](images/audio_playback_context_menu.png "Audio Playback Context Menu")

* **Audio Playback Device ...**: opens [User Preferences - Playback/Tones](User-Preferences#playback--tones) to choose
  the output device.
* **Audio Volume**: a volume slider, shown when the audio device supports gain control.

# Now Playing
The Now Playing tab lists the channels that are decoding. Select a channel to see its details in the tabs below the
table. Use **View > Show Now Playing Channel Details** to hide or show those tabs.

![Now Playing tab](images/now_playing_decoding_channels.png "Now Playing - Decoding Channels")

## Decoding Channels Table
* **Status**: the state of the channel's decoder.
  * **ACTIVE**: decoding signaling.
  * **CALL**: an unencrypted voice call is in progress.
  * **CONTROL**: decoding a trunked system's control channel.
  * **DATA**: decoding a data transmission.
  * **ENCRYPTED**: an encrypted call is in progress.
  * **FADE**: nothing decoded for the last couple of seconds.
  * **IDLE**: no activity.
  * **RESET**: the channel is being reset for reuse.
  * **TEARDOWN**: a traffic channel's call has ended and the channel is shutting down.
* **Decoder**: the protocol decoder, for example `P25-1` or `DMR`.
* **From**: the calling radio identifier.
* **Talker**: the talker alias broadcast by the calling radio, when the system sends one (P25 and DMR).
* **Alias** (From): your alias for the calling radio.
* **To**: the called talkgroup or radio identifier.
* **Alias** (To): your alias for the called identifier.
* **Channel**: the logical channel number.
* **Frequency**: the channel frequency.
* **Channel Name**: the name from the channel configuration. Traffic channels created by trunking decoders show the
  name of their control channel's configuration, for example `T-Control`.

## Choosing Table Columns
Click **Columns** (upper-right of the table) to choose which columns are shown. Check or uncheck columns, use
**Move Up**/**Move Down** to reorder them, or drag column headers in the table. **Reset** restores the default
layout. The Events and Messages tabs have their own **Columns** buttons.

![The Now Playing columns editor](images/now_playing_columns_editor.png "Now Playing Columns")

## Details Tab
Shows the selected channel's **System**, **Site** and **Channel Name**, and a summary built by the decoder. For
trunked systems like P25, the summary includes the network (WACN/system/NAC), the current site and its control
channels, neighbor sites, and active talker aliases. Click **Refresh** to update it.

![Details tab](images/selected_channel_tabbed_view.png "Selected Channel - Details")

## Events Tab
Lists the events decoded on the selected channel, such as calls, registrations, affiliations and data calls.
To log events to a file, enable event logging in the channel configuration's [Logging](Playlist-Editor#logging-section)
section.

![Events tab](images/selected_channel_events_view.png "Selected Channel - Events")

* **Filters**: choose which event types are shown. Filters are specific to each protocol.
* **Clear**: removes the events from the table.
* **History**: how many events are kept in the table.
* **Columns**: choose which columns are shown.

Columns: **Time**, **Duration**, **Event**, **From**, **Talker**, **Alias**, **To**, **Alias**, **Channel**,
**Frequency** and **Details**. The timestamp format is set in
[User Preferences - Channel Events](User-Preferences#channel-events).

## Messages Tab
Lists every message decoded on the selected channel, with **Time**, **Protocol**, **Timeslot** (0 for non-TDMA
protocols) and **Message**. The **Filters**, **Clear**, **History** and **Columns** controls work the same as in the
Events tab. To log messages to a file, enable message logging in the channel configuration's
[Logging](Playlist-Editor#logging-section) section.

![Messages tab](images/selected_channel_messages_view.png "Selected Channel - Messages")

## Channel Tab
Shows the selected channel's own spectrum and signal quality:

* **Channel spectrum**: the channel's narrowband spectrum and waterfall, centered on the channel, with its bandwidth
  marked. The header shows the tuner PPM, the frequency corrections applied by the decoder, and the tuner, channel and
  decoder frequency offsets. Click the settings icon to adjust this display.
* **Demodulated symbols** (digital decoders): a plot of the demodulated symbols. Tight, well-separated horizontal
  bands indicate a clean signal. Smeared or overlapping bands indicate a weak signal, interference, simulcast
  distortion or the wrong modulation setting.
* **Audio squelch** (analog decoders such as NBFM): the noise squelch plot and controls. See
  [How To: Set Up and Use NBFM Squelch](How-To-Guides#how-to-set-up-and-use-nbfm-squelch).

![Channel tab showing a P25 channel spectrum and demodulated symbols](images/selected_channel_channel_view.png "Selected Channel - Channel")

# Map
The Map tab shows positions reported by radios over GPS-capable protocols (P25, DMR, Fleetsync, Tait, LoJack), plus
the locations of Radio Reference tower sites.

![Map tab](images/map_view_tab.png "Map")

* **My Location**: your saved location. Radio Reference features use it to sort nearby systems by distance.
  * **Set Current**: saves the center of the map as your location. You can also right-click the map and choose
    **Set My Location Here**.
  * **Center On**: centers the map on your location.
* **Zoom**: the map zoom level. You can also zoom with the mouse wheel and pan by dragging.
* **Radio Reference Sites**: shows Radio Reference tower sites on the map (premium subscription required). Hover over
  a site to see its frequencies.
* **Tracked entities table**: radios that have reported a position. Select one to see its track.
  * **Delete / Delete All**: removes the selected or all tracked entities.
  * **Clear Map**: clears plotted tracks.
  * **Replot All**: redraws all tracks.
  * **Follow**: keeps the map centered on the selected entity.
* **Track History Length**: how many positions are kept for each track.
* **Center on Selection**: centers the map when you select an entity.
* **Selected System** and position table: the time, latitude and longitude of each position in the selected track.

# Tuners
The Tuners tab lists your SDRs, and shows the editor for the selected tuner. See [Tuners & SDRs](Tuners).

# Playlist Editor
The **Playlist Editor** tab button opens the [Playlist Editor](Playlist-Editor) window.

# Streaming Status Panel
Turn this panel on with **View > Show Streaming Status**. It shows each enabled streaming configuration and the
progress of its uploads. Streaming is configured in the [Streaming](Streaming) tab of the Playlist Editor.

![The streaming status panel](images/streaming_status_panel.png "Streaming Status Panel")

* **Stream Type** and **Name**: the configuration.
* **Status**: connection status, for example *Connected*, *Disabled* or an error.
* **Queued**: completed calls waiting to be streamed.
* **Streamed/Uploaded**: calls that have been streamed or uploaded.
* **Duplicate Rejected**: calls the service rejected as duplicates, for example when another listener already
  uploaded the same call to Broadcastify Calls.
* **Aged Off**: calls dropped because they waited longer than the stream's maximum recording age. This happens when
  more call audio is assigned to a stream than it can keep up with.
* **Upload Error**: calls that failed to upload. Broadcastify can also reject calls when your computer's clock is
  wrong.

# Resource Status Panel
The bar at the bottom of the window shows **CPU** use, **Allocated Memory**, **Used Memory**, and the disk space used
by **Event Logs** and **Recordings**. Turn it on or off with **View > Show Resource Status**. The event log and
recording size thresholds are set in [User Preferences - Directories](User-Preferences#directories).

# Message Recording Viewer
**View > Message Recording Viewer (.bits)** opens a viewer for demodulated bitstream recordings (`.bits` files)
created with the channel **Demodulated Bitstream** recording option. Each protocol (DMR, NXDN, P25 Phase 1,
P25 Phase 2, TETRA and YSF) has its own tab. Use **Select...** to open a recording, then **Find** and **Message Filter** to search
the decoded messages, and the event tables to inspect decoder state and decode events. This tool is mostly useful
for troubleshooting and for developers.

![The message recording viewer](images/message_recording_viewer.png "Message Recording Viewer")
