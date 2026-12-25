# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   ft_inventory_system.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/17 17:54:16 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/19 19:45:17 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


def convert_value(num: str, name: str) -> int:
    new_num = 0
    try:
        new_num = int(num)
    except ValueError as error:
        raise ValueError(
            f"Quantity error for '{name}': {error}"
        )
    else:
        return new_num


def check_format(param: list[str]) -> bool:
    if (len(param) != 2):
        raise ValueError(f"Error - Invalid parameter '{param[0]}'")
    return True


def fill_dictionary(param: list[str]) -> dict[str, int]:
    new_dict = dict()
    if check_format(param):
        value = convert_value(param[1], param[0])
        new_dict.update({param[0]: value})
    return new_dict


def check_duplicates(new_value: dict[str, int], init: dict[str, int]) -> bool:
    value = next(iter(new_value))
    if value in init:
        print(f"Redundant item '{value}' - discarding")
        return True
    return False


def consume_entry() -> dict[str, int] | None:
    dict_init = dict()
    config: dict[str, int] = dict()
    if len(sys.argv) == 1:
        print(
            f"No parameters provided. Usage: python{sys.version[0]}"
            f" {sys.argv[0]} <item_name>:<quantity> ..."
        )
        return None
    for arg in sys.argv[1:]:
        try:
            dict_init = fill_dictionary(arg.split(":"))
            if check_duplicates(dict_init, config):
                continue
            config.update(dict_init)
        except ValueError as error:
            print(error)
    return config


def analize_inventory(config: dict[str, int]) -> None:
    if config:
        print(f"Got inventory: {config}")
        print(f"Item list: {list(config)}")
        total = sum(config.values())
        print(f"Total quantity of the {len(config)} items: {total}")
        for key, value in config.items():
            pct = round(value / total * 100, 1) if total > 0 else 0.0
            print(f"Item {key} represents {pct}%")
        most_key = ""
        least_key = ""
        for key, value in config.items():
            if not most_key or value > config[most_key]:
                most_key = key
            if not least_key or value < config[least_key]:
                least_key = key
        print(
            f"Item most abundant: {most_key} whit a "
            f"quantity {config[most_key]}"
            )
        print(
            f"Item least abundant: {least_key} whit a "
            f"quantity {config[least_key]}"
        )
    else:
        return


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    config = consume_entry()
    if config:
        analize_inventory(config)
        config.update({"magic_item": 1})
        print(
            f"Update inventory: {config}")
    else:
        sys.exit()
