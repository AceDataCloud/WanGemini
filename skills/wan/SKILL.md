---
name: wan
description: "Create a Wan video from text, frames, or references and retrieve its original task."
---

# Wan by Ace Data Cloud

Use `wan_list_models` to inspect reference data. Choose the text, image, or all-in-one operation that matches the input. Pass first/last frames using the named fields for the image tool. For the all-in-one tool, pass a `media` array of typed objects with a URL. Confirm model, duration, and resolution before submitting.

Before a request that spends service credits, use the user's existing authorization and review current price. Use the native sensitive setting `Ace Data Cloud Wan API Token` for API Keys and keep credentials out of prompts and logs.

After submitting an authorized generation, retain the original task ID and use `wan_get_task` with `task_id` to retrieve it. Report pending, successful, or failed states as returned. A timeout does not establish a failed submission. Report actual media URLs when the terminal result supplies them. A second generation is a separate action.
