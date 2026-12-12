# Change Log
Each sdrtrunk release lists its changes on the [GitHub Releases](https://github.com/DSheirer/sdrtrunk/releases) page.
Each release includes a **What's Changed** list of the pull requests it contains.

## Notable Recent Additions (1.0 series)
Features added recently and covered in this manual:

* **New JavaFX spectral display and waterfall**, with a display settings panel, color themes (including high-contrast
  and color-blind-friendly palettes) and Radio Reference hover candidates.
  See [Primary Application](Primary-Application#spectral-and-waterfall-display).
* **Enhanced Radio Reference integration**: an offline cache of nearby systems, candidate systems on the spectrum and
  tower sites on the map. See [Radio Reference](Radio-Reference).
* **Now Playing**: a talker alias column and column management. See [Now Playing](Primary-Application#now-playing).
* **Decoders**: NXDN (including Type-D), redesigned DMR, AM squelch improvements, NBFM noise squelch and channel
  CTCSS/DCS squelch. See [Playlist Editor - Decoder Section](Playlist-Editor#decoder-section).
* **New trunking decoders**: TETRA (trunked and direct mode, ACELP voice), EDACS Extended Addressing (ProVoice digital
  voice) and Motorola Type II SmartNet/SmartZone (analog voice). See
  [Playlist Editor - Decoder Section](Playlist-Editor#decoder-section).
* **Database, Calls and Events tabs**: every call and decode event is stored in a database (built-in, MariaDB or
  PostgreSQL), with call replay, talkgroup hold, backups and age-off. Playlists are stored in the database too. See
  [Database and Web Server](Database-and-Web-Server) and [Calls](Primary-Application#calls).
* **Web server and web API**: listen, browse calls and events, and run sdrtrunk from a browser or script, with
  accounts, roles, API tokens and HTTPS, and a headless mode. See [Database and Web Server](Database-and-Web-Server#web-server).
* **Settings dialog** replaces User Preferences, and the menus were reorganized (File, View, Tools, Help) with an
  optional toolbar, compact view and status bar. See [Settings](Settings) and [Primary Application](Primary-Application#menus).
* **Streaming tab**: each call sent to each stream with its status, and TLS for Icecast servers. See
  [Streaming](Primary-Application#streaming).
* **Optimize Gain**: finds the best tuner gain for the active channels. See [Tuners - Optimize Gain](Tuners#optimize-gain).
* **Aliases**: Do Not Follow, a multiple alias editor, DMR talkgroups limited to one timeslot, alias lists that
  auto-update from Radio Reference, and talker alias auto-add. See [Aliases](Aliases).
* **dPMR decoder**: voice, calling and called party IDs, status, short data and GPS positions. See
  [Playlist Editor - dPMR](Playlist-Editor#dpmr).
* **Yaesu System Fusion (YSF) decoder**: DN and VW voice, callsigns, DG-ID and GPS positions from amateur radio
  repeaters, with callsign aliases. See [Playlist Editor - YSF](Playlist-Editor#yaesu-system-fusion-ysf).
* **Pager and Morse code ID decoders**: POCSAG/FLEX pages and CW station IDs on NBFM channels. See
  [How To: Decode Pagers](How-To-Guides#how-to-decode-pagers-pocsag-and-flex) and
  [How To: Decode Morse Code Station IDs](How-To-Guides#how-to-decode-morse-code-station-ids-cwid).
* **Tuners**: HydraSDR, LimeSDR and bladeRF support; rtl_tcp network tuners; Bias-T for Airspy, Airspy HF+ and
  Funcube; SDRSharp `.iq` recordings. See [Tuners](Tuners).
* **Streaming**: Thinline Radio, and per-alias "Stream as Talkgroup". See [Streaming](Streaming).
* **Appearance**: application themes and user interface scaling. See [Settings - Appearance](Settings#appearance).
* **Platforms**: Windows ARM (aarch64) and newer macOS versions.
