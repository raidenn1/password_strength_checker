import tkinter as tk
from settings import *
from tkinter import ttk

#Main Window------

#creates the main window
root = tk.Tk()

#window title
root.title("Password Strength Checker")

#window dimensions
root.geometry("900x700")

#prevents resizing
root.resizable(False, False)


root.configure(bg=BLACK_COLOR)


#GUI Functions ------------

def create_header():
        
    #header/frame
    header = tk.Frame(root, bg=GREY_COLOR)
    #x stretches horizontally, padx adds horizontal spacing
    header.pack(fill="x", padx=40, pady=30)

    #app name
    app_name = tk.Label( 
        #header frame
        header,
        #words displayed
        text="SecureCheck",
        #font/size/style
        font=("Verdana", 24, "bold"),
        #background color
        bg=GREY_COLOR,
        #text color
        fg=TEXT_COLOR)

    #align to the left, w means west
    app_name.pack(anchor="w")

    #subtitle
    subtitle = tk.Label(
        header,
        text="Password Security Analyzer",
        font=("Trebuchet MS", 11),
        bg=GREY_COLOR,
        fg=SUBTEXT_COLOR)

    subtitle.pack(anchor="w")

def create_input_card():
    #variable for checked/unchecked
    show_password_var = tk.BooleanVar()


    #password input card
    input_card = tk.Frame(
        #root main window
        root,
        #text color
        bg=GREY_COLOR,
        #horizontal spacing
        padx=25,
        pady=25)

    #stretches using x and adds horizontal spacing
    #calls the text
    input_card.pack(fill="x", padx=40, pady=20)

    #input title
    input_title = tk.Label(
        #parent of password entry and button
        input_card,
        text="Enter a test password",
        font=("Trebuchet MS", 14, "bold"),
        bg=GREY_COLOR,
        fg=TEXT_COLOR)

    input_title.pack(anchor="w")


    # password entry box
    password_entry = tk.Entry(
        input_card,
        font=("Arial", 14),
        show="*")

    #fill=x is stretch horizontally
    #pady is spacing top and bottom
    #ipday is spacing lef and right
    password_entry.pack(fill="x", pady= 15, ipady = 8)
    
    # show/hide password
    def toggle_password():
        #gets value stored in show_password_var
        if show_password_var.get():
            #shows actual characters
            password_entry.config(show="")
        else:
            #hides characters
            password_entry.config(show="*")
    
    #show password checkbox
    show_password = tk.Checkbutton(
        input_card,
        text="Show Password",
        font=("Trebuchet MS", 12),
        bg=GREY_COLOR,
        fg=TEXT_COLOR,
        #background while interacting
        activebackground=GREY_COLOR,
        #background inside selected boxes
        selectcolor=BLACK_COLOR,
        #tracks a unchecked/checked state
        variable=show_password_var,
        #runs a function when clicked
        command=toggle_password)

    show_password.pack(anchor="w")


    #analyze button
    #tk.button is button
    analyze_button = tk.Button(
        input_card,
        text="Analyze Password",
        font=("Arial", 12, "bold"),
        bg=BLUE_COLOR,
        fg=TEXT_COLOR,
        padx=3,
        pady=8,
        #changes cursor to hand when over it
        cursor="hand2")

    #changes to east
    analyze_button.pack(anchor="e")


    

def create_results_card():
    results_card = tk.Frame(
        root,
        bg=GREY_COLOR,
        padx=25,
        pady=25
    )

    results_card.pack(fill="x", padx=40, pady=20)

    #recommendations title
    recommendations_title = tk.Label(
        results_card,
        text="Password Recommendations",
        font=("Segoe UI", 16, "bold"),
        bg=GREY_COLOR,
        fg=TEXT_COLOR
    )

    recommendations_title.pack(anchor="w", pady=(0, 15))


    def create_recommendation(text):
        # row frame
        recommendation_frame = tk.Frame(
            results_card,
            bg=GREY_COLOR
        )

        recommendation_frame.pack(anchor="w", pady=4)

        # circle/checkmark
        indicator = tk.Label(
            recommendation_frame,
            text="○",
            font=("Segoe UI Symbol", 14, "bold"),
            bg=GREY_COLOR,
            fg=SUBTEXT_COLOR
        )

        indicator.pack(side="left", padx=(0, 10))

        # recommendation text
        recommendation_text = tk.Label(
            recommendation_frame,
            text=text,
            font=("Segoe UI", 11),
            bg=GREY_COLOR,
            fg=SUBTEXT_COLOR
        )

        recommendation_text.pack(side="left")

        return indicator

    #recommendation 1
    recommendation_1 = tk.Label(
        results_card,
        text="• Use at least 12 characters",
        font=("Segoe UI", 11),
        bg=GREY_COLOR,
        fg=SUBTEXT_COLOR
    )

    recommendation_1.pack(anchor="w", pady=4)

    #recommendation 2
    recommendation_2 = tk.Label(
        results_card,
        text="• Include uppercase and lowercase letters",
        font=("Segoe UI", 11),
        bg=GREY_COLOR,
        fg=SUBTEXT_COLOR
    )

    recommendation_2.pack(anchor="w", pady=4)

    #recommendation 3
    recommendation_3 = tk.Label(
        results_card,
        text="• Include numbers",
        font=("Segoe UI", 11),
        bg=GREY_COLOR,
        fg=SUBTEXT_COLOR
    )

    recommendation_3.pack(anchor="w", pady=4)

    #recommendation 4
    recommendation_4 = tk.Label(
        results_card,
        text="• Include special characters",
        font=("Segoe UI", 11),
        bg=GREY_COLOR,
        fg=SUBTEXT_COLOR
    )

    recommendation_4.pack(anchor="w", pady=4)

    #recommendation 5
    recommendation_5 = tk.Label(
        results_card,
        text="• Avoid common passwords and predictable sequences",
        font=("Segoe UI", 11),
        bg=GREY_COLOR,
        fg=SUBTEXT_COLOR
    )

    recommendation_5.pack(anchor="w", pady=4)

#GUI Build -------------------
create_header()
create_input_card()
create_results_card()

# keeps the window running
root.mainloop()