import json
from pathlib import Path

DATA_FILE = Path('data.json')

def load_items():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding='utf-8'))
    return []

def save_items(items):
    DATA_FILE.write_text(json.dumps(items, indent=2), encoding='utf-8')

def show_menu():
    print('\n=== Amber Archive ===')
    print('1. Add item')
    print('2. List items')
    print('3. Exit')

def main():
    items = load_items()
    while True:
        show_menu()
        choice = input('Choose: ').strip()
        if choice == '1':
            text = input('Enter text: ').strip()
            if text:
                items.append(text)
                save_items(items)
                print('Saved.')
        elif choice == '2':
            if not items:
                print('No items yet.')
            for idx, item in enumerate(items, 1):
                print(f'{idx}. {item}')
        elif choice == '3':
            print('Goodbye.')
            break
        else:
            print('Invalid choice.')

if __name__ == '__main__':
    main()
