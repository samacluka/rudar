#!/bin/bash

# Check if the user provided a file path
if [ -z "$1" ]; then
  echo "Usage: $0 <path_to_text_file>"
  exit 1
fi

# Check if the file exists
if [ ! -f "$1" ]; then
  echo "File not found: $1"
  exit 1
fi

# Create a temporary file
temp_file=$(mktemp)

# Read the file line by line, handling variables properly
while IFS= read -r line || [[ -n "$line" ]]; do
  while [[ "$line" =~ \$\{([a-zA-Z0-9_]+)\} ]]; do
    var_name="${BASH_REMATCH[1]}"
    var_value="${!var_name}"
    if [[ -n "$var_value" ]]; then
      line="${line//\$\{$var_name\}/$var_value}"
    else
      break
    fi
  done
  echo "$line" >> "$temp_file"
done < "$1"

# Overwrite the original file
mv "$temp_file" "$1"

echo "File updated successfully: $1"
