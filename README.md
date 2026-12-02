# SJB Writer

**A local-first writing environment with AI assistance, flexible project organization, and control over your creative workflow.**

SJB Writer is a desktop writing application designed to help you organize creative projects, develop stories, manage manuscripts, and work with large language models (LLMs) when you choose. It combines a structured writing environment with the flexibility to use local AI models or connect to online models.

SJB Writer began as a personal project inspired by my own writing workflow. It continues to be developed with an emphasis on practical features, a clean and comfortable writing environment, and keeping the writer in control.

**Current version:** 1.0.2

**Supported platforms:** macOS (Apple Silicon and Intel) and Windows

## Download and Installation

Download the appropriate version for your computer from the [Latest Release](https://github.com/JimBoulter/SJBWriter/releases/latest) page.

SJB Writer is a standalone desktop application. You do not need to install Python, configure a web server, or launch the application through a web browser.

### macOS

Choose the appropriate download for your Mac:

- **Apple Silicon:** Macs with Apple M-series processors.
- **Intel:** Macs with Intel processors.

If you are unsure which processor your Mac uses, select About This Mac from the Apple menu.

1. Download and extract the ZIP archive.
2. Move SJB Writer to your Applications folder.
3. Launch SJB Writer.

**macOS security notice:** SJB Writer is currently ad-hoc signed and has not yet been notarized by Apple. macOS may prevent the application from opening initially. If this happens, review the security notice under System Settings > Privacy & Security and select Open Anyway, if that option is available.

### Windows

Download the Windows x64 version from the release page and extract the entire ZIP archive to a folder of your choice. Launch SJB Writer.exe from the extracted folder.

Keep the accompanying application files and folders together.

SJB Writer is currently unsigned on Windows. Windows may display a security warning when opening an application from an unfamiliar publisher. Only run software obtained from the official SJB Writer GitHub repository.

### Updating SJB Writer

Save your current work and close SJB Writer before replacing your existing application with a newer version.

Your writing projects, Books folder, API configuration, and application preferences are stored separately from the application itself. Routine application updates are designed to preserve your existing work and settings.

As with any software update, backing up important writing files is recommended.

## Getting Started

SJB Writer includes a Sample Project designed to introduce you to the application and its features.

The Sample Project walks you through the writing environment, project organization, AI configuration, and a structured approach to developing and writing a book.

You can explore the application without configuring AI assistance. When you are ready, you can create your own project or import existing writing.

## What SJB Writer Offers

### Organized Writing Projects

- Keep separate creative projects in their own workspaces.
- Organize writing and background material into nested folders.
- Create, rename, duplicate, and manage writing files.
- Move files and folders between writing and background sections.
- Import existing documents and supported RaptorWrite projects.
- Work with locally stored Markdown files.
- Recover deleted project files through the Trash.
- Access previous versions of writing files through Version History.
- Choose where your writing projects are stored using the Books folder setting.

### A Comfortable Writing Environment

- Work in a dedicated desktop application window.
- Customize your workspace with light and dark modes, accent colors, and font settings.
- Adjust the layout to suit your writing workflow.
- Use editing tools, including find and replace.
- Switch between editing and formatted preview.
- Save your work automatically while writing.
- Return to your projects with your workspace preferences preserved between sessions.

### Flexible AI Assistance

SJB Writer supports two ways to work with language models:

- **Ollama:** Connect to models running locally on your computer.
- **OpenRouter:** Connect to supported online models through an API key.

Choose models according to your hardware, preferences, and the task at hand. SJB Writer includes model management features to help you organize available models and maintain useful descriptions and notes.

Select the background material, writing files, prompts, and instructions relevant to your current task. This allows you to control the context provided to your chosen AI model.

AI assistance is optional. You can use SJB Writer to organize, develop, and write your stories without generating anything through an AI model.

### A Flexible Writing Workflow

SJB Writer does not require you to follow a particular writing method.

Create your own prompts, maintain reusable writing instructions, organize character profiles and worldbuilding material, or develop a workflow suited to your individual needs.

The included Sample Project introduces the EPBM writing workflow, providing a structured approach to developing a premise, creating characters, outlining, drafting, editing, and reviewing a book.

Use the included prompts as a starting point, adapt them to your own writing style, or create an entirely different workflow.

## Configuring AI Models

### Local Models with Ollama

To use local models, install [Ollama](https://ollama.com/) separately and download a model compatible with your computer.

SJB Writer can discover locally installed Ollama models without requiring an OpenRouter account or API key.

Local model performance depends on your computer's hardware and the model you choose.

### Online Models with OpenRouter

To use online models, create an account with [OpenRouter](https://openrouter.ai/) and obtain an API key.

Enter and save your API key through SJB Writer's Settings, then add the online models you wish to use.

API usage may incur charges depending on the selected model and provider. SJB Writer does not charge for AI generation itself.

You can use local models, online models, or a combination of both.

## A Local-First Approach

Your projects and application data are stored locally. You control your files, choose where your writing is stored, and can back up your work using your preferred tools.

When you use Ollama with a locally running model, prompts can be processed on your own computer without sending them to an online model provider.

When you use OpenRouter, your prompts are sent through that service to the selected model provider. Review the applicable providers' privacy policies and terms before sending sensitive material.

SJB Writer does not require a SJB Writer account or subscription.

## Version 1.0.2

Version 1.0.2 introduces a dedicated desktop application experience and improvements to workspace persistence and visual appearance.

Highlights include:

- A dedicated native application window rather than a separate web browser.
- Automatic shutdown of the local application server when the application closes.
- Native macOS application menus and keyboard shortcuts.
- Improved persistence of workspace preferences between application launches.
- Improved visual separation of workspace sections.
- Refined accent colors and active file highlighting.
- Standalone application builds for Apple Silicon Macs, Intel Macs, and Windows.

For detailed release information and previous versions, visit the [Releases](https://github.com/JimBoulter/SJBWriter/releases) page.

### Known Issues

### Known Issues

- **macOS security warnings:** Developer ID signing and Apple notarization are pending.
- **Windows security warnings:** The Windows application is currently unsigned.
- **Saving before closing:** Closing or quitting the application immediately after editing may result in the loss of unsaved changes. Save your current work before closing SJB Writer.
- **Document export:** Markdown and Word export are not currently functioning correctly in the packaged desktop application. Your original Markdown writing files remain available in your Books folder.
- **Startup appearance:** A brief light-colored flash may appear before saved dark mode preferences are applied.
- **AI error messages:** Some AI provider errors may display technical messages rather than plain-English explanations.

SJB Writer is actively evolving. Additional features, refinements, and improvements will be introduced in future releases.

## Privacy and Data

SJB Writer is designed around local file storage and user control.

- Project and writing data are stored locally.
- Local Ollama models can process prompts on your computer.
- Online model services require sending prompts to external providers.
- Users are responsible for protecting their API keys and deciding what information to share with external services.

Local storage, automatic saving, and version history do not replace regular backups. Keep copies of important writing and project data.

## Development

SJB Writer's source code is available in this repository.

For information about running the application from source, development dependencies, and building the standalone application, see the [Developer README](README-Developer.md).

## Contributing and Feedback

SJB Writer is an independently developed project shared publicly so other writers can benefit from its features and participate in its continued improvement.

Feedback, suggestions, and reports of reproducible issues are welcome.

When reporting an issue, please include:

- Your SJB Writer version.
- Your operating system and version.
- Your computer's processor type, if known.
- A description of the problem and the steps needed to reproduce it.

Issues and suggestions can be submitted through the [GitHub Issues](https://github.com/JimBoulter/SJBWriter/issues) page.

## Acknowledgments

SJB Writer incorporates contributions from Carlo V. Santiago. His work helped expand and improve the application, and his contributions are greatly appreciated.

[github.com/blossomz37](https://github.com/blossomz37)

## License

SJB Writer is licensed under the PolyForm Noncommercial License 1.0.0.

You may use, study, modify, and distribute this software for noncommercial purposes, subject to the terms of the license.

Commercial use requires separate permission from SJB Property Group, LLC.

See [LICENSE](LICENSE.txt) for the complete license terms.

Copyright 2026 SJB Property Group, LLC.
