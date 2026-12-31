#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_ancient_text.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/23 20:44:38 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/26 21:39:39 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
import typing


def open_file_read() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    path: str = sys.argv[1]
    file: typing.IO[str] | None = None
    read_ok: bool = False
    print("=== Cyber Archives Recovery ===")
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
                print(f"---\nFile '{path}' closed.")


if __name__ == "__main__":
    open_file_read()
