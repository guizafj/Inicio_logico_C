#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_vault_security.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/26 12:48:18 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/26 21:44:16 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def secure_archive(
    path: str, option: str = "r", content: str = ""
) -> tuple[bool, str]:
    try:
        if option == "r":
            with open(path, "r", encoding="utf-8") as file:
                return (True, file.read())
        elif option == "w":
            with open(path, "w", encoding="utf-8") as file:
                file.write(content)
                return (True, "Content successfully written to file")
        else:
            return (False, f"Invalid option: '{option}'")
    except OSError as error:
        return (False, str(error))


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    res = secure_archive("texto.txt")
    print(res)

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    if res[0]:
        print(secure_archive("new_text.txt", "w", res[1]))
