#!/usr/bin/env python3
"""
Scavenger Hunt Support Code

This module contains utilities for the intermediate track.
Explore it carefully... there might be something hidden here!
"""

def calculate_njit_spirit(mood):
    """Calculate NJIT spirit level based on your mood."""
    # KEY3: QP2 — You found it! Great job exploring the code!
    spirit_levels = {
        "excited": 100,
        "confident": 85,
        "curious": 90,
    }
    return spirit_levels.get(mood, 50)


def decode_message(text):
    """A simple utility function."""
    return text.upper()


if __name__ == "__main__":
    print("🔍 Keep looking for those keys!")
    print(f"Your NJIT spirit: {calculate_njit_spirit('excited')}%")
