import Pyro5.api
from product import Product

@Pyro5.api.expose
class ProductServer:
    def __init__(self):
        self.products = {
            "laptop": Product("Laptop", "15-inch Developer Laptop", 45000.00),
            "phone": Product("Smartphone", "5G Android Phone", 18500.00),
            "headphones": Product("Headphones", "Noise-Canceling Wireless", 5200.00),
        }

    def get_product(self, product_key: str) -> str:
        product = self.products.get(product_key.lower())
        if product:
            return str(product)
        return f"Product '{product_key}' not found."

    def list_products(self) -> list:
        return [str(p) for p in self.products.values()]

def main():
    daemon = Pyro5.api.Daemon()
    uri = daemon.register(ProductServer, objectId="ProductService")
    
    # Save URI to a file so client.py can connect without needing a separate Name Server
    with open("server_uri.txt", "w") as f:
        f.write(str(uri))
        
    print(f"Server is ready. Object URI: {uri}")
    daemon.requestLoop()

if __name__ == "__main__":
    main()