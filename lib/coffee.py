#!/usr/bin/env python3

class Coffee:
    def __init__(self, size, price):
        # Store size through the property so new coffees must use one of the allowed cup sizes.
        self.size = size
        self.price = price
    
    def get_size(self):
        return self._size
    
    def set_size(self, value):
        valid_sizes = ["Small", "Medium", "Large"]
        # Only the three menu sizes are accepted by the lab requirements.
        if value in valid_sizes:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")
    
    def get_price(self):
        return self._price
    
    def set_price(self, value):
        self._price = value
    
    def tip(self):
        # Tipping prints a thank-you message and adds one dollar to the coffee price.
        print("This coffee is great, here’s a tip!")
        self._price += 1
    
    size = property(get_size, set_size)
    price = property(get_price, set_price)
