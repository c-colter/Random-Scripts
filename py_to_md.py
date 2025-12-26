"""
Converts an arbitrary number of given python files into simple md files
"""

#!/usr/bin/env python3

from sys import argv

for file in argv[1:]:
    with open(file, "r") as f:
        md_file = open(file + ".md", "w")
        md_file.write("```\n" + f.read() + "\n```")
        md_file.close()

