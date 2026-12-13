# Primary Application Window
The primary application window is where you watch spectrum activity, listen to calls, browse call history and monitor
the channels that are decoding.

<!-- TOC -->
* [Overview](#overview)
* [Menus](#menus)
* [Toolbar](#toolbar)
* [Compact View](#compact-view)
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
* [Calls](#calls)
* [Streaming](#streaming)
* [Events](#events)
* [Map](#map)
* [Tuners](#tuners)
* [Status Bar](#status-bar)
* [Message Recording Viewer](#message-recording-viewer)
<!-- TOC -->

# Overview
From top to bottom, the window contains:

* **Menu bar**: File, View, Tools and Help.
* **Toolbar** (optional): buttons for the most used actions.
* **Spectral display and waterfall**: the frequency content of the selected tuner, with overlays for decoding
  channels.
* **Audio playback panel**: the call audio that is playing.
* **Tabbed views**:
  * **Now Playing**: the decoding channels and details about the selected channel.
  * **Calls**: the call history, with replay of recorded calls.
  * **Streaming**: the calls sent to each audio stream.
  * **Events**: the decode events from all channels.
  * **Map**: GPS positions reported by radios, and Radio Reference tower sites.
  * **Tuners**: your SDRs and their settings.
* **Status bar** (optional): streaming, tuner, channel, database and web server status, and CPU, memory and disk use.

![The primary application window](images/application_overview.png "Primary Application Window")

# Menus
**File** menu
* **Screen Capture** (**Alt+C**): saves a screenshot of the main window to the screen capture folder.
* **Open Folder**: opens a file browser at the **Application Logs**, **Audio Recordings**, **Channel Event Logs** or
  **Screen Captures** folder.
* **Settings...** (**Ctrl+,**, or **Cmd+,** on macOS): opens the [Settings](Settings) dialog.
* **Exit** (**Ctrl+Q**): shuts down sdrtrunk.

**View** menu
* **Compact View** (**Ctrl+Shift+C**): see [Compact View](#compact-view).
* **Toolbar**: shows or hides the [toolbar](#toolbar).
* **Auto-hide Menu Bar** (not on macOS): hides the menu bar until you press **Alt** or move the mouse to the top of
  the window.
* **Spectrum & Waterfall** (**Ctrl+Shift+S**): shows or hides the spectral display and waterfall. While hidden, they
  use no processing.
* **Now Playing Channel Details**: shows or hides the Details/Events/Messages/Channel tabs below the Now Playing
  table.
* **Status Bar**: shows or hides the [status bar](#status-bar).
* **Spectrum Tuner**: selects which tuner is shown in the spectral display, or **(none)**.

**Tools** menu
* **Playlist Editor**: opens the [Playlist Editor](Playlist-Editor).
* **Icon Manager**: opens the [Icon Manager](Icon-Manager).
* **Message Recording Viewer (.bits)**: opens the [Message Recording Viewer](#message-recording-viewer).
* **Reports**
  * **Processing Diagnostic Report**: creates a report of the state of the decoding channels and processing
    threads. Attach it when you report a performance or decoding problem.
  * **Thread Dump Report**: creates a Java thread dump for troubleshooting a frozen or unresponsive application.

**Help** menu
* **User Guide**: opens this wiki.
* **Report an Issue**: opens the sdrtrunk GitHub issues page.
* **About sdrtrunk**: the version, and system information.

# Toolbar
The toolbar has buttons for **Playlist** (opens the [Playlist Editor](Playlist-Editor)), **Settings**,
**Spectrum** (shows or hides the spectral display), **Capture** (screen capture), **Recordings** (opens the
recordings folder) and **Compact** (see [Compact View](#compact-view)). Right-click the toolbar to turn the button
labels on or off (**Show Labels**), or to hide it (**Hide Toolbar**). Turn it back on with **View > Toolbar**.

# Compact View
**View > Compact View** (**Ctrl+Shift+C**), or the **Compact** toolbar button, shrinks the window to the menu bar,
toolbar and audio playback panel, for when you only want to listen. The compact window remembers its own size and
position. Choose it again to return to the normal view.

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
  * **Frequency Markers**: marks each nearby Radio Reference frequency that no playlist channel decodes with a small
    triangle on the spectrum's frequency axis, faded with distance from your location. This includes every
    frequency of a trunked site, traffic channels too, unless the site is already in your playlist.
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
* **Settings (cog) button**: opens [Settings - Playback & Tones](Settings#playback--tones).
* **Volume**: a volume slider, shown when the audio device supports gain control. Double-click it to reset.
* Each channel shows its status (for example **MUTED**, or **REPLAY** when a call from the [Calls](#calls) tab is
  replaying), the elapsed time, the To and From identifiers and aliases, and a level meter. Each channel has its own
  mute button.

**Talkgroup Hold.** Click a channel's pin (hold) button to hold the talkgroup of the call that is playing: that channel then
plays only calls to that talkgroup, and **HOLD** shows the held talkgroup. Click it again to release the hold. You can
also hold a talkgroup from the context menu of the [Calls](#calls) and [Events](#events) tabs. A hold is released
automatically after a number of minutes without a call to the talkgroup, set in
[Settings - Playback & Tones](Settings#playback--tones).

Right-click the audio panel for the context menu:

![The audio playback panel context menu](images/audio_playback_context_menu.png "Audio Playback Context Menu")

* **Audio Playback Device ...**: opens [Settings - Playback & Tones](Settings#playback--tones) to choose
  the output device.

# Now Playing
The Now Playing tab lists the channels that are decoding. Select a channel to see its details in the tabs below the
table. Use **View > Now Playing Channel Details** to hide or show those tabs.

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
* **Tuner**: the tuner that provides the channel.
* **Signal**: the channel's signal level in dBFS. Hidden by default, and empty unless **Measure channel signal level**
  is on in [Settings - Tuners](Settings#tuners).
* **System** and **Site**: from the channel configuration.
* **Channel Name**: the name from the channel configuration. Traffic channels created by trunking decoders show the
  name of their control channel's configuration, for example `T-Control`.
* **Alias List**: the channel's alias list.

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
[Settings - Formats](Settings#formats).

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
* **Demodulated symbols** (digital decoders and MPT-1327): a plot of the demodulated symbols. Tight, well-separated
  horizontal bands indicate a clean signal. Smeared or overlapping bands indicate a weak signal, interference,
  simulcast distortion or the wrong modulation setting. MPT-1327 shows one band for each bit value, at +PI/2 and
  -PI/2.
* **Audio squelch** (analog decoders such as NBFM): the noise squelch plot and controls. See
  [How To: Set Up and Use NBFM Squelch](How-To-Guides#how-to-set-up-and-use-nbfm-squelch).

![Channel tab showing a P25 channel spectrum and demodulated symbols](images/selected_channel_channel_view.png "Selected Channel - Channel")

# Calls
The Calls tab lists the calls stored in the [call database](Database-and-Web-Server#database), newest first. On the
first page, new calls appear at the top as they start, and the duration of calls in progress counts up. Every call is
listed, including duplicate calls and calls to aliases that aren't monitored.

* **Filters**: search by date range (**From date** / **To date**), **Protocol**, **System**, call **Type** (group,
  patch, private (radio to radio), telephone interconnect and so on), talkgroup or radio, alias, and **Talker alias**.
  Click **Search** to apply them, **Clear** to reset them, and **Refresh** to search again.
* **Paging**: **Newer** and **Older** move between pages. **Page size** sets the number of calls per page.
* **S** (status) column: in progress (green), playing (blue), or recorded.
* **M** (monitor) column: a duplicate call (orange) and/or a call to a Do Not Monitor alias (red).
* Other columns include the start time, duration, To and From identifiers and aliases, talker alias, protocol,
  system, site, channel, frequency and timeslot.

**Replaying calls.** Double-click a recorded call to replay it. Replay uses the same audio channels as live calls: an
idle channel, otherwise the left (or mono) channel, which stops the live call that it was playing. The player bar
shows the position, with **Pause / resume** and **Stop**. Check **Auto-play next** to replay the next newer recorded
call when a replay finishes. Which calls are recorded is set in [Settings - Recording](Settings#recording).

**Context menu.** Right-click a call for **Play Recording**, **Hold Talkgroup** or **Release Hold** (see
[Talkgroup Hold](#audio-playback-panel)), **Copy Recording File Path** and **Select All Rows on This Page**. Select
rows and press **Ctrl+C** to copy them as tab separated text, which pastes into a spreadsheet.

# Streaming
The Streaming tab lists each call that an alias selected for a stream: one row per call and stream, with its
**Status**, **Stream**, **Stream Type**, **Selected By Alias** (the aliases of the call that stream to that stream),
From, duration, detail and alias list, protocol, system, site and channel.

* **All Streams**: show the calls of one stream. **Statuses**: show **Not Sent & Errors**, **Pending & In Progress**,
  **Sent** or **Duplicate & Suppressed** calls.
* **Search**: matches the To, From, alias or detail.
* Right-click a row for **Copy**, **Show Only This Stream** and **Show All Streams**.
* The summary at the top counts the calls, pending calls, calls not sent and errors since startup.

A *Not Sent* status usually means that the stream named by the alias doesn't exist, is disabled or isn't running. The
streaming activity is stored in the database and removed by the
[streaming activity age-off rule](Settings#database). Streaming is set up in the [Streaming](Streaming) tab of the
Playlist Editor.

# Events
The Events tab lists the decode events from all channels (calls, data, commands, registrations, GPS and so on), stored
in the [database](Database-and-Web-Server#database), newest first, with live updates on the first page.

* **Filters**: search by date range, **Protocol**, **System**, event **Category** (the same groupings as the Now
  Playing event filters), **Event** type, talkgroup or radio, alias, and **Details** (matches part of the event
  details, for example a text message or a GPS position).
* **Paging**, **Page size** and **Ctrl+C** copying work the same as on the [Calls](#calls) tab.
* Right-click an event for **Copy Details**, **Hold Talkgroup** / **Release Hold** and **Select All Rows on This
  Page**.

Events are removed by the [decode event age-off rule](Settings#database).

# Map
The Map tab shows positions reported by radios over GPS-capable protocols (P25, DMR, dPMR, YSF, Fleetsync, Tait,
LoJack), plus the locations of Radio Reference tower sites. Scroll over the map to zoom, and drag to pan.

![Map tab](images/map_view_tab.png "Map")

**Settings** tab
* **Tile Server**: the map tiles and style. **Auto** follows the application theme. More options, such as API keys,
  are under **More map settings...** ([Settings - Map](Settings#map)).
* **My Location**: your saved location. Radio Reference features use it to sort nearby systems by distance.
  * **Set Current**: saves the center of the map as your location. You can also right-click the map and choose
    **Set My Location Here**.
  * **Center On**: centers the map on your location.
* **Zoom**: the map zoom level. Higher is closer.
* **Layers** - **Radio Reference Sites**: shows Radio Reference tower sites near your location (premium subscription
  required). Hover over a site to see its frequencies.

**Tracks** tab
* **Tracks table**: the radios that have reported a position, with **ID**, **Alias** and alias **List**. Select one
  to see its positions (**Time**, **Latitude** and **Longitude**) and the **Selected System**.
  * **Delete / Delete All**: removes the selected or all tracks.
  * **Clear Map**: removes the tracks from the map. A track returns when it reports again.
  * **Replot All**: redraws all tracks.
  * **Follow**: keeps the map centered on the selected track as it moves.
* **Center on Selection**: centers the map when you select a track.
* **Track History Length**: how many positions are kept for each track.

# Tuners
The Tuners tab lists your SDRs, and shows the editor for the selected tuner. See [Tuners & SDRs](Tuners).

# Status Bar
The status bar at the bottom of the window shows the state of sdrtrunk's services on the left, and resource use on the
right. Turn it on or off with **View > Status Bar**. Right-click it to choose which items are shown, or to hide it.

* **Streaming**: the number of streams and whether they're working. Click it to open the [Streaming](#streaming) tab.
* **Tuners**: the number of usable tuners. Click it to open the [Tuners](#tuners) tab.
* **Channels**: the number of decoding channels. Click it to open the [Now Playing](#now-playing) tab.
* **Database**: shown for a MariaDB or PostgreSQL database, or when the database isn't available. Click it to open
  [Settings - Database](Settings#database).
* **Web Server**: the state of the [web server](Database-and-Web-Server#web-server). When it's running, click it to
  open the web page in your browser. Otherwise, click it to open [Settings - Web Server](Settings#web-server).
* **CPU**, **Memory**, **Recordings** and **Event Logs**: resource meters. Click **Recordings** or **Event Logs** to open that folder. The thresholds
  are set in [Settings - Storage](Settings#storage). When the database's recordings size rule is enabled, the
  recordings meter shows usage against that limit instead.

# Message Recording Viewer
**Tools > Message Recording Viewer (.bits, .wav, .iq)** opens a viewer that decodes the messages in a channel
recording. This tool is mostly useful for troubleshooting and for developers. It opens:

* **Demodulated bitstream (.bits)** recordings, created with the channel **Demodulated Bitstream** recording option.
* **Baseband I/Q (.wav)** recordings, created with the channel **Baseband I/Q** recording option, and SDRSharp
  `.iq` recordings. The viewer demodulates a baseband recording with the protocol's decoder, as a channel in the
  application does. Message times come from the start time in the recording's file name.

Each protocol (DMR, dPMR, MPT-1327, NXDN, P25 Phase 1, P25 Phase 2, TETRA and YSF) has its own tab:

* **Select ...** opens a recording. You can also drag and drop a recording onto the viewer. **Reload** decodes it
  again with the current settings, and **Cancel** stops a load in progress.
* **Find** and **Message Filter** search the decoded messages. The event tables show decoder state and decode
  events. For TDMA protocols, the **Show** checkboxes filter the messages by timeslot.
* **Export** saves the messages shown in the table (filtered and sorted) as CSV or text, or saves the bitstream
  demodulated from a baseband recording as a `.bits` recording.
* **Baseband: Show Live Decoder Messages**: for a baseband recording, shows the messages from the decoder that
  demodulates the recording, exactly as the application decodes them, instead of the viewer's own decoding of the
  demodulated bitstream.
* **P25 Phase 2**: the viewer detects the scrambling parameters (WACN, system and NAC) from the recording and
  decodes it again with them.
* **MPT-1327**: set the **Sync** pattern of the system, the FM **Bandwidth** used to demodulate a baseband
  recording, and the **Channel Map** (first and last channel number, base frequency and channel spacing in Hz), which
  gives traffic channel frequencies for the decode events. **Soft Decision** decodes a baseband recording with the
  soft decision decoder that the application uses. Clear it to compare against the older hard decision decoder.

![The message recording viewer](images/message_recording_viewer.png "Message Recording Viewer")
