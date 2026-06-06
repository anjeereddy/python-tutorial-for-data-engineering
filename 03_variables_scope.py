# Databricks notebook source
# DBTITLE 1,Variable Scope - LEGB Rule
# MAGIC %md
# MAGIC ## 📌 3. Variable Scope — LEGB Rule
# MAGIC **L**ocal → **E**nclosing → **G**lobal → **B**uilt-in

# COMMAND ----------

# DBTITLE 1,Global vs Local Example
food = "Biryani" #global

def order():
    food = 'Pizza' #local
    print("inside order",food)
    
# Trying accessing food outside of function
order()

print("outside order", food)


# COMMAND ----------

# DBTITLE 1,LEGB Rule Example
x = "global"

def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print("inner  (L):", x) #inner  (L):local
    inner()
    print("outer  (E):", x)#outer  (E): enclosing #outer  (E): local

outer()
print("module (G):", x)#module (G):enclosing #module (G):global

# COMMAND ----------

# DBTITLE 1,Comprehensive LEGB Examples
x = "global"

def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print("inner  (L):", x)
    inner()
    print("outer  (E):", x)

outer()
print("module (G):", x)

x = 10   # global variable
def change_x():
    x = 20       # looks like it changes global x
                 # but it does NOT — it creates a NEW local x
change_x()
print(x)  

# global keyword
counter = 0
def increment():
    global counter
    counter += 1

increment(); increment()
print("counter after 2 increments:", counter)

x = 10   # global variable
def change_x():
    x = 20       # looks like it changes global x
                 # but it does NOT — it creates a NEW local x
change_x()
print(x)  

# Rule:
# Reading  a global variable  → no keyword needed
# Writing  a global variable  → need global keyword

# Built-in variables example
print("Built-in variable __name__:", __name__)
print("Built-in variable __file__ (not available in notebook):", globals().get('__file__'))
print("Built-in variable __doc__:", __doc__)

# COMMAND ----------

# DBTITLE 1,use-case
delivery_partner = "zomato"

def hotel():
    item = "pizza"
    def order_now():
        quantity = 2
        print(f"Ordering {quantity} {item} using {delivery_partner}")
    order_now()
hotel()

# try accessing item and quantity
# try defining item as keyword global
print(item)
