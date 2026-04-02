import json
import sys

def merge_json(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        result = dict(a)
        for k, v in b.items():
            if k in result:
                result[k] = merge_json(result[k], v)
            else:
                result[k] = v
        return result
    elif isinstance(a, list) and isinstance(b, list):
        return a + b
    else:
        return b

def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(data, path):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)

def main():
    if len(sys.argv) < 4:
        print("Usage: python merge.py file1.json file2.json output.json")
        return
    j1 = load_json(sys.argv[1])
    j2 = load_json(sys.argv[2])
    merged = merge_json(j1, j2)
    save_json(merged, sys.argv[3])

if __name__ == "__main__":
    main()
