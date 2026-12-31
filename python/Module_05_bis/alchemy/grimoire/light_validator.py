# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   light_validator.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 20:53:50 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/29 22:23:12 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients
    allow_ingredients: list[str] = light_spell_allowed_ingredients()
    text = ingredients.lower()
    for item in allow_ingredients:
        if item.lower() in text:
            return "VALID"
    return "INVALID"
