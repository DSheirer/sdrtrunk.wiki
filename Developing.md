# Developers
This page is for developers who want to build sdrtrunk from source, contribute, or experiment with the code.

## Source Code
* Repository: [github.com/DSheirer/sdrtrunk](https://github.com/DSheirer/sdrtrunk)
* All dependencies and versions are managed in `build.gradle`.

## Java Development Kit
sdrtrunk needs a **JDK 27 that includes JavaFX**. The Gradle build uses a Java toolchain set to
**BellSoft Liberica JDK 27 (Full)**, which bundles JavaFX. If no matching JDK is installed, Gradle downloads one
automatically. A check in the build stops with a clear message if the selected JDK is missing JavaFX.

Useful JDK sources:
* [BellSoft Liberica JDK](https://bell-sw.com/pages/downloads/) (choose the **Full JDK** package)
* [Azul Zulu JDK FX](https://www.azul.com/downloads/?package=jdk-fx)
* [SDKMAN!](https://sdkman.io/) for installing and switching JDKs on Linux and macOS

sdrtrunk uses the incubating Java Vector API and preview features. The build adds the required
`--add-modules=jdk.incubator.vector` and `--enable-preview` options for you.

## Build
Use the Gradle wrapper included in the repository.

| Task | Linux / macOS | Windows |
|---|---|---|
| Build | `./gradlew clean build` | `gradlew.bat clean build` |
| Run from source | `./gradlew run` | `gradlew.bat run` |
| Install a runnable copy into `build/install` | `./gradlew installDist` | `gradlew.bat installDist` |

The `build/distributions` folder contains a zip of the compiled program. Unzip it and launch it with the scripts in
its `bin` folder.

## Release Bundles
These tasks create self-contained application bundles that include a trimmed Java runtime:

| Task | Creates |
|---|---|
| `./gradlew runtimeZipCurrent` | A bundle for the current operating system and architecture. |
| `./gradlew runtimeZipWindows` | Windows x86-64 and aarch64 bundles (JDKs downloaded automatically). |
| `./gradlew runtimeZipOthers` | Linux and macOS x86-64 and aarch64 bundles (JDKs downloaded automatically). |

## Diagnostics
* **Tools > Reports > Processing Diagnostic Report** and **Thread Dump Report** create diagnostic reports about the
  decoding channels and threads.
* Java Flight Recorder (JFR) can record performance and memory data from a running sdrtrunk:
  1. Find sdrtrunk's process ID with `jcmd`. Look for `io.github.dsheirer.gui.SDRTrunk`.
  2. Start a recording: `jcmd <PID> JFR.start`
  3. After 60 seconds or more, save it: `jcmd <PID> JFR.dump name=1`. The output shows the file name.
  4. Stop the recording: `jcmd <PID> JFR.stop name=1`
  5. Open the `.jfr` file in [JDK Mission Control](https://jdk.java.net/jmc/), or attach it to a GitHub issue.

## Message Recordings
The **Demodulated Bitstream (.bits)** channel recording option, together with the
[Message Recording Viewer](Primary-Application#message-recording-viewer), is useful for developing and debugging
decoders.
