import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    excuse = "I caught your desperate arm-flaps in my right-hand convex mirror, but my radiator was already sweating bullets and stopping for you would have blown the gasket on my 7:15 schedule."
    
    # Try writing to /output/entry.txt (sandbox), fallback to ./output/entry.txt (local testing)
    for path in ['/output/entry.txt', 'output/entry.txt']:
        try:
            os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(excuse)
            print(f"Successfully wrote to {path}")
            break
        except (OSError, PermissionError):
            continue

if __name__ == '__main__':
    main()
