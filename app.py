from flask import Flask, render_template, request, redirect, session
import json
import os

app = Flask(__name__)
app.secret_key = "mysecretkey"


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_accounts():
    path = os.path.join(BASE_DIR, "accounts.json")

    with open(path, "r") as file:
        return json.load(file)


def save_accounts(accounts):
    path = os.path.join(BASE_DIR, "accounts.json")

    with open(path, "w") as file:
        json.dump(accounts, file, indent=4)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register")
def register_page():
    return render_template("register.html")

@app.route("/register", methods=["POST"])
def register():

    username = request.form["username"]
    password = request.form["password"]

    if len(password) < 6:
        return """
    <h1>Password must be at least 6 characters.</h1>
    <a href='/register'>Try Again</a>
    """
    
    accounts = load_accounts()

    if username in accounts:

        return """
        <h1>Username already exists.</h1>
        <a href='/register'>Try Again</a>
        """
    accounts[username] = {
        "password": password,
        "balance": 0
    }

    save_accounts(accounts)

    return"""
    <h1>Account Created Successfully!</h1>
    <a href='/login-page'>Login Now</a>
    """

@app.route("/login-page")
def login_page():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    accounts = load_accounts()

    if (
        username in accounts
        and accounts[username]["password"] == password
    ):

        session["username"] = username
        return redirect("/dashboard")

    return """
    <h1>Authentication Failed</h1>
    <a href="/">Try Again</a>
    """


@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect("/")

    username = session["username"]

    accounts = load_accounts()

    balance = accounts[username]["balance"]

    return render_template(
        "dashboard.html",
        username=username,
        balance=balance
    )


@app.route("/deposit", methods=["POST"])
def deposit():

    username = session["username"]

    amount = int(request.form["amount"])

    if amount > 0:

        accounts = load_accounts()

        accounts[username]["balance"] += amount

        save_accounts(accounts)

    return redirect("/dashboard")


@app.route("/withdraw", methods=["POST"])
def withdraw():

    username = session["username"]

    amount = int(request.form["amount"])

    accounts = load_accounts()

    if (
        amount > 0 and
        amount <= accounts[username]["balance"]
    ):

        accounts[username]["balance"] -= amount

        save_accounts(accounts)

    return redirect("/dashboard")


@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)




#below is the original code used for backend, made by curt cantos
#def main():
#        print("Welcome to e-bank")
#
#        username = input("Username: " )
#        password = input("Password: ")
#       
#       if username in username_passwords and username_passwords[username]["password"] == password:
#            print("Successfully Logged-in!")
 #           while True:
  #              inter = input("Withdraw, Deposit, Check Balance, Exit (W/D/C/E)?:").upper()
   #             if inter == "W":
    #                withdraw(username)
#
 #               elif inter == "D":
  #                  deposit(username)
#
 #               elif inter == "C":
  #                  check_balance(username)
#
 #               elif inter == "E":
  #                  print("Logged out...")
   #                 break
#
 #               else:
  #                  print("Invalid option!")
   #                 break
    #        else:
     #           print("Invalid option!")
      #  else:
       #     print("Authentication failed.")
        #    

#def withdraw(username):
 #   money_out = int(input("Enter amount to Withdraw: "))
#
 #   if money_out > username_passwords[username]["balance"]:
  #      print("Insufficient balance.")
   # else:
    #    username_passwords[username]["balance"] -= money_out
     #   print(f"Successfully withdrawed {money_out}")
#
#def deposit(username):
 #   money_in = int(input("Enter amount to Deposit: "))
#
 #   username_passwords[username]["balance"] += money_in
  #  print(f"Successfully deposited {money_in}")
#
#def check_balance(username):
 #   print(f"Your balance is: {username_passwords[username]['balance']}")
#
#def accounts(username):
 #   print("Accessing Account for {username}...")
#
#
#main()