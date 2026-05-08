import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE = 'biblioteka.json'

if os.path.exists(FILE):
    with open(FILE, 'r', encoding='utf-8') as f:
        books = json.load(f)
else:
    books = [
        {"id": 1, "title": "Alķīmiķis", "author": "Paulo Coelho", "status": "Pieejama", "student": ""},
        {"id": 2, "title": "Mazais princis", "author": "Antuāns de Sent-Ekziperī", "status": "Pieejama", "student": ""},
        {"id": 3, "title": "1984", "author": "Džordžs Orvels", "status": "Pieejama", "student": ""},
        {"id": 4, "title": "Dzīvnieku ferma", "author": "Džordžs Orvels", "status": "Pieejama", "student": ""},
        {"id": 5, "title": "Hobits", "author": "Dž. R. R. Tolkīns", "status": "Pieejama", "student": ""},
        {"id": 6, "title": "Gredzenu pavēlnieks", "author": "Dž. R. R. Tolkīns", "status": "Pieejama", "student": ""},
        {"id": 7, "title": "Harijs Poters un Filozofu akmens", "author": "Dž. K. Roulinga", "status": "Pieejama", "student": ""},
        {"id": 8, "title": "Da Vinči kods", "author": "Dens Brauns", "status": "Pieejama", "student": ""},
        {"id": 9, "title": "Šerloks Holmss", "author": "Artūrs Konans Doils", "status": "Pieejama", "student": ""},
        {"id": 10, "title": "Frankenšteins", "author": "Mērija Šellija", "status": "Pieejama", "student": ""},
        {"id": 11, "title": "Drakula", "author": "Bram Stokers", "status": "Pieejama", "student": ""},
        {"id": 12, "title": "Mobijs Diks", "author": "Hermans Melvils", "status": "Pieejama", "student": ""},
        {"id": 13, "title": "Pride and Prejudice", "author": "Džeina Ostina", "status": "Pieejama", "student": ""},
        {"id": 14, "title": "Lielais Getsbijs", "author": "F. Skots Ficdžeralds", "status": "Pieejama", "student": ""},
        {"id": 15, "title": "Mērija Popinsa", "author": "P. L. Travers", "status": "Pieejama", "student": ""},
        {"id": 16, "title": "Bada spēles", "author": "Suzanna Kolinsa", "status": "Pieejama", "student": ""},
        {"id": 17, "title": "Daudz laimes, Jāni", "author": "Latviešu autors", "status": "Pieejama", "student": ""},
        {"id": 18, "title": "Zvejnieka dēls", "author": "Vilis Lācis", "status": "Pieejama", "student": ""},
        {"id": 19, "title": "Mērnieku laiki", "author": "Reinis un Matīss Kaudzītes", "status": "Pieejama", "student": ""},
        {"id": 20, "title": "Ugunszīme", "author": "Regīna Ezera", "status": "Pieejama", "student": ""},
        {"id": 21, "title": "Nāves ēnā", "author": "Jānis Poruks", "status": "Pieejama", "student": ""},
        {"id": 22, "title": "Staburaga bērni", "author": "Valdis", "status": "Pieejama", "student": ""},
        {"id": 23, "title": "Zaļā zeme", "author": "Andrejs Upīts", "status": "Pieejama", "student": ""},
        {"id": 24, "title": "Klusā grāmata", "author": "Anonīms", "status": "Pieejama", "student": ""},
        {"id": 25, "title": "Baltā grāmata", "author": "Imants Ziedonis", "status": "Pieejama", "student": ""},
        {"id": 26, "title": "Zelta zirgs", "author": "Rainis", "status": "Pieejama", "student": ""},
        {"id": 27, "title": "Spēlēju, dancoju", "author": "Rainis", "status": "Pieejama", "student": ""},
        {"id": 28, "title": "Uguns un nakts", "author": "Rainis", "status": "Pieejama", "student": ""},
        {"id": 29, "title": "Pūt, vējiņi", "author": "Rainis", "status": "Pieejama", "student": ""},
        {"id": 30, "title": "Lāčplēsis", "author": "Andrejs Pumpurs", "status": "Pieejama", "student": ""}
    ]


def save_data():
    with open(FILE, 'w', encoding='utf-8') as f:
        json.dump(books, f, ensure_ascii=False, indent=4)


students = [
    "Jānis Bērziņš (10.a)", "Anna Ozola (10.a)", "Mārtiņš Liepa (10.a)",
    "Laura Kalniņa (10.a)", "Rihards Vītols (10.a)", "Elza Jansone (10.a)",
    "Toms Krastiņš (10.a)", "Kate Ziediņa (10.a)", "Daniels Priede (10.a)",
    "Līva Ozoliņa (10.a)", "Markuss Eglītis (10.a)", "Amanda Bula (10.a)",
    "Roberts Balodis (10.a)", "Emīls Straume (10.a)", "Paula Lapiņa (10.a)",
    "Kristaps Zariņš (10.a)", "Monta Abele (10.a)", "Rūdolfs Vilks (10.a)",
    "Sabīne Bite (10.a)", "Niks Upītis (10.a)"
]


def load_books():
    for row in tree.get_children():
        tree.delete(row)

    for b in books:
        tree.insert('', tk.END, values=(b['id'], b['title'], b['author'], b['status'], b['student']))


def add_book():
    title = title_entry.get()
    author = author_entry.get()

    if title == '' or author == '':
        messagebox.showerror('Kļūda', 'Aizpildi visus laukus!')
        return

    new_id = max([b['id'] for b in books], default=0) + 1

    books.append({"id": new_id, "title": title, "author": author, "status": "Pieejama", "student": ""})
    save_data()
    load_books()

    title_entry.delete(0, tk.END)
    author_entry.delete(0, tk.END)


def delete_book():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning('Brīdinājums', 'Izvēlies grāmatu!')
        return

    item = tree.item(selected[0])
    book_id = item['values'][0]

    global books
    books = [b for b in books if b['id'] != book_id]

    save_data()
    load_books()


def issue_book():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning('Brīdinājums', 'Izvēlies grāmatu!')
        return

    item = tree.item(selected[0])
    book_id = item['values'][0]

    book = next((b for b in books if b['id'] == book_id), None)

    if book and book['status'] == 'Izsniegta':
        messagebox.showinfo('Informācija', 'Grāmata jau izsniegta!')
        return

    win = tk.Toplevel(root)
    win.title('Izsniegt grāmatu')
    win.geometry('350x200')

    var = tk.StringVar()
    var.set(students[0])

    cb = ttk.Combobox(win, textvariable=var, values=students, state='readonly')
    cb.pack(pady=20)

    def confirm():
        book['status'] = 'Izsniegta'
        book['student'] = var.get()
        save_data()
        load_books()
        win.destroy()

    tk.Button(win, text='Apstiprināt', command=confirm).pack()


def return_book():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning('Brīdinājums', 'Izvēlies grāmatu!')
        return

    item = tree.item(selected[0])
    book_id = item['values'][0]

    for b in books:
        if b['id'] == book_id:
            b['status'] = 'Pieejama'
            b['student'] = ''

    save_data()
    load_books()


def search_book():
    q = search_entry.get().lower()

    for row in tree.get_children():
        tree.delete(row)

    for b in books:
        if q in b['title'].lower() or q in b['author'].lower():
            tree.insert('', tk.END, values=(b['id'], b['title'], b['author'], b['status'], b['student']))


def show_available():
    for row in tree.get_children():
        tree.delete(row)

    for b in books:
        if b['status'] == 'Pieejama':
            tree.insert('', tk.END, values=(b['id'], b['title'], b['author'], b['status'], b['student']))


root = tk.Tk()
root.title('Bibliotēkas vadības sistēma')
root.geometry('1200x650')

label = tk.Label(root, text='Bibliotēkas vadības sistēma', font=('Arial', 20, 'bold'))
label.pack(pady=10)

input_frame = tk.Frame(root)
input_frame.pack()

tk.Label(input_frame, text='Nosaukums').grid(row=0, column=0)
title_entry = tk.Entry(input_frame)
title_entry.grid(row=0, column=1)

tk.Label(input_frame, text='Autors').grid(row=1, column=0)
author_entry = tk.Entry(input_frame)
author_entry.grid(row=1, column=1)

btn = tk.Frame(root)
btn.pack(pady=10)

tk.Button(btn, text='Pievienot', command=add_book).grid(row=0, column=0)
tk.Button(btn, text='Dzēst', command=delete_book).grid(row=0, column=1)
tk.Button(btn, text='Izsniegt', command=issue_book).grid(row=0, column=2)
tk.Button(btn, text='Atgriezt', command=return_book).grid(row=0, column=3)
tk.Button(btn, text='Rādīt pieejamās', command=show_available).grid(row=0, column=4)
tk.Button(btn, text='Rādīt visas', command=load_books).grid(row=0, column=5)

search_frame = tk.Frame(root)
search_frame.pack()

search_entry = tk.Entry(search_frame)
search_entry.grid(row=0, column=0)

tk.Button(search_frame, text='Meklēt', command=search_book).grid(row=0, column=1)

columns = ('ID', 'Nosaukums', 'Autors', 'Statuss', 'Skolēns')
tree = ttk.Treeview(root, columns=columns, show='headings', height=18)

for c in columns:
    tree.heading(c, text=c)
    tree.column(c, width=200)

tree.pack()

load_books()
root.mainloop()