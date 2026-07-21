import os

from zorg.world import build_world


def sl(e, m, p="zorg_save.txt"):
    try:
        if m == 1:
            d = e.player.name + "|" + str(e.player.health) + "|" + str(e.player.strength) + "|" + e.player.location.name + "|"
            for i in e.player.inventory:
                d = d + i.name + ";" + i.description + ","
            f = open(p, "w")
            f.write(d)
            f.close()
            return "Game saved."
        if m == 2:
            if not os.path.exists(p):
                return "No save file."
            f = open(p)
            d = f.read()
            f.close()
            x = d.split("|")
            e.player.name = x[0]
            e.player.health = int(x[1])
            e.player.strength = int(x[2])
            r = build_world()
            seen = []
            q = [r]
            ok = 0
            while q:
                c = q.pop(0)
                if c.name in seen:
                    continue
                seen.append(c.name)
                if c.name == x[3]:
                    e.player.location = c
                    ok = 1
                    break
                for k in c.exits:
                    q.append(c.exits[k])
            if ok == 0:
                e.player.location = r
            from zorg.item import Item
            e.player.inventory = []
            for t in x[4].split(","):
                if t != "":
                    e.player.inventory.append(Item(t.split(";")[0], t.split(";")[1]))
            return "Game loaded."
    except:
        return "Error."
