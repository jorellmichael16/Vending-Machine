# -*- coding: utf-8 -*-
"""
Created on Mon Jan  5 23:57:00 2026

@author: jorel_
"""
import pyttsx3 #for text to speech
import time #for timer on dispense
import datetime # for greetings at the right time
def tts(audio):
    engine=pyttsx3.init('sapi5') #initialize the tts engine
    voices=engine.getProperty('voices') # get available voices
    engine.setProperty('voice', voices[0].id) #set voice
    engine.say(audio) #speak the text
    engine.runAndWait() # Runs and waits till the engine finished reading
    engine.stop() # stops the engine

def Greet():
    hour=int(datetime.datetime.now().hour) #Get current hour
    if hour >= 0 and hour < 12:
        tts("Good Morning Customer, what would you like to buy?")
    elif hour <= 12 and hour < 18:
        tts("Good afternoon Customer, what would you like to buy?")
    else:
        tts("Good evening Customer, what would you like to buy?")
    

Greet() # calling the function

while True: #Looping all codes
    print("===Vending Machine===")
    print("1 - Chips", "\n2 - Soda", "\n3 - Candy")
    
    while True: #looping menu
        try:
            a = int(input("What do you want? press 1 - 3 "))
            if a==1: # Chips section
                items = ["Piattos", "Nova", "Cheezy", "Pringles", "Pillows"]
                prices = [3,3.5,4,8,3]
                break
            elif a==2:# soda section
                items = [" Coke", "Sprite", "Fanta", "Pepsi", "Water"]
                prices = [3, 3, 3, 3.5, 1.5]
                break
            elif a==3:  # Candy section
                items = ["Snickers", "KitKat", "M&M’s", "Toblerone", "Skittles"]
                prices = [4, 4, 5, 7, 5]
                break
            else: # invalid selection
                print("Enter a valid number")
        except ValueError:
            print("Enter a valid number")
            
        
    print("\nSelect a Product")
    for i in range(5): # displays items
        print(f"{i+1} - {items[i]} (Aed {prices[i]})")
    b = int(input("Enter a number or press 0 to go back ")) # product select
    if b==0:
        continue
    print(f"{items[b-1]} (Aed {prices[b-1]})")
    inserted = 0.0
    while inserted < prices[b-1]: #money selection loop
        try:
            money = float(input("Insert money: AED "))
            if money <= 0:
                print("Insert a valid amount.")
                continue
            inserted += money
            remaining = (prices[b-1] - inserted)

            if remaining > 0:
                print(f"AED {remaining} remaining.")
        except ValueError:
            print("Enter a valid amount.")

    change = (inserted - prices[b-1]) # change calculations
    for i in range (5, 0, -1): # Dispensiing animation
        print(f"\nDispensing {items[b-1]} {i}... ")
        time.sleep(1)
    def Good_bye(item): # Goodbye message with tts
        tts(f"thank you for buying, enjoy your {item}")
    Good_bye({items[b-1]})
    if change > 0: # displays change if any
        print(f"Your change: AED {change}")
            
    break # Ends the code