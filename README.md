# \# FlashRecall

# 

# A flashcard app that uses spaced repetition to show you the cards you're about to forget.

# 

# \## The Problem



# An issue which students face today is a lack of retention when cramming for exams, causing struggles in later exams and courses. As someone who is taking Psych 120 this year, I wanted to implement a way to utilize a system I learned about in the psychology class.

# 

# \## How It Works

# 

# FlashRecall uses the \*\*Leitner system\*\*. Every card starts in Box 1. Answering correctly moves it up a box; missing it sends it back to Box 1. Higher boxes are reviewed less often:

# 

# | Box | Review again in |

# |---|---|

# | 1 | 1 day |

# | 2 | 2 days |

# | 3 | 4 days |

# | 4 | 8 days |

# | 5 | 16 days |

# 

# Study mode only shows cards whose review date is today or earlier.

# 

# app.py is essentially the entirety of what the user sees and calls functions from the other files. db.py interacts with the database and all the saving and loading go through its functions. scheduler.py only does the math for the Leitner system.

# 

# !\[System diagram](docs/system-diagram.png)

# 

# \## Tech Stack

# 

# \- \*\*Language:\*\* Python 3.12+

# \- \*\*Interface:\*\* Streamlit

# \- \*\*Data storage:\*\* SQLite (Python's built-in `sqlite3`), saved to `flashrecall.db`

# \- \*\*CSV import:\*\* Python's built-in `csv` module

# \- \*\*Testing:\*\* pytest

# 

# \## Setup

# 

# 1\. Clone the repo and enter the folder:

# &#x20;  ```

# &#x20;  git clone https://github.com/suhaaskomarina/FlashRecall.git

# &#x20;  cd FlashRecall

# &#x20;  ```

# 2\. Install dependencies:

# &#x20;  ```

# &#x20;  pip install -r requirements.txt

# &#x20;  ```

# 3\. Run the app (it opens in your browser):

# &#x20;  ```

# &#x20;  python -m streamlit run app.py

# &#x20;  ```

# 4\. Run the tests:

# &#x20;  ```

# &#x20;  python -m pytest

# &#x20;  ```

# 

# The database file is created automatically on first run.

# 

# \## Example

# 

# 1\. \*\*Decks\*\* page: enter `Spanish` and click \*\*Add Deck\*\*.

# 2\. \*\*Cards\*\* page: choose Spanish, upload `sample\_cards.csv` (included in this repo), and click \*\*Import Cards\*\*.

# &#x20;  Output: `Imported 3 cards.`

# 3\. \*\*Study\*\* page: choose Spanish. The first card shows `hola`. Click \*\*Show Answer\*\* to reveal `hello`, then \*\*Got it\*\*.

# &#x20;  Output: the card moves to Box 2 and its next review is 2 days from today (visible on the Cards page).

# 4\. Missing a card resets it to Box 1, due tomorrow. When nothing is due: `No cards due today. Come back later!`

# 

# \## Roadmap

# 

# \*\*MVP\*\*

# \- \[x] Create and delete decks

# \- \[x] Add, edit, and delete cards

# \- \[x] Study mode with Show Answer / Got it / Missed it

# \- \[x] Leitner box scheduler with pytest tests

# \- \[x] Progress saved to a SQLite database

# 

# \*\*Version 2.0 (Schedule quadrant)\*\*

# \- \[x] Import cards from a CSV file

# \- \[ ] Stats page (cards due, cards per box, accuracy)

# \- \[ ] SM-2 algorithm with Easy / Good / Hard / Again

# \- \[ ] Search and tag cards

# 

# \*\*Changes from the original plan:\*\* CSV import was planned with pandas, but Windows security blocked pandas' compiled files on my machine, so I switched to Python's built-in `csv` module, which also removed an extra dependency.

# 

# \## Demo

# 

# \[Video walkthrough link goes here]

