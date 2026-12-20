# MCP Tool Reference

All tools are registered by the local Power Browser MCP server and use the stdio transport.

| Tool | Parameters | Purpose |
|---|---|---|
| browser_navigate | url: string | Navigate the current tab to a public HTTP(S) URL. |
| browser_inspect | tab_index: integer = 0 | Read URL, title, and bounded visible text. |
| browser_click | selector: string, tab_index: integer = 0 | Click the first matching CSS selector. |
| browser_fill | selector: string, value: string, tab_index: integer = 0 | Fill the first matching form element. |
| browser_screenshot | tab_index: integer = 0 | Save a full-page PNG screenshot and return its path. |
| browser_back | tab_index: integer = 0 | Go backward in tab history. |
| browser_forward | tab_index: integer = 0 | Go forward in tab history. |
| browser_tabs | none | List managed tabs and their metadata. |
| browser_new_tab | url: string or null | Create a tab, optionally navigating to a public URL. |
| browser_select_tab | tab_index: integer | Bring a tab to the foreground. |
| browser_close_tab | tab_index: integer | Close a tab. |
| browser_shutdown | none | Close Chromium and release resources. |

## Selector guidance

The click and fill tools accept CSS selectors. Prefer stable IDs, names, labels, and semantic attributes. Selectors are evaluated against the live page; a page can change between inspection and action.

## Output and limits

Page text is truncated to POWER_BROWSER_MAX_TEXT_CHARS. Tabs are bounded by POWER_BROWSER_MAX_TABS. Navigation and locator operations use POWER_BROWSER_TIMEOUT_MS.

## Security boundary

Only public HTTP/HTTPS destinations are allowed. Requests that resolve to non-public addresses are blocked. The server does not expose raw CDP, arbitrary JavaScript evaluation, arbitrary filesystem access, downloads, or cookie export.
