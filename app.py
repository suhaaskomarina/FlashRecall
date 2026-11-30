import csv
from datetime import date

import streamlit as st

import db
import scheduler

# Safe to run on every rerun because the tables use CREATE TABLE IF NOT EXISTS.
db.init_db()

st.title("FlashRecall")
st.write("Study flashcards with spaced repetition.")


def show_decks_page():
    st.header("Decks")

    new_deck = st.text_input("New deck name")

    if st.button("Add Deck"):
        if new_deck.strip() == "":
            st.warning("Please enter a deck name.")
        else:
            db.add_deck(new_deck.strip())

            # Refresh the page so the new deck appears immediately.
            st.rerun()

    for deck_id, name in db.get_decks():
        col1, col2 = st.columns([4, 1])

        col1.write(name)

        if col2.button("Delete", key=f"delete_deck_{deck_id}"):
            db.delete_deck(deck_id)
            st.rerun()


def show_import_section(deck_id):
    uploaded = st.file_uploader("Import cards from CSV", type="csv")

    # Import only when the button is clicked. Streamlit reruns the script on every
    # interaction, so importing whenever a file is present would add duplicate cards.
    if uploaded is not None and st.button("Import Cards"):
        try:
            # Uploads arrive as bytes; "utf-8-sig" also strips the hidden marker
            # Excel adds to the start of CSV files, which would break the header check.
            lines = uploaded.getvalue().decode("utf-8-sig").splitlines()
        except UnicodeDecodeError:
            st.error("Could not read that file. Make sure it's a valid CSV.")
            return

        reader = csv.DictReader(lines)

        if reader.fieldnames is None or "front" not in reader.fieldnames or "back" not in reader.fieldnames:
            st.error("The CSV needs 'front' and 'back' columns.")
            return

        imported = 0
        for row in reader:
            front = (row["front"] or "").strip()
            back = (row["back"] or "").strip()

            # Skip rows missing either side instead of creating half-empty cards.
            if front and back:
                db.add_card(deck_id, front, back)
                imported += 1

        st.success(f"Imported {imported} cards.")


def show_cards_page():
    st.header("Cards")

    decks = db.get_decks()

    if not decks:
        st.info("Create a deck first.")
        return

    # The dropdown displays the deck name
    chosen_deck = st.selectbox(
        "Choose a deck",
        decks,
        format_func=lambda d: d[1]
    )

    deck_id = chosen_deck[0]
    show_import_section(deck_id)

    with st.form("add_card", clear_on_submit=True):
        front = st.text_input("Front")
        back = st.text_area("Back")

        submitted = st.form_submit_button("Add Card")

    if submitted:
        if front.strip() == "" or back.strip() == "":
            st.warning("Fill in both Front and Back.")
        else:
            db.add_card(deck_id, front.strip(), back.strip())
            st.rerun()

    for card_id, card_front, card_back, box, next_review in db.get_cards(deck_id):

        # Expander creates a collapsible card editor.
        with st.expander(card_front):

            st.caption(f"Box {box} · next review {next_review}")

            new_front = st.text_input(
                "Front",
                value=card_front,
                key=f"front_{card_id}"
            )

            new_back = st.text_area(
                "Back",
                value=card_back,
                key=f"back_{card_id}"
            )

            col1, col2 = st.columns(2)

            if col1.button("Save", key=f"save_{card_id}"):

                if new_front.strip() == "" or new_back.strip() == "":
                    st.warning("Front and Back cannot be empty.")
                else:
                    db.update_card(
                        card_id,
                        new_front.strip(),
                        new_back.strip()
                    )
                    st.rerun()

            if col2.button("Delete", key=f"delete_card_{card_id}"):
                db.delete_card(card_id)
                st.rerun()


def record_answer(card_id, box, correct):
    new_box, next_review = scheduler.next_schedule(
        box,
        correct,
        date.today()
    )

    db.update_card_schedule(
        card_id,
        new_box,
        next_review
    )

    st.session_state.revealed_id = None
    st.rerun()


def show_study_page():
    st.header("Study")

    decks = db.get_decks()

    if not decks:
        st.info("Create a deck first.")
        return

    chosen_deck = st.selectbox(
        "Choose a deck",
        decks,
        format_func=lambda d: d[1]
    )

    deck_id = chosen_deck[0]

    due_cards = db.get_due_cards(
        deck_id,
        date.today().isoformat()
    )

    if not due_cards:
        st.success("No cards due today. Come back later!")
        return

    st.write(f"{len(due_cards)} cards due")

    card_id, front, back, box = due_cards[0]

    st.subheader(front)

    # Store the card's id (not just True) so a reveal never carries over to a different card or deck.
    if "revealed_id" not in st.session_state:
        st.session_state.revealed_id = None

    if st.session_state.revealed_id != card_id:

        if st.button("Show Answer"):
            st.session_state.revealed_id = card_id
            st.rerun()

    else:
        st.write(back)

        col1, col2 = st.columns(2)

        if col1.button("Got it"):
            record_answer(card_id, box, True)

        if col2.button("Missed it"):
            record_answer(card_id, box, False)


page = st.sidebar.radio(
    "Go to",
    ["Decks", "Cards", "Study"]
)

if page == "Decks":
    show_decks_page()
elif page == "Cards":
    show_cards_page()
else:
    show_study_page()