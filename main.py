#!/usr/bin/env python3
"""
Root entry point for J.Klos Fine Jewelers Local Rank Tracker.
Delegates to jklos_maps_tracker/main.py.
"""
import sys
from pathlib import Path

tracker_dir = Path(__file__).resolve().parent / "jklos_maps_tracker"
if str(tracker_dir) not in sys.path:
    sys.path.insert(0, str(tracker_dir))

if __name__ == "__main__":
    from jklos_maps_tracker.main import main
    main()
