# String.p
print("25331A05P0 | String concatenation")
name = input("Enter your name: ")
hobby = input("Enter your hobby: ")
city = input("Enter your city: ")
intro = "Hello! I am " + name + ". I enjoy " + hobby + " and I live in " + city + "."

print("\n===== YOUR INTRODUCTION =====")
print(intro)

print("Total words:", len(intro.split()))
