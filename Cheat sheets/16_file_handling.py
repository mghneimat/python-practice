"""
TOPIC: File handling
WHAT:  Reading and writing files
USE:   Saving and loading data
NOTE:  Works in a temporary folder, your files are safe

Files keep data after the program ends: test data, reports, logs.
Set encoding="utf-8" so results match on every operating system.
"""
import os, tempfile
from pathlib import Path
os.chdir(tempfile.mkdtemp())

# === 1. MODES ===
# The mode decides what you may do and whether existing content is kept.
# r read, w overwrite, a append, x create only, b binary, + read and write

# === 2. WRITE ===
# Create reports or output files.
# "with" closes the file for you
with open("a.txt", "w", encoding="utf-8") as f:
    # write(text): returns characters written
    print(f.write("one\n"))             # 4

    # writelines(list): adds no newlines itself
    f.writelines(["two\n", "three\n"])

# === 3. READ METHODS ===
# The file keeps a cursor; each read continues where the last one stopped.
with open("a.txt", encoding="utf-8") as f:
    # readline(): one line
    print(repr(f.readline()))           # 'one\n'

    # readlines(): the rest as a list
    print(f.readlines())                # ['two\n', 'three\n']

    # seek(pos): move the cursor
    f.seek(0)

    # tell(): current position
    print(f.tell())                     # 0

    # read(n): n characters, all if no n
    print(f.read(3))                    # one

    # readable(), writable(), seekable()
    print(f.readable(), f.writable(), f.seekable())  # True False True

    # name, mode, closed (attributes)
    print(f.name, f.mode, f.closed)     # a.txt r False

    # isatty(): is it a terminal
    print(f.isatty())                   # False

    # fileno(): OS file number
    number = f.fileno()

# === 4. OTHER METHODS ===
# Rarely needed: force saving, or shorten a file.
f = open("a.txt", "r+", encoding="utf-8")

# flush(): push buffered data out
f.flush()

# truncate(size): cut the file
f.truncate(3)

# close(): needed without "with"
f.close()

# === 5. LOOP OVER LINES ===
# Reads one line at a time, so it works for very large log files.
with open("a.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())             # one

# === 6. PATHLIB ===
# Handles paths correctly on Windows, macOS and Linux; shortest for small
# files.
p = Path("data") / "b.txt"

# mkdir(): make a folder
p.parent.mkdir(exist_ok=True)

# write_text() / read_text()
p.write_text("hi", encoding="utf-8")
print(p.read_text(encoding="utf-8"))    # hi

# exists(), name, suffix
print(p.exists(), p.name, p.suffix)     # True b.txt .txt

# glob(): find files
print([x.name for x in Path(".").glob("*.txt")])  # ['a.txt']

# unlink(): delete
p.unlink()

# === 7. GOTCHAS ===
# "w" erases the file as soon as it opens
