import sys


def main():
    print("running")
    program = ""
    if len(sys.argv) > 1:
        program = sys.argv[1]
    else:
        with open("input.txt") as file:
            lines = file.readlines()
            for line in lines:
                line = line.strip()
                program += line
    print(f"program={program}")

    path = "roygbv"
    traverse(path, program)

    sorted_program = "".join(
        sorted(program, key=lambda x: ((len(path) - path.index(x)) % 6))
    )
    print(f"sorted_program={sorted_program}")
    traverse(path, sorted_program)


def traverse(path: str, program: str):
    pos = 0
    distance = 0
    for c in program:
        target = path.index(c)
        # print(f"pos={path[pos]}, target={c}@{target}")
        if target == pos:
            distance += 6
            # print(f"add=6, dist={distance}")
        else:
            add = (target - pos) % 6
            distance += add
            pos = target
            # print(f"add={add}, dist={distance}")

    print(f"total distance={distance}")


main()
