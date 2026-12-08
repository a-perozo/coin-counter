def format_title(text):
    print("=" * 22 + "=" * len(text))
    print(f"|          {text}          |")
    print("=" * 22 + "=" * len(text))


def format_subtitle(text):
    print(f"\n{text}")
    print("‾" * len(text))

def format_list(list_):
    for item in list_:
        print(f"\n- {item} ({list_.index(item) + 1})")


