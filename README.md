# Agoge Minecraft

Un petit serveur de survie Minecraft Java 26.3 : son datapack, son pack de textures et ses réglages.

## Datapack (`datapack/`)
- Position de la mort affichée dans le chat
- Tête du joueur laissée à sa mort
- Un niveau d'XP offert à chaque progrès
- Message de bienvenue à la première connexion

À copier dans `world/datapacks/agoge`, puis `/minecraft:reload`. Le texte de bienvenue (`accueil.mcfunction`) décrit ce serveur : à adapter.

Réglages complémentaires, à taper une fois dans la console :

```
scoreboard objectives add morts deathCount "Morts"
scoreboard objectives setdisplay list morts
scoreboard objectives add vie health "❤"
scoreboard objectives setdisplay below_name vie
gamerule minecraft:players_sleeping_percentage 0
gamerule minecraft:spawn_phantoms false
```

`regenerer-progres.py <version>` recrée les progrès pour une autre version de Minecraft.

## Pack de textures (`pack-textures/Agoge/`)
- **Vue dégagée** : feu, bouclier et totem abaissés, citrouille sans masque, givre, pluie et neige discrets, herbes courtes, verre sans traces, sons du portail, de la pluie et des Ghasts moins forts
- **Repères** : cultures mûres, ruches pleines, minerais, blocs infestés, puissance de la redstone, outils presque cassés

**[Télécharger Agoge.zip](https://github.com/TherenceFrn/agoge-minecraft/releases/download/pack/Agoge.zip)**, puis le placer dans `.minecraft/resourcepacks/` sans le décompresser. Avec OptiFine, les vitres ne sont plus connectées : ses textures ne sont pas redistribuées ici. Les scripts `1` à `3` montrent comment le pack a été construit à partir des fichiers du jeu.

## Serveur (`serveur/`)
Paper dans un conteneur Podman (Quadlet), avec une sauvegarde toutes les heures, gardée 7 jours. Remplacer `WHITELIST`, `UID` et `GID` avant usage. `EULA=TRUE` vaut acceptation du [contrat Minecraft](https://aka.ms/MinecraftEULA).

---
Projet non officiel, sans lien avec Mojang ni Microsoft. Les textures et données dérivées de Minecraft restent la propriété de Mojang.
