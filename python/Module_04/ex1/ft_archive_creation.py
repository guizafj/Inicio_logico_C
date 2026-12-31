#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_archive_creation.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/23 22:43:04 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/26 22:03:37 by fradiaz            ###   ########.fr      #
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
        print(f"Error opening file '{path}': {error}\nData not saved.\n")
    finally:
        if file is not None and not file.closed:
            file.close()
    if not read_ok:
        return
    print("Transform data: \n---\n")
    for processed_line in lines_process:
        print(processed_line, end="")
    route: str = input("\n---\nEnter new file name (or empty): ").strip()
    if not route:
        print("Not saving data.")
        return
    try:
        print(f"Saving data to '{route}'")
        new_file = open(route, "w", encoding="utf-8")
        for processed_line in lines_process:
            new_file.write(processed_line)
        print(f"Data saved in file '{route}'")
    except OSError as error:
        print(f"Error opening file '{route}': {error}\nData not saved.\n")
    finally:
        if new_file is not None and not new_file.closed:
            new_file.close()


def open_file_read() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return
    path: str = sys.argv[1]
    file: typing.IO[str] | None = None
    read_ok: bool = False
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{path}'")
    try:
        file = open(path, "r", encoding="utf-8")
        print("---\n")
        content: str = file.read()
        print(content)
        read_ok = True
    except OSError as error:
        print(f"Error opening file '{path}': {error}")
    finally:
        if file is not None and not file.closed:
            file.close()
            if read_ok:
                print(f"---\nFile '{path}' closed.\n")
    if read_ok:
        write_file(path)


if __name__ == "__main__":
    open_file_read()
