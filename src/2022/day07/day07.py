import fileinput
import re
from collections import deque

lines = list(map(lambda s: s.strip(), fileinput.input(files="input.txt")))


def path_as_string(cd, extra=None):
    s = ""
    for e in cd:
        if len(s) > 0 and s[-1] != '/':
            s = s + "/"
        s = s + e
    if extra is not None:
        if s[-1] != '/':
            s = s + "/"
        s = s + extra
    return s


from treelib import Tree

current_directory = deque()
current_directory.append("/")

filesystem = Tree()
current_node = filesystem.create_node(tag="/", identifier="root", parent=None, data=list())

for l in lines:
    if l.find("$ cd") == 0:
        s = l[5:]
        # print(s)
        if s == "/":
            while len(current_directory) > 1:
                current_directory.pop()
            current_node = filesystem.get_node("root")
        elif s == "..":
            current_directory.pop()
            current_node = filesystem.parent(current_node.identifier)
        else:
            current_directory.append(s)
            node = filesystem.get_node(path_as_string(current_directory))
            if node is None:
                node = filesystem.create_node(tag=s, identifier=path_as_string(current_directory), parent=current_node,
                                              data=list())
            current_node = node
        # print(path_as_string(current_directory))
    elif l.find("dir ") == 0:
        name = l[4:]
        # print(f"directory {name}")
        node = filesystem.get_node(path_as_string(current_directory, name))
        if node is None:
            filesystem.create_node(tag=name, identifier=path_as_string(current_directory, name), parent=current_node,
                                   data=list())
    elif l.find("$ ls") == 0:
        continue
    else:
        z = re.match("(\d+) (.+)", l.strip())
        a = int(z.group(1))
        b = z.group(2)
        current_node.data.append([a, b])

        print(a, b)

filesystem.show()


def size_of_directory(start):
    total = 0
    for nid in filesystem.expand_tree(nid=start, mode=Tree.DEPTH):
        node = filesystem.get_node(nid)
        total = total + sum(map(lambda n: n[0], node.data))
    return total


eligible_sum = 0
for nid in filesystem.expand_tree(nid="root", mode=Tree.DEPTH):
    n = size_of_directory(nid)
    if n <= 100000:
        eligible_sum = eligible_sum + n

print(f"Total of Candidate Directories = {eligible_sum}")  # 1390824

total_space = size_of_directory("root")
unused_space = 70000000 - total_space
extra_required = 30000000 - unused_space

best_candidate = None
best_size = None

for nid in filesystem.expand_tree(nid="root", mode=Tree.DEPTH):
    n = size_of_directory(nid)
    if n >= extra_required:
        # print(f"Candidate {nid} {n}")
        if best_candidate is None:
            best_candidate = nid
            best_size = n
        if n < best_size:
            best_candidate = nid
            best_size = n

print(f"Best {best_candidate} {best_size}")  # 7490863
