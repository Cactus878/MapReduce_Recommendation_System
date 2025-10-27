#!/usr/bin/env python
"""reducer.py"""

import sys
import math
import re

for line in sys.stdin:
    
    line = re.sub('\(([\d.]+),([\d.]+)\)\t\(([\d.]+),([\d.]+)\)', '\1,\2,\3,\4', line)
    movieIdOne, movieIdTwo, movieRatingOne, movieRatingTwo = line.split(',')