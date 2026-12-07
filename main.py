import os


def main():
    text = (
        "I'd buy a $100 bus ticket to Dad's and ask him to teach me a bowline "
        "again; I've been faking it since I was nine."
    )
    assert 1 <= len(text) <= 180 and '\n' not in text

    os.makedirs('/output', exist_ok=True)
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as entry:
        entry.write(text)


if __name__ == '__main__':
    main()
