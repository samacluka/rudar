#!/bin/bash

set -o errexit
set -o pipefail
set -o nounset

# Check if the user provided a file path
if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <path_to_text_file>"
  exit 1
fi

input_file="$1"

# Check if the file exists
if [[ ! -f "$input_file" ]]; then
  echo "File not found: $input_file"
  exit 1
fi

# Create temporary file
temp_file="$(mktemp)"

# Ensure temp file cleanup on exit or failure
cleanup() {
  [[ -f "$temp_file" ]] && rm -f "$temp_file"
}
trap cleanup EXIT

in_conditional_block=0
should_skip_block=0
in_else_block=0
conditional_stack=0

# Process file
while IFS= read -r line || [[ -n "$line" ]]; do

  # ---------- @if(VAR) ----------
  if [[ "$line" =~ ^[[:space:]]*@if\(([a-zA-Z0-9_]+)\) ]]; then
    var_name="${BASH_REMATCH[1]}"
    in_conditional_block=1
    in_else_block=0
    ((conditional_stack++)) || true

    if [[ -n "${!var_name:-}" ]]; then
      should_skip_block=0
    else
      should_skip_block=1
    fi
    continue
  fi

  # ---------- @if(!VAR) ----------
  if [[ "$line" =~ ^[[:space:]]*@if\(!([a-zA-Z0-9_]+)\) ]]; then
    var_name="${BASH_REMATCH[1]}"
    in_conditional_block=1
    in_else_block=0
    ((conditional_stack++)) || true

    if [[ -z "${!var_name:-}" ]]; then
      should_skip_block=0
    else
      should_skip_block=1
    fi
    continue
  fi

  # ---------- @else ----------
  if [[ "$line" =~ ^[[:space:]]*@else ]]; then
    if [[ $in_conditional_block -eq 0 ]]; then
      echo "Error: @else without matching @if" >&2
      exit 1
    fi
    if [[ $in_else_block -eq 1 ]]; then
      echo "Error: Duplicate @else in conditional block" >&2
      exit 1
    fi
    
    in_else_block=1
    # Flip the skip flag: if we were skipping, now include; if including, now skip
    should_skip_block=$((1 - should_skip_block))
    continue
  fi

  # ---------- @endif ----------
  if [[ "$line" =~ ^[[:space:]]*@endif ]]; then
    if [[ $in_conditional_block -eq 0 ]]; then
      echo "Error: @endif without matching @if" >&2
      exit 1
    fi
    
    ((conditional_stack--)) || true
    if [[ $conditional_stack -eq 0 ]]; then
      in_conditional_block=0
      should_skip_block=0
      in_else_block=0
    fi
    continue
  fi

  # ---------- Skip block content ----------
  if [[ "$in_conditional_block" -eq 1 && "$should_skip_block" -eq 1 ]]; then
    continue
  fi

  # ---------- Variable substitution ----------
  while [[ "$line" =~ \$\{([a-zA-Z0-9_]+)\} ]]; do
    var_name="${BASH_REMATCH[1]}"
    var_value="${!var_name:-}"

    if [[ -n "$var_value" ]]; then
      line="${line//\$\{$var_name\}/$var_value}"
    else
      break
    fi
  done

  printf '%s\n' "$line"

done < "$input_file" > "$temp_file"

# Check for unmatched @if
if [[ $conditional_stack -ne 0 ]]; then
  echo "Error: Unclosed @if block(s)" >&2
  exit 1
fi

# Overwrite original file
mv "$temp_file" "$input_file"

# Prevent trap from deleting moved file
trap - EXIT

echo "File updated successfully: $input_file"