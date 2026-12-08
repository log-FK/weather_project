from .city_card import CityCard


def add_city_cards(layout, cards, cities, callback):
    for city in cities:
        card = CityCard(city, 0, "Завантаження...", 0, 0, 0)
        card.clicked.connect(callback)
        cards.append(card)
        layout.addWidget(card)


def select_card(cards, selected_card):
    for card in cards:
        card.set_selected(card is selected_card)