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
* **Yaesu System Fusion (YSF) decoder**: DN and VW voice, callsigns, DG-ID and GPS positions from amateur radio
  repeaters, with callsign aliases. See [Playlist Editor - YSF](Playlist-Editor#yaesu-system-fusion-ysf).
* **Pager and Morse code ID decoders**: POCSAG/FLEX pages and CW station IDs on NBFM channels. See
  [How To: Decode Pagers](How-To-Guides#how-to-decode-pagers-pocsag-and-flex) and
  [How To: Decode Morse Code Station IDs](How-To-Guides#how-to-decode-morse-code-station-ids-cwid).
* **Tuners**: HydraSDR, LimeSDR and bladeRF support; rtl_tcp network tuners; Bias-T for Airspy, Airspy HF+ and
  Funcube; SDRSharp `.iq` recordings. See [Tuners](Tuners).
* **Streaming**: Thinline Radio, and per-alias "Stream as Talkgroup". See [Streaming](Streaming).
* **Appearance**: application themes and GUI scaling. See [User Preferences](User-Preferences#appearance).
* **Platforms**: Windows ARM (aarch64) and newer macOS versions.
