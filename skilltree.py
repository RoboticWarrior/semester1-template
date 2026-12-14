class Skill:
    def __init__(self, name, attack):
        self.name = name
        self.attack = attack


class SkillNode:
    def __init__(self, level_required, skill = None):
        self.level_required = level_required
        self.skill = skill # This should be a Skill Object
        self.left = None
        self.right = None

    def __str__(self):
        ret = f"Node: {self.level_required}"
        if self.left is not None:
            ret += f" Left: {self.left.level_required}"
        if self.right is not None:
            ret += f" Right: {self.right.level_required}"
        return ret


class SkillTree:
    def __init__(self):
        self.root = None

    def skills_at_level(self, level):
        #print skills at level
        if self.root is not None:
            #walk down the path to find levels
            pass
        pass

    def unlock(self, level_required):
        """Insert a new ability, keyed by the player level required to unlock it."""
        if self.root is None:
            self.root = SkillNode(level_required)
            return
        self._insert(self.root, level_required)

    def _insert(self, node, level_required):
        if level_required < node.level_required:
            if node.left is None:
                node.left = SkillNode(level_required)
            else:
                self._insert(node.left, level_required)
        else:
            if node.right is None:
                node.right = SkillNode(level_required)
            else:
                self._insert(node.right, level_required)

    def is_unlocked_at(self, level_required):
        """Search: see if there is an ability that is unlocked at this level"""
        return self._search(self.root, level_required)

    def _search(self, node, level_required):
        if node is None:
            return False
        if node.level_required == level_required:
            return True
        elif level_required < node.level_required:
            return self._search(node.left, level_required)
        else:
            return self._search(node.right, level_required)

    def max_level(self):
        """Find the highest unlock level -- the rightmost node."""
        node = self.root
        while node.right is not None:
            node = node.right
        return node.level_required


    def min_level(self):
        """Find the lowest unlock level -- the leftmost node."""
        node = self.root
        # do something with node
        pass


tree = SkillTree()
for lvl in [10, 5, 15, 3, 7, 12, 20]:
    tree.unlock(lvl)

print(tree.is_unlocked_at(7))   # True
print(tree.is_unlocked_at(8))   # False

print(tree.max_level())