import os

class definition:
    id: str
    def __init__(self, id):
        self.id = id
    def defines(self):
        raise NotImplementedError

class coordinate(definition):
    x: int
    y: int
    def defines(self):
        return [self.id]
    def __init__(self, id, x, y):
        self.x = x
        self.y = y
        self.id = id

class vector(definition):
    source: str
    dx: int
    dy: int
    def defines(self):
        return[self.id, self.source]
    def __init__(self, id, source, dx, dy):
        self.source = source
        self.dx = dx
        self.dy = dy
        self.id = id
    def __eq__(self, value):
        if not isinstance(value, vector):
            return False
        return self.source == value.source and self.id == value.id or self.source == value.id and self.id == value.source
    def __str__(self):
        return f'{self.source}->{self.id}: {self.dx},{self.dy}'
class between(definition):
    first: str
    second: str
    def __init__(self, id, first: str, second: str):
        self.first = first
        self.second = second
        self.id = id
    def defines(self):
        return[self.id, self.first, self.second]
    def __str__(self):
        return f'{self.first} -- {self.id} -- {self.second}'
    def __eq__(self, other):
        if not isinstance(other, between):
            return False
        return self.id == other.id and ((self.first == other.first and self.second == other.second) or (self.first == other.second and self.second == other.first))

def solve(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)

    definitions = list[definition]()

    with open(filepath) as f:
        for line in f:
            twoparts = line.strip().split(' is ')
            def_list = twoparts[1].split(' ')
            match def_list[0]:
                case 'between':
                    definitions.append(between(twoparts[0], def_list[1], def_list[3]))
                case 'at':
                    coor = def_list[1].split(',')
                    definitions.append(coordinate(twoparts[0], int(coor[0]), int(coor[1])))
                case _:
                    vect = def_list[0].split(',')
                    definitions.append(vector(twoparts[0], def_list[2], int(vect[0]), int(vect[1])))

    possibles = dict[str, set[tuple[int, int]]]()
    changed = True
    aliases = {}
    while 'SHOVEL' not in possibles or not len(possibles['SHOVEL']) == 1 or 'X' not in possibles or not len(possibles['X']) == 1:
        changed = False
        next_definitions = []
        for current_definition in definitions:
            match current_definition:
                case coordinate(id=id, x=x, y=y):
                    possibles[id] = set([(x, y)])
                    changed = True
                case vector(id=id, source=source, dx=dx, dy=dy):
                    if id in possibles and source in possibles:
                        poss_id_new = set()
                        poss_source_new = set()
                        for poss_id in possibles[id]:
                            for poss_source in possibles[source]:
                                if poss_source[0] + current_definition.dx == poss_id[0] and poss_source[1] + current_definition.dx == poss_id[1]:
                                    poss_id_new.add(poss_id)
                                    poss_source_new.add(poss_source)
                        possibles[id] = poss_id_new
                        possibles[source] = poss_source_new
                        changed = True
                        continue
                    if id in possibles and source not in possibles:
                        sols = set()
                        for poss in possibles[id]:
                            sols.add((poss[0] + dx, poss[1] + dy))
                        possibles[source] = sols
                        changed = True
                    if source in possibles and id not in possibles:
                        sols = set()
                        for poss in possibles[source]:
                            sols.add((poss[0] - dx, poss[1] - dy))
                        possibles[id] = sols
                        changed = True
                    if source not in possibles and id not in possibles:
                        next_definitions.append(current_definition)
                case between(id=id, first=first, second=second):
                    if id in possibles:
                        if first in possibles and second in possibles:
                            poss_first_new = set()
                            poss_second_new = set()
                            poss_id_new = set()
                            for poss_first in possibles[first]:
                                for poss_second in possibles[second]:
                                    for poss_id in possibles[id]:
                                        if poss_first[0] - poss_id[0] == poss_id[0] - poss_second[0] and poss_first[1] - poss_id[1] == poss_id[1] - poss_second[1]:
                                            poss_first_new.add(poss_first)
                                            poss_second_new.add(poss_second)
                                            poss_id_new.add(poss_id)
                            possibles[first] = poss_first_new
                            possibles[second] = poss_second_new
                            possibles[id] = poss_id_new
                            changed = True
                            continue
                        if first not in possibles and second not in possibles:
                            next_definitions.append(current_definition)
                            continue
                        elif first not in possibles and second in possibles:
                            unknown = first
                            pivot = second
                        elif first in possibles and second not in possibles:
                            unknown = second
                            pivot = first
                        new_poss = set()
                        for poss_id in possibles[id]:
                            for poss_pivot in possibles[pivot]:
                                new_poss.add((2 * poss_id[0] - poss_pivot[0], 2 * poss_id[1] - poss_pivot[1]))
                                new_poss.add((2 * poss_pivot[0] - poss_id[0], 2 * poss_pivot[1] - poss_id[1]))
                        possibles[unknown] = new_poss
                        changed = True
                    else:
                        if first in possibles and second in possibles:
                            id_pos = set()
                            for poss_first in possibles[first]:
                                for poss_second in possibles[second]:
                                    id_pos.add(((poss_first[0] + poss_second[0]) // 2, (poss_first[1] + poss_second[1]) // 2))
                            possibles[id] = id_pos
                        else:
                            next_definitions.append(current_definition)
        definitions = next_definitions
        print(f'Fully defined: {sum([1 for p in possibles.values() if len(p) == 1])} - Partially defined: {sum([1 for p in possibles.values() if len(p) > 1])} - Definitions left: {len(definitions)}')
        print(f'SHOVEL positions: {len(possibles['SHOVEL']) if 'SHOVEL' in possibles else 0}, X positions: {len(possibles['X']) if 'X' in possibles else 0}')
        #print('\tPARTIALS:')
         
        for k, v in possibles.items(): 
            if len(v) > 1:
                #print(f'\t\t{k}: {len(v)}')
                pass
        if not changed:
            unknowns = {}
            for d in definitions:
                for loc in d.defines():
                    if loc in unknowns:
                        unknowns[loc] += 1
                    else:
                        unknowns[loc] = 1
            #print(f'{len(unknowns.keys())} locations unknown')
            most = sorted(unknowns.keys(), key=lambda k: unknowns[k], reverse=True)
            #print(f'\t{most[0]}: {unknowns[most[0]]}')
            for d in definitions:
                if 'FQBRQW' in d.defines() or 'JWRHM' in d.defines() or 'NWTBRK' in d.defines() or 'DQDMCC' in d.defines() or 'CDCHD' in d.defines():
                    #print(str(d))
                    pass
            found = set()
            tofind = set(['X'])
            goon = True
            while goon:
            #for _ in range(10):
                new_tofind = set()
                for d in definitions:
                    for t in tofind:
                        if t in d.defines():
                            found.add(t)
                            new_tofind.update(d.defines())
                            if t in possibles:
                                print(t + ': ' + str(d))
                                print(possibles[t])
                                goon = False
                            break
                tofind = new_tofind.difference(found)
                #print("-----")

            with open("debug.out", 'w') as debug:
                for d in definitions:
                    debug.write(str(d))
                    debug.write('\n')
                debug.write('\n\n')
                for k, v in possibles.items():
                    debug.write(k + ": "+str(v))
                    debug.write('\n')

            new_defs = []
            print("\tVECTOR MAGIC...")
            for vect_1 in definitions:
                if isinstance(vect_1, vector):
                    for vect_2 in definitions:
                        if isinstance(vect_2, vector):
                            if len(set(vect_1.defines()).intersection(set(vect_2.defines()))) == 1:
                                if vect_1.id == vect_2.id:
                                    new_vector = (vector(vect_2.source, vect_1.source, vect_1.dx - vect_2.dx, vect_1.dy - vect_2.dy))
                                if vect_1.source == vect_2.source:
                                    new_vector = (vector(vect_2.id, vect_1.id, vect_2.dx - vect_1.dx, vect_2.dy - vect_1.dy))
                                if vect_1.source == vect_2.id:
                                    new_vector = (vector(vect_1.id, vect_2.source, vect_1.dx + vect_2.dx, vect_1.dy + vect_2.dy))
                                if vect_1.id == vect_2.source:
                                    new_vector = (vector(vect_2.id, vect_1.source, vect_1.dx + vect_2.dx, vect_1.dy + vect_2.dy))
                                if not new_vector in definitions and not new_vector in new_defs:
                                    new_defs.append(new_vector)
            print(f"\tNEW VECTORS: {len(new_defs)}")
            for betw in definitions:
                if isinstance(betw, between) and any(d in possibles for d in betw.defines()):
                    for vect in definitions:
                        if isinstance(vect, vector):
                            if vect.id in betw.defines() and vect.source in betw.defines():
                                if vect.id == betw.first:
                                    if vect.source == betw.id:
                                        new_vector = (vector(betw.id, betw.second, vect.dx, vect.dy))
                                    elif vect.source == betw.second:
                                        new_vector = (vector(betw.id, betw.second, vect.dx // 2, vect.dy // 2))
                                    else:
                                        raise Exception()
                                elif vect.id == betw.id:
                                    if vect.source == betw.first:
                                        new_vector = (vector(vect.id, betw.second, -vect.dx, -vect.dy))
                                    elif vect.source == betw.second:
                                        new_vector = (vector(vect.id, betw.first, -vect.dx, -vect.dy))
                                    else:
                                        raise Exception()
                                elif vect.id == betw.second:
                                    if vect.source == betw.id:
                                        new_vector = (vector(betw.id, betw.first, vect.dx, vect.dy))
                                    elif vect.source == betw.first:
                                        new_vector = (vector(betw.id, betw.first, vect.dx // 2, vect.dy // 2))
                                    else:
                                        raise Exception()
                                else:
                                    raise Exception()
                                if not new_vector in definitions and not new_vector in new_defs:
                                    new_defs.append(new_vector)

            definitions.extend(new_defs)

            new_defs = list[definition]()
            for betw_1 in definitions:
                if isinstance(betw_1, between):
                    for betw_2 in definitions:
                        if isinstance(betw_2, between):
                            if not betw_2 == betw_1 and not set(betw_1.defines()).isdisjoint(betw_2.defines()):
                                if betw_1.first == betw_2.first and betw_1.second == betw_2.second or betw_1.first == betw_2.second and betw_1.second == betw_2.first:
                                    eq_1 = betw_1.id
                                    eq_2 = betw_2.id
                                elif betw_1.id == betw_2.id and betw_1.second == betw_2.second:
                                    eq_1 = betw_1.first
                                    eq_2 = betw_2.first
                                elif betw_1.id == betw_2.id and betw_1.first == betw_2.first:
                                    eq_1 = betw_1.second
                                    eq_2 = betw_2.second
                                elif betw_1.id == betw_2.id and betw_1.second == betw_2.first:
                                    eq_1 = betw_1.first
                                    eq_2 = betw_2.second
                                elif betw_1.id == betw_2.id and betw_1.first == betw_2.second:
                                    eq_1 = betw_1.second
                                    eq_2 = betw_2.first
                                else:
                                    continue

                                aliases[eq_2] = eq_1
                                
                                if eq_2 in possibles and eq_1 not in possibles:
                                    possibles[eq_1] = possibles[eq_2]
                                if eq_1 in possibles and eq_2 in possibles:
                                    possibles[eq_1].intersection_update(possibles[eq_1])

                                for d in definitions:
                                    if isinstance(d, vector):
                                        if d.source == eq_2:
                                            d.source = eq_1
                                        if d.id == eq_2:
                                            d.id = eq_1
                                    if isinstance(d, between):
                                        if d.first == eq_2:
                                            d.first = eq_1
                                        if d.second == eq_2:
                                            d.second = eq_1
                                        if d.id == eq_2:
                                            d.id = eq_1
                                continue
                                if eq_1 not in possibles and eq_2 not in possibles:
                                    for d in definitions:
                                        if eq_1 in d.defines() and eq_2 not in d.defines():
                                            fromto = (eq_1, eq_2)
                                        elif eq_1 not in d.defines() and eq_2 in d.defines():
                                            fromto = (eq_2, eq_1)
                                        else:
                                            continue
                                        if isinstance(d, vector):
                                            if d.id == fromto[0]:
                                                new_defs.append(vector(fromto[1], d.source, d.dx, d.dy))
                                            if d.id == fromto[1]:
                                                new_defs.append(vector(fromto[0], d.source, d.dx, d.dy))
                                            if d.source == fromto[0]:
                                                new_defs.append(vector(d.id, fromto[1], d.dx, d.dy))
                                            if d.source == fromto[1]:
                                                new_defs.append(vector(d.id, fromto[0], d.dx, d.dy))
                                        if isinstance(d, between):
                                            if d.id == fromto[0]:
                                                new_defs.append(between(fromto[1], d.first, d.second))
                                            if d.id == fromto[1]:
                                                new_defs.append(between(fromto[0], d.first, d.second))
                                            if d.id == fromto[0]:
                                                new_defs.append(between(d.id, fromto[1], d.second))
                                            if d.id == fromto[1]:
                                                new_defs.append(between(d.id, fromto[0], d.second))
                                            if d.id == fromto[0]:
                                                new_defs.append(between(d.id, d.first, fromto[1]))
                                            if d.id == fromto[1]:
                                                new_defs.append(between(d.id, d.first, fromto[0]))
            for d in new_defs:
                if d not in definitions:
                    definitions.append(d)
                                    



            print(f"\tADDED {len(new_defs)} NEW CASES FOR A TOTAL OF {len(definitions)}")
                


if __name__ == "__main__":
    #solve("test.in")
    solve("input.in")