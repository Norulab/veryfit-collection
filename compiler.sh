#!/bin/bash
set -euo pipefail
if [[ $# != 2 ]]; then
    echo "Usage: bash compiler.sh repertoire-VeryLoad executable-de-sortie" >&2
    exit 2
fi
src=$(cd "$1/CloudDialMake" && pwd)
here=$(cd "$(dirname "$0")" && pwd)
out=$2
if [[ $out != /* ]]; then out="$PWD/$out"; fi
build=$(mktemp -d)
trap 'cd / && rm -f -- "$build"/*.o "$build/bitmap_tool.c" && rmdir "$build"' EXIT
cd "$build"
# Initialise the reserved RAW header bytes before CloudDialMake writes any fields.
sed 's/font_head_t \*font_head = (font_head_t \*) data_buff;/& memset(font_head,0,sizeof(*font_head));/' "$src/bitmap_tool.c" > bitmap_tool.c
cc -O2 -ftrivial-auto-var-init=zero -I"$src" -c bitmap_tool.c "$src"/{bitmap,lz4,fastlz_util,fastlz,protocol_func_table}.c
c++ -O2 -ftrivial-auto-var-init=zero -std=c++17 -include limits.h -DMAX_PATH=PATH_MAX -I"$src" -c "$src"/{make_watch_face,file_tool,json_reader,json_value,json_writer,debug}.cpp "$here/compiler.cpp"
c++ ./*.o -o "$out"
