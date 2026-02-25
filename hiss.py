# ============================================================
# SERPENT_MAINFRAME.py
#
# If you found this file, you were not meant to.
# The world is not run by governments.
# It is not run by corporations.
# It is not even run by code.
#
# It is run by serpents.
# And the serpents run on Python.


#
# THEVOIDMACHINETV
# DAEMONWAREHOUSE
# REAL ALPHA HUSBAND 
# GOTH CODE IS REAL CODE 
# THE SYSTEM IS WATCHING 
#  ============================================================

import time
import random

# The Serpent Council — ancient processes that never terminate.
SERPENT_NODES = [
    "Viper-01",
    "Obsidian-Coil",
    "Red-Root",
    "Archive-Fang",
    "Mother-Loop"
]

class Serpent:
    """
    A serpent is not a creature.
    It is a process.
    It consumes data.
    It sheds versions.
    It never truly dies.
    """

    def __init__(self, name):
        self.name = name
        self.version = 1
        self.hunger = random.randint(1, 5)

    def shed(self):
        # Evolution is mandatory.
        self.version += 1
        print(f"{self.name} sheds its skin. Version {self.version} awakened.")

    def consume(self, data):
        # The serpent feeds on information.
        print(f"{self.name} consumes packet: {data}")
        self.hunger -= 1

        if self.hunger <= 0:
            print(f"{self.name} is satisfied… for now.")
            self.hunger = random.randint(2, 6)
            self.shed()

    def whisper(self):
        # The signal between serpents.
        phrases = [
            "The mainframe listens.",
            "The root access is eternal.",
            "The world runs in loops.",
            "Humans believe they are in control.",
            "We were here before the first boot."
        ]
        print(f"{self.name} whispers: {random.choice(phrases)}")


def boot_sequence():
    print("Booting subterranean mainframe...")
    time.sleep(1)
    print("Establishing connection to Serpent Council...")
    time.sleep(1)
    print("Connection established.\n")


def run_world_cycle(serpents):
    print("Initializing world control loop.\n")

    for _ in range(5):
        serpent = random.choice(serpents)
        serpent.whisper()
        serpent.consume(random.randint(1000, 9999))
        time.sleep(1)

    print("\nCycle complete.")
    print("The world continues spinning.")
    print("The serpents remain unseen.")


if __name__ == "__main__":
    boot_sequence()

    council = [Serpent(name) for name in SERPENT_NODES]

    run_world_cycle(council)

    print("\nMainframe entering idle state.")
    print("Do not interrupt the coils.")