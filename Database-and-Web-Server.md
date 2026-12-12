# Database and Web Server
sdrtrunk keeps a database of your playlists, calls and decode events, and has a built-in web server that lets you
listen, browse call history and run sdrtrunk from a browser or a script. This page explains both, and how to run
sdrtrunk without its user interface (headless).

<!-- TOC -->
* [Database](#database)
  * [What Is Stored](#what-is-stored)
  * [Built-in or Server Database](#built-in-or-server-database)
  * [Age-Off and Backups](#age-off-and-backups)
* [Web Server](#web-server)
  * [Turning On the Web Server](#turning-on-the-web-server)
  * [Web Pages](#web-pages)
  * [Roles](#roles)
  * [Using the Web Server From Other Devices](#using-the-web-server-from-other-devices)
  * [Web API](#web-api)
* [Headless Mode](#headless-mode)
* [Launcher Options](#launcher-options)
<!-- TOC -->

## Database

### What Is Stored
* **Playlists**: your channels, aliases, alias lists and streaming configurations. Changes are saved automatically. See
  [Playlist Editor - Playlists](Playlist-Editor#playlists).
* **Calls**: a record of every call, with its identifiers, times, channel and recording file. Shown on the
  [Calls tab](Primary-Application#calls), where recorded calls can be replayed. Aliases aren't stored with a call:
  they are looked up when the call is shown, so changing an alias changes how old calls are shown too.
* **Decode events**: the events from all channels, shown on the [Events tab](Primary-Application#events).
* **Streaming activity**: the calls sent to each stream, shown on the [Streaming tab](Primary-Application#streaming).
* **Web accounts** and the web audit log.

Call audio is saved in recording files in the recordings folder, not in the database. Whether every call is recorded,
and how the recording folders are organized, is set in [Settings - Recording](Settings#recording).

### Built-in or Server Database
The **Built-in (H2)** database needs no setup and is stored in the `db` folder of the application root
(`SDRTrunk/db` in your home folder). Only one copy of sdrtrunk can use it at a time.

You can use a **MariaDB** or **PostgreSQL** server instead, for example to keep the database on another computer or to
query it with other tools. Choose it in [Settings - Database](Settings#database). sdrtrunk creates its schema and
tables automatically. When you switch databases, sdrtrunk offers to transfer your calls and events, and moves your
playlists to the new database.

If the database isn't available when sdrtrunk starts, an error is shown and no playlist is loaded. sdrtrunk loads the
playlist and starts the auto-start channels when the database connects. Calls are still recorded while the database is
unavailable, and are stored when it becomes available.

### Age-Off and Backups
Age-off rules remove old calls (with their recordings), events, streaming activity and audit log entries, and can
limit the disk space used by recordings. Duplicate calls and calls to Do Not Monitor aliases are deleted after a
short retention time.

Backups hold the calls, events and playlists (not the recording files), and are saved in `SDRTrunk/db/backups`.
sdrtrunk can back up automatically, and a backup can be restored into any database type. See
[Settings - Database](Settings#database).

## Web Server

### Turning On the Web Server
1. Open **File > Settings... > Web Server** and turn on **Enable the web server**. By default it listens on port
   `8080` of this computer only (`127.0.0.1`).
2. Note the **Initial admin password** shown under **Status** (it's also in the application log).
3. Open `http://127.0.0.1:8080` in a browser, or click the **Web Server** item in the
   [status bar](Primary-Application#status-bar).
4. Sign in as `admin` with the initial password, and choose a new password.
5. Create accounts for other people in [Settings - Web Accounts](Settings#web-accounts) or on the web **Admin**
   page. You can also let people request an account from the sign-in page, and approve each request.

### Web Pages
The pages you see depend on your account's [role](#roles).

* **Calls**: the call history with filters, live updates, and playback of recorded and live calls. New calls can play
  automatically, on the browser's left and right audio channels (or one channel in mono), and each channel can follow
  a talkgroup of its own.
* **Events**: decode events, newest first, with filters and live updates. Click an event to see all of its fields.
* **Operator**: run sdrtrunk remotely: tuners with their status, enable/disable and tuning, and the playlist's channels
  with what each is doing, and start/stop.
* **Channels**: view and edit the playlist's channels, and start and stop them.
* **Aliases**: view and edit the playlist's aliases, one alias list at a time.
* **Live**: a tuner's spectrum.
* **Account**: your account, password, API tokens and the server's system information.
* **Admin**: account requests, accounts, password resets, API tokens and the audit log.
* **API**: the reference for the web API.

Changes made in the desktop editors and in other browsers appear live.

### Roles
| Role | Can |
|---|---|
| **Admin** | Everything: manage accounts, change the configuration and choose the active playlist, plus everything an Operator can do. |
| **Operator** | Run the radio: edit channels and aliases, start and stop channels, control tuners and streams, listen to and download audio, and see events, messages and the map. |
| **Listener** | Listen to audio and see the playlist, tuners, spectrum, events and map. Changes nothing. |
| **Viewer** | See the playlist, tuners, events and map, with no audio. For dashboards and status screens. |

### Using the Web Server From Other Devices
To reach sdrtrunk from other computers or phones, set **Listen on** to **All network interfaces (0.0.0.0)** (or one
address) in [Settings - Web Server](Settings#web-server), and turn on **Use HTTPS**:

* Without HTTPS, passwords and data cross the network unencrypted, and browsers on other devices won't play live
  audio, which they only allow on secure pages.
* **Create Certificate...** makes a self-signed certificate for this computer. Browsers warn about it until the device
  trusts it: install the `.crt` file written beside the keystore on the device, or accept the warning. Browse to this
  computer's name ending in `.local` (for example `https://mycomputer.local:8080`), which keeps working when the
  computer's address changes.
* Behind a reverse proxy that provides HTTPS, list the proxy's address in **Trusted proxies**.

Don't expose the web server to the internet without HTTPS and strong passwords.

### Web API
Scripts and other programs can use the web API. The **API** link on the web page opens its reference, which lists
every endpoint and lets you try them. A script signs in with an **API token**: create one on the web **Account**
page, or for any account in [Settings - Web Accounts](Settings#web-accounts), and send it as the header
`Authorization: Bearer <token>`. The token has the permissions of its account's role.

## Headless Mode
sdrtrunk can run without its user interface, for example on a server or a computer without a display. Start it with
`--headless` and, usually, `--web` so that you can use it from a browser:

```
bin/sdr-trunk --headless --web --web-bind=0.0.0.0
```

In headless mode, sdrtrunk loads the active playlist and starts its auto-start channels. It shuts down cleanly when
it's stopped with Ctrl+C or by a service manager (SIGTERM). Vector calibration runs at
start-up when it's needed. Use the web **Operator**, **Channels** and **Aliases** pages to run it. Set the playlist up
on a computer with the user interface first, or share a MariaDB or PostgreSQL database with one, so that the playlist
and its auto-start channels are ready.

## Launcher Options
Pass these options to the `sdr-trunk` launch script (`sdr-trunk.bat` on Windows):

| Option | Use |
|---|---|
| `--headless` | Run without the user interface. |
| `--web` | Turn on the web server for this run. |
| `--no-web` | Turn off the web server for this run. |
| `--web-bind=ADDRESS` | The web server listen address for this run, for example `127.0.0.1` or `0.0.0.0`. |
| `--web-port=PORT` | The web server port for this run. |
| `--jmbe=FILE` | The JMBE audio library (`jmbe-x.y.z.jar`) to use for this run, for digital voice. |
| `--help` | Show the options. |

The `--web` and `--jmbe` options don't change the stored settings.
