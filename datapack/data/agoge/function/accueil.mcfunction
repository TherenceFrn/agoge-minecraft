tag @s add agoge_accueil
tellraw @s ["", {"text": "⚔ ", "color": "dark_red"}, {"text": "Bienvenue sur Agoge, ", "color": "gold", "bold": true}, {"selector": "@s", "color": "gold", "bold": true}, {"text": " ⚔", "color": "dark_red"}]
tellraw @s {"text": "Ce qui change ici :", "color": "gray", "italic": true}
tellraw @s ["", {"text": " • ", "color": "dark_red"}, {"text": "Morts", "color": "gold"}, {"text": " : compteur affiché avec Tab", "color": "gray"}]
tellraw @s ["", {"text": " • ", "color": "dark_red"}, {"text": "Vie", "color": "gold"}, {"text": " : les ❤ de l'autre joueur sous son pseudo", "color": "gray"}]
tellraw @s ["", {"text": " • ", "color": "dark_red"}, {"text": "Position", "color": "gold"}, {"text": " : tes coordonnées dans le chat quand tu meurs", "color": "gray"}]
tellraw @s ["", {"text": " • ", "color": "dark_red"}, {"text": "Tête", "color": "gold"}, {"text": " : tu laisses ta tête en mourant", "color": "gray"}]
tellraw @s ["", {"text": " • ", "color": "dark_red"}, {"text": "Progrès", "color": "gold"}, {"text": " : un niveau d'XP offert à chaque progrès", "color": "gray"}]
tellraw @s ["", {"text": " • ", "color": "dark_red"}, {"text": "Nuit", "color": "gold"}, {"text": " : il suffit qu'un seul joueur dorme", "color": "gray"}]
tellraw @s ["", {"text": " • ", "color": "dark_red"}, {"text": "Phantoms", "color": "gold"}, {"text": " : désactivés", "color": "gray"}]
tellraw @s ["", {"text": " • ", "color": "dark_red"}, {"text": "Sauvegardes", "color": "gold"}, {"text": " : toutes les heures, gardées 7 jours", "color": "gray"}]
tellraw @s {"text": "Bonne survie !", "color": "gold"}
