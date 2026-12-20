from treelib import Tree


class Relation:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def get_x(self):
        return self.x

    def get_y(self):
        return self.y

    def __str__(self) -> str:
        return "Relation: {0} -> {1}".format(self.x, self.y)


def find_roots(relations):
    roots = []
    lhs = sorted(set(list(map(lambda x: x.x, relations))))
    for p in lhs:
        rhs = list(map(lambda r: str(r), filter(lambda x: x.y == p, relations)))
        if len(rhs) == 0:
            roots.append(p)
    return roots


def build_tree(filename):
    lines = []

    with open(filename) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            lines.append(line)

    relations = []

    for l in lines:
        parts = l.split(")")
        parent, name = parts
        relations.append(Relation(parent, name))

    top_level = find_roots(relations)
    root_name = top_level[0]

    tree = Tree()
    tree.create_node(root_name, root_name)  # root_name node

    relations2 = list(filter(lambda r2: r2.x == root_name, relations))
    for r in relations2:
        tree.create_node(r.y, r.y, parent=r.x)

    relations = list(filter(lambda r2: r2.x != root_name, relations))

    while len(relations) > 0:
        second_level = find_roots(relations)
        for root_name in second_level:
            relations2 = list(filter(lambda r2: r2.x == root_name, relations))
            for r in relations2:
                tree.create_node(r.y, r.y, parent=r.x)
            relations = list(filter(lambda r2: r2.x != root_name, relations))

    # tree.show()

    return tree


def calculate_checksum(tree):
    total = 0
    for n in tree.all_nodes():
        total += tree.depth(n)
    return total


def calculate_santa_transfer(tree):
    node = None

    for n in tree.rsearch("YOU"):
        node = tree.get_node(n)
        is_ancestor = tree.is_ancestor(node.tag, "SAN")
        if is_ancestor:
            break

    # print("Common Ancestor: {0}".format(node))

    subtree = tree.subtree(node.tag)
    # subtree.show()

    d1 = subtree.depth("YOU")
    d2 = subtree.depth("SAN")

    return d1 + d2 - 1 - 1


INPUT_FILE = 'input.txt'


def part1(file_name=INPUT_FILE):
    tree = build_tree(file_name)
    checksum = calculate_checksum(tree)
    print(checksum)
    return checksum


def part2(file_name=INPUT_FILE):
    tree = build_tree(file_name)
    transfer_cost = calculate_santa_transfer(tree)
    print(transfer_cost)
    return transfer_cost


if __name__ == '__main__':
    assert calculate_checksum(build_tree("test.txt")) == 42
    assert calculate_santa_transfer(build_tree("test2.txt")) == 4
    tree = build_tree(INPUT_FILE)
    print(f"Part 1: {calculate_checksum(tree)}")
    print(f"Part 2: {calculate_santa_transfer(tree)}")
