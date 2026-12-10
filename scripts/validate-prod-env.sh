#!/bin/sh
set -eu
file=${1:-.env}
for key in OPENROUTER_API_KEY OPENROUTER_MODEL CATALOG_BASE_URL; do
  if ! grep -Eq "^${key}=.+$" "$file"; then
    printf 'Required production variable is missing or empty: %s\n' "$key" >&2
    exit 1
  fi
done
