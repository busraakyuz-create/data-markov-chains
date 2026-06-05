# Markov Chains

## Overview

This project demonstrates the behavior of a Markov Chain using a transition matrix and state vectors.

## Transition Matrix

P =

[[0.8, 0.2],
[0.3, 0.7]]

Each row sums to 1, representing a valid probability distribution.

## Initial State

v = [1, 0]

## Process

The state vector is repeatedly multiplied by the transition matrix:

v_next = v × P

The probabilities evolve over time and converge toward a stable distribution.

## Result

The chain converges to a steady-state distribution approximately equal to:

[0.6, 0.4]

This demonstrates the long-term behavior of Markov Chains.
