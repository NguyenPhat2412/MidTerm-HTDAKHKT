import matplotlib.pyplot as plt

class Dictionary:
    def __init__(self, data):
        self.data = data

    def update_item(self, item, quantity):
        self.data[item] = quantity

    def reduce_item(self, item, quantity):
        if item in self.data:
            self.data[item] -= quantity
            if self.data[item] < 0:
                self.data[item] = 0

    def display_pie_chart(self):
        labels = self.data.keys()
        sizes = self.data.values()
        plt.pie(sizes, labels=labels, autopct='%1.2f%%', startangle=100)
        plt.axis('equal')
        plt.title('Tỷ trọng phần trăm của các mặt hàng trong kho')
        plt.show()
  
if __name__ == "__main__":
    inventory = Dictionary({'Balo': 150, 'Tui xach': 80, 'Vali': 120})
    
    new_item = input("Enter a new item to add to the inventory: ")
    new_quantity = int(input(f"Enter the quantity for {new_item}: "))
    inventory.update_item(new_item, new_quantity)
    
    inventory.reduce_item('Balo', 30)
    
    print("Updated Inventory:", inventory.data)
    inventory.display_pie_chart()