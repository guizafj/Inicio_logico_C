#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_ancient_text.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/23 20:44:38 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/23 22:42:57 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
import typing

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
                    f"File '{sys.argv[1]}'closed.")
                file.close()

if __name__  == "__main__":
    open_file_read()
