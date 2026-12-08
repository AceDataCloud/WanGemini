# Wan by Ace Data Cloud for Gemini CLI

New installations use `gemini extensions install https://github.com/AceDataCloud/WanMCP`. On an existing installation, run `gemini extensions update wan-by-ace-data-cloud`, accept the migration release and check for updates again to switch sources. The extension and credential setting names are preserved. For installations pinned to an old tag, install from the new repository URL.

![Wan](assets/icon.png)

Create a Wan video from text, frames, or references and retrieve its original task. Ace Data Cloud maintains this independent integration for Gemini CLI.

[简体中文](readme/README_zh_Hans.md) · [API Keys](https://platform.acedata.cloud/console/applications?utm_source=gemini-cli&utm_medium=referral&utm_campaign=evergreen&utm_content=wan-gemini) · [Current pricing](https://platform.acedata.cloud/models?utm_source=gemini-cli&utm_medium=referral&utm_campaign=evergreen&utm_content=wan-gemini)

## Install and configure

From the source checkout, run `gemini extensions install .`. After a tagged asset is published, install it with `gemini extensions install https://github.com/AceDataCloud/WanGemini`. The official Gallery discovers eligible public repositories through the `gemini-cli-extension` topic.

Sign in to Ace Data Cloud and create or copy an API Key in [Applications](https://platform.acedata.cloud/console/applications?utm_source=gemini-cli&utm_medium=referral&utm_campaign=evergreen&utm_content=wan-gemini). Allow the intended service endpoints `/wan/videos`, `/wan/tasks` and check the available balance. During installation, paste the raw Key into **Ace Data Cloud Wan API Token**. To update it, run `gemini extensions config wan-by-ace-data-cloud "Ace Data Cloud Wan API Token"`.

## Use the extension

Run `gemini extensions list` to confirm installation and `gemini mcp list` to check the connection. In Gemini CLI, `/wan-check` reads the service reference without generation or search. If your main Gemini model charges per request, starting a prompt may incur model usage.

Use `/wan-task ORIGINAL_TASK_ID` to retrieve an existing task.

Choose the text, image, or all-in-one operation that matches the input. Pass first/last frames using the named fields for the image tool. For the all-in-one tool, pass a `media` array of typed objects with a URL. Confirm model, duration, and resolution before submitting.

## Tools and source

`wan_list_models`, `wan_list_resolutions`, `wan_generate_video`, `wan_generate_video_from_image`, `wan_generate_video_all_in_one`, `wan_get_task`

The hosted MCP contract lives in [WanMCP](https://github.com/AceDataCloud/WanMCP/tree/7806f4c2f62d3aab1000bec7d48cacebe3e24d0b). The product illustration comes from the [published product artwork](https://cdn.acedata.cloud/a033884259.png).
