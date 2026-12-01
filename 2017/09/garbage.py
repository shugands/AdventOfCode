
def main():
    path = "2017/08/day8.txt"

    stream = ""
    absMax = -1*sys.maxsize
    with open(path, 'r') as f:
        for line in f:
            stream = line.replace("\n", "");

    print("Max Group Score: " + str(maxScore))

if __name__ == "__main__":
    main()
