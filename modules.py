import json
from urllib.request import urlopen
import urllib.request

url = "https://dummyjson.com/recipes"

# Mimic a standard Chrome browser
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36"
}

req = urllib.request.Request(url, headers=headers)

def get_menu() -> list[dict]:
    """Fetch menu from https://dummyjson.com/recipes"""
    print("Fetching menu items...")
    try:
    # with urlopen("https://dummyjson.com/recipes", timeout=2) as res:
    #     return json.loads(res.read().decode("utf-8"))
        with urllib.request.urlopen(req) as response:
            return response.read().decode("utf-8")
            # print(html[:500])
    except Exception:
        print("unable to read the file")


def get_servings(item_id: str) -> int | None:
    """Fetch servings for item_id from https://dummyjson.com/recipes."""
    print("Fetching the servings for item:", item_id)
    try:
        with urllib.request.urlopen(req) as response:
            servings = json.loads(response.read().decode("utf-8"))
            for item in servings["recipes"]:
                if item.get("id") == item_id:
                    print(item.get("servings"))
            # print(servings["recipes"]."id")
            # servings = response.read().decode("utf-8")
    except Exception:
        print("unable to read the file")
    return servings.get(item_id)


# def _fetch_json(url: str) -> dict:
#     req = Request(url, headers=HEADERS)
#     with urlopen(req, timeout=5) as res:
#         return json.loads(res.read().decode("utf-8"))


# def get_stock(item_id: str) -> int | None:
#     """Fetch stock (servings) for a single recipe by item_id from DummyJSON."""
#     print("Fetching stock for item:", item_id)
#     try:
#         recipe = _fetch_json(f"{BASE_URL}/{item_id}")
#         return recipe.get("servings")
#     except HTTPError as e:
#         if e.code == 404:
#             return None
#         raise

def main() -> None:
    print(get_servings(1))

    
if __name__ == "__main__":
    main()