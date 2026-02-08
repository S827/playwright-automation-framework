class LoginPage:
    
    def __init__(self, page):
        self.page = page

    def open_login_page(self):
        self.page.goto("https://www.saucedemo.com", wait_until="domcontentloaded", timeout=10000)
    
    def login(self, username, password):
        self.page.fill("#user-name", username)
        self.page.fill("#password", password)
        self.page.click("#login-button")
    
    def add_first_product_to_cart(self):
        self.page.click("#add-to-cart-sauce-labs-backpack")
    
    def go_to_cart(self):
        self.page.click(".shopping_cart_link")
    
    def click_checkout(self):
        self.page.click("#checkout")
    
    def fill_checkout_info(self, first_name, last_name, zip_code):
        self.page.fill("#first-name", first_name)
        self.page.fill("#last-name", last_name)
        self.page.fill("#postal-code", zip_code)
        self.page.click("#continue")
    
    def click_finish(self):
        self.page.click("#finish")
    
    
    