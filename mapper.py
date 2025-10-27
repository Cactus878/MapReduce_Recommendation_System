#!/usr/bin/env python
"""mapper.py"""

import sys
import csv
from math import sqrt

reader = csv.reader(sys.stdin)
current_user_id = 0
movies = []
ratings = []

header = next(reader)

for row in reader:
    if len(row) >= 3:
        if current_user_id != row[0]:
            i = 0
            j = 0
            while i < len(movies):
                j=i+1
                while j < len(movies):
                    var = "(%s,%s)\t(%s,%s)" % (movies[i], movies[j], ratings[i], ratings[j])
                    print(var)
                    j+=1
                i+=1
            current_user_id = row[0]
            movies = []
            ratings = []
        movies.append(row[1])
        ratings.append(row[2])
