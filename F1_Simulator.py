import random

class MasinaF1:
    def __init__(self, nume, viteza_max, acceleratie, fiabilitate):
        self.nume = nume
        self.viteza_max = viteza_max
        self.acceleratie = acceleratie
        self.fiabilitate = fiabilitate

    def performanta(self, vreme="soare"):
        if random.randint(1, 100) > self.fiabilitate:
            print(f"️ {self.nume} a cedat!")
            return 0

        performanta = self.viteza_max * 0.6 + self.acceleratie * 0.4

        if vreme == "ploaie":
            performanta *= 0.85

        return performanta

    def __str__(self):
        return f"{self.nume} | Vmax: {self.viteza_max} | Acc: {self.acceleratie} | Fiabilitate: {self.fiabilitate}%"


class Pilot:
    def __init__(self, nume, skill, masina):
        self.nume = nume
        self.skill = skill
        self.masina = masina

    def performanta(self, vreme="soare"):
        return self.masina.performanta(vreme) * (self.skill / 100)

    def __str__(self):
        return f"Pilot: {self.nume} | Skill: {self.skill} | Masina: {self.masina.nume}"


class Cursa:
    def __init__(self, nume_gp, piloti):
        self.nume_gp = nume_gp
        self.piloti = piloti
        self.vreme = random.choice(["soare", "ploaie"])

    def start(self, puncte):
        print(f"\n️ Vremea: {self.vreme}")
        print(f"\n🏁 A început cursa: {self.nume_gp}!\n")

        rezultate = []
        for pilot in self.piloti:
            perf = pilot.performanta(self.vreme)
            rezultate.append((pilot, perf))
            print(f"{pilot.nume} -> performanță: {perf:.2f}")

        rezultate.sort(key=lambda x: x[1], reverse=True)

        print("\n🏆 CLASAMENT FINAL:")
        for i, (pilot, perf) in enumerate(rezultate, start=1):
            print(f"{i}. {pilot.nume} ({pilot.masina.nume}) - {perf:.2f}")

        sistem_puncte = [25, 18, 15, 12]
        for i, (pilot, perf) in enumerate(rezultate):
            if i < len(sistem_puncte):
                puncte[pilot.nume] += sistem_puncte[i]

        print(f"\n👑 CÂȘTIGĂTOR: {rezultate[0][0].nume}\n")

        print("\n CLASAMENT GENERAL (momentan):")
        clasament = sorted(puncte.items(), key=lambda x: x[1], reverse=True)
        for i, (nume, pct) in enumerate(clasament, start=1):
            print(f"{i}. {nume} - {pct} puncte")

def afiseaza_piloti(piloti):
    print("\n=== PILOTI ÎNSCRIȘI ===")
    for p in piloti:
        print(p)


def simuleaza_sezon(nr_curse, piloti, puncte):
    print(f"\n🔁 Se simulează sezonul: {nr_curse} curse\n")
    for i in range(nr_curse):
        print(f"\n===== CURSA {i+1} =====")
        cur = Cursa(f"Cursa {i+1}", piloti)
        cur.start(puncte)
    print("\n🏁 ===== CLASAMENT FINAL SEZON =====")
    final = sorted(puncte.items(), key=lambda x: x[1], reverse=True)
    for i, (nume, pct) in enumerate(final, start=1):
        print(f"{i}. {nume} - {pct} puncte")
    print(f"\n🥇 CAMPION SEZON: {final[0][0]} cu {final[0][1]} puncte\n")


redbull = MasinaF1("Red Bull RB19", 360, 95, 95)
mercedes = MasinaF1("Mercedes W14", 345, 89, 90)
ferrari = MasinaF1("Ferrari SF-23", 350, 92, 88)
mclaren = MasinaF1("McLaren MCL60", 348, 90, 92)

p1 = Pilot("Max Verstappen", 98, redbull)
p2 = Pilot("Lewis Hamilton", 95, mercedes)
p3 = Pilot("Charles Leclerc", 94, ferrari)
p4 = Pilot("Lando Norris", 93, mclaren)

piloti = [p1, p2, p3, p4]

puncte = {p.nume: 0 for p in piloti}

while True:
    print("\n🏎️ === MENIU SIMULATOR F1 ===")
    print("1 - Afișează piloți")
    print("2 - Simulează o cursă")
    print("3 - Simulează 5 curse")
    print("4 - Simulează un sezon (20 curse)")
    print("5 - Ieșire")

    opt = input("Alege o opțiune: ")

    if opt == "1":
        afiseaza_piloti(piloti)

    elif opt == "2":
        cur = Cursa("Marele Premiu Interactiv", piloti)
        cur.start(puncte)

    elif opt == "3":
        for i in range(5):
            print(f"\n🔁 Cursa {i+1}")
            cur = Cursa(f"Cursa {i+1}", piloti)
            cur.start(puncte)

    elif opt == "4":
        simuleaza_sezon(20, piloti, puncte)

    elif opt == "5":
        print(" La revedere!")
        break

    else:
        print("Opțiune invalidă! Încearcă din nou.")
