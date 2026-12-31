#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_stream_management.py                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/26 11:45:54 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/26 21:43:53 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
import typing


def transform_line(line: str) -> str:
    is_new_line: bool = line.endswith("\n")
    content: str = line.rstrip("\r\n")
    if is_new_line:
        return f"{content}#\n"
    return f"{content}#"


def write_file(path: str) -> None:
    file: typing.IO[str] | None = None
    new_file: typing.IO[str] | None = None
    lines_process: list[str] = []
    read_ok: bool = False
    try:
        file = open(path, "r", encoding="utf-8")
        line: str = file.readline()
        while line != "":
            lines_process.append(transform_line(line))
            line = file.readline()
        read_ok = True
    except OSError as error:
        sys.stderr.write(
            f"[STDERR] Error reading file '{path}': {error}\nData not saved.\n"
        )
    finally:
        if file is not None and not file.closed:
            file.close()
    if not read_ok:
        return
    sys.stdout.write("\nTransform data: \n---\n\n")
    for processed_line in lines_process:
        sys.stdout.write(processed_line)
    sys.stdout.write("\n---\nEnter new file name (or empty): ")
    sys.stdout.flush()
    route: str = sys.stdin.readline().strip()
    if not route:
        sys.stdout.write("Not saving data.\n")
        return
    try:
        sys.stdout.write(f"Saving data to '{route}'\n")
        new_file = open(route, "w", encoding="utf-8")
        for processed_line in lines_process:
            new_file.write(processed_line)
        sys.stdout.write(f"Data saved in file '{route}'\n")
    except OSError as error:
        sys.stderr.write(
            f"[STDERR] Error opening file '{route}': "
            f"{error}\nData not saved.\n"
        )
    finally:
        if new_file is not None and not new_file.closed:
            new_file.close()


def open_file_read() -> None:
    if len(sys.argv) != 2:
        sys.stdout.write("Usage: ft_stream_management.py <file>\n")
        return
    path: str = sys.argv[1]
    file: typing.IO[str] | None = None
    read_ok: bool = False
    sys.stdout.write("=== Cyber Archives Recovery & Preservation ===\n")
    sys.stdout.write(f"Accessing file '{path}'\n")
    try:
        file = open(path, "r", encoding="utf-8")
        sys.stdout.write("---\n\n")
        content: str = file.read()
        sys.stdout.write(content)
        read_ok = True
    except OSError as error:
        sys.stderr.write(f"[STDERR] Error opening file '{path}': {error}\n")
    finally:
        if file is not None and not file.closed:
            file.close()
            if read_ok:
                sys.stdout.write(f"\n---\nFile '{path}' closed.\n")
    if read_ok:
        write_file(path)


if __name__ == "__main__":
    open_file_read()
