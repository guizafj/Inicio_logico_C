#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_archive_creation.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/23 22:43:04 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/24 12:16:55 by fradiaz            ###   ########.fr      #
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
    lines_process: list[str] = []
    try:
        print("Transform data:\n"
            "---")
        file = open(path, "r", encoding='UTF-8')
        for line in file:
            lines_process.append(transform_line(line))
        file.close()
        for _ in lines_process:
            print(_, end="")
        route: str | None = None
        route = input("Enter new file name (or empty): ").strip()
        if not route:
            print("Not saving data")
            return
        else:
            file = open(path, "w", encoding="utf-8")
            for line in lines_process:
                file.write(line)
            print(f"save data to {route}")
    except OSError as error:
        print(error)
    finally:
        if file != None:
            print(
                "---\n"
                f"File '{sys.argv[1]} 'closed.")
            file.close()




def open_file_read() -> None:
    if len(sys.argv) < 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        try:
            print("=== Cyber Archives Recovery ===")
            print(f"Accesing file '{sys.argv[1]}'")
            file: typing.IO[str] | None = None
            file = open(sys.argv[1], "r")
            print("---\n")
            content: str = file.read()
            print(content)
        except OSError as error:
            print(f"Error opening file '{sys.argv[1]}': {error}")
        finally:
            if file != None:
                print(
                    "---\n"
                    f"File '{sys.argv[1]} 'closed.")
                file.close()
                write_file(sys.argv[1])


if __name__  == "__main__":
    open_file_read()
