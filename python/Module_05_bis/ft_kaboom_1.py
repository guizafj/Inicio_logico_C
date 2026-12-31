# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   ft_kaboom_1.py                                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 21:34:26 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/30 10:41:18 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def make_spell() -> None:
    print("=== Kaboom 1 ===\n"
          "Access to alchemy/grimoire/dark_spellbook.py directly\n"
          "Test import now - THIS WILL RAISE A CAUGHT EXCEPTION")
    try:
        from alchemy.grimoire.dark_spellbook import dark_spell_record
        spell_unnatural = dark_spell_record("Unnatural", "Frogs, cecio, talio")
    except ImportError as error:
        print(error)
    else:
        print(f"Testing record dark spell: {spell_unnatural}")


if __name__ == "__main__":
    make_spell()
