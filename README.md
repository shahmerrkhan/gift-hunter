# gift-hunter
# Gift Hunter

A Python command-line gift tracking system that lets you manage present lists across multiple files — search by person, search by store, add, delete, and switch between lists.

## What It Does

- Create and manage gift lists stored as text files
- Add gifts with recipient name, present, and store
- Display the full list in a formatted table
- Search by person's name to see everything you need to buy them
- Search by store to see everything to grab while you're there
- Delete all gifts for a specific person, or just one specific item
- Clear the entire list with confirmation
- Switch between multiple list files mid-session
- Counts and displays how many presents you still need to buy

## How to Run

```bash
python PresentManager.py
```

You'll be asked for a list name. Press Enter to use the default `presents.txt`.

## Menu Options

```
1. Write to the list
2. Display the list
3. Add more items to the list
4. Delete items from the list
5. Search through the list
6. Clear the list
7. Change list file
8. Exit
```

## Example

```
========================================
   Welcome to Shahmeer's Gift Hunter
========================================

Name      Present                  Store
----------------------------------------------------------------------
AHMED     AIRPODS                  BEST BUY
SARA      BOOK                     INDIGO
MOM       FLOWERS                  SHOPPERS

You need to buy 3 present(s)
```

## Why I Built It

Built as a Grade 11 Python project to practice file I/O, multi-file management, structured data storage, search algorithms, and building a complete menu-driven application with real-world use.

## Built With

Python 3
