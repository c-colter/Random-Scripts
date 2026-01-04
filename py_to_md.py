#!/usr/bin/env python3

import argparse

parser = argparse.ArgumentParser(prog="py_to_md",
                                 description="Converts an arbitrary amount of Python files into a Markdown file.")

parser.add_argument("file", nargs="+",
                    help="File(s) to be converted.")
parser.add_argument("-p", "--python", action="store_true",
                    help="Adds 'python' in first line of code block. This is used by some markdown editors to recognize code as Python.")
parser.add_argument("-t", "--title", action="store_true",
                    help="Adds the original file title in the first line of the code block after the language (if provided) as 'title:filename.py'.")

args = parser.parse_args()

def make_markdown(file, include_python=False, include_title=False):
    py_str = "python" if include_python else ""
    title_str = f" title:{file}" if include_title else ""
    file_name, file_ext = file.rsplit(".")
    with open(file, "r") as py_file:
        md_file = open(file_name + ".md", "w")
        md_file.write(f"```{py_str}{title_str}\n" + py_file.read() + "\n```\n")
        md_file.close()

for f in args.file:
    make_markdown(f, include_python=args.python, include_title=args.title)
