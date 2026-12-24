# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   ft_data_alchemist.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/19 13:59:42 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/19 15:08:51 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random

players = [
    "Martina", "fran", "Lu", "bea", "Leo", "leia", "Carlos", "Ode",
    "yuls", "javier", "Alberto"
]

players_capitalize = [player.capitalize() for player in players]
players_only = [player for player in players
                if player == player.capitalize()]

score_players = {key.capitalize(): random.randint(0, 500) for key in players}
average = sum(score_players.values()) / len(score_players.items())
score_players_top = {key: value for key, value in score_players.items()
                     if value > average}


if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")
    print(f"Initial list of players: {players}")
    print(f"New list whit all names capitalize: {players_capitalize}")
    print(f"New list of capitalize names only: {players_only}\n")
    print(f"Score dict: {score_players}")
    print(f"Score average is {round(average, 2)}")
    print(f"High scores: {score_players_top}")
