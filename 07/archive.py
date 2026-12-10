defined = {}
    possibles = {}
    def_left = definitions.copy()
    next = []
    changed = True
    while 'SHOVEL' not in defined or 'X' not in defined and not changed:
        changed = False
        print(f'DEFINED: {len(defined.items())}, DEFINITIONS: {len(def_left)}')
        for curr_def in def_left:
            defines = curr_def.defines()
            undefined = 0
            partial = 0
            for d in defines:
                if d not in defined:
                    if d not in possibles:
                        undefined += 1
                    else:
                        partial += 1
            if undefined == 1:
                #solve
                pass
                match curr_def:
                    case coordinate(id=id, x=x, y=y):
                        defined[id] = (x, y)
                        changed = True
                    case vector(id=id, source=source, dx=dx, dy=dy):
                        if source in defined:
                            source_x, source_y = defined[source]
                            defined[id] = (source_x + dx, source_y + dy)
                            changed = True
                        elif id in defined:
                            id_x, id_y = defined[id]
                            defined[source] = (id_x - dx, id_y - dy)
                            changed = True
                        elif source in possibles and id not in possibles:
                            id_poss = []
                            for poss in possibles[source]:
                                id_poss.append((poss[0] + dx, poss[1] + dy))
                            possibles[id] = id_poss
                        elif id in possibles and source not in possibles:
                            source_poss = []
                            for poss in possibles[id]:
                                source_poss.append((poss[0] - dx, poss[1] - dy))
                            possibles[source] = source_poss
                        elif id in possibles and source in possibles:
                            solutions = []
                            for poss_id in possibles[id]:
                                for poss_source in possibles[source]:
                                    if poss_id[0] - poss_source[0] == dx and poss_id[1] - poss_source[1] == dy:
                                        solutions.append((poss_id, poss_source))
                            if len(solutions) == 1:
                                defined[id] = solutions[0][0]
                                defined[source] = solutions[0][1]
                                possibles.pop(id)
                                possibles.pop(source)
                    case between(id=id, first=first, second=second):
                        if id not in defined and first in defined and second in defined:
                            first_x, first_y = defined[first]
                            second_x, second_y = defined[second]
                            defined[id] = ((first_x + second_x) // 2, (first_y + second_y) // 2)
                            changed = True
                        else:
                            id_x, id_y = defined[id]
                            if first in defined:
                                pivot_x, pivot_y = defined[first]
                                unknown = second
                            else:
                                pivot_x, pivot_y = defined[second]
                                unknown = first
                            unknown_1 = (2 * pivot_x - id_x, 2 * pivot_y - id_y)
                            unknown_2 = (2 * id_x - pivot_x, 2 * id_y - pivot_y)
                            if unknown in possibles:
                                poss = possibles[unknown]
                                if unknown_1 == poss[0] and not unknown_2 == poss[1]:
                                    possibles.pop(unknown)
                                    defined[unknown] = unknown_1
                                    changed = True
                                if unknown_1 == poss[1] and not unknown_2 == poss[0]:
                                    possibles.pop(unknown)
                                    defined[unknown] = unknown_1
                                    changed = True
                                if unknown_2 == poss[0] and not unknown_1 == poss[1]:
                                    possibles.pop(unknown)
                                    defined[unknown] = unknown_2
                                    changed = True
                                if unknown_2 == poss[1] and not unknown_1 == poss[0]:
                                    possibles.pop(unknown)
                                    defined[unknown] = unknown_2
                                    changed = True
                            else:
                                possibles[unknown] = [unknown_1, unknown_2]
                                undefined = 2
            if undefined > 1:
                next.append(curr_def)
        def_left = next
        next = []
    for d in def_left:
        match d:
            case between(id=id, first=first, second=second):
                print(f"{id}{'(x)' if id in defined else ''} is between {first}{'(x)' if first in defined else ''} and {second}{'(x)' if second in defined else ''}")
    shovel_pos = defined['SHOVEL']
    print(f"SHOVEL: {shovel_pos[0]},{shovel_pos[1]}")
    x_pos = defined['X']
    print(f"X: {x_pos[0]},{x_pos[1]}")