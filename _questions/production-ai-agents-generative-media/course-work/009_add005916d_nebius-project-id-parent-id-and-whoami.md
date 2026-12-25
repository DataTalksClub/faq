---
id: add005916d
question: How do I find my Nebius project ID, set it for the CLI (`parent-id`), and
  what does `nebius iam whoami` show?
sort_order: 9
---

In the Nebius console (https://console.nebius.com), open the project switcher and choose “Copy project ID”. The ID starts with `project-`. The project name (for example `default-project-eu-north1`) is not the ID.

Set the CLI config to use that project ID, then verify it:

```bash
# Replace project-... with the ID you copied from the console.
PROJECT_ID=project-...
nebius config set parent-id "$PROJECT_ID"
nebius config get parent-id
nebius ai endpoint list
```

`nebius ai endpoint list` is a read-only check. It should list your Endpoints, or return an empty list, without a project/region configuration error. This also resolves errors like `ValidationError: Project or region configuration is missing or ambiguous` or `default parent id is not specified`.

`nebius iam whoami` shows the account the CLI is authenticated as; it does not print the project ID. The CLI uses the project from `parent-id`.

If you haven’t installed and logged in to the CLI yet, first follow the Nebius CLI setup (https://docs.nebius.com/cli/install). If `nebius profile create` says the profile already exists, log in again with `nebius profile update default` instead.