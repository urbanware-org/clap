#!/usr/bin/env python

import pathlib
import sys

import clap

p = clap.Parser()

p.set_description("Example to read a file and write its content into "
                  "another.")

p.set_epilog("Further information and usage examples can be found inside the "
             "documentation file for this script.")

# Required arguments
p.add_value("-i", "--input-file", "source file where to read the data from",
            "input_file", None, True, pathlib.Path)
p.add_value("-o", "--output-file", "destination file where to write data "
            "into", "output_file", None, True, pathlib.Path)
p.add_predef("-t", "--file-type", "type of the file", "file_type",
             ["binary", "raw"], True)

# Optional arguments
p.add_value("-b", "--buffer-size", "buffer size in bytes", "buffer_size",
            4096, False, int)
p.add_switch("-s", "--simulate", "do not create the output file", "simulate",
             True, False)

if len(sys.argv) == 1:
    p.error("At least one required argument is missing.")
elif ("-h" in sys.argv) or ("--help" in sys.argv):
    p.print_help()
    sys.exit(0)

args = p.parse_args()

print(f"Input file path:    {args.input_file}")
print(f"Output file path:   {args.output_file}")
print(f"File type:          {args.file_type}")
print(f"Buffer size:        {args.buffer_size}")
print(f"Simulate:           {args.simulate}")
