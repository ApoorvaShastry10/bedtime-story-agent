import random


class MoralSelector:
    """
    Randomly selects a gentle child-friendly moral.

    This adds variety and intention to each story without making the system
    more complicated. The storyteller is instructed to weave the moral into
    the plot naturally instead of preaching it.
    """

    def __init__(self):
        self.morals = [
            "Small acts of kindness can make a big difference.",
            "Being brave means trying even when you feel nervous.",
            "Friends can help us see problems in a new way.",
            "It is okay to ask for help.",
            "Sharing can make an adventure more joyful.",
            "Everyone has something special to offer.",
            "Patience can turn a problem into a possibility.",
            "Listening carefully is a way to show love.",
            "Mistakes can help us learn.",
            "Home can be a feeling we carry with us.",
            "Gentle words can make someone feel seen.",
            "Trying again can be its own kind of magic.",
        ]

    def select(self) -> str:
        return random.choice(self.morals)