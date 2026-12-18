# Native Build Lab

A public C++17 build harness for synthetic GUI and CLI checks. The manual Native build workflow uses the standard Windows Server 2025 x64 and Ubuntu 24.04 x64 images. There is no external project input. Do not submit private code, credentials or data.

Run the workflow on the default branch. Each job compiles, runs CTest, installs locally, executes both installed programs and archives the binaries for three days. The Windows test creates a hidden Win32 window and sends a button click. The Linux Qt 6 test uses Xvfb and checks rendering and a click. These checks do not evaluate a physical display, a screen reader or a signed installer.

## Local builds

On Windows, use PowerShell 7.4 or newer with Visual Studio C++ build tools, the Windows SDK and CMake. Run `./windows.ps1` from the repository root.

On Ubuntu, install g++, cmake, ninja-build, qt6-base-dev, qt6-qpa-plugins, xvfb and xauth. Run the following from the root.

```sh
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
xvfb-run -a ctest --test-dir build --output-on-failure
cmake --install build --prefix dist
```

The Linux binaries require matching Qt 6 shared libraries. The Windows binaries require the matching MSVC runtime. For another public project, adapt the target names and installed-program checks in your own repository.

## Public project checks

The separate GTIN checks workflow accepts only the current public main SHA of [koreannet-gtincode](https://github.com/leejongyoung/koreannet-gtincode). Both jobs verify the SHA before building the wheel and standalone CLI and GUI. They run pytest, check valid and invalid CLI input, exercise invalid input in the installed Tk GUI and check that the packaged GUI process stays alive for eight seconds. This last check does not verify the packaged window visually. No release or deployment runs. Artifacts and test reports are public for three days.

## SpamHell
Dispatch spamhell.yml with the full current public leejongyoung/SpamHell main SHA.
Windows and Linux x64 check Node 22 and Python 3.13, compare a seeded CLI case,
and keep npm, Python, web and test artifacts for three days. No publishing or Pages deployment.
