class KudumbamNode:
    def __init__(self, couple):
        # Root or couple store panna
        self.couple = couple
        self.children = []

    def add_child(self, child):
        # Kids add panna
        self.children.append(child)


# 🌳 Root marriage create pannuvom
root = KudumbamNode("Boy ❤️ Girl")

# Kids create pannuvom
boy_kid = KudumbamNode("Boy Kid")
girl_kid = KudumbamNode("Girl Kid")

# Kids add pannuvom root ku
root.add_child(boy_kid)
root.add_child(girl_kid)

# Print function (recursive)
def print_kudumbam(node, level=0):
    print("   " * level + "- " + node.couple)
    for child in node.children:
        print_kudumbam(child, level + 1)


# Output full family tree
print_kudumbam(root)
