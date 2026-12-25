# Intake: 45

## Problem

Add a compile check to CI

Add a CI check that byte-compiles every Python file (python3 -m compileall -q .) on push and pull request, in the existing ci workflow.

## Goals

- G-1: CI byte-compiles every Python file with `python3 -m compileall -q .` on push and pull request, in the existing ci workflow · success signal: the ci workflow runs the command and passes

## Users

N/A (chore)

## In scope / Out of scope

N/A (chore)

## Assumptions

- The check is a new step in the existing `test` job of `ci.yml`, not a new job.

## Open questions

- none
