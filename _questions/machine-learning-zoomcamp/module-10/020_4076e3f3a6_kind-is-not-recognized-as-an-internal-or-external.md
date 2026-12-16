---
id: 4076e3f3a6
question: "Why is kind not recognized after installing it on Windows?"
sort_order: 20
---

Open a new PowerShell window after installing kind, then run `Get-Command kind` and `kind version`. If it works in a new PowerShell window but fails in Git Bash, restart Git Bash so it reads the updated PATH.

For a manual installation, download the build for your Windows architecture from the [kind quick start](https://kind.sigs.k8s.io/docs/user/quick-start/#installation), name it `kind.exe`, and add its folder to Windows PATH. To distinguish an install problem from a PATH problem, call it by its full path. In PowerShell, for example, use `& 'C:\tools\kind.exe' version` if you saved it there.
