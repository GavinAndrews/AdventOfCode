trillion = 1000000000000


class Recipe:
    def __init__(self, outputs, inputs):
        self.inputs = inputs
        self.outputs = outputs

    def ore_cost(self):
        sum = 0
        for ingredient in self.inputs:
            if ingredient[1] == 'ORE':
                sum = sum + ingredient[0]
            else:
                sum = sum + recipe_map[ingredient[1]].ore_cost()
        return sum


recipes = []
recipe_map = {}


def read_file(filename):
    lines = []

    with open(filename) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            lines.append(line)

    # Parse lines
    for l in lines:
        parts = l.split(" => ")
        product_parts = parts[1].split(" ")
        product_parts = (int(product_parts[0]), product_parts[1])
        ingredient_parts = list(map(lambda p: (int(p[0]), p[1]),
                                    map(lambda p: (p.split(" ")), parts[0].split(", "))))

        recipe = Recipe(outputs=product_parts, inputs=ingredient_parts)
        recipes.append(recipe)
        if product_parts[1] in recipe_map:
            print("DUP")
        recipe_map[product_parts[1]] = recipe


def calculate_ore_requirement(number_of_fuels):
    inventory = dict()
    required = dict()
    required["FUEL"] = number_of_fuels
    ore_required = 0
    while len(required) > 0:

        chemical_required = next(iter(required))
        units_required = required[chemical_required]
        del required[chemical_required]

        #print(f'Required {units_required} {chemical_required}')

        if chemical_required in inventory:
            delta = min(units_required, inventory[chemical_required])
            inventory[chemical_required] -= delta
            if inventory[chemical_required] == 0:
                del inventory[chemical_required]
            units_required -= delta
            #print(f'Delta {delta}, now required {units_required}')

        if units_required == 0:
            continue

        r = recipe_map[chemical_required]

        units_made_by_recipe = r.outputs[0]

        #print(f'Required {units_required}, recipe makes {units_made_by_recipe} {r.outputs[1]}')

        import math

        multiples_required = math.ceil(units_required / units_made_by_recipe)

        #print(f'Using {multiples_required} multiples')

        building_units = multiples_required * units_made_by_recipe

        excess = building_units - units_required
        if excess > 0:
            if chemical_required not in inventory:
                inventory[chemical_required] = 0
            inventory[chemical_required] += excess

        for c_input in r.inputs:
            cn = c_input[0]
            csym = c_input[1]
            rn = cn * multiples_required
            if "ORE" == csym:
                #print(f'************************Consuming {rn} ORE')
                ore_required += rn
            else:
                if csym in required:
                    rn += required[csym]
                current = 0
                if csym in inventory:
                    current = inventory[csym]
                #print(f'Requires {rn} {csym}, we have {current}')
                if current >= rn:
                    inventory[csym] -= rn
                    if inventory[csym] == 0:
                        del inventory[csym]
                    if csym in required:
                        del required
                else:
                    if current > 0:
                        rn -= current
                        del inventory[csym]

                    required[csym] = rn

        #print(f'Inventory: {inventory}')
        #print(f'Required {required}')

    return ore_required


if __name__ == '__main__':
    read_file("input.txt")

    print (calculate_ore_requirement(1))

    # r = recipe_map["FUEL"]
    # print(r.ore_cost())

    n = 2690795 # input.txt
    #n = 82892753 # example3.txt.txt
   # n = 5586022   # example4.txt
#    n = 460664  # example5.txt

    while True:
        required = calculate_ore_requirement(n)
        print(f'-------------- {n} --------------- {required}')
        if required>=trillion:
            break
        n += 1