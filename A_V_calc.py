'''
Name = Chetan
Date = 17-10-2025
TPRG 2131 Fall 202* Assignment 1
Use this template as the start

*********
A/V calculator

(Level 0)
Enter Q/q to quit – select either will gracefully close the application and cancel the calculated view option.
Enter V/v to change the calculated view or D/d for default view.

	(Level 1)
    1.	First Area/Volume* calulation
    2.	Second Area/Volume* calculation
    3.	Third Area/Volume* calculation
    4.	Fourth Area/Volume* calculation
    5.	Fifth Area/Volume* calculation

********

'''
import math

def area_rectangle(length, width):
    return length * width

def volume_cube(side):
    return side ** 3

def area_triangle(base, height):
    return 0.5 * base * height

def volume_cylinder(radius, height):
    return math.pi * radius ** 2 * height

def area_circle(radius):
    return math.pi * radius ** 2

def display_menu(verbose=False):
    print("A/V Calculator Menu")
    print("Enter Q/q to quit")
    print("Enter V/v to enable verbose mode")
    print("Enter D/d to enable default view")
    print("1. Area of Rectangle")
    print("2. Volume of Cube")
    print("3. Area of Triangle")
    print("4. Volume of Cylinder")
    print("5. Area of Circle")
    
    choice = input("Enter choice: ").lower()
    return choice

def main():
    verbose = False
    while True:
        choice = display_menu(verbose)
        if choice == 'q':
            print("Goodbye!")
            break
        elif choice == 'v':
            verbose = True
            print("Verbose mode ON.")
        elif choice == 'd':
            verbose = False
            print("Default view ON.")
        elif choice == '1':
            l = float(input("Enter length: "))
            w = float(input("Enter width: "))
            result = area_rectangle(l, w)
            if verbose:
                print(f"{l} * {w} = {result} (A = l * w)")
            else:
                print(f"{l} * {w} = {result}")
        elif choice == '2':
            s = float(input("Enter side length: "))
            result = volume_cube(s)
            if verbose:
                print(f"{s}³ = {result} (V = s³)")
            else:
                print(f"{s}³ = {result}")
        elif choice == '3':
            b = float(input("Enter base: "))
            h = float(input("Enter height: "))
            result = area_triangle(b, h)
            if verbose:
                print(f"0.5 * {b} * {h} = {result} (A = 0.5 * b * h)")
            else:
                print(f"{b} * {h} * 0.5 = {result}")
        elif choice == '4':
            r = float(input("Enter radius: "))
            h = float(input("Enter height: "))
            result = volume_cylinder(r, h)
            if verbose:
                print(f"π * {r}² * {h} = {result} (V = π * r² * h)")
            else:
                print(f"{math.pi} * {r**2} * {h} = {result}")
        elif choice == '5':
            r = float(input("Enter radius: "))
            result = area_circle(r)
            if verbose:
                print(f"π * {r}² = {result} (A = π * r²)")
            else:
                print(f"{math.pi} * {r**2} = {result}")
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()

