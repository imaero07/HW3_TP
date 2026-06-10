#!/bin/bash

case "$1" in
  build_generator)
    docker build -t generator ./generator

    ;;
  run_generator)
    docker run -v $(pwd)/data:/data generator
    ;;
  create_local_data)
    docker run -v $(pwd)/local_data:/data generator
    ;;
  build_reporter)
    docker build -t reporter ./reporter
    ;;
  run_reporter)
    docker run -v $(pwd)/data:/data reporter
    ;;
  structure)
    find .
    ;;
  clear_data)
    rm -f data/*.csv
    rm -f data/*.html
    ;;
  inside_generator)
    docker run --rm -v $(pwd)/data:/data generator ls /data
    ;;
  inside_reporter)
    docker run --rm -v $(pwd)/data:/data reporter ls /data
    ;;


esac