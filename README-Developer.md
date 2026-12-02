# SJB Writer — Developer Guide

**A local-first writing environment with AI assistance, flexible project organization, and control over your creative workflow.**

**Current version:** 1.0.2

This guide is intended for developers who wish to run SJB Writer from source, contribute to its development, or build standalone application packages.

If you simply want to install and use SJB Writer, see the [User README](README.md) or visit the [Releases](https://github.com/JimBoulter/SJBWriter/releases) page.

## Application Architecture

SJB Writer combines a Python backend with an HTML, CSS, and JavaScript frontend.

The application uses:

- **Flask:** Local application server and backend routes.
- **Waitress:** WSGI server used by the desktop application.
- **PyWebView:** Native desktop window and operating system web renderer.
- **PyInstaller:** Standalone application packaging.
- **Requests:** Communication with AI model services.
- **Markdownify:** HTML-to-Markdown conversion during document importing.

Beginning with version 1.0.2, the packaged application runs within a dedicated desktop window rather than opening in an external web browser.

The underlying frontend remains web-based, allowing developers to continue using a conventional browser during development.

## Getting Started

### Prerequisites

- Python 3.14 recommended for macOS; Python 3.13 recommended for Windows.
- Use a Python installation matching the intended processor architecture when building standalone applications.
- Git.
- A code editor of your choice. Visual Studio Code configuration files are included in the repository.

Node.js and Playwright are required only for the optional browser smoke tests.

Ollama and an OpenRouter account are optional and are not required to run the application.

### Clone the Repository

```bash
git clone https://github.com/JimBoulter/SJBWriter.git
cd SJBWriter
```

### Create a Virtual Environment

Using a virtual environment is recommended to keep SJB Writer's dependencies separate from other Python projects.

On macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows, using PowerShell:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

For development and running the application from source:

```bash
python -m pip install -r requirements.txt
```

For building standalone application packages:

```bash
python -m pip install -r requirements-build.txt
```

The build requirements include the runtime requirements.

Selected dependencies are pinned to specific versions because the native launcher relies on behavior that may change between library releases.

The versions used during development of SJB Writer 1.0.2 are:

- PyWebView 6.2.1
- Waitress 3.0.2
- PyInstaller 6.22.3

## Running SJB Writer from Source

### Browser-Based Development

From the repository root:

```bash
cd app
python app.py
```

Open the local address displayed in the terminal using your preferred web browser.

This development mode is useful for inspecting frontend elements, debugging JavaScript, reviewing network requests, and testing application routes.

Stop the development server using Ctrl-C in the terminal.

### Native Desktop Development

From the repository root:

```bash
python sjb_launcher.py
```

This launches SJB Writer using the same native-window architecture used by the packaged application.

The launcher starts a local Waitress server on an available port and opens the application through PyWebView.

Closing the native application window initiates shutdown of the local server.

Use this mode when testing native menus, keyboard shortcuts, window behavior, application shutdown, and other desktop-specific functionality.

When running from source, the operating system may identify the application as Python rather than SJB Writer. The packaged application provides its own application name and icon.

## Repository Organization

The primary application files and directories include:

| Path | Purpose |
|---|---|
| `app/app.py` | Flask application entry point |
| `app/sjb/` | Backend modules and application routes |
| `app/templates/` | HTML templates |
| `app/static/` | JavaScript, CSS, icons, and frontend resources |
| `Global/` | Shared prompts, instructions, and development configuration |
| `Projects/` | Writing projects and included Sample Project |
| `tests/` | Automated application tests |
| `sjb_launcher.py` | Native desktop application launcher |
| `SJBWriter.spec` | macOS Apple Silicon PyInstaller build configuration |
| `SJBWriter-Intel.spec` | macOS Intel PyInstaller build configuration |
| `SJBWriter-Windows.spec` | Windows x64 PyInstaller build configuration |
| `SJBWriter.icns` and `SJBWriter.ico` | macOS and Windows application icons |
| `requirements.txt` | Runtime dependencies |
| `requirements-build.txt` | Packaging and build dependencies |

## Application Data and Storage

SJB Writer uses a local-first storage architecture. Application data and writing files are stored locally rather than requiring a hosted service.

### Development Environment

When running from source, SJB Writer uses the repository directory as its default Books folder.

Development settings and shared resources are stored within the repository's Global directory.

This allows developers to work with the application without automatically accessing or modifying the packaged application's settings and writing projects.

### Packaged Application

The packaged application stores writable settings outside the application bundle.

On macOS, application settings are stored in:

```text
~/Library/Application Support/SJB Writer/
```

On Windows, application settings are stored in:

```text
%LOCALAPPDATA%\SJB Writer\
```

If the LOCALAPPDATA environment variable is unavailable, the application uses the AppData\Local directory within the user's home folder.

The default Books folder on macOS is:

```text
~/Documents/SJB Writer/
```

The default Books folder on Windows is:

```text
%USERPROFILE%\Documents\SJB Writer\
```

On Windows, the application resolves the user's actual Documents folder through the operating system, accommodating redirected Documents folders when available.

Application settings, API configuration, model selections, workspace preferences, and the saved Books folder location are maintained separately from the writer's Books folder.

The Books folder contains:

- Global prompts and system instructions.
- Global library organization and state.
- Writing projects and their associated files.

The Books folder can be changed through the application's Settings. Changes take effect immediately without requiring an application restart.

If a previously selected Books folder becomes unavailable, such as when an external drive is disconnected, the application falls back to the default Books folder. The saved custom location remains available for reporting through Settings.

The packaged application's data environment is intentionally separate from the source-code development environment.

### Writing Files

Writing files, background material, prompts, and instructions are stored as Markdown files.

JSON files are used for project organization, application settings, model configuration, and other structured state.

The personal model list, Global/modelList.json, is generated automatically when needed. It is not included in distribution packages or tracked in the source repository. New installations begin with an empty model list, which is populated through local model discovery and user-selected online models.

### Starter Content

The standalone application includes starter prompts, instructions, and the Sample Project.

Starter content is copied into the writable data environment during initialization when appropriate.

Routine application updates must not overwrite existing user projects or replace a user's modified Sample Project.

### Application Preferences

Version 1.0.2 stores workspace preferences in persistent application state rather than relying exclusively on browser-local storage.

This allows preferences to survive application restarts even when the local server uses a different port.

Developers modifying application state should use the existing storage helpers and state-management functions to avoid conflicting writes.

## Running the Tests

### Server Tests

The server tests use Python's built-in `unittest` framework.

From the repository root:

```bash
python -m unittest discover tests
```

Each test runs the application using a small, temporary library, so existing writing projects are not affected.

Calls to OpenRouter and Ollama are simulated, allowing the tests to run without spending API credits or requiring locally installed AI models.

### Browser Smoke Tests

An optional browser smoke test exercises the application's main features in a real browser.

This requires Node.js and Playwright.

From the repository root:

```bash
npm install --no-save playwright
npx playwright install chromium
node tests/browser/smoke.mjs
```

Browser testing remains useful even though the packaged application now uses a native desktop window.

### Native Application Testing

Automated server and browser tests should be supplemented with manual native-window and packaged-application testing.

Areas to verify include:

- Application startup and shutdown.
- Preservation of unsaved edits when closing the native window or quitting the application.
- Native menus and keyboard shortcuts.
- Copy, paste, Undo, and Redo.
- AI model discovery and generation.
- Document importing and exporting.
- Books folder selection.
- Application preference persistence.
- Existing data recognition after an update.
- Clean first-launch initialization.

A successful browser test does not necessarily guarantee identical behavior within a native web renderer.

## Building Standalone Applications

SJB Writer uses PyInstaller to package the application and its Python dependencies.

Build packages on the intended operating system and processor architecture.

### macOS — Apple Silicon and Intel

Install the build dependencies:

```bash
python -m pip install -r requirements-build.txt
```

From the repository root, build using the appropriate specification.

For Apple Silicon:

```bash
python -m PyInstaller --clean --noconfirm SJBWriter.spec
```

For Intel:

```bash
python -m PyInstaller --clean --noconfirm SJBWriter-Intel.spec
```

Use a native Python installation matching the target architecture. Specifying a target architecture alone does not guarantee that Python and its dependencies are compatible with that architecture.

The resulting application is located at:

```text
dist/SJB Writer.app
```

Verify the executable architecture:

```bash
file "dist/SJB Writer.app/Contents/MacOS/SJB Writer"
```

Apple Silicon builds should report `arm64`.

Intel builds should report `x86_64`.

Apply an ad-hoc signature if an Apple Developer ID signing identity is unavailable:

```bash
codesign --force --deep --sign - "dist/SJB Writer.app"
```

Verify the application signature:

```bash
codesign --verify --deep --strict --verbose=2 "dist/SJB Writer.app"
```

Launch the packaged application:

```bash
open "dist/SJB Writer.app"
```

After testing, create a distribution archive. For example, for Apple Silicon:

```bash
ditto -c -k --keepParent "dist/SJB Writer.app" "SJB-Writer-1.0.2-macOS-Apple-Silicon.zip"
```

Verify the archive:

```bash
ditto -c -k --sequesterRsrc --keepParent \
  "dist/SJB Writer.app" \
  "SJBWriter-1.0.2-macOS-Apple-Silicon.zip"

unzip -tq SJBWriter-1.0.2-macOS-Apple-Silicon.zip

shasum -a 256 SJBWriter-1.0.2-macOS-Apple-Silicon.zip
```

For Intel builds, use SJBWriter-1.0.2-macOS-Intel.zip as the archive filename.

Successful code signature verification does not establish that an application has been signed with an Apple Developer ID certificate or notarized by Apple.

Developer ID signing and notarization are currently pending.

### Windows — x64

Windows packages must be built and tested on Windows using a native x64 Python installation.

The native launcher uses PyWebView with the Microsoft Edge WebView2 runtime. Ensure WebView2 is available on the target computer.

Install the build dependencies:

```powershell
python -m pip install -r requirements-build.txt
```

Run the automated tests:

```powershell
python -m unittest discover tests
```

Build the application from the repository root:

```powershell
python -m PyInstaller --clean --noconfirm SJBWriter-Windows.spec
```

The resulting application is located at:

```text
dist\SJB Writer\
```

Launch the packaged application:

```powershell
& ".\dist\SJB Writer\SJB Writer.exe"
```

After completing functional testing, create a distribution archive containing the entire application directory, including all supporting files and folders:

```powershell
Compress-Archive -Path ".\dist\SJB Writer" -DestinationPath ".\SJBWriter-1.0.2-Windows-x64.zip"
```

Calculate the archive checksum:

```powershell
Get-FileHash ".\SJBWriter-1.0.2-Windows-x64.zip" -Algorithm SHA256
```

Extract the completed archive into a separate directory and verify that the application launches correctly.

The Windows application is currently unsigned. Windows may display security warnings when users launch the application.

## Configuring AI Models

SJB Writer supports both local and online language models.

### Ollama

Install [Ollama](https://ollama.com/) separately and download a model compatible with your computer.

SJB Writer can discover locally installed Ollama models independently of OpenRouter configuration.

### OpenRouter

Create an account with [OpenRouter](https://openrouter.ai/) and obtain an API key.

Configure the key through SJB Writer's Settings.

API usage may incur charges depending on the selected model and provider.

Never include personal API keys in source code, commits, issue reports, screenshots, or distribution packages.

## Development Guidelines

SJB Writer is developed around several guiding principles:

- Preserve the writer's control over their projects and creative workflow.
- Maintain local-first storage.
- Keep AI assistance optional and flexible.
- Avoid unnecessary dependencies and application complexity.
- Protect existing writing files and settings during application updates.
- Maintain separation between development data and packaged application data.
- Test application behavior across supported platforms.

When preparing a release, review all modified and untracked files before committing.

Personal writing projects, API configuration, temporary development files, generated application packages, and build directories should not be included in source-code commits.

Distribution packages should be attached to the appropriate GitHub Release rather than committed to the source repository.

## Development Status

Version 1.0.2 introduces the native desktop launcher, improved preference persistence, refinements to the application's visual appearance, and standalone packages for Apple Silicon, Intel Macs, and Windows x64.

All 60 automated server tests passed on each of the three supported platforms. Packaged applications have also undergone manual functional testing.

SJB Writer is actively evolving. Features and the user interface may change as development continues.

Known areas requiring further development or verification include:

- Apple Developer ID signing and notarization.
- Windows application signing.
- Reliable saving of pending edits before native application shutdown.
- Repair of Markdown and Word export within the packaged desktop application.
- Earlier application of saved appearance preferences during startup.
- Plain-English explanations of AI provider errors.
- Cross-platform Unicode handling.
- Continued cross-platform compatibility testing.
- Native-window and interface refinements.

See the User README for current end-user limitations and recommended precautions.

## Privacy and Data

SJB Writer is designed around local file storage and user control.

Local Ollama models can process prompts on the user's computer. Online model services require sending prompts to external providers.

Developers should preserve this distinction when introducing new functionality and avoid unnecessary transmission of user data.

Local storage, automatic saving, and version history do not replace regular backups.

## Contributing and Feedback

SJB Writer is an independently developed project shared publicly so others can explore, use, and contribute to its continued development.

Feedback, suggestions, and reports of reproducible issues are welcome.

When reporting development-related issues, please include:

- SJB Writer version or Git commit.
- Operating system and version.
- Processor architecture.
- Python version.
- Relevant dependency versions.
- Whether the issue occurs when running from source, in browser-based development mode, or in the packaged desktop application.
- A description of the expected behavior and the actual behavior.
- Steps needed to reproduce the issue.
- Relevant error messages, terminal output, or screenshots, when available.

Before submitting diagnostic information, remove any API keys, personal writing content, or other sensitive information.

Issues and suggestions can be submitted through the [GitHub Issues](https://github.com/JimBoulter/SJBWriter/issues) page.

Contributions are welcome. Changes should preserve existing application functionality, respect the local-first architecture, and include appropriate testing.

## Acknowledgments

SJB Writer incorporates contributions from Carlo V. Santiago. His work helped expand and improve the application, and his contributions are greatly appreciated.

[github.com/blossomz37](https://github.com/blossomz37)

## License

SJB Writer is licensed under the PolyForm Noncommercial License 1.0.0.

You may use, study, modify, and distribute this software for noncommercial purposes, subject to the terms of the license.

Commercial use requires separate permission from SJB Property Group, LLC.

See [LICENSE](LICENSE.txt) for the complete license terms.

Copyright 2026 SJB Property Group, LLC.
