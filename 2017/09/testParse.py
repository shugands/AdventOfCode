import json

if __name__ == "__main__":
    with open("2017/09/task-definition.json") as definition:
        containers = json.load(definition)
        print(str(containers))
