def main():
    print("running")
    seen = dict[int, int]()
    with open("input.txt") as file:
        lines = file.readlines()
        for line in lines:
            line = line.strip()
            val = int(line)
            if val in seen:
                seen[val] += 1
            else:
                seen[val] = 1

    items = sorted(seen.items(), key=lambda item: item[1], reverse=True)

    a = items[0]
    b = items[1]
    c = items[2]
    abc = a[0] * b[0] * c[0]
    print(f"a={a} b={b} c={c}")
    print(f"a*b*c={abc}")

    x = items[-3]
    y = items[-2]
    z = items[-1]
    xyz = x[0] * y[0] * z[0]
    print(f"x={x} y={y} z={z}")
    print(f"x*y*z={xyz}")


main()
