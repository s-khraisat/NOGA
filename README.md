Subject: README for NOGA (CS50 Final Project)

# 🍽️ NOGA — CS50 Final Project

### 🎥 Video Demo: [https://youtu.be/rt4TnAsyvFM](https://youtu.be/rt4TnAsyvFM)

---

## 🌟 Overview

**NOGA** is a food-shopping web application inspired by my mother **Najia**, lovingly known as **Noga**.
The platform features photos of her home-cooked meals — simple, authentic, and personal. Instead of using polished stock images, I chose to highlight her real dishes to give the website a warm, homemade identity.

The color palette draws directly from her favorite shade, **sky blue**, giving the interface a calming and emotionally meaningful aesthetic.

---

## 🧩 Project Structure

NOGA is built using **HTML**, **CSS**, **Flask**, and **CS50 SQL**, and consists of multiple pages and functions that work together seamlessly.

### **📄 Frontend Pages**

* **layout.html** — Defines global colors, navigation tabs, and branding.
* **register.html** — User registration with validation and proper error handling.
* **login.html** — Secure login system with helpful feedback messages.
* **index.html** — Homepage displaying food products (names, prices, images) with “Add to Favorites” and “Add to Cart” options.
* **favorites.html** — Shows all favorited products and allows adding them to the cart.
* **cart.html** — Lists items added to the cart, calculates totals, and provides a “Purchase” button.
* **orders.html** — Displays user order history after purchases are finalized.

---

## ⚙️ Backend Functionality

Powered by **Flask**, **Flask-Session**, **helpers.py**, and **CS50 SQL**, the backend ensures a smooth and secure user experience.

### **👥 Authentication**

* **Registration:**

  * Validates empty fields
  * Prevents duplicate usernames
  * Confirms password match
  * Stores user data securely in the database
* **Login:**

  * Validates correct username and password
  * Handles incorrect credentials gracefully

### **🛍️ Core Features**

* **Product Display:** Dynamically loads items from the `products` table.
* **Add to Favorites:** (`addfav`) Saves selected items for quick access.
* **Add to Cart:** (`addcart`) Adds items directly to the shopping cart.
* **Add to Cart from Favorites:** (`addcartfav`) Adds from favorites and redirects back.
* **Favorites Page:** (`fav`) Displays all items saved by the user.
* **Cart Page:** (`cart`) Shows unpurchased items currently in the cart.
* **Purchase System:**

  * Calculates total price
  * Creates an entry in the `orders` table
  * Stores purchased items in `order_item`
  * Clears cart after purchase
  * Redirects the user to the orders page

---

## 🛠️ Technologies Used

* **HTML / CSS**
* **Flask (Python)**
* **Flask-Session**
* **CS50 SQL**
* **SQLite**
* **Jinja Templates**

---

## 💙 Inspiration

NOGA is more than a school project — it is a tribute to my mother, whose cooking and personality shaped the design, colors, and concept of this website.
Her nickname, her favorite color, and her handmade meals all play a part in bringing this platform to life.

---

## 🧾 Summary

This project combines:

* Thoughtful design choices
* User-friendly functionality
* A meaningful personal story
* A complete full-stack structure

NOGA is built to feel authentic, warm, and practical — offering a personalized food-shopping experience rooted in love and inspiration.

---
