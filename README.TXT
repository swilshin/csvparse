Csvparse
========

Author: Simon Wilshin
License: See included LICENSE file.

Parse CSV files into dictionaries with constructors for data types by columns.
You have a data file, data.csv, that looks something like this:

University of Science and Science Related Stuff- Sensor format 2.1
x (m),y (m),desc\
0.61040329, 0.31642156, "top"
0.42221461, 0.60727215, "bottom"
0.55159858, 0.97126555, "east"
0.49478379, 0.37951991, "west"
0.91615209, 0.82146627, "north"
0.0, 0.0, "south"

So we have a csv file, with front-matter for one line, then a header with
column names, then some data.

You want to read this file into a python dictionary with an entry "x" for the
first two columns which are stored as floats, and the last column stored as a
byte array in utf8 format with any quotes or whitespace removed, and renamed to
"direction" from the current header of "desc". We can specify this format in a
python dictionary as:

f = [
    ("x",["x (m)","y (m)"],float),
    ("direction","desc",lambda s : bytes(s.strip(" \""),'utf8'))
]

You can do this with this library using this command:

from csvparse import loadHeaderedCSV
x = loadHeaderedCSV("path/to/data/data.csv",f,1)

Here you specify the file to process, the format (here f), and the amount of
front-matter, here one line. x will then contain a dictionary as described
above.

Dependencies
============

This uses numpy for vectorisation.
