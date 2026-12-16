---
id: 1602e81eaa
question: "Why can a GitHub Actions push to GHCR be denied after login succeeds?"
sort_order: 8
---

Check which repository the Actions token belongs to and whether that repository can write to the package. Grant the publish job `packages: write`, authenticate to `ghcr.io` with the job's `GITHUB_TOKEN`, and use the correct repository or organization owner in the image tag.

For an existing package, also check Package settings → Manage Actions access. Add the workflow repository with Write access if the package doesn't inherit suitable repository permissions. For a new package, check whether organization policy permits creating it. A successful login establishes authentication. It doesn't show that the token has permission to push the particular package.

See [GitHub's package permissions guide](https://docs.github.com/en/packages/learn-github-packages/about-permissions-for-github-packages) and [the Container registry guide](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry).
