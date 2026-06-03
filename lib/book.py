#!/usr/bin/env python3

class Book:
    def __init__(self, title, page_count):
        self.title = title
        # Store page_count through the property so new books use the same validation as later updates.
        self.page_count = page_count

    def turn_page(self):
        # Show the reader-facing action when a page is turned.
        print("Flipping the page...wow, you read fast!")

    def get_page_count(self):
        return self._page_count

    def set_page_count(self, value):
        # page_count must be an integer so page totals can be compared or calculated reliably.
        if type(value) is int:
            self._page_count = value
        else:
            print("page_count must be an integer")

    page_count = property(get_page_count, set_page_count)
