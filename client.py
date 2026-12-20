import Pyro5.api

def main():
    with open("server_uri.txt", "r") as f:
        uri = f.read().strip()

    product_service = Pyro5.api.Proxy(uri)

    print("--- Fetching All Remote Products ---")
    for item in product_service.list_products():
        print(item)

    print("\n--- Querying Specific Product ('laptop') ---")
    print(product_service.get_product("laptop"))

if __name__ == "__main__":
    main()