#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   dark_validator.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 21:15:33 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/29 22:55:19 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allow_ingredients: list[str] = dark_spell_allowed_ingredients()
    text = ingredients.lower()
    for item in allow_ingredients:
        if item.lower() in text:
            return 'VALID'
    return "INVALID"
