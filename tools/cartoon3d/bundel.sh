#!/bin/sh
# NM=map met node_modules (three@0.175 postprocessing@6.37 esbuild)  sh bundel.sh uit.js [verhaal.ts]
NODE_PATH=$NM $NM/.bin/esbuild ${2:-meer.ts} --bundle --format=iife --minify-whitespace --outfile=$1 --log-level=warning
