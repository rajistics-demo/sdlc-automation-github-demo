#!/usr/bin/env bash
# Use a Git-local marker so the probe leaves the working tree clean.
probe_marker="$(git rev-parse --git-path openhands-setup-probe)" &&
    printf '%s\n' 'OPENHANDS_SETUP_RAN' > "$probe_marker" &&
    printf '%s\n' 'OPENHANDS_SETUP_RAN'
